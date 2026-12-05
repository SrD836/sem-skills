**Verdict.** Triage: 6 tasks: 0 by hand, 3 drive, 1 delegate with gates, 2 delegate. Hours you must hold: 6 + 12 + 10 = 28 of 80 = 35 % (I assumed the hours are for the two-week window, 40 h/week × 2. If they are per week, it is 28 of 40 = 70 %). The 30 % claim is not measured by anything you have. Your own predictions ran 47 % under actual time on the eight agent tasks.

I did the arithmetic by hand from the rules; the scripts did not run. I did not open the reference files, so the study figures below come from memory and need checking against `references/evidence.md`.

**Triage table** (scores are yours; no "my scoring" needed)

| Task | C | V | F | Class | Rule | Why |
|---|---|---|---|---|---|---|
| Price rounding at checkout | 5 | 3 | 3 | DRIVE | 5 | Costly to get wrong, not cheap to check. Write the tests first, and you decide the rounding rule. |
| Admin CSS tweaks | 1 | 1 | 1 | DELEGATE | 3 | Sandboxed, trivial to see. |
| Search indexing rewrite | 3 | 2 | 4 | DRIVE | 4 | You will live with this code for a long time. |
| Analytics SDK | 2 | 2 | 3 | DRIVE | 1 | Someone has to learn it. |
| Weekly finance CSV | 3 | 2 | 2 | DELEGATE_WITH_GATES | 7 | Not sandboxed, so it needs checks. |
| Email template refresh | 2 | 1 | 2 | DELEGATE | 6 | Low cost, cheap to check. |

No task qualifies for BY_HAND under the rules. Six tasks is below the 10 to 20 the ledger asks for, so this covers only part of your work.

**Alarms.** Cleo's session has 8 human messages: 6 approvals (2, 3, 4, 5, 7, 8) and 2 engaged (1, 6). 6 + 2 = 8. The longest run of approvals is 4 (messages 2 to 5), under the threshold of 5, so there is no alarm by that rule. The signal is elsewhere: 75 % of replies were approvals, and the one engaged question was "why does this use floats for money?". The next reply was "ok", then "lgtm". Price rounding is your highest-cost task. Check whether the cart totals code uses floats, and whether that question was actually answered and followed up. Counting approvals does not show whether anyone read what they approved.

**Calibration.** Predicted total 385 min; actual 565 min. Bias = (565 − 385) / 385 = +47 %, so agent tasks ran slower than predicted. Within 25 % of prediction: 4 of 8 tasks (2, 4, 5, 8). Eight tasks is far below 20 per mode, and there is no hand log at all. So this says nothing about whether agents make you faster. It shows your predictions are unreliable.

**Gates and reading plan**

| Task | Deterministic check | Metric you read | Rollback | Owner (proposed) |
|---|---|---|---|---|
| Admin CSS | Existing UI tests and a screenshot diff | Admin page load errors | Revert commit | Dev |
| Finance CSV | Golden file from a fixed week of orders, compared with the database's own SUM query | Row count and revenue total against last week's export | Switch off the scheduled job; keep the manual export | Ben |
| Email templates | Render and send to a test inbox; link check | Bounce rate | Revert template | Cleo |

An agent's own tests, reviews or "it passed" do not count as checks.

Reading plan for last week's 30 PRs: reading all of them at 25 min each is 12.5 h, 31 % of your 40 h/week. A sample is about 5 h:
- All 4 high-risk: 100 min.
- The 600-line low-risk PR: at least 25 min (my estimate; likely more).
- 4 of the 8 medium (50 %): 100 min.
- 3 of the other 17 low (seeded random pick, so it can be repeated): 75 min.

That is about 5 h/week, 12.5 % of capacity. Track how often a reviewed change is reverted; that is your own data. Nobody has studied the right sample rate.

**Drive and by hand**
- **Price rounding (Ana, proposed):** the agent writes failing tests for half-cent cases and discount stacking before any code. You choose the rule. Agents do not edit the tests. Money is stored in integer cents or `Decimal`, not floats. You can explain the change in one minute.
- **Search indexing (Eli, proposed):** small stacked changes, one behaviour each. Read the failing path yourself. Metrics are job duration and index freshness.
- **Analytics SDK (Dev, proposed, the learner):** ask the agent to explain every new call and concept as it adds code. Write one function yourself without the agent. Then explain it to a colleague.
- **Hand floor:** no task is BY_HAND by the rules. My hypothesis, not measured: 4 h/week of agent-free work on core logic, rotated across the team, reviewed in one month.

**Claims**

| Claim | Status | Source and limits |
|---|---|---|
| "About 30 % faster" | Not measured | No hand baseline; 8 agent tasks; unmatched tasks |
| "Microsoft found AI makes people stop thinking" | Partly supported | Microsoft Research and CMU survey of 319 knowledge workers (CHI 2025, from memory). Self-reported confidence and critical thinking, correlation only, not a brain measurement |
| "Ban agents on Fridays" | Not measured | No study I know of tests day of week. A Friday rule is a choice, not a finding |

On the Friday ban: say the study does not show what the ban assumes. A rule you can defend is "no agent-authored change to production late Friday without a named person on call to fix it", because fewer people are around to fix a bad deploy. That is a judgement, not evidence. Replace the ban with the review sample above, applied any day.

**Limits.** I did not see the actual PRs, the code, or Cleo's full session, only the lines you pasted. The 30 % test needs a matched log of about 20 tasks per mode, kept for four to six weeks. The hand floor, owners and the reading sample are proposals for you to decide. Before you rely on this sheet, check it with `semmetis-reviewer` on a different model.
