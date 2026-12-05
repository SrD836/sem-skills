#!/usr/bin/env python3
"""Compare three ways to earn money from an automation that cuts the cost of a job. Standard library only.

  A  SELL    the machine or tool once (the buyer runs it and keeps the jobs)
  C  OUTCOME charge a fee per completed job (you run the machine, the customer keeps its own customers)
  B  OPERATE run the whole service and sell it to the end customer at (almost) the market price

Usage:
  python compare_models.py spec.json [--job-cost job_cost_spec.json] [--stress 0.5] [--json]

With --job-cost the running cost per job and the build cost per unit come from job_cost.py, so both
scripts share one set of assumptions. Without it, put `run_cost_per_job` (excluding capital) and
`unit_build_cost` in the spec. Defaults marked (assumption) are placeholders, not facts: say so when you report them.

All money is in one currency. Nothing here is market data and none of it is advice.
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import job_cost  # noqa: E402

DEFAULTS = {
    "supplier_share_of_savings": 0.50,  # (assumption) share of the buyer's lifetime saving a buyer will pay for the machine
    "buyer_keep_share": 0.30,           # (assumption) share of the per-job saving the customer keeps under an outcome fee
    "service_discount": 0.10,           # (assumption) price cut versus market needed to win customers when you operate
    "service_overhead_pct": 0.08,       # (assumption) sales, billing and management as a share of revenue when you operate or charge per job
    "cost_of_capital": 0.10,
    "life_years": 5,
}
ASSUMED = ["supplier_share_of_savings", "buyer_keep_share", "service_discount", "service_overhead_pct"]


def annuity(rate, years):
    return years if rate == 0 else (1 - (1 + rate) ** -years) / rate


def compute(spec, jc_spec=None, stress=0.5):
    cfg = dict(DEFAULTS)
    assumed = [k for k in ASSUMED if k not in spec]
    cfg.update(spec)
    if jc_spec is not None:
        res = job_cost.compute(jc_spec)
        cfg.setdefault("run_cost_per_job", res["cost_per_job_excl_capital"])
        cfg.setdefault("unit_build_cost", res["capex_per_unit"])
        cfg.setdefault("jobs_per_unit_per_year", res["jobs_per_unit_per_year"])
        cfg["cost_of_capital"] = spec.get("cost_of_capital", jc_spec.get("cost_of_capital", cfg["cost_of_capital"]))
        cfg["life_years"] = spec.get("life_years", jc_spec.get("life_years", cfg["life_years"]))
        cfg.setdefault("capital_charge_per_job", res["capital_per_job"])
        cfg.setdefault("units", res["units"])
        cfg.setdefault("name", res["name"])
    for k in ("incumbent_cost_per_job", "market_price_per_job", "run_cost_per_job", "unit_build_cost", "jobs_per_unit_per_year"):
        if k not in cfg:
            raise ValueError("missing field: %s (or pass --job-cost)" % k)
        if not isinstance(cfg[k], (int, float)) or cfg[k] < 0:
            raise ValueError("field %s must be a non-negative number" % k)
    for k in ("supplier_share_of_savings", "buyer_keep_share", "service_discount", "service_overhead_pct"):
        if not 0 <= cfg[k] <= 1:
            raise ValueError("field %s must be between 0 and 1" % k)
    if cfg["jobs_per_unit_per_year"] <= 0 or cfg["life_years"] <= 0:
        raise ValueError("jobs_per_unit_per_year and life_years must be above 0")

    r, n = cfg["cost_of_capital"], cfg["life_years"]
    af = annuity(r, n)
    build = cfg["unit_build_cost"]
    jobs = cfg["jobs_per_unit_per_year"]
    run = cfg["run_cost_per_job"]
    inc = cfg["incumbent_cost_per_job"]
    price = cfg["market_price_per_job"]
    capital_charge_per_job = cfg.get("capital_charge_per_job", build * (r / (1 - (1 + r) ** -n) if r else 1.0 / n) / jobs)
    full = run + capital_charge_per_job              # total cost per job for whoever owns the machine
    gross_saving = inc - run                          # per job, before paying for the machine
    net_saving = inc - full                           # per job, after paying for the machine

    out = {"name": cfg.get("name", ""), "assumed_defaults": assumed, "per_job": {
        "incumbent_cost": inc, "run_cost": run, "capital_charge": capital_charge_per_job, "full_cost": full,
        "gross_saving": gross_saving, "net_saving": net_saving, "market_price": price}}
    if gross_saving <= 0:
        out["verdict"] = "NO SAVING: the running cost alone is not below the incumbent's cost, so no pricing model works. Fix the cost first."
        out["models"] = {}
        return out

    def supplier_npv(model, f):
        """NPV per unit to whoever builds the machine, with volume scaled by f."""
        j = jobs * f
        if model == "A":
            return cfg["supplier_share_of_savings"] * gross_saving * jobs * af - build   # price is set on planned volume
        if model == "C":
            fee = inc - cfg["buyer_keep_share"] * net_saving
            cash = (fee * (1 - cfg["service_overhead_pct"]) - run) * j
            return cash * af - build
        rev = price * (1 - cfg["service_discount"])
        cash = (rev * (1 - cfg["service_overhead_pct"]) - run) * j
        return cash * af - build

    models = {}
    pv_gross = gross_saving * jobs * af
    price_a = cfg["supplier_share_of_savings"] * pv_gross
    fee_c = inc - cfg["buyer_keep_share"] * net_saving
    rev_b = price * (1 - cfg["service_discount"])
    for m, label in (("A", "Sell the machine"), ("C", "Fee per completed job"), ("B", "Operate the service")):
        npv = supplier_npv(m, 1.0)
        npv_s = supplier_npv(m, stress)
        entry = {"label": label, "supplier_npv_per_unit": npv, "supplier_npv_at_stress": npv_s,
                 "capital_at_risk_per_unit": 0.0 if m == "A" else build}
        if m == "A":
            entry["price_per_unit"] = price_a
            entry["customer_npv_per_unit"] = pv_gross - price_a
            entry["volume_risk_borne_by"] = "buyer"
            entry["break_even_volume_factor"] = None
        else:
            contrib_full = supplier_npv(m, 1.0) + build  # PV of the cash flows at full volume
            entry["break_even_volume_factor"] = (build / contrib_full) if contrib_full > 0 else None
            entry["volume_risk_borne_by"] = "you"
            if m == "C":
                entry["fee_per_job"] = fee_c
                entry["customer_saving_per_job"] = inc - fee_c
                entry["customer_npv_per_unit"] = (inc - fee_c) * jobs * af
            else:
                entry["price_per_job"] = rev_b
                entry["customer_saving_per_job"] = price - rev_b
                entry["customer_npv_per_unit"] = (price - rev_b) * jobs * af
        models[m] = entry
    out["models"] = models
    out["stress_factor"] = stress
    best = max(models, key=lambda k: models[k]["supplier_npv_per_unit"])
    best_s = max(models, key=lambda k: models[k]["supplier_npv_at_stress"])
    out["best_at_planned_volume"] = best
    out["best_at_stress_volume"] = best_s
    return out


def fmt(x):
    return "{:,.0f}".format(x) if abs(x) >= 1000 else "{:,.2f}".format(x)


def report(o):
    L = ["Pricing models: %s" % (o["name"] or "(unnamed)")]
    p = o["per_job"]
    L.append("  Per job: incumbent %s | run %s + capital %s = full cost %s | saving before capital %s, after %s | market price %s" % (
        fmt(p["incumbent_cost"]), fmt(p["run_cost"]), fmt(p["capital_charge"]), fmt(p["full_cost"]), fmt(p["gross_saving"]), fmt(p["net_saving"]), fmt(p["market_price"])))
    if o["assumed_defaults"]:
        L.append("  Placeholder defaults used (state them as assumptions): " + ", ".join(o["assumed_defaults"]))
    if not o["models"]:
        L.append("  " + o["verdict"])
        return "\n".join(L)
    L.append("  Supplier NPV per unit, at planned volume and at %.0f%% of it:" % (100 * o["stress_factor"]))
    L.append("    %-26s %14s %14s %16s  %s" % ("model", "planned", "stressed", "capital at risk", "volume risk"))
    for m in ("A", "C", "B"):
        e = o["models"][m]
        L.append("    %-26s %14s %14s %16s  %s" % ("%s %s" % (m, e["label"]), fmt(e["supplier_npv_per_unit"]), fmt(e["supplier_npv_at_stress"]), fmt(e["capital_at_risk_per_unit"]), e["volume_risk_borne_by"]))
        extra = []
        if "price_per_unit" in e:
            extra.append("machine price %s" % fmt(e["price_per_unit"]))
        if "fee_per_job" in e:
            extra.append("fee per job %s" % fmt(e["fee_per_job"]))
        if "price_per_job" in e:
            extra.append("price per job %s" % fmt(e["price_per_job"]))
        extra.append("customer NPV per unit %s" % fmt(e["customer_npv_per_unit"]))
        if e["break_even_volume_factor"] is not None:
            extra.append("breaks even at %.0f%% of planned volume" % (100 * e["break_even_volume_factor"]))
        elif m != "A":
            extra.append("never recovers the build cost")
        L.append("        " + "; ".join(extra))
    L.append("  Best at planned volume: %s. Best at stressed volume: %s." % (o["best_at_planned_volume"], o["best_at_stress_volume"]))
    L.append("  Read this as a map of who carries the risk, not as a forecast: the shares and discounts are assumptions.")
    return "\n".join(L)


def load(path):
    return json.loads(sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read())


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("spec")
    ap.add_argument("--job-cost", help="job_cost.py spec to take run cost and build cost from")
    ap.add_argument("--stress", type=float, default=0.5, help="volume factor for the stress case (default 0.5)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        spec = load(a.spec)
        jc = load(a.job_cost) if a.job_cost else None
        if not 0 < a.stress <= 1:
            raise ValueError("--stress must be above 0 and at most 1")
        o = compute(spec, jc, a.stress)
    except (OSError, ValueError) as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    print(json.dumps(o, indent=2) if a.json else report(o))
    return 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    sys.exit(main())
