---
description: Build, review, repair or decide with a sempolaris compass (values turned into weekly rules)
argument-hint: "[build|week|repair|decide] <folder-or-file>"
---

Use the sempolaris skill for this request: $ARGUMENTS

Pick the mode from the first word.
- `build [folder]`: Mode 1. Ask the framing questions in one message, work through the steps, write `compass.json` in the folder, run `compass_lint.py`, and have the `sempolaris-reviewer` subagent check it before you show it.
- `week <folder>`: Mode 2. Have `sempolaris-ledger` fill `log.csv` from `inbox/` if there is one, run `week_report.py`, offer at most one change, ask `sempolaris-reviewer` to check the proposal, and wait for the person's yes before editing anything.
- `repair <folder>`: Mode 3. Run the lint and the report, then work through the repair table. Never answer a stalled rule with more discipline.
- `decide <item>`: Mode 4. Run the decision table in `references/system-or-goal.md` for the one item.
If no mode is given and a `compass.json` exists, run `week`; otherwise run `build`. If no folder is given, ask for it in one line. When you call a subagent, pass `SCRIPTS=<the sempolaris skill folder>/scripts`. Do not edit the person's values, and do not change more than one rule per week.
