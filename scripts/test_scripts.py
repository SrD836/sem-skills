"""Tests for the helper scripts of this repository. Run: python -m unittest discover -s scripts -p "test_*.py"
Standard library only; nothing here calls the network or the Claude CLI."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import build_readme_table  # noqa: E402
import check_links  # noqa: E402
import new_skill  # noqa: E402
import run_trigger  # noqa: E402
import sync_marketplace  # noqa: E402


class SyncMarketplace(unittest.TestCase):
    def test_description_and_version_follow_plugin_json(self):
        market = sync_marketplace.read_json(sync_marketplace.MARKET)
        stale = json.loads(json.dumps(market))
        stale["plugins"][0]["description"] = "old text"
        stale["plugins"][0]["version"] = "0.0.1"
        new, changes = sync_marketplace.build(stale)
        name = stale["plugins"][0]["name"]
        manifest = sync_marketplace.manifests()[name]
        self.assertEqual(new["plugins"][0]["description"], manifest["description"])
        self.assertEqual(new["plugins"][0]["version"], manifest["version"])
        self.assertTrue(any(c.startswith(name + ": description") for c in changes))

    def test_repository_version_comes_from_changelog(self):
        self.assertRegex(sync_marketplace.repo_version(), r"^\d+\.\d+\.\d+$")

    def test_render_round_trips(self):
        data = sync_marketplace.read_json(sync_marketplace.MARKET)
        self.assertEqual(json.loads(sync_marketplace.render(data)), data)


class RunTrigger(unittest.TestCase):
    def test_skill_calls_are_read_from_the_stream(self):
        stream = "\n".join(json.dumps(e) for e in [
            {"type": "system"},
            {"type": "assistant", "message": {"content": [{"type": "text", "text": "hi"}]}},
            {"type": "assistant", "message": {"content": [
                {"type": "tool_use", "name": "Skill", "input": {"skill": "semqcrypt:semqcrypt"}},
                {"type": "tool_use", "name": "Read", "input": {"file_path": "x"}}]}},
        ]) + "\nnot json\n"
        self.assertEqual(run_trigger.skills_called(stream), ["semqcrypt"])
        self.assertEqual(run_trigger.skills_called(""), [])

    def test_summary_counts(self):
        rows = [{"should_trigger": True, "fired": True}, {"should_trigger": True, "fired": False},
                {"should_trigger": False, "fired": True}, {"should_trigger": False, "fired": False}]
        self.assertEqual(run_trigger.summarise(rows),
                         {"should": 2, "fired": 1, "should_not": 2, "false_fires": 1})

    def test_history_keeps_the_earlier_summary(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "x", "trigger_results.json")
            row = [{"query": "q", "should_trigger": True, "fired": True}]
            run_trigger.write_results(path, "s", "haiku", ["s"], row, "before")
            run_trigger.write_results(path, "s", "haiku", ["s"], row, "after")
            with open(path, encoding="utf-8") as fh:
                data = json.load(fh)
            self.assertEqual(data["label"], "after")
            self.assertEqual(data["history"][0]["label"], "before")


class ReadmeTable(unittest.TestCase):
    def test_first_sentence(self):
        self.assertEqual(build_readme_table.first_sentence("Do a thing. Use when you say x."), "Do a thing.")
        self.assertEqual(build_readme_table.first_sentence("No full stop"), "No full stop")


class CheckLinks(unittest.TestCase):
    def test_repository_links_map_to_paths(self):
        self.assertEqual(check_links.repo_path("https://github.com/SrD836/sem-skills/blob/main/docs/how-we-test.md"),
                         "docs/how-we-test.md")
        self.assertIsNone(check_links.repo_path("https://github.com/other/repo/blob/main/a.md"))

    def test_clean_keeps_balanced_parentheses(self):
        self.assertEqual(check_links.clean("https://x.org/a(b)c)"), "https://x.org/a(b)c")
        self.assertEqual(check_links.clean("https://x.org/a."), "https://x.org/a")

    def test_placeholders_are_skipped(self):
        self.assertTrue(check_links.skipped("https://collector.example.test/in"))
        self.assertTrue(check_links.skipped("https://github.com/<user>/repo"))
        self.assertFalse(check_links.skipped("https://semanalia.com/"))


class TemplateAndValidator(unittest.TestCase):
    def run_validate(self, *args):
        return subprocess.run([sys.executable, os.path.join(HERE, "validate.py"), *args],
                              capture_output=True, text=True, encoding="utf-8")

    def test_template_passes_validate(self):
        result = self.run_validate("--root", os.path.join(ROOT, "template"))
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertNotIn("warnings", result.stdout, result.stdout)

    def test_new_skill_from_template_passes_validate(self):
        with tempfile.TemporaryDirectory() as tmp:
            # The template is itself a small repository: use a copy of it as the root, with template/ inside.
            shutil.copytree(os.path.join(ROOT, "template"), tmp, dirs_exist_ok=True)
            shutil.copytree(os.path.join(ROOT, "template"), os.path.join(tmp, "template"))
            new_skill.create("semdemo", root=tmp)
            sync_marketplace.set_root(tmp)
            try:
                sync_marketplace.main(["--add-new"])
            finally:
                sync_marketplace.set_root(ROOT)
            result = self.run_validate("--root", tmp)
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertTrue(os.path.isfile(os.path.join(tmp, "plugins", "semdemo", "skills", "semdemo", "SKILL.md")))

    def test_new_skill_rejects_bad_names(self):
        with self.assertRaises(ValueError):
            new_skill.create("Bad Name", root=ROOT)
        with self.assertRaises(FileExistsError):
            new_skill.create("semqcrypt", root=ROOT)


if __name__ == "__main__":
    unittest.main()
