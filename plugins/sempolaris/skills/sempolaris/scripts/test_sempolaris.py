#!/usr/bin/env python3
"""Tests for the sempolaris scripts. Run: python test_sempolaris.py   (standard library only)."""
import contextlib
import datetime as dt
import io
import json
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import compass_lint  # noqa: E402
import week_report  # noqa: E402
from sempolaris_lib import load_compass, sessions_per_week  # noqa: E402

EX = os.path.join(os.path.dirname(HERE), "examples")
MARTA = os.path.join(EX, "marta", "compass.json")
LOG = os.path.join(EX, "marta", "log.csv")
MESSY = os.path.join(EX, "messy", "compass.json")


def run(module, argv):
    """Run a script's main() and return (exit code, stdout, stderr)."""
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = module.main(argv)
    return code, out.getvalue(), err.getvalue()


class TempFiles(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def write(self, name, text):
        path = os.path.join(self.tmp.name, name)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        return path


class TestCadence(unittest.TestCase):
    def test_known_cadences(self):
        self.assertEqual(sessions_per_week("daily"), 7)
        self.assertEqual(sessions_per_week("Weekdays"), 5)
        self.assertEqual(sessions_per_week("weekly"), 1)
        self.assertEqual(sessions_per_week("3x/week"), 3)
        self.assertEqual(sessions_per_week("2 times per week"), 2)
        self.assertEqual(sessions_per_week("monthly"), 0.25)

    def test_unreadable_cadence_is_none_not_a_guess(self):
        for text in ("sometimes", "", "3", None, 5):
            self.assertIsNone(sessions_per_week(text))


class TestLint(TempFiles):
    def test_marta_is_clean_and_budget_is_480_minutes(self):
        errors, warnings, budget = compass_lint.lint(load_compass(MARTA))
        self.assertEqual((errors, warnings), ([], []))
        # 75 + 90 + 60 + 90 + 90 + 75 = 480 minutes = 8 hours of 16 free
        self.assertEqual(budget["planned_minutes"], 480)
        self.assertEqual(budget["share"], 0.5)

    def test_messy_reports_each_mistake(self):
        errors, warnings, _ = compass_lint.lint(load_compass(MESSY))
        codes = {e["code"] for e in errors}
        self.assertTrue({"CUE-VAGUE", "VALUE-NO-RULE", "RULE-MISSING-FIELD", "RULE-CADENCE-UNREADABLE",
                         "BUDGET-OVER", "GOAL-MISSING-FIELD", "GOAL-UNKNOWN-VALUE"} <= codes, codes)
        wcodes = {w["code"] for w in warnings}
        self.assertTrue({"VALUE-LOOKS-LIKE-GOAL", "SWAP-NOTHING", "MINIMUM-NOT-SMALL", "SAME-CUE", "GOAL-NO-DEADLINE"} <= wcodes, wcodes)

    def test_exit_codes(self):
        self.assertEqual(run(compass_lint, [MARTA])[0], 0)
        self.assertEqual(run(compass_lint, [MESSY])[0], 1)
        self.assertEqual(run(compass_lint, [os.path.join(self.tmp.name, "nope.json")])[0], 2)
        bad = self.write("bad.json", "{not json")
        code, _out, err = run(compass_lint, [bad])
        self.assertEqual(code, 2)
        self.assertIn("not valid JSON", err)

    def test_json_output_is_parseable(self):
        code, out, _ = run(compass_lint, [MESSY, "--json"])
        data = json.loads(out)
        self.assertEqual(code, 1)
        self.assertGreater(len(data["errors"]), 0)
        self.assertIn("planned_minutes", data["budget"])

    def test_missing_free_hours_is_an_error(self):
        data = load_compass(MARTA)
        del data["week_hours_free"]
        path = self.write("c.json", json.dumps(data))
        errors, _w, _b = compass_lint.lint(load_compass(path))
        self.assertIn("BUDGET-UNKNOWN", {e["code"] for e in errors})

    def test_value_that_can_be_finished_is_questioned(self):
        for text in ("Lose 10 kg", "Become a manager", "Read 30 books a year", "Save 5000 euros"):
            data = load_compass(MARTA)
            data["values"][0]["statement"] = text
            _e, warnings, _b = compass_lint.lint(data)
            self.assertIn("VALUE-LOOKS-LIKE-GOAL", {w["code"] for w in warnings}, text)

    def test_directions_are_not_flagged(self):
        for text in ("I want to keep learning hard things.", "I want to be a present parent.", "Move my body daily in ways I enjoy."):
            data = load_compass(MARTA)
            data["values"][0]["statement"] = text
            _e, warnings, _b = compass_lint.lint(data)
            self.assertNotIn("VALUE-LOOKS-LIKE-GOAL", {w["code"] for w in warnings}, text)

    def test_minimum_above_normal_is_an_error(self):
        data = load_compass(MARTA)
        data["values"][0]["rules"][0]["minimum_minutes"] = 40
        errors, _w, _b = compass_lint.lint(data)
        self.assertIn("MINIMUM-ABOVE-NORMAL", {e["code"] for e in errors})

    def test_five_values_get_a_warning_not_an_error(self):
        data = load_compass(MARTA)
        for i in range(3):
            data["values"].append({"id": "x%d" % i, "name": "x", "statement": "A direction number %d" % i, "rules": [
                {"id": "rx%d" % i, "action": "a", "cadence": "weekly", "minutes": 10, "cue": "Friday at the desk, 17:00",
                 "swap": "tidying", "minimum_minutes": 2}]})
        errors, warnings, _b = compass_lint.lint(data)
        self.assertEqual(errors, [])
        self.assertIn("TOO-MANY-VALUES", {w["code"] for w in warnings})


class TestReport(TempFiles):
    def report(self, week="2026-11-23", log=LOG, compass=MARTA, weeks=3):
        return week_report.build(load_compass(compass), week_report.read_log(log)[0], week_report.monday(dt.date.fromisoformat(week)), weeks)

    def test_adherence_by_week_for_dutch(self):
        r = {x["id"]: x for x in self.report()["rules"]}["r1"]
        self.assertEqual([h["sessions"] for h in r["history"]], [3, 2, 1])
        self.assertAlmostEqual(r["history"][1]["adherence"], 2 / 3)

    def test_minutes_by_value(self):
        values = {v["id"]: v["minutes_by_week"] for v in self.report()["values"]}
        self.assertEqual(values["v1"], [165, 110, 70])   # 75+90 / 50+60 / 25+45
        self.assertEqual(values["v2"], [150, 120, 90])
        self.assertEqual(values["v3"], [165, 115, 55])

    def test_stalled_and_dormant_flags(self):
        flags = {(f["code"], f["rule"]) for f in self.report()["flags"]}
        self.assertIn(("STALLED", "r6"), flags)        # 40% then 20%
        self.assertIn(("DORMANT-RULE", "r3"), flags)   # nothing this week
        self.assertNotIn(("STALLED", "r1"), flags)     # 67% then 33%: only one bad week

    def test_any_day_of_the_week_gives_the_same_report(self):
        self.assertEqual(self.report("2026-11-23")["week_start"], self.report("2026-11-29")["week_start"])

    def test_earlier_week_has_no_flags(self):
        self.assertEqual([f for f in self.report("2026-11-09", weeks=1)["flags"]], [])

    def test_unknown_rule_and_bad_rows_are_reported(self):
        log = self.write("l.csv", "date,rule_id,minutes,note\n2026-11-23,r9,20,\n2026-11-24,r1,abc,\n2026-11-25,r1,-5,\nnot-a-date,r1,10,\n2026-11-26,r1,25,\n")
        rows, problems = week_report.read_log(log)
        self.assertEqual(len(problems), 3)
        self.assertEqual(len(rows), 2)
        rep = week_report.build(load_compass(MARTA), rows, dt.date(2026, 11, 23), 1)
        self.assertEqual(rep["unknown_rule_ids"], ["r9"])
        self.assertIn("UNKNOWN-RULE", {f["code"] for f in rep["flags"]})

    def test_creep_is_flagged(self):
        log = self.write("l.csv", "date,rule_id,minutes,note\n2026-11-28,r2,150,\n")
        rep = week_report.build(load_compass(MARTA), week_report.read_log(log)[0], dt.date(2026, 11, 23), 1)
        self.assertIn(("CREEP", "r2"), {(f["code"], f["rule"]) for f in rep["flags"]})

    def test_dormant_value_when_a_value_gets_no_minutes(self):
        log = self.write("l.csv", "date,rule_id,minutes,note\n2026-11-24,r1,25,\n")
        rep = week_report.build(load_compass(MARTA), week_report.read_log(log)[0], dt.date(2026, 11, 23), 1)
        self.assertIn(("DORMANT-VALUE", "v2"), {(f["code"], f["rule"]) for f in rep["flags"]})

    def test_cli_text_and_json(self):
        code, out, _ = run(week_report, [MARTA, LOG, "--week", "2026-11-23"])
        self.assertEqual(code, 0)
        self.assertIn("STALLED", out)
        self.assertIn("Change at most ONE thing", out)
        code, out, _ = run(week_report, [MARTA, LOG, "--week", "2026-11-23", "--json"])
        self.assertEqual(json.loads(out)["week_start"], "2026-11-23")

    def test_default_week_is_the_latest_in_the_log(self):
        code, out, _ = run(week_report, [MARTA, LOG, "--json"])
        self.assertEqual(json.loads(out)["week_start"], "2026-11-23")

    def test_cli_errors_do_not_crash(self):
        bad_header = self.write("h.csv", "day,rule,mins\n")
        for args in ([MARTA, bad_header], [MARTA, os.path.join(self.tmp.name, "none.csv")], [MARTA, LOG, "--week", "yesterday"],
                     [MARTA, LOG, "--weeks", "0"]):
            code, _out, err = run(week_report, args)
            self.assertEqual(code, 2, args)
            self.assertTrue(err.strip(), args)

    def test_no_ghost_free_time_when_budget_missing(self):
        data = load_compass(MARTA)
        del data["week_hours_free"]
        path = self.write("c.json", json.dumps(data))
        rep = self.report(compass=path)
        self.assertIsNone(rep["budget"]["free_minutes"])


if __name__ == "__main__":
    unittest.main(verbosity=1)
