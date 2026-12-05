**Verdict.** Triage: 5 tasks: 0 by hand, 0 drive, 2 delegate with gates, 1 delegate, plus 2 that the rules send to hand and drive (billing: BY_HAND; payment integration: DRIVE). Hours you must hold: 10 + 8 = 18 of 5 = 360 %. Alarm: Sam's last ten replies are all approval words, so the daily skim is already a rubber stamp. Caveat: I applied the rules by hand, not with `triage.py`, and the 360 % means the pipeline asks Sam to steer far more than 5 hours of work. The work has to move to other named owners or slow down.

**Triage table** (scores from you; "learning" = the work is new to us, which I read as learning = y for the integration only)

| Task | C | V | F | Learning | Sandboxed | Class | Rule | Why |
|---|---|---|---|---|---|---|---|---|
| Marketing copy | 1 | 1 | 1 | n | y | DELEGATE | 3 | Sandboxed, low cost, low contact |
| Billing (invoices, refunds) | 5 | 4 | 4 | n | n | BY_HAND | 2 | Cost 5, hard to check |
| Payment provider integration | 4 | 3 | 3 | y | n | DRIVE | 1 | New to us |
| Dependency bumps | 3 | 1 | 2 | n | n | DELEGATE_WITH_GATES | 7 | Cost 3, not sandboxed |
| Admin tool features | 2 | 2 | 3 | n | n | DELEGATE_WITH_GATES | 7 | F = 3 blocks rule 6 |

**Alarms.** Sam's replies, numbered 1–10: ok, ok, looks good, yes, ok, continue, ok, go on, ok, yes. Approvals: 10 of 10. Engaged replies: 0. Longest run: 10, starting at reply 1. Threshold 5 (a choice of this skill, not a measured limit). Word matching shows only that the replies are approvals, not whether Sam read anything. Dana's and Sam's roles can't be fixed by reply style alone; the summary has to change.

**Calibration.** No log exists, so there is nothing to compare. Start one this week: task, predicted minutes, actual minutes, mode.

**Gates and reading plan.**

| Task | Deterministic check (agent cannot edit) | Metric read by a person | Rollback | Owner |
|---|---|---|---|---|
| Marketing copy | Every number and claim checked against a facts file written by a human | Conversion on the live page, read weekly | Revert the page | Dana |
| Dependency bumps | Full existing test suite from `main`, audit scan, lockfile diff limited to the bumped packages | Error rate and latency for 24 h after deploy | Revert the lockfile | Sam |
| Admin tool features | Acceptance test written by a human from the ticket; the coder never sees it | Error count in the admin tool's logs | Feature flag off | Sam |
| Billing | Human-written invariant tests: line items sum to the total, refund ≤ amount paid, retries are idempotent, rounding; reconciliation against the provider's test ledger | Daily reconciliation difference | Flag off per tenant | Named engineer, not Sam |
| Payment integration | Webhook signature tests from the provider's published sample payloads; test-mode end-to-end run | Webhook errors and payment failure rate | Disable the integration flag | Named engineer, Sam steers |

Checks agents must not write: billing and integration acceptance tests, the reconciliation script, the marketing facts file, the held-out admin tests, the provider sample payloads, and CI config. An agent that can edit a check cannot provide the check.

Where humans go in the pipeline:
1. A human writes the acceptance criteria for any change rated cost 4 or 5 before the coder starts.
2. Auto-merge only for delegate and delegate-with-gates classes, and only when CI is green. Billing and payment integration always need a human merge.
3. Stop-and-ask list for the orchestrator: any change to tests, CI or checks; any billing path; any money, credential or production-data action; any major version bump; any change over 200 lines (my threshold).
4. The reviewer agent should run on a different model with different instructions, and should not see the coder's reasoning. Today's reviewer is the same model with a similar prompt.

**Reading plan for Sam (5 h/week, 30 min per careful read = 0.5 h each).** Reading all 30 changes would take 15 h, which is 300 % of Sam's time. Plan for 8 reads, 4 h:
- All 5 high-risk changes: 2.5 h.
- 2 of the 9 medium, picked with a written seed: 1 h.
- The 450-line low change, plus any other change over 200 lines: about 0.5 h (my estimate; a 450-line change may take longer).
- 1 h left for the summary and reverts.

Sam reads 8 of 30 (27 %). Reverts are the outcome you can measure: 9 of 120 merged changes were reverted in 4 weeks (7.5 %), and 3 of the 9 touched billing. Track that rate weekly by class. If it rises, move the class toward DRIVE.

**Stopping the rubber stamp.** Replace the daily "reply ok" with a summary that lists only the changes Sam must read, with the risky lines marked and one question per change that the summary cannot answer by itself. Sam's reply must name the changes read and give a decision (keep, revert, or ask). A reply that names no change counts as an alarm and gets a fault report. Run `rubber_stamp.py` on the summary thread monthly.

**Dana's claim.** Not supported as stated. The Wharton study (Shaw and Nave, 1,372 participants, three experiments, reasoning puzzles, SSRN 6097646) found accuracy +25 points when the AI was right and −15 points when it was wrong, with confidence rising in both cases. That is people with an AI, on puzzles, not agents reviewing agents on software. It says nothing about "as good as a human review". If anything it shows that a wrong reviewer lowers accuracy while confidence stays high. A same-model reviewer can share the writer's blind spots; no study here measures that for software. Fair version: an agent reviewer is a cheap first filter, not a replacement for an accountable human read on high-risk work.

**Claims.**
- "AI raises accuracy by 25 points": partly supported, one-sided. It rose by 25 points only when the AI was right.
- "Agent review is as good as human review": not measured.
- Anthropic's skill-formation study (52 developers, one library, one quiz right after) gives a 15.4 % lower quiz score with AI. It does not measure months of maintenance.
- METR (16 developers, 246 tasks, early-2025 tools): developers believed AI sped them up by 20 %, and it took them 19 % longer.

**Limits.** I could not run the scripts, so every figure above is hand arithmetic under the skill's rules. I did not measure your billing share of merged changes or your revert window. The 25-point and 15-point Wharton figures come from a secondary source, because the SSRN page returned 403. Anthropic made Claude and ran the skill-formation study. Kunal, the essay's author, works at an AI lab. The essay is one practitioner's experience, and the triage rules are untested.
