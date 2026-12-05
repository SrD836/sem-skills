#!/usr/bin/env python3
"""compaction_calc.py: what a compaction threshold costs, from numbers you measured in your own sessions.

Usage:
  python compaction_calc.py --post 65000 --step 1500 --penalty 30 [--exponent 0.8]
         [--threshold 150000 --threshold 500000 ...] [--window 1000000]
         [--price-in 3 --price-cached 0.15]   (dollars per million tokens, optional)

Model (a simplification, not a law): a session grows from POST tokens by STEP tokens per step until it reaches the
threshold, then compacts and starts again. After each compaction the agent spends PENALTY steps re-reading files and
rebuilding state (the rediscovery penalty). Each step costs context^EXPONENT (exponent 1 = no caching; below 1 = caching
makes long contexts cheaper per token). The tool prints, per threshold, the steps per cycle, the share of steps that
are productive, and the relative cost per productive step.
It prints the cheapest threshold and how it moves when the penalty is different. Standard library only.
The three inputs must come from your own logs; the defaults are not recommendations.
"""
import argparse, sys


def cycle(T, post, step, penalty, exp):
    n = (T - post) / float(step)
    if n <= penalty:
        return n, None
    k = int(n)
    cost = sum((post + i * step) ** exp for i in range(k))
    return n, cost / (n - penalty)


def best(post, step, penalty, exp, lo, hi):
    bt, bc = None, None
    T = lo
    while T <= hi:
        n, c = cycle(T, post, step, penalty, exp)
        if c is not None and (bc is None or c < bc):
            bt, bc = T, c
        T += 1000
    return bt, bc


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--post", type=float, required=True, help="tokens right after a compaction (median of your sessions)")
    ap.add_argument("--step", type=float, required=True, help="tokens the context grows per step")
    ap.add_argument("--penalty", type=float, required=True, help="steps lost re-reading after a compaction")
    ap.add_argument("--exponent", type=float, default=0.8)
    ap.add_argument("--window", type=float, default=1000000)
    ap.add_argument("--threshold", type=float, action="append")
    ap.add_argument("--price-in", type=float)
    ap.add_argument("--price-cached", type=float)
    a = ap.parse_args()
    if a.post <= 0 or a.step <= 0 or a.penalty < 0 or a.window <= a.post:
        print("post, step and window must be positive, penalty not negative, window above post")
        return 2
    ths = sorted(a.threshold) if a.threshold else [100000, 150000, 220000, 300000, 400000, 500000, 700000, 900000]
    ths = [t for t in ths if t <= a.window]
    results = [(t,) + cycle(t, a.post, a.step, a.penalty, a.exponent) for t in ths]
    costs = [c for _, _, c in results if c is not None]
    if not costs:
        print("Every threshold you gave loses all its steps to the penalty (cycle shorter than %g steps)." % a.penalty)
        return 1
    ref = min(costs)
    print("post-compaction %g tokens, growth %g per step, penalty %g steps, cost exponent %g" % (a.post, a.step, a.penalty, a.exponent))
    print("%-12s %-12s %-14s %-12s" % ("threshold", "steps/cycle", "productive", "relative cost"))
    for t, n, c in results:
        if c is None:
            print("%-12d %-12.1f %-14s %-12s" % (t, n, "0%", "never pays off"))
        else:
            print("%-12d %-12.1f %-14s %-12.2f" % (t, n, "%.0f%%" % (100 * (n - a.penalty) / n), c / ref))
    bt, bc = best(a.post, a.step, a.penalty, a.exponent, int(a.post + 2 * a.step), int(a.window))
    print("\nCheapest threshold under this model: about %d tokens (within the model's limits; see below)" % bt)
    print("\nHow the cheapest threshold moves with the penalty (everything else equal):")
    for p in (a.penalty / 2.0, a.penalty, a.penalty * 2, a.penalty * 4):
        t, _ = best(a.post, a.step, p, a.exponent, int(a.post + 2 * a.step), int(a.window))
        print("  penalty %6.1f steps -> about %s tokens" % (p, t if t else "none"))
    if a.price_in is not None and a.price_cached is not None:
        extra = a.post * (a.price_in - a.price_cached) / 1e6
        print("\nCold prefill of %g tokens costs %.4f dollars more than the same tokens from cache (%g vs %g dollars per million)." % (
            a.post, extra, a.price_in, a.price_cached))
    print("\nLimits: the penalty is the number that decides the answer, and only your own logs can give it. This is a model, "
          "not a measurement of your agent. A new session started from a handoff file has to rebuild its context too, and no study compares the two.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
