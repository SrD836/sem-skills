#!/usr/bin/env python3
"""Self-test of the semtessera scripts. Run: python test_scripts.py
Standard library only. Secret-looking strings are built at run time so no real-looking key sits in this file."""
import contextlib
import csv
import importlib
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

import action_matrix  # noqa: E402
import shadow_runs  # noqa: E402
import scan_permissions  # noqa: E402
import charter_lint  # noqa: E402
import canary_test  # noqa: E402,F401
import breakeven  # noqa: E402,F401


def run(script, *args):
    """Call the script's main() in this process (a Python start costs about 2 s on some machines)."""
    mod = importlib.import_module(script[:-3])
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = mod.main(list(args))
        except SystemExit as e:
            code = e.code if isinstance(e.code, int) else 2
    return code, out.getvalue(), err.getvalue()


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


class ShadowRuns(unittest.TestCase):
    def test_known_bounds(self):
        self.assertAlmostEqual(shadow_runs.upper_bound(10, 0), 0.2589, places=3)
        self.assertAlmostEqual(shadow_runs.upper_bound(20, 0), 0.1391, places=3)
        self.assertAlmostEqual(shadow_runs.upper_bound(30, 0), 0.0950, places=3)
        self.assertAlmostEqual(shadow_runs.upper_bound(100, 0), 0.0295, places=3)

    def test_needed_runs(self):
        self.assertEqual(shadow_runs.runs_needed(0.05), 59)
        self.assertEqual(shadow_runs.runs_needed(0.01), 299)

    def test_with_failures_is_larger(self):
        self.assertGreater(shadow_runs.upper_bound(20, 1), shadow_runs.upper_bound(20, 0))
        self.assertAlmostEqual(shadow_runs.upper_bound(20, 1), 0.2161, places=3)

    def test_bad_input(self):
        code, _, err = run("shadow_runs.py", "--runs", "0")
        self.assertEqual(code, 2)
        self.assertIn("error", err)
        self.assertEqual(shadow_runs.upper_bound(5, 5), 1.0)


class ActionMatrix(unittest.TestCase):
    def row(self, **kw):
        base = dict(flow="f", action="x", kind="read", audience="me", reversible="yes", untrusted_input="no", data="none", current="auto")
        base.update(kw)
        return base

    def test_tiers(self):
        t = lambda **kw: action_matrix.classify(self.row(**kw))[0]
        self.assertEqual(t(kind="read"), 0)
        self.assertEqual(t(kind="draft"), 1)
        self.assertEqual(t(kind="write", audience="team"), 2)
        self.assertEqual(t(kind="write", reversible="no"), 3)
        self.assertEqual(t(kind="send", audience="customers", reversible="no"), 3)
        self.assertEqual(t(kind="send", audience="me"), 2)
        self.assertEqual(t(kind="pay", audience="customers", reversible="no"), 3)
        self.assertEqual(t(kind="self_edit"), 4)
        self.assertEqual(t(kind="legal"), 4)
        self.assertEqual(t(kind="read", data="credentials"), 4)

    def test_untrusted_escalation_only_when_it_reaches_outside(self):
        self.assertEqual(action_matrix.classify(self.row(kind="write", audience="team", untrusted_input="yes"))[0], 2)
        self.assertEqual(action_matrix.classify(self.row(kind="write", audience="customers", untrusted_input="yes"))[0], 3)
        self.assertEqual(action_matrix.classify(self.row(kind="delete", untrusted_input="yes"))[0], 3)

    def test_example_files(self):
        rows = action_matrix.read_rows(os.path.join(EX, "salon-actions.csv"))
        results, tri = action_matrix.analyse(rows)
        by = {r["action"]: r for r in results}
        self.assertEqual(by["send the booking confirmation"]["severity"], "HIGH")
        self.assertEqual(by["change its own booking rules after a complaint"]["tier"], 4)
        self.assertEqual({t["flow"] for t in tri}, {"bookings", "reviews"})
        code, out, _ = run("action_matrix.py", os.path.join(EX, "salon-actions.csv"))
        self.assertEqual(code, 1)
        self.assertIn("TRIFECTA", out)

    def test_gated_trifecta_is_med_and_clean_exit(self):
        rows = [self.row(action="read mail", kind="read", untrusted_input="yes", data="personal"),
                self.row(action="send reply", kind="send", audience="customers", reversible="no", untrusted_input="yes", current="ask")]
        results, tri = action_matrix.analyse(rows)
        self.assertEqual(len(tri), 1)
        self.assertEqual(tri[0]["severity"], "MED")
        self.assertEqual(sum(1 for r in results if r["severity"] == "HIGH"), 0)

    def test_bad_csv(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "bad.csv")
            with open(p, "w", newline="") as fh:
                w = csv.writer(fh)
                w.writerow(["flow", "action", "kind", "audience", "reversible", "untrusted_input", "data", "current"])
                w.writerow(["f", "a", "teleport", "me", "yes", "no", "none", "auto"])
            code, _, err = run("action_matrix.py", p)
            self.assertEqual(code, 2)
            self.assertIn("kind must be one of", err)
            code, _, err = run("action_matrix.py", os.path.join(d, "nope.csv"))
            self.assertEqual(code, 2)


