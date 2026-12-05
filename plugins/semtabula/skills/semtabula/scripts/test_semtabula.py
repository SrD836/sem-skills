#!/usr/bin/env python3
"""Tests for the semtabula scripts. Standard library only. Run: python test_semtabula.py"""
import datetime
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import cadence  # noqa: E402
import claims  # noqa: E402
import draftstats  # noqa: E402
import receipt_check  # noqa: E402
import tidy_diff  # noqa: E402

MESS = """# Messy dump
I think we should move to annual pricing because monthly churn is 4.1% and that is basically a leak.
Roughly half of customers leave within a year, so annual plans are always better.
Our 412 customers pay 29 dollars a month, for example the Acme account has paid for 14 months.
Somehow the discount will pay for itself. Is 20% too much?
Nobody ever cancels an annual plan early. Support tickets are the real reason people leave.
"""


def run(*args):
    return subprocess.run([sys.executable, *args], capture_output=True, text=True, encoding="utf-8")


class DraftStats(unittest.TestCase):
    def test_counts_and_flags(self):
        r = draftstats.analyse(MESS, "en")
        self.assertGreater(r["words"], 40)
        self.assertEqual(r["open_questions"], 1)
        self.assertIn("HANDWAVE", r["flags"])
        self.assertIn("TOO-SHORT", r["flags"])
        self.assertTrue(any(h["phrase"] == "somehow" for h in r["handwave"]))

    def test_long_sentences(self):
        long = "Word " + " ".join(["word"] * 39) + ". Word " + " ".join(["word"] * 44) + ". Short one here ok."
        r = draftstats.analyse(long, "en")
        self.assertIn("LONG-SENTENCES", r["flags"])
        self.assertEqual(r["longest_sentence_words"], 45)

    def test_spanish_lists(self):
        r = draftstats.analyse("Quizá todo funcione de alguna manera. Creo que sí, pero no sé por qué.", "es")
        self.assertEqual(r["hedges"], 2)
        self.assertEqual(len(r["handwave"]), 1)


class Claims(unittest.TestCase):
    def test_extract_types_and_flags(self):
        items = claims.extract(MESS)
        by = {c["text"][:30]: c for c in items}
        churn = next(c for c in items if "4.1%" in c["text"])
        self.assertEqual(churn["type"], "quant")
        self.assertIn("unsupported", churn["flags"])
        never = next(c for c in items if "Nobody ever" in c["text"])
        self.assertIn("absolute", never["flags"])
        acme = next(c for c in items if "Acme" in c["text"])
        self.assertNotIn("unsupported", acme["flags"])
        self.assertFalse(any(c["text"].endswith("?") for c in items))
        self.assertTrue(by)

    def test_check_rules(self):
        base = {"id": "C1", "line": 1, "text": "x", "type": "quant", "flags": [], "test": "", "result": "", "status": "open"}
        ok = dict(base, status="holds", test="calc", result="0.959^12 = 0.605")
        self.assertEqual(claims.check([ok])[0], [])
        no_test = dict(base, status="holds")
        self.assertTrue(claims.check([no_test])[0])
        weak = dict(base, status="holds", test="example", result="Acme paid 14 months")
        self.assertTrue(any("calc or a source" in e for e in claims.check([weak])[0]))
        absolute = dict(base, type="general", flags=["absolute"], status="holds", test="source", result="a survey")
        self.assertTrue(any("counterexample" in e for e in claims.check([absolute])[0]))
        absolute_ok = dict(absolute, test="source+counterexample")
        self.assertEqual(claims.check([absolute_ok])[0], [])
        bad_kind = dict(base, status="holds", test="vibes", result="felt right")
        self.assertTrue(any("unknown test kind" in e for e in claims.check([bad_kind])[0]))
        dropped = dict(base, status="dropped")
        self.assertTrue(claims.check([dropped])[0])

    def test_reextract_keeps_results(self):
        with tempfile.TemporaryDirectory() as d:
            draft, ledger = os.path.join(d, "v0.md"), os.path.join(d, "ledger.json")
            open(draft, "w", encoding="utf-8").write(MESS)
            self.assertEqual(run(os.path.join(HERE, "claims.py"), "extract", draft, "--out", ledger).returncode, 0)
            data = json.load(open(ledger, encoding="utf-8"))
            data["claims"][0].update(status="holds", test="calc", result="done")
            json.dump(data, open(ledger, "w", encoding="utf-8"))
            run(os.path.join(HERE, "claims.py"), "extract", draft, "--out", ledger)
            again = json.load(open(ledger, encoding="utf-8"))
            self.assertEqual(again["claims"][0]["status"], "holds")
            r = run(os.path.join(HERE, "claims.py"), "check", ledger)
            self.assertIn("LEDGER-INCOMPLETE", r.stdout)


