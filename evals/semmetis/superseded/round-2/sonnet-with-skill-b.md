## 1. Verdict

**Triage: 6 tasks: 0 by hand, 3 drive, 1 delegate with gates, 2 delegate. Hours you must hold: 6 + 12 + 10 = 28 of 80 hours = 35 %.**

- Capacity is 40 hours a week × 2 weeks = 80. I assume the hours column is human time for each task, review included.
- Adding the reading plan in part 5 (10 hours over two weeks) brings the load to 38 of 80 = 47.5 %.
- Your calibration log shows you underestimate agent tasks by 47 % (part 4). Cleo's session has no alarm by the count, but part 3 explains why I would still look at it.
- I did not run the scripts. I did all the arithmetic by hand. I also could not read the evidence files (permission denied), so the Microsoft figures come from memory.

## 2. Triage table

The scores are yours. The class comes from the rules in order.

| Task | C/V/F | Class | Rule | Why |
|---|---|---|---|---|
| Price rounding | 5/3/3 | DRIVE | 5 | Costly and hard to check. V is 3, not 4, so rule 2 (by hand) does not apply. |
| Admin CSS | 1/1/1 | DELEGATE | 3 | Sandboxed, low cost. |
| Search indexing | 3/2/4 | DRIVE | 4 | People will touch it often (F = 4). |
| Analytics SDK | 2/2/3 | DRIVE | 1 | You are learning it. |
| Finance CSV | 3/2/2 | DELEGATE_WITH_GATES | 7 | Finance relies on it, so C is 3. |
| Email template | 2/1/2 | DELEGATE | 6 | Cheap to check, rarely touched. |

These classes are a hypothesis, not a tested rule. Revise them on a date.

## 3. Alarms

Cleo's session has 8 messages: 6 approvals and 2 engaged.
- **Engaged:** #1 (the task) and #6 ("why floats for money?").
- **Approvals:** #2 yes, #3 ok, #4 continue, #5 yes, #7 ok, #8 lgtm.
- **Longest run:** 4 (messages 2–5), against the threshold of 5. The threshold is this skill's choice, not a finding.

**No alarm.** Two things still matter:
- 75 % of the messages were approvals, and the session ended on "ok, lgtm" after the answer to the float question.
- That question matters for you. A cart-totals refactor that uses floats for money may be connected to your rounding bug. Check this before anyone merges it. Treat money code as DRIVE.

Counting approvals cannot show whether Cleo read what she approved.

## 4. Calibration

- **Sums:** predicted 385 minutes, actual 565.
- **Bias:** (565 − 385) / 385 = **+46.8 %**, so you are slower than you predict.
- **Within 25 %:** 4 of 8 tasks (50/45, 60/60, 20/25 at exactly 25 %, and 35/35).
- **Sample:** 8 tasks is below the 20 per mode needed to say anything about speed.
- **The 30 % claim:** this log says nothing about it. You have no baseline without agents, and tasks done by agent and by hand are not matched anyway.

## 5. Gates and reading plan

Tests, reviews or "it passed" reports from the agent that wrote the change are not checks. Use tests it cannot edit, a second model with different instructions, a validator, or a human read. Owners below are my proposals. Please confirm them.

| Task | Deterministic check | Metric you read | Rollback | Owner |
|---|---|---|---|---|
| CSV exports | Last month's manual export as a golden file, plus row count and sum diff | Total reconciled against the finance ledger | Switch off the cron job and revert | Dev |
| Email template | Render snapshots, link checker, test inbox | Bounce and complaint rate in your email provider | Revert the template version | Eli |
| Admin CSS | Visual-regression screenshots and a build | Console and admin error rate | Revert the commit | Ana |

**Reading the 30 PRs.**
- Careful reading of all of them is 30 × 25 = 750 min = 12.5 hours a week. That is too much.
- My plan reads 12: all 4 high-risk, the 600-line one (it needs a "medium" or higher label, or a split), 4 of the 8 medium, and 3 of the other 17 low.
- The sample is drawn with `review_sample.py` using a written seed such as `2026-49`.
- 12 × 25 = 300 min = **5 hours a week**, about 1 hour per person if you rotate the readers. That is my choice, not a measured dose.
- Track the revert rate afterwards.

## 6. Drive and by hand

- **Rounding (Cleo drives, Ben reads):** a person writes the test cases first, with finance's examples. A person writes the core function using integer cents or Decimal. The agent proposes and explains. Afterwards Cleo must be able to say why the old code was wrong.
- **Search indexing (Dev):** replay real queries against the old and new index and compare the results. Dev explains each new flag. Small, stacked changes.
- **Analytics SDK (Eli):** Eli types the integration. Ask the agent for explanations and concept questions, not only code. Afterwards Eli explains the SDK's event model to the team.
- **By hand:** nothing is forced by the rules. Set a **hand floor of 5 hours a week in total (1 per person), rotating, on core-path work such as reading a failing path or writing money logic.** This is your hypothesis, and nobody has measured the dose. Review it on 4 January and 4 March.

## 7. Claims

| Claim | Status | Source, size, limit |
|---|---|---|
| "About 30 % faster" | **Not supported by what you showed me** | No baseline, no measurement method, no source. |
| Self-assessed speed is reliable | **Contradicted** | METR: 16 developers, 246 tasks, early-2025 tools. They predicted 24 % faster, believed 20 % faster, and were 19 % slower. Experienced developers on their own repositories, so it may not carry over to your team or to today's tools. |
| "Microsoft found AI makes people stop thinking" | **Partly supported** | From memory, unchecked: a survey of about 319 knowledge workers (about 936 examples), self-reported and correlational. Higher trust in AI went with less reported critical-thinking effort. It did not measure skill loss, it was not coding-specific, and it did not test bans. |
| Ban agents on Fridays | **Not measured** | No study tests it. |

**How to test 30 %.**
1. Define what "faster" means (time per task, or throughput) before you start.
2. For eligible tasks, flip a coin for agent or by hand.
3. Log the predicted time, and the time to done including review and rework.
4. Log reverts and bugs found within 30 days.
5. Plan for at least 20 tasks per arm, so about 6 weeks.

**Friday ban.** I would not ban agents. A ban also covers sandboxed CSS, where nothing is lost. The aim is to keep practising judgement, and the hand floor does that in a targeted way. If Friday mornings suit the schedule, they can be the hand-floor slot, as a choice, not on the strength of that claim.

## 8. Limits

- I did not run the scripts or `gate_check`. Please have `semmetis-reviewer` check this sheet on a different model.
- I could not read the evidence files, so the Microsoft figures are unchecked.
- I assumed the hours are human time and that the 30 PRs fit the 5-hour reading plan.
- Do not merge anything to production on the strength of this sheet. It is a draft for you to approve.
