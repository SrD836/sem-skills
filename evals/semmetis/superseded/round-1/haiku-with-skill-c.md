**Triage: 5 tasks: 1 by hand, 1 drive, 2 delegate with gates, 1 delegate. Hours you must hold: 18 of 5 = 360 %.** The 18 hours are billing (10) plus payment integration (8). That is more than Sam's whole week, so either a second human takes those two or they leave the agent path. I did the arithmetic by hand with the skill's rules; I did not run the scripts.

## 1. Verdict

Sam's approval replies gate nothing. Changes merge when the reviewer and checks pass, and Sam replies after the fact. The daily summary is therefore a record, not a control. Fix this before anything else.

## 2. Triage table

Your "new to us" column is mapped to the skill's `learning` flag. Integration is DRIVE either way.

| Task | C | V | F | Class | Rule | Why |
|---|---|---|---|---|---|---|
| Marketing copy | 1 | 1 | 1 | DELEGATE | 3 | Sandboxed, wrong copy is cheap |
| Billing code | 5 | 4 | 4 | BY_HAND | 2 | Costly if wrong, only a deep read checks it |
| Payment provider integration | 4 | 3 | 3 | DRIVE | 1 (or 5) | New to us; someone must learn it |
| Dependency bumps | 3 | 1 | 2 | DELEGATE_WITH_GATES | 7 | Not sandboxed, C = 3 |
| Admin tool features | 2 | 2 | 3 | DELEGATE_WITH_GATES | 7 | F = 3 misses rule 6 |

## 3. Alarms

- **Rubber stamp: fires.** Your last 10 replies are all approval words, and the run is 10 long. The threshold of 5 is this skill's choice, not a study's.
- **Replies come after merge.** This is the structural fault. Make sign-off happen before merge for high-risk and sampled changes.
- **Make the skim do work:**
  1. Summarise by change ID with facts the agents do not write: lines changed, billing paths touched, tests added versus edited, coder–reviewer disagreements.
  2. Reply in the form "approve 1, 4 / question 3". A bare "ok" leaves everything queued.
  3. Once a week, put a known-bad change in the queue. If Sam approves it, the skim is a rubber stamp. This is my design, not a study's. Shaw and Nave's seeded-error experiments are the reason to test it.
  4. Run `rubber_stamp.py` on the weekly replies.

## 4. Calibration

No predicted-versus-actual log was given, so calibration was not run. Start one: task, predicted minutes, actual minutes. Below 20 tasks per mode, it cannot say anything about speed.

## 5. Gates and the checks agents must not write

| Row | Deterministic check | Metric Sam reads | Rollback | Owner |
|---|---|---|---|---|
| Dependency bumps | Lockfile diff script; test run from a clean copy; major versions routed to a human | Error rate and p95 latency, 48 h after merge | Revert the bump commit (rehearse once) | Sam |
| Admin features | Acceptance tests from a human spec, in a path the coder cannot write | Admin error count | Feature flag off | A named engineer |
| Marketing copy | Link checker plus a banned-claims list Dana owns | Spot check each week | Content revert | Dana |

Agents must not write, or edit, these:
- Acceptance tests for billing and payments. The planner writes tickets, so it cannot write these either; a human writes them from the spec.
- The risk labeller. Use deterministic rules (paths, line count, dependency files), not the coder's own label. That is how a 450-line change got "low".
- The auto-merge rule, CI config, reviewer rubric and revert counter.

Stop-and-ask list for the orchestrator: anything touching billing, payments, credentials, migrations or deletes; any change over 200 lines (moves up one class); any change to tests or checks.

## 6. Drive, by hand, and Sam's week

- **Billing:** no agent merge path. A human writes it and a second human reviews it. Sam's budget cannot hold it.
- **Integration:** a human steers each decision and can explain the result afterwards.
- **Sam's 300 minutes:**

| Item | Minutes |
|---|---|
| Daily summary, 10 × 5 | 50 |
| High-risk (5), read before merge, 30 each | 150 |
| Medium sample: 2 of 9, via `review_sample.py` with a written seed | 60 |
| Low spot check: 1, 15 min | 15 |
| Slack | 25 |

If high-risk changes exceed 5 in a week, the extra waits in the queue. Do not add reads.

- **Hand floor:** each engineer writes some core logic by hand every week. Nobody has measured the dose; this is a hypothesis to review in a month.

## 7. Claims

**Dana: "agent reviewing agent is as good as human review."** Not measured. The study she likely means is Shaw and Nave (Wharton), SSRN 6097646. It had 1,372 participants across three experiments on reasoning puzzles, with seeded AI answers. Accuracy rose by 25 points when the AI was right and fell by 15 when it was wrong, and confidence rose either way. It is about people accepting AI answers on puzzles, not about software review, and it says nothing about AI reviewing AI.

Your reviewer runs the same model with a similar prompt, so its errors correlate with the coder's. Its approval is weak evidence. Dana is right that a reviewer agent is a cheap first filter for style, obvious bugs and missing tests. Keep it for that, put it on a different model, and keep the human sample.

## 8. Limits

- The 25 and 15 points come from the Wharton executive-education page and a secondary essay; the SSRN paper was not opened.
- The 9 reverts in 7 days are a lower bound, and the billing revert rate has no denominator: you need billing's share of merges.
- The 30-minute read is your estimate, not measured.
- Anthropic made Claude, and the Shen and Tamkin skill-formation study is Anthropic's. Kunal, whose essay this is built on, works at an AI lab.
