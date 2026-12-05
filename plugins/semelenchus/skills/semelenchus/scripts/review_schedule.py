#!/usr/bin/env python3
"""Review dates for things you must still remember on a given day. Standard library only.

Usage:
  python review_schedule.py --start 2026-12-05 --test 2026-12-26
  python review_schedule.py --days 21 --json
  python review_schedule.py --start 2026-12-05 --test 2026-12-26 --post-default

The gap between reviews follows Cepeda and others (2008): the best gap grows with the time
until you need the knowledge. Measured as a share of that time it fell from about 20-40 %
of a 1-week delay to about 5-10 % of a 1-year delay. Between those two points this script
interpolates on a log scale. That interpolation is an assumption, not a result of the study,
and the study used facts taught to adults in the lab, so for skills treat the output as a
starting point to adjust with your own ledger.

Equal gaps are used on purpose: Karpicke and Roediger (2007) found equal spacing gave better
retention after 2 days than expanding spacing. --post-default prints the 1, 3, 7 day schedule
the Semanalia post describes, for comparison.
"""
import argparse
import json
import math
import sys
from datetime import date, timedelta

# (share of the delay, low / mid / high) at 7 days and at 365 days, from Cepeda et al. (2008).
AT_7 = {"low": 0.20, "mid": 0.30, "high": 0.40}
AT_365 = {"low": 0.05, "mid": 0.075, "high": 0.10}


def share(days, which):
    """Share of the retention interval to use as the gap, for a delay of `days` days."""
    if days <= 7:
        return AT_7[which]
    if days >= 365:
        return AT_365[which]
    t = math.log(days / 7.0) / math.log(365.0 / 7.0)
    return AT_7[which] + (AT_365[which] - AT_7[which]) * t


def gaps(days):
    out = {}
    for which in ("low", "mid", "high"):
        out[which] = max(1, int(round(share(days, which) * days)))
    return out


def plan(days, start=None):
    g = gaps(days)
    gap = g["mid"]
    offsets = []
    d = gap
    while d < days:
        offsets.append(d)
        d += gap
    result = {
        "days_until_needed": days,
        "gap_days": gap,
        "gap_range_days": [g["low"], g["high"]],
        "review_day_offsets": offsets,
        "note": "Equal gaps. Re-do an item the next day if you got it wrong. Adjust with your own ledger.",
    }
    if start:
        result["review_dates"] = [(start + timedelta(days=o)).isoformat() for o in offsets]
        result["needed_on"] = (start + timedelta(days=days)).isoformat()
    return result


def post_default(days, start=None):
    offs = [o for o in (1, 3, 7) if o < days]
    r = {"offsets": offs}
    if start:
        r["dates"] = [(start + timedelta(days=o)).isoformat() for o in offs]
    return r


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--start", help="first study day, YYYY-MM-DD")
    ap.add_argument("--test", help="day you need the knowledge, YYYY-MM-DD")
    ap.add_argument("--days", type=int, help="days from first study to the day you need it (instead of dates)")
    ap.add_argument("--post-default", action="store_true", help="also print the 1, 3, 7 day schedule")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    start = None
    if a.start and a.test:
        try:
            start = date.fromisoformat(a.start)
            days = (date.fromisoformat(a.test) - start).days
        except ValueError:
            sys.exit("dates must be YYYY-MM-DD")
    elif a.days is not None:
        days = a.days
        if a.start:
            try:
                start = date.fromisoformat(a.start)
            except ValueError:
                sys.exit("dates must be YYYY-MM-DD")
    else:
        sys.exit("give --start and --test, or --days")
    if days < 2:
        sys.exit("less than 2 days: no spacing is possible, do one cold recall now and one tomorrow morning")
    p = plan(days, start)
    if a.post_default:
        p["post_default_1_3_7"] = post_default(days, start)
    if a.json:
        print(json.dumps(p, indent=2))
        return 0
    print("Days until you need it: %d" % days)
    print("Gap between reviews: %d days (range %d to %d)" % (p["gap_days"], p["gap_range_days"][0], p["gap_range_days"][1]))
    if p["review_day_offsets"]:
        shown = p.get("review_dates") or ["day %d" % o for o in p["review_day_offsets"]]
        print("Reviews: " + ", ".join(shown))
    else:
        print("Reviews: none fit before the date; do one cold recall the day before.")
    if a.post_default:
        pd = p["post_default_1_3_7"]
        print("Post default (1, 3, 7): " + ", ".join(pd.get("dates") or ["day %d" % o for o in pd["offsets"]]))
    print(p["note"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
