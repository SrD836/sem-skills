#!/usr/bin/env python3
"""Start a new skill from template/. Standard library only.

Usage: python scripts/new_skill.py semfoo

Copies template/plugins/semexample, template/evals/semexample and template/chat/semexample.md into this repository
under the new name, replaces the placeholder name inside the files, and adds the plugin to marketplace.json
(through sync_marketplace.py). Then edit the files: every sentence that explains the template has to go.
"""
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLACEHOLDER = "semexample"
NAME = re.compile(r"^sem[a-z0-9]+(-[a-z0-9]+)*$")


def create(name, root=ROOT):
    if not NAME.match(name) or len(name) > 64:
        raise ValueError("name must start with 'sem', use lowercase letters, digits and hyphens, at most 64 characters")
    template = os.path.join(root, "template")
    pairs = [("plugins/" + PLACEHOLDER, "plugins/" + name), ("evals/" + PLACEHOLDER, "evals/" + name),
             ("chat/%s.md" % PLACEHOLDER, "chat/%s.md" % name)]
    for _, dst in pairs:
        if os.path.exists(os.path.join(root, dst)):
            raise FileExistsError(dst + " already exists")
    for src, dst in pairs:
        src_path = os.path.join(template, src)
        files = [src_path] if os.path.isfile(src_path) else [
            os.path.join(d, f) for d, _, fs in os.walk(src_path) for f in fs]
        for path in files:
            target = os.path.join(root, os.path.relpath(path, template).replace(PLACEHOLDER, name))
            os.makedirs(os.path.dirname(target), exist_ok=True)
            if path.endswith((".md", ".json")):
                with open(path, encoding="utf-8") as fh:
                    text = fh.read().replace(PLACEHOLDER, name)
                with open(target, "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(text)
            else:
                shutil.copy2(path, target)
    return name


def main(argv):
    if len(argv) != 1:
        print(__doc__)
        return 2
    try:
        create(argv[0])
    except (ValueError, FileExistsError) as exc:
        print("error: %s" % exc)
        return 1
    print("Created plugins/%s, evals/%s and chat/%s.md." % (argv[0], argv[0], argv[0]))
    print("Next: edit them, run python scripts/sync_marketplace.py --add-new, then python scripts/validate.py.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
