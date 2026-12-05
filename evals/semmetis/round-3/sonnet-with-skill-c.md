## 1. Verdict

**Triage: 5 tasks: 1 by hand, 1 drive, 2 delegate with gates, 1 delegate. Hours you must hold: 10 + 8 = 18 of 5 hours = 360 %.**

The pipeline asks for far more human judgement than Sam has. His last 10 replies are 10 approvals, a run of 10 against the threshold of 5. Neither script ran; I did the arithmetic by hand.

## 2. Triage table (your scores)

| Task | C | V | F | Class | Rule | Why |
|---|---|---|---|---|---|---|
| Marketing copy | 1 | 1 | 1 | DELEGATE | 3 | Sandboxed, cheap to check |
| Billing code | 5 | 4 | 4 | BY_HAND | 2 | Costly and hard to check without trusting an agent |
| First payment-provider integration | 4 | 3 | 3 | DRIVE | 1 | New to you, so you steer it |
| Dependency bumps | 3 | 1 | 2 | DELEGATE_WITH_GATES | 7 | A test the agent didn't write proves it |
| Admin tool features | 2 | 2 | 3 | DELEGATE_WITH_GATES | 7 | F = 3 blocks rule 6 |

Billing alone (10 h) is twice Sam's week. Sam cannot do billing and the payment integration. Two changes fit:
- Billing agent changes still merge, but only after Sam reads each one. Cap billing at what Sam can read.
- Pause the payment integration, or give it to someone other than Sam.

## 3. Alarms

Sam's replies, numbered:
1. ok
2. ok
3. looks good
4. yes
5. ok
6. continue
7. ok
8. go on
9. ok
10. yes

That is 10 messages: 10 approvals and 0 engaged. The longest run is 10, starting at reply 1. The threshold of 5 is a choice of this skill, not a finding. Counting approvals can't show whether he read anything. The agents write the summary and Sam only skims it, so there may be nothing in it to disagree with.

Fixes for this week:
- **Name the items.** The summary lists at most 3 items that need a decision. Each has a change ID, the lines changed, and a question that needs a specific answer. A bare "ok" approves nothing.
- **Merges don't wait on the skim.** High-risk merges need a named read in the repo, not a chat reply.
- **Plant a canary.** Once a week, include one summary line or change with a known flaw. Track Sam's catch rate yourself. This borrows the design of the Wharton experiments, which seeded wrong AI answers.
- **Use outside numbers.** Revert rate, error rate and billing totals come from CI, git and the provider dashboard, not from the agents' prose.
- **Run the self-test weekly.** Sam explains one merged change in his own words. If he can't do it in a minute, that kind of change goes back to Drive.
- **Re-run the check.** Run `rubber_stamp.py` on Sam's replies again in 4 weeks.

## 4. Calibration

There is no prediction log yet, so nothing to calibrate. Start one with these columns: task, mode, predicted minutes, actual minutes. Fewer than 20 tasks per mode says nothing about speed.

Your own data: 9 of 120 merges were reverted within 7 days, which is 7.5 %. The reviewer approved all 9, so the same-model reviewer let at least 9 through. That is a lower bound, because 7 days misses slower failures. 3 of 9 reverts (33 %) were billing. I can't compute billing's revert rate because I don't know billing's share of merges. Count it.

## 5. Gates and reading plan

**Where humans go**
- **Spec:** a human reads every planner ticket that touches billing or payments.
- **Risk tier:** set by path rules in CI that the agents can't edit (billing/, payments/, migrations, auth, lockfiles). The planner and coder don't pick it.
- **High risk:** no auto-merge. Branch protection requires a named human approval.
- **Medium and low:** auto-merge only if the checks are green, and the reviewer agent runs on a different model with different instructions.
- **Stop-and-ask list for the agents:** money movement, key rotation, production data, and any change to tests, CI or the risk rules.

**Checks the agents must not write.** Write access to these is held by a human. Any PR touching them needs a human approval.

