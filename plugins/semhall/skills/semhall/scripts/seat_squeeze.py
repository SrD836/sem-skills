#!/usr/bin/env python3
"""seat_squeeze.py: what happens to per-seat revenue when agents do part of the work that seats were bought for.

Standard library only (Python 3.8+). Read-only.

Usage:
    python seat_squeeze.py --price 100 --seats-before 30 --seats-after 1 [--agents 5] [--customers 400] [--adoption 100]
                           [--tasks-per-month 9000] [--currency "$"]

Arithmetic (per customer, per month):
    before = price x seats_before
    after  = price x seats_after
    change = after / before - 1
With --adoption A (percent of customers that make the cut) the blended change is A/100 x change.
With --agents N: the usage price per agent that keeps revenue flat is (before - after) / N.
With --tasks-per-month T: the price per task that keeps revenue flat is before / T.
The numbers are scenarios built from the user's inputs; they are not forecasts of any real company.
Exit code: 0 ok, 2 bad input.
"""
import argparse
import sys


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--price", type=float, required=True, help="price per seat per month")
    ap.add_argument("--seats-before", type=float, required=True)
    ap.add_argument("--seats-after", type=float, required=True)
    ap.add_argument("--agents", type=float, default=None, help="agents that replace the cut seats")
    ap.add_argument("--customers", type=float, default=None)
    ap.add_argument("--adoption", type=float, default=100.0, help="percent of customers that make the cut, 100 by default")
    ap.add_argument("--tasks-per-month", type=float, default=None, help="tasks the cut seats used to do each month")
    ap.add_argument("--currency", default="$")
    a = ap.parse_args(argv)
    if a.price < 0 or a.seats_before <= 0 or a.seats_after < 0 or not 0 <= a.adoption <= 100:
        print("error: price >= 0, seats-before > 0, seats-after >= 0, adoption 0-100", file=sys.stderr)
        return 2
    c = a.currency
    before = a.price * a.seats_before
    after = a.price * a.seats_after
    change = after / before - 1
    print("Per customer, per month:")
    print("  before = %s%g x %g seat(s) = %s%s" % (c, a.price, a.seats_before, c, format(before, ",.0f")))
    print("  after  = %s%g x %g seat(s) = %s%s" % (c, a.price, a.seats_after, c, format(after, ",.0f")))
    print("  change = %s%s / %s%s - 1 = %.1f %%" % (c, format(after, ",.0f"), c, format(before, ",.0f"), change * 100))
    print("  seats cut: %g of %g (%.1f %%)" % (a.seats_before - a.seats_after, a.seats_before, (1 - a.seats_after / a.seats_before) * 100))
    blended = change * a.adoption / 100.0
    if a.adoption != 100:
        print("With %.0f %% of customers making the cut, revenue changes by %.1f %% x %.2f = %.1f %%." % (a.adoption, change * 100, a.adoption / 100.0, blended * 100))
    if a.customers:
        arr0 = before * 12 * a.customers
        arr1 = arr0 * (1 + blended)
        print("Across %g customers: %s%s a year before, %s%s after (%s%s lost)." % (
            a.customers, c, format(arr0, ",.0f"), c, format(arr1, ",.0f"), c, format(arr0 - arr1, ",.0f")))
    lost = before - after
    if a.agents:
        print("To keep revenue flat the vendor must charge %s%s / %g agents = %s%s per agent per month." % (
            c, format(lost, ",.0f"), a.agents, c, format(lost / a.agents, ",.0f")))
    if a.tasks_per_month:
        print("Or %s%s / %g tasks = %s%.2f per task if it moves to per-task pricing." % (
            c, format(before, ",.0f"), a.tasks_per_month, c, before / a.tasks_per_month))
    print("\nScenario arithmetic from the inputs given, not a forecast.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