class TidyDiff(unittest.TestCase):
    OLD = ("We lose money on monthly plans. The churn is high and nobody knows why. "
           "Annual plans would fix cash flow. The Acme account paid for 14 months. Maybe we should also change the logo.")

    def test_no_real_edit(self):
        r = tidy_diff.compare(self.OLD, self.OLD)
        self.assertIn("NO-REAL-EDIT", r["verdicts"])

    def test_real_edit_and_junk(self):
        new = "Monthly plans lose money. Annual plans would fix cash flow."
        junk = "Maybe we should also change the logo."
        r = tidy_diff.compare(self.OLD, new, junk)
        self.assertGreater(r["words_cut_pct"], 30)
        self.assertEqual(r["junk_returned"], [])
        back = tidy_diff.compare(self.OLD, new + " Maybe we should also change the logo.", junk)
        self.assertIn("JUNK-RETURNED", back["verdicts"])

    def test_lost_verified_claim(self):
        led = [{"id": "C4", "text": "The Acme account paid for 14 months.", "status": "holds"}]
        r = tidy_diff.compare(self.OLD, "Annual plans would fix cash flow.", "", led)
        self.assertEqual(r["verified_claims_missing"][0]["id"], "C4")


GOOD = """# Thinking receipt
question: Should we move to annual pricing?
v0_author: human
before: Annual pricing is clearly better
before_confidence: 80
after: Annual pricing helps cash flow but only 39% of customers leave in a year, not half
after_confidence: 55
changed_my_mind: yes
surprises:
- the churn figure I quoted was wrong by 10 points
gaps_found:
- what the discount costs | closed-by: calc
- why people leave | open
plain_statement: Offer annual plans because about 39% of customers leave within a year at 4.1% monthly churn. The discount is untested.
unchecked:
- the 20% discount effect
"""


class Receipt(unittest.TestCase):
    def test_ok(self):
        v, e, w = receipt_check.check(receipt_check.parse(GOOD))
        self.assertEqual((v, e), ("RECEIPT-OK", []))

    def test_template_is_incomplete(self):
        with open(os.path.join(HERE, "..", "references", "thinking-receipt.md"), encoding="utf-8") as f:
            d = receipt_check.parse(f.read().split("```")[1])
        self.assertEqual(receipt_check.check(d)[0], "INCOMPLETE")

    def test_generated(self):
        d = receipt_check.parse(GOOD.replace("v0_author: human", "v0_author: agent"))
        self.assertEqual(receipt_check.check(d)[0], "GENERATED")
        d = receipt_check.parse(GOOD.replace("v0_author: human", "v0_author: agent") + "human_inputs:\n- the churn figure\n- the Acme case\n- the 20% idea\n")
        self.assertEqual(receipt_check.check(d)[0], "RECEIPT-OK")

    def test_no_movement(self):
        txt = GOOD.replace("changed_my_mind: yes", "changed_my_mind: no").replace("- the churn figure I quoted was wrong by 10 points", "- none").replace("after_confidence: 55", "after_confidence: 82")
        d = receipt_check.parse(txt)
        self.assertEqual(receipt_check.check(d)[0], "NO-MOVEMENT")

    def test_long_plain_statement_and_missing_number(self):
        d = receipt_check.parse(GOOD.replace("plain_statement: Offer annual plans because about 39% of customers leave within a year at 4.1% monthly churn. The discount is untested.",
                                             "plain_statement: One. Two. Three sentences here."))
        self.assertTrue(any("over 2 sentences" in e for e in receipt_check.check(d)[1]))
        d = receipt_check.parse(GOOD)
        v, e, _ = receipt_check.check(d, draft="no numbers here")
        self.assertEqual(v, "INCOMPLETE")
        self.assertTrue(any("not found" in x for x in e))

    def test_meta_mismatch(self):
        v, e, _ = receipt_check.check(receipt_check.parse(GOOD), meta={"v0_author": "agent", "v0": {"sha256": "x"}})
        self.assertEqual(v, "INCOMPLETE")


