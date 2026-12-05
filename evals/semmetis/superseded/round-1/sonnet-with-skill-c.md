**1. Verdict**

Triage: 5 tasks: 1 by hand, 1 drive, 2 delegate with gates, 1 delegate. Hours you must hold: 18 of 5 = 360 %.

Alarm: Sam's last 10 replies are all approvals. That is a run of 10 against the threshold of 5, which is a choice of this skill and not a finding. The run starts at his first listed reply, "ok".

I did the arithmetic by hand and did not run the scripts. Billing and the payment provider alone need 18 hours a week of human judgement, and Sam has 5. The pipeline as built asks for more judgement than exists.

**2. Triage table** (scores are yours; rule numbers are from the skill)

| Task | C/V/F | Class | Rule | Why |
|---|---|---|---|---|
| Marketing copy | 1/1/1, sandboxed | DELEGATE | 3 | Low cost, safe sandbox. |
| Billing | 5/4/4 | BY_HAND | 2 | A wrong result costs the most and is hard to check. 3 of the 9 reverts were billing. |
| Payment provider (new) | 4/3/3, new | DRIVE | 1 | You are learning it, and it is not sandboxed. |
| Dependency bumps | 3/1/2 | DELEGATE_WITH_GATES | 7 | A test you didn't write can prove it. |
| Admin tool | 2/2/3 | DELEGATE_WITH_GATES | 7 | Not sandboxed and F = 3. |

Held hours are 10 + 8 = 18. If billing is the only task held, that is 10 of 5 = 200 %.

**3. Alarms and where the humans go**

- **Sam's replies.** 10 human messages, 10 approvals (100 %), longest run 10. A reply of "ok" to a summary that asks nothing is not a decision. A count of approvals can't show whether he read them.
- **Spec.** A human approves the spec of every billing, payment or high-risk ticket. The planner agent can't self-approve these.
- **Merge.** High-risk changes need a human approval, and auto-merge is switched off for them. Medium and low merge by rule plus a seeded sample.
- **Irreversible actions.** A human approves anything that pays, refunds in bulk, rotates a key, deletes data, or changes tests, CI or the review rules. Add these to the orchestrator's stop-and-ask list. These stay drafts until Sam approves.
- **Deploy.** A person reads the billing metric, not the agent's summary.
- **Risk labels.** The planner agent should not choose them. A path rule sets them: billing and payment paths are high, and anything over 200 lines is at least medium (my choice). Last week's 450-line "low" change shows the agents' labels fail.
- **Reviewer agent.** Move it to a different model with different instructions, and don't show it the coder's reasoning. It reduces risk but can share the coder's blind spots.

**4. Calibration**

There is no log of predicted against real minutes, so none was computed. Start one: the minutes Sam predicts for each careful read, and the minutes it takes.

**5. Gates** (checks the coder agent can't write or edit)

| Work | Check the agent cannot edit | Metric Sam reads | Rollback | Owner |
|---|---|---|---|---|
| Billing | A human-written test directory with a rule that blocks agent writes (CODEOWNERS plus branch protection). It covers invoice total = sum of lines, refund ≤ paid, rounding, idempotency, and a replay of last month's real invoices diffed against the old code. | Daily reconciliation of our ledger against the provider's report | Feature flag plus one revert, rehearsed once | Sam, or a named billing owner |
| Payment provider | Provider test mode, contract tests built from the provider's own fixtures, and webhook signature tests. Agents get no live keys. | Failed-payment count in the provider dashboard | Flag off | Named person |
| Dependency bumps | Existing tests run from a clean copy, lockfile diff, audit | Error rate for 24 hours after deploy | Revert | Named person |
| Admin tool | Type check and schema, plus the sample | Error log count | Revert | Named person |

Any PR that edits tests, CI or the rules goes to a human. I don't know your owners, so Sam and Dana are my guesses; name real people.

**6. Sizing what Sam reads** (5 h = 300 min)

- Reserve about 60 min (my estimate) for the daily skim, the metrics and the alarm check. That leaves 240 min, or 8 careful reads at 30 min each.
- Last week's 30 changes fit like this:
  - 5 high-risk, all read: 150 min.
  - The 450-line change, always read: 30 min or more.
  - 2 of the 9 medium, drawn with `review_sample.py` and a written seed: 60 min.
  - The 16 low, no read except by size rule.
- Total 240 min, with no slack. If high-risk changes exceed 5, drop the medium sample first and never the high-risk reads. If high-risk changes exceed 8, they queue and don't auto-merge.
- Track the revert rate: 9 of 120 = 7.5 %, with 3 of the 9 in billing. You have no baseline from human-reviewed work, and reverts only show failures found within 7 days.
- Move the sample rates by dated review, not by feel.
- This still doesn't cover the 18 held hours. Pick one:
  1. Add a second billing reviewer.
  2. Cap billing and payment merges per week.
  3. Split money-math from mechanical billing changes.
  4. Defer the payment integration. Moving it to gates would need a rule-1 exception, with the deadline written down as the reason.
- Hand floor: set it at 1 hour a week of Sam reading billing code with no agent. It's your hypothesis, nobody has measured the dose, and a review date comes with it.

**7. Claims**

| Claim | Verdict | Source, size, limit |
|---|---|---|
| Dana: agents reviewing agents equals human review | Not measured | No study here compares them. |
| Dana: AI raises accuracy by 25 points | Partly supported | Shaw and Nave (Wharton): 3 experiments, 1,372 participants, reasoning puzzles. Accuracy was +25 points when the AI was right and 15 points lower when it was wrong, and confidence rose. |
| Stacked reviewers catch each other's errors | Not measured | The Wharton setup is a human with an AI. It isn't an AI reviewing an AI, and it isn't code. I read the figures on secondary pages because the SSRN page returned 403. |

Read honestly, the study is a warning. Wrong AI output pulled people down while their confidence rose, which is the rubber-stamp risk.

**8. Changes for this week, and limits**

1. Turn on path-based risk labels, and turn off auto-merge for billing and payment paths.
2. Lock the test directory, CI and rules against agent writes.
3. Put the reviewer agent on another model.
4. Rewrite the daily summary:
   - Move the reverts and an external metric to the top.
   - List at most 3 items that need a decision.
   - Make Sam reply with the item ID and the thing he checked, not "ok".
   - Add a seeded known-bad change about once a week. If he approves it, that is the alarm.
   - Run `rubber_stamp.py` on his replies weekly.
5. Have `semmetis-reviewer` check this sheet on a different model before you rely on it.

Limits:
- I haven't seen your code, the ticket mix or your owners.
- The classes, the threshold of 5 and the hand floor are hypotheses of this skill, and nobody has tested them.
- The Anthropic and essay sources have interested parties: Anthropic ran one of the studies, and the essay's author works at an AI lab.
- This is not compliance advice for billing rules.
