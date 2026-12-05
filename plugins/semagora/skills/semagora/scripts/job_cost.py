#!/usr/bin/env python3
"""Cost per completed job for a robot or AI-automated operation. Standard library only.

Usage:
  python job_cost.py spec.json [--set key=value ...] [--json]
  cat spec.json | python job_cost.py - --json

The spec is a JSON object (see examples/crossdock-illustrative.json). Money is in any one currency;
the script never converts. Every input is yours: nothing here is market data.

What it answers: what does one completed job cost to deliver, split into capital and running cost,
and at what demand utilization does that cost fall to a target (usually the incumbent's cost per job).
"""
import argparse
import json
import math
import sys

REQUIRED = ["capex_per_unit", "units", "life_years", "cost_of_capital", "hours_per_day", "days_per_year", "jobs_per_run_hour"]
DEFAULTS = {
    "residual_pct": 0.0,             # resale value at the end of life, as a share of capex
    "uptime": 1.0,                   # share of scheduled hours the unit is actually available
    "demand_utilization": 1.0,       # share of capacity that finds a buyer (the throughput limit)
    "intervention_rate": 0.0,        # share of jobs that need a person to step in
    "minutes_per_intervention": 0.0,
    "human_cost_per_hour": 0.0,      # fully loaded cost of the person who steps in
    "units_per_supervisor": 0.0,     # 0 means no standing supervision
    "supervisor_cost_per_year": 0.0,
    "maintenance_pct": 0.0,          # per year, share of total capex
    "insurance_pct": 0.0,            # per year, share of total capex
    "energy_cost_per_job": 0.0,
    "site_overhead_per_year": 0.0,   # rent, software, management of the site
    "failed_job_rate": 0.0,          # share of jobs that fail and must be redone or refunded
    "cost_per_failed_job": 0.0,
    "other_variable_cost_per_job": 0.0,
    "incumbent_cost_per_job": None,  # optional: what the same job costs the current way
}
RATES = ["residual_pct", "uptime", "demand_utilization", "intervention_rate", "failed_job_rate", "maintenance_pct", "insurance_pct"]


def crf(rate, years):
    """Capital recovery factor: the yearly payment that repays 1 over `years` at `rate`."""
    if rate == 0:
        return 1.0 / years
    return rate / (1 - (1 + rate) ** -years)


def validate(cfg):
    for k in REQUIRED:
        if k not in cfg:
            raise ValueError("missing required field: %s" % k)
    for k, v in cfg.items():
        if k in ("name", "note") or v is None:
            continue
        if not isinstance(v, (int, float)) or isinstance(v, bool):
            raise ValueError("field %s must be a number, got %r" % (k, v))
        if v < 0:
            raise ValueError("field %s must not be negative" % k)
    for k in ("units", "life_years", "hours_per_day", "days_per_year", "jobs_per_run_hour"):
        if cfg[k] <= 0:
            raise ValueError("field %s must be greater than 0" % k)
    if cfg["hours_per_day"] > 24 or cfg["days_per_year"] > 366:
        raise ValueError("hours_per_day is at most 24 and days_per_year at most 366")
    for k in RATES:
        if cfg.get(k, 0) > 1:
            raise ValueError("field %s is a share between 0 and 1, got %r" % (k, cfg[k]))
    if cfg.get("uptime", 1.0) == 0 or cfg.get("demand_utilization", 1.0) == 0:
        raise ValueError("uptime and demand_utilization must be above 0")


def compute(spec):
    cfg = dict(DEFAULTS)
    cfg.update(spec)
    validate(cfg)
    n, r, units = cfg["life_years"], cfg["cost_of_capital"], cfg["units"]
    total_capex = cfg["capex_per_unit"] * units
    residual_pv = total_capex * cfg["residual_pct"] / (1 + r) ** n
    capital_per_year = (total_capex - residual_pv) * crf(r, n)
    capacity = units * cfg["hours_per_day"] * cfg["days_per_year"] * cfg["jobs_per_run_hour"] * cfg["uptime"]
    jobs = capacity * cfg["demand_utilization"]
    supervisors = math.ceil(units / cfg["units_per_supervisor"]) if cfg["units_per_supervisor"] else 0
    fixed = {
        "capital": capital_per_year,
        "maintenance": total_capex * cfg["maintenance_pct"],
        "insurance": total_capex * cfg["insurance_pct"],
        "supervision": supervisors * cfg["supervisor_cost_per_year"],
        "site_overhead": cfg["site_overhead_per_year"],
    }
    var_per_job = {
        "interventions": cfg["intervention_rate"] * cfg["minutes_per_intervention"] / 60.0 * cfg["human_cost_per_hour"],
        "energy": cfg["energy_cost_per_job"],
        "failed_jobs": cfg["failed_job_rate"] * cfg["cost_per_failed_job"],
        "other": cfg["other_variable_cost_per_job"],
    }
    fixed_total = sum(fixed.values())
    var_total = sum(var_per_job.values())
    cost_per_job = fixed_total / jobs + var_total
    out = {
        "name": cfg.get("name", ""),
        "jobs_per_year": jobs,
        "capacity_jobs_per_year": capacity,
        "supervisors": supervisors,
        "annual_fixed": fixed,
        "variable_per_job": var_per_job,
        "cost_per_job": cost_per_job,
        "capital_per_job": fixed["capital"] / jobs,
        "cost_per_job_excl_capital": cost_per_job - fixed["capital"] / jobs,
        "breakdown_per_job": {**{k: v / jobs for k, v in fixed.items()}, **var_per_job},
        "units": units,
        "capex_per_unit": cfg["capex_per_unit"],
        "jobs_per_unit_per_year": jobs / units,
    }
    target = cfg.get("incumbent_cost_per_job")
    if target is not None:
        out["incumbent_cost_per_job"] = target
        out["margin_vs_incumbent_per_job"] = target - cost_per_job
        out["breakeven_demand_utilization"] = breakeven_utilization(cfg, fixed_total, var_total, capacity, target)
    return out


