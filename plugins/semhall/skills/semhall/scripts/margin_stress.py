#!/usr/bin/env python3
"""margin_stress.py: what a price cut, lost volume and AI running costs do to margins, and what a revenue multiple does with it.

Standard library only (Python 3.8+). Read-only.

Usage:
    python margin_stress.py --revenue 2400000 --cogs 528000 --opex 1500000
                            [--price-cut 15] [--volume-loss 10] [--ai-cost-pct 12]
                            [--multiple 5] [--multiples 3.6,4.7,8.7] [--currency "$"]

Model (annual figures, user's own numbers):
    revenue_after = revenue x (1 - price_cut) x (1 - volume_loss)
    cogs_after    = cogs x (1 - volume_loss) + ai_cost_pct x revenue_after     (cost of serving scales with volume; AI features add cost per unit of revenue)
    opex is held fixed (say so: people and rent do not shrink with a price cut)
    gross margin = (revenue - cogs) / revenue
Valuation table: value = revenue x multiple. It shows arithmetic for the multiples the user supplies; it does not say what a company is worth,
and it is not a price target. Multiples are the user's input or a quoted range from references/evidence.md.
Exit code: 0 ok, 2 bad input.
"""
import argparse
import sys


def money(x, c):
    return "%s%s%s" % ("-" if x < 0 else "", c, format(abs(x), ",.0f"))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--revenue", type=float, required=True)
    ap.add_argument("--cogs", type=float, required=True, help="cost of revenue: hosting, support, payment fees")
    ap.add_argument("--opex", type=float, default=0.0)
    ap.add_argument("--price-cut", type=float, default=0.0, help="percent price cut")
    ap.add_argument("--volume-loss", type=float, default=0.0, help="percent of volume (customers or seats) lost")
    ap.add_argument("--ai-cost-pct", type=float, default=0.0, help="AI running cost as percent of the new revenue")
    ap.add_argument("--multiple", type=float, default=None, help="today's value / revenue multiple the user assumes")
    ap.add_argument("--multiples", default="", help="comma-separated multiples to try on the new revenue")
    ap.add_argument("--currency", default="$")
    a = ap.parse_args(argv)
    for name in ("price_cut", "volume_loss", "ai_cost_pct"):
        if not 0 <= getattr(a, name) <= 100:
            print("error: %s must be 0-100" % name.replace("_", "-"), file=sys.stderr)
            return 2
    if a.revenue <= 0 or a.cogs < 0 or a.opex < 0 or a.cogs > a.revenue:
        print("error: revenue > 0, cogs and opex >= 0, cogs <= revenue", file=sys.stderr)
        return 2
    c = a.currency
    r0, c0, o0 = a.revenue, a.cogs, a.opex
    r1 = r0 * (1 - a.price_cut / 100.0) * (1 - a.volume_loss / 100.0)
    c1 = c0 * (1 - a.volume_loss / 100.0) + a.ai_cost_pct / 100.0 * r1
    gm0, gm1 = (r0 - c0) / r0, (r1 - c1) / r1 if r1 else 0.0
    op0, op1 = r0 - c0 - o0, r1 - c1 - o0
    print("Revenue   %s -> %s  (x %.3f = x (1 - %g %%) x (1 - %g %%))" % (money(r0, c), money(r1, c), r1 / r0, a.price_cut, a.volume_loss))
    print("Cost of revenue  %s -> %s  (%s x (1 - %g %%) + %g %% of new revenue)" % (money(c0, c), money(c1, c), money(c0, c), a.volume_loss, a.ai_cost_pct))
    print("Gross margin  %.1f %% -> %.1f %%  (%.1f points)" % (gm0 * 100, gm1 * 100, (gm1 - gm0) * 100))
    if o0:
        print("Operating profit (opex fixed at %s)  %s -> %s" % (money(o0, c), money(op0, c), money(op1, c)))
        if r0 > 0:
            print("Operating margin  %.1f %% -> %.1f %%" % (op0 / r0 * 100, op1 / r1 * 100 if r1 else 0))
        if op1 < 0:
            gap = -op1
            print("Loss of %s a year: opex would have to fall by %.1f %% to break even." % (money(gap, c), gap / o0 * 100))
    if a.multiple or a.multiples:
        print("\nValue = revenue x multiple (arithmetic on given multiples, not a price target):")
        if a.multiple:
            print("  today:  %s x %g = %s" % (money(r0, c), a.multiple, money(r0 * a.multiple, c)))
        for m in [float(x) for x in a.multiples.split(",") if x.strip()]:
            v = r1 * m
            extra = ""
            if a.multiple:
                extra = "  (%+.1f %% vs today)" % ((v / (r0 * a.multiple) - 1) * 100)
            print("  after, at %gx:  %s x %g = %s%s" % (m, money(r1, c), m, money(v, c), extra))
    print("\nOpex held fixed and cost of serving scaled with volume; real businesses can cut or not. User's inputs, not a forecast.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
