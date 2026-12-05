#!/usr/bin/env python3
"""Hours of input against attempts and corrections. Standard library only.

  python diagnose.py --hours 60 --weeks 12 --attempts 6 --corrections 4 [--target 12]

`hours` is time spent watching, reading, listening or tapping through answer options.
`attempts` is the number of times you tried the real thing (spoke, wrote, built, sold, sparred).
`corrections` is how many of those showed you something you got wrong and fixed.

It prints hours per week, attempts and corrections per week, corrections per 10 hours, and the
share of weeks the rule of thumb would have been met. The target of 12 corrections a week comes from
the post that inspired this skill ("barely a dozen real corrections in a week"). It is the author's
rule of thumb and has not been tested: use it as a starting point and change it with your own ledger.
"""
import argparse
import sys


def diagnose(hours, weeks, attempts, corrections, target=12):
    if weeks <= 0:
        raise ValueError("weeks must be positive")
    if hours < 0 or attempts < 0 or corrections < 0:
        raise ValueError("values cannot be negative")
    if corrections > attempts:
        raise ValueError("corrections cannot exceed attempts")
    per_week = corrections / weeks
    out = {
        "hours_per_week": round(hours / weeks, 1),
        "attempts_per_week": round(attempts / weeks, 1),
        "corrections_per_week": round(per_week, 1),
        "corrections_per_10_hours": round(10.0 * corrections / hours, 1) if hours else None,
        "target_per_week": target,
    }
    if per_week >= target:
        out["reading"] = "At or above the rule of thumb. Check the cold-recall rate before you call it learning."
    elif per_week == 0:
        out["reading"] = "No corrections at all: this is input, not practice."
    else:
        out["reading"] = "Below the rule of thumb: most of the time is input. Move hours from input to attempts before adding hours."
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--hours", type=float, required=True)
    ap.add_argument("--weeks", type=float, required=True)
    ap.add_argument("--attempts", type=int, required=True)
    ap.add_argument("--corrections", type=int, required=True)
    ap.add_argument("--target", type=int, default=12)
    a = ap.parse_args(argv)
    try:
        r = diagnose(a.hours, a.weeks, a.attempts, a.corrections, a.target)
    except ValueError as e:
        sys.exit(str(e))
    print("hours per week: %s" % r["hours_per_week"])
    print("attempts per week: %s   corrections per week: %s (rule of thumb: %d)" % (r["attempts_per_week"], r["corrections_per_week"], r["target_per_week"]))
    if r["corrections_per_10_hours"] is not None:
        print("corrections per 10 hours of input: %s" % r["corrections_per_10_hours"])
    print(r["reading"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
