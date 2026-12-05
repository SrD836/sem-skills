#!/usr/bin/env python3
"""switch_calc.py: how much lock-in is worth, before and after an AI agent can do the migration.

Standard library only (Python 3.8+). Read-only.

Usage:
    python switch_calc.py --price 3000 --alt-price 1800 --migration-days 15 --day-cost 400
                          [--extra 2000] [--ai-cut 70] [--horizon 12] [--currency "$"]

The customer's view, per month:
    one_time  = migration_days x day_cost + extra          (extra: parallel run, retraining, risk reserve)
    saving    = price - alt_price                           (what moving would save every month)
    payback   = one_time / saving                           (months until the move has paid for itself)
    umbrella  = one_time / horizon                          (monthly premium the vendor can charge before moving pays off within the horizon)
With --ai-cut C, the migration days shrink by C %; the extra is left alone unless --extra-ai-cut is given.
The umbrella is the monthly value of lock-in: price above alt_price + umbrella invites a move; below it, staying is cheaper.
These are the customer's costs as the user estimated them, not measured behaviour.
Exit code: 0 ok, 2 bad input.
"""
import argparse
import sys


def calc(price, alt, days, day_cost, extra, horizon):
    one_time = days * day_cost + extra
    saving = price - alt
    payback = one_time / saving if saving > 0 else None
    return one_time, saving, payback, one_time / horizon


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--price", type=float, required=True, help="what the customer pays the vendor per month")
    ap.add_argument("--alt-price", type=float, required=True, help="monthly cost of the alternative (a rival, or an AI-built tool)")
    ap.add_argument("--migration-days", type=float, required=True)
    ap.add_argument("--day-cost", type=float, required=True, help="cost of one person-day")
    ap.add_argument("--extra", type=float, default=0.0, help="other one-time costs: parallel run, retraining, risk reserve")
    ap.add_argument("--ai-cut", type=float, default=0.0, help="percent of the migration days an AI agent takes over")
    ap.add_argument("--extra-ai-cut", type=float, default=0.0, help="percent of the extra an AI agent also removes")
    ap.add_argument("--horizon", type=float, default=12.0, help="months the customer will wait for a move to pay off, 12 by default")
    ap.add_argument("--currency", default="$")
    a = ap.parse_args(argv)
    if min(a.price, a.alt_price, a.migration_days, a.day_cost, a.extra) < 0 or a.horizon <= 0 or not 0 <= a.ai_cut <= 100 or not 0 <= a.extra_ai_cut <= 100:
        print("error: negative input, horizon <= 0 or percent outside 0-100", file=sys.stderr)
        return 2
    c = a.currency
    rows = [("today", a.migration_days, a.extra)]
    if a.ai_cut or a.extra_ai_cut:
        rows.append(("with AI", a.migration_days * (1 - a.ai_cut / 100.0), a.extra * (1 - a.extra_ai_cut / 100.0)))
    print("Customer pays %s%g a month; the alternative costs %s%g a month; saving %s%g a month." % (c, a.price, c, a.alt_price, c, a.price - a.alt_price))
    res = []
    for label, days, extra in rows:
        one, saving, pay, umb = calc(a.price, a.alt_price, days, a.day_cost, extra, a.horizon)
        res.append((label, one, pay, umb))
        print("\n%s" % label)
        print("  one-time cost = %.1f days x %s%g + %s%g = %s%s" % (days, c, a.day_cost, c, extra, c, format(one, ",.0f")))
        if pay is None:
            print("  payback: none, the alternative is not cheaper")
        else:
            print("  payback = %s%s / %s%g = %.1f months" % (c, format(one, ",.0f"), c, saving, pay))
        print("  lock-in umbrella = %s%s / %g months = %s%s a month" % (c, format(one, ",.0f"), a.horizon, c, format(umb, ",.0f")))
        print("  the vendor can charge up to %s%s a month (alternative + umbrella) before a move pays off within %g months" % (
            c, format(a.alt_price + umb, ",.0f"), a.horizon))
    if len(res) == 2:
        drop = res[0][3] - res[1][3]
        print("\nLock-in shrinks by %s%s a month per customer when AI takes over the migration (%s%s to %s%s)." % (
            c, format(drop, ",.0f"), c, format(res[0][3], ",.0f"), c, format(res[1][3], ",.0f")))
    print("\nCosts are the user's estimates, not measured behaviour.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
