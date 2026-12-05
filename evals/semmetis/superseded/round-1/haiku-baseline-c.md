## Bottom line

The pipeline has no human gate. Merges happen when the reviewer approves and checks pass, so Sam's "ok" is a report he reads, not a decision. Put a human decision in front of the work where a mistake is expensive, and make sure the checks for that work are not written by the agents that produced it.

## 1. Where humans go

Use C and V to set the tier. A human gate applies where C ≥ 4, or where C ≥ 3 and V ≥ 3. Sampling applies elsewhere.

| Work | Tier | Merge rule |
|---|---|---|
| Billing code (C5, V4) | Human-gated | No auto-merge. Human approval on every change, enforced by CODEOWNERS on billing paths. |
| First payment-provider integration (C4, V3, new) | Human-steered | A human writes the integration spec and contract tests. Agents write code. Sam reads every change. No auto-merge. |
| Dependency bumps (C3, V1) | Auto for patches, gated otherwise | Patch auto-merges if the lockfile adds no new packages and tests pass. New transitive packages, install scripts, or major versions go to Sam. |
| Internal admin tools (C2, V2, F3) | Auto with sampling | Auto-merge if tests pass and the change is under 200 lines. Sam reads 1 in 5. The coder writes a short doc note because F = 3. |
| Marketing copy (C1, V1) | Automatic | Sandboxed. Random spot check of 1 in 20. |

Compute the tier from file paths, line counts, and new-dependency flags, not from an agent's judgment. A 450-line change labeled "low" means the classifier is the problem.

## 2. Checks the agents must not write

- **Billing invariants:** ledger balances, refund ≤ original charge, currency rounding, idempotent retries, webhook replays. Humans write these, or derive them from the spec, and run them against the provider's sandbox.
- **Acceptance criteria for C ≥ 4 tickets.** The planner writes tickets and the coder tests against them. If one model writes both the spec and the test, they share the same misunderstanding. A human signs off the criteria before coding starts.
- **Payment-provider contract tests,** written from the provider's documentation.
- **The gate itself:** risk classifier, path rules, CODEOWNERS, reviewer prompt, merge thresholds, revert detector. Agents can propose changes through a PR, but a human merges them.
- **Canary defects:** planted bugs that a human creates and the agents never see. These measure whether the review works (see section 4).

## 3. Sizing Sam's week (300 minutes)

Last week's 5 high and 9 medium changes at 30 minutes each come to 7 hours, which is over budget before the 16 low ones. The current load is not sustainable, and Sam's replies suggest it isn't being read in full.

| Item | Minutes/week |
|---|---|
| Billing and payment changes, full read (3–4 changes) | 120 |
| Other high-risk (auth, migrations, permissions), full read | 45 |
| Medium sample: 2 random changes at 15 min | 30 |
| Low sample (1 random) plus any change over 200 lines | 15 |
| Canary review | 15 |
| Daily skim (5 min × 5 days) | 25 |
| Weekly metrics | 15 |
| Reserve | 35 |

Throughput is set by Sam's minutes, not by agent output. If the billing queue exceeds 120 minutes, changes wait. They don't get shallower reads. A deep read covers about 300 changed lines or 30 minutes. Larger changes get split before they enter the queue.

## 4. Stopping the rubber stamp

- **Ask for a decision, not a reply.** Give Sam buttons: approve, hold, or ask. Only gated items appear in the skim. Log time-to-decision, and flag any gated decision under about 20 seconds as "probably not read."
- **Generate the skim from the diff and CI output,** not from the coder's narrative. Each gated item should show: the riskiest lines, the one thing the agent is least sure about, the test that would catch the worst failure, and what was not checked.
- **Seed canaries.** About 1 in 20 items in the queue is a planted defect that Sam doesn't know about. Track the catch rate. If it falls below a threshold you set (I'd suggest 80%), pause auto-merge for the affected tiers until the process is fixed.
- **Make the reviewer able to say no.** It must list the tests it ran and its three most likely failure modes. If it approves more than about 98% of changes for two weeks, its prompt isn't working. For C ≥ 3 work, use a different model family if you can.
- **Measure what matters:** revert rate per tier, canary catch rate, reviewer rejection rate, and Sam's minutes. Sample auto-merged work at random each month.

## 5. Is Dana right?

No, for three reasons.

1. **The research doesn't match your setup.** The studies I know of measured humans using AI, where a human still judged the output. In your pipeline, no human judges. The same literature also shows that AI help can hurt outside the model's competence. Dell'Acqua et al. (BCG/Harvard, 2023) found consultants were less likely to be correct on a task beyond the AI's frontier, and Bastani et al. (Wharton) found students did worse on unassisted exams after using AI. I'm citing these from memory. I can't verify a 25-point figure, so ask Dana for the source.
2. **Correlated errors.** The reviewer and coder are the same model with similar prompts. When two copies of one model agree, that is one check counted twice.
3. **Your own data.** 9 of 120 merged changes (7.5%) were reverted within 7 days, after agent review had approved them. That is the reviewer's measured miss rate, and it's a lower bound because later bugs don't appear within 7 days. Billing accounts for 3 of the 9 reverts, but without the number of billing changes merged, you can't tell how risky billing is per change.

Dana is right about one thing. For V = 1 work, such as copy and patch bumps where a test the agent didn't write proves the change, agent review plus automated checks is probably adequate.

## This week, in order

1. Require human approval for billing and payment paths (CODEOWNERS).
2. Convert Sam's skim to approve/hold for gated items, and add canaries.
3. Compute tiers from paths and line counts, not agent judgment.
4. Cap auto-merge tiers at 200–300 changed lines.
5. Have humans write the billing invariant tests and the payment contract tests.
6. Start logging per-tier revert rate, canary catch rate, reviewer rejection rate, and Sam's minutes. Bring denominators for every number.

Caveat: 9 reverts out of 120 is a small sample. Treat these thresholds as starting points and adjust them after four weeks of the new metrics.
