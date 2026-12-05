#!/usr/bin/env python3
"""Keep .claude-plugin/marketplace.json in step with the plugin manifests. Standard library only.

The single source for a plugin's description and version is
plugins/<name>/.claude-plugin/plugin.json. This script copies both into the matching
marketplace entry. It also sets metadata.version to the repository version, which is the
newest version heading in CHANGELOG.md (a repository version is not a plugin version).

Usage:
    python scripts/sync_marketplace.py            rewrite marketplace.json
    python scripts/sync_marketplace.py --check    change nothing, exit 1 if the file is out of date

    --add-new                                     also list plugins that have a plugin.json but no entry

A plugin added with --add-new gets the category "productivity"; change it by hand if needed.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARKET = os.path.join(ROOT, ".claude-plugin", "marketplace.json")
CHANGELOG = os.path.join(ROOT, "CHANGELOG.md")
PLUGINS = os.path.join(ROOT, "plugins")
DEFAULT_CATEGORY = "productivity"
# Plugins that exist in plugins/ but are not published yet: --check does not ask for a marketplace entry for them.
UNPUBLISHED = {"semferris"}


def set_root(path):
    """Point the script at another repository layout (validate.py --root template uses this)."""
    global ROOT, MARKET, CHANGELOG, PLUGINS
    ROOT = os.path.abspath(path)
    MARKET = os.path.join(ROOT, ".claude-plugin", "marketplace.json")
    CHANGELOG = os.path.join(ROOT, "CHANGELOG.md")
    PLUGINS = os.path.join(ROOT, "plugins")


def read_json(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def repo_version():
    """Newest version heading of the changelog, for example '## [1.7.0] - 2026-12-05'."""
    with open(CHANGELOG, encoding="utf-8") as fh:
        for line in fh:
            match = re.match(r"^##\s+\[?(\d+\.\d+\.\d+)\]?", line)
            if match:
                return match.group(1)
    return None


def manifests():
    """Return {plugin name: plugin.json data} for every plugin folder with a readable manifest."""
    found = {}
    for name in sorted(os.listdir(PLUGINS)):
        path = os.path.join(PLUGINS, name, ".claude-plugin", "plugin.json")
        if not os.path.isfile(path):
            continue
        try:
            found[name] = read_json(path)
        except ValueError:
            continue
    return found


def build(market, add_new=False):
    """Return a new marketplace dict and a list of human-readable changes."""
    new = json.loads(json.dumps(market))
    changes = []
    data = manifests()
    by_name = {entry.get("name"): entry for entry in new.get("plugins", [])}
    for name, manifest in data.items():
        entry = by_name.get(name)
        if entry is None:
            if not add_new:
                if name not in UNPUBLISHED:
                    changes.append("%s: has a plugin.json but no marketplace entry (use --add-new)" % name)
                continue
            entry = {"name": name, "source": "./plugins/" + name}
            new.setdefault("plugins", []).append(entry)
            by_name[name] = entry
            entry["category"] = DEFAULT_CATEGORY
            changes.append("%s: added to the marketplace (check its category)" % name)
        for key in ("description", "version"):
            if key in manifest and entry.get(key) != manifest[key]:
                changes.append("%s: %s updated" % (name, key))
                entry[key] = manifest[key]
        if "keywords" not in entry and manifest.get("keywords"):
            entry["keywords"] = manifest["keywords"]
        entry.setdefault("license", manifest.get("license", "MIT"))
        # Keep the key order the file already uses.
        order = ["name", "source", "description", "version", "category", "keywords", "license"]
        ordered = {k: entry[k] for k in order if k in entry}
        ordered.update({k: v for k, v in entry.items() if k not in ordered})
        entry.clear()
        entry.update(ordered)
    for name in list(by_name):
        if name not in data:
            changes.append("%s: listed in the marketplace but has no plugin.json (left alone)" % name)
    version = repo_version()
    meta = new.setdefault("metadata", {})
    if version and meta.get("version") != version:
        changes.append("metadata.version %s -> %s (CHANGELOG)" % (meta.get("version"), version))
        meta["version"] = version
    return new, changes


def render(data):
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def main(argv):
    check = "--check" in argv
    market = read_json(MARKET)
    new, changes = build(market, add_new="--add-new" in argv)
    if check:
        if changes:
            print("marketplace.json is out of date (run python scripts/sync_marketplace.py):")
            for line in changes:
                print("  - " + line)
            return 1
        print("OK")
        return 0
    with open(MARKET, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(render(new))
    if changes:
        print("Updated marketplace.json:")
        for line in changes:
            print("  - " + line)
    else:
        print("marketplace.json already up to date")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
