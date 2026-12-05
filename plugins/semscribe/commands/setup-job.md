---
description: Set up one repeated job for an AI agent (brief, memory, skill) and test it with noise-aware scoring
argument-hint: "[the job, or a path to a memory folder or results.csv to check]"
allowed-tools: Read, Glob, Grep, Bash(python:*), Write, Edit
---

Use the semscribe skill on this request: $ARGUMENTS

If the argument is empty, ask what job the user repeats with an agent and how many past runs exist. Do not start before you have one job.

If the argument is a folder path, run `python "${CLAUDE_PLUGIN_ROOT}/skills/semscribe/scripts/audit_memory.py" <folder>` and report the findings first.

If the argument is a `.csv` path with columns `case,version,run,pass`, run `python "${CLAUDE_PLUGIN_ROOT}/skills/semscribe/scripts/score.py" <file>` and report the decision with its counts.

Otherwise follow phases 0 to 5 of the skill and finish with the setup sheet. When the setup sheet is drafted, offer to run the `semscribe-reviewer` agent on it, and for any test, run the grading with the `semscribe-judge` agent on a model different from the one that did the work. Anything that sends, pays or deletes stays a draft.
