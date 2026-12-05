---
description: Decide what to automate with an AI agent and write a one-page charter (action tiers, trifecta check, controls, shadow run, canary tests)
argument-hint: "[what to automate, or a folder with the agent's settings, or an actions.csv, or a charter.md to check]"
allowed-tools: Read, Glob, Grep, Bash(python:*), Write, Edit
---

Use the semtessera skill on this request: $ARGUMENTS

If the argument is empty, ask what the user wants to automate and what the agent could touch (apps, data, people outside). Do not start before you have both.

If the argument is a folder path, run `python "${CLAUDE_PLUGIN_ROOT}/skills/semtessera/scripts/scan_permissions.py" <folder>` and report the findings first; offer the `semtessera-scout` agent for the full inventory.

If the argument is a `.csv` path, run `python "${CLAUDE_PLUGIN_ROOT}/skills/semtessera/scripts/action_matrix.py" <file>` and report the tiers, over-granted controls and trifecta flows.

If the argument is a `.md` path that looks like a charter, run `python "${CLAUDE_PLUGIN_ROOT}/skills/semtessera/scripts/charter_lint.py" <file>`, report the result, then offer the `semtessera-reviewer` agent.

Otherwise follow phases 0 to 8 of the skill and finish with the charter. When it is drafted, run `charter_lint.py` on it and offer `semtessera-reviewer` on a model different from the one that wrote it, and `semtessera-canary` for the injection tests. Anything that deletes, pays, revokes access, rotates a key, switches a routine off or changes a permission stays a draft for the user to approve.
