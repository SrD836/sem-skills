#!/usr/bin/env python3
"""How much do N clean test runs of an agent really prove?

Exact one-sided upper confidence bound on the failure rate after N runs with K failures
(Clopper-Pearson). With K = 0 it reduces to 1 - alpha**(1/N); the "rule of three" (3/N) is its
usual shortcut (Hanley and Lippman-Hand, JAMA 1983).

Usage:
  python shadow_runs.py --runs 20 --failures 0
  python shadow_runs.py --runs 20 --failures 1 --confidence 0.9
  python shadow_runs.py --need --target 0.05           # clean runs needed for an upper bound <= 5 %
  python shadow_runs.py --table                        # bounds for 10, 20, 30, 59, 100, 300 clean runs

Standard library only. Read-only. The runs must be independent and drawn from the real mix of inputs;
if the test inputs are easier than real life, the bound is optimistic.
"""
import argparse
import math
import sys


def binom_cdf(k, n, p):
    """P(X <= k) for X ~ Binomial(n, p), computed with logs so large n is safe."""
    if p <= 0:
        return 1.0
    if p >= 1:
        return 1.0 if k >= n else 0.0
    total = 0.0
    lp, lq = math.log(p), math.log1p(-p)
    for i in range(0, k + 1):
        lc = math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1)
        total += math.exp(lc + i * lp + (n - i) * lq)
    return min(1.0, total)


def upper_bound(n, k, confidence=0.95):
    """Smallest p such that P(X <= k | n, p) <= alpha, i.e. the one-sided upper bound."""
    if n <= 0:
        raise ValueError("runs must be at least 1")
    if k < 0 or k > n:
        raise ValueError("failures must be between 0 and runs")
    if not 0.5 <= confidence < 1:
        raise ValueError("confidence must be between 0.5 and 1 (exclusive)")
    if k == n:
        return 1.0
    alpha = 1.0 - confidence
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if binom_cdf(k, n, mid) > alpha:
            lo = mid
        else:
            hi = mid
    return hi


def runs_needed(target, confidence=0.95, failures=0):
    """Fewest runs with at most `failures` failures whose upper bound is <= target."""
    if not 0 < target < 1:
        raise ValueError("target must be between 0 and 1")
    n = max(failures, 1)
    while upper_bound(n, failures, confidence) > target:
        n += 1
        if n > 1000000:
            raise ValueError("target too small")
    return n


def pct(x):
    return "%.1f %%" % (100 * x)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--runs", type=int)
    ap.add_argument("--failures", type=int, default=0)
    ap.add_argument("--confidence", type=float, default=0.95)
    ap.add_argument("--need", action="store_true", help="runs needed for --target")
    ap.add_argument("--target", type=float, default=0.05)
    ap.add_argument("--table", action="store_true")
    a = ap.parse_args(argv)
    try:
        if a.table:
            print("clean runs   upper bound of the failure rate (%d %% confidence)" % round(100 * a.confidence))
            for n in (10, 20, 30, 59, 100, 300):
                print("%10d   %s" % (n, pct(upper_bound(n, 0, a.confidence))))
            return 0
        if a.need:
            n = runs_needed(a.target, a.confidence, a.failures)
            print("%d runs with %d failures give an upper bound of %s or less at %d %% confidence."
                  % (n, a.failures, pct(a.target), round(100 * a.confidence)))
            return 0
        if a.runs is None:
            ap.error("give --runs, --need or --table")
        ub = upper_bound(a.runs, a.failures, a.confidence)
        print("%d runs, %d failures: the true failure rate could still be as high as %s (%d %% confidence)."
              % (a.runs, a.failures, pct(ub), round(100 * a.confidence)))
        if a.failures == 0:
            print("Rule of three: 3 / %d = %s (shortcut for the same bound at 95 %%)." % (a.runs, pct(3.0 / a.runs)))
        print("Fewest runs with zero failures for a bound of 5 %%: %d. For 1 %%: %d."
              % (runs_needed(0.05, a.confidence), runs_needed(0.01, a.confidence)))
        return 0
    except ValueError as e:
        print("error: %s" % e, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
