---
description: Review or build an audience plan that uses cognitive biases honestly (evidence, size of the effect for your audience, ethics gate, test with a stop rule)
argument-hint: "[file path or pasted text or an idea] [--audience N impressions per post] [--review]"
---

Apply the semcicero method (the semcicero skill, if it is available) to this request: $ARGUMENTS

1. If the argument is a file path, read it. If it is text or an idea, work from that. If it is empty, ask for the draft or the plan in one message.
2. Run the method of the skill in full: goal and audience, material ledger, at most two biases per piece, the size of the effect for this audience (run `scripts/lift_calc.py` with the rates you have), the ethics gate for each piece, three true versions, the test with a review date and a stop rule written as a number, and what the source sells if a text was pasted.
3. If `--review` is in the arguments, or the piece is about to be published, also run the `semcicero-reviewer` agent on the final draft and include its table of findings. The agent is read-only; you decide what changes.
4. If the plan is in JSON, validate it with `scripts/plan_audit.py` before finishing and report any FAIL.
5. End with the final report in the order the skill defines, with every field filled in and open questions listed. Do not publish, post or send anything.
