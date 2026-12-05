#!/usr/bin/env python3
"""Scale gate: has an operated robot service earned the right to add sites? Standard library only.

The post this skill belongs to says to start with one narrow task, keep humans supervising, and expand only
when the numbers repeat across sites, watching cost per completed job, throughput, utilization,
intervention rate and customer retention. This script turns that sentence into a check.

Usage:
  python scale_gate.py sites.csv --max-cost-per-job X --min-utilization U --max-intervention-rate R \
      --min-retention T [--min-sites 3] [--window 3] [--max-cv 0.15] [--json]

CSV columns (header required), one row per site and month:
  site,month,jobs,cost_per_job,utilization,interventions,customers,customers_lost
  month is YYYY-MM; utilization is 0-1; interventions is a count; customers_lost is customers lost that month.

You must pass every threshold, and you should write them down before you look at the data. With no thresholds
the verdict is UNDEFINED. --min-sites, --window and --max-cv are this skill's own rules of thumb (defaults 3, 3 and 0.15),
not figures from the post: say so when you report them.
"""
import argparse
import csv
import json
import statistics
import sys


def prod(xs):
    p = 1.0
    for x in xs:
        p *= x
    return p

COLS = ["site", "month", "jobs", "cost_per_job", "utilization", "interventions", "customers", "customers_lost"]


def read(path):
    rows = []
    with (sys.stdin if path == "-" else open(path, newline="", encoding="utf-8")) as fh:
        rd = csv.DictReader(fh)
        missing = [c for c in COLS if c not in (rd.fieldnames or [])]
        if missing:
            raise ValueError("missing columns: " + ", ".join(missing))
        for i, r in enumerate(rd, start=2):
            try:
                row = {"site": r["site"].strip(), "month": r["month"].strip(), "jobs": float(r["jobs"]), "cost_per_job": float(r["cost_per_job"]),
                       "utilization": float(r["utilization"]), "interventions": float(r["interventions"]),
                       "customers": float(r["customers"]), "customers_lost": float(r["customers_lost"])}
            except (ValueError, TypeError):
                raise ValueError("row %d: every number column must be a number" % i)
            if row["jobs"] <= 0 or row["customers"] <= 0 or not 0 <= row["utilization"] <= 1 or row["interventions"] < 0 or row["customers_lost"] < 0:
                raise ValueError("row %d: jobs and customers must be above 0, utilization between 0 and 1, counts not negative" % i)
            if len(row["month"]) != 7 or row["month"][4] != "-":
                raise ValueError("row %d: month must look like 2026-11" % i)
            rows.append(row)
    if not rows:
        raise ValueError("the CSV has no rows")
    return rows


def per_site(rows, window):
    sites = {}
    for r in rows:
        sites.setdefault(r["site"], []).append(r)
    out = {}
    for s, rs in sites.items():
        rs.sort(key=lambda r: r["month"])
        w = rs[-window:]
        jobs = sum(r["jobs"] for r in w)
        out[s] = {
            "months": len(rs), "window_months": len(w), "first_month": rs[0]["month"], "last_month": rs[-1]["month"],
            "cost_per_job": sum(r["cost_per_job"] * r["jobs"] for r in w) / jobs,          # job-weighted
            "utilization": sum(r["utilization"] * r["jobs"] for r in w) / jobs,
            "intervention_rate": sum(r["interventions"] for r in w) / jobs,
            "retention": prod(1 - r["customers_lost"] / r["customers"] for r in w),   # share kept over the window
            "jobs_in_window": jobs,
        }
    return out


def fleet_trend(rows):
    """Active sites and job-weighted intervention rate per month."""
    months = {}
    for r in rows:
        m = months.setdefault(r["month"], {"sites": set(), "jobs": 0.0, "int": 0.0})
        m["sites"].add(r["site"])
        m["jobs"] += r["jobs"]
        m["int"] += r["interventions"]
    return [(k, len(v["sites"]), v["int"] / v["jobs"]) for k, v in sorted(months.items())]


