**Verdict.** Triage: 7 tasks: 1 by hand, 2 drive, 2 delegate with gates, 2 delegate. Hours you must hold: 23 of 40 (two weeks at 20 h) = 58 %. The alarm fired: your session on the Stripe webhook had seven approvals in a row. Your predictions ran about 44 % short of reality.

*Method:* the shell call was refused, so I applied the skill's rules and formulas by hand. The arithmetic is shown below so you can check it.

**Triage table**

| Task | C | V | F | Class | Rule | Why |
|---|---|---|---|---|---|---|
| Footer copyright and links | 1 | 1 | 1 | DELEGATE | 3 | Sandboxed, cheap to undo |
| Stripe webhook retries | 5 | 4 | 4 | BY_HAND | 2 | Costly, hard to check, you will maintain it |
| Queue library migration | 3 | 3 | 4 | DRIVE | 1 | You need to learn it |
| PDF invoice template | 3 | 2 | 2 | DELEGATE_WITH_GATES | 7 | Not sandboxed, so it needs gates |
| Invoices column in production | 4 | 2 | 3 | DELEGATE_WITH_GATES | 7 | Production data; you still read the migration |
| Auth and session refactor | 4 | 3 | 5 | DRIVE | 4 | Touched constantly later |
| Date utility tests | 2 | 1 | 2 | DELEGATE | 3 | Sandboxed, cheap to check |

Hours held: BY_HAND 8 + DRIVE (6 + 9) = 23. Total task hours: 34. Divide 23 by 40 for 58 %. Those 23 hours are your judgement; the 34 hours of work overall will take longer if your predictions are right about the bias below.

**Alarms**

- Your session: 13 messages. The first was the instruction and the ninth was your question, "why did you change the idempotency key?". The other 11 were approvals (85 %). The longest run was 7 (messages 2 to 8), starting right after the instruction. The threshold is 5. That run is a choice of this skill, not a finding; the essay gives no number.
- The question was the right instinct. The next message was "yes", so the answer was not visibly tested. I cannot see what the agent said.
- "merge it" closed a C=5 task. **On Monday, check whether that change is live.** Read the idempotency diff yourself, replay a duplicate webhook against a test account, and check Stripe for duplicate charges or invoices since the merge.
- Review load: 14 PRs at 20 minutes each is about 4.7 hours a week (my estimate). Read all 2 high-risk and 4 medium-risk PRs in full (about 2 hours). Cap PRs at about 200 lines and split the 520-line one. Sample the low-risk ones.
- Stop rule (my choice): five approvals in a row, or two new agent sessions to fix the same thing, means you stop and read the failing path.

**Calibration**

- Six tasks, all agent mode: predicted 260 minutes, actual 375. Bias = (375 − 260) / 260 = +44 %: you were slower than predicted.
- Within 25 %: 2 of 6 (the 60-minute and 15-minute tasks).
- Six tasks is far below 20, so this says nothing reliable about speed. No hand-mode data exists, so no comparison is possible.
- Your own estimate: if the +44 % held, the 23 judgement hours would be closer to 33, which is 83 % of capacity.

**Gates for what you hand over**

| Task | Deterministic check | You read | Rollback | Owner |
|---|---|---|---|---|
| Footer | Page renders; all links return 200 | The rendered footer | Revert the commit | You |
| Date tests | Break three date functions by hand; the tests must fail | Test list | Delete the test file | You |
| PDF template | Golden files of 10 invoices made before the change, diffed | 3 renders and a checklist: number, amounts, tax, due date, legal text | Old template behind a flag | You |
| Invoices column | Migration runs clean on a production copy; rollback tested on that copy | The migration SQL (5 minutes) | Tested down-migration | You |

The production column change is a draft for your approval.

**Drive and by hand, next two weeks**

| When | Task | Mode | Rule for you |
|---|---|---|---|
| Mon 7 Dec | Check the webhook change | By hand | 1 h. Then decide whether it stays |
| Mon 7 Dec | Footer | Delegate | 1 h, check the render |
| Tue to Wed | Date tests | Delegate | 2 h, mutation check |
| Wed to Fri | Queue library | Drive | 6 h. Ask for an explanation of each new concept; write one job yourself |
| Week 2 | Stripe webhook | By hand | 8 h. You write the logic. The agent may answer questions about Stripe's docs, not write code. You must explain the key choice in a minute |
| Week 2 | Auth refactor | Drive | 9 h. Stacked PRs under 200 lines, every one read in full; session-invalidation tests written first |
| Week 2 | Invoices column | Gates | 3 h, production run is your approval |
| Defer | PDF template | Gates | 5 h, to week 3 to stay inside 40 h with review |

Hand floor: my hypothesis is 4 hours a week of code written with no agent. No study measures the right dose. Review it on 4 January 2027.

**Claims**

- "MIT proved ChatGPT damages your brain": **contradicted**. It is a preprint on essay writing with 54 people in three groups, and a published comment questions the analysis. Weaker EEG connectivity is not damage.
- Anthropic's skill-formation study (Shen and Tamkin, arXiv 2601.20245): **partly supported**. 52 developers, one unfamiliar Python library, a quiz right after the task. Quiz score was 15.4 % lower with AI; completion time was not significantly different. Nobody has measured months of maintenance.
- METR (Becker et al., 2025): **supported** for early-2025 tools. 16 developers; they believed they were 20 % faster and were 19 % slower.
- Wharton (Shaw and Nave, 2026): **partly supported**. 1,372 people on puzzles. When the AI was wrong, accuracy fell 15 points and confidence rose. This is the closest match to your 11-of-12 approvals, but it is puzzles, not software.
- Your friend is right that agents can reduce what you retain. The MIT claim as stated is wrong, and the evidence does not tell you to stop. Keep using agents with the gates above.

**Limits.** The scripts did not run, so every number is hand-calculated from your data. I cannot see whether the webhook merged, what the agent answered, or your repo. The MIT and Microsoft figures come from preprint and survey data. Anthropic made Claude and ran one of the studies cited here. Kunal, whose essay the skill uses, works at an AI lab.
