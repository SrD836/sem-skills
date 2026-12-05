---
description: Audit what you have to keep up and write a one-page maintenance sheet (maintain, let rot, doses, slack, reviews)
argument-hint: "[what to audit, or a folder path, or an inventory.csv, or a sheet.md to check]"
allowed-tools: Read, Glob, Grep, Bash(python:*), Write, Edit
---

Use the sembosun skill on this request: $ARGUMENTS

If the argument is empty, ask what the user looks after (a project, a business, a routine, a set of agents) and how many hours per week they have for upkeep. Do not start before you have both.

If the argument is a folder path, run `python "${CLAUDE_PLUGIN_ROOT}/skills/sembosun/scripts/scan_decay.py" <folder>` and report the findings first; offer the `sembosun-auditor` agent for the full inventory.

If the argument is a `.csv` path, run `python "${CLAUDE_PLUGIN_ROOT}/skills/sembosun/scripts/decay_audit.py" <file>` and report the three lists with the hard flags.

If the argument is a `.md` path that looks like a maintenance sheet, run `python "${CLAUDE_PLUGIN_ROOT}/skills/sembosun/scripts/plan_lint.py" <file>` and report the result, then offer the `sembosun-reviewer` agent.

Otherwise follow phases 0 to 7 of the skill and finish with the maintenance sheet. When the sheet is drafted, run `plan_lint.py` on it and offer `sembosun-reviewer` on a model different from the one that wrote it. Anything that deletes, pays, rotates a key or switches a job off stays a draft for the user to approve.
