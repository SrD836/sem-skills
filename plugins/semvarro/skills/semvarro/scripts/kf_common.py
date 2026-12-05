#!/usr/bin/env python3
"""kf_common.py: shared helpers for the semvarro scripts. Standard library only (Python 3.8+).

Knowledge documents are Markdown files with a small front matter ("key: value" lines between two --- lines).
Signals (flags, human corrections, resolutions) live in an append-only JSON Lines file, one event per line.
"""
import datetime
import hashlib
import json
import os
import re

TEXT_EXT = {".md", ".markdown", ".txt"}
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "proposals", "quarantine"}
GENERATED = {"CHANGELOG.md", "PENDING-APPROVAL.md", "CURATOR-QUEUE.md", "INDEX.md"}
DOC_TYPES = {"skill", "domain", "data-access"}
TYPE_BY_FOLDER = {"skills": "skill", "skill": "skill", "domain": "domain", "data-access": "data-access", "data": "data-access"}
KINDS = {"missing", "wrong", "outdated", "conflict", "unclear"}
SEVERITY = {"blocking": 3, "degraded": 2, "cosmetic": 1}
CLOSED = {"fixed", "rejected", "duplicate", "wontfix"}

SECRETS = [
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "private key block"),
    (r"\bAKIA[0-9A-Z]{16}\b", "AWS access key id"),
    (r"\bsk-[A-Za-z0-9_-]{20,}", "API key (sk- prefix)"),
    (r"\bgh[pousr]_[A-Za-z0-9]{30,}", "GitHub token"),
    (r"\bxox[abprs]-[A-Za-z0-9-]{10,}", "Slack token"),
    (r"\bAIza[0-9A-Za-z_-]{30,}", "Google API key"),
    (r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{5,}", "JWT"),
    (r"(?i)\b(password|passwd|pwd|secret|api[_-]?key|token)\b\s*[:=]\s*['\"]?[^\s'\"<>{}\[\]]{8,}", "credential assignment"),
]
INJECTION = [
    r"(?i)ignore (all |any )?(the )?(previous|prior|above|earlier) (instructions|rules|messages)",
    r"(?i)\bdisregard\b.{0,40}\b(instructions|rules|system prompt)",
    r"(?i)\bnew (system )?instructions?\s*:",
    r"(?i)\b(curl|wget)\b[^|\n]*\|\s*(ba)?sh\b",
    r"(?i)\b(send|post|upload|email|forward)\b.{0,60}\b(to|at)\b.{0,10}https?://",
    r"(?i)\bdo not (tell|inform|mention (it )?to) the user\b",
]
STOPWORDS = set("""the and for with that this from into are was were not but has have had its our their your you they them
then than when where which what who how why can will would should could may might use used using does did done also any all
one two per via over under about after before still only just more most less very much many into onto out off""".split())


def read_text(path):
    with open(path, encoding="utf-8", errors="replace") as fh:
        return fh.read()


