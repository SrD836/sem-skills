#!/usr/bin/env python3
"""ctx_audit.py: inventory of the instruction layers an AI coding agent loads, with cut candidates.

Usage:
  python ctx_audit.py <folder-or-file> [more paths] [--window 1000000] [--today YYYY-MM-DD] [--json]

Finds CLAUDE.md, AGENTS.md, GEMINI.md, MEMORY.md, SKILL.md, *.mdc, .cursorrules, rules/*.md and
system*.md/txt files. Read-only, standard library only, Python 3.8 or later.
Token counts are ESTIMATES (characters / 4); say so whenever you quote them.
Flags are candidates for a human decision, never verdicts.
"""
import argparse, datetime, json, math, os, re, sys

SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build", ".next"}
NAMES = {"claude.md", "agents.md", "gemini.md", "memory.md", "skill.md", ".cursorrules", "copilot-instructions.md"}
TREE_RE = re.compile(r"[├└│]──|^\s*[│|]\s{2,}\S|^\s*\S+/\s*(#.*)?$")
DATE_RE = re.compile(r"\b(20\d\d)-(\d\d)-(\d\d)\b")
LOG_RE = re.compile(r"^\s*(?:[-*]\s*)?\(?\[?(20\d\d-\d\d-\d\d)")
ABS_RE = re.compile(r"\b(NEVER|ALWAYS|MUST NOT|DO NOT|IMPORTANT|CRITICAL)\b")
BAN_RE = re.compile(r"\b(never|do not|don't|dont|no|avoid|without)\b[^.\n]{0,25}\b(comments?|docstrings?|emojis?|em dashes?|markdown|bold)\b", re.I)
DOC_RE = re.compile(r"\b(document|docstring|add (a )?comments?|explain (the )?code|write comments?)\b", re.I)
RULE_RE = re.compile(r"\b(always|never)\s+(\w+(?:\s+\w+){0,2})", re.I)
EXAMPLE_RE = re.compile(r"^\s*(?:[-*]\s*)?(example|e\.g\.|for example|<example>|input:|output:)", re.I)


def tokens(text):
    return int(math.ceil(len(text) / 4.0))


def is_instruction_file(path):
    base = os.path.basename(path).lower()
    low = path.replace("\\", "/").lower()
    if base in NAMES or base.endswith(".mdc"):
        return True
    if re.match(r"system[-_a-z0-9]*\.(md|txt)$", base):
        return True
    return "/rules/" in low and base.endswith(".md")


def collect(paths):
    out = []
    for p in paths:
        if os.path.isfile(p):
            out.append(p)
            continue
        for dp, dn, fn in os.walk(p):
            dn[:] = [d for d in dn if d not in SKIP_DIRS]
            for f in fn:
                full = os.path.join(dp, f)
                if is_instruction_file(full):
                    out.append(full)
    return sorted(set(out))


def skill_description(text):
    m = re.match(r"---\s*\n(.*?)\n---", text, re.S)
    if not m:
        return ""
    d = re.search(r"^description:\s*(.*?)(?=^\w[\w-]*:|\Z)", m.group(1), re.S | re.M)
    return d.group(1).strip() if d else ""


def norm(line):
    return re.sub(r"[^a-z0-9 ]", "", line.lower()).strip()


