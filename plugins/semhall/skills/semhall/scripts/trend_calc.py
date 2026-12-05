#!/usr/bin/env python3
"""trend_calc.py: check a "it will take X times less every year" projection before anyone repeats it.

Standard library only (Python 3.8+). Read-only.

Usage:
    python trend_calc.py --points "2026:50h,2027:7h,2028:57min,2029:8min,2030:1min,2031:8s" [--measured 1]
    python trend_calc.py --start 50h --factor 7.4 --years 5 [--alt-factors 2,3.3,10]

Durations: number plus s, min or h (for example 8s, 57min, 50h).
It prints the shrink factor of every step, the geometric mean, how many months it takes to halve, and what the end point would be
with other yearly factors. --measured is how many of the points were really measured (the rest are projections): with fewer than
3 measured points the line is an extrapolation from a single run, not a trend.
Exit code: 0 ok, 2 bad input.
"""
import argparse
import math
import re
import sys

UNIT = {"s": 1.0, "sec": 1.0, "min": 60.0, "m": 60.0, "h": 3600.0}


def parse_dur(s):
    m = re.fullmatch(r"\s*([0-9]*\.?[0-9]+)\s*(s|sec|min|m|h)\s*", s)
    if not m:
        raise ValueError("cannot read duration %r (use 8s, 57min or 50h)" % s)
    return float(m.group(1)) * UNIT[m.group(2)]


def fmt(sec):
    if sec >= 3600:
        return "%.1f h" % (sec / 3600)
    if sec >= 60:
        return "%.1f min" % (sec / 60)
    return "%.1f s" % sec


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--points")
    ap.add_argument("--start")
    ap.add_argument("--factor", type=float)
    ap.add_argument("--years", type=float)
    ap.add_argument("--alt-factors", default="")
    ap.add_argument("--measured", type=int, default=1, help="how many of the points were measured, not projected")
    a = ap.parse_args(argv)
    try:
        if a.points:
            pts = []
            for p in a.points.split(","):
                y, _, v = p.partition(":")
                pts.append((float(y), parse_dur(v)))
            if len(pts) < 2:
                raise ValueError("need at least two points")
            pts.sort()
            start = pts[0][1]
            years = pts[-1][0] - pts[0][0]
            print("%-6s %-10s %s" % ("year", "time", "shrink vs previous step"))
            facs = []
            for i, (y, v) in enumerate(pts):
                if i == 0:
                    print("%-6g %-10s -" % (y, fmt(v)))
                else:
                    f = (pts[i - 1][1] / v) ** (1.0 / (y - pts[i - 1][0]))
                    facs.append(f)
                    print("%-6g %-10s x %.1f per year" % (y, fmt(v), f))
            total = pts[0][1] / pts[-1][1]
            gm = total ** (1.0 / years)
            print("\nTotal shrink = %s / %s = %.0f times over %g years" % (fmt(pts[0][1]), fmt(pts[-1][1]), total, years))
            print("Implied yearly factor (geometric mean) = %.1f; time halves every %.1f months" % (gm, 12 * math.log(2) / math.log(gm)))
        elif a.start and a.factor and a.years:
            start = parse_dur(a.start)
            years = a.years
            gm = a.factor
            if gm <= 1:
                raise ValueError("factor must be above 1")
            print("Start %s, shrinking x %g per year for %g years -> %s" % (fmt(start), gm, years, fmt(start / gm ** years)))
            print("Time halves every %.1f months at that factor." % (12 * math.log(2) / math.log(gm)))
        else:
            raise ValueError("give --points, or --start with --factor and --years")
        alts = [float(x) for x in a.alt_factors.split(",") if x.strip()]
        if alts:
            print("\nSame start, same %g years, other yearly factors:" % years)
            for f in alts:
                print("  x %-5g -> %s" % (f, fmt(start / f ** years)))
    except ValueError as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    if a.measured < 3:
        print("\nOnly %d measured point(s): this is an extrapolation from a single run, not a trend. The end point moves a lot with the factor (see above)." % a.measured)
    else:
        print("\n%d measured points: a trend, still not a forecast; check that every point measured the same task." % a.measured)
    return 0


if __name__ == "__main__":
    sys.exit(main())
