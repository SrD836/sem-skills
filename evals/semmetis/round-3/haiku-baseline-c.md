## Short answer

Agents should keep producing changes, but the pipeline's human gate should move. Sam shouldn't skim everything. He should read a small, fixed set of high-consequence items closely, and the checks for those items should be written by people. Dana's claim doesn't hold for your situation. Your own revert data already shows the reviewer missing things.

## 1. Where humans go

Assign each change a tier from the C and V scores. Use deterministic rules for the tier, not the planner's or reviewer's label. Rules can only escalate a tier, never lower it.

| Kind of work | C / V | Policy | Human touch |
|---|---|---|---|
| Marketing page copy | 1 / 1 | Auto-merge after reviewer and automated checks (links, spelling, brand terms). Sandboxed, so keep it. | Random 1-in-10 spot check |
| Admin tool features | 2 / 2 | Auto-merge after reviewer. Any change touching auth, roles or permissions escalates to the billing-style gate. | Random 1-in-5 spot check, 15 min |
| Dependency bumps | 3 / 1 | Patch and minor bumps auto-merge if tests pass and the lockfile diff shows no new install scripts, native code or publisher change. Major bumps need a human read. | Major bumps only, about 15 min each |
| Payment provider, first integration | 4 / 3 | Human approves the design before coding starts. Human writes the contract tests. Sandbox keys only until a human signs off go-live. | Design read once, then every change read |
| Billing (invoices, refunds) | 5 / 4 | Human writes the invariant tests. Every change is read. Batch size capped so each change is small enough to read. | Every change, 30 min |

Also: for F ≥ 3 (billing, payments, admin), require a short design note per change linked to the ticket. That serves future readers and doesn't add review load now.

## 2. Checks agents must not write

- **Billing and payment invariants**: refund ≤ original charge, no double charge under retry, idempotency keys, currency rounding, webhook signature verification and replay handling. Write these from the spec and the provider's docs, not from the code.
- **Reconciliation against external truth**: compare outputs to the provider's sandbox ledger or a human-built fixture set. An agent-built fixture can encode the agent's own misreading, and the test will pass.
- **Permission and auth tests** for admin features.
- **The gate itself**: CI config, auto-merge rules, the risk classifier, the reviewer prompt, CODEOWNERS. Agents may propose changes to these, but a human must merge them. Otherwise an agent can loosen its own check.
- **Seeded-defect canaries**: a human plants known bugs in the review stream (see section 4).
- **Ticket acceptance criteria for tiers 3 and 4**: a 10-line spec is a 5-minute read and sets what every later check tests. A diff read costs 30 minutes.

Agents can write everything else, including tests for tiers 1 and 2. But add mutation testing on changed lines, run by a gate agents can't edit. If the tests still pass with the logic mutated, the tests are weak.

## 3. Sizing Sam's week (300 minutes)

Last week's load was never reviewable: 14 changes rated high or medium at 30 minutes each is 7 hours, before the 16 low ones. Set a budget and let the queue enforce it:

| Activity | Minutes/week | Covers |
|---|---|---|
| Deep reads, 30 min each, cap 6 | 180 | All tier-4 and tier-5 changes, plus any high-risk flag |
| Targeted reads, 15 min each, cap 4 | 60 | Medium-risk samples, any change over 300 lines, major dependency bumps |
| Spot checks | 30 | Random sample across tiers 1 and 2 |
| Triage, reverts, incidents | 30 | Overhead |

If tier-4 or tier-5 work arrives faster than six deep reads a week, it waits in the queue. Don't let it merge faster than Sam reads. The queue is the throttle.

Note that the 450-line change was labeled low. Size is a risk factor on its own. Cap agent changes at about 300 lines, and split anything larger.

## 4. Stopping the skim from being a rubber stamp

Sam's last ten replies ("ok", "continue", "go on") approve nothing specific. Treat them as no decision. Changes that need approval should not merge on a summary reply.

- **Gate tier-4 and tier-5 merges on a per-item approval action**, recorded against the diff, not on a reply to the daily summary. Log time-on-item. Flag any approval under 2 minutes for a 30-minute item.
- **Make the summary surface the one specific check per item**: the claim, the test or line that proves it, and the reviewer's least-confident point. Don't use a 30-item digest.
- **Plant known-bad changes** at roughly one per two weeks, into both the reviewer's queue and Sam's. Track catch rates. An approval rate near 100% is itself a warning sign.
- **Track what matters**: reverts by which gate missed them, approval rate, rejection rate, and reverts that came from items marked approved.

## 5. Is Dana right?

No, not as stated, for three reasons.

1. **The study doesn't match the claim.** I can't verify the 25-point figure from here, so check the paper. The best-known study on this (the BCG and Harvard "jagged frontier" work) found AI help improved results inside the model's capability and reduced accuracy on tasks just outside it. Its humans were decision-makers using AI. Your setup has an AI checking AI, which is a different thing.
2. **Independence matters, and you don't have it.** Same model and similar prompt means correlated blind spots. The reviewer is likely to miss what the coder got wrong. Reduce the correlation: use a different model family for the reviewer, and don't show the reviewer the coder's justification, only the ticket and the diff.
3. **Your own data says otherwise.** Nine of 120 merged changes were reverted within 7 days, with the reviewer already approving them. That is the measured failure rate of your current agent review.

To settle it, run a four-week test: seed 20 known defects (mixed billing and admin), and measure the reviewer's catch rate against Sam's under his real time budget. Expect the reviewer to be acceptable for tiers 1 and 2 and not for tier 5.

## 6. This week

1. Classify the nine reverts by which gate missed each one. Get the denominator too: how many billing changes merged in those four weeks.
2. Turn on the tier rules and escalate-only classifier. Set the 300-line cap.
3. Put the gate config, reviewer prompt and CODEOWNERS under human ownership.
4. Cap tier-5 work at six changes a week, with the queue enforcing it.
5. Switch Sam's approvals for tiers 4 and 5 to per-item actions.
6. Have a human write the billing invariant tests before the next billing change merges.
7. Plant the first seeded defect within two weeks.

Assumption: I don't know how many changes of each kind merge per week, so the caps above are starting points to tune after two weeks of data.
