#!/usr/bin/env python3
"""Validate the sem-skills repository. Standard library only.

Checks SKILL.md headers, the JSON files, version consistency, plugin source
paths, plugin licenses and every relative link in the Markdown files.

Two kinds of version are kept apart:
  repository version  the newest heading of CHANGELOG.md; must equal metadata.version in marketplace.json
  plugin version      "version" in plugins/<name>/.claude-plugin/plugin.json; must equal the marketplace entry

Run it on another folder laid out the same way with --root <folder> (the CI does this for template/).

Description rules (see DESCRIPTION RULES below) are errors while STRICT_DESCRIPTIONS is True (set it to False to downgrade them to warnings).
Exits 1 if anything fails and prints OK when everything passes.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sync_marketplace  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALLOWED_KEYS = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}
KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SKIP_DIRS = {".git", "node_modules", ".venv", "__pycache__"}
MAX_SKILL_LINES = 500
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")

# DESCRIPTION RULES. True makes them errors; False downgrades them to warnings.
STRICT_DESCRIPTIONS = True
MAX_DESCRIPTION_CHARS = 700    # the hard limit is 1024; shorter descriptions cost fewer tokens on every session
USE_WHEN_MAX_FRACTION = 0.40   # "Use when" must start within the first 40 percent of the description

# Plugins that exist in plugins/ but are not published yet: they may be missing from marketplace.json.
UNPUBLISHED = sync_marketplace.UNPUBLISHED

errors = []
warnings = []


def fail(path, message):
    errors.append("%s: %s" % (os.path.relpath(path, ROOT).replace(os.sep, "/"), message))


def describe_problem(path, message):
    """Record a description-rule problem as an error or a warning depending on STRICT_DESCRIPTIONS."""
    (errors if STRICT_DESCRIPTIONS else warnings).append(
        "%s: %s" % (os.path.relpath(path, ROOT).replace(os.sep, "/"), message))


def check_description(path, desc):
    if len(desc) > MAX_DESCRIPTION_CHARS:
        describe_problem(path, "description is %d characters (target at most %d)" % (len(desc), MAX_DESCRIPTION_CHARS))
    position = desc.lower().find("use when")
    if position < 0:
        describe_problem(path, 'description has no "Use when" clause')
    elif position > USE_WHEN_MAX_FRACTION * len(desc):
        describe_problem(path, '"Use when" starts at %d%% of the description (target within %d%%)'
                         % (round(100 * position / len(desc)), round(100 * USE_WHEN_MAX_FRACTION)))


def load_json(path):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError) as exc:
        fail(path, "invalid JSON (%s)" % exc)
        return None


def parse_frontmatter(path):
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    if not lines or lines[0].strip() != "---":
        fail(path, "missing frontmatter (file must start with ---)")
        return None
    try:
        end = lines.index("---", 1)
    except ValueError:
        fail(path, "frontmatter is not closed with ---")
        return None
    data, key, buf = {}, None, []
    for line in lines[1:end]:
        match = re.match(r"^([A-Za-z][\w-]*):\s?(.*)$", line)
        if match and not line.startswith((" ", "\t")):
            if key:
                data[key] = " ".join(buf).strip()
            key, value = match.group(1), match.group(2).strip()
            buf = [] if value in (">", "|", ">-", "|-") else [value]
        elif key:
            buf.append(line.strip())
    if key:
        data[key] = " ".join(buf).strip()
    return data


def check_skills():
    plugins_dir = os.path.join(ROOT, "plugins")
    for plugin in sorted(os.listdir(plugins_dir)):
        skills_dir = os.path.join(plugins_dir, plugin, "skills")
        if not os.path.isdir(skills_dir):
            fail(os.path.join(plugins_dir, plugin), "no skills/ folder")
            continue
        for folder in sorted(os.listdir(skills_dir)):
            path = os.path.join(skills_dir, folder, "SKILL.md")
            if not os.path.isfile(path):
                fail(os.path.join(skills_dir, folder), "missing SKILL.md")
                continue
            meta = parse_frontmatter(path)
            if meta is None:
                continue
            for key in meta:
                if key not in ALLOWED_KEYS:
                    fail(path, "frontmatter key not allowed: %s" % key)
            name = meta.get("name", "")
            if not name:
                fail(path, "frontmatter has no name")
            elif not KEBAB.match(name) or len(name) > 64:
                fail(path, "name must be kebab-case and at most 64 characters: %r" % name)
            elif name != folder:
                fail(path, "name %r does not match folder %r" % (name, folder))
            desc = meta.get("description", "")
            if not desc:
                fail(path, "frontmatter has no description")
            elif len(desc) > 1024:
                fail(path, "description is %d characters (max 1024)" % len(desc))
            else:
                check_description(path, desc)
                manifest_path = os.path.join(plugins_dir, plugin, ".claude-plugin", "plugin.json")
                try:
                    with open(manifest_path, encoding="utf-8") as mh:
                        manifest_desc = json.load(mh).get("description")
                except (OSError, ValueError):
                    manifest_desc = None
                if manifest_desc is not None and manifest_desc != desc:
                    describe_problem(path, "description differs from plugin.json (run the same text in both)")
            if meta.get("license") != "MIT":
                fail(path, "frontmatter needs license: MIT")
            with open(path, encoding="utf-8") as fh:
                count = len(fh.read().splitlines())
            if count > MAX_SKILL_LINES:
                fail(path, "%d lines (max %d)" % (count, MAX_SKILL_LINES))


def check_json_and_versions():
    market_path = os.path.join(ROOT, ".claude-plugin", "marketplace.json")
    market = load_json(market_path)
    manifests = {}
    plugins_dir = os.path.join(ROOT, "plugins")
    for plugin in sorted(os.listdir(plugins_dir)):
        manifest = os.path.join(plugins_dir, plugin, ".claude-plugin", "plugin.json")
        if not os.path.isfile(manifest):
            fail(os.path.join(plugins_dir, plugin), "missing .claude-plugin/plugin.json")
            continue
        data = load_json(manifest)
        if data is None:
            continue
        manifests[plugin] = data
        if data.get("name") != plugin:
            fail(manifest, "name %r does not match folder %r" % (data.get("name"), plugin))
        if data.get("license") != "MIT":
            fail(manifest, "license must be MIT")
        if not SEMVER.match(str(data.get("version", ""))):
            fail(manifest, "version must look like 1.2.3, got %r" % data.get("version"))
        if not os.path.isfile(os.path.join(plugins_dir, plugin, "LICENSE")):
            fail(os.path.join(plugins_dir, plugin), "missing LICENSE")
    if market is not None:
        listed = set()
        for entry in market.get("plugins", []):
            name = entry.get("name")
            listed.add(name)
            source = entry.get("source", "")
            if not os.path.isdir(os.path.normpath(os.path.join(ROOT, source))):
                fail(market_path, "source for %s does not exist: %s" % (name, source))
            manifest = manifests.get(name)
            if manifest is None:
                fail(market_path, "plugin %s has no matching plugin.json" % name)
                continue
            if entry.get("version") != manifest.get("version"):
                fail(market_path, "version of %s is %s but plugin.json says %s (run scripts/sync_marketplace.py)"
                     % (name, entry.get("version"), manifest.get("version")))
            if entry.get("description") != manifest.get("description"):
                fail(market_path, "description of %s differs from plugin.json (run scripts/sync_marketplace.py)" % name)
        for name in manifests:
            if name not in listed and name not in UNPUBLISHED:
                fail(market_path, "plugin %s exists in plugins/ but is not in the marketplace" % name)
        repo_version = market.get("metadata", {}).get("version")
        changelog_version = sync_marketplace.repo_version()
        if not changelog_version:
            fail(os.path.join(ROOT, "CHANGELOG.md"), "no version heading like '## [1.7.0] - 2026-12-05' found")
        elif repo_version != changelog_version:
            fail(market_path, "metadata.version %s is not the repository version in CHANGELOG.md (%s)"
                 % (repo_version, changelog_version))
        for key in ("$schema", "owner", "name"):
            if key not in market:
                fail(market_path, "missing %s" % key)
        if "url" not in market.get("owner", {}):
            fail(market_path, "owner has no url")
    for plugin in manifests:
        results = os.path.join(ROOT, "evals", plugin, "results.json")
        if os.path.isfile(results):
            check_results(plugin, results)
        trigger = os.path.join(ROOT, "evals", plugin, "trigger_eval.json")
        if not os.path.isfile(trigger):
            fail(os.path.join(ROOT, "evals", plugin), "missing trigger_eval.json")
            continue
        cases = load_json(trigger)
        if not isinstance(cases, list):
            continue
        valid = all(isinstance(c, dict) and isinstance(c.get("query"), str)
                    and isinstance(c.get("should_trigger"), bool) for c in cases)
        if not valid:
            fail(trigger, "each entry needs a string query and a boolean should_trigger")
        elif sum(c["should_trigger"] for c in cases) < 10 or sum(not c["should_trigger"] for c in cases) < 10:
            fail(trigger, "needs at least 10 queries that trigger and 10 that do not")


def is_count(value, limit=None):
    ok = isinstance(value, int) and not isinstance(value, bool) and value >= 0
    return ok and (limit is None or value <= limit)


def is_score(value, limit=None):
    """A score is a count of checks passed, or a mean of several scenarios (so a decimal is fine)."""
    ok = isinstance(value, (int, float)) and not isinstance(value, bool) and value >= 0
    return ok and (limit is None or value <= limit)


def check_results(plugin, path):
    """Schema of evals/<name>/results.json, the file the README table is built from."""
    data = load_json(path)
    if data is None:
        return
    if not isinstance(data, dict):
        fail(path, "must be a JSON object")
        return
    if not isinstance(data.get("round"), (int, str)) or isinstance(data.get("round"), bool):
        fail(path, "round must be a number or a string")
    if not isinstance(data.get("independent"), bool):
        fail(path, "independent must be true or false")
    if not re.match(r"^\d{4}-\d{2}-\d{2}$", str(data.get("date", ""))):
        fail(path, "date must look like 2026-12-05")
    top = data.get("max")
    if not is_count(top) or top == 0:
        fail(path, "max must be a positive integer (the top score)")
        top = None
    if not any(m in data for m in ("haiku", "sonnet")):
        fail(path, "needs a haiku or a sonnet block")
    for model in ("haiku", "sonnet"):
        block = data.get(model)
        if block is None:
            continue
        if not isinstance(block, dict):
            fail(path, "%s must be an object with without and with" % model)
            continue
        for cond in ("without", "with"):
            value = block.get(cond)
            if value is not None and not is_score(value, top):
                fail(path, "%s.%s must be a number from 0 to max (or null when not run)" % (model, cond))
    trig = data.get("trigger")
    if trig is not None:
        if not isinstance(trig, dict) or not all(is_count(trig.get(k)) for k in
                                                 ("should", "fired", "should_not", "false_fires")):
            fail(path, "trigger needs integers should, fired, should_not and false_fires")
        elif trig["fired"] > trig["should"] or trig["false_fires"] > trig["should_not"]:
            fail(path, "trigger: fired cannot exceed should, and false_fires cannot exceed should_not")


def slugify(heading):
    slug = re.sub(r"[^\w\- ]", "", heading.strip().lower().replace("`", ""))
    return slug.replace(" ", "-")


def markdown_files():
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            if name.lower().endswith(".md"):
                yield os.path.join(dirpath, name)


LINK = re.compile(r"!?\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
HTML_REF = re.compile(r"(?:src|href)=[\"']([^\"']+)[\"']")


def check_links():
    for path in markdown_files():
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        in_code, refs, headings = False, [], set()
        for number, line in enumerate(text.splitlines(), 1):
            if line.lstrip().startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue
            heading = re.match(r"^#{1,6}\s+(.*)$", line)
            if heading:
                headings.add(slugify(heading.group(1)))
            stripped = re.sub(r"`[^`]*`", "", line)
            for match in LINK.finditer(stripped):
                refs.append((number, match.group(1)))
            for match in HTML_REF.finditer(stripped):
                refs.append((number, match.group(1)))
        for number, ref in refs:
            if re.match(r"^(?:[a-z][a-z0-9+.-]*:|//)", ref, re.I):
                continue
            target, _, anchor = ref.partition("#")
            if not target:
                if anchor and anchor not in headings:
                    fail(path, "line %d: anchor #%s not found" % (number, anchor))
                continue
            resolved = os.path.normpath(os.path.join(os.path.dirname(path), target))
            if not os.path.exists(resolved):
                fail(path, "line %d: broken link %s" % (number, ref))


def main(argv):
    global ROOT
    if "--root" in argv:
        # Validate another folder laid out like this repository, for example: python scripts/validate.py --root template
        ROOT = os.path.abspath(argv[argv.index("--root") + 1])
        sync_marketplace.set_root(ROOT)
    check_skills()
    check_json_and_versions()
    check_links()
    if warnings:
        print("%d description warnings (set STRICT_DESCRIPTIONS = True to make them errors):" % len(warnings))
        for message in warnings:
            print("  ~ " + message)
    if errors:
        print("FAILED (%d problems)" % len(errors))
        for message in errors:
            print("  - " + message)
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
