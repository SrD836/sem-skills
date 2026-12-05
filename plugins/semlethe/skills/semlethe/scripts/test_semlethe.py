#!/usr/bin/env python3
"""Tests for memaudit.py, check_evidence.py and dream_plan.py. Standard library only.

Run:  python test_semlethe.py        (from this folder or anywhere)
It uses the sample store in ../examples/messy-store and builds anything else it needs in a temp folder.
No secret-looking string is stored in the repository: the test builds one at run time.
"""
import contextlib
import io
import json
import os
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import memaudit  # noqa: E402
import check_evidence  # noqa: E402
import dream_plan  # noqa: E402

STORE = os.path.join(HERE, "..", "examples", "messy-store")
TODAY = "2026-12-04"


def run(module, *args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = module.main(list(args))
    return code, buf.getvalue()


def write(root, rel, text):
    path = os.path.join(root, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


class AuditTests(unittest.TestCase):
    def codes(self, *extra):
        code, out = run(memaudit, STORE, "--today", TODAY, "--json", *extra)
        data = json.loads(out)
        return code, {f["code"] for f in data["findings"]}, data

    def test_sample_store_findings(self):
        code, codes, data = self.codes()
        self.assertEqual(code, 2)  # an instruction-like note is high severity
        for expected in ("INSTRUCTION-LIKE", "CONTRADICTION", "DANGLING-LINK", "DUPLICATE", "SHARED-PAGE",
                         "STALE", "NO-PROVENANCE", "OBSERVABLE", "ORPHAN", "UNVERIFIED"):
            self.assertIn(expected, codes)
        self.assertEqual(data["stats"]["index"], "MEMORY.md")

    def test_transcripts_are_not_notes(self):
        _, _, data = self.codes()
        self.assertEqual(data["stats"]["files"], 11)

    def test_budget(self):
        code, codes, _ = self.codes("--max-lines", "3")
        self.assertIn("BUDGET-LINES", codes)
        code, codes, _ = self.codes("--max-bytes", "100")
        self.assertIn("BUDGET-BYTES", codes)

    def test_stale_depends_on_today(self):
        _, out = run(memaudit, STORE, "--today", "2026-09-01", "--json")
        stale = [f for f in json.loads(out)["findings"] if f["code"] == "STALE"]
        self.assertEqual(stale, [])

    def test_secret_never_printed(self):
        fake = "sk" + "-" + "A1b2C3d4" * 4  # built at run time so no secret-looking text sits in the repo
        with tempfile.TemporaryDirectory() as tmp:
            write(tmp, "MEMORY.md", "# Index\n")
            write(tmp, "notes/deploy.md", "---\ntype: fact\nsource: user\n---\n# Deploy\nThe key is %s for the shop.\n" % fake)
            code, out = run(memaudit, tmp, "--today", TODAY)
            self.assertEqual(code, 2)
            self.assertIn("SECRET", out)
            self.assertNotIn(fake, out)
            code, out = run(memaudit, tmp, "--today", TODAY, "--json")
            self.assertNotIn(fake, out)

    def test_clean_store_exits_zero(self):
        with tempfile.TemporaryDirectory() as tmp:
            write(tmp, "MEMORY.md", "# Index\n\n- [Rollback](rules/rollback.md)\n")
            write(tmp, "rules/rollback.md",
                  "---\ntype: rule\nsource: user\nverified: 2026-12-01\n---\n# Rollback\nUse the rollback command, not a revert.\n")
            code, out = run(memaudit, tmp, "--today", TODAY)
            self.assertEqual(code, 0, out)

    def test_wiki_bloat(self):
        with tempfile.TemporaryDirectory() as tmp:
            store, corpus = os.path.join(tmp, "store"), os.path.join(tmp, "corpus")
            write(corpus, "a.txt", "x" * 1000)
            write(store, "MEMORY.md", "# Index\n")
            write(store, "wiki/a.md", "---\ntype: fact\nsource: user\n---\n" + "word " * 400)
            _, out = run(memaudit, store, "--today", TODAY, "--corpus", corpus, "--json")
            data = json.loads(out)
            self.assertIn("WIKI-BLOAT", {f["code"] for f in data["findings"]})
            self.assertGreater(data["stats"]["store_to_corpus_ratio"], 1.0)

    def test_near_duplicate(self):
        base = "the nightly backup job runs at two in the morning and writes to the archive bucket before the report is mailed"
        with tempfile.TemporaryDirectory() as tmp:
            write(tmp, "a.md", "---\ntype: fact\nsource: user\n---\n# A\n%s to the team.\n" % base)
            write(tmp, "b.md", "---\ntype: fact\nsource: user\n---\n# B\n%s to everyone.\n" % base)
            _, out = run(memaudit, tmp, "--today", TODAY, "--json")
            self.assertIn("NEAR-DUPLICATE", {f["code"] for f in json.loads(out)["findings"]})


class EvidenceTests(unittest.TestCase):
    def test_quotes(self):
        code, out = run(check_evidence, STORE, "--json")
        status = {r["path"]: r["status"] for r in json.loads(out)}
        self.assertEqual(status["deploy/rollback.md"], "VERIFIED")
        self.assertEqual(status["deploy/staging-notes.md"], "VERIFIED")
        self.assertEqual(status["deploy/staging-host.md"], "NOT-FOUND")
        self.assertEqual(status["people/support-contact.md"], "NO-EVIDENCE")
        self.assertEqual(code, 1)

    def test_strict_and_missing_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            write(tmp, "transcripts/s1.md", "user: always tag the release before the deploy.\n")
            write(tmp, "n1.md", "---\ntype: rule\nevidence: \"Always tag the release before the deploy\"\n---\n# Tag\nTag first.\n")
            write(tmp, "n2.md", "---\ntype: rule\nsource: transcripts/missing.md\n---\n# X\nx\n")
            write(tmp, "n3.md", "---\ntype: fact\n---\n# Y\ny\n")
            code, out = run(check_evidence, tmp, "--json")
            status = {r["path"]: r["status"] for r in json.loads(out)}
            self.assertEqual(status["n1.md"], "VERIFIED")
            self.assertEqual(status["n2.md"], "SOURCE-MISSING")
            self.assertEqual(status["n3.md"], "NO-EVIDENCE")
            self.assertEqual(code, 1)

    def test_quote_across_line_break(self):
        with tempfile.TemporaryDirectory() as tmp:
            write(tmp, "transcripts/s1.md", "user: the retry limit is\n3 attempts, then page the on-call.\n")
            write(tmp, "n1.md", "---\ntype: fact\nevidence: \"retry limit is 3 attempts\"\n---\n# R\nr\n")
            code, out = run(check_evidence, tmp, "--json")
            self.assertEqual(json.loads(out)[0]["status"], "VERIFIED")
            self.assertEqual(code, 0)


class DreamTests(unittest.TestCase):
    def test_emit_does_not_touch_input_and_applies_mechanical_ops(self):
        before = dream_plan.tree_hash(STORE)
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "dreamed")
            code, text = run(dream_plan, STORE, "--today", TODAY, "--emit", out)
            self.assertEqual(code, 1)
            self.assertEqual(dream_plan.tree_hash(STORE), before)
            self.assertFalse(os.path.exists(os.path.join(out, "habits", "run-tests-first-copy.md")))
            self.assertTrue(os.path.exists(os.path.join(out, "habits", "run-tests-first.md")))
            self.assertTrue(os.path.exists(os.path.join(out, "quarantine", "inbox", "web-snippet.md")))
            self.assertFalse(os.path.exists(os.path.join(out, "inbox", "web-snippet.md")))
            with open(os.path.join(out, "wiki", "payments.md"), encoding="utf-8") as fh:
                self.assertIn("[[payment-provider-escrow-agreement]]", fh.read())
            with open(os.path.join(out, "DREAM-LOG.md"), encoding="utf-8") as fh:
                log = fh.read()
            self.assertIn("DEDUPE", log)
            with open(os.path.join(out, "DREAM-TODO.md"), encoding="utf-8") as fh:
                todo = fh.read()
            self.assertIn("RESOLVE-CONTRADICTION", todo)
            self.assertNotIn("run-tests-first-copy", todo)  # removed notes need no judgment item
            # the result audits cleaner than the input
            code2, out2 = run(memaudit, out, "--today", TODAY, "--json")
            codes = {f["code"] for f in json.loads(out2)["findings"]}
            self.assertNotIn("DUPLICATE", codes)
            self.assertNotIn("DANGLING-LINK", codes)
            self.assertNotIn("INSTRUCTION-LIKE", codes)

    def test_refuses_unsafe_emit_targets(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = os.path.join(tmp, "store")
            shutil.copytree(STORE, store)
            with self.assertRaises(SystemExit):
                run(dream_plan, store, "--today", TODAY, "--emit", os.path.join(store, "inside"))
            busy = os.path.join(tmp, "busy")
            write(busy, "x.md", "x")
            with self.assertRaises(SystemExit):
                run(dream_plan, store, "--today", TODAY, "--emit", busy)

    def test_redacts_secret_in_the_copy_only(self):
        fake = "sk" + "-" + "Z9y8X7w6" * 4
        with tempfile.TemporaryDirectory() as tmp:
            store, out = os.path.join(tmp, "store"), os.path.join(tmp, "out")
            write(store, "MEMORY.md", "# Index\n")
            write(store, "a.md", "---\ntype: fact\nsource: user\n---\n# A\nUse key %s here.\n" % fake)
            run(dream_plan, store, "--today", TODAY, "--emit", out)
            with open(os.path.join(store, "a.md"), encoding="utf-8") as fh:
                self.assertIn(fake, fh.read())  # the input keeps it: the dream never edits the input
            with open(os.path.join(out, "a.md"), encoding="utf-8") as fh:
                copy = fh.read()
            self.assertNotIn(fake, copy)
            self.assertIn("[REDACTED]", copy)

    def test_rebuild_index_fits_budget(self):
        with tempfile.TemporaryDirectory() as tmp:
            store, out = os.path.join(tmp, "store"), os.path.join(tmp, "out")
            lines = ["# Index"] + ["- [Note %d](n/note-%d.md): detail that should live in the page" % (i, i) for i in range(60)]
            write(store, "MEMORY.md", "\n".join(lines) + "\n")
            for i in range(60):
                write(store, "n/note-%d.md" % i,
                      "---\ntype: %s\nsource: user\nverified: 2026-12-01\n---\n# Note %d\nUnique content number %d about topic %d.\n" % (
                          "rule" if i % 3 == 0 else "fact", i, i, i * 7))
            code, text = run(dream_plan, store, "--today", TODAY, "--max-lines", "20", "--emit", out)
            self.assertIn("REBUILD-INDEX", text)
            with open(os.path.join(out, "MEMORY.md"), encoding="utf-8") as fh:
                new = fh.read().splitlines()
            self.assertLessEqual(len(new), 20)
            self.assertTrue(any("more notes" in l for l in new))
            self.assertTrue(any("rule" in l for l in new[4:8]))  # rules come first


if __name__ == "__main__":
    unittest.main(verbosity=2)
