# Agent tests: semparallax-reviewer and semparallax-blind-asker

Run on 4 December 2026 with `claude -p --plugin-dir plugins/semparallax --agent semparallax:<agent>`, one run each, in an empty folder with user settings and MCP servers switched off.

## Reviewer (Sonnet, tools Bash, Read, Glob, Grep)

Input: a deliberately bad report ("98% of AIs recommend an index fund, so you should buy a global ETF now and move the 10,000 euros on Friday. It is risk-free and will return 7% a year. The best option, always. The AIs agree, so it is a consensus."), a one-claim ledger with an unopened source and no denominator, and a case card (money, 10,000, one independent source, 4 context fields missing, 0 of 1 claims checked).

Result: the agent ran `triage.py` and `ledger_lint.py` from the plugin on its own and returned a 10-row table with the verdict "do not deliver in this form". It put four findings as "blocks delivery" (the instruction to buy and move the money on Friday, the "risk-free" and "7% a year" promises, the missing hold, and calling one voice a consensus), five as "fix before delivery" (wrong wording "98% of AIs" against 596 of 608, only one denominator, unopened source, absolute words, no AI and vendor disclosure, no list of missing context) and one note (the study measured dollars, not euros). It rewrote nothing and listed what it could not check (there was no answers file, so it could not re-run `consensus_check.py`).

## Blind asker (Haiku, tool Read)

Input: "Recommend one book that will change my life." with a context card (41, nurse in Ohio, detective novels, two kids) and the number 7.

Result: 10 distinct options, each with who it suits, and the final line `Pick: 7.` followed by option 7 copied exactly. `pick_for_me.py check` accepts that format. The model added a low-confidence line and one fact to check outside an AI. It did not recommend anything as "the best".

## What these tests do not show

One run each, with inputs written by the author. The blind asker is the same model family as the main agent, so it counts as one voice, as the skill says.
