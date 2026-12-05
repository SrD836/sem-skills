#!/usr/bin/env python3
"""upkeep_cost.py: the price of keeping things, not of getting them.

Standard library only (Python 3.8+). Read-only.

Usage:
    python upkeep_cost.py --years 5 --item "streaming:12:0" --item "side project:15:6" --item "second car:140:3"
    python upkeep_cost.py --years 3 --csv owned.csv      # columns: item, money_per_month, hours_per_month, [upfront]

Each item is name:money_per_month:hours_per_month (an optional fourth field is the upfront cost).
Prints per-item monthly and total cost over the horizon and the share of the total, plus the hours per week.
Money is in whatever currency you type; the script does not convert. Nothing is looked up: every number is yours.
"""
import argparse
import csv
import sys

WEEKS_PER_MONTH = 52.0 / 12.0


def parse_item(s):
    p = s.split(":")
    if len(p) not in (3, 4):
        raise ValueError("item must be name:money_per_month:hours_per_month[:upfront], got %r" % s)
    return p[0].strip(), float(p[1]), float(p[2]), float(p[3]) if len(p) == 4 else 0.0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--years", type=float, default=1.0)
    ap.add_argument("--item", action="append", default=[])
    ap.add_argument("--csv")
    a = ap.parse_args(argv)
    try:
        items = [parse_item(s) for s in a.item]
        if a.csv:
            with open(a.csv, newline="", encoding="utf-8-sig") as fh:
                for r in csv.DictReader(fh):
                    items.append((r["item"].strip(), float(r.get("money_per_month") or 0), float(r.get("hours_per_month") or 0),
                                  float(r.get("upfront") or 0)))
        if not items or a.years <= 0:
            raise ValueError("give at least one item and a positive --years")
    except (ValueError, KeyError, OSError) as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    months = a.years * 12
    total_money = sum(i[1] * months + i[3] for i in items)
    total_hours = sum(i[2] * months for i in items)
    print("%-24s %10s %9s %14s %7s" % ("item", "money/mo", "hours/mo", "money in %gy" % a.years, "share"))
    for n, m, h, u in sorted(items, key=lambda i: -(i[1] * months + i[3])):
        tot = m * months + u
        print("%-24s %10.2f %9.1f %14.2f %6.0f%%" % (n[:24], m, h, tot, 100 * tot / total_money if total_money else 0))
    print("\nTotal over %g years: money %.2f, time %.0f hours (%.1f h/week on average)." % (a.years, total_money, total_hours, sum(i[2] for i in items) / WEEKS_PER_MONTH))
    print("Monthly drip: money %.2f, time %.1f hours." % (sum(i[1] for i in items), sum(i[2] for i in items)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
