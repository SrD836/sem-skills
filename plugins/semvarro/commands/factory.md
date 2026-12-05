---
description: Design, audit, curate or measure the knowledge loop of a team of AI agents (skills, domain knowledge, data-access guidance)
argument-hint: "[design|audit|drill|curate|measure] <knowledge-folder> [flags-file]"
---

Use the semvarro skill for this request: $ARGUMENTS

Pick the mode from the first word.
- `design`: ask the framing questions and produce the design from Mode 1 (workflow brief, success test, kinds of knowledge, owners, flag protocol, curator cadence, test plan).
- `audit <folder> [flags-file]`: run `kf_audit.py` and, if a flags file is given, `loop_metrics.py`; report worst first; ask `semvarro-reviewer` for an independent read.
- `drill <folder> <tasks-file>`: have `semvarro-scout` try the tasks against the folder and raise flags; then summarise the three documents to write first.
- `curate <folder> <flags-file>`: run `curator_plan.py --out <queue>`, have `semvarro-curator` write deltas and apply them with `apply_delta.py --out <new-folder>` (never the live folder), then have `semvarro-reviewer` check the result. Show the summary and the pending approvals, and wait for the user to decide whether to attach the new folder.
- `measure <flags-file>`: run `loop_metrics.py` and write the three-arm test plan from Mode 5.
If no mode is given, run `audit`. If no folder is given, ask for it in one line.
