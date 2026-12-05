#!/usr/bin/env python3
"""lift_calc.py: how big is a small persuasion effect for YOUR audience, and can you even measure it?

Standard library only. Two questions, one number each:

1. Extra events. A published effect is usually a relative lift ("+2.3% clicks per negative word").
   On your own baseline rate that is a tiny absolute change. This prints how many extra events you
   would see per N impressions.
2. Sample size. To tell a real lift from noise in an A/B test of two versions you need a minimum
   number of impressions PER VERSION (two-sided test of two proportions, normal approximation).
   If you have far fewer, the test cannot detect the effect: say so, and use other evidence.

Usage:
  python lift_calc.py --baseline 0.0154 --lift 0.023
  python lift_calc.py --baseline 0.02 --lift 0.023 --per-post 400 --impressions 10000
  python lift_calc.py --baseline 0.0154 --lift 0.023 --alpha 0.05 --power 0.8 --json

Rates are fractions (0.0154 is 1.54%). Exit code 2 on invalid input.
"""
import argparse
import json
import math
import sys
from statistics import NormalDist


def extra_events(baseline, lift, impressions):
    """Absolute extra events per `impressions` when the rate moves from baseline to baseline*(1+lift)."""
    return baseline * lift * impressions


def sample_size_per_arm(baseline, lift, alpha=0.05, power=0.8):
    """Impressions needed in EACH version to detect baseline -> baseline*(1+lift).

    n = (z_{1-alpha/2} + z_{power})^2 * (p1(1-p1) + p2(1-p2)) / (p2-p1)^2
    """
    p1 = baseline
    p2 = baseline * (1 + lift)
    if not (0 < p1 < 1) or not (0 < p2 < 1):
        raise ValueError("baseline and baseline*(1+lift) must be between 0 and 1")
    if lift == 0:
        raise ValueError("lift must not be zero")
    nd = NormalDist()
    z_a = nd.inv_cdf(1 - alpha / 2)
    z_b = nd.inv_cdf(power)
    n = (z_a + z_b) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p2 - p1) ** 2
    return math.ceil(n)


def build(args):
    if not (0 < args.baseline < 1):
        raise ValueError("--baseline must be a fraction between 0 and 1 (for example 0.0154)")
    if not (0 < args.alpha < 0.5):
        raise ValueError("--alpha must be between 0 and 0.5")
    if not (0.5 <= args.power < 1):
        raise ValueError("--power must be between 0.5 and 1")
    extra = extra_events(args.baseline, args.lift, args.impressions)
    n = sample_size_per_arm(args.baseline, args.lift, args.alpha, args.power)
    out = {
        "baseline_rate": args.baseline,
        "relative_lift": args.lift,
        "rate_with_lift": args.baseline * (1 + args.lift),
        "absolute_change_points": args.baseline * args.lift * 100,
        "impressions_assumed": args.impressions,
        "extra_events_per_impressions": round(extra, 2),
        "alpha": args.alpha,
        "power": args.power,
        "impressions_needed_per_version": n,
    }
    if args.per_post:
        out["posts_needed_per_version"] = math.ceil(n / args.per_post)
        out["impressions_per_post"] = args.per_post
    if args.available:
        out["impressions_available_per_version"] = args.available
        out["can_detect"] = args.available >= n
        out["share_of_needed"] = round(args.available / n, 4)
        # smallest absolute difference between two versions that this sample could detect
        nd = NormalDist()
        z = nd.inv_cdf(1 - args.alpha / 2) + nd.inv_cdf(args.power)
        mde = z * math.sqrt(2 * args.baseline * (1 - args.baseline) / args.available)
        out["smallest_detectable_difference_points"] = round(mde * 100, 3)
        out["smallest_detectable_relative_lift"] = round(mde / args.baseline, 3)
    return out


def render(o):
    lines = [
        "baseline rate           %.4f%%" % (o["baseline_rate"] * 100),
        "relative lift           %+.2f%%  ->  rate %.4f%%  (%+.4f points)" % (
            o["relative_lift"] * 100, o["rate_with_lift"] * 100, o["absolute_change_points"]),
        "extra events            %.2f per %d impressions" % (o["extra_events_per_impressions"], o["impressions_assumed"]),
        "needed per version      %s impressions (alpha %.2f, power %.2f)" % (
            format(o["impressions_needed_per_version"], ","), o["alpha"], o["power"]),
    ]
    if "posts_needed_per_version" in o:
        lines.append("                        = %s posts of %d impressions each, per version" % (
            format(o["posts_needed_per_version"], ","), o["impressions_per_post"]))
    if "can_detect" in o:
        verdict = "enough" if o["can_detect"] else "NOT enough: the test cannot detect this effect"
        lines.append("available per version   %s impressions -> %s (%.2f%% of what is needed)" % (
            format(o["impressions_available_per_version"], ","), verdict, o["share_of_needed"] * 100))
        lines.append("smallest detectable     a difference of %.2f points (a relative lift of %.0f%%) between the two versions" % (
            o["smallest_detectable_difference_points"], o["smallest_detectable_relative_lift"] * 100))
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--baseline", type=float, required=True, help="your current rate as a fraction, e.g. 0.02")
    ap.add_argument("--lift", type=float, required=True, help="relative lift from the study, e.g. 0.023 for +2.3%%")
    ap.add_argument("--impressions", type=int, default=10000, help="impressions for the extra-events line (default 10000)")
    ap.add_argument("--per-post", type=int, help="impressions one post gets, to convert the sample size into posts")
    ap.add_argument("--available", type=int, help="impressions you could give to EACH version")
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--power", type=float, default=0.8)
    ap.add_argument("--json", action="store_true", help="print JSON instead of text")
    args = ap.parse_args(argv)
    try:
        o = build(args)
    except ValueError as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    print(json.dumps(o, indent=2) if args.json else render(o))
    return 0


if __name__ == "__main__":
    sys.exit(main())
