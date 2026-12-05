## 1. Verdict

**Triage:** 6 tasks: 0 by hand, 3 drive, 1 delegate with gates, 2 delegate. Hours you must hold: 6 + 12 + 10 = 28 of 40 = 70 %. Add about 3.75 h of PR reading (section 5) and the team is at about 32 of 40 h (79 %). Alarm: none under the threshold, but the Cleo session is close (section 3). Calibration: agent tasks ran 47 % over prediction (section 4).

I did the arithmetic by hand with the skill's rules. The scripts did not run and I did not open the reference files, so I cannot cite the studies from them here.

## 2. Triage table

The six tasks' hours add up to exactly 40, so the plan has no slack unless the hours are not all human hours. I assumed they are.

| Task | C | V | F | Class | Rule | Why |
|---|---|---|---|---|---|---|
| Price rounding at checkout | 5 | 3 | 3 | DRIVE | 5 | Money and high cost. **My suggestion: re-score V to 4** (only a deep read shows rounding is right across discounts). That moves it to BY_HAND under rule 2, with the same 28 h load. |
| Admin CSS tweaks | 1 | 1 | 1 | DELEGATE | 3 | Sandboxed, cheap to check visually. |
| Rewrite search indexing job | 3 | 2 | 4 | DRIVE | 4 | Future contact 4: someone will debug it for years. |
| Learn analytics SDK | 2 | 2 | 3 | DRIVE | 1 | You need to learn it. |
| Weekly finance CSV exports | 3 | 2 | 2 | DELEGATE_WITH_GATES | 7 | Not sandboxed, touches finance numbers. |
| Email template refresh | 2 | 1 | 2 | DELEGATE | 6 | Low cost, cheap to check. |

## 3. Alarms

Cleo's session has 8 human messages: 6 approvals (messages 2, 3, 4, 5, 7, 8) and 2 engaged (message 1, the request; message 6, the question). 6 + 2 = 8.

- Longest approval run: 4 (messages 2 to 5: "yes", "ok", "continue", "yes"). Below the threshold of 5, so no alarm by the rule. The threshold is this skill's choice, not a finding.
- The share is 75 % approvals. That is high even under the threshold.
- The one real question ("why does this use floats for money?") was followed by "ok" and "lgtm". Counting approvals says nothing about whether the answer was acted on. The agent's reply is not in the sample.
- The task was a refactor of cart totals with discounts. That is a C=5 area. Check whether money still uses floats, and whether the change was read by a person.

## 4. Calibration

- Predicted total: 385 min. Actual total: 565 min. Bias: (565 − 385) / 385 = +47 % (slower than predicted).
- Five tasks ran over, one under (50 → 45), two matched exactly.
- Within 25 %: 4 of 8 tasks.
- **Sample warning:** 8 tasks is far below 20, so this says nothing reliable about speed. There is no log of non-agent tasks, so there is no comparison at all. The CTO's "30 % faster" is untested: nobody has a baseline.

**How to find out:** for four weeks, log every task with mode (agent or hand), predicted minutes, actual minutes, and reverts or bugs found within 14 days. Measure time to merged-and-not-reverted, not time to first draft. Hand a matched sample to one person without the agent. Revisit at 20 tasks per mode.

## 5. Gates and reading plan

| Task | Deterministic check | Metric you read | Rollback | Owner |
|---|---|---|---|---|
| Admin CSS | Visual snapshot diff, build passes | Admin page errors in sandbox | Revert commit | Suggested: Dev |
| Finance CSV | Export of a past month matches a golden file; totals match the order database, queried separately | Row count and total vs ledger | Disable the scheduled job, revert | Suggested: Eli |
| Email template | Render and link tests; send to a test inbox | Bounce and unsubscribe rate after send | Restore previous template | Suggested: Ana |

Tests, reviews or reports written by the same agent are not checks. The check must be one the agent did not write and cannot edit.

**Reading plan for last week's 30 PRs** (25 min per careful read):
- All 4 high-risk: 100 min.
- 2 of 8 medium, picked with a written seed: 50 min.
- 3 of 18 low, including the 600-line one: 75 min. The 600-line PR will likely take longer than 25 min (my estimate). Size is a risk signal; it should not sit in "low".
- Total: 225 min = 3.75 h. Reading all 30 would take 12.5 h, 31 % of the team's time.

**Drive plan for the search rewrite and the SDK:** small stacked changes, never one 12-hour agent session. Ask the agent to explain each new flag or command before it runs. The person who learns the SDK writes one test event by hand and checks it in the dashboard.

**Hand floor:** zero hours this week, which is a problem. I suggest 4 hours a week of hand work team-wide, for example reading a failing path without the agent. This is my hypothesis; nobody has measured the right dose.

## 6. Drive, by hand and the hand floor

- **Price rounding:** by hand, or drive at most. Someone who can explain the rounding rule writes it. Test with a fixed set of cart totals that you compute yourself.
- **Search rewrite and SDK:** drive. You decide each step; the agent proposes and explains.
- **Cart totals (Cleo):** treat as high risk. Re-read in full by a person, with a deterministic comparison against the old function on recorded carts.

## 7. Claims

| Claim | Status | Source and limit |
|---|---|---|
| "About 30 % faster" | Not measured | No baseline. Your 8 tasks show overrun against prediction, not speed against no-agent work. |
| "Microsoft found AI makes people stop thinking" | Not verified | I did not read any Microsoft study in this session. Ask for the link before citing it. |
| "Ban agents on Fridays" | Not supported by anything I have | A weekday rule is not a measure the claim supports. Approval counts and reading sampling are. |

## 8. Limits

- I did not run the scripts or read the skill's reference files, so there are no study figures or source checks here.
- The task hours are assumed to be human hours.
- Owners are suggestions.
- Everything above is a draft: the price-rounding re-score and the hand floor need your decision.

To say in the chat: "We will not ban by weekday. We track approvals in a row, read every high-risk change on any day, and measure the 30 % over four weeks. Send the Microsoft link and we will check what it measured."
