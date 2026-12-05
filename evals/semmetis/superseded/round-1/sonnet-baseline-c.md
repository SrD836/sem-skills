# Where humans go in the agent pipeline

## 1. Where the humans go

Rank each kind of work by what a wrong result costs, how hard it is to check, and whether a person must understand it later. The ranking is by C×V, with F as a tiebreaker.

| Kind of work | C×V | Policy |
|---|---|---|
| Billing | 20 (F=4) | A human reads every change and gives approval. Agents propose only. Human-written invariant tests are required. |
| First payment-provider integration | 12 (F=3, new, not sandboxed) | A human reads everything. Use provider test mode only. A human writes the contract and reconciliation tests. This is a one-off project, so give it an explicit time budget (see §3). |
| Admin tool features | 4 (F=3) | The reviewer agent plus CI may merge. Sam samples about 1 per week. Require a short design note, because people will need to understand this code later. |
| Dependency bumps | 3 (F=2) | Auto-merge if human-owned smoke and contract tests pass and the lockfile diff shows only the intended packages. No reading. |
| Marketing copy | 1 | Fully autonomous in the sandbox. Sample monthly. |

The "Hours" column shows what the agents save. It doesn't show what review costs. The roughly 18 hours of billing and payment work is where review effort should go. The rest can run mostly unattended.

Billing also has a bus-factor problem (F=4). If agents write it and no person can explain it, the first incident will be very slow to debug. Require a human-readable design note for every billing change.

## 2. Checks agents must not write or modify

- **Billing invariants.** Examples: a refund never exceeds the amount charged, invoice totals equal the sum of their lines, calls are idempotent, and rounding and currency are handled correctly. Add golden-file invoices from real past data. A human writes or approves these.
- **Payment contract tests** against the provider's sandbox, plus a daily job that reconciles our invoices with the provider's records. A human writes both.
- **The risk classifier.** Compute high, medium or low from paths and diff content, not from the agent's own label. High means billing, payments, auth, migrations, secrets, CI config or lockfiles. Escalate one tier for any change over about 200 lines or touching many files. Last week's 450-line "low" change would have escalated.
- **The checks themselves.** Use CODEOWNERS and branch protection so an agent cannot change the invariant tests, the CI config, the classifier or CODEOWNERS in the same change that relies on them. Otherwise the coder can weaken the test it needs to pass.
- **Mutation testing on billing code.** A tool, not an agent, injects faults and shows whether the tests catch them.
- **Regression tests from the 9 reverts.** For each one, a human decides which check should have caught it and writes that check. Start with the 3 billing reverts.

## 3. Sizing Sam's 300 minutes

A careful read takes 30 minutes, so Sam can do at most 10 per week. Reading all 30 changes would take 15 hours.

| Item | Minutes |
|---|---|
| Daily triage, 5 × 8 min | 40 |
| High-risk deep reads, about 5 × 30 min | 150 |
| Random sample of 3 of 9 medium changes, 15 min each | 45 |
| Random sample of 1–2 low changes, plus any escalated ones | 15 |
| Weekly calibration: reverts, canary results, rubric | 30 |
| Buffer | 20 |

- **Cap high-risk merges at 6 per week.** The rest wait in a queue. Throughput should be limited by human attention, not the other way round.
- **Draw the samples by dice in tooling.** Don't let the agents choose them.
- **The payment integration is the pressure point.** It represents about 8 hours a week of human-equivalent work and doesn't fit in the 150 minutes. Either pause admin features while it runs, or buy a few hours of an outside reviewer.
- **Sam shouldn't be the only billing reviewer.** If one more person can review billing, use them.

## 4. Stopping the rubber stamp

Ten replies in a row were "ok" or similar, and none asked a question or named a change. A reply like that carries no evidence of review.

1. **Make the facts tool-generated.** CI and git produce a section with lines changed, paths touched, tests added, removed or skipped, new dependencies, migrations, and auto-escalations. Today the agents summarize their own work, so they can omit things.
2. **Replace "approve?" with decisions.** Each high-risk item gets options such as `merge`, `hold` or `revert`. The default is `hold`. The parser treats "ok", "continue" and silence as no answer, and high-risk changes never merge on those.
3. **Ask one predictive question per high-risk change.** For example: "What breaks if this is wrong?" Sam's answer is logged. This takes 1–2 minutes and forces engagement.
4. **Seed canaries.** About 1 in 10 high-risk items carries a planted flaw, such as a refund rounding bug or a summary claim that contradicts the tool-generated facts. These are never merged. Tell Sam the programme exists but not when canaries appear. The catch rate is a metric about the process, not a judgment of Sam.
5. **Track the metrics weekly.** Count the share of replies with specifics, deep reads done, canary catch rate, reply latency, and reverts that were visible in the summary. If the canary catch rate is low, you have evidence the human gate isn't working.

## 5. Is Dana right?

No. The claim doesn't follow, for these reasons:

- I can't verify the Wharton study from here. Even taking it as stated, it says AI assistance raises human accuracy. That is humans plus AI, not AI instead of humans. If anything it supports keeping a human in the loop.
- The reviewer is the same model as the coder with a similar prompt. Their errors are strongly correlated, so an approval adds much less than a second independent opinion would. A reviewer that shares the coder's blind spots will approve what the coder got wrong.
- Your own data points the same way. 9 of 120 changes (7.5%) were reverted after the reviewer approved them, and a third of those touched billing, where a wrong result costs the most. That's only the defects that were noticed. You also have no per-category denominators or a no-reviewer baseline, so you can't say how much the reviewer adds.

You can settle this with data. Run seeded defects through both the reviewer agent and Sam and compare catch rates, by risk tier. Until the reviewer's catch rate on billing-style defects matches a human's, treat its approval as a gate for low-risk work only.

## Changes for this week

1. Add CODEOWNERS and branch protection for the billing, payments, CI, test and classifier paths.
2. Ship the path-based classifier with the escalation rule.
3. Set the auto-merge policy per kind of work, as in the table in §1.
4. Replace the summary with the templated version, including the parser change and the `hold` default.
5. Write regression tests for the 9 reverts, billing ones first.
6. Add the 6-per-week high-risk cap and the random sampling.
7. Schedule the first canary for next week and the first calibration review for Friday.
