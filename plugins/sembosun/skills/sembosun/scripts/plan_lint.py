#!/usr/bin/env python3
"""plan_lint.py: check a written maintenance sheet for the parts that make plans fail.

Standard library only (Python 3.8+). Read-only.

Usage:
    python plan_lint.py sheet.md [--allowed references/allowed_figures.txt]

The sheet is the one-page output of the sembosun skill (see references/worksheets.md, "Maintenance sheet"). The checks look for
headings and fields by name, so keep the headings: "Maintain", "Let rot", "Budget", "Pre-mortem", "Reviews".
Checks (each prints PASS or FAIL):
  1  a Maintain section with at least one row
  2  every Maintain row has a cadence, a dose, an owner and a floor (the smallest version for a bad week)
  3  a Let rot section naming at least one item and a revisit date
  4  a Budget section with hours per week and a utilisation figure at or under 80 %
  5  a Reviews section with a date for reviewing the checklists, automations or agents themselves, and a rule for deleting items
  6  a Pre-mortem section with at least three reasons, at least one about upkeep
  7  every percentage in the sheet is either in the allowed-figures file, marked "(your data)" or "(my estimate)", or is a utilisation figure
Exit code: 0 all pass, 1 any fail, 2 input error.
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_ALLOWED = os.path.join(os.path.dirname(HERE), "references", "allowed_figures.txt")


def sections(text):
    """Split on markdown headings; key is the lower-cased heading text."""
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


def table_rows(body):
    rows = []
    for line in body.splitlines():
        if line.strip().startswith("|") and not re.match(r"^\s*\|[\s:\-|]+\|\s*$", line):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            rows.append(cells)
    return rows[1:] if rows else []  # drop header


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("sheet")
    ap.add_argument("--allowed", default=DEFAULT_ALLOWED)
    a = ap.parse_args(argv)
    try:
        text = open(a.sheet, encoding="utf-8").read()
    except OSError as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    allowed = set()
    if os.path.exists(a.allowed):
        for line in open(a.allowed, encoding="utf-8"):
            line = line.split("#")[0].strip()
            if line:
                allowed.add(line)
    secs = sections(text)
    results = []

    def check(n, ok, msg):
        results.append((n, ok, msg))

    m = find(secs, "maintain")
    rows = table_rows(m) if m else []
    check(1, bool(rows), "Maintain section with at least one table row")
    m_header = None
    if m:
        hl = [l for l in m.splitlines() if l.strip().startswith("|")]
        m_header = [c.strip().lower() for c in hl[0].strip().strip("|").split("|")] if hl else []
    need = ["cadence", "dose", "owner", "floor"]
    if rows and m_header:
        miss_cols = [w for w in need if not any(w in h for h in m_header)]
        empty = [r[0] for r in rows if any(not c.strip() or c.strip() in "-?" for c in r)]
        check(2, not miss_cols and not empty, "every Maintain row has cadence, dose, owner, floor" +
              ("" if not miss_cols else " (missing columns: %s)" % ", ".join(miss_cols)) +
              ("" if not empty else " (blank cells in: %s)" % ", ".join(empty)))
    else:
        check(2, False, "every Maintain row has cadence, dose, owner, floor (no table found)")
    lr = find(secs, "let rot")
    check(3, bool(lr and re.search(r"[A-Za-z]{3,}", lr) and re.search(r"\d{4}-\d{2}-\d{2}|every \d+|quarter|month|year", lr, re.I)),
          "Let rot section names items and a revisit date")
    bu = find(secs, "budget")
    ok4 = False
    if bu:
        hrs = re.search(r"(\d+(?:[.,]\d+)?)\s*(?:h|hours?)\b", bu, re.I)
        ut = re.search(r"(\d+(?:[.,]\d+)?)\s*%", bu)
        ok4 = bool(hrs and ut and float(ut.group(1).replace(",", ".")) <= 80)
    check(4, ok4, "Budget section with hours per week and utilisation at or under 80 %")
    rv = find(secs, "review")
    check(5, bool(rv and re.search(r"\d{4}-\d{2}-\d{2}", rv) and re.search(r"delet|remove|cross out|drop|prune", rv, re.I)),
          "Reviews section with a dated review of the system itself and a deletion rule")
    pm = find(secs, "pre-mortem") or find(secs, "premortem")
    reasons = [l for l in (pm or "").splitlines() if re.match(r"^\s*(?:[-*]|\d+[.)])\s+\S", l)]
    upkeep_words = re.compile(r"mainten|upkeep|follow[- ]?through|renew|update|forgot|bored|time to keep|support|decay|drift", re.I)
    check(6, len(reasons) >= 3 and any(upkeep_words.search(r) for r in reasons), "Pre-mortem with 3+ reasons, at least one about upkeep")
    bad = []
    for line in text.splitlines():
        for pm_ in re.finditer(r"(\d+(?:[.,]\d+)?)\s*%", line):
            val = pm_.group(1).replace(",", ".")
            if val in allowed or re.search(r"your data|my estimate|utili[sz]ation|rho", line, re.I):
                continue
            bad.append("%s %% in: %s" % (val, line.strip()[:70]))
    check(7, not bad, "every percentage is allowed, marked as your data or an estimate, or a utilisation figure" +
          ("" if not bad else " -> " + "; ".join(bad[:3])))
    for n, ok, msg in results:
        print("%d  %s  %s" % (n, "PASS" if ok else "FAIL", msg))
    fails = sum(1 for _, ok, _ in results if not ok)
    print("\n%d of %d checks passed." % (len(results) - fails, len(results)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
