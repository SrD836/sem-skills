---
description: Audit how exposed a software or subscription business is to AI and write a one-page exposure sheet (scorecard, seat squeeze, lock-in, margin, claims, tripwires)
argument-hint: "[what to audit, a business.json, an essay .txt to check, or a sheet.md to review]"
allowed-tools: Read, Glob, Grep, Bash(python:*), Write, Edit
---

Use the semhall skill on this request: $ARGUMENTS

If the argument is empty, ask what the product does, how it is priced and how many customers and seats there are. Do not start before you have at least the pricing model and one revenue figure.

If the argument is a `.json` path, run `python "${CLAUDE_PLUGIN_ROOT}/skills/semhall/scripts/exposure_score.py" <file> --sensitivity` and report the scorecard first.

If the argument is a `.txt` or `.md` path that is an essay or thread, run `python "${CLAUDE_PLUGIN_ROOT}/skills/semhall/scripts/claims_ledger.py" <file>` and use the claims mode of the skill.

If the argument is a `.md` path that looks like an exposure sheet (it has a Scorecard heading), run `python "${CLAUDE_PLUGIN_ROOT}/skills/semhall/scripts/plan_lint.py" <file>` and report the result, then offer the `semhall-reviewer` agent.

Otherwise follow phases 1 to 9 of the skill, print the whole sheet, run `plan_lint.py` on it, and offer `semhall-reviewer` on a model different from the one that wrote it. This is not investment advice and gives no price target. Anything that changes a price, cancels a contract or contacts a customer stays a draft for the user to approve.
