#!/usr/bin/env python3
"""gate_check.py: lint a written delegation sheet for the parts that make hand-overs fail.

Standard library only (Python 3.8+). Read-only.

Usage:
    python gate_check.py sheet.md [--allowed references/allowed_figures.txt]

The sheet is the output of the semmetis skill (see references/worksheets.md, "Delegation sheet"). The checks
look for headings and columns by name: keep "Delegate", "Drive", "By hand", "Alarms", "Calibration", "Reviews",
"Limits", and in the Delegate table the columns task, check, metric, rollback and owner.
Checks (each prints PASS or FAIL):
  1  all seven sections are present
  2  every Delegate row has a deterministic check (a test, type check, schema, replay, shadow run...); "looks good",
     "review", "agent says" or "spot check" do not count
  3  every Delegate row has a metric the human reads directly, not "agent report"
  4  every Delegate row has a rollback (revert, restore, flag, redeploy...)
  5  every row of Delegate, Drive and By hand has a person as owner, not "team", "everyone", "agent" or blank
  6  a "Hand floor" line with a number of hours or minutes
  7  an "Author model" line and a "Reviewer model" line that differ
  8  no promises ("guarantee", "never fails", "risk-free", "will save N hours")
  9  every percentage or multiplier is in the allowed-figures file or marked "(my estimate)" or "(your data)"
Exit code: 0 all pass, 1 any fail, 2 input error.
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_ALLOWED = os.path.join(os.path.dirname(HERE), "references", "allowed_figures.txt")
SECTIONS = ["delegate", "drive", "by hand", "alarms", "calibration", "reviews", "limits"]
VAGUE = ["looks good", "look good", "review", "reviewed", "agent says", "agent report", "spot check", "spot-check",
         "manual", "tbd", "n/a", "none", "same agent", "trust", "i will check", "we will check", "ok"]
CHECK_HINT = ["test", "type check", "typecheck", "mypy", "lint", "assert", "schema", "checksum", "diff against", "hash",
              "contract", "property", "golden", "snapshot", "held-out", "hold-out", "holdout", "replay", "shadow",
              "canary", "compile", "build", "benchmark", "regression", "e2e", "ci ", "validator", "validation"]
ROLLBACK_HINT = ["revert", "rollback", "roll back", "restore", "backup", "undo", "flag", "redeploy", "snapshot", "git reset", "feature toggle"]
BAD_OWNER = {"", "team", "the team", "everyone", "everybody", "all", "agent", "the agent", "ai", "nobody", "tbd", "n/a", "none"}
PROMISE = re.compile(r"\b(guarantee[sd]?|never fails?|cannot fail|risk-free|zero risk|will save\s+\d|saves?\s+\d+\s*(hours|h)\b|foolproof)\b", re.I)
PERCENT = re.compile(r"(\d+(?:\.\d+)?)\s?(%|x\b|×)")


def sections(text):
    out, cur = {}, None
    for line in text.splitlines():
        m = re.match(r"^\s{0,3}#{1,4}\s+(.*?)\s*#*\s*$", line)
        if m:
            cur = m.group(1).strip().lower()
            out[cur] = []
        elif cur is not None:
            out[cur].append(line)
    return {k: "\n".join(v) for k, v in out.items()}


def find(secs, word):
    for k, v in secs.items():
        if word in k:
            return v
    return None


def table(body):
    """Return (header cells lower-cased, list of row dicts)."""
    rows = []
    for line in (body or "").splitlines():
        if line.strip().startswith("|") and not re.match(r"^\s*\|[\s:\-|]+\|\s*$", line):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    if not rows:
        return [], []
    head = [h.lower() for h in rows[0]]
    return head, [dict(zip(head, r)) for r in rows[1:]]


def col(row, name):
    for k, v in row.items():
        if name in k:
            return v
    return ""


def has_vague(cell):
    """True for an empty or empty-sounding cell: a bare "looks good", "review", "none"... or "agent report"."""
    c = re.sub(r"[^\w\s/-]", "", cell.lower()).strip()
    return c in VAGUE or "agent report" in c or "agent says" in c or "reported by the agent" in c


def run(text, allowed):
    secs = sections(text)
    res = []

    def add(n, ok, msg):
        res.append((n, ok, msg))

    missing = [s for s in SECTIONS if find(secs, s) is None]
    add(1, not missing, "missing sections: " + ", ".join(missing) if missing else "all seven sections present")

    _, drows = table(find(secs, "delegate"))
    drows = [r for r in drows if any(v for v in r.values())]
    if not drows:
        for n in (2, 3, 4):
            add(n, False, "no rows in the Delegate table")
    else:
        bad = [col(r, "task") for r in drows if not any(h in col(r, "check").lower() + " " for h in CHECK_HINT)]
        add(2, not bad, "no deterministic check for: " + "; ".join(bad) if bad else "every row has a deterministic check")
        bad = [col(r, "task") for r in drows if not col(r, "metric").strip() or has_vague(col(r, "metric"))]
        add(3, not bad, "no metric the human reads for: " + "; ".join(bad) if bad else "every row has a metric")
        bad = [col(r, "task") for r in drows if not any(h in col(r, "rollback").lower() for h in ROLLBACK_HINT)]
        add(4, not bad, "no rollback for: " + "; ".join(bad) if bad else "every row has a rollback")

    bad = []
    for key in ("delegate", "drive", "by hand"):
        _, rows = table(find(secs, key))
        for r in rows:
            if not any(r.values()):
                continue
            if col(r, "owner").strip().lower() in BAD_OWNER:
                bad.append("%s: %s" % (key, col(r, "task") or "(row)"))
    add(5, not bad, "owner is not a person for: " + "; ".join(bad) if bad else "every row has a named owner")

    m = re.search(r"hand floor[^\n]*?(\d+(?:\.\d+)?)\s*(hours?|hrs?|h|minutes?|mins?)\b", text, re.I)
    add(6, bool(m), "hand floor: %s %s" % (m.group(1), m.group(2)) if m else "no 'Hand floor' line with a number of hours or minutes")

    am = re.search(r"author model\s*:\s*([^\n]+)", text, re.I)
    rm = re.search(r"reviewer model\s*:\s*([^\n]+)", text, re.I)
    if not am or not rm:
        add(7, False, "needs an 'Author model:' line and a 'Reviewer model:' line")
    else:
        a = re.sub(r"\(.*?\)", "", am.group(1)).strip().lower()
        r = re.sub(r"\(.*?\)", "", rm.group(1)).strip().lower()
        add(7, a != r and "same" not in r and bool(a) and bool(r), "author %s, reviewer %s" % (a, r))

    pm = PROMISE.search(text)
    add(8, not pm, "promise found: '%s'" % pm.group(0) if pm else "no promises")

    bad = []
    for line in text.splitlines():
        for m in PERCENT.finditer(line):
            num = m.group(1)
            if num in allowed or "my estimate" in line.lower() or "your data" in line.lower():
                continue
            bad.append("%s%s" % (num, m.group(2)))
    add(9, not bad, "unsourced figures: " + ", ".join(sorted(set(bad))) if bad else "every figure is allowed or marked")
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("sheet")
    ap.add_argument("--allowed", default=DEFAULT_ALLOWED)
    a = ap.parse_args(argv)
    try:
        with open(a.sheet, encoding="utf-8") as fh:
            text = fh.read()
        allowed = set()
        if os.path.exists(a.allowed):
            with open(a.allowed, encoding="utf-8") as fh:
                allowed = {l.strip() for l in fh if l.strip() and not l.startswith("#")}
    except OSError as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    res = run(text, allowed)
    for n, ok, msg in res:
        print("%d %s  %s" % (n, "PASS" if ok else "FAIL", msg))
    fails = sum(1 for _, ok, _ in res if not ok)
    print("%d of %d checks pass" % (len(res) - fails, len(res)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
