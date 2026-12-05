#!/usr/bin/env python3
"""How sure you felt against how you did. Standard library only.

Reads the ledger of ledger.py (columns date,item,kind,result,confidence,fix) or any CSV with the
columns `confidence` (0-100, what you expected to score before the attempt) and `result`
(ok | partial | wrong). Rows without a confidence value are skipped.

  python calibrate.py ledger.csv [--sure 80]

Prints the mean confidence, the share of ok results, the gap between the two, and the items you
were sure about and missed. Rozenblit and Keil (2002) and Roediger and Karpicke (2006) found that
people feel they know more than they can show, and that rereading raised confidence more than
retention. A positive gap here is that effect in your own data. It is a mirror, not a diagnosis:
with fewer than 10 rated attempts the numbers move a lot.
"""
import argparse
import csv
import sys

SCORE = {"ok": 1.0, "partial": 0.5, "wrong": 0.0}


def analyse(rows, sure=80):
    rated = []
    for r in rows:
        c = (r.get("confidence") or "").strip()
        res = (r.get("result") or "").strip().lower()
        if c == "" or res not in SCORE:
            continue
        try:
            conf = float(c)
        except ValueError:
            continue
        if not 0 <= conf <= 100:
            continue
        rated.append((r.get("item", ""), conf, SCORE[res], res))
    if not rated:
        return None
    n = len(rated)
    mean_conf = sum(c for _, c, _, _ in rated) / n
    mean_score = 100.0 * sum(s for _, _, s, _ in rated) / n
    missed = [(i, c) for i, c, s, res in rated if c >= sure and res == "wrong"]
    return {
        "n": n,
        "mean_confidence": round(mean_conf, 1),
        "mean_score": round(mean_score, 1),
        "gap": round(mean_conf - mean_score, 1),
        "sure_and_wrong": missed,
        "sure_count": sum(1 for _, c, _, _ in rated if c >= sure),
    }


def verdict(r):
    g = r["gap"]
    if r["n"] < 10:
        base = "Only %d rated attempts: read this as a first hint." % r["n"]
    else:
        base = ""
    if g >= 15:
        msg = "You expect clearly more than you deliver. Do cold recall before any rereading, and rate again."
    elif g <= -15:
        msg = "You deliver clearly more than you expect. Lengthen the gaps and try harder items."
    else:
        msg = "Confidence and results are within 15 points of each other."
    return (base + " " + msg).strip()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("csv")
    ap.add_argument("--sure", type=int, default=80, help="confidence that counts as 'sure' (default 80)")
    a = ap.parse_args(argv)
    try:
        with open(a.csv, newline="", encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
    except OSError as e:
        sys.exit(str(e))
    r = analyse(rows, a.sure)
    if not r:
        sys.exit("no rows with both confidence and result")
    print("rated attempts: %d" % r["n"])
    print("mean confidence: %.1f   mean score: %.1f   gap: %+.1f points" % (r["mean_confidence"], r["mean_score"], r["gap"]))
    print("sure (>= %d) and wrong: %d of %d sure attempts" % (a.sure, len(r["sure_and_wrong"]), r["sure_count"]))
    for item, c in r["sure_and_wrong"]:
        print("  - %s (confidence %d)" % (item, c))
    print(verdict(r))
    return 0


if __name__ == "__main__":
    sys.exit(main())
