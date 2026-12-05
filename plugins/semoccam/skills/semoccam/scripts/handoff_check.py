#!/usr/bin/env python3
"""handoff_check.py: check a handoff file before you start a fresh session from it.

Usage:
  python handoff_check.py handoff.md [--root <project folder>] [--max-words 600]

A good handoff has five parts, in any order, found by their headings:
  Goal | Verified decisions | Files | Open questions (not verified) | Next step
Checks: all five present; every decision says how it was verified (a test, a command, a commit or a file:line);
every path in backticks exists under --root (if given); the file is short enough to read in full.
Read-only, standard library only. Exit 1 on FAIL.
"""
import argparse, os, re, sys

PARTS = [("goal", r"goal|objective"), ("decisions", r"decisions?"), ("files", r"files?|paths?"),
         ("open", r"open|not verified|unverified|unknown|questions?"), ("next", r"next")]
VERIFIED = re.compile(r"\bverified\b|\btest(s|ed)?\b|\bcommit\b|\bsha\b|[\w./\\-]+:\d+|\bran\b|\bcommand\b", re.I)
PATH_RE = re.compile(r"`([^`\n]*[/\\.][^`\n]*)`")


def sections(text):
    out, cur = {}, None
    for line in text.split("\n"):
        m = re.match(r"^#{1,4}\s+(.*)", line)
        if m:
            cur = m.group(1).strip()
            out[cur] = []
        elif cur is not None:
            out[cur].append(line)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("handoff")
    ap.add_argument("--root")
    ap.add_argument("--max-words", type=int, default=600)
    a = ap.parse_args()
    try:
        text = open(a.handoff, encoding="utf-8").read()
    except OSError as e:
        print("Cannot read %s: %s" % (a.handoff, e))
        return 2
    secs = sections(text)
    fails, warns = [], []
    found = {}
    for key, pat in PARTS:
        for title in secs:
            if re.search(r"\b(%s)\b" % pat, title, re.I) and key not in found:
                found[key] = title
    for key, _ in PARTS:
        if key not in found:
            fails.append("missing part: %s" % key)
    if "decisions" in found:
        items = [l for l in secs[found["decisions"]] if re.match(r"^\s*([-*]|\d+\.)\s+\S", l)]
        if not items:
            fails.append("the decisions part has no items")
        for l in items:
            if not VERIFIED.search(l):
                fails.append("decision without a check (say how it was verified): %s" % l.strip()[:90])
    if "files" in found:
        body = "\n".join(secs[found["files"]])
        paths = PATH_RE.findall(body)
        if not paths:
            fails.append("the files part names no path in backticks")
        if a.root:
            for p in paths:
                if not os.path.exists(os.path.join(a.root, p.split(":")[0])):
                    fails.append("path does not exist under root: %s" % p)
    if "next" in found and not any(l.strip() for l in secs[found["next"]]):
        fails.append("the next step is empty")
    n = len(text.split())
    if n > a.max_words:
        warns.append("%d words, above %d: a handoff nobody reads in full is a second transcript" % (n, a.max_words))
    for w in warns:
        print("WARN  " + w)
    for f in fails:
        print("FAIL  " + f)
    print("\n%d words, %d FAIL, %d WARN" % (n, len(fails), len(warns)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
