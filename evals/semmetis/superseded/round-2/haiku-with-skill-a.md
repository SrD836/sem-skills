**Verdict.** Triage: 7 tasks: 1 by hand, 2 drive, 2 delegate with gates, 2 delegate. Hours you must hold: 8 + 6 + 9 = 23 of 40 hours over the two weeks = 58 %. If your hour figures are per week, the load is 23 of 20 = 115 %, so check which you meant. Alarm: the approval streak fired (7 in a row). Bias: you predicted too low by 44 %. I computed these by hand; the scripts did not run.

**1. Triage table**

| Task | C | V | F | Class | Rule | Why |
|---|---|---|---|---|---|---|
| Footer copyright and links | 1 | 1 | 1 | DELEGATE | 3 | Sandboxed, low cost, low future contact |
| Stripe webhook retries | 5 | 4 | 4 | BY_HAND | 2 | Costly if wrong, and hard to check without reading the code |
| Queue library migration | 3 | 3 | 4 | DRIVE | 1 | You need to learn this library |
| PDF invoice template | 3 | 2 | 2 | DELEGATE_WITH_GATES | 7 | Not sandboxed, cost is moderate |
| Invoices column in production | 4 | 2 | 3 | DELEGATE_WITH_GATES | 7 | Production data; gates must be strong |
| Auth and session refactor | 4 | 3 | 5 | DRIVE | 4 | You will live with this code for a long time |
| Date utility tests | 2 | 1 | 2 | DELEGATE | 3 | Sandboxed; a run proves it |

**2. Alarms**

Your messages, numbered from the list you gave:

1. "add retry logic…": task (engaged)
2. yes (approval)
3. continue (approval)
4. ok (approval)
5. yes continue (approval)
6. looks good (approval)
7. go on (approval)
8. ok (approval)
9. "wait, why did you change the idempotency key?": question (engaged)
10. yes (approval)
11. do it (approval)
12. lgtm (approval)
13. merge it (go-ahead; I count it as an approval, but it is not on the approval-word list)

Total 13 messages: 11 approvals + 2 engaged = 13. The longest run is 7 (messages 2 to 8), which passes the threshold of 5. This is a choice of this skill, not a finding from the essay. The one real question came after those seven approvals, and it was about the idempotency key, the part of the webhook that prevents double charges. Counting approvals does not show whether you read the changes, but that question suggests you did not in that stretch.

**3. Calibration**

- Predicted: 30 + 60 + 20 + 90 + 15 + 45 = 260 min.
- Actual: 45 + 55 + 40 + 150 + 15 + 70 = 375 min.
- Bias: (375 − 260) / 260 = +44 %. You were slower than predicted.
- Within 25 %: 2 of 6 (the 60/55 and 15/15 tasks).
- Sample warning: 6 tasks is far below 20 per mode. This is too few to say anything about speed. Five of six tasks were underestimated, which matches the pattern in the METR trial, but that is a different study.

**4. Gates and reading plan**

| Task | Deterministic check | Metric you read | Rollback | Owner |
|---|---|---|---|---|
| Footer | Page renders; links return 200 (script) | None needed | Revert commit | You |
| Date tests | Tests pass on dates you choose yourself | None | Delete tests | You |
| PDF template | Diff 10 old vs new invoices: text and totals match; recalculated totals | Render time | Previous template file | You |
| Invoices column | Migration runs on a prod snapshot; old queries still pass | Error rate on invoice queries after deploy | Rollback migration script, written and tested before deploy | You |

Tests written by the agent, and the agent saying "it passed", are not checks by themselves. Use tests you wrote, or outputs you recalculated.

Reading plan for the 14 PRs at about 20 minutes per careful read (my estimate; large or medium PRs may take longer): read the 2 high-risk ones, the 4 medium ones, the 520-line one, and a sample of 2 of the other low ones. That is 9 reads, about 180 minutes, about 3 hours a week. Reading all 14 would be about 4.7 hours.

**5. Drive and by hand**

- **Stripe webhook (BY_HAND, 8 h):** you write the retry and idempotency logic yourself. Afterwards, be able to explain the key you chose and why. The check is a replay of duplicate events in Stripe test mode.
- **Queue migration (DRIVE, 6 h):** you write the first job in the new library yourself. Then ask the agent to explain each call you do not understand, and only then accept its changes to the other jobs.
- **Auth refactor (DRIVE, 9 h):** split it into three or more small changes. Approve one change at a time and reply with the reason you accept it, not "ok".
- **Hand floor:** I suggest 4 hours a week with no agent, on the webhook or auth code. This is my hypothesis, not a measured dose. Review it at the end of December.

**6. Claims**

- "An MIT study proved ChatGPT damages the brain": **not supported**. The study I recall is a 2025 preprint from the MIT Media Lab, with about 54 participants, EEG during essay writing, and a few months of sessions. Its authors described it as small, not peer-reviewed at the time, and not showing permanent harm. Check the paper before quoting it.
- "Developers are slower with AI than they believe": **supported in a narrow setting** by METR (16 developers, 246 tasks, early 2025 tools). Not a guide to your work.
- Your own data: the six-task calibration and the 13-message session above. Both are small.

**7. Limits**

I did not open the reference files in the skill. The MIT figures come from my memory and need checking. I computed the numbers by hand. I cannot see your PRs, your code or your Stripe setup. Anthropic makes Claude, and the essay's author works at an AI lab, so weigh their framing accordingly.

**Your questions**

- **Are you surrendering your judgement?** In part. Seven approvals in a row, followed by merges, is the pattern the essay warns about. The question about the idempotency key shows you still check, but late.
- **Is your friend right?** Partly. The concern is reasonable, but the study does not prove that stopping agents is needed, and the evidence does not say you must give them up. The useful change is how you use them, not whether.

**Next week**

- **Monday:** footer (agent, 1 h) and date tests (agent, 2 h), each checked with the gates above.
- **Tuesday–Wednesday:** Stripe webhook by hand (8 h). No agent writes the core logic.
- **Thursday:** queue migration in drive mode (about 3 h of your 6 h).
- **Friday:** PDF template with gates (5 h, split across the week). Invoices column (3 h) only after you have read the migration yourself.
- **Every session:** no approval-only messages. Reply with the reason for each approval, and read the 9 PRs on the plan.
- **End of week:** log predicted and actual minutes for each task, and count your approval streaks again.
