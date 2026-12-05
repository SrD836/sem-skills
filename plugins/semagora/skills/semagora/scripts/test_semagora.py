#!/usr/bin/env python3
"""Tests for the semagora scripts. Run: python test_semagora.py (standard library only)."""
import csv
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
EX = os.path.join(os.path.dirname(HERE), "examples")
sys.path.insert(0, HERE)
import compare_models  # noqa: E402
import job_cost  # noqa: E402
import scale_gate  # noqa: E402
import screen  # noqa: E402

BASE = {"capex_per_unit": 100000, "units": 2, "life_years": 5, "cost_of_capital": 0.10, "hours_per_day": 10, "days_per_year": 300, "jobs_per_run_hour": 10}


def run(script, *args, stdin=None):
    p = subprocess.run([sys.executable, os.path.join(HERE, script), *args], capture_output=True, text=True, input=stdin, encoding="utf-8")
    return p.returncode, p.stdout, p.stderr


class JobCost(unittest.TestCase):
    def test_capital_recovery_factor(self):
        self.assertAlmostEqual(job_cost.crf(0.10, 5), 0.2637974, places=6)
        self.assertAlmostEqual(job_cost.crf(0, 4), 0.25)

    def test_cost_per_job_by_hand(self):
        # 2 units x 10 h x 300 d x 10 jobs/h = 60,000 jobs; capital only: 200,000 * 0.2637974 / 60,000
        res = job_cost.compute(BASE)
        self.assertAlmostEqual(res["jobs_per_year"], 60000)
        self.assertAlmostEqual(res["cost_per_job"], 200000 * 0.2637974 / 60000, places=4)

    def test_running_costs_add_up(self):
        spec = dict(BASE, intervention_rate=0.1, minutes_per_intervention=6, human_cost_per_hour=30, energy_cost_per_job=0.2, maintenance_pct=0.05)
        res = job_cost.compute(spec)
        interventions = 0.1 * 6 / 60 * 30  # 0.30 per job
        maintenance = 200000 * 0.05 / 60000
        self.assertAlmostEqual(res["breakdown_per_job"]["interventions"], interventions)
        self.assertAlmostEqual(res["cost_per_job"], res["capital_per_job"] + maintenance + interventions + 0.2, places=6)

    def test_residual_lowers_capital_cost(self):
        self.assertLess(job_cost.compute(dict(BASE, residual_pct=0.2))["capital_per_job"], job_cost.compute(BASE)["capital_per_job"])

    def test_supervisors_round_up(self):
        res = job_cost.compute(dict(BASE, units=7, units_per_supervisor=3, supervisor_cost_per_year=1000))
        self.assertEqual(res["supervisors"], 3)

    def test_breakeven_utilization_is_consistent(self):
        spec = dict(BASE, demand_utilization=0.9, maintenance_pct=0.05, energy_cost_per_job=0.1, incumbent_cost_per_job=1.5)
        res = job_cost.compute(spec)
        u = res["breakeven_demand_utilization"]
        again = job_cost.compute(dict(spec, demand_utilization=u))
        self.assertAlmostEqual(again["cost_per_job"], 1.5, places=6)

    def test_breakeven_never_when_running_cost_too_high(self):
        res = job_cost.compute(dict(BASE, energy_cost_per_job=2.0, incumbent_cost_per_job=1.0))
        self.assertIsNone(res["breakeven_demand_utilization"])

    def test_lower_demand_raises_cost(self):
        self.assertGreater(job_cost.compute(dict(BASE, demand_utilization=0.5))["cost_per_job"], job_cost.compute(BASE)["cost_per_job"])

    def test_bad_input_rejected(self):
        for bad in (dict(BASE, units=0), dict(BASE, uptime=1.5), dict(BASE, capex_per_unit=-1), dict(BASE, hours_per_day=25), {k: v for k, v in BASE.items() if k != "units"}, dict(BASE, units="2")):
            with self.assertRaises(ValueError):
                job_cost.compute(bad)

    def test_cli_example_and_override(self):
        code, out, _ = run("job_cost.py", os.path.join(EX, "crossdock-illustrative.json"))
        self.assertEqual(code, 0)
        self.assertIn("Cost per completed job", out)
        code, out, _ = run("job_cost.py", os.path.join(EX, "crossdock-illustrative.json"), "--json", "--set", "demand_utilization=0.5")
        self.assertEqual(code, 0)
        self.assertGreater(json.loads(out)["cost_per_job"], 1.7)
        code, _, err = run("job_cost.py", os.path.join(EX, "no-such-file.json"))
        self.assertEqual(code, 2)
        self.assertIn("error", err)


