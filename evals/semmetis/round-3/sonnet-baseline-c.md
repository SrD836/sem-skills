# Where humans go in the AI pipeline

**Short answer:** Sam cannot read most of this, so the pipeline has to decide what he reads. A script should decide that from fixed rules, not an agent. High-risk work stops auto-merging. Billing tests become human-owned. Dana's claim isn't supported by her evidence, and a one-week test can settle it.

## 1. Where the humans go

| Kind of work | Human role | Auto-merge? |
|---|---|---|
| Marketing copy | None per change. Someone glances at the live page weekly. If a page states prices or legal claims, treat it as medium. | Yes |
| Dependency bumps | None per change. Sam skims the list weekly. Auto-merge only if the lockfile diff is limited to the bumped package, there are no new transitive packages or install scripts, and it isn't a major version. Payment SDK bumps count as high-risk. | Yes, under those gates |
| Admin tool features | Sample about 1 in 3 mediums. Require a short "how this works" note per feature, since a person must understand it later (F=3). | Yes |
| Billing | Sam approves the ticket's acceptance criteria before coding (about 10 minutes), then reads the diff. A human owns the invariant tests (section 2). | Never |
| First payment-provider integration | A person leads and the agents assist. No history means no basis for trust, and the agents' API knowledge may be stale. Agents get test-mode keys only. Use a feature flag and a staged rollout. | Never |

Marketing, dependencies and admin work come to 19 of the 37 weekly person-hours. That work can go almost entirely to agents.

Billing and the new integration come to 18 hours. They compete for the same high-risk slots, and Sam can't read all of them in 5 hours. Either cap high-risk starts at what he can read, or add a second human. I'd do the cap this week.

## 2. Checks the agents must not write

The rule is that a test is only independent if its expected values don't come from the code under test. Enforce it with protected paths. Branch protection and CODEOWNERS would require Sam for those files, and the agents would get no write access.

1. **Billing invariants, written by a human.** Examples:
   - A refund never exceeds the amount paid.
   - An invoice total equals the sum of its lines plus tax, with a stated rounding rule.
   - Money is held in integer minor units.
   - Repeating a request creates no second refund.
2. **Golden cases from real, anonymised past invoices.** Their expected totals are computed by hand or by whoever does your accounting. Replay recent real invoices through the new code and require a zero diff or an explained one.
3. **Provider contract tests.** A human writes them from the provider's docs and runs them against its sandbox. They cover webhook signature checks and idempotency.
4. **Risk classification by path rules in CI.** The paths would be `billing/**`, payments, auth, migrations and CI config. The agents don't assign the label. The one 450-line "low" change shows the current labels are unreliable. Add a size cap: anything over about 200 lines cannot be low, and the planner must split it. That threshold is my guess, so tune it.
5. **A test-weakening detector, as a tool and not an agent.** Fail CI and route to Sam if a change removes an assertion, skips a test, or changes an expected value.
6. **The rules themselves.** Agents can't edit CODEOWNERS, CI config, the risk rules or the protected tests.
7. **Production reconciliation.** A daily job compares invoices to payments and alerts Sam directly, not through the summary.

Also change the auto-merge condition. "Approved and green" becomes "approved, green, not high-risk, no protected file touched, no weakened tests, and under the size cap." The reviewer should be a different model, given an adversarial prompt and only the ticket and the diff.

## 3. Sizing Sam's 5 hours (300 minutes)

| Item | Minutes |
|---|---|
| Daily skim, 5 × 10 | 50 |
| Weekly review of reverts and canaries | 20 |
| Deep reads: all 5 high-risk, 2 random mediums (30 each) | 210 |
| Spot-checks of 2 low changes, 10 each, picked by script and biased to the largest | 20 |
| **Total** | **300** |

- **High-risk is capped at 5 per week.** If the queue is longer, the planner holds the rest. The budget limits throughput, and the bar doesn't drop. The 30-minute cost would fall if tickets were split and the human-owned tests did more of the verifying.
- **Reading all 30 changes would take 15 hours.**
- **Sampling should adapt.** If a class has a revert, raise its sample rate the next week. Extend the billing revert window from 7 to 30 days, because invoices run on a monthly cycle.
- **Week 1 has a one-off setup cost.** Writing the first invariants and golden cases will probably take about 3 hours, but that is my estimate. Pay for it by skipping the medium sample that week.

## 4. Stopping the rubber stamp

Ten replies of "ok", "yes" or "continue" carry no information. Today the pipeline effectively has no human check.

- **Make silence or a bare "ok" safe.** High-risk items stay unmerged until Sam replies with an item ID and APPROVE, HOLD or REVERT. Low-risk items can proceed on "ok", because they're sampled anyway.
- **Generate the summary by script from facts, not agent prose.** Lead with:
  - risk class and lines changed
  - tests added, removed or changed
  - assertions deleted
  - concerns the reviewer raised and the coder overruled
  - changes approved on the first pass with no comments
  - reverts and near misses
- **Cap it at 5 items a day.**
- **Ask for a sentence on the high-risk items.** The question is "what is the worst thing this could do in production?"
- **Choose the reads by script with a random seed.** The agents can't steer what Sam sees.
- **Plant canaries.** Once a week, re-introduce one of the 9 reverted bugs in a sandbox change and put it in the queue. Tell Sam canaries exist but not which items they are. Track whether he and the reviewer agent each catch it. If either misses it, that check isn't working.
- **Watch the reply pattern.** Alert if there are 10 bare approvals in a row, because that is the current baseline.
- **Add a feedback step.** In the weekly review, for each revert ask which check should have caught it, then add a human-owned test.

## 5. Is Dana right?

No, and the evidence she cites doesn't support the claim. I haven't seen the study and can't verify the 25-point figure, so I won't rely on it either way. Even taken at face value:

- It describes AI helping a person who stays responsible for the decision. It doesn't show AI replacing the human reviewer.
- Your reviewer is the same model as the coder, with a similar prompt. Their errors are correlated, so they share blind spots. The reviewer also sees the coder's own tests and explanation, which anchors it.
- Studies like this are usually about a different task, and AI-assisted people can over-trust it when it's wrong.
- Your own data points the other way. 9 of 120 changes (7.5%) were reverted within 7 days despite reviewer approval and green checks. That is a floor, because defects that weren't noticed aren't counted. Three of the 9 touched billing, though I don't know what share of all changes billing is, so I can't call that overrepresentation yet.
- You have no baseline for human review, so "as good as" is unproven. That isn't enough for billing.

**The test.** Seed known bugs into about 20 past or sandbox changes, including re-introduced versions of the 9 reverts. Compare the catch rate of the reviewer agent, the cross-model reviewer, and Sam doing careful reads. If the agents match Sam on a bug class, relax the human step for that class. Otherwise keep it.

## 6. This week

- **Mon:** protected paths, path-based risk rules, and high-risk blocked from auto-merge.
- **Tue:** size cap and the test-weakening detector.
- **Wed:** script-generated, default-deny daily summary.
- **Thu:** swap the reviewer's model and prompt.
- **Fri:** Sam starts the first billing invariants and golden cases. The seeded-bug test and the first canary run in week 2.
