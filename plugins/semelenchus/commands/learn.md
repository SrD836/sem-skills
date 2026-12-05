---
description: Plan or run the learning of a skill by being corrected: diagnose, pick a judge, test cold, schedule returns, keep a ledger
argument-hint: "[the skill and the date you need it, a pasted thread to check, or a path to a ledger.csv]"
allowed-tools: Read, Glob, Grep, Bash(python:*), Write, Edit
---

Use the semelenchus skill on this request: $ARGUMENTS

If the argument is empty, ask what the user wants to learn, the date they need it and how many hours a week are really free. Do not start the plan before you have those three.

If the argument is a path to a `.csv` ledger, run `python "${CLAUDE_PLUGIN_ROOT}/skills/semelenchus/scripts/ledger.py" stats --file <path>` and `calibrate.py <path>` from the same folder and report the numbers first, then offer the weekly review.

If the argument is a pasted thread, a course page or a routine, use Mode 2 of the skill: list the claims, say what the evidence file supports, say what the author sells, and offer a plan from the parts that hold.

Otherwise follow Mode 1. Hand every test to the `semelenchus-examiner` agent, with only the goal, the core list and the date, never the lesson text. When the learning sheet is drafted, offer to run the `semelenchus-reviewer` agent on it. Anything that sends, pays, enrols or deletes stays a suggestion.
