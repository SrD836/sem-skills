**Scripts:** the skill's scripts and `evidence.md` were not readable here, because the read was denied. I did all the arithmetic by hand with the skill's rules. Study figures below are from memory, so check them against `evidence.md` before you quote them.

## 1. Verdict
**Triage: 6 tasks: 0 by hand, 3 drive, 1 delegate with gates, 2 delegate. Hours you must hold: 6 + 12 + 10 = 28 of 40 hours = 70 %.**
- The reading plan below adds about 5 hours (my estimate), so the total is 33 of 40, or 82 %.
- Cleo's session has no alarm. Its longest approval run is 4, under the threshold of 5. But the one real question she asked was met with "ok".
- Your predictions run 47 % too low, and you have no baseline to test the 30 % against.

## 2. Triage table
| Task | C/V/F | Class | Rule | Why |
|---|---|---|---|---|
| Price rounding | 5/3/3 | DRIVE | 5 | Costly and only moderately checkable. You decide every step. |
| Dashboard CSS | 1/1/1 | DELEGATE | 3 | Sandboxed and trivial. |
| Search indexing rewrite | 3/2/4 | DRIVE | 4 | You will live with it (F=4). |
| Analytics SDK | 2/2/3 | DRIVE | 1 | You are learning it. |
| Finance CSV exports | 3/2/2 | DELEGATE WITH GATES | 7 | Finance reads the output, so it needs a check. |
| Email templates | 2/1/2 | DELEGATE | 6 | Cheap to check and low cost. |

## 3. Alarms
Cleo's session has 8 human messages: 6 approvals (#2, 3, 4, 5, 7, 8) and 2 engaged (#1, #6). 6 + 2 = 8, so approvals are 75 % of messages.
- The longest run is 4 (#2 to #5), so there is no alarm. The threshold of 5 is a choice of this skill, not a finding.
- **The real signal:** #6 "why does this use floats for money?" was a good catch. #7 "ok" and #8 "lgtm" then accepted whatever came back. Floats in a cart totals function are the same family of bug as your checkout rounding task.
- **What to do:** after a question like that, don't approve until the agent has either changed the code (to integer cents or a decimal type) or defended the floats in a way you can restate. Add a test for it.
- Counting approvals doesn't show whether she read what she approved.

## 4. Calibration
- Predicted total is 385 minutes and actual is 565. Bias is (565 − 385) / 385 = **+46.8 %**, so tasks run about half again longer than you expect.
- 4 of 8 tasks fall within 25 % (45/50, 60/60, 25/20 at exactly 25 %, and 35/35). The worst are 30→90 and 120→200.
- Eight tasks is far below the 20 per mode needed to say anything about speed.
- Without hand-done tasks, "30 % faster" has nothing to compare against. Estimates are not a baseline.

## 5. Gates and reading plan
| Task | Deterministic check | Metric you read | Rollback | Owner |
|---|---|---|---|---|
| CSV exports | Golden-file test written by a human, plus a finance reconciliation of totals | Row count and sum against the database (not the agent's report) | Revert the job and re-run last week's export | Name one person, e.g. Dev |
| CSS and email (sandboxed) | Visual snapshot or lint in CI that the agent can't edit | Render in a staging email client | One revert | Name one person, e.g. Ana |

Tests, reviews or "it passed" reports from the same agent or model that wrote the change are not checks. Use held-out tests, a deterministic validator, another model with different instructions, or a human read.

**Last week's 30 PRs:** reading all of them is 30 × 25 = 750 min = 12.5 h, which is too much. Proposed plan:
- Read all 4 high-risk and the 600-line PR: 5 reads.
- Read 4 of 8 medium PRs and 3 of 18 low PRs, chosen with a written seed (e.g. 20261204) so the pick can be repeated.
- That is 12 reads × 25 = 300 min = **5 h**. Treat the 600-line PR as likely longer than 25 minutes (my estimate).
- Reads of PRs from the drive tasks are already inside your steering hours.
- Track the revert rate of unread PRs. No study gives the right sample share, so this is a hypothesis to revise on the review date.

## 6. Drive and by hand
- **Price rounding.** First step: a person writes the failing tests (cents, half-up, discounts, tax). The agent proposes and explains every new flag and library call. Afterwards you must be able to say why the rounding rule is correct. Owner: one person.
- **Search indexing.** Work in small stacked changes behind a flag, with a shadow run comparing old and new indexes. Owner: one person who will maintain it.
- **Analytics SDK.** Ask the agent for explanations and concept questions, not only code. In Anthropic's study (about 52 engineers, learning one library, from memory), the patterns that kept learning did this. One group delegated everything and scored about 17 % lower on a quiz afterwards.
- **Hand floor:** nothing is BY_HAND this week, so set it explicitly: **4 hours a week across the team of agent-free work** (e.g. one person reading a failing path or writing core logic without the agent, rotating). This is my hypothesis, and nobody has measured the dose. Review it on 4 January 2027.

## 7. Claims
- **"About 30 % faster": not measured.** There is no baseline, 8 tasks is too few, and your own estimates are 47 % off. Relevant context is the METR trial, where 16 developers on 246 tasks predicted 24 % faster, believed 20 % faster afterwards, and measured 19 % slower. It covered experienced developers on their own repos with early-2025 tools, so it doesn't prove the same for you.
- **How to find out:**
  - For 4 to 6 weeks, randomly assign comparable tasks (coin flip) to agent or by hand.
  - Log minutes from start to merged and reviewed, including review and rework, plus reverts and bugs within 30 days.
  - Aim for 20 or more tasks per arm.
  - Compare medians, not feelings.
  - Agree the success measure with the CTO before you start.
- **"Microsoft found AI makes people stop thinking": partly supported at best.**
  - From memory, it is a CHI 2025 survey of about 319 knowledge workers, with self-reported critical thinking, and it is correlational.
  - Higher confidence in the AI went with less reported effort. That is not "stop thinking", and it says nothing about Fridays.
- **Friday ban:** don't ban. There's no evidence that a weekday ban works, and it moves the problem to Thursday. Propose the hand floor, the reading plan and the rubber-stamp check instead, and review them in a month. If the team wants a no-agent block, make it a fixed slot of hand work on the critical code.

## 8. Limits
- I couldn't run the scripts or read `evidence.md`, so every figure is hand-computed or from memory.
- Scores are yours. The classes are an untested rule of thumb.
- Anthropic made Claude and ran one of the studies cited here, and the essay's author works at an AI lab.
- The sheet hasn't been through `semmetis-reviewer`. Run it on a different model before you rely on it. Nothing here guarantees time saved or mistakes avoided.
