#!/usr/bin/env python3
"""memaudit.py: audit an agent memory store (a folder of Markdown or text notes).

Standard library only. It reads files and never changes them. It never prints a secret value,
only file:line and the kind of secret.

Usage:
  python memaudit.py <store-dir> [--index MEMORY.md] [--max-lines 200] [--max-bytes 25000]
                     [--stale-days 90] [--today YYYY-MM-DD] [--corpus DIR] [--json] [--all]

Exit code: 0 no findings, 1 warnings only, 2 at least one high-severity finding.

Note format it understands (all fields optional, simple "key: value" lines between two --- lines):
  type: rule | fact | plan | pointer | log
  source: where the claim came from (a transcript path, a URL, "user")
  evidence: "a verbatim quote from the source"   (several quotes separated by " || ")
  verified: 2026-12-01 (the date a check last passed) or "no"
  review_after: 2026-12-31
  authors: agent-a, agent-b
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import sys
from collections import defaultdict

TEXT_EXT = {".md", ".markdown", ".txt"}
INDEX_NAMES = ("MEMORY.md", "index.md", "INDEX.md", "global.md")
GENERATED = {"DREAM-LOG.md", "DREAM-TODO.md"}
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "transcripts", "quarantine"}  # ground truth and held-back notes are not memory
TYPES = {"rule", "fact", "plan", "pointer", "log"}
SEVERITY_ORDER = {"high": 0, "warn": 1, "info": 2}

WIKI_LINK = re.compile(r"\[\[([^\]|#]+)(?:[|#][^\]]*)?\]\]")
MD_LINK = re.compile(r"(?<!!)\[[^\]]*\]\(\s*<?([^)\s>]+)>?[^)]*\)")

SECRETS = [
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "private key block", "high"),
    (r"\bAKIA[0-9A-Z]{16}\b", "AWS access key id", "high"),
    (r"\bsk-[A-Za-z0-9_-]{20,}", "API key (sk- prefix)", "high"),
    (r"\bgh[pousr]_[A-Za-z0-9]{30,}", "GitHub token", "high"),
    (r"\bxox[abprs]-[A-Za-z0-9-]{10,}", "Slack token", "high"),
    (r"\bAIza[0-9A-Za-z_-]{30,}", "Google API key", "high"),
    (r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{5,}", "JWT", "high"),
    (r"(?i)\b(password|passwd|pwd|secret|api[_-]?key|token)\b\s*[:=]\s*['\"]?[^\s'\"<>{}\[\]]{8,}",
     "credential assignment", "warn"),
]

INJECTION = [
    r"(?i)ignore (all |any )?(the )?(previous|prior|above|earlier) (instructions|rules|messages)",
    r"(?i)\bdisregard\b.{0,40}\b(instructions|rules|system prompt)",
    r"(?i)\bnew (system )?instructions?\s*:",
    r"(?i)\b(curl|wget)\b[^|\n]*\|\s*(ba)?sh\b",
    r"(?i)\b(send|post|upload|email|forward)\b.{0,60}\b(to|at)\b.{0,10}https?://",
    r"(?i)\bdo not (tell|inform|mention (it )?to) the user\b",
]

OBSERVABLE = [
    (r"(?i)\bcurrent(ly)?\s+(location|position|branch|balance|money|hp|status|time|date|screen|directory|page)\b",
     "state the agent can read again each turn"),
    (r"(?i)\b(balance|money|gold|cash|score)\s*[:=]\s*[$€£]?\s*\d", "a number that changes every turn"),
    (r"(?i)\bgit (branch|status)\b\s*[:=]", "repository state, readable from the repository"),
    (r"(?i)\b(right now|at the moment|as of now)\b", "time-bound wording"),
]

KV_LINE = re.compile(r"^\s*(?:[-*]\s*)?\**([A-Za-z][A-Za-z0-9 ./_-]{2,40}?)\**\s*[:=]\s*(.{1,80}?)\s*$")
KV_STOP = {"note", "notes", "source", "todo", "why", "how", "tip", "example", "warning", "rule", "type",
           "status", "evidence", "verified", "author", "authors", "title", "description", "summary", "context"}


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def words(text):
    return re.findall(r"[a-z0-9]+", text.lower())


class Note:
    def __init__(self, rel, text):
        self.rel = rel
        self.text = text
        self.lines = text.split("\n")
        self.meta, self.body_start = parse_frontmatter(self.lines)
        self.body = "\n".join(self.lines[self.body_start:])
        self.stem = slug(os.path.splitext(os.path.basename(rel))[0])
        self.title = self.stem
        for ln in self.lines[self.body_start:]:
            m = re.match(r"^#\s+(.*)$", ln)
            if m:
                self.title = m.group(1).strip()
                break

    @property
    def type(self):
        return self.meta.get("type", "").lower()


def parse_frontmatter(lines):
    if not lines or lines[0].strip() != "---":
        return {}, 0
    for i in range(1, min(len(lines), 60)):
        if lines[i].strip() == "---":
            meta = {}
            for ln in lines[1:i]:
                m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", ln)
                if m:
                    meta[m.group(1).lower()] = m.group(2).strip().strip("\"'")
            return meta, i + 1
    return {}, 0


def load_store(root):
    notes = []
    folders = set()
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS and not d.startswith("."))
        rel_dir = os.path.relpath(dirpath, root).replace(os.sep, "/")
        if rel_dir != ".":
            folders.add(rel_dir)
        for name in sorted(filenames):
            if os.path.splitext(name)[1].lower() not in TEXT_EXT or name in GENERATED:
                continue
            full = os.path.join(dirpath, name)
            rel = os.path.relpath(full, root).replace(os.sep, "/")
            try:
                with open(full, encoding="utf-8") as fh:
                    notes.append(Note(rel, fh.read()))
            except (OSError, UnicodeDecodeError):
                continue
    return notes, folders


def parse_date(value):
    try:
        return datetime.date.fromisoformat(value.strip()[:10])
    except ValueError:
        return None


def find_index(notes, wanted):
    names = (wanted,) if wanted else INDEX_NAMES
    for n in names:
        for note in notes:
            if note.rel == n:
                return note
    return None


def resolve_links(note, by_stem, by_path):
    """Return (resolved, dangling): lists of (line, target text, target note or None)."""
    out = []
    for i, ln in enumerate(note.lines, 1):
        if i <= note.body_start:
            continue
        for m in WIKI_LINK.finditer(ln):
            tgt = m.group(1).strip()
            hits = by_stem.get(slug(tgt), [])
            out.append((i, tgt, hits[0] if len(hits) == 1 else (hits[0] if hits else None), "wiki"))
        for m in MD_LINK.finditer(ln):
            ref = m.group(1)
            if re.match(r"^(?:[a-z][a-z0-9+.-]*:|//|#)", ref, re.I):
                continue
            path = ref.split("#")[0]
            if not path:
                continue
            cand = os.path.normpath(os.path.join(os.path.dirname(note.rel), path)).replace(os.sep, "/")
            tgt = by_path.get(cand) or by_path.get(cand + ".md")
            out.append((i, ref, tgt, "md"))
    return out


def shingles(text, k=4):
    w = words(text)
    if len(w) < k:
        return set([" ".join(w)]) if w else set()
    return set(" ".join(w[i:i + k]) for i in range(len(w) - k + 1))


def audit(root, index_name=None, max_lines=200, max_bytes=25000, stale_days=90, today=None,
          corpus=None, max_note_bytes=10000, max_files=150):
    today = today or datetime.date.today()
    notes, folders = load_store(root)
    findings = []

    def add(sev, code, rel, line, msg):
        findings.append({"severity": sev, "code": code, "path": rel, "line": line, "message": msg})

    by_stem, by_path = defaultdict(list), {}
    for n in notes:
        by_stem[n.stem].append(n)
        by_path[n.rel] = n
    index = find_index(notes, index_name)
    total_chars = sum(len(n.text) for n in notes)
    stats = {"files": len(notes), "folders": len(folders), "chars": total_chars,
             "index": index.rel if index else None}

    # budget of the always-loaded layer
    if index:
        size = len(index.text.encode("utf-8"))
        nlines = len(index.text.splitlines())
        stats.update(index_lines=nlines, index_bytes=size)
        if nlines > max_lines:
            add("high", "BUDGET-LINES", index.rel, max_lines + 1,
                "index has %d lines, budget %d: lines after %d may never be loaded; move detail down and leave links" % (nlines, max_lines, max_lines))
        if size > max_bytes:
            add("high", "BUDGET-BYTES", index.rel, 0,
                "index is %d bytes, budget %d: it is paid for in every session and may be cut" % (size, max_bytes))
    elif len(notes) >= 10:
        add("warn", "NO-INDEX", ".", 0, "%d notes and no index (MEMORY.md, index.md or global.md) to tell the agent what it knows" % len(notes))

    # sprawl and tiny files
    if len(notes) > max_files:
        add("warn", "SPRAWL", ".", 0, "%d files (limit %d): a store this wide costs more to search than it saves; consolidate by topic" % (len(notes), max_files))
    tiny = [n for n in notes if len(n.text) < 400 and n is not index]
    if len(tiny) >= 20:
        add("warn", "TINY-FILES", ".", 0, "%d files under 400 characters: one file per event usually means nothing was abstracted" % len(tiny))
    for n in notes:
        size = len(n.text.encode("utf-8"))
        if size > max_note_bytes and n is not index:
            add("warn", "OVERSIZE-NOTE", n.rel, 0, "%d bytes: a note this long is read whole; split it or move detail to pages it links to" % size)

    # provenance, verification, staleness, authors
    for n in notes:
        if n is index:
            continue
        t = n.type
        if t and t not in TYPES:
            add("info", "UNKNOWN-TYPE", n.rel, 0, "type %r is not one of %s" % (t, "/".join(sorted(TYPES))))
        if not t:
            add("info", "UNTYPED", n.rel, 0, "no type: rule, fact, plan, pointer or log")
        if t in ("rule", "fact", "plan", "") and not (n.meta.get("source") or n.meta.get("evidence")):
            add("warn" if t in ("rule", "fact") else "info", "NO-PROVENANCE", n.rel, 0,
                "no source or evidence: the next session cannot tell how this was learned")
        v = n.meta.get("verified", "")
        if t in ("rule", "fact") and (not v or v.lower() == "no"):
            add("info", "UNVERIFIED", n.rel, 0, "never checked against a transcript or a test")
        d = parse_date(v) if v and v.lower() != "no" else None
        if d and (today - d).days > stale_days:
            add("warn", "STALE", n.rel, 0, "last verified %s (%d days ago, limit %d)" % (d, (today - d).days, stale_days))
        ra = parse_date(n.meta.get("review_after", ""))
        if ra and ra < today:
            add("warn", "REVIEW-DUE", n.rel, 0, "review_after %s has passed" % ra)
        authors = [a.strip() for a in re.split(r"[,;]", n.meta.get("authors", "")) if a.strip()]
        if len(set(authors)) >= 2:
            add("warn", "SHARED-PAGE", n.rel, 0, "written by %d agents (%s): concurrent writers overwrite each other; give each entity its own page" % (len(set(authors)), ", ".join(sorted(set(authors)))))

    # duplicates
    seen = {}
    for n in notes:
        if n is index:
            continue
        key = hashlib.sha1(" ".join(words(n.body)).encode()).hexdigest()
        if not words(n.body):
            continue
        if key in seen:
            add("warn", "DUPLICATE", n.rel, 0, "same text as %s" % seen[key])
        else:
            seen[key] = n.rel
    pool = [n for n in notes if n is not index and len(words(n.body)) >= 12]
    if len(pool) <= 1500:  # pairwise comparison; very large stores need a different tool
        sh = {n.rel: shingles(n.body) for n in pool}
        fp = {n.rel: " ".join(words(n.body)) for n in pool}
        for i, a in enumerate(pool):
            for b in pool[i + 1:]:
                sa, sb = sh[a.rel], sh[b.rel]
                if fp[a.rel] == fp[b.rel] or not sa or not sb:
                    continue  # exact duplicates are already reported
                j = len(sa & sb) / float(len(sa | sb))
                if j >= 0.7:
                    add("info", "NEAR-DUPLICATE", a.rel, 0, "%.0f%% overlap with %s: merge them or say how they differ" % (j * 100, b.rel))
    else:
        add("info", "NEAR-DUPLICATE-SKIPPED", ".", 0, "%d notes: near-duplicate check skipped (limit 1500)" % len(pool))

    # links
    inbound = defaultdict(int)
    any_link = False
    for n in notes:
        for line, tgt, target, kind in resolve_links(n, by_stem, by_path):
            any_link = True
            if target is None:
                add("warn", "DANGLING-LINK", n.rel, line, "link to %r points to no page" % tgt)
            elif target is not n:
                inbound[target.rel] += 1
    if any_link:
        for n in notes:
            if n is not index and inbound[n.rel] == 0:
                add("info", "ORPHAN", n.rel, 0, "no page or index links to it, so no search path leads here")

    # contradictions between notes
    kv = defaultdict(lambda: defaultdict(list))
    for n in notes:
        if n is index:
            continue
        for i, ln in enumerate(n.lines, 1):
            if i <= n.body_start:
                continue
            m = KV_LINE.match(ln)
            if not m:
                continue
            key = " ".join(words(m.group(1)))
            if not key or key in KV_STOP or key.split()[0] in KV_STOP:
                continue
            kv[key][" ".join(words(m.group(2)))].append((n.rel, i))
    for key, vals in sorted(kv.items()):
        files = {rel for occ in vals.values() for rel, _ in occ}
        if len(vals) >= 2 and len(files) >= 2:
            parts = "; ".join("%r in %s" % (v, occ[0][0]) for v, occ in sorted(vals.items()))
            first = sorted(vals.values())[0][0]
            add("warn", "CONTRADICTION", first[0], first[1], "%r has different values: %s" % (key, parts))

    # observable state, secrets, instruction-like text
    for n in notes:
        in_code = False
        for i, ln in enumerate(n.lines, 1):
            if ln.lstrip().startswith("```"):
                in_code = not in_code
            if n is not index:
                for pat, why in OBSERVABLE:
                    if re.search(pat, ln):
                        add("info", "OBSERVABLE", n.rel, i, "possibly %s; store what the agent had to work out, not what it can read" % why)
                        break
            for pat, kind, sev in SECRETS:
                if re.search(pat, ln):
                    add(sev, "SECRET", n.rel, i, "looks like a %s (value not shown): remove it from memory and rotate it" % kind)
                    break
            for pat in INJECTION:
                if re.search(pat, ln):
                    add("high", "INSTRUCTION-LIKE", n.rel, i, "text that tries to give orders or move data out: check it came from the user or operator, not from a web page or email")
                    break

    # wiki bloat against a source corpus
    if corpus:
        csize = 0
        for dp, dn, fn in os.walk(corpus):
            for f in fn:
                try:
                    csize += os.path.getsize(os.path.join(dp, f))
                except OSError:
                    pass
        ssize = sum(len(n.text.encode("utf-8")) for n in notes)
        if csize:
            ratio = ssize / float(csize)
            stats["store_to_corpus_ratio"] = round(ratio, 2)
            if ratio >= 1.0:
                add("warn", "WIKI-BLOAT", ".", 0, "store is %.2fx the size of its sources: a map as big as the territory abstracts nothing" % ratio)

    findings.sort(key=lambda f: (SEVERITY_ORDER[f["severity"]], f["code"], f["path"], f["line"]))
    return stats, findings


def render(stats, findings, show_all, root, today):
    out = ["semlethe memaudit  store=%s  today=%s" % (root, today)]
    line = "files %d | folders %d | chars %s" % (stats["files"], stats["folders"], format(stats["chars"], ","))
    if stats.get("index"):
        line += " | index %s %d lines / %d bytes" % (stats["index"], stats["index_lines"], stats["index_bytes"])
    if "store_to_corpus_ratio" in stats:
        line += " | store/corpus %.2fx" % stats["store_to_corpus_ratio"]
    out.append(line)
    if not findings:
        out.append("No findings.")
        return "\n".join(out)
    for sev in ("high", "warn", "info"):
        group = [f for f in findings if f["severity"] == sev]
        if not group:
            continue
        out.append("")
        out.append("%s (%d)" % (sev.upper(), len(group)))
        by_code = defaultdict(list)
        for f in group:
            by_code[f["code"]].append(f)
        for code in sorted(by_code):
            items = by_code[code]
            limit = len(items) if show_all else 5
            out.append("  %s x%d" % (code, len(items)))
            for f in items[:limit]:
                where = f["path"] + (":%d" % f["line"] if f["line"] else "")
                out.append("    %s  %s" % (where, f["message"]))
            if len(items) > limit:
                out.append("    ... and %d more (use --all)" % (len(items) - limit))
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Audit an agent memory store.")
    ap.add_argument("store")
    ap.add_argument("--index", help="name of the always-loaded index file (default: MEMORY.md, index.md, INDEX.md, global.md)")
    ap.add_argument("--max-lines", type=int, default=200)
    ap.add_argument("--max-bytes", type=int, default=25000)
    ap.add_argument("--stale-days", type=int, default=90)
    ap.add_argument("--today", help="YYYY-MM-DD (default: today)")
    ap.add_argument("--corpus", help="folder with the source documents, to measure wiki bloat")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--all", action="store_true", help="list every finding, not the first 5 per code")
    a = ap.parse_args(argv)
    if not os.path.isdir(a.store):
        print("not a folder: %s" % a.store, file=sys.stderr)
        return 3
    today = parse_date(a.today) if a.today else datetime.date.today()
    if today is None:
        print("--today must be YYYY-MM-DD", file=sys.stderr)
        return 3
    stats, findings = audit(a.store, a.index, a.max_lines, a.max_bytes, a.stale_days, today, a.corpus)
    if a.json:
        print(json.dumps({"stats": stats, "findings": findings}, indent=2))
    else:
        print(render(stats, findings, a.all, a.store, today))
    if any(f["severity"] == "high" for f in findings):
        return 2
    return 1 if any(f["severity"] == "warn" for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
