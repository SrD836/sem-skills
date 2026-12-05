I could not check the repository because the working directory is empty. The skill's repo checks don't apply, so this plan rests on the facts you gave me and labels my estimates. The full 24-item list isn't in the message, so I can only plan the four items you named.

## Where you are

**Rung: 2x, with a partial 5x.** This is my estimate from your description, not a measurement.

- Present: about 30 unit tests in CI. That's a real automated check, but I can't see whether CI runs on agent branches or blocks merges.
- Absent: staging, preview environments, feature flags, and a written definition of done.
- Review is manual on every change, so review is the bottleneck. Six people reviewing by hand can absorb only so many agent PRs.

The CTO's claim, 11 weeks to 1 week, is about an 11x compression. Rung 10x needs evals, flags and staged rollouts, and you have none of them. So "all of it in one week" is not supported by what the team can verify today.

## Why the division by 30 is only a starting point

The whole backlog is 11 weeks, or about 55 working days. Divided by 30, that's about 2 days. That is a "what would have to be true?" check, not a forecast. Human review, customer IT work and verification will not shrink by 30.

## Plan table (the four named items)

| Item | Old estimate | Divided by 30 | What blocks it | Pile | Start today? |
|---|---|---|---|---|---|
| SSO for two customers | 2 weeks | About 1/3 day on our side | Customers' IT must configure their identity provider. Auth bugs are high risk and hard to test without staging | Real (customer side) + Verification | Yes: send the two customers the setup steps and a date they can commit to |
| Stripe invoices | 3 weeks | About half a day | Money paths are high risk. Needs Stripe test mode and webhook tests. Possible legal or tax review of invoice wording (unknown) | Verification (+ possible Real) | Yes: set up a Stripe test-mode account and confirm whether invoices need legal review |
| Mobile layout rewrite | 2 weeks | About 1/3 day to write | No visual check and no preview, so every layout must be eyeballed by hand | Verification | Only after a preview or screenshot check exists |
| Email templates | 1 week | About 4 hours | Low risk and easy to check with render snapshots | Inherited (sized for typing speed) | Yes, as the first batch for agents |

For the other 20 items, I need the list to sort them.

## Build these checks first (at most five)

1. **Agent branches run CI and block merge** (`.github/workflows/`, or your CI config). Confirm this is already true; if not, it's the first thing to fix.
2. **One end-to-end booking test** in CI (e.g. `tests/e2e/booking.spec.*`). Right now 30 unit tests can't catch a broken booking flow.
3. **Preview per branch, or a shared staging environment.** Needed before the mobile rewrite and useful for SSO. Place it in your hosting config.
4. **Stripe test-mode tests with webhook fixtures** (`tests/billing/`). Required before invoices.
5. **Email render snapshot tests** (`tests/emails/`). Cheap, and they let agents batch the email work safely.

Feature flags come after these. A simple config file (`src/config/flags.*`) is enough to start.

## Experiments

- **E1: Batch the email templates through agents and measure.** Metric: share of agent PRs merged with minor or no edits. Threshold (my proposal): at least 60% over two weeks. Kill date: two weeks from start. Label: experimental.
- **E2: Measure the baseline before anything else.** Count reverts and hotfixes in `git log` for the last three months. This is the revert rate, and without it no one can say whether agents made things better or worse. If the history is squashed or missing, that's the first thing to fix.

## Stop doing

- Promising a ship date for the whole backlog. Nothing here supports "one week".
- Shipping all 24 items in one release. Limit each release to what customers can absorb, and say in advance what that is.
- Treating the 30-item estimate division as a forecast in front of the CTO.

## Signals to watch

- Revert rate (baseline from E2). If it climbs after you raise the pace, go back a rung and build the checks you skipped.
- Review time per PR, since review is your bottleneck.
- Rule: add capacity only as fast as the checks keep up.

## IMPOSSIBLE.md (start with this template)

```
## <task name>
- Date:
- Prompt given:
- Context given (files, docs):
- What the agent produced:
- Which check failed, and how:
- Re-run when: a new model arrives, or the input/check changes
```

## What I need to firm this up

1. The full 24-item backlog with estimates and which items touch money, auth or customer data.
2. The CI config and `git log` (or the revert count for the last three months).
3. Whether the SSO customers have already been contacted about their IT setup.
4. Whether the repository is available to me, so I can check the CI and test claims directly.