def breakeven_utilization(cfg, fixed_total, var_total, capacity, target):
    """Demand utilization at which cost per job equals `target`; None if it can never get there."""
    if target <= var_total:
        return None
    u = fixed_total / (capacity * (target - var_total))
    return u  # may be above 1: then even full demand does not reach the target


def sensitivities(spec):
    base = compute(spec)["cost_per_job"]
    cfg = dict(DEFAULTS)
    cfg.update(spec)
    cases = []

    def case(label, **changes):
        s = dict(spec)
        s.update(changes)
        try:
            c = compute(s)["cost_per_job"]
        except ValueError:
            return
        cases.append((label, c, c - base))

    case("demand utilization halves", demand_utilization=cfg["demand_utilization"] * 0.5)
    case("intervention rate doubles (capped at 100%)", intervention_rate=min(1.0, cfg["intervention_rate"] * 2))
    case("capex per unit +25%", capex_per_unit=cfg["capex_per_unit"] * 1.25)
    case("uptime 10 points lower", uptime=max(0.01, cfg["uptime"] - 0.10))
    case("cost of capital +5 points", cost_of_capital=cfg["cost_of_capital"] + 0.05)
    return base, cases


def money(x):
    return "{:,.2f}".format(x)


def report(res, base, cases):
    lines = []
    lines.append("Job cost: %s" % (res["name"] or "(unnamed)"))
    lines.append("  Jobs per year: %s (capacity %s)" % ("{:,.0f}".format(res["jobs_per_year"]), "{:,.0f}".format(res["capacity_jobs_per_year"])))
    lines.append("  Supervisors: %d" % res["supervisors"])
    lines.append("  Cost per completed job: %s  (capital %s, running %s)" % (money(res["cost_per_job"]), money(res["capital_per_job"]), money(res["cost_per_job_excl_capital"])))
    lines.append("  Breakdown per job:")
    for k, v in sorted(res["breakdown_per_job"].items(), key=lambda kv: -kv[1]):
        if v:
            lines.append("    %-14s %s  (%.0f%%)" % (k, money(v), 100 * v / res["cost_per_job"]))
    if "incumbent_cost_per_job" in res:
        lines.append("  Incumbent cost per job: %s -> margin per job %s" % (money(res["incumbent_cost_per_job"]), money(res["margin_vs_incumbent_per_job"])))
        be = res["breakeven_demand_utilization"]
        if be is None:
            lines.append("  Break-even demand utilization: never (running cost per job alone is above the incumbent's cost)")
        elif be > 1:
            lines.append("  Break-even demand utilization: %.0f%% (above 100%%: even full demand does not reach the incumbent's cost)" % (be * 100))
        else:
            lines.append("  Break-even demand utilization: %.0f%%" % (be * 100))
    lines.append("  Sensitivity (cost per job, change):")
    for label, c, d in cases:
        lines.append("    %-44s %s  (%+.2f)" % (label, money(c), d))
    return "\n".join(lines)


def load(path):
    text = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
    return json.loads(text)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("spec", help="JSON file, or - for stdin")
    ap.add_argument("--set", action="append", default=[], metavar="KEY=VALUE", help="override a field (repeatable)")
    ap.add_argument("--json", action="store_true", help="print JSON instead of text")
    a = ap.parse_args(argv)
    try:
        spec = load(a.spec)
        for kv in a.set:
            k, _, v = kv.partition("=")
            spec[k.strip()] = float(v)
        res = compute(spec)
        base, cases = sensitivities(spec)
    except (OSError, ValueError) as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    if a.json:
        res["sensitivity"] = [{"case": l, "cost_per_job": c, "change": d} for l, c, d in cases]
        print(json.dumps(res, indent=2))
    else:
        print(report(res, base, cases))
    return 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    sys.exit(main())
