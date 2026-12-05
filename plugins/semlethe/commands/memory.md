---
description: Audit, clean, design or test the memory of an AI agent (notes folder, MEMORY.md, wiki)
argument-hint: "[audit|dream|design|test] <memory-folder> [transcripts-folder]"
---

Use the semlethe skill for this request: $ARGUMENTS

Pick the mode from the first word.
- `audit <folder> [transcripts]`: run `memaudit.py` and, if transcripts are given, `check_evidence.py`; report worst first; ask the `semlethe-reviewer` subagent for an independent read.
- `dream <folder> <transcripts>`: run `dream_plan.py --emit <new-folder>` (the input is never modified), have `semlethe-dreamer` work through `DREAM-TODO.md`, then have `semlethe-reviewer` check the result. Show the summary and wait for the user to decide whether to attach the new store.
- `design`: ask the framing questions and produce the design from Mode 1.
- `test`: write the with-and-without-memory test plan from Mode 4.
If no mode is given, run `audit`. If no folder is given, ask for it in one line.