class Examples(unittest.TestCase):
    def test_shipped_session_is_consistent(self):
        ws = os.path.join(HERE, "..", "examples", "pricing-session", "ws")
        with open(os.path.join(ws, "ledger.json"), encoding="utf-8") as f:
            self.assertEqual(claims.check(json.load(f)["claims"])[0], [])
        with open(os.path.join(ws, "meta.json"), encoding="utf-8") as f:
            meta = json.load(f)
        with open(os.path.join(ws, "receipt.md"), encoding="utf-8") as f:
            rec = receipt_check.parse(f.read())
        with open(os.path.join(ws, "v1-tidy.md"), encoding="utf-8") as f:
            draft = f.read()
        self.assertEqual(receipt_check.check(rec, meta, draft)[0], "RECEIPT-OK")

    def test_reference_example_is_valid(self):
        with open(os.path.join(HERE, "..", "references", "thinking-receipt.md"), encoding="utf-8") as f:
            fences = f.read().split("```")
        self.assertEqual(receipt_check.check(receipt_check.parse(fences[3]))[0], "RECEIPT-OK")


class Cadence(unittest.TestCase):
    def test_summary(self):
        today = datetime.date(2026, 12, 4)
        rows = [{"date": "2026-12-%02d" % d, "minutes": 25, "words": 300} for d in (1, 2, 3, 4)]
        r = cadence.summarise(rows, today, 4, 4, 25)
        self.assertEqual(r["sessions"], 4)
        self.assertEqual(r["streak_days"], 4)
        self.assertEqual(r["minutes_per_week"], 25.0)
        self.assertIn("Under half", r["advice"])
        none = cadence.summarise([], today, 4, 4, 25)
        self.assertIn("No sessions", none["advice"])

    def test_gap(self):
        rows = [{"date": "2026-11-01", "minutes": 20}, {"date": "2026-11-10", "minutes": 20}]
        r = cadence.summarise(rows, datetime.date(2026, 11, 12), 4, 4, 25)
        self.assertEqual(r["longest_gap_days"], 8)
        self.assertEqual(r["streak_days"], 0)

    def test_ics(self):
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "w.ics")
            r = run(os.path.join(HERE, "cadence.py"), "ics", out, "--start", "2026-12-07", "--time", "07:30", "--days", "mon,wed,fri", "--weeks", "2")
            self.assertEqual(r.returncode, 0, r.stderr)
            text = open(out, encoding="utf-8").read()
            self.assertEqual(text.count("BEGIN:VEVENT"), 6)
            self.assertIn("DTSTART:20261207T073000", text)
            self.assertIn("DTEND:20261207T075500", text)


class WorkspaceFlow(unittest.TestCase):
    def test_end_to_end(self):
        ws = os.path.join(HERE, "workspace.py")
        with tempfile.TemporaryDirectory() as d:
            w = os.path.join(d, "pricing")
            self.assertEqual(run(ws, "init", w, "--question", "annual pricing?").returncode, 0)
            self.assertEqual(run(ws, "status", w).returncode, 0)
            draft = os.path.join(d, "dump.md")
            open(draft, "w", encoding="utf-8").write(MESS)
            r = run(ws, "freeze", w, draft)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("under 150 words", r.stdout)
            self.assertNotEqual(run(ws, "freeze", w, draft).returncode, 0)
            st = run(ws, "status", w)
            self.assertIn("intact", st.stdout)
            v0 = os.path.join(w, "v0-mess.md")
            os.chmod(v0, 0o666)
            with open(v0, "a", encoding="utf-8") as f:
                f.write("sneaky edit")
            st = run(ws, "status", w)
            self.assertEqual(st.returncode, 2)
            self.assertIn("ALTERED", st.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=1)
