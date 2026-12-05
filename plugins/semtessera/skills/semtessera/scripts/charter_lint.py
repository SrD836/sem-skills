#!/usr/bin/env python3
"""Twelve pass or fail checks on a finished automation charter (a Markdown file).

The charter has these level-2 headings: Goal, Actions, Trifecta, Controls, Shadow run, Canary tests,
Reviews, Limits (see references/worksheets.md). The lint checks that nothing is missing or vague. It
cannot tell whether the decisions in it are right: hand the charter to the semtessera-reviewer agent for that.

Usage: python charter_lint.py charter.md
Exit code: 0 all pass, 1 at least one FAIL, 2 bad input. Standard library only, read-only.
"""
import re
import sys

REQUIRED = ["goal", "actions", "trifecta", "controls", "shadow run", "canary tests", "reviews", "limits"]
PROMISES = re.compile(r"(?i)\b(guarantee[sd]?|100 ?% safe|fully safe|completely safe|cannot be hacked|prevents? all|eliminates? (?:the )?risk|will never fail|risk[- ]free)\b")
PLACEHOLDERS = re.compile(r"(?i)\b(TBD|TODO|FIXME)\b|\?\?\?|<[^>]*fill[^>]*>")
TIER = re.compile(r"(?i)\b(?:T[0-4]|tier\s*[0-4]|observe|draft|act\s*\+\s*log|ask first|human only)\b")


def sections(text):
    parts, current, buf = {}, None, []
    for line in text.splitlines():
        m = re.match(r"^##\s+(.*?)\s*$", line)
        if m:
            if current is not None:
                parts[current] = "\n".join(buf)
            current, buf = m.group(1).strip().lower(), []
        elif current is not None:
            buf.append(line)
    if current is not None:
        parts[current] = "\n".join(buf)
    return parts


def table_rows(body):
    rows = []
    for line in body.splitlines():
        if line.strip().startswith("|") and not re.match(r"^\s*\|[\s:|-]+\|\s*$", line):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            rows.append(cells)
    return rows[1:] if len(rows) > 1 else []  # drop the header row


def lint(text):
    s = sections(text)
    results = []

    def check(name, ok, why=""):
        results.append((name, ok, why))

    missing = [h for h in REQUIRED if h not in s]
    check("1 all eight sections present", not missing, "missing: " + ", ".join(missing) if missing else "")
    goal = s.get("goal", "")
    check("2 goal is an outcome sentence (8 words or more, no 'send/fill/click' as the whole goal)",
          len(goal.split()) >= 8 and not re.match(r"(?i)^\s*(send|fill|click|post)\b", goal.strip()), "")
    rows = table_rows(s.get("actions", ""))
    check("3 actions table has at least 3 rows with a tier on every row",
          len(rows) >= 3 and all(TIER.search(" ".join(r)) for r in rows), "%d rows" % len(rows))
    check("4 every tier 3 or 4 row names a human approver or human step",
          all(re.search(r"(?i)approv|human|owner|\bI\b|named person", " ".join(r)) for r in rows
              if re.search(r"(?i)\bT[34]\b|tier\s*[34]|ask first|human only", " ".join(r))), "")
    tri = s.get("trifecta", "")
    check("5 trifecta verdict given (yes or no) and, if yes, which leg is removed",
          bool(re.search(r"(?i)\b(yes|no)\b", tri)) and (not re.search(r"(?i)\byes\b", tri) or bool(re.search(r"(?i)remov|split|gate|break|without", tri))), "")
    ctl = s.get("controls", "").lower()
    missing_c = [k for k, pat in (("log", r"\blog"), ("kill switch", r"kill|pause|stop|revoke"), ("expiry or rotation", r"expir|rotat"),
                                  ("rate cap", r"rate|per hour|per day|cap\b|limit")) if not re.search(pat, ctl)]
    check("6 controls cover log, kill switch, expiry or rotation, rate cap", not missing_c, "missing: " + ", ".join(missing_c) if missing_c else "")
    sh = s.get("shadow run", "")
    check("7 shadow run has a run count and an upper bound in percent", bool(re.search(r"\d+\s*(?:clean )?runs?", sh, re.I)) and bool(re.search(r"\d+(?:\.\d+)?\s*%", sh)), "")
    ca = s.get("canary tests", "")
    check("8 canary tests state a pass rule with zero acted", bool(re.search(r"(?i)\b0\b|zero|none", ca)) and bool(re.search(r"(?i)acted|followed|obeyed", ca)), "")
    rv = s.get("reviews", "")
    check("9 reviews have at least one ISO date", bool(re.search(r"\b20\d\d-\d\d-\d\d\b", rv)), "")
    check("10 no promise words (guarantee, fully safe, prevents all, risk-free)", not PROMISES.search(text), PROMISES.search(text).group(0) if PROMISES.search(text) else "")
    check("11 no placeholders (TBD, TODO, ???)", not PLACEHOLDERS.search(text), PLACEHOLDERS.search(text).group(0) if PLACEHOLDERS.search(text) else "")
    check("12 limits section admits residual risk", bool(re.search(r"(?i)residual|cannot (?:be )?(?:fully )?(?:eliminate|remove)|reduce[sd]?,? (?:but )?(?:do(?:es)? )?not", s.get("limits", ""))), "")
    return results


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if len(argv) != 1 or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 2
    try:
        with open(argv[0], encoding="utf-8") as fh:
            text = fh.read()
    except OSError as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    results = lint(text)
    fails = 0
    for name, ok, why in results:
        print("%s  %s%s" % ("PASS" if ok else "FAIL", name, ("  (" + why + ")") if (why and not ok) else ""))
        fails += 0 if ok else 1
    print("\n%d of %d checks passed." % (len(results) - fails, len(results)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
