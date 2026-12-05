## 1. Verdict

**Triage:** 5 kinds of work: 1 by hand, 1 drive, 2 delegate with gates, 1 delegate. Hours you must hold: 10 + 8 = 18 of 5 = **360 %**.

The hours are what a person would spend doing this work, not reading it. At 360 %, Sam cannot own billing or the payment integration alone, however careful the reads. Those kinds need a second human or a different shape of work.

Alarm: all 10 of Sam's replies are approvals, a run of 10 from the first reply. Sam can read about 6 careful changes a week (5 h ÷ 0.5 h). Last week's 30 merges cannot all be read.

## 2. Triage table (my scoring, from your table; rule numbers from `worksheets.md`)

| Kind | C | V | F | Learn | Sandboxed | Class | Rule | Why |
|---|---|---|---|---|---|---|---|---|
| Marketing copy | 1 | 1 | 1 | n | y | DELEGATE | 3 | Sandboxed, low cost, low contact |
| Billing | 5 | 4 | 4 | n | n | BY_HAND | 2 | C = 5 and V ≥ 4 |
| Payment provider (new) | 4 | 3 | 3 | y | n | DRIVE | 1 | Never used; I read "new to us" as "must learn" |
| Dependency bumps | 3 | 1 | 2 | n | n | DELEGATE_WITH_GATES | 7 | Not sandboxed, C too high for rule 6 |
| Admin tool features | 2 | 2 | 3 | n | n | DELEGATE_WITH_GATES | 7 | F = 3 blocks rule 6 |

Your table has kinds, not individual tasks, so this classifies categories. Each change needs its own risk tag (section 5).

## 3. Alarms

- Counted by hand (no script run): 10 human messages, 10 approvals, 0 engaged. Longest run: 10, starting at the first reply.
- The threshold of 5 is this skill's choice; the essay gives no number. It fires.
- Approvals show that Sam replied, not that Sam read. No reply names a change.
- Two exits (from the essay): build the full delegation for low-risk work (sandbox, deterministic checks, merge without Sam), or change what Sam is asked to decide.
- Ask: how many fix-up sessions happened after the last 4 reverts? More than two per fix means read the failing path yourself (restart-loop rule, my rule).

## 4. Calibration

No predictions were logged, so there is no bias figure. Sam's "30 minutes per read" is an estimate; log actual minutes too. Fewer than 20 tasks per mode says nothing about speed.

## 5. Gates and reading plan

Checks the agents must not write or edit:

1. **Billing expected values and acceptance criteria.** A human writes them, with hand-computed invoice and refund examples. Agents do not write or change the expected values.
2. **The merge rules themselves:** CI config, branch protection, the risk classifier, the revert thresholds. Agents cannot edit them.
3. **Risk tagging by path, not by the planner's label.** Billing, migrations, auth, dependency files, and any change over a set size (choose it; 200 lines is my suggestion) are tagged automatically.
4. **Reviewer.** Put it on a different model family with its own instructions. It reads the human-written acceptance criteria, not the coder's explanation. Same-model review is not a check; no study measures how much a different model helps.
5. **Billing reconciliation** against the payment provider's ledger, run daily by a script. Refund count and amount discrepancies are the metric Sam reads.

| Kind | Deterministic check | Metric Sam reads | Rollback | Owner |
|---|---|---|---|---|
| Billing (BY_HAND) | Items 1 and 5 above | Discrepancies per day | Feature flag off, agent path disabled | A named second human, not Sam alone |
| Payments (DRIVE) | Provider sandbox tests written by a human | Failed payment calls | Flag off | Sam |
| Dependency bumps | Pinned human tests, lockfile diff, security scan | Error rate after deploy | Revert lockfile | Named engineer |
| Admin tool | Human-written acceptance tests on staging | Admin error rate | Feature flag | Sam |
| Marketing | Human checklist of claims and links | Page errors | Revert page | Named person |

Sizing (my arithmetic, using your 30 minutes per read): 5 high-risk changes = 2.5 h; the 450-line change must be read by size = 0.5 h; that is 3 h. Two more reads fill the 5 h. Medium and low risk then get no human read. So Sam's queue must shrink from 30 to about 7 changes a week:

- Auto-merge low-risk work that passes the checks in section 5, with a seeded random audit of 1 in 8 (my estimate for the rate).
- Split large changes so high-risk ones are small enough to read in 30 minutes.
- Give billing a second reader, or cap billing merges at what that reader can read. No billing change merges unread.

## 6. Drive and by hand

- **Billing (BY_HAND):** the agent may draft, but a named person writes or reads every billing change. Sam must be able to explain each refund path in his own words. The hand floor is my hypothesis: about 1 hour a week of billing work done without an agent. No study measures the right dose.
- **Payments (DRIVE):** Sam decides the provider calls and error paths. The agent explains each new API call and each flag before it is used.
- **Rotation:** whoever reads billing changes also writes one billing change by hand each month. Review in 90 days.

## 7. Claims

| Claim | Verdict | Source, size, limit |
|---|---|---|
| Dana: "AI assistance raises accuracy by 25 points" | Partly supported, misquoted | Shaw and Nave (Wharton), 1,372 participants, three experiments, reasoning puzzles. +25 points when the AI was right, −15 when it was wrong, against people with no AI; confidence rose. My estimate: at a 50/50 split, the net is about +5 points. Not software, not agents reviewing agents. |
| Dana: "agents reviewing agents are as good as human review" | Not measured; the nearest evidence points the other way | No study covers this. Same model and similar prompt means correlated errors. The Wharton result is that people follow wrong AI answers while confidence rises, which is the failure a same-model reviewer shares. |
| Reviews by the same model catch the coder's errors | Not measured | Your 9 reverts within 7 days (7.5 % of 120) are the only escapes you can see. The undetected rate is unknown. |
| Learning drops with AI | Partly supported | Anthropic's skill-formation study (Shen and Tamkin, 52 developers, one library, quiz right after): 15.4 % lower quiz score with AI. Nothing measured over months on a live system. |
| Developers feel faster | Partly supported | METR (16 developers, 246 tasks, early-2025 tools): predicted 24 % faster, believed 20 % faster, took 19 % longer. Older tools; relevant to Sam's time estimates. |

## 8. Limits

- No scripts were run; all counts and sums are by hand.
- Missing: merges per kind (so the billing revert rate is unknown: 3 billing reverts out of an unknown number of billing merges), the reviewer's rejection rate, time per daily summary, and the risk tier of the 450-line change.
- Anthropic made Claude and ran the skill-formation study. The essay's author works at Thinking Machines, an AI lab.
