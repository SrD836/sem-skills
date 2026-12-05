#!/usr/bin/env python3
"""calibration.py: compare what you predicted with what happened, task by task.

Standard library only (Python 3.8+). Read-only.

Usage:
    python calibration.py log.csv [--band 25] [--min-n 20]

CSV columns (header required):
    task           short name
    mode           agent or hand (anything else is rejected)
    predicted_min  minutes you predicted BEFORE starting
    actual_min     minutes it really took

For each mode it prints: number of tasks, predicted and actual minutes, the bias
(actual - predicted) / predicted in percent (positive = it took longer than you thought), the mean absolute
percentage error and the share of tasks within +-band percent (default 25, a choice of this skill).

Why: in the METR trial (Becker et al., 2025; 16 developers, 246 tasks) developers predicted that AI would cut
their time by 24 % and afterwards believed it had cut it by 20 %, while tasks with AI took 19 % longer. Reading
your own prediction errors is the cheap version of that experiment. With fewer than --min-n tasks per mode
(default 20, a choice of this skill) the script says the sample is too small to conclude anything about
speed. It never compares agent and hand time: the tasks are not matched.
Exit code: 0 ok, 2 input error.
"""
import argparse
import csv
import sys


def load(path):
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        raise ValueError("the file has no rows")
    need = {"task", "mode", "predicted_min", "actual_min"}
    if need - set(rows[0].keys()):
        raise ValueError("missing columns: " + ", ".join(sorted(need - set(rows[0].keys()))))
    out = []
    for i, r in enumerate(rows, start=2):
        mode = r["mode"].strip().lower()
        if mode not in ("agent", "hand"):
            raise ValueError("line %d: mode must be agent or hand" % i)
        try:
            p, a = float(r["predicted_min"]), float(r["actual_min"])
        except ValueError:
            raise ValueError("line %d: predicted_min and actual_min must be numbers" % i)
        if p <= 0 or a <= 0:
            raise ValueError("line %d: minutes must be above 0" % i)
        out.append((r["task"].strip(), mode, p, a))
    return out


def stats(rows, band=25.0):
    n = len(rows)
    sp, sa = sum(r[2] for r in rows), sum(r[3] for r in rows)
    errs = [(r[3] - r[2]) / r[2] * 100.0 for r in rows]
    return {
        "n": n,
        "predicted_min": round(sp, 1),
        "actual_min": round(sa, 1),
        "bias_pct": round((sa - sp) / sp * 100.0, 1),
        "mape_pct": round(sum(abs(e) for e in errs) / n, 1),
        "within_band": sum(1 for e in errs if abs(e) <= band),
        "worst_task": max(rows, key=lambda r: abs(r[3] - r[2]) / r[2])[0],
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("log")
    ap.add_argument("--band", type=float, default=25.0)
    ap.add_argument("--min-n", type=int, default=20)
    a = ap.parse_args(argv)
    try:
        rows = load(a.log)
    except (OSError, ValueError) as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    for mode in ("agent", "hand"):
        sub = [r for r in rows if r[1] == mode]
        if not sub:
            continue
        s = stats(sub, a.band)
        print("%s: %d tasks, predicted %g min, actual %g min" % (mode, s["n"], s["predicted_min"], s["actual_min"]))
        print("  bias %+.1f %% (positive = slower than predicted), mean absolute error %.1f %%, within +-%g %%: %d of %d, biggest miss: %s"
              % (s["bias_pct"], s["mape_pct"], a.band, s["within_band"], s["n"], s["worst_task"]))
        if s["n"] < a.min_n:
            print("  only %d tasks: too few to say anything about speed (threshold %d is a choice of this skill). Keep logging." % (s["n"], a.min_n))
        elif abs(s["bias_pct"]) >= a.band:
            print("  your predictions are off by more than %g %% on average: plan with the actual figure, not the felt one." % a.band)
    print("Agent and hand tasks are not matched, so this does not say which mode is faster.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
