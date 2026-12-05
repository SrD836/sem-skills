#!/usr/bin/env python3
"""Self-test of the semoccam scripts. Run: python test_semoccam.py (from anywhere). Standard library only."""
import os, subprocess, sys, tempfile, textwrap, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
STACK = os.path.join(HERE, "..", "examples", "stack")


def run(script, *args):
    r = subprocess.run([sys.executable, os.path.join(HERE, script)] + list(args), capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr


class Tests(unittest.TestCase):
    def test_audit_finds_conflict_tree_log_and_total(self):
        code, out = run("ctx_audit.py", STACK, "--today", "2026-12-04")
        self.assertEqual(code, 0)
        self.assertIn("style ban vs request to document", out)
        self.assertIn("directory layout", out)
        self.assertIn("append-only log", out)
        self.assertIn("example lines", out)
        self.assertIn("Always loaded: 519 tokens", out)

    def test_audit_json_and_missing(self):
        code, out = run("ctx_audit.py", STACK, "--json", "--today", "2026-12-04")
        self.assertIn('"total_always_loaded_tokens_estimate": 519', out)
        with tempfile.TemporaryDirectory() as d:
            code, out = run("ctx_audit.py", d)
            self.assertEqual(code, 2)

    def test_audit_skill_counts_only_description(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "s"))
            body = "x" * 4000
            open(os.path.join(d, "s", "SKILL.md"), "w").write("---\nname: s\ndescription: Does a thing when asked.\n---\n" + body)
            code, out = run("ctx_audit.py", d, "--json")
            self.assertIn('"tokens_always": 6', out)
            self.assertIn('"tokens_if_loaded": 1014', out)

    def test_tool_lint_flags(self):
        code, out = run("tool_lint.py", os.path.join(STACK, "tools.json"), "--system", os.path.join(STACK, "system.md"))
        self.assertEqual(code, 1)
        self.assertIn("lists allowed values in prose", out)
        self.assertIn("descriptions overlap", out)
        self.assertIn("rule repeated outside the interface", out)
        self.assertIn("carries examples", out)

    def test_tool_lint_clean(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "t.json")
            open(p, "w").write('[{"name":"set_status","description":"Set the status of a ticket to one of the allowed states.",'
                               '"input_schema":{"type":"object","properties":{"status":{"type":"string","enum":["open","done"]}},'
                               '"required":["status"],"additionalProperties":false}}]')
            code, out = run("tool_lint.py", p)
            self.assertEqual(code, 0, out)
            self.assertIn("0 FAIL", out)

    def test_compaction_numbers(self):
        code, out = run("compaction_calc.py", "--post", "60000", "--step", "1500", "--penalty", "30", "--threshold", "150000", "--threshold", "400000")
        self.assertEqual(code, 0)
        # (150000-60000)/1500 = 60 steps, 30 productive = 50 %; (400000-60000)/1500 = 226.7 steps, 196.7 productive = 87 %
        self.assertIn("60.0", out)
        self.assertIn("50%", out)
        self.assertIn("226.7", out)
        self.assertIn("87%", out)
        code, out = run("compaction_calc.py", "--post", "60000", "--step", "1500", "--penalty", "100", "--threshold", "100000")
        self.assertEqual(code, 1)
        self.assertIn("loses all its steps", out)

    def test_ablate(self):
        code, out = run("ablate_report.py", os.path.join(STACK, "results.csv"))
        self.assertEqual(code, 1)
        self.assertIn("no-safety", out)
        self.assertIn("LOSS DETECTED", out)
        self.assertIn("NO LOSS DETECTED", out)
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "r.csv")
            open(p, "w").write("task,variant,run,pass,tokens\na,full,1,1,10\na,cut,1,0,8\nb,full,1,1,10\nb,cut,1,1,8\n")
            code, out = run("ablate_report.py", p)
            self.assertIn("TOO FEW PAIRS", out)

    def test_handoff(self):
        with tempfile.TemporaryDirectory() as d:
            for f in ("src/billing/taxes.py", "src/billing/invoices.py", "tests/test_taxes.py"):
                os.makedirs(os.path.dirname(os.path.join(d, f)), exist_ok=True)
                open(os.path.join(d, f), "w").write("x")
            code, out = run("handoff_check.py", os.path.join(STACK, "handoff.md"), "--root", d)
            self.assertEqual(code, 0, out)
        code, out = run("handoff_check.py", os.path.join(STACK, "handoff-bad.md"))
        self.assertEqual(code, 1)
        self.assertIn("missing part: goal", out)

    def test_sheet_lint(self):
        code, out = run("sheet_lint.py", os.path.join(STACK, "sheet.md"))
        self.assertEqual(code, 0, out)
        with tempfile.TemporaryDirectory() as d:
            bad = open(os.path.join(STACK, "sheet.md"), encoding="utf-8").read()
            bad = bad.replace("= 964 tokens", "= 900 tokens").replace("964 tokens = 0.1 %", "900 tokens = 0.1 %")
            bad = bad.replace("| KEEP | Safety limit, never cut | Not tested, not cut | none needed |", "| CUT | Safety limit | rare | x |")
            bad += "\nThis cut will always improve accuracy by 35 % and is risk-free.\n"
            p = os.path.join(d, "bad.md")
            open(p, "w", encoding="utf-8").write(bad)
            code, out = run("sheet_lint.py", p)
            self.assertEqual(code, 1)
            self.assertIn("FAIL  2", out)
            self.assertIn("FAIL  4", out)
            self.assertIn("FAIL  5", out)
            self.assertIn("FAIL  6", out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
