Scripts did not run (`triage.py`, `rubber_stamp.py`, `calibration.py`, `gate_check.py`). I did the arithmetic by hand with the skill's rules. The sheet has not been checked by `semmetis-reviewer`.

## 1. Verdict
**Triage: 7 tasks: 1 by hand, 2 drive, 2 delegate with gates, 2 delegate. Hours you must hold: 23 of 40 = 57.5 %.**
- I read "20 hours a week" over the two weeks, so capacity is 40 hours. If your Hours column is per week, it is 23 of 20 = 115 % and the plan is overloaded.
- **Alarm:** your last session has a run of 7 approvals, and it was on the Stripe task (C=5).
- **Bias:** you run 44 % slower than you predict.
- Your 34 task-hours × 1.44 = about 49 hours (my estimate), against 40 available. Cut scope before you start.

## 2. Triage table
| Task | C | V | F | Class | Rule | Why |
|---|---|---|---|---|---|---|
| Footer | 1 | 1 | 1 | DELEGATE | 3 | Sandboxed, cheap to check |
| Stripe webhook retries | 5 | 4 | 4 | BY_HAND | 2 | Costly and hard to verify |
| Queue library migration | 3 | 3 | 4 | DRIVE | 1 | You are learning it |
| PDF template | 3 | 2 | 2 | GATES | 7 | None of rules 1–6 fire |
| Prod column | 4 | 2 | 3 | GATES | 7 | Cheap to check, but the production step stays yours |
| Auth refactor | 4 | 3 | 5 | DRIVE | 4 | You will touch it constantly |
| Date tests | 2 | 1 | 2 | DELEGATE | 3 | Sandboxed |

These are your scores. The classes are the essay's rule of thumb made explicit, and nobody has tested them. Revise them on 2027-01-04.

## 3. Alarms
- **Counts:** you sent 13 messages, and 10 were approvals ("merge it" is a merge order, so I did not count it).
- **Longest run:** 7, from message 2 ("yes") to message 8 ("ok"). The first message was a task, not an approval.
- **Second run:** "yes, do it, lgtm, merge it" is a run of 3 followed by a merge order, and it ended in a merge.
- **Threshold:** 5 is a choice of this skill, not a finding.
- **What worked:** at message 9 you asked why the idempotency key changed. That is the kind of question that catches a real problem.
- **What I can't tell:** counting approvals does not show whether you read what you approved.
- **Exit:** don't let an agent merge payment code. Either the agent gets a check you trust, or you decide the code yourself.
- **Two more rules (mine):**
  - More than 2 new agent sessions to fix what the last one broke means you read the failing path yourself.
  - If you can't explain a diff in a minute, it goes back to Drive.

## 4. Calibration
- **Sums:** predicted 260 min, actual 375 min. Bias = (375 − 260) / 260 = **+44 % slower**.
- **Within 25 %:** 2 of 6 (60 vs 55, and 15 vs 15). The others were off by +50 %, +100 %, +67 % and +56 %. You underestimate and never overestimate.
- **Sample:** 6 tasks is far below 20, so it says nothing firm about speed. As a provisional rule, multiply your estimates by about 1.4 and keep logging.

## 5. Gates
| Task | Deterministic check | Metric you read | Rollback | Owner |
|---|---|---|---|---|
| Footer | Link checker run, plus a look at the page | Zero broken links | Revert commit | You |
| Date tests | The expected values come from you (leap day, month end, DST, year change). Run the tests against deliberately broken code to prove they fail. | Number of broken variants caught | Delete test file | You |
| PDF template | Render 5 real past invoices before and after, then diff the extracted text (totals, tax, dates) | Text diff is empty except the intended changes | Revert template file | You |
| Prod column | Run the migration up and down on a restored copy of the production backup | Row counts before and after; migration time. Add the column nullable. | Down migration, plus a restore you have tried once | You |

The agent drafts the production migration. You run it yourself after reading it.

## 6. Drive and by hand
**By hand: Stripe retries (8h).**
- You write the retry and idempotency logic yourself.
- The agent may explain Stripe docs, propose failure scenarios and write tests from cases you list.
- Check: replay the same event twice in Stripe test mode, and check one charge and one invoice update result.
- You can explain: why each idempotency key exists. Owner: you.

**Drive: queue migration (6h).**
- You write the first job. The agent explains and you ask concept questions.
- Anthropic's study: 52 developers learning a new Python library scored 15.4 % lower on a quiz with AI. Time was not significantly different. It is small and short-term.
- You can explain: retries, failure and what happens on a crash.

**Drive: auth refactor (9h).**
- Step 1, delegated with gates: the agent writes characterization tests of current behaviour, and you verify them against the old code.
- Then small steps, with one diff you can explain in a minute each time.

**Hand floor: 4 h/week with no agent.** Stripe covers it. Add one debug of a failing path without an agent each week. This is your hypothesis, because nobody has measured the dose. Review it on 2027-01-04.

**Overload fallback:** defer the queue migration (it costs you the learning for now), split the auth refactor, or take another gated task. No saving is promised.

**Reviewing PRs.** Reading all 14 would take 14 × 20 = 280 min, about 4.7 h/week. A cheaper rule (my choice, untested):
- Read all 2 high and all 4 medium.
- Read the 520-line one, or ask for it to be split.
- Pick 2 of the other 7 low ones with a seed.
- That is 9 reads, or 3 hours. Track how often you revert.

## 7. Claims
| Claim | Verdict | Source, size, limit |
|---|---|---|
| "MIT proved ChatGPT damages your brain" | Not supported | Kosmyna et al.: 54 people in 3 groups of 18 doing essay writing, only 18 in session 4, EEG, preprint, and criticised by Stankovic et al. Weaker connectivity is not damage, and nothing in it concerns coding. |
| Agents make you worse | Partly supported | Anthropic (above). Short, small, one library. |
| Agents are faster | Not settled | METR: 16 developers, 246 tasks, early-2025 tools, 19 % slower, though they believed 20 % faster. It says nothing about newer agents. Your own log shows you are slower than you predict. |
| Over-trusting AI | Partly supported | Microsoft/CMU: 319 workers, self-reported. Wharton: 1,372 people on puzzles, accuracy 15 points lower when the AI was wrong. |

"Stop completely" doesn't follow from any of this. "Don't accept blindly" does.

## 8. Limits
- I couldn't see your code or the session text itself. I used your counts and scores.
- Whether your Hours are per week or per fortnight changes the load a lot.
- Anthropic made Claude and ran the skill-formation study. Kunal, the essay's author, works at an AI lab.
- No study measures the right approval threshold or the right amount of hand work.
- **Am I surrendering judgement?** Partly. The 7-approval run on payment code is surrender, but the idempotency question shows you can still push back when you are paying attention. The fix is a rule about where you pay attention.

**Next week:**
1. Mon: delegate the footer and date tests, and do the Stripe design by hand.
2. Add a "review before merge" gate for anything touching payments, and don't let "merge it" follow a streak.
3. Log predicted against actual minutes for every task.
