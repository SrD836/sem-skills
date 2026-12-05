---
description: Check whether advice from an AI (or advice several AIs agree on) can carry the decision (agreement counted over both denominators, missing context, stakes, second-position prompts, claims opened at source, hold)
argument-hint: "[the question and the AI answer, or a file path] [--domain money|study|career|place|health|legal|purchase] [--answers file] [--review]"
---

Apply the semparallax method (the semparallax skill, if it is available) to this request: $ARGUMENTS

1. If the argument is a file path, read it. If it is text, work from that. If it is empty, ask in one message for the question as it was asked and the answer received.
2. Run the phases of the skill in full: case card, the context gap (`scripts/context_card.py`), the agreement over both denominators and by independent family (`scripts/consensus_check.py`, if there is an answers file or the person can collect 10 answers), triage (`scripts/triage.py`), the second-position prompts (say who you are, and ten options with a number drawn by `scripts/pick_for_me.py`), the claims ledger opened at source, and a decision rule with a date and a number.
3. If the stakes are high, finish with a hold unless every claim in the ledger is opened at its source. Never recommend a product, a ticker, a treatment or a contract, and never forecast a return.
4. If `--review` is in the arguments, or a hold is set, run the `semparallax-reviewer` agent on the final report and show its table. The agent is read-only; you decide what changes. If a blind second opinion is useful and the person agrees, run `semparallax-blind-asker` with only the bare question and the context card.
5. Run `scripts/ledger_lint.py` on the ledger and the report and fix every FAIL.
6. End with the report in the order the skill defines, with every field filled in and the open questions listed. Say that you are an AI from a vendor whose models may be among those compared.
