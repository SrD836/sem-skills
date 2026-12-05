**Verdict.** Triage: 6 tasks: 0 by hand, 3 drive, 1 delegate with gates, 2 delegate. Hours you must hold: 28 of 40 = 70 %. The 30 % claim is not tested by anything you have. The eight logged tasks ran 47 % over their own predictions, but nothing was logged without an agent, so there is no baseline.

**Triage table** (my arithmetic by hand; `triage.py` was not run)

| Task | C | V | F | Class | Rule | Why |
|---|---|---|---|---|---|---|
| Price rounding at checkout | 5 | 3 | 3 | DRIVE | 5 | Money on a path where a wrong result is expensive and not quickly checkable. |
| Admin dashboard CSS | 1 | 1 | 1 | DELEGATE | 3 | Sandboxed, cheap to undo. |
| Search indexing rewrite | 3 | 2 | 4 | DRIVE | 4 | You will live with it for months. |
| Analytics SDK | 2 | 2 | 3 | DRIVE | 1 | Learning it is the point; the 10 h is learning time. |
| Weekly finance CSVs | 3 | 2 | 2 | DELEGATE_WITH_GATES | 7 | Not sandboxed, so it needs checks. |
| Email template refresh | 2 | 1 | 2 | DELEGATE | 6 | Cheap to check and to undo. Keep a human on the first live send (my addition). |

Your table's hours total 40, which is exactly your capacity. If those hours are what each task needs from a person, the 28 hours of DRIVE leave about 12 for reviews and everything else. Reviews alone take about 7 h (see below), so the plan is tight.

**Alarms**

- **Cleo's session:** 8 human messages, 6 of them approvals. The longest run is 4 ("yes", "ok", "continue", "yes"), under the threshold of 5. This is a choice of this skill, not a finding.
- **The float question matters more than the run.** Cleo asked "why does this use floats for money?" and then replied "ok" and "lgtm". That is the most important moment in the session. Cart totals feed checkout pricing, so this is the C = 5 area. Before anyone relies on this change, check that the money code now uses integer cents or `Decimal`, and that a test covers rounding.
- **Review load:** last week's 30 PRs at 25 minutes each would be 12.5 h if every one got a careful read. That is 31 % of your 40 h, and no speed figure counts it.

**Calibration** (by hand; `calibration.py` not run)

- Predicted total 385 min, actual total 565 min. Bias = (565 − 385) / 385 = +47 %, so agent tasks ran slower than predicted.
- Within 25 % of prediction: 3 tasks clearly (50/45, 60/60, 35/35). 20/25 sits exactly on the boundary.
- Eight tasks is far below 20 per mode. You cannot say anything about speed. These are predictions against outcomes for agent work, not agent against hand work.

**How to test the 30 %.** For four weeks, log every task before starting: mode (agent or hand), predicted minutes, and actual minutes including review time and rework. Assign modes to comparable tasks where you can. Stop calling it a result until each mode has 20 or more tasks. Also track revert rate and bugs found after merge, because speed that comes with more rework is not speed. Ask the CTO which baseline the 30 % uses.

**Gates for what you hand over**

| Task | Deterministic check (not written by the agent) | Metric you read yourself | Rollback | Suggested owner |
|---|---|---|---|---|
| CSS tweaks | Existing visual or UI tests | None needed (C = 1) | Revert | Ana |
| Email template | Render test plus link check | Click-through on the test send | Revert the template | Dev |
| Finance CSVs | Totals reconcile with the ledger total for the week, computed by a script the agent cannot edit | Row count and order sum against the source | Stop the job and re-run the last good export | Ben |

**Review setup**, using the 25-minute read and last week's mix (my estimate; `review_sample.py` not run):
- Read all 4 high-risk PRs: 100 min.
- Read all 8 medium PRs: 200 min.
- Random sample of about 4 of the 18 low PRs, plus any PR over a size limit. I suggest 200 lines (my rule, not measured). The 600-line PR should never have been "low" by label.
- Weekly total: roughly 6 to 7 h, about 17 % of capacity. Deterministic checks should carry the rest.

**Drive and by hand**

- **Price rounding, search rewrite and analytics SDK are DRIVE.** Ask for small steps, have the agent explain each new function, and have one person who was not in the session review each diff. Pair Ana and Cleo on the price rounding.
- **Hand floor (hypothesis, not measured):** each person keeps a block of no-agent work each week, such as reading a failing path or writing core logic. Pick 2 hours as a starting value and review it at the end of January.

**Claims**

- **"Microsoft found AI makes people stop thinking."** Partly supported. The Microsoft/CMU study (Lee et al., CHI 2025) surveyed 319 knowledge workers. Higher confidence in AI went with less self-reported critical thinking. That is self-report and correlation, not a measure of thinking.
- **The Friday ban.** No study supports a day-of-week rule. Its target is wrong: the risk is in what gets approved, not the day. Instead, use the approval-streak check, the review sample and the deterministic gates above.
- **METR (16 developers, 246 tasks, early 2025 tools):** developers expected 24 % faster, believed 20 % faster, and were 19 % slower. Newer tools were not tested.
- **Anthropic skill-formation study (52 developers, one library, quiz right after):** a 15.4 % lower quiz score with AI. Nothing on long-term maintenance.
- **"Our team will be 30 % faster."** Not measured. This is the claim to check first.

**Limits.** I did not run the scripts. I did the arithmetic by hand from the formulas in the skill, so re-run `triage.py` and `calibration.py` on your real log if you want exact figures. The triage rules are a hypothesis, untested. The 25-minute review and the hand floor are your numbers and my suggestions. Anthropic made Claude, which wrote this skill's tests, and ran the quiz study. Kunal, whose essay the skill is based on, works at an AI lab (Thinking Machines).
