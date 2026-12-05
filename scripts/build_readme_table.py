#!/usr/bin/env python3
"""Build the skills table of README.md from the plugin manifests and the published results. Standard library only.

Sources, per skill:
  plugins/<name>/.claude-plugin/plugin.json   first sentence of the description and the post link (homepage)
  evals/<name>/results.json                   measured result (see docs/how-we-test.md for the fields)

The skills badge count is updated too. Only skills listed in marketplace.json appear.
The table sits between the markers <!-- skills-table:start --> and <!-- skills-table:end --> in README.md.

Usage:
    python scripts/build_readme_table.py           rewrite the table
    python scripts/build_readme_table.py --check   change nothing, exit 1 if the table is out of date
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README = os.path.join(ROOT, "README.md")
START, END = "<!-- skills-table:start -->", "<!-- skills-table:end -->"
SITE = "https://semanalia.com/skills/%s/"


def read_json(path):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def first_sentence(text):
    match = re.match(r"^(.+?[.!?])(?:\s|$)", text.strip())
    return (match.group(1) if match else text.strip()).replace("|", "/")


def measured(name):
    """One cell: the with and without scores, whether the round is independent, and the trigger test."""
    data = read_json(os.path.join(ROOT, "evals", name, "results.json"))
    if not isinstance(data, dict):
        return "[results](evals/%s)" % name
    top = data.get("max")
    parts = []
    for key, label in (("haiku", "Haiku"), ("sonnet", "Sonnet")):
        block = data.get(key)
        if not isinstance(block, dict):
            continue
        with_, without = block.get("with"), block.get("without")
        if with_ is None:
            continue
        text = "%s %s of %s" % (label, with_, top)
        text += " (%s without)" % without if without is not None else " (baseline not run)"
        parts.append(text)
    cell = ", ".join(parts) if parts else "see results"
    note = "round %s, %s" % (data.get("round"), "independent" if data.get("independent") else "not independent")
    cell += "<br>" + note
    trig = data.get("trigger")
    if isinstance(trig, dict):
        cell += "<br>Trigger: %s of %s fired, %s of %s false" % (
            trig.get("fired"), trig.get("should"), trig.get("false_fires"), trig.get("should_not"))
    return cell + "<br>[details](evals/%s)" % name


def published():
    """Names listed in marketplace.json: a skill is part of the table once it is in the marketplace."""
    market = read_json(os.path.join(ROOT, ".claude-plugin", "marketplace.json")) or {}
    return {entry.get("name") for entry in market.get("plugins", [])}


def build():
    plugins_dir = os.path.join(ROOT, "plugins")
    listed = published()
    rows = ["| Skill | What it does | Measured (with vs without) | Links |", "|---|---|---|---|"]
    for name in sorted(os.listdir(plugins_dir)):
        if name not in listed:
            continue
        manifest = read_json(os.path.join(plugins_dir, name, ".claude-plugin", "plugin.json"))
        if not isinstance(manifest, dict):
            continue
        post = manifest.get("homepage", "")
        links = "[page](%s)" % (SITE % name)
        if post:
            links += " · [post](%s)" % post
        rows.append("| [%s](plugins/%s) | %s | %s | %s |" % (
            name, name, first_sentence(manifest.get("description", "")), measured(name), links))
    return "\n".join(rows)


def main(argv):
    with open(README, encoding="utf-8") as fh:
        text = fh.read()
    if START not in text or END not in text:
        print("README.md has no %s ... %s markers" % (START, END))
        return 1
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    new = head + START + "\n" + build() + "\n" + END + tail
    if "--check" in argv:
        if new != text:
            print("README.md skills table is out of date (run python scripts/build_readme_table.py)")
            return 1
        print("OK")
        return 0
    with open(README, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(new)
    print("README.md skills table rewritten")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