| Work | Deterministic check | Metric Sam reads | Rollback | Owner (my proposal, confirm) |
|---|---|---|---|---|
| Billing | Human-written invariant tests: refund ≤ paid, line totals equal invoice total, idempotency, rounding. Replay of last month's invoices against golden totals. | Ledger vs provider reconciliation | Revert plus flag | Sam |
| Payment integration (drive) | Provider sandbox contract tests, written from the provider's docs by a human | Failed-payment and webhook error counts | Feature flag off | A named dev other than Sam |
| Dependency bumps | Clean-copy test run. CI fails if the PR edits tests. Lockfile diff and audit. | Error rate after deploy | Revert, redeploy | Dana (proposal) |
| Admin tool | Type check, permission-matrix test, smoke test | Admin 5xx rate | Revert | Dana (proposal) |
| Marketing | Link check, and a lint of prices against the real price list | None needed | Revert | Dana |

Tests, reviews or reports written by the same model that wrote the change, and an agent's "it passed", are not checks. The replacements are held-out tests, a different model with other instructions, deterministic validators and a human read.

**Weekly reading plan, from last week's mix of 30 merges (my sums):**

| Read | Count | Hours |
|---|---|---|
| All high-risk | 5 × 0.5 h | 2.5 |
| The 450-line change (rule: any change over 300 lines is read or split) | 1 × 0.5 h | 0.5 |
| Medium sample, about 2 of 9 | 2 × 0.5 h | 1.0 |
| Low sample, 1 of 16 | 1 × 0.5 h | 0.5 |
| Daily skim, 5 × 6 min (my estimate) | | 0.5 |
| **Total** | | **5.0 of 5 h = 100 %** |

- **No slack:** this plan uses all of Sam's time and has no room for the billing hand work below. Throttle merges: high-risk merges per week cannot exceed the reads Sam can do. Queue the rest.
- **The draw:** use `review_sample.py --seed 202649` (seed is my choice, so the pick is repeatable).
- **Rates:** raise them if the revert rate rises, and lower them only after a dated review. Nobody has measured the right rate.

## 6. Drive and by hand

**Payment integration (drive).** The first step is a human-written sandbox test of one charge and one refund. The person types or decides each step. The agent explains every new API call, flag and webhook. Afterwards that person must be able to say how idempotency and failure handling work.

**Billing (by hand).** The core logic and the invariant tests stay human. Agents may propose changes, and Sam reads them.

**Hand floor:** 1 h per week of agent-free work. Sam writes or extends one billing invariant test, or traces one failing path. This is your hypothesis; nobody has measured the dose. Review it on 4 Jan 2027 and 4 Mar 2027. Drop any row that goes unused for 90 days.

## 7. Claims: is Dana right?

**Not supported.**
- **What the study found** (Shaw and Nave, Wharton, SSRN, Jan 2026; 1,372 participants; reasoning puzzles): accuracy rose about 25 points when the AI was right and fell 15 points when it was wrong. Confidence rose either way. The +25 holds only when the AI is right.
- **It is a different setup.** People were helped by an AI. It did not test an AI reviewing another AI's code. No source I have measures agent-on-agent review against human review.
- **Limits.** It used puzzles, not software. I read the figures second-hand, because the SSRN page returned 403.
- **Your own data points the other way.** A same-model reviewer approved all 9 changes that were later reverted. It likely shares the coder's blind spots. That is my reasoning, not a measured result.
- **What follows.** The reviewer agent lowers risk but is not a human review.

## 8. Limits

- I did not run the scripts, and I don't know your risk mix beyond last week's.
- Billing's merge share, and the names to put in the owner column, are missing.
- Nobody has tested the triage rules, the 5-in-a-row threshold or the hand floor.
- Anthropic made Claude and ran one of the cited studies. Kunal, the essay's author, works at an AI lab.
- Before relying on this sheet, have `semmetis-reviewer` check it on a different model.
