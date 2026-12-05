#!/usr/bin/env python3
"""How much does a keep-if-the-score-goes-up loop gain when nothing really improves?

Every try has the same true pass rate. The loop starts from one measured score, tries again `--tries`
times and keeps a try only when its observed score is strictly higher. The script reports the average
gain over many repetitions and how often the loop shows a gain of at least `--min-gain` points.

  python noise_sim.py --true-rate 0.7 --cases 20 --runs 1 --tries 20
  python noise_sim.py --true-rate 0.7 --cases 20 --runs 3 --tries 20 --reps 20000 --seed 3

`--runs` is how many times each case is run per try. The script treats every run as an independent
draw, which overstates how much repeated runs of one case help, so the real gain with several runs lies
between this number and the one-run number. Standard library only.
"""
import argparse
import random


def one_loop(rng, p, n, tries):
    best = start = sum(rng.random() < p for _ in range(n))
    for _ in range(tries):
        s = sum(rng.random() < p for _ in range(n))
        if s > best:
            best = s
    return start / n, best / n


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--true-rate", type=float, default=0.7, help="real pass rate of every variant (0 to 1)")
    ap.add_argument("--cases", type=int, default=20)
    ap.add_argument("--runs", type=int, default=1, help="runs per case per try")
    ap.add_argument("--tries", type=int, default=20)
    ap.add_argument("--reps", type=int, default=10000)
    ap.add_argument("--min-gain", type=float, default=15, help="gain in points to report the chance of")
    ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args()
    if not 0 <= a.true_rate <= 1 or min(a.cases, a.runs, a.tries, a.reps) < 1:
        raise SystemExit("noise_sim.py: true-rate must be between 0 and 1 and counts must be at least 1")
    rng = random.Random(a.seed)
    n = a.cases * a.runs
    res = [one_loop(rng, a.true_rate, n, a.tries) for _ in range(a.reps)]
    gain = sum(b - s for s, b in res) / a.reps * 100
    start = sum(s for s, _ in res) / a.reps * 100
    best = sum(b for _, b in res) / a.reps * 100
    chance = sum((b - s) * 100 >= a.min_gain for s, b in res) / a.reps * 100
    print("true pass rate %.0f %% for every variant; %d cases x %d runs = %d draws per try; %d tries; %d repetitions"
          % (a.true_rate * 100, a.cases, a.runs, n, a.tries, a.reps))
    print("average first score  %.1f %%" % start)
    print("average best score   %.1f %%   (nothing improved)" % best)
    print("average gain         %.1f points" % gain)
    print("chance of a gain of at least %g points: %.0f %%" % (a.min_gain, chance))


if __name__ == "__main__":
    main()
