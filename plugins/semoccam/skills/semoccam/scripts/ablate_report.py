#!/usr/bin/env python3
"""ablate_report.py: did removing something from the context lose anything? Paired with-and-without comparison.

Usage:
  python ablate_report.py results.csv [--baseline full] [--min-pairs 20]

results.csv columns: task,variant,run,pass,tokens
  task    an id for the task (same task ids across variants)
  variant "full" (everything in) and one name per cut, e.g. "no-ban-list"
  run     1, 2, 3 ... (repeats of the same task)
  pass    1 or 0 (by a check you decided before running, ideally a test or a script)
  tokens  total tokens the run used (any consistent unit); may be empty

For every variant against the baseline it prints the pass counts, a Wilson 95% interval for each pass rate,
the paired discordant counts (baseline passes and variant fails: b; the reverse: c), an exact two-sided sign test,
the mean token change, and one verdict:
  LOSS DETECTED      the variant fails more often than the baseline and the sign test gives p < 0.05
  NO LOSS DETECTED   enough pairs, no significant loss. This is NOT proof the cut is free.
  TOO FEW PAIRS      fewer than --min-pairs pairs; the test cannot see a real drop
Also prints how many extra failures the test needs before it can see a loss. Standard library only.
"""
import argparse, csv, math, sys


def wilson(k, n, z=1.96):
    if n == 0:
        return (0.0, 0.0)
    p = k / float(n)
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def sign_p(b, c):
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    tail = sum(math.comb(n, i) for i in range(0, k + 1)) / float(2 ** n)
    return min(1.0, 2 * tail)


def min_detectable(alpha=0.05):
    for b in range(1, 200):
        if sign_p(b, 0) < alpha:
            return b
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--baseline", default="full")
    ap.add_argument("--min-pairs", type=int, default=20)
    a = ap.parse_args()
    data = {}
    try:
        with open(a.csv, encoding="utf-8", newline="") as fh:
            for r in csv.DictReader(fh):
                key = (r["task"].strip(), int(r["run"]))
                tok = r.get("tokens", "").strip()
                data.setdefault(r["variant"].strip(), {})[key] = (int(r["pass"]), float(tok) if tok else None)
    except (OSError, KeyError, ValueError) as e:
        print("Cannot read %s: %s (columns: task,variant,run,pass,tokens)" % (a.csv, e))
        return 2
    if a.baseline not in data:
        print("Baseline variant '%s' not found. Variants: %s" % (a.baseline, ", ".join(sorted(data))))
        return 2
    base = data[a.baseline]
    bk = sorted(base)
    bp = sum(base[k][0] for k in bk)
    lo, hi = wilson(bp, len(bk))
    print("Baseline '%s': %d of %d passed (%.0f%%, 95%% interval %.0f%% to %.0f%%)" % (a.baseline, bp, len(bk), 100.0 * bp / len(bk), 100 * lo, 100 * hi))
    need = min_detectable()
    print("The sign test only sees a loss when the baseline wins at least %d discordant pairs and the variant none." % need)
    status = 0
    for v in sorted(data):
        if v == a.baseline:
            continue
        keys = [k for k in bk if k in data[v]]
        n = len(keys)
        vp = sum(data[v][k][0] for k in keys)
        b = sum(1 for k in keys if base[k][0] == 1 and data[v][k][0] == 0)
        c = sum(1 for k in keys if base[k][0] == 0 and data[v][k][0] == 1)
        p = sign_p(b, c)
        lo, hi = wilson(vp, n)
        tb = [base[k][1] for k in keys if base[k][1] is not None and data[v][k][1] is not None]
        tv = [data[v][k][1] for k in keys if base[k][1] is not None and data[v][k][1] is not None]
        tok = "no token data"
        if tb and sum(tb) > 0:
            tok = "tokens %+.1f%% (mean %.0f -> %.0f)" % (100.0 * (sum(tv) - sum(tb)) / sum(tb), sum(tb) / len(tb), sum(tv) / len(tv))
        if n < a.min_pairs:
            verdict = "TOO FEW PAIRS"
        elif c < b and p < 0.05:
            verdict, status = "LOSS DETECTED", 1
        else:
            verdict = "NO LOSS DETECTED"
        print("\n%s: %d of %d passed (%.0f%%, 95%% interval %.0f%% to %.0f%%); pairs %d; b=%d c=%d; sign test p=%.3f; %s" % (
            v, vp, n, 100.0 * vp / max(n, 1), 100 * lo, 100 * hi, n, b, c, p, tok))
        print("  -> %s" % verdict)
    print("\nA small sample cannot prove that nothing was lost. Keep the baseline files so the cut can be rolled back, and re-run when the model changes.")
    return status


if __name__ == "__main__":
    sys.exit(main())
