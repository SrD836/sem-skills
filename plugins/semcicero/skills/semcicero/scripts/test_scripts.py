#!/usr/bin/env python3
"""Tests for lift_calc.py and plan_audit.py. Run: python test_scripts.py (standard library only)."""
import copy
import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout, redirect_stderr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lift_calc  # noqa: E402
import plan_audit  # noqa: E402


def run(mod, argv):
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        code = mod.main(argv)
    return code, out.getvalue(), err.getvalue()


class LiftCalc(unittest.TestCase):
    def test_extra_events_matches_hand_calculation(self):
        # 1.54% baseline, +2.3% relative, 10,000 impressions -> 0.0154 * 0.023 * 10000 = 3.542
        self.assertAlmostEqual(lift_calc.extra_events(0.0154, 0.023, 10000), 3.542, places=3)

    def test_sample_size_is_in_the_millions_for_a_small_lift(self):
        n = lift_calc.sample_size_per_arm(0.0154, 0.023)
        self.assertTrue(1_800_000 < n < 2_100_000, n)

    def test_bigger_lift_needs_fewer_impressions(self):
        self.assertLess(lift_calc.sample_size_per_arm(0.02, 0.2), lift_calc.sample_size_per_arm(0.02, 0.02))

    def test_known_textbook_value(self):
        # 10% -> 12% (lift 0.2), alpha 0.05, power 0.8: about 3,841 per group (normal approximation)
        n = lift_calc.sample_size_per_arm(0.10, 0.20)
        self.assertTrue(3800 <= n <= 3900, n)

    def test_cli_text_and_json(self):
        code, out, _ = run(lift_calc, ["--baseline", "0.02", "--lift", "0.023", "--per-post", "400", "--available", "800"])
        self.assertEqual(code, 0)
        self.assertIn("NOT enough", out)
        self.assertIn("posts of 400 impressions", out)
        self.assertIn("smallest detectable", out)
        # 800 impressions at a 2% rate can only detect a huge difference: 2.8 * sqrt(2 * .02 * .98 / 800) = 1.96 points
        code, out, _ = run(lift_calc, ["--baseline", "0.02", "--lift", "0.023", "--available", "800", "--json"])
        data = json.loads(out)
        self.assertTrue(1.9 < data["smallest_detectable_difference_points"] < 2.0, data)
        code, out, _ = run(lift_calc, ["--baseline", "0.02", "--lift", "0.023", "--json"])
        data = json.loads(out)
        self.assertEqual(data["impressions_assumed"], 10000)
        self.assertGreater(data["impressions_needed_per_version"], 1_000_000)

    def test_invalid_input_exits_2(self):
        code, _, err = run(lift_calc, ["--baseline", "1.5", "--lift", "0.1"])
        self.assertEqual(code, 2)
        self.assertIn("error", err)
        code, _, _ = run(lift_calc, ["--baseline", "0.02", "--lift", "0"])
        self.assertEqual(code, 2)


class PlanAudit(unittest.TestCase):
    def setUp(self):
        self.plan = copy.deepcopy(plan_audit.EXAMPLE)

    def levels(self, plan):
        return [lv for lv, _, _ in plan_audit.audit(plan)]

    def test_example_plan_passes(self):
        self.assertNotIn("FAIL", self.levels(self.plan))

    def test_three_biases_fail(self):
        p = self.plan["pieces"][0]
        p["biases"] = ["negativity", "labor", "ikea"]
        p["material"]["ikea"] = "Readers vote on the topic and I publish the winner"
        res = plan_audit.audit(self.plan)
        self.assertTrue(any(lv == "FAIL" and "keep one or two" in m for lv, _, m in res))

    def test_fabricated_material_fails(self):
        self.plan["pieces"][0]["material"]["negativity"] = "A staged confession about a mistake that never happened"
        res = plan_audit.audit(self.plan)
        self.assertTrue(any(lv == "FAIL" and "made up or staged" in m for lv, _, m in res))

    def test_unanswered_and_false_gates_fail(self):
        self.plan["pieces"][0]["gates"]["reveal"] = False
        del self.plan["pieces"][0]["gates"]["exit"]
        msgs = [m for lv, _, m in plan_audit.audit(self.plan) if lv == "FAIL"]
        self.assertTrue(any("answered no" in m for m in msgs))
        self.assertTrue(any("not answered" in m for m in msgs))

    def test_vanity_only_measures_fail(self):
        self.plan["measures"] = [{"name": "views", "kind": "outcome"}, {"name": "followers", "kind": "outcome"}]
        res = plan_audit.audit(self.plan)
        self.assertTrue(any(lv == "FAIL" and "only views" in m for lv, _, m in res))

    def test_stop_rule_needs_a_number(self):
        self.plan["stop_rule"] = "stop when it feels wrong"
        self.assertIn("FAIL", self.levels(self.plan))

    def test_minors_with_money_fail(self):
        self.plan["audience"]["includes_minors"] = True
        self.plan["pieces"][0]["monetized"] = True
        res = plan_audit.audit(self.plan)
        self.assertTrue(any(lv == "FAIL" and "monetized" in m for lv, _, m in res))

    def test_cli_exit_codes(self):
        with tempfile.TemporaryDirectory() as d:
            good = os.path.join(d, "good.json")
            bad = os.path.join(d, "bad.json")
            broken = copy.deepcopy(self.plan)
            broken["pieces"][0]["biases"] = []
            for path, data in ((good, self.plan), (bad, broken)):
                with open(path, "w", encoding="utf-8") as fh:
                    json.dump(data, fh)
            self.assertEqual(run(plan_audit, [good])[0], 0)
            self.assertEqual(run(plan_audit, [bad])[0], 1)
            self.assertEqual(run(plan_audit, [os.path.join(d, "missing.json")])[0], 2)
            code, out, _ = run(plan_audit, ["--example"])
            self.assertEqual(code, 0)
            self.assertIn("pieces", json.loads(out))


if __name__ == "__main__":
    unittest.main(verbosity=2)
