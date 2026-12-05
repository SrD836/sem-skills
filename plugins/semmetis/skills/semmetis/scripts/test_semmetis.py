#!/usr/bin/env python3
"""Self-test of the semmetis scripts. Standard library only.

Run: python test_semmetis.py        (from anywhere; exit code 0 means every test passed)
It checks the rules in triage.py, the streak counter, the calibration arithmetic, the review sample and the
sheet linter against the files in ../examples, with the numbers worked out by hand.
"""
import contextlib
import io
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
EX = os.path.join(os.path.dirname(HERE), "examples")
sys.path.insert(0, HERE)

import calibration  # noqa: E402
import gate_check  # noqa: E402
import review_sample  # noqa: E402
import rubber_stamp  # noqa: E402
import triage  # noqa: E402


def run_main(mod, args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        code = mod.main(args)
    return code, buf.getvalue()


class TriageTests(unittest.TestCase):
    def test_rules_in_order(self):
        d = triage.decide
        self.assertEqual(d(1, 1, 1, True, True), ("DRIVE", 1))           # learning beats everything
        self.assertEqual(d(5, 4, 1, False, True), ("BY_HAND", 2))
        self.assertEqual(d(2, 5, 3, False, True), ("DELEGATE", 3))       # sandboxed and cheap to lose
        self.assertEqual(d(1, 1, 4, False, False), ("DRIVE", 4))         # you will live with it
        self.assertEqual(d(4, 3, 2, False, False), ("DRIVE", 5))
        self.assertEqual(d(2, 2, 2, False, False), ("DELEGATE", 6))
        self.assertEqual(d(4, 1, 2, False, False), ("DELEGATE_WITH_GATES", 7))  # costly but cheap to check
        self.assertEqual(d(3, 3, 3, False, False), ("DELEGATE_WITH_GATES", 7))

    def test_example_file(self):
        items = triage.load(os.path.join(EX, "tasks.csv"))
        s = triage.summarise(items, capacity=25)
        self.assertEqual(s["counts"], {"BY_HAND": 1, "DRIVE": 2, "DELEGATE_WITH_GATES": 3, "DELEGATE": 2})
        self.assertEqual(s["hours_total"], 35)
        self.assertEqual(s["hours_yours"], 21)          # 6 by hand + 10 + 5 driven
        self.assertEqual(s["share_yours"], 60.0)        # 21 / 35
        self.assertEqual(s["utilisation_pct"], 84.0)    # 21 / 25

    def test_bad_input(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = os.path.join(tmp, "t.csv")
            with open(p, "w", encoding="utf-8") as fh:
                fh.write("task,cost_wrong,verify,future_contact,learning,sandboxed\nx,9,1,1,n,n\n")
            code, out = run_main(triage, [p])
            self.assertEqual(code, 2)
            self.assertIn("from 1 to 5", out)


class RubberStampTests(unittest.TestCase):
    def test_vocabulary(self):
        self.assertTrue(rubber_stamp.is_approval("yes, continue"))
        self.assertTrue(rubber_stamp.is_approval("LGTM"))
        self.assertTrue(rubber_stamp.is_approval("sí, adelante"))
        self.assertFalse(rubber_stamp.is_approval("yes but why did you change the key"))
        self.assertFalse(rubber_stamp.is_approval("no"))
        self.assertFalse(rubber_stamp.is_approval("wait, why?"))

    def test_example_session(self):
        with open(os.path.join(EX, "session-approvals.txt"), encoding="utf-8") as fh:
            text = fh.read()
        msgs = rubber_stamp.messages_from_text(text)
        r = rubber_stamp.analyse(msgs, 5)
        self.assertEqual(r["messages"], 11)
        self.assertEqual(r["approvals"], 9)
        self.assertEqual(r["longest_streak"], 6)
        self.assertEqual(r["streaks_at_or_over_threshold"], [{"from_message": 2, "length": 6}])
        self.assertTrue(r["alarm"])
        self.assertEqual(rubber_stamp.analyse(msgs, 7)["alarm"], False)

    def test_jsonl_skips_tool_results(self):
        lines = [
            '{"type":"user","message":{"role":"user","content":"yes"}}',
            '{"type":"assistant","message":{"role":"assistant","content":"done"}}',
            '{"type":"user","message":{"role":"user","content":[{"type":"tool_result","content":"ok"}]}}',
            '{"type":"user","message":{"role":"user","content":[{"type":"text","text":"continue"}]}}',
        ]
        self.assertEqual(rubber_stamp.messages_from_jsonl("\n".join(lines)), ["yes", "continue"])

    def test_fail_on_alarm_exit_code(self):
        p = os.path.join(EX, "session-approvals.txt")
        self.assertEqual(run_main(rubber_stamp, [p])[0], 0)
        self.assertEqual(run_main(rubber_stamp, [p, "--fail-on-alarm"])[0], 1)


class CalibrationTests(unittest.TestCase):
    def test_example_numbers(self):
        rows = calibration.load(os.path.join(EX, "calibration.csv"))
        agent = calibration.stats([r for r in rows if r[1] == "agent"])
        self.assertEqual((agent["n"], agent["predicted_min"], agent["actual_min"]), (8, 325.0, 480.0))
        self.assertEqual(agent["bias_pct"], 47.7)       # (480 - 325) / 325
        self.assertEqual(agent["within_band"], 3)
        hand = calibration.stats([r for r in rows if r[1] == "hand"])
        self.assertEqual((hand["predicted_min"], hand["actual_min"], hand["bias_pct"]), (225.0, 243.0, 8.0))

    def test_rejects_unknown_mode(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = os.path.join(tmp, "c.csv")
            with open(p, "w", encoding="utf-8") as fh:
                fh.write("task,mode,predicted_min,actual_min\nx,robot,10,10\n")
            self.assertEqual(run_main(calibration, [p])[0], 2)


class ReviewSampleTests(unittest.TestCase):
    def test_rules(self):
        items = review_sample.load(os.path.join(EX, "changes.csv"))
        pool, picked = review_sample.pick(items, seed=4)
        ids = [i["id"] for i, _ in picked]
        self.assertEqual(len(pool), 12)                                   # two human PRs skipped
        self.assertIn("PR-110", ids)                                      # every high-risk change
        self.assertIn("PR-111", ids)
        self.assertIn("PR-112", ids)                                      # 520 lines, big
        self.assertNotIn("PR-114", ids)                                   # human-written
        self.assertEqual(sum(1 for i, _ in picked if i["risk"] == "medium"), 2)  # ceil(0.5 * 4)
        self.assertEqual(sum(1 for i, _ in picked if i["risk"] == "low"), 2)     # ceil(0.2 * 6) = 2, one is the big one
        self.assertEqual(ids, [i["id"] for i, _ in review_sample.pick(items, seed=4)[1]])  # reproducible


class GateCheckTests(unittest.TestCase):
    def test_good_and_bad_sheets(self):
        good = os.path.join(EX, "sheet-good.md")
        bad = os.path.join(EX, "sheet-bad.md")
        code, out = run_main(gate_check, [good])
        self.assertEqual(code, 0, out)
        self.assertIn("9 of 9 checks pass", out)
        code, out = run_main(gate_check, [bad])
        self.assertEqual(code, 1)
        self.assertIn("0 of 9 checks pass", out)


if __name__ == "__main__":
    unittest.main(verbosity=1)
