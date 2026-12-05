#!/usr/bin/env python3
"""slack_calc.py: how much slack does a week (or a team, or an agent queue) have, and what does it cost to run it hot?

Standard library only (Python 3.8+). Read-only.

Usage:
    python slack_calc.py --capacity 40 --committed 38 [--cv 1.0] [--target 0.8]

Model: one server, random arrivals, work that comes in different sizes (M/G/1, Pollaczek-Khinchine).
Mean wait in the queue, in units of the average job length:  W = rho / (1 - rho) * (1 + cv^2) / 2
    rho = committed / capacity;  cv = standard deviation of job length / mean job length (1.0 = exponential, the M/M/1 case).
This is a picture of why the last few percent of load are expensive, not a forecast of your calendar:
a person's week is not a random queue. Use it to compare 80 % with 95 %, not to promise a number of days.
Exit code: 0 stable, 1 if rho >= 1 (the backlog grows without limit) or rho above the target, 2 for bad input.
"""
import argparse
import sys


def wait_multiple(rho, cv=1.0):
    if rho >= 1:
        return float("inf")
    return rho / (1.0 - rho) * (1.0 + cv * cv) / 2.0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--capacity", type=float, required=True, help="hours (or points, or jobs) you can really deliver per period")
    ap.add_argument("--committed", type=float, required=True, help="hours already promised or recurring in that period")
    ap.add_argument("--cv", type=float, default=1.0, help="variability of job size, 1.0 by default")
    ap.add_argument("--target", type=float, default=0.8, help="utilisation you want to stay under, 0.8 by default")
    a = ap.parse_args(argv)
    if a.capacity <= 0 or a.committed < 0 or a.cv < 0 or not 0 < a.target < 1:
        print("error: capacity must be > 0, committed >= 0, cv >= 0, 0 < target < 1", file=sys.stderr)
        return 2
    rho = a.committed / a.capacity
    print("utilisation rho = %.1f / %.1f = %.1f %%" % (a.committed, a.capacity, rho * 100))
    if rho >= 1:
        print("rho is 100 %% or more: the backlog grows without limit. Cut %.1f of %.1f to reach %.0f %%." % (
            a.committed - a.target * a.capacity, a.committed, a.target * 100))
        return 1
    w = wait_multiple(rho, a.cv)
    print("average wait in the queue = %.1f x the length of an average job (cv %.1f)" % (w, a.cv))
    print("\n  rho    wait (x job length)")
    for r in sorted({0.5, 0.7, 0.8, 0.9, 0.95, round(rho, 3)}):
        mark = "  <- you" if abs(r - rho) < 1e-9 or r == round(rho, 3) else ""
        print("  %3.0f %%   %6.1f%s" % (r * 100, wait_multiple(r, a.cv), mark))
    over = a.committed - a.target * a.capacity
    if over > 0:
        print("\nOver the %.0f %% target. Free %.1f to get to %.1f committed (wait %.1f x instead of %.1f x)." % (
            a.target * 100, over, a.target * a.capacity, wait_multiple(a.target, a.cv), w))
        return 1
    print("\nWithin the %.0f %% target, with %.1f of slack left." % (a.target * 100, a.capacity - a.committed))
    return 0


if __name__ == "__main__":
    sys.exit(main())