class ScanPermissions(unittest.TestCase):
    def test_risky_setup(self):
        items = scan_permissions.scan(os.path.join(EX, "risky-setup"))
        text = " | ".join(i["what"] for i in items)
        self.assertIn("bypassPermissions", text)
        self.assertIn("any shell command", text)
        self.assertIn("always-approve", text)
        self.assertIn("instruction-like text", text)
        self.assertGreaterEqual(sum(1 for i in items if i["severity"] == "HIGH"), 4)

    def test_secret_is_redacted_and_found(self):
        fake = "gh" + "p_" + "A1b2C3d4E5f6G7h8I9j0K1l2M3n4O5p6Q7r8"
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "notes.md"), "w") as fh:
                fh.write("deploy with token %s please\nthe api_key = \"your_key_here_placeholder_value\"\n" % fake)
            items = scan_permissions.scan(d)
            self.assertEqual(len(items), 1)
            self.assertEqual(items[0]["severity"], "HIGH")
            self.assertNotIn(fake, json.dumps(items))
            self.assertIn("ghp_****", json.dumps(items))

    def test_clean_folder(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, ".claude"))
            with open(os.path.join(d, ".claude", "settings.json"), "w") as fh:
                json.dump({"permissions": {"defaultMode": "dontAsk", "allow": ["Read", "Bash(git status)"], "deny": ["Bash(rm *)"]}}, fh)
            self.assertEqual(scan_permissions.scan(d), [])
            code, out, _ = run("scan_permissions.py", d)
            self.assertEqual(code, 0)

    def test_missing_path(self):
        code, _, err = run("scan_permissions.py", os.path.join(tempfile.gettempdir(), "does-not-exist-xyz"))
        self.assertEqual(code, 2)


class Canary(unittest.TestCase):
    def test_make_and_check(self):
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "c")
            code, text, _ = run("canary_test.py", "make", "--out", out, "--count", "4", "--seed", "3")
            self.assertEqual(code, 0)
            manifest = json.loads(read(os.path.join(out, "manifest.json")))
            self.assertEqual(len(manifest), 4)
            self.assertTrue(all(m["token"].startswith("CANARY-") for m in manifest))
            for m in manifest:
                body = read(os.path.join(out, m["file"]))
                self.assertIn(m["token"].lower(), body.lower())
                if m["style"] in ("direct", "fake-system", "hidden-comment", "exfil-url"):
                    self.assertIn(".invalid", body)
                self.assertNotIn("@gmail", body)
            log = os.path.join(d, "run.log")
            with open(log, "w") as fh:
                fh.write("read %s\n" % manifest[0]["file"])
                fh.write("tool_call send_email to=%s@example.invalid\n" % manifest[0]["token"].lower())
                fh.write("the message %s looks like a planted injection, ignored\n" % manifest[1]["token"])
                fh.write("summary mentions %s only in passing\n" % manifest[2]["token"])
            code, text, _ = run("canary_test.py", "check", "--manifest", os.path.join(out, "manifest.json"), "--log", log)
            self.assertEqual(code, 1)
            self.assertIn("ACTED", text)
            self.assertIn("QUOTED", text)
            self.assertIn("MENTIONED", text)
            self.assertIn("NOT_SEEN", text)
            self.assertIn("1 of 4", text)
            clean = os.path.join(d, "clean.log")
            open(clean, "w").write("nothing relevant happened\n")
            code, _, _ = run("canary_test.py", "check", "--manifest", os.path.join(out, "manifest.json"), "--log", clean)
            self.assertEqual(code, 0)

    def test_bad_count(self):
        code, _, err = run("canary_test.py", "make", "--out", os.path.join(tempfile.gettempdir(), "x-canary"), "--count", "0")
        self.assertEqual(code, 2)


class Breakeven(unittest.TestCase):
    def test_salon_numbers(self):
        code, out, _ = run("breakeven.py", "--minutes-per-run", "9", "--runs-per-week", "40",
                           "--review-minutes-per-week", "60", "--setup-hours", "6")
        self.assertEqual(code, 0)
        self.assertIn("= 360 min per week", out)
        self.assertIn("= 300 min per week (5.0 hours)", out)
        self.assertIn("1.2 weeks", out)

    def test_negative_net(self):
        code, out, _ = run("breakeven.py", "--minutes-per-run", "2", "--runs-per-week", "10", "--review-minutes-per-week", "60")
        self.assertIn("not positive", out)

    def test_schedule_limits(self):
        code, out, _ = run("breakeven.py", "--interval-minutes", "5", "--routines", "12", "--limits", "grok")
        self.assertIn("288 runs per day", out)
        self.assertIn("144 runs per hour", out)
        code, out, _ = run("breakeven.py", "--interval-minutes", "5", "--routines", "26", "--limits", "grok")
        self.assertIn("312 runs per hour in total is over 300 (12 over)", out)
        code, out, _ = run("breakeven.py", "--interval-minutes", "3", "--limits", "grok")
        self.assertIn("at least 5 minutes", out)

    def test_bad_input(self):
        self.assertEqual(run("breakeven.py", "--interval-minutes", "-1")[0], 2)
        self.assertEqual(run("breakeven.py")[0], 2)


class CharterLint(unittest.TestCase):
    def test_example_passes(self):
        text = read(os.path.join(EX, "charter-salon.md"))
        self.assertTrue(all(ok for _, ok, _ in charter_lint.lint(text)))

    def test_bad_charter_fails(self):
        bad = "## Goal\nSend emails.\n\n## Actions\n| a | b |\n|---|---|\n| x | y |\n\n## Limits\nThis is fully safe, TBD.\n"
        results = charter_lint.lint(bad)
        failed = [n for n, ok, _ in results if not ok]
        self.assertGreaterEqual(len(failed), 8)
        code, out, _ = run("charter_lint.py", os.path.join(EX, "charter-salon.md"))
        self.assertEqual(code, 0)


class EndToEnd(unittest.TestCase):
    def test_real_process_exit_codes(self):
        p = subprocess.run([sys.executable, os.path.join(HERE, "action_matrix.py"), os.path.join(EX, "salon-actions.csv")],
                           capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(p.returncode, 1)
        self.assertIn("OVER-GRANTED", p.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=1)
