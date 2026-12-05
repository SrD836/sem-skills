#!/usr/bin/env python3
"""Review the four-week test: totals per week, the stop rule, and what the numbers cannot show.

Usage:
  python test_review.py log.csv
  python test_review.py log.csv --min-shipped 3 --min-pass-rate 0.5 --min-weeks 4

Log: one row per week with a header:
  week,shipped,passed_dm,quotes_added,reruns,pillar_done,minutes_used
  shipped        posts published that week
  passed_dm      how many of them passed your own "who would DM this?" check before publishing
  quotes_added   quote posts that added a number, an example or a disagreement
  reruns         old ideas posted again with a new first line
  pillar_done    1 if a pillar piece was published, else 0
  minutes_used   minutes you actually spent

Stop rule (written as numbers, so you cannot move it afterwards). Default: after 4 weeks, if fewer
than 50 percent of shipped posts passed the DM check, or fewer than 3 posts a week were shipped, the
plan is not working as a routine: cut it back to short posts and quotes and review again.
It judges inputs you control. It does not say why a post did or did not spread. Standard library only.
"""
import argparse
import csv
import sys

COLS = ["week", "shipped", "passed_dm", "quotes_added", "reruns", "pillar_done", "minutes_used"]


def read(path):
    rows = []
    with open(path, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            try:
                rows.append({c: int(r[c]) for c in COLS})
            except (KeyError, ValueError) as e:
                raise ValueError("bad row %r: %s" % (r, e))
    if not rows:
        raise ValueError("empty log")
    for r in rows:
        if r["passed_dm"] > r["shipped"]:
            raise ValueError("week %d: passed_dm exceeds shipped" % r["week"])
    return sorted(rows, key=lambda r: r["week"])


def evaluate(rows, min_shipped, min_pass_rate, min_weeks):
    shipped = sum(r["shipped"] for r in rows)
    passed = sum(r["passed_dm"] for r in rows)
    rate = passed / shipped if shipped else 0.0
    per_week = shipped / len(rows)
    out = {"weeks": len(rows), "shipped": shipped, "passed_dm": passed, "pass_rate": round(rate, 3),
           "shipped_per_week": round(per_week, 2), "quotes_added": sum(r["quotes_added"] for r in rows),
           "reruns": sum(r["reruns"] for r in rows), "pillars": sum(r["pillar_done"] for r in rows),
           "minutes": sum(r["minutes_used"] for r in rows)}
    if len(rows) < min_weeks:
        out["decision"] = "KEEP GOING"
        out["why"] = "only %d of %d weeks logged; the stop rule applies at week %d" % (len(rows), min_weeks, min_weeks)
    elif rate < min_pass_rate or per_week < min_shipped:
        out["decision"] = "STOP AND CUT BACK"
        out["why"] = "pass rate %.0f%% (needs %.0f%%) and %.1f posts a week (needs %d)" % (rate * 100, min_pass_rate * 100, per_week, min_shipped)
    else:
        out["decision"] = "CONTINUE FOR 4 MORE WEEKS"
        out["why"] = "pass rate %.0f%% (needs %.0f%%) and %.1f posts a week (needs %d)" % (rate * 100, min_pass_rate * 100, per_week, min_shipped)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("log")
    ap.add_argument("--min-shipped", type=int, default=3)
    ap.add_argument("--min-pass-rate", type=float, default=0.5)
    ap.add_argument("--min-weeks", type=int, default=4)
    a = ap.parse_args()
    try:
        rows = read(a.log)
    except (OSError, ValueError) as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    res = evaluate(rows, a.min_shipped, a.min_pass_rate, a.min_weeks)
    print("| Week | Shipped | Passed DM check | Quotes with an addition | Reruns | Pillar | Minutes |")
    print("|---|---|---|---|---|---|---|")
    for r in rows:
        print("| %d | %d | %d | %d | %d | %d | %d |" % tuple(r[c] for c in COLS))
    print("\nTotals: %(shipped)d shipped, %(passed_dm)d passed (%(pass_rate).0f%%), %(quotes_added)d quotes with an addition, %(reruns)d reruns, %(pillars)d pillar pieces, %(minutes)d minutes." % dict(res, pass_rate=res["pass_rate"] * 100))
    print("Decision: %s (%s)." % (res["decision"], res["why"]))
    print("This judges your inputs. It cannot show why a post spread or did not.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
