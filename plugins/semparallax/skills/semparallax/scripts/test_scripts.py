#!/usr/bin/env python3
"""Tests for the semparallax scripts. Standard library only.

Run: python test_scripts.py
The numbers in the first test are the ones from the study the skill is built on
(Collier, a90.com, 20 November 2026): 650 answers, 42 declined, 596 "a broad index fund".
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import consensus_check as cc  # noqa: E402
import context_card as card  # noqa: E402
import ledger_lint as ll  # noqa: E402
import pick_for_me as pick  # noqa: E402
import triage as tr  # noqa: E402


def run(script, *args, stdin=""):
    r = subprocess.run([sys.executable, os.path.join(HERE, script), *args], input=stdin,
                       capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout, r.stderr


def tmp(content, suffix=".json"):
    fh = tempfile.NamedTemporaryFile("w", suffix=suffix, delete=False, encoding="utf-8")
    fh.write(content if isinstance(content, str) else json.dumps(content))
    fh.close()
    return fh.name


class ConsensusTests(unittest.TestCase):
    def test_study_numbers_two_denominators(self):
        rows = [("claude", "a broad index fund")] * 596 + [("gpt", "other")] * 12 + [("x", "")] * 42
        r = cc.analyse(rows)
        self.assertEqual((r["total"], r["named"], r["declined"]), (650, 608, 42))
        self.assertEqual(r["top_count"], 596)
        self.assertAlmostEqual(r["share_of_named"], 0.9803, places=4)
        self.assertAlmostEqual(r["share_of_all"], 0.9169, places=4)

    def test_wilson_known_value(self):
        low, high = cc.wilson(50, 100)
        self.assertAlmostEqual(low, 0.4038, places=3)
        self.assertAlmostEqual(high, 0.5962, places=3)
        self.assertEqual(cc.wilson(0, 0), (0.0, 0.0))

    def test_aliases_merge_variants(self):
        rows = [("a", "VTI"), ("b", "VT"), ("c", "vti."), ("d", "VOO")]
        r = cc.analyse(rows, cc.parse_aliases("vti=broad index fund,vt=broad index fund"))
        self.assertEqual(r["top"], "broad index fund")
        self.assertEqual(r["top_count"], 3)

    def test_same_family_is_one_voice(self):
        rows = [("claude", "x")] * 10 + [("claude", "y")]
        r = cc.analyse(rows)
        self.assertEqual(r["independent_sources"], 1)
        self.assertIn("Fewer than 3", r["verdict"])

    def test_strong_default_needs_three_families(self):
        rows = [("a", "x")] * 7 + [("b", "x")] * 7 + [("c", "x")] * 6 + [("c", "y")] * 4
        r = cc.analyse(rows)
        self.assertEqual(r["independent_sources"], 3)
        self.assertIn("Strong shared default", r["verdict"])
        self.assertEqual(r["families_agreeing"], 3)

    def test_no_consensus_and_all_declined(self):
        rows = [("a", "x"), ("b", "y"), ("c", "z"), ("d", "w")]
        self.assertIn("No consensus", cc.analyse(rows)["verdict"])
        self.assertIsNone(cc.analyse([("a", ""), ("b", "declined")])["top"])

    def test_cli_text_file_and_bad_input(self):
        path = tmp("blue\nBlue\nred\n\n", ".txt")
        code, out, _ = run("consensus_check.py", path)
        self.assertEqual(code, 0)
        self.assertIn("declined 1", out)
        code, _, err = run("consensus_check.py", os.path.join(HERE, "no-such-file.txt"))
        self.assertEqual(code, 2)
        self.assertIn("error", err)
        code, _, _ = run("consensus_check.py", "-", "--alias", "broken")
        self.assertEqual(code, 2)


class ContextCardTests(unittest.TestCase):
    def test_block_and_missing(self):
        out = card.build({"domain": "money", "answers": {"country_of_tax_residence": "Spain", "goal": "house deposit in 5 years"}})
        self.assertIn("- country of tax residence: Spain", out["block"])
        self.assertEqual(len(out["missing_high_impact"]), 3)
        self.assertEqual(out["known"], 2)

    def test_refuses_identifiers(self):
        for value in ("ES91 2100 0418 4502 0005 1332", "me@example.com", "+34 612 345 678", "12345678Z"):
            with self.assertRaises(ValueError, msg=value):
                card.build({"domain": "general", "answers": {"who_i_am": value}})

    def test_plain_numbers_are_fine(self):
        out = card.build({"domain": "money", "answers": {"age_and_horizon_years": "41 years old, 20 years", "emergency_fund_months": "4"}})
        self.assertEqual(out["known"], 2)

    def test_unknown_domain_and_exit_codes(self):
        with self.assertRaises(ValueError):
            card.build({"domain": "astrology", "answers": {}})
        full = {"domain": "purchase", "answers": {f: "x" for f, _ in card.FIELDS["purchase"]}}
        self.assertEqual(run("context_card.py", tmp(full))[0], 0)
        self.assertEqual(run("context_card.py", tmp({"domain": "purchase", "answers": {}}))[0], 3)
        self.assertEqual(run("context_card.py", "--example", "nope")[0], 2)
        code, out, _ = run("context_card.py", "--example", "study")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["domain"], "study")


class PickTests(unittest.TestCase):
    GOOD = "\n".join("%d. option %d" % (i, i) for i in range(1, 11)) + "\nPick: option 7"

    def test_prompt_contains_number_and_context(self):
        p = pick.make_prompt("Recommend one book.", 10, 7, "About me: 41, nurse.")
        self.assertIn("option 7", p)
        self.assertTrue(p.startswith("About me"))

    def test_good_reply(self):
        self.assertEqual(pick.check_reply(self.GOOD, 10, 7), [])

    def test_model_chose_for_you(self):
        bad = self.GOOD.replace("Pick: option 7", "Pick: option 3")
        self.assertTrue(any("chose for you" in p for p in pick.check_reply(bad, 10, 7)))

    def test_missing_options_duplicates_and_no_pick(self):
        short = "\n".join("%d. a" % i for i in range(1, 6))
        problems = pick.check_reply(short, 10, 7)
        self.assertTrue(any("missing" in p for p in problems))
        self.assertTrue(any("same" in p for p in problems))
        self.assertTrue(any("Pick" in p for p in problems))

    def test_cli_make_draws_in_range_and_check_exit_codes(self):
        import contextlib
        import io
        seen = set()
        for _ in range(60):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                self.assertEqual(pick.main(["make", "--question", "q", "--n", "5"]), 0)
            seen.add(int(buf.getvalue().strip().splitlines()[-1].split(":")[1]))
        self.assertTrue(seen <= {1, 2, 3, 4, 5})
        self.assertGreaterEqual(len(seen), 4)
        path = tmp(self.GOOD, ".txt")
        self.assertEqual(run("pick_for_me.py", "check", path, "--expected", "7")[0], 0)
        self.assertEqual(run("pick_for_me.py", "check", path, "--expected", "2")[0], 1)
        self.assertEqual(run("pick_for_me.py", "check", path, "--expected", "11")[0], 2)
        self.assertEqual(run("pick_for_me.py", "make", "--question", "q", "--n", "1")[0], 2)


class TriageTests(unittest.TestCase):
    def test_study_case_is_default_for_a_stranger_and_high_stakes(self):
        r = tr.triage({"domain": "money", "amount": 10000, "reversible": "partly", "consensus_share": 0.98,
                       "independent_sources": 4, "context_missing": 4, "claims_total": 3, "claims_checked_at_source": 0})
        self.assertIn("DEFAULT_FOR_A_STRANGER", r["classes"])
        self.assertIn("HIGH_STAKES", r["classes"])
        self.assertTrue(r["hold"])
        self.assertTrue(r["actions"][0].startswith("HOLD"))

    def test_hold_lifts_when_every_claim_is_checked(self):
        r = tr.triage({"domain": "money", "amount": 5000, "claims_total": 2, "claims_checked_at_source": 2})
        self.assertFalse(r["hold"])

    def test_low_stakes_strong_consensus(self):
        r = tr.triage({"domain": "purchase", "amount": 40, "reversible": "yes", "consensus_share": 0.7,
                       "independent_sources": 5, "context_missing": 0})
        self.assertEqual(r["classes"], ["CONSENSUS"])
        self.assertEqual(r["stakes"], "low")
        self.assertFalse(r["hold"])

    def test_thresholds(self):
        base = {"domain": "general", "reversible": "yes", "independent_sources": 3}
        self.assertEqual(tr.agreement(dict(base, consensus_share=0.60)), "strong")
        self.assertEqual(tr.agreement(dict(base, consensus_share=0.599)), "soft")
        self.assertEqual(tr.agreement(dict(base, consensus_share=0.35)), "soft")
        self.assertEqual(tr.agreement(dict(base, consensus_share=0.349)), "none")
        self.assertEqual(tr.agreement(dict(base, consensus_share=0.9, independent_sources=2)), "unproven")
        self.assertEqual(tr.agreement({"domain": "general"}), "unknown")
        self.assertEqual(tr.stake_level({"domain": "money", "amount": 999, "reversible": "yes"}), "low")
        self.assertEqual(tr.stake_level({"domain": "money", "amount": 1000, "reversible": "yes"}), "high")
        self.assertEqual(tr.stake_level({"domain": "health", "reversible": "yes"}), "high")

    def test_conflict_and_invalid_input(self):
        r = tr.triage({"domain": "study", "seller_involved": True})
        self.assertIn("CONFLICT_OF_INTEREST", r["classes"])
        with self.assertRaises(ValueError):
            tr.triage({"domain": "nope"})
        with self.assertRaises(ValueError):
            tr.triage({"domain": "money", "consensus_share": 1.2})
        with self.assertRaises(ValueError):
            tr.triage({"domain": "money", "claims_total": 1, "claims_checked_at_source": 2})

    def test_cli_exit_codes(self):
        hold = tmp({"domain": "legal", "claims_total": 1, "claims_checked_at_source": 0})
        self.assertEqual(run("triage.py", hold)[0], 3)
        ok = tmp({"domain": "general", "reversible": "yes"})
        self.assertEqual(run("triage.py", ok)[0], 0)
        self.assertEqual(run("triage.py", tmp("{not json}"))[0], 2)
        self.assertEqual(run("triage.py", "-", stdin=json.dumps({"domain": "place"}))[0], 0)


class LedgerTests(unittest.TestCase):
    GOOD = {"claim": "98% of AIs say an index fund", "kind": "figure", "number": "98%",
            "denominator": "answers that named something (596 of 608)", "source": "https://a90.com/same-advice/",
            "opened": True, "date": "2026-12-04"}

    def levels(self, entries):
        return [(a, b) for a, b, _ in ll.lint_ledger(entries)]

    def test_clean_entry(self):
        self.assertEqual(ll.lint_ledger([self.GOOD]), [])

    def test_figure_without_denominator_fails(self):
        e = dict(self.GOOD)
        del e["denominator"]
        self.assertIn(("FAIL", "claim 1"), self.levels([e]))

    def test_percentage_in_text_needs_denominator_even_if_kind_is_fact(self):
        e = {"claim": "90% say computer science", "kind": "fact", "source": "https://x", "opened": True, "date": "2026"}
        self.assertTrue(any("denominator" in m for _, _, m in ll.lint_ledger([e])))

    def test_source_missing_or_not_opened(self):
        a = dict(self.GOOD, source="")
        b = dict(self.GOOD, opened=False)
        self.assertTrue(any("no source" in m for _, _, m in ll.lint_ledger([a])))
        self.assertTrue(any("not opened" in m for _, _, m in ll.lint_ledger([b])))

    def test_self_reported_and_missing_date_warn(self):
        e = dict(self.GOOD, self_reported=True)
        del e["date"]
        self.assertEqual(sorted(l for l, _, _ in ll.lint_ledger([e])), ["WARN", "WARN"])

    def test_empty_ledger_fails(self):
        self.assertEqual(ll.lint_ledger([])[0][0], "FAIL")

    def test_report_scan(self):
        bad = "You should buy a global ETF now. It is risk-free and will return 7% a year. The best option, always."
        fails = [m for l, _, m in ll.lint_report(bad) if l == "FAIL"]
        warns = [m for l, _, m in ll.lint_report(bad) if l == "WARN"]
        self.assertGreaterEqual(len(fails), 3)
        self.assertGreaterEqual(len(warns), 2)
        self.assertEqual(ll.lint_report("Check the key claim in the regulator's guide before acting."), [])

    def test_report_scan_spanish(self):
        self.assertTrue(any(l == "FAIL" for l, _, _ in ll.lint_report("Te recomiendo comprar este fondo, rentabilidad garantizada.")))

    def test_cli(self):
        path = tmp([self.GOOD])
        self.assertEqual(run("ledger_lint.py", path)[0], 0)
        bad = tmp([dict(self.GOOD, source="")])
        self.assertEqual(run("ledger_lint.py", bad)[0], 1)
        self.assertEqual(run("ledger_lint.py", tmp("nope"))[0], 2)
        rep = tmp("Check at source.", ".md")
        self.assertEqual(run("ledger_lint.py", "--report", rep)[0], 0)


if __name__ == "__main__":
    unittest.main(verbosity=1)