def evaluate(rows, th, min_sites=3, window=3, max_cv=0.15):
    required = ["max_cost_per_job", "min_utilization", "max_intervention_rate", "min_retention"]
    if any(th.get(k) is None for k in required):
        return {"verdict": "UNDEFINED", "reasons": ["Set all four thresholds before looking at the data: " + ", ".join(required)], "sites": per_site(rows, window)}
    sites = per_site(rows, window)
    reasons, fails = [], {}
    ready = {s: v for s, v in sites.items() if v["window_months"] >= window}
    young = sorted(set(sites) - set(ready))
    if young:
        reasons.append("sites with fewer than %d months of data are not counted: %s" % (window, ", ".join(young)))
    for s, v in ready.items():
        f = []
        if v["cost_per_job"] > th["max_cost_per_job"]:
            f.append("cost per job %.2f above %.2f" % (v["cost_per_job"], th["max_cost_per_job"]))
        if v["utilization"] < th["min_utilization"]:
            f.append("utilization %.0f%% below %.0f%%" % (100 * v["utilization"], 100 * th["min_utilization"]))
        if v["intervention_rate"] > th["max_intervention_rate"]:
            f.append("intervention rate %.1f%% above %.1f%%" % (100 * v["intervention_rate"], 100 * th["max_intervention_rate"]))
        if v["retention"] < th["min_retention"]:
            f.append("retention %.0f%% below %.0f%%" % (100 * v["retention"], 100 * th["min_retention"]))
        if f:
            fails[s] = f
    verdict = "EXPAND ONE STEP"
    if len(ready) < min_sites:
        verdict = "HOLD"
        reasons.append("only %d site(s) have %d or more months; the numbers must repeat on at least %d" % (len(ready), window, min_sites))
    for s, f in sorted(fails.items()):
        verdict = "HOLD"
        reasons.append("%s: %s" % (s, "; ".join(f)))
    costs = [v["cost_per_job"] for v in ready.values()]
    cv = None
    if len(costs) >= 2 and statistics.mean(costs) > 0:
        cv = statistics.pstdev(costs) / statistics.mean(costs)
        if cv > max_cv:
            verdict = "HOLD"
            reasons.append("cost per job differs between sites (spread %.0f%% of the mean, limit %.0f%%): it does not repeat yet" % (100 * cv, 100 * max_cv))
    trend = fleet_trend(rows)
    if len(trend) >= 2:
        first, last = trend[0], trend[-1]
        if last[1] > first[1] and last[2] > first[2]:
            verdict = "HOLD"
            reasons.append("sites grew from %d to %d while the fleet intervention rate rose from %.1f%% to %.1f%%: growing faster than the autonomy improves" % (first[1], last[1], 100 * first[2], 100 * last[2]))
    if verdict == "EXPAND ONE STEP":
        reasons.append("every counted site meets all four thresholds and cost per job repeats across sites; add sites in small steps and run the gate again")
    return {"verdict": verdict, "reasons": reasons, "sites": sites, "cost_spread": cv, "fleet_trend": [{"month": m, "sites": n, "intervention_rate": r} for m, n, r in trend],
            "rules_of_thumb": {"min_sites": min_sites, "window": window, "max_cv": max_cv}}


def report(o):
    L = ["Scale gate: %s" % o["verdict"]]
    for r in o["reasons"]:
        L.append("  - " + r)
    L.append("  Site        months  cost/job  utilization  interventions  retention")
    for s, v in sorted(o["sites"].items()):
        L.append("  %-10s  %6d  %8.2f  %10.0f%%  %12.1f%%  %8.0f%%" % (s, v["months"], v["cost_per_job"], 100 * v["utilization"], 100 * v["intervention_rate"], 100 * v["retention"]))
    if o.get("rules_of_thumb"):
        L.append("  Rules of thumb used (not from the post): min sites %(min_sites)d, window %(window)d months, max cost spread %(max_cv).0f%%" % {**o["rules_of_thumb"], "max_cv": 100 * o["rules_of_thumb"]["max_cv"]})
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("csv")
    ap.add_argument("--max-cost-per-job", type=float)
    ap.add_argument("--min-utilization", type=float)
    ap.add_argument("--max-intervention-rate", type=float)
    ap.add_argument("--min-retention", type=float)
    ap.add_argument("--min-sites", type=int, default=3)
    ap.add_argument("--window", type=int, default=3)
    ap.add_argument("--max-cv", type=float, default=0.15)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        rows = read(a.csv)
        th = {"max_cost_per_job": a.max_cost_per_job, "min_utilization": a.min_utilization, "max_intervention_rate": a.max_intervention_rate, "min_retention": a.min_retention}
        if a.window < 1 or a.min_sites < 1:
            raise ValueError("--window and --min-sites must be at least 1")
        o = evaluate(rows, th, a.min_sites, a.window, a.max_cv)
    except (OSError, ValueError) as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    print(json.dumps(o, indent=2, default=str) if a.json else report(o))
    return 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    sys.exit(main())
