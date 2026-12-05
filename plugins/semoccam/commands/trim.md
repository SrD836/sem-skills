---
description: Audit an AI agent's instructions, tools, skills and session habits and write a context diet sheet (keep, cut, move, test)
argument-hint: "[a folder with the agent's files, or a tools.json, or a sheet.md to check, or a claim to judge]"
allowed-tools: Read, Glob, Grep, Bash(python:*), Write, Edit
---
Use the semoccam skill on this request: $ARGUMENTS
If the argument is empty, ask which model the agent runs on and which it moves to, where its instruction files live, the window size and ten real tasks from the last month. Do not start before you have the model and the files.
If the argument is a folder path, run `python "${CLAUDE_PLUGIN_ROOT}/skills/semoccam/scripts/ctx_audit.py" <folder>` and report the layers and conflicts first; offer the `semoccam-auditor` agent for the full first pass.
If the argument is a `.json` path that holds tool definitions, run `python "${CLAUDE_PLUGIN_ROOT}/skills/semoccam/scripts/tool_lint.py" <file>` and report the result.
If the argument is a `.md` path that looks like a diet sheet, run `python "${CLAUDE_PLUGIN_ROOT}/skills/semoccam/scripts/sheet_lint.py" <file>` and report the result, then offer the `semoccam-reviewer` agent.
Otherwise follow phases 0 to 6 of the skill and finish with the sheet. When the sheet is drafted, run `sheet_lint.py` on it and offer `semoccam-reviewer` on a model different from the one that wrote it. Anything that deletes a file, rewrites a shared config or changes a hook stays a draft for the user to approve.
