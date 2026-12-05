---
description: Think a question through by writing: messy draft, claim tests, tidy passes, plain statement and a thinking receipt
argument-hint: "[session|audit|cadence|recover] <question or path>"
---

Use the semtabula skill for this request: $ARGUMENTS

Pick the mode from the first word.
- `session <question>`: run Mode 1. Create the workspace with `workspace.py init`, have the person fill in `brief.md` and write the messy draft, then freeze it, extract the ledger, test the claims, tidy, run the plain test, and finish with the receipt and `semtabula-reviewer`. Offer `semtabula-interviewer` only if they get stuck. Never write their draft.
- `audit <path>`: run Mode 2 on a finished text (a memo, design doc or essay), with any earlier drafts the person can supply. Report the way the skill says.
- `cadence`: run Mode 3. Ask for the last 4 weeks of sessions, compute weekly minutes, and make the calendar file.
- `recover <path>`: run Mode 4 on a text an agent wrote and the person wants to own.
If no mode is given, run `session` with the rest of the text as the question. If there is no text, ask for the question in one line.