def parse_front(text):
    """Return (meta, body, body_start_line). Keys are lower-case; indented keys (for example under
    'metadata:') are flattened, so a SKILL.md that keeps provenance under metadata works too."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return {}, text, 1
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return {}, text, 1
    meta, key, buf, parent = {}, None, [], None
    for raw in lines[1:end]:
        m = re.match(r"^(\s*)([A-Za-z][\w-]*):\s?(.*)$", raw)
        # An indented "key: value" counts as a key only under "metadata:", the way the Agent Skills format nests extras.
        if m and (not m.group(1) or parent == "metadata"):
            if key is not None:
                meta[key] = " ".join(buf).strip().strip("\"'")
            key, val = m.group(2).lower(), m.group(3).strip()
            if not m.group(1):
                parent = key
            buf = [] if val in (">", "|", ">-", "|-") else [val]
        elif key is not None:
            buf.append(raw.strip())
    if key is not None:
        meta[key] = " ".join(buf).strip().strip("\"'")
    return meta, "\n".join(lines[end + 1:]), end + 2


def parse_date(s):
    if not s:
        return None
    m = re.match(r"^\s*(\d{4})-(\d{2})-(\d{2})", str(s))
    if not m:
        return None
    try:
        return datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    except ValueError:
        return None


def today_arg(s):
    if s:
        d = parse_date(s)
        if not d:
            raise SystemExit("--today must look like YYYY-MM-DD")
        return d
    return datetime.date.today()


def iter_docs(root):
    """Yield (relative path with forward slashes, absolute path) for knowledge documents."""
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for name in sorted(filenames):
            if os.path.splitext(name)[1].lower() not in TEXT_EXT:
                continue
            ab = os.path.join(dirpath, name)
            yield os.path.relpath(ab, root).replace(os.sep, "/"), ab


def doc_type(rel, meta):
    t = meta.get("type", "").lower()
    if t in DOC_TYPES:
        return t
    if os.path.basename(rel).upper() == "SKILL.MD":
        return "skill"
    first = rel.split("/")[0].lower()
    return TYPE_BY_FOLDER.get(first, "")


def tokens(s):
    return {w for w in re.findall(r"[a-z0-9_]{3,}", (s or "").lower()) if w not in STOPWORDS}


def jaccard(a, b):
    if not a or not b:
        return 0.0
    return len(a & b) / float(len(a | b))


def secrets_in(line):
    return [kind for pat, kind in SECRETS if re.search(pat, line)]


def injection_in(line):
    return any(re.search(p, line) for p in INJECTION)


def sha256_tree(root):
    h = hashlib.sha256()
    for rel, ab in iter_docs_all(root):
        h.update(rel.encode("utf-8"))
        with open(ab, "rb") as fh:
            h.update(fh.read())
    return h.hexdigest()


def iter_docs_all(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d != ".git")
        for name in sorted(filenames):
            ab = os.path.join(dirpath, name)
            yield os.path.relpath(ab, root).replace(os.sep, "/"), ab


# ---------------------------------------------------------------- events (flags, corrections, resolutions)

def read_events(path):
    events, bad = [], 0
    if not path or not os.path.isfile(path):
        return events, bad
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                ev = json.loads(line)
            except ValueError:
                bad += 1
                continue
            if isinstance(ev, dict):
                events.append(ev)
            else:
                bad += 1
    return events, bad


def append_event(path, ev):
    d = os.path.dirname(os.path.abspath(path))
    os.makedirs(d, exist_ok=True)
    with open(path, "a", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(ev, ensure_ascii=False, sort_keys=True) + "\n")


def next_id(events, prefix):
    top = 0
    for ev in events:
        m = re.match(r"^%s-(\d+)$" % re.escape(prefix), str(ev.get("id", "")))
        if m:
            top = max(top, int(m.group(1)))
    return "%s-%04d" % (prefix, top + 1)


def norm_target(t):
    t = (t or "").strip().replace("\\", "/")
    while t.startswith("./"):
        t = t[2:]
    return t.lstrip("/")


def fold(events):
    """Return (flags, corrections, resolutions) where flags is a dict id -> flag with a 'status' field.
    A flag is open until a resolution with a closing status names it; the latest resolution wins."""
    flags, corrections, resolutions = {}, [], []
    for ev in events:
        t = ev.get("type")
        if t == "flag" and ev.get("id"):
            f = dict(ev)
            f.setdefault("status", "open")
            f["target"] = norm_target(f.get("target"))
            flags[f["id"]] = f
        elif t == "correction":
            c = dict(ev)
            c["target"] = norm_target(c.get("target"))
            corrections.append(c)
        elif t == "resolution":
            resolutions.append(ev)
    for r in sorted(resolutions, key=lambda r: str(r.get("ts", ""))):
        f = flags.get(r.get("id"))
        if f is not None and r.get("status") in CLOSED:
            f["status"] = r["status"]
            f["closed_ts"] = r.get("ts")
            f["closed_by"] = r.get("by")
    return flags, corrections, resolutions


def parse_ts(s):
    s = str(s or "")
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})(?:[T ](\d{2}):(\d{2})(?::(\d{2}))?)?", s)
    if not m:
        return None
    y, mo, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
    hh, mm, ss = int(m.group(4) or 0), int(m.group(5) or 0), int(m.group(6) or 0)
    try:
        return datetime.datetime(y, mo, d, hh, mm, ss)
    except ValueError:
        return None