def analyse(paths, today):
    files, lines_index = [], {}
    bans, docs, rules = [], [], {}
    for p in paths:
        try:
            text = open(p, encoding="utf-8", errors="replace").read()
        except OSError as e:
            files.append({"path": p, "error": str(e)})
            continue
        lines = text.split("\n")
        is_skill = os.path.basename(p).lower() == "skill.md"
        always = tokens(skill_description(text)) if is_skill else tokens(text)
        flags = []
        tree = sum(1 for l in lines if TREE_RE.search(l))
        if tree >= 5:
            flags.append("directory layout (%d lines): the agent can read the repo itself" % tree)
        log = sum(1 for l in lines if LOG_RE.match(l))
        if log >= 8:
            flags.append("append-only log (%d dated lines): memory that goes stale" % log)
        ab = sum(1 for l in lines if ABS_RE.search(l))
        if ab > 10:
            flags.append("%d absolute words (NEVER/ALWAYS/DO NOT...): strict rules clash with later requests" % ab)
        old = []
        for m in DATE_RE.finditer(text):
            try:
                d = datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
            except ValueError:
                continue
            if (today - d).days > 180:
                old.append(m.group(0))
        if len(old) >= 3:
            flags.append("%d dates older than 180 days (oldest %s): check they are still true" % (len(old), min(old)))
        ex = sum(1 for l in lines if EXAMPLE_RE.match(l))
        if ex >= 3:
            flags.append("%d example lines: examples narrow edge cases, test without them" % ex)
        if len(lines) > 200:
            flags.append("%d lines: long files are read less closely, split into linked files" % len(lines))
        for i, l in enumerate(lines, 1):
            n = norm(l)
            if len(n.split()) >= 6:
                lines_index.setdefault(n, []).append((p, i))
            if BAN_RE.search(l):
                bans.append((p, i, l.strip()[:120]))
            if DOC_RE.search(l) and not BAN_RE.search(l):
                docs.append((p, i, l.strip()[:120]))
            for m in RULE_RE.finditer(l):
                rules.setdefault(" ".join(m.group(2).lower().split()[:2]), {"always": [], "never": []})[m.group(1).lower()].append((p, i))
        files.append({"path": p, "kind": "skill (description only at startup)" if is_skill else "always loaded",
                      "lines": len(lines), "chars": len(text), "tokens_always": always,
                      "tokens_if_loaded": tokens(text), "flags": flags})
    dups = [{"line": k[:100], "where": ["%s:%d" % w for w in v[:4]]} for k, v in lines_index.items()
            if len(v) >= 2 and len({w[0] for w in v}) >= 1][:15]
    conflicts = []
    if bans and docs:
        conflicts.append({"kind": "style ban vs request to document", "a": "%s:%d %s" % bans[0], "b": "%s:%d %s" % docs[0]})
    for k, v in rules.items():
        if v["always"] and v["never"]:
            conflicts.append({"kind": "always vs never", "a": "%s:%d always %s" % (v["always"][0] + (k,)),
                              "b": "%s:%d never %s" % (v["never"][0] + (k,))})
    return files, dups, conflicts


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--window", type=int, default=1000000)
    ap.add_argument("--today", default=datetime.date.today().isoformat())
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    today = datetime.date.fromisoformat(a.today)
    paths = collect(a.paths)
    if not paths:
        print("No instruction files found. Pass the folder that holds CLAUDE.md, AGENTS.md, GEMINI.md, skills or system prompts.")
        return 2
    files, dups, conflicts = analyse(paths, today)
    total = sum(f.get("tokens_always", 0) for f in files)
    res = {"files": files, "total_always_loaded_tokens_estimate": total,
           "share_of_window_percent": round(100.0 * total / a.window, 2), "window": a.window,
           "duplicates": dups, "conflicts": conflicts}
    if a.json:
        print(json.dumps(res, indent=2))
        return 0
    print("Context layers found: %d files (token counts are estimates, characters / 4)" % len(files))
    for f in sorted(files, key=lambda f: -f.get("tokens_always", 0)):
        if "error" in f:
            print("  ERROR %s: %s" % (f["path"], f["error"]))
            continue
        print("  %6d tokens  %-34s %s" % (f["tokens_always"], f["kind"], f["path"]))
        for fl in f["flags"]:
            print("             - " + fl)
    print("\nAlways loaded: %d tokens = %.2f%% of a %d-token window (%d / %d)" % (
        total, res["share_of_window_percent"], a.window, total, a.window))
    print("\nConflict candidates: %d" % len(conflicts))
    for c in conflicts:
        print("  [%s]\n     A %s\n     B %s" % (c["kind"], c["a"], c["b"]))
    print("\nLines repeated in more than one place: %d" % len(dups))
    for d in dups[:8]:
        print("  %s  <- %s" % (d["line"], ", ".join(d["where"])))
    print("\nThese are candidates. Decide each one by hand, then test the cut (see references/ablation.md).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
