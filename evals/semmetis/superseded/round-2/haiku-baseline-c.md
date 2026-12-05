## Short answers

1. **Humans go where a wrong result is expensive and hard to check: billing, money movement, and the first use of a new payment provider.** Everything else gets automated gates plus sampling.
2. **Agents must not write the tests, specs, or gates that judge billing and provider work, and must not edit the pipeline that judges them.**
3. **Size Sam's reading by risk tier and a fixed hour budget, not by the number of changes.** Changes beyond the budget wait in a queue.
4. **Stop the daily skim from being a rubber stamp by sending him fewer, specific decisions, planting known-bad changes to check that he catches them, and removing the "continue" and "go on" approvals.**
5. **Dana is not right.** Her figure is not one I can verify, and the study it resembles measured something different. Your own data contradicts the claim.

## Where humans go

Use the table's C (cost of a wrong result) and V (how hard it is to check without trusting an agent) to set tiers. The product C×V ranks the work: billing 20, first payment integration 12, internal admin 4, dependency bumps 3, marketing copy 1.

| Tier | Work | Autonomy | Human involvement |
|---|---|---|---|
| 0 | Marketing copy (sandboxed, C1 V1) | Auto-merge after automated checks | Random 1-in-20 spot check |
| 0 | Dependency bumps, minor/patch only (C3 V1) | Auto-merge if the test suite passes and the lockfile diff is clean | Major versions go to Tier 2 |
| 1 | Internal admin features under about 150 lines, no permission or data-access changes (C2 V2) | Auto-merge after reviewer and checks | Sample 1 in 10 |
| 1 | Admin changes touching permissions, data access, or migrations | Hold until Sam approves | 10–15 min read of the evidence pack |
| 2 | Billing (C5 V4), first payment integration (C4 V3), anything that moves money, deletes data, or changes auth | Human-owned acceptance criteria and tests; Sam approves before merge | Full read, about 30–35 min |

Make the routing deterministic: classify by path and diff size (for example `billing/**`, `payments/**`, migrations, and any change over 200 lines). Do not let the agent's own label decide. Your 450-line "low" change would have been routed to Tier 2 by size alone.

Billing has 3 of 9 reverts. You don't yet know its share of merges, so pull that number before deciding whether billing is riskier per change or just bigger.

The first payment integration is the case to be strictest about. Nothing is known about it yet, so every merge in that work is Tier 2 until it has passed a few cycles.

## Checks agents must not write

1. **Billing invariants and property tests**: refund ≤ captured amount, no double refund, idempotency keys, currency and rounding rules, ledger balance. Humans write these in a path the coder cannot edit (CODEOWNERS plus branch protection). An agent that writes the code and its own tests only proves the code matches its own reading of the ticket.
2. **Provider contract tests**: written by a human from the provider's documentation and run against the provider's test mode, with the recorded output attached to the change.
3. **Acceptance criteria for Tier 2 tickets**: the planner can draft them, but a human signs off. The spec is where a wrong result gets decided.
4. **The gates themselves**: the risk router, auto-merge config, CI config, branch protection, and the reviewer prompt. An agent must not change the rules that judge its own work. Those changes go to Sam.
5. **Seeded-defect bank**: the known-bad changes described below. The coder and reviewer never see it.

Add a cheap automated check: flag any change that deletes or weakens an existing assertion, or edits a test that is not in its own ticket.

## Sizing Sam's week (5 hours)

- **Tier 2 deep reads: 2.5 h**, about 4–5 changes at 30–35 minutes each. Last week's 5 high-risk changes almost fit this budget. Anything beyond it waits in the queue. The queue is the control, not Sam's willingness to read more.
- **Tier 1 reads: 1 h**, about 6–8 quick reads at 10 minutes each.
- **Sampling and seeded-defect checks: 1 h.**
- **Daily decision list: 0.5 h** (about 5 minutes a day).

That adds to 5 hours with no slack. If the budget overflows, the answer is fewer Tier 2 merges, not longer reads.

To shrink each deep read, the pipeline should generate an evidence pack for each change (the agent's summary is not enough):
- the diff stat and the list of paths touched
- which tests were added or changed, and the assertion deltas
- a checklist of the billing invariants, each marked pass, fail, or not covered
- the reviewer's findings and what it did not check

Build this with scripts, not with LLM prose.

## Stopping the rubber stamp

Seven of Sam's last ten replies were "ok" or "yes", and "continue" and "go on" are not decisions. The pattern is that he is approving a process, not reviewing work.

- **Send decisions, not a summary.** At most five items a day, each with a question, the agent's recommendation, and the evidence to check. Everything else auto-merges and appears in a log he can audit when he chooses.
- **Make approval specific.** Replies are `approve`, `reject`, or `ask: <question>`. For Tier 2, a bare "ok" is treated as no reply, so the change waits.
- **Plant known-bad changes.** Put one seeded defect, taken from your past reverts, into roughly every 15–20 review items. Seeded defects go into a review queue on a branch that never merges. Publish Sam's catch rate weekly. If he misses them, the process is failing, and you learn it without a production incident.
- **Replace standing approvals with explicit rules.** Write down: "Tier 0 and 1 proceed unless blocked by a deadline; Tier 2 waits." Retire "continue" and "go on" as approvals.
- **Track four numbers weekly:** seeded-defect catch rate, time to decision, revert rate by tier, and how many Tier 2 items sat in the queue.

## Is Dana right?

No, for three reasons.

1. **The figure doesn't match the study.** The best-known study on AI assistance (Dell'Acqua and colleagues, with Mollick among the authors) found that AI helped people on tasks inside the model's competence and hurt them on tasks outside it. I can't verify the 25-point number, and it was about humans using AI, not AI checking AI.
2. **Same-model review is not independent.** The reviewer shares the coder's model and a similar prompt, so it tends to agree with the same reasoning and miss the same mistakes. That is a correlated blind spot, not two independent checks.
3. **Your data already shows the reviewer failing.** Nine of 120 merged changes were reverted within 7 days. Each passed both the agent review and the automatic checks. That is a lower bound on misses, since bugs found after 7 days are not counted, and the reverts are not labelled by tier.

The test is simple. For four weeks, have Sam or a human reviewer independently read a random sample of agent-approved changes and compare the miss rate with the reviewer agent's. Diversify the reviewer too: use a different model or an adversarial prompt, and add execution-based checks such as property tests, mutation testing, and replaying recorded production inputs. Those catch more than another model reading the same diff.

## Change this week

1. Add path and size routing with the three tiers above, and stop using the agent's risk label.
2. Move billing and payment-provider tests and acceptance criteria to human-owned paths, enforced with CODEOWNERS.
3. Cap Tier 2 at about five merges a week.
4. Generate the evidence pack with scripts.
5. Replace the daily summary with at most five decisions, and remove "continue" and "go on" as approvals.
6. Start planting seeded defects and reporting Sam's catch rate.
7. Pull the billing share of merges and the reverts by tier. The sample is small (9 reverts), so treat any rate as uncertain until you have more weeks.