class Compare(unittest.TestCase):
    SPEC = {"incumbent_cost_per_job": 50, "market_price_per_job": 70, "run_cost_per_job": 20, "unit_build_cost": 40000, "jobs_per_unit_per_year": 1000,
            "supplier_share_of_savings": 0.5, "buyer_keep_share": 0.3, "service_discount": 0.1, "service_overhead_pct": 0.0, "cost_of_capital": 0.10, "life_years": 5}

    def test_sell_model_matches_hand_calc(self):
        af = (1 - 1.1 ** -5) / 0.1
        o = compare_models.compute(self.SPEC)
        price = 0.5 * 30 * 1000 * af
        self.assertAlmostEqual(o["models"]["A"]["price_per_unit"], price, places=4)
        self.assertAlmostEqual(o["models"]["A"]["supplier_npv_per_unit"], price - 40000, places=4)
        self.assertAlmostEqual(o["models"]["A"]["customer_npv_per_unit"], 30 * 1000 * af - price, places=4)

    def test_operate_model_matches_hand_calc(self):
        af = (1 - 1.1 ** -5) / 0.1
        o = compare_models.compute(self.SPEC)
        self.assertAlmostEqual(o["models"]["B"]["supplier_npv_per_unit"], (63 - 20) * 1000 * af - 40000, places=4)

    def test_volume_risk_falls_on_operator_models_only(self):
        o = compare_models.compute(self.SPEC, stress=0.5)
        self.assertAlmostEqual(o["models"]["A"]["supplier_npv_at_stress"], o["models"]["A"]["supplier_npv_per_unit"])
        for m in ("B", "C"):
            self.assertLess(o["models"][m]["supplier_npv_at_stress"], o["models"][m]["supplier_npv_per_unit"])

    def test_break_even_volume_gives_zero_npv(self):
        o = compare_models.compute(self.SPEC)
        f = o["models"]["B"]["break_even_volume_factor"]
        again = compare_models.compute(self.SPEC, stress=f)
        self.assertAlmostEqual(again["models"]["B"]["supplier_npv_at_stress"], 0, places=4)

    def test_no_saving_means_no_model(self):
        o = compare_models.compute(dict(self.SPEC, run_cost_per_job=55))
        self.assertEqual(o["models"], {})
        self.assertIn("NO SAVING", o["verdict"])

    def test_defaults_are_reported_as_assumptions(self):
        spec = {k: v for k, v in self.SPEC.items() if k not in ("supplier_share_of_savings", "service_discount")}
        o = compare_models.compute(spec)
        self.assertIn("supplier_share_of_savings", o["assumed_defaults"])
        self.assertNotIn("buyer_keep_share", o["assumed_defaults"])

    def test_cli_with_job_cost(self):
        code, out, _ = run("compare_models.py", os.path.join(EX, "crossdock-pricing.json"), "--job-cost", os.path.join(EX, "crossdock-illustrative.json"), "--json")
        self.assertEqual(code, 0)
        o = json.loads(out)
        self.assertEqual(set(o["models"]), {"A", "B", "C"})
        code, _, _ = run("compare_models.py", os.path.join(EX, "crossdock-pricing.json"))
        self.assertEqual(code, 2)  # missing run cost and build cost without --job-cost


def sc(scores, ev=True, **extra):
    keys = ["labor_constraint", "fragmentation", "slow_incumbents", "throughput"]
    d = {"tests": {k: {"score": s, "evidence": "x" if ev else ""} for k, s in zip(keys, scores)}}
    d.update(extra)
    return d


class Screen(unittest.TestCase):
    def test_all_pass_operates(self):
        self.assertTrue(screen.evaluate(sc([2, 2, 2, 2]))["verdict"].startswith("OPERATE"))

    def test_throughput_zero_sells_the_tool_even_with_high_total(self):
        self.assertEqual(screen.evaluate(sc([2, 2, 2, 0]))["verdict"], "SELL THE TOOL")

    def test_mixed_is_hybrid(self):
        self.assertEqual(screen.evaluate(sc([2, 1, 0, 1]))["verdict"], "HYBRID")

    def test_low_total_sells(self):
        self.assertEqual(screen.evaluate(sc([1, 1, 0, 1]))["verdict"], "SELL THE TOOL")

    def test_score_without_evidence_counts_as_zero(self):
        o = screen.evaluate(sc([2, 2, 2, 2], ev=False))
        self.assertEqual(o["total"], 0)
        self.assertTrue(any("no evidence" in f for f in o["flags"]))
        self.assertEqual(o["verdict"], "SELL THE TOOL")

    def test_external_costs_downgrade_operate(self):
        o = screen.evaluate(sc([2, 2, 2, 2], external_cost_share=0.7))
        self.assertEqual(o["verdict"], "HYBRID")

    def test_capability_gaps_listed(self):
        o = screen.evaluate(sc([2, 2, 2, 2], capabilities={"win_customers": True, "price_jobs": True, "finance_insure_fleet": False, "field_operations": True}))
        self.assertTrue(any("finance and insure" in f for f in o["flags"]))

    def test_bad_input(self):
        with self.assertRaises(ValueError):
            screen.evaluate(sc([3, 2, 2, 2]))
        with self.assertRaises(ValueError):
            screen.evaluate({"tests": {}})

    def test_examples(self):
        for name, verdict in (("screen-office-cleaning.json", "SELL THE TOOL"), ("screen-crossdock.json", "OPERATE")):
            code, out, _ = run("screen.py", os.path.join(EX, name), "--json")
            self.assertEqual(code, 0)
            self.assertTrue(json.loads(out)["verdict"].startswith(verdict))


