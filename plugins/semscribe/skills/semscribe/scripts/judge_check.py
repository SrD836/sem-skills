#!/usr/bin/env python3
"""Check a model judge against your own grading before you trust it.

Input: a CSV with the columns  case,human,judge  where human and judge are PASS or FAIL
(1 and 0 also work). Grade at least 10 results yourself, in the same checks the judge uses.

  python judge_check.py judge_vs_human.csv
  python judge_check.py judge_vs_human.csv --need 0.8

Prints the share of cases where both agree, Cohen's kappa (agreement beyond chance), how many times the
judge was easier or stricter than you, and the cases to read again. The default bar is 80 % agreement
and a kappa of at least 0.4: both are working rules, not standards. With 10 cases one disagreement
moves agreement by 10 points, so treat the numbers as a prompt to read the disagreements.
Exit code 0 when the bar is met, 1 when it is not, 2 on bad input. Standard library only.
"""
import argparse
import csv
import sys


def norm(v):
    v = str(v).strip().upper()
    if v in ("PASS", "1", "YES", "TRUE"):
        return 1
    if v in ("FAIL", "0", "NO", "FALSE"):
        return 0
    raise ValueError(v)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--need", type=float, default=0.8, help="minimum share of agreement (default 0.8)")
    ap.add_argument("--min-kappa", type=float, default=0.4)
    a = ap.parse_args()
    rows = []
    try:
        with open(a.csv, newline="", encoding="utf-8") as fh:
            reader = csv.DictReader(fh)
            if not reader.fieldnames or not {"case", "human", "judge"} <= set(reader.fieldnames):
                raise ValueError("columns case,human,judge are required")
            for r in reader:
                rows.append((r["case"], norm(r["human"]), norm(r["judge"])))
    except (OSError, ValueError) as e:
        print("judge_check.py: %s" % e, file=sys.stderr)
        sys.exit(2)
    n = len(rows)
    if n == 0:
        print("judge_check.py: no rows", file=sys.stderr)
        sys.exit(2)
    agree = sum(h == j for _, h, j in rows)
    po = agree / n
    ph = sum(h for _, h, _ in rows) / n
    pj = sum(j for _, _, j in rows) / n
    pe = ph * pj + (1 - ph) * (1 - pj)
    kappa = 1.0 if pe == 1 else (po - pe) / (1 - pe)
    easier = [c for c, h, j in rows if h == 0 and j == 1]
    stricter = [c for c, h, j in rows if h == 1 and j == 0]
    print("%d cases: agreement %d of %d (%.0f %%), kappa %.2f" % (n, agree, n, po * 100, kappa))
    print("judge easier than you (you FAIL, judge PASS): %d %s" % (len(easier), easier))
    print("judge stricter than you (you PASS, judge FAIL): %d %s" % (len(stricter), stricter))
    if n < 10:
        print("Only %d cases: grade at least 10 before trusting any number here." % n)
    ok = po >= a.need and kappa >= a.min_kappa and n >= 10
    if len(easier) > len(stricter):
        print("The judge leans easy. Add 'If you are unsure, it is a FAIL' and a quoted failure example to the rubric.")
    print("Result: " + ("the judge matches you well enough to use" if ok else "rewrite the rubric, read the disagreements, grade again"))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
