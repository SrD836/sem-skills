"""Tests for the five semscribe scripts. Run from this folder: python -m unittest test_scripts -v
Standard library only. Each script is called as a command, the way the skill uses it."""
import csv, os, re, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))


def run(script, *args):
    r = subprocess.run([sys.executable, os.path.join(HERE, script), *args],
                       capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr


def write_csv(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        csv.writer(fh).writerows(rows)


class ScoreTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.tmp.name, "r.csv")

    def tearDown(self):
        self.tmp.cleanup()

    def pairs(self, improved, worse, same_pass=0):
        rows = [("case", "version", "run", "pass")]
        n = 0
        for _ in range(improved):
            rows += [(n, "v1", 1, 0), (n, "v2", 1, 1)]; n += 1
        for _ in range(worse):
            rows += [(n, "v1", 1, 1), (n, "v2", 1, 0)]; n += 1
        for _ in range(same_pass):
            rows += [(n, "v1", 1, 1), (n, "v2", 1, 1)]; n += 1
        write_csv(self.path, rows)

    def test_six_to_zero_is_kept(self):
        self.pairs(6, 0)
        code, out = run("score.py", self.path, "--baseline", "v1", "--candidate", "v2")
        self.assertEqual(code, 0)
        self.assertIn("KEEP", out)

    def test_seven_to_one_is_not_enough(self):
        self.pairs(7, 1, 12)
        _, out = run("score.py", self.path, "--baseline", "v1", "--candidate", "v2")
        self.assertIn("p = 0.070", out)
        self.assertIn("DISCARD", out)

    def test_five_to_zero_is_not_enough(self):
        self.pairs(5, 0)
        _, out = run("score.py", self.path, "--baseline", "v1", "--candidate", "v2")
        self.assertIn("DISCARD", out)

    def test_wilson_range_matches_the_skill_table(self):
        rows = [("case", "version", "run", "pass")] + [(i, "v1", 1, 1 if i < 14 else 0) for i in range(20)]
        write_csv(self.path, rows)
        _, out = run("score.py", self.path)
        self.assertRegex(out, r"14 of 20 runs.*70 %.*range 48 to 85 %")


class JudgeCheckTests(unittest.TestCase):
    def check(self, human, judge):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "j.csv")
            write_csv(p, [("case", "human", "judge")] + [(i, h, j) for i, (h, j) in enumerate(zip(human, judge))])
            return run("judge_check.py", p)

    def test_perfect_agreement_trusts_the_judge(self):
        h = ["PASS", "FAIL"] * 5
        code, out = self.check(h, h)
        self.assertEqual(code, 0)
        self.assertIn("agreement 10 of 10", out)

    def test_judge_that_passes_everything_is_flagged(self):
        h = ["PASS"] * 5 + ["FAIL"] * 5
        _, out = self.check(h, ["PASS"] * 10)
        self.assertIn("judge easier than you (you FAIL, judge PASS): 5", out)
        self.assertIn("rewrite the rubric", out)

    def test_accepts_ones_and_zeros(self):
        code, out = self.check([1, 0, 1, 0, 1, 0, 1, 0, 1, 0], [1, 0, 1, 0, 1, 0, 1, 0, 1, 0])
        self.assertEqual(code, 0)
        self.assertIn("agreement 10 of 10", out)


class AuditMemoryTests(unittest.TestCase):
    def folder(self, text, name="AGENTS.md"):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        with open(os.path.join(d.name, name), "w", encoding="utf-8") as fh:
            fh.write(text)
        return d.name

    def test_password_line_fails(self):
        code, out = run("audit_memory.py", self.folder("# Rules\npassword: hunter2hunter2\n"))
        self.assertEqual(code, 1)
        self.assertRegex(out, r"FAIL AGENTS.md:2.*password")

    def test_card_number_with_valid_luhn_fails(self):
        code, out = run("audit_memory.py", self.folder("Card 4111 1111 1111 1111 on file\n"))
        self.assertEqual(code, 1)
        self.assertIn("FAIL", out)

    def test_clean_short_file_passes(self):
        code, out = run("audit_memory.py", self.folder("# Rules\nSend nothing without asking (2026-12-01).\n"))
        self.assertEqual(code, 0)
        self.assertNotIn("FAIL", out)

    def test_file_over_200_lines_fails(self):
        code, out = run("audit_memory.py", self.folder("\n".join("line %d (2026-12-01)" % i for i in range(230))))
        self.assertEqual(code, 1)
        self.assertIn("FAIL", out)


class NewEvalTests(unittest.TestCase):
    def test_creates_folder_and_refuses_to_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            code, out = run("new_eval.py", "weekly", "--cases", "8", "--heldout", "2", "--out", d, "--seed", "3")
            self.assertEqual(code, 0)
            base = os.path.join(d, "weekly")
            for name in ("cases", "heldout", "grader.md", "results.csv", "log.md", "runs-read.md"):
                self.assertTrue(os.path.exists(os.path.join(base, name)), name)
            self.assertRegex(out, r"6 tuning cases and 2 held-out cases")
            code, out = run("new_eval.py", "weekly", "--cases", "8", "--heldout", "2", "--out", d)
            self.assertEqual(code, 2)
            self.assertIn("not overwriting", out)

    def test_same_seed_draws_the_same_heldout_cases(self):
        picks = []
        for _ in range(2):
            with tempfile.TemporaryDirectory() as d:
                _, out = run("new_eval.py", "w", "--cases", "12", "--heldout", "3", "--out", d, "--seed", "9")
                picks.append(re.search(r"Held-out case numbers: ([\d, ]+)", out).group(1))
        self.assertEqual(picks[0], picks[1])


class NoiseSimTests(unittest.TestCase):
    def test_gain_when_nothing_improves_is_large_and_repeatable(self):
        args = ("--true-rate", "0.7", "--cases", "20", "--runs", "1", "--tries", "20", "--reps", "2000", "--seed", "1")
        _, a = run("noise_sim.py", *args)
        _, b = run("noise_sim.py", *args)
        self.assertEqual(a, b)
        gain = float(re.search(r"average gain\s+([\d.]+) points", a).group(1))
        self.assertTrue(12 < gain < 24, gain)

    def test_more_draws_per_try_shrink_the_gain(self):
        def gain(runs):
            _, out = run("noise_sim.py", "--true-rate", "0.7", "--cases", "20", "--runs", str(runs),
                         "--tries", "20", "--reps", "2000", "--seed", "1")
            return float(re.search(r"average gain\s+([\d.]+) points", out).group(1))
        self.assertGreater(gain(1), gain(5))


if __name__ == "__main__":
    unittest.main()