HEADER = "site,month,jobs,cost_per_job,utilization,interventions,customers,customers_lost\n"


def rows_for(site, n, cost=1.9, util=0.75, interventions=40, start=1, jobs=1000, customers=10, lost=0):
    out = []
    for i in range(n):
        out.append(dict(site=site, month="2026-%02d" % (start + i), jobs=jobs, cost_per_job=cost, utilization=util, interventions=interventions, customers=customers, customers_lost=lost))
    return out


def to_csv(rows):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=scale_gate.COLS)
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def parse(rows):
    path = tempfile.mktemp(suffix=".csv")
    with open(path, "w", newline="", encoding="utf-8") as fh:
        fh.write(to_csv(rows))
    try:
        return scale_gate.read(path)
    finally:
        os.remove(path)


TH = dict(max_cost_per_job=2.0, min_utilization=0.7, max_intervention_rate=0.05, min_retention=0.95)


class Gate(unittest.TestCase):
    def test_undefined_without_thresholds(self):
        o = scale_gate.evaluate(parse(rows_for("a", 3)), {})
        self.assertEqual(o["verdict"], "UNDEFINED")

    def test_expand_when_three_sites_repeat(self):
        rows = rows_for("a", 4, cost=1.90) + rows_for("b", 4, cost=1.95) + rows_for("c", 4, cost=1.92)
        self.assertEqual(scale_gate.evaluate(parse(rows), TH)["verdict"], "EXPAND ONE STEP")

    def test_hold_with_too_few_sites(self):
        rows = rows_for("a", 4) + rows_for("b", 4)
        o = scale_gate.evaluate(parse(rows), TH)
        self.assertEqual(o["verdict"], "HOLD")
        self.assertTrue(any("at least 3" in r for r in o["reasons"]))

    def test_young_sites_not_counted(self):
        rows = rows_for("a", 4) + rows_for("b", 4) + rows_for("c", 2)
        o = scale_gate.evaluate(parse(rows), TH)
        self.assertEqual(o["verdict"], "HOLD")
        self.assertTrue(any("fewer than 3 months" in r for r in o["reasons"]))

    def test_one_failing_site_holds(self):
        rows = rows_for("a", 4) + rows_for("b", 4) + rows_for("c", 4, interventions=90)
        o = scale_gate.evaluate(parse(rows), TH)
        self.assertEqual(o["verdict"], "HOLD")
        self.assertTrue(any(r.startswith("c:") for r in o["reasons"]))

    def test_spread_between_sites_holds(self):
        rows = rows_for("a", 4, cost=1.2) + rows_for("b", 4, cost=1.9) + rows_for("c", 4, cost=1.95)
        o = scale_gate.evaluate(parse(rows), TH)
        self.assertEqual(o["verdict"], "HOLD")
        self.assertTrue(any("does not repeat" in r for r in o["reasons"]))

    def test_retention_is_compounded_over_window(self):
        rows = rows_for("a", 3, customers=10, lost=1)
        v = scale_gate.per_site(parse(rows), 3)["a"]
        self.assertAlmostEqual(v["retention"], 0.9 ** 3)

    def test_growth_faster_than_autonomy_flags(self):
        # site count grows 1 -> 3 while the fleet intervention rate rises from 2% to 4.5%
        rows = rows_for("a", 4, interventions=20) + rows_for("b", 3, start=2, interventions=45) + rows_for("c", 2, start=3, interventions=45)
        rows = [r for r in rows]
        o = scale_gate.evaluate(parse(rows), dict(TH, max_intervention_rate=0.10), min_sites=1)
        self.assertTrue(any("growing faster" in r for r in o["reasons"]))

    def test_bad_csv(self):
        for bad in ("a,b\n1,2\n", HEADER + "a,2026-01,0,1,0.5,1,1,0\n", HEADER + "a,2026-1,10,1,0.5,1,1,0\n", HEADER + "a,2026-01,10,x,0.5,1,1,0\n", HEADER):
            path = tempfile.mktemp(suffix=".csv")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(bad)
            try:
                with self.assertRaises(ValueError):
                    scale_gate.read(path)
            finally:
                os.remove(path)

    def test_cli_example(self):
        code, out, _ = run("scale_gate.py", os.path.join(EX, "sites-example.csv"), "--max-cost-per-job", "2.0", "--min-utilization", "0.7", "--max-intervention-rate", "0.06", "--min-retention", "0.95")
        self.assertEqual(code, 0)
        self.assertIn("HOLD", out)
        code, out, _ = run("scale_gate.py", os.path.join(EX, "sites-example.csv"))
        self.assertIn("UNDEFINED", out)
        code, _, err = run("scale_gate.py", os.path.join(EX, "missing.csv"))
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main(verbosity=1)
