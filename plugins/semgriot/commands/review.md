---
description: Review or build a gripping story and keep it honest (five jobs of a story, evidence tags, claim ledger, five-test honesty gate, test with a stop rule)
argument-hint: "[file path, pasted text or an idea] [--commercial] [--review]"
---

Use the semgriot skill on this request: $ARGUMENTS

1. If the argument is a file path, read it. If it is text or an idea, work from that. If it is empty, ask for the draft or the brief in one message.
2. Run the method of the skill in full: brief, stop, stay, feel, finish, send, honesty gate, two true hooks, a test with a review date and a stop rule written as a number, and what the source sells if a text was pasted.
3. Run `scripts/beats.py` on the beat sheet, `scripts/claims.py` on the text (with `--commercial` when anything is paid, affiliate, gifted or your own product) and `scripts/arc_shape.py` if you scored the emotion by beat. Report FAIL lines.
4. If `--review` is in the arguments, or the piece is about to be published, run the `semgriot-editor` and `semgriot-honesty` agents in parallel on the final draft and merge their two tables into the report. The agents are read-only; you decide what changes.
5. End with the final report in the order the skill defines, with every field filled in and open questions listed. Do not publish, post or send anything.
