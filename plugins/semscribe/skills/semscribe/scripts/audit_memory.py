#!/usr/bin/env python3
"""Audit a memory folder (AGENTS.md, CLAUDE.md, me.md, facts.md, projects/ ...) for the problems that make it fail.

  python audit_memory.py path/to/brain
  python audit_memory.py path/to/brain --page-lines 60 --max-lines 200 --json

Checks, per Markdown file:
  - length: warns above one page (default 60 lines) and fails above 200 lines (Claude Code's own target per file)
  - secrets: key-like tokens, "password:" style lines and card-number-like digits that pass the Luhn check
  - dates: in files named facts, decisions or log, every bullet should carry a date (YYYY-MM-DD)
  - duplicates: the same sentence written in two places
  - vague lines: "keep files organized"-style rules with no concrete action
And for the folder: a rules file (AGENTS.md or CLAUDE.md) exists, and `handoff.md` and `inbox.md` are noted if present.

Exit code 0 when no failure, 1 when there is a failure (secret, file over the maximum, no rules file), 2 on bad input.
The script reads files only and prints no secret in full. Standard library only.
"""
import argparse
import json
import os
import re
import sys

SECRET_PATTERNS = [
    ("api key", re.compile(r"\b(?:sk|pk|rk)-[A-Za-z0-9_\-]{16,}\b")),
    ("AWS key id", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b")),
    ("private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("password line", re.compile(r"(?i)\b(password|passwd|contraseña|api[_ -]?key|secret|token)\b\s*[:=]\s*\S{6,}")),
]
CARD = re.compile(r"\b(?:\d[ -]?){13,19}\b")
DATE = re.compile(r"\b20\d{2}-\d{2}-\d{2}\b|\b\d{1,2} (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* 20\d{2}\b")
DATED_FILES = re.compile(r"(?i)(facts|decisions|log|lessons)")
VAGUE = re.compile(r"(?i)\b(keep (?:files|things|it) (?:organi[sz]ed|clean|tidy)|write good|be (?:clear|concise|professional)|"
                   r"format code properly|follow best practices|do your best|make it good)\b")


def luhn(num):
    digits = [int(c) for c in num if c.isdigit()]
    if not 13 <= len(digits) <= 19:
        return False
    total = 0
    for i, d in enumerate(reversed(digits)):
        if i % 2:
            d = d * 2 - 9 if d * 2 > 9 else d * 2
        total += d
    return total % 10 == 0


def mask(s):
    return s[:4] + "..." + s[-2:] if len(s) > 8 else "***"


def norm(line):
    return re.sub(r"\s+", " ", re.sub(r"^[\s\-*>#\d.)]+", "", line)).strip().lower()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder")
    ap.add_argument("--page-lines", type=int, default=60)
    ap.add_argument("--max-lines", type=int, default=200)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if not os.path.isdir(a.folder):
        print("audit_memory.py: not a folder: %s" % a.folder, file=sys.stderr)
        sys.exit(2)

    files = []
    for root, dirs, names in os.walk(a.folder):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d not in ("node_modules", "evals", "cases")]
        for n in names:
            if n.lower().endswith(".md"):
                files.append(os.path.join(root, n))
    files.sort()
    findings = []  # (level, file, line, message)
    seen = {}
    stats = []
    for path in files:
        rel = os.path.relpath(path, a.folder).replace(os.sep, "/")
        try:
            with open(path, encoding="utf-8") as fh:
                lines = fh.read().splitlines()
        except (OSError, UnicodeDecodeError) as e:
            findings.append(("warn", rel, 0, "could not read the file: %s" % e))
            continue
        stats.append({"file": rel, "lines": len(lines)})
        if len(lines) > a.max_lines:
            findings.append(("fail", rel, 0, "%d lines; above %d the agent starts missing instructions. Split it." % (len(lines), a.max_lines)))
        elif len(lines) > a.page_lines:
            findings.append(("warn", rel, 0, "%d lines; more than about one page. Split it or cut what the agent can infer." % len(lines)))
        in_code = False
        for i, line in enumerate(lines, start=1):
            if line.strip().startswith("```"):
                in_code = not in_code
            for label, pat in SECRET_PATTERNS:
                m = pat.search(line)
                if m:
                    findings.append(("fail", rel, i, "looks like a %s (%s). Move it to a password manager." % (label, mask(m.group(0)))))
            for m in CARD.finditer(line):
                if luhn(m.group(0)):
                    findings.append(("fail", rel, i, "digits that pass the card-number check (%s). Remove them." % mask(re.sub(r"\D", "", m.group(0)))))
            if not in_code and VAGUE.search(line):
                findings.append(("warn", rel, i, "vague rule with no concrete action: name the exact thing to do."))
            if DATED_FILES.search(os.path.basename(path)) and re.match(r"\s*[-*]\s+\S", line) and not DATE.search(line):
                findings.append(("warn", rel, i, "fact without a date. Add when it became true."))
            key = norm(line)
            if len(key) >= 30 and not in_code:
                if key in seen and seen[key][0] != rel:
                    findings.append(("warn", rel, i, "same line also in %s:%d. Keep it in one place." % seen[key]))
                else:
                    seen.setdefault(key, (rel, i))
    names = {os.path.basename(f).lower() for f in files}
    if not ({"agents.md", "claude.md"} & names):
        findings.append(("fail", ".", 0, "no AGENTS.md or CLAUDE.md: the agent has no rules file to read first."))
    elif "agents.md" in names and "claude.md" not in names:
        findings.append(("info", ".", 0, "AGENTS.md only: Claude Code reads it only when no CLAUDE.md exists above the working folder."))
    if "handoff.md" not in names:
        findings.append(("info", ".", 0, "no handoff.md yet: create it when a session gets long."))

    fails = sum(1 for f in findings if f[0] == "fail")
    if a.json:
        print(json.dumps({"files": stats, "findings": [dict(zip(("level", "file", "line", "message"), f)) for f in findings],
                          "failures": fails}, indent=2))
    else:
        print("%d Markdown files, %d lines in total" % (len(stats), sum(s["lines"] for s in stats)))
        for lvl in ("fail", "warn", "info"):
            for f in findings:
                if f[0] == lvl:
                    print("%-4s %s%s  %s" % (lvl.upper(), f[1], (":%d" % f[2]) if f[2] else "", f[3]))
        print("Result: %s" % ("%d failure(s)" % fails if fails else "no failure"))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
