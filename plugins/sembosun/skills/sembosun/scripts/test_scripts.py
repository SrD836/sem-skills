#!/usr/bin/env python3
"""Self-test for the sembosun scripts. Run: python test_scripts.py   (standard library only, writes only to a temp folder)."""
import contextlib
import datetime as dt
import io
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decay_audit, slack_calc, upkeep_cost, scan_decay, plan_lint  # noqa: E402


def run(mod, argv):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        code = mod.main(argv)
    return code, buf.getvalue()


INVENTORY = """item,category,last_touched,cadence_days,matters,upset,falls_in_90d,minutes_per_session,sessions_per_month,owner,expires
Sales pipeline,work,2026-09-01,7,5,5,y,60,4,ana,
Cron backup,system,2026-05-01,30,4,5,y,15,1,,2026-12-19
Old podcast,work,2025-01-10,30,1,1,n,0,0,,
Guitar,skill,2026-06-01,7,2,3,n,20,8,ana,
Friends call,people,2026-11-20,30,5,4,n,30,2,ana,
"""

SHEET = """# Maintenance sheet

## Maintain
| item | cadence | dose | owner | floor |
|---|---|---|---|---|
| Sales pipeline | weekly, Friday 15:00 | 60 min | ana | 10 min: reply to open leads |
| Friends | monthly | 1 call | ana | 1 text |

## Let rot
- Old podcast, decided 2026-12-01, revisit 2027-03-01.

## Budget
Planned upkeep 3.5 h/week of 6 h/week, utilisation 58 %.

## Reviews
Review the checklists and automations on 2027-03-01; delete anything not used in 90 days.

## Pre-mortem
1. I stop updating the pipeline when a big project lands.
2. The backup cron fails silently and nobody looks.
3. I run out of time to keep the offer up to date.
"""


class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, text):
        p = os.path.join(self.dir, name)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(text)
        return p

    def test_decay_audit_decisions_and_flags(self):
        p = self.write("inv.csv", INVENTORY)
        with open(p, encoding="utf-8") as fh:
            rows = list(__import__("csv").DictReader(fh))
        res, hours, hard = decay_audit.audit(rows, dt.date(2026, 12, 4), budget_hours=1.0)
        by = {r["item"]: r for r in res}
        self.assertEqual(by["Sales pipeline"]["decision"], "MAINTAIN")
        self.assertEqual(by["Old podcast"]["decision"], "LET_ROT")
        self.assertEqual(by["Guitar"]["decision"], "REVIEW")
        self.assertIn("NO_OWNER", by["Cron backup"]["flags"])
        self.assertIn("SYSTEM_REVIEW_DUE", by["Cron backup"]["flags"])
        self.assertIn("EXPIRES_SOON", by["Cron backup"]["flags"])  # 2026-12-19 is 15 days after 2026-12-04
        self.assertEqual(by["Cron backup"]["days_to_expiry"], 15)
        self.assertTrue(any("expires soon (+15 days" in h for h in hard))
        self.assertEqual(by["Sales pipeline"]["status"], "ROTTING")  # 94 days against a 7-day cadence
        # load: MAINTAIN items only = 60*4 + 15*1 + 30*2 = 315 min/month
        self.assertAlmostEqual(hours, 315 / 60 / (52 / 12), places=6)
        self.assertTrue(any("over the budget" in h for h in hard))
        code, out = run(decay_audit, [p, "--today", "2026-12-04", "--budget-hours", "9"])
        self.assertEqual(code, 1)  # still hard flags: no owner, rotting
        self.assertIn("HARD FLAGS", out)

    def test_decay_audit_bad_input(self):
        p = self.write("bad.csv", "item,last_touched\nX,not-a-date\n")
        code, _ = run(decay_audit, [p])
        self.assertEqual(code, 2)

    def test_slack_numbers(self):
        self.assertAlmostEqual(slack_calc.wait_multiple(0.5), 1.0)
        self.assertAlmostEqual(slack_calc.wait_multiple(0.8), 4.0)
        self.assertAlmostEqual(slack_calc.wait_multiple(0.9), 9.0)
        self.assertAlmostEqual(slack_calc.wait_multiple(0.95), 19.0)
        self.assertAlmostEqual(slack_calc.wait_multiple(0.8, cv=0), 2.0)  # constant job sizes halve the wait
        code, out = run(slack_calc, ["--capacity", "40", "--committed", "38"])
        self.assertEqual(code, 1)
        self.assertIn("95.0 %", out)
        self.assertIn("Free 6.0", out)  # 38 - 0.8 * 40 = 6
        code, out = run(slack_calc, ["--capacity", "40", "--committed", "30"])
        self.assertEqual(code, 0)
        self.assertEqual(run(slack_calc, ["--capacity", "40", "--committed", "45"])[0], 1)
        self.assertEqual(run(slack_calc, ["--capacity", "0", "--committed", "1"])[0], 2)

    def test_upkeep_cost(self):
        code, out = run(upkeep_cost, ["--years", "5", "--item", "subs:300:0", "--item", "project:10:8:200"])
        self.assertEqual(code, 0)
        self.assertIn("18000.00", out)  # 300 * 60 months
        self.assertIn("Total over 5 years: money 18800.00", out)  # 18000 + (10*60 + 200)
        self.assertIn("time 480 hours", out)  # 8 * 60
        self.assertEqual(run(upkeep_cost, ["--item", "bad"])[0], 2)

    def test_scan_decay(self):
        old = dt.datetime(2026, 1, 1).timestamp()
        self.write("a/SKILL.md", "# skill\nTODO fix\nFIXME later\n")
        self.write("a/notes.md", "licence expires 2026-12-20, renew\nvalid until 2026-01-15\n")
        self.write(".github/workflows/ci.yml", "on:\n  schedule:\n    - cron: '0 3 * * 1'\n")
        self.write("node_modules/x/SKILL.md", "TODO ignored")
        for rel in ("a/SKILL.md", ".github/workflows/ci.yml"):
            os.utime(os.path.join(self.dir, rel), (old, old))
        r = scan_decay.scan(self.dir, 90, dt.date(2026, 12, 4))
        self.assertEqual(r["files"], 3)  # node_modules skipped
        names = [u["file"].replace("\\", "/") for u in r["upkeep_files_stale"]]
        self.assertIn("a/SKILL.md", names)
        self.assertIn(".github/workflows/ci.yml", names)
        self.assertEqual(r["marker_total"], 2)
        self.assertEqual(len(r["scheduled_jobs"]), 1)
        dates = {e["date"]: e["days_left"] for e in r["dates_due_or_past"]}
        self.assertEqual(dates["2026-12-20"], 16)
        self.assertLess(dates["2026-01-15"], 0)
        self.assertEqual(run(scan_decay, [os.path.join(self.dir, "nope")])[0], 2)

    def test_plan_lint_pass_and_fail(self):
        p = self.write("sheet.md", SHEET)
        code, out = run(plan_lint, [p])
        self.assertEqual(code, 0, out)
        self.assertIn("7 of 7 checks passed", out)
        bad = SHEET.replace("utilisation 58 %", "utilisation 95 %").replace("| ana | 1 text |", "| ana |  |") + "\nIt cuts churn by 37 % per quarter.\n"
        p2 = self.write("bad.md", bad)
        code, out = run(plan_lint, [p2])
        self.assertEqual(code, 1)
        self.assertIn("4  FAIL", out)
        self.assertIn("7  FAIL", out)
        self.assertIn("37", out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
