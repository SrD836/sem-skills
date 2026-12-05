## 1. Verdict

**Triage: 6 tasks: 0 by hand, 3 drive, 1 delegate with gates, 2 delegate. Hours you must hold: 28 of 80 = 35 %.**

- The 80 is 40 h/week over the two weeks. If your 40 h covers the whole period, it is 28/40 = 70 %.
- Alarm: Cleo's session does not trip the approval alarm. Your time estimates for agent tasks run 47 % too low.
- I did the arithmetic by hand and did not run the scripts. The classes are the essay's rule of thumb, untested. Treat them as a hypothesis to revise on a date.

## 2. Triage table

| Task | C/V/F | Class | Rule | Why |
|---|---|---|---|---|
| Price rounding | 5/3/3 | DRIVE | 5 | Costly and not quick to check. |
| Admin CSS | 1/1/1 | DELEGATE | 3 | Sandboxed, throw-away. |
| Search indexing | 3/2/4 | DRIVE | 4 | You will touch it often. |
| Analytics SDK | 2/2/3 | DRIVE | 1 | You are learning it. |
| Finance CSVs | 3/2/2 | DELEGATE_WITH_GATES | 7 | Moderate cost, checkable. |
| Email templates | 2/1/2 | DELEGATE | 6 | Cheap and easy to check. |

The held hours are 6 + 12 + 10 = 28. Delegated work still needs reading, so 28 is a floor.

## 3. Alarms

- **Cleo's session:** 8 human messages, 6 of them approvals (75 %).
  - The longest run is 4 ("yes, ok, continue, yes"), starting at message 2. That is under the threshold of 5, which is a choice of this skill, not a finding.
  - The "floats for money?" question broke a run. She then answered "ok", "lgtm" without showing what changed.
  - **What to do:** check that cart totals no longer use floats. That is the same area as your rounding bug. Counting approvals cannot tell you whether anything was read.
- **PR load:** 30 PRs × 25 min = 750 min = 12.5 h/week to read everything carefully. That is why you need sampling.

## 4. Calibration (8 tasks, by hand)

- Predicted 385 min, actual 565 min. Bias = 180/385 = **+47 %**, so you run slower than predicted.
- 4 of 8 tasks are within 25 % (25/20 sits exactly on the line). The misses are 30→90, 120→200, 45→70 and 25→40.
- 8 tasks is far too few to say anything about speed. The minimum is 20 per mode.
- Without a hand log, nothing can be compared with the agent.

## 5. Gates (owners are proposals; you assign them)

| Task | Deterministic check | Metric you read | Rollback | Owner |
|---|---|---|---|---|
| Admin CSS | Visual-diff snapshot and lint in CI | None needed (sandboxed) | Revert commit | Eli |
| Email templates | Render test in the mail clients you support, plus a link check | Support tickets about email | Revert template version | Cleo |
| Finance CSVs | Golden file and row counts checked against a SQL query the agent did not write | Totals reconciled with finance's own ledger | Revert, then disable the job (a draft; someone approves) | Ben |

The agent must not be able to edit the tests or the golden files.

## 6. Drive and by hand

- **Price rounding (Ana):**
  - You choose the money representation: integer cents or decimal, never floats.
  - A person writes the property tests first.
  - Afterwards, Ana explains the rounding rule in her own words.
- **Search indexing (Dev):**
  - Work in small steps with a shadow run against the old index.
  - A person reads the failing paths.
- **Analytics SDK (Ben):**
  - Ask the agent for explanations and concept questions, not just code.
  - In Anthropic's study, three of the six interaction patterns kept learning. That link is not causal.
- **Rule for every drive task:** you can explain the diff in a minute, or it goes back to by hand.
- **Hand floor:** 6 h/week for the team, rotating. Use it on core logic and on debugging without a replay. Nobody has measured the right dose, so this is your hypothesis. Review it on 4 Jan 2027, and again on 4 Mar 2027.

## 7. How to set up review

My choices; nothing measures the right rates.

1. **Who labels risk?** Rules over file paths set by humans (checkout, pricing, auth = high). The agent's own label is not a check.
2. **What gets read each week?**
   - All 4 high-risk PRs.
   - The 600-line PR, which should be split first.
   - 4 of the 8 medium PRs, drawn with a written seed (`review_sample.py --seed N`).
   - 2 random low PRs.
   - That is 11 PRs, about 275 min (4.6 h), against 12.5 h for reading all 30.
3. **What covers the rest?** CI tests and type checks the agent cannot edit, plus a tracked revert rate.
4. **Avoiding burnout:**
   - Rotate readers.
   - Cap careful reads at 3 per person per day.
   - Reviewers must not be the person who steered the PR.
5. **Budget:** about 9 h over two weeks. This overlaps with the 28 held hours, so my estimate is about 46 % of capacity at most. Check it against real time.

## 8. Claims

- **"30 % faster":** not measured.
  - You have no hand baseline.
  - Your 8 tasks compare predictions with results, not agent with hand.
  - METR (16 developers, 246 tasks, early-2025 tools) found developers predicted 24 % faster, believed 20 % faster, and took 19 % longer. It does not cover newer agents. It shows that feelings are not a measurement.
  - **How to find out:**
    1. Define "faster" as time from start to merged and not reverted, including review and rework.
    2. Randomly assign comparable tasks to agent or hand.
    3. Log predicted and actual minutes for both.
    4. Collect at least 20 tasks per mode, plus revert and bug counts.
- **"Microsoft found AI makes people stop thinking":** partly supported.
  - It is Lee et al. (CHI 2025), a survey of 319 workers who use generative AI weekly. Higher confidence in AI went with less reported critical thinking.
  - It is self-reported and correlational. It tests no bans and no Fridays.
- **Friday ban:** not supported by that study. The closest randomised evidence is Anthropic's.
  - 52 developers learned a new library. The AI group scored 15.4 % lower on a quiz (d 0.738, p = 0.010), with no significant time difference.
  - It was one short task. It says nothing about months on a system you maintain.
  - **What to say in chat:** "That study doesn't test bans. We're using a rotating hand floor and Drive rules where learning matters, and we'll measure it."

## Limits

- I could not see the code, the PRs or the real hour definitions.
- Anthropic made Claude and ran the skill-formation study. Kunal, the essay's author, works at an AI lab.
- Next step: have `semmetis-reviewer` check this sheet on a different model before you rely on it.
