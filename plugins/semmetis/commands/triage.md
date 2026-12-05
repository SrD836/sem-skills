---
description: Triage the work you are about to hand to AI agents and write a delegation sheet (delegate, gates, drive, by hand)
argument-hint: "[tasks to triage, or a backlog/plan file, or a session log, or a sheet.md to check]"
allowed-tools: Read, Glob, Grep, Bash(python:*), Write, Edit
---

Use the semmetis skill on this request: $ARGUMENTS

If the argument is empty, ask what work is about to be handed to agents and how many hours per week the person has to read, steer or do things by hand. Do not start before you have both.

If the argument is a `.csv` path with the columns of `references/worksheets.md` section 1, run `python "${CLAUDE_PLUGIN_ROOT}/skills/semmetis/scripts/triage.py" <file> --capacity <hours>` and report the classes first.

If the argument is a session file (`.jsonl` or a text transcript), run `python "${CLAUDE_PLUGIN_ROOT}/skills/semmetis/scripts/rubber_stamp.py" <file>` and report the longest run of approvals first; then offer the triage.

If the argument is a `.md` path that looks like a delegation sheet, run `python "${CLAUDE_PLUGIN_ROOT}/skills/semmetis/scripts/gate_check.py" <file>` and report the result, then offer the `semmetis-reviewer` agent.

If the argument is a folder, a backlog or a plan file, offer the `semmetis-triager` agent to build the ledger.

Otherwise follow phases 0 to 8 of the skill and finish with the delegation sheet. When the sheet is drafted, run `gate_check.py` on it and offer `semmetis-reviewer` on a model different from the one that wrote it. Anything that deletes, pays, merges to production, rotates a key or switches a job off stays a draft for the user to approve.
