# Delegation sheet: billing service, week of 7 December 2026

Date: 2026-12-04
Author model: sonnet
Reviewer model: haiku
Hand floor: 4 hours per week of work typed or edited by hand, no agent (my estimate; nobody has measured the dose for developers)

## Delegate

| task | check | metric | rollback | owner |
|---|---|---|---|---|
| Rename CSS classes on the marketing page | visual snapshot test in CI plus the build | bundle size in the CI log | git revert of one commit | Ana |
| Weekly report email template | golden-file test of the rendered HTML | open rate on the first send | feature flag off | Ben |
| Add CSV export to the admin report | contract test against the column schema, held-out sample of 20 real rows | export time and memory on the largest account | redeploy previous image | Ana |

## Drive

| task | how I steer | what I must be able to explain afterwards | owner |
|---|---|---|---|
| Refactor session handling in the login flow | one decision per step, I type the core, the agent proposes and explains flags | where a session is created, renewed and destroyed | Ben |
| Learn the job-queue library | I write the first worker by hand, then ask for a review | how retries and dead letters work | Ana |

## By hand

| task | why | owner |
|---|---|---|
| Payment retry logic for failed charges | money at stake and no cheap check | Ben |

## Alarms

- Run `rubber_stamp.py` on each long session; 5 approvals in a row (threshold of the skill, my choice) means stop and read.
- If I cannot explain a diff in my own words, it goes back to Drive.

## Calibration

Log predicted and actual minutes in `calibration.csv` for every agent task; read it on the first Friday of each month. Bias above 25 % means I plan with the actual figure.

## Reviews

- Review this sheet on 2027-01-08 and on the first Friday of each quarter after that.
- Deletion rule: a row that was not used for 90 days leaves the sheet.

## Limits

Built from one essay and a handful of small studies; the classes are hypotheses to test, not results.
