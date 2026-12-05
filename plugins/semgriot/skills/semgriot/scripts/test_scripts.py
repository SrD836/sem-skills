#!/usr/bin/env python3
"""Tests for beats.py, claims.py and arc_shape.py. Run: python test_scripts.py (from any folder).
Standard library only. Prints OK and exits 0 when everything passes."""
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
EX = os.path.join(os.path.dirname(HERE), "examples")
sys.path.insert(0, HERE)

import arc_shape  # noqa: E402
import beats  # noqa: E402
import claims  # noqa: E402


def run_beats(name, product=""):
    with open(os.path.join(EX, name), encoding="utf-8") as fh:
        meta, bs = beats.parse(fh.read())
    prod = [p.strip().lower() for p in product.split(",") if p.strip()]
    return beats.check(meta, bs, prod, 6.0, 2.0)


def level(res, check):
    return [r["level"] for r in res if r["check"] == check]


class BeatsTest(unittest.TestCase):
    def test_weak_script(self):
        r = run_beats("weak-script.txt")
        self.assertEqual(level(r, "hook_question"), ["WARN"])
        self.assertEqual(level(r, "product_in_hook"), ["WARN"])
        self.assertEqual(level(r, "connectors"), ["WARN"])
        self.assertEqual(level(r, "ledger"), ["FAIL"])
        self.assertEqual(level(r, "repeats"), ["WARN"])
        self.assertEqual(level(r, "logline"), ["WARN"])

    def test_strong_script(self):
        r = run_beats("strong-script.txt")
        self.assertTrue(all(x["level"] == "OK" for x in r), r)

    def test_too_few_beats(self):
        meta, bs = beats.parse("[0-2] one\n[2-4] two")
        self.assertEqual(beats.check(meta, bs, [], 6, 2)[0]["level"], "FAIL")

    def test_payoff_before_setup(self):
        meta, bs = beats.parse("[0-2] Start {P:x}\n[2-4] But more {S:x}\n[4-6] Therefore end")
        r = beats.check(meta, bs, [], 6, 2)
        self.assertIn("FAIL", level(r, "ledger"))

    def test_connector_detection(self):
        self.assertEqual(beats.connector("But it broke"), "causal")
        self.assertEqual(beats.connector("And then we left"), "additive")
        self.assertEqual(beats.connector("Marta glazes it"), "none")
        self.assertEqual(beats.connector("Pero falló"), "causal")

    def test_time_parsing(self):
        meta, bs = beats.parse("[0:00-0:02] a\n[0:02] b\n[0:05-1:05] c")
        self.assertEqual((bs[0]["start"], bs[0]["end"]), (0.0, 2.0))
        self.assertEqual(bs[1]["end"], 5.0)
        self.assertEqual(bs[2]["end"], 65.0)

    def test_cli_exit_codes(self):
        py = sys.executable
        bad = subprocess.run([py, os.path.join(HERE, "beats.py"), os.path.join(EX, "weak-script.txt")], capture_output=True, text=True)
        ok = subprocess.run([py, os.path.join(HERE, "beats.py"), os.path.join(EX, "strong-script.txt"), "--product", "Arcilla"], capture_output=True, text=True)
        self.assertEqual(bad.returncode, 1)
        self.assertEqual(ok.returncode, 0)


class ClaimsTest(unittest.TestCase):
    def setUp(self):
        with open(os.path.join(EX, "weak-draft.txt"), encoding="utf-8") as fh:
            self.text = fh.read()

    def cats(self, text, commercial=False):
        rows, summary = claims.build(text, commercial)
        return {r["category"] for r in rows}, summary

    def test_weak_draft_flags_everything(self):
        cats, summary = self.cats(self.text, True)
        for c in ("NUMBER", "ABSOLUTE", "AUTHORITY", "CREDENTIAL", "RESULT", "URGENCY", "RED"):
            self.assertIn(c, cats)
        self.assertEqual(summary[0]["level"], "FAIL")

    def test_source_clears_number(self):
        cats, _ = self.cats("Reagan and others (2016) scored 1,327 books.")
        self.assertNotIn("NUMBER", cats)
        cats, _ = self.cats("We scored 1,327 books.")
        self.assertIn("NUMBER", cats)

    def test_disclosure_markers(self):
        _, s = self.cats("Great mug. #ad", True)
        self.assertEqual(s[0]["level"], "OK")
        _, s = self.cats("This is our own shop and our own mug.", True)
        self.assertEqual(s[0]["level"], "FAIL")
        _, s = self.cats("Anuncio: taza hecha a mano.", True)
        self.assertEqual(s[0]["level"], "OK")
        _, s = self.cats("A plain story.", False)
        self.assertEqual(s[0]["level"], "INFO")

    def test_clean_text_has_no_rows(self):
        rows, _ = claims.build("Marta dried the clay for three days and the crack did not come back.", False)
        self.assertEqual(rows, [])

    def test_spanish_terms(self):
        cats, _ = self.cats("Siempre funciona. Solo hoy, oferta limitada.")
        self.assertIn("ABSOLUTE", cats)
        self.assertIn("URGENCY", cats)

    def test_cli_exit_code(self):
        p = os.path.join(EX, "weak-draft.txt")
        r = subprocess.run([sys.executable, os.path.join(HERE, "claims.py"), p, "--commercial"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 1)


class ArcTest(unittest.TestCase):
    def test_six_shapes(self):
        cases = {
            "0,0.5,1": "u",
            "0,-0.5,-1": "d",
            "0,-0.8,0.9": "du",
            "0,1,-0.2": "ud",
            "0,0.6,-0.4,0.7": "udu",
            "0,-0.6,0.5,-0.7": "dud",
        }
        for series, code in cases.items():
            vals = [float(x) for x in series.split(",")]
            self.assertEqual(arc_shape.classify(vals)[0], code, series)

    def test_flat_and_complex(self):
        self.assertEqual(arc_shape.classify([0, 0.05, 0.1])[0], "flat")
        self.assertTrue(arc_shape.classify([0, 0.5, -0.5, 0.5, -0.5, 0.5])[1].startswith("complex"))

    def test_small_wobble_ignored(self):
        self.assertEqual(arc_shape.classify([0, 0.5, 0.4, 0.9])[0], "u")

    def test_too_short(self):
        with self.assertRaises(ValueError):
            arc_shape.classify([0, 1])


if __name__ == "__main__":
    result = unittest.main(exit=False, verbosity=0).result
    if result.wasSuccessful():
        print("OK")
    sys.exit(0 if result.wasSuccessful() else 1)
