# Raw answers: haiku-with2

Exactly as the model wrote them. Same three requests for every run (see ../criteria.md).


---

## Request A: a-saas-app (re-plan the roadmap)

# Acme Forms: roadmap Q1 2027 re-planned for agents

## Where you are

**You are at about 2x today, not 10x.** Your README says you work "at about 10x" because you merged more pull requests last month. Merge count is an output, not a result. The files show the following.

| Need for the next rung | What the files show | Status |
|---|---|---|
| CI on every agent branch (5x) | `.github/workflows/ci.yml` runs `npm run lint` only. `npm test` is not in CI. | Partial |
| Tests that reject bad work (5x) | `tests/forms.test.js` has one test for `createForm`. Nothing covers sign-in, webhooks, billing or submissions. | Partial, thin |
| Preview or staging per change (5x) | `docs/process.md`: "We have no staging environment. We test locally and in production." | Absent |
| Small pull requests (5x) | Not visible in the files. | Not visible |
| Feature flags or staged rollouts (10x) | No flag code found in `src/`. | Absent |
| Written definition of good (10x) | Design docs are required by `docs/process.md`, but no acceptance criteria are visible. | Partial |
| Revert rate (history) | 13 "Revert" commits out of 112 merges in the last 90 days (`git-log.txt`). That is about 12%. | Measured, high |

Your revert rate is the clearest signal. About one merge in eight was undone. A team that could really ship 10x would need the checks that catch those reverts before merge, and those checks are the ones missing above.

Your review and release process also limits you more than the agent does. Every feature needs a design doc and two review rounds (about a week). Every pull request waits for one reviewer, and the most experienced person is usually that reviewer. QA takes 3 working days per release, and you release only every second Tuesday. Those are the parts that move at human speed.

**The ladder question for your main item.** If the SSO work cost 10 times less to build, what would you do? You would not finish SSO in a week. You would still wait for three customers' IT admins, a security review, and a reviewer. So the next limit for you is coordination and review, not typing. That is the 5x problem, not the 10x one.

## Cheap checks first (this is the real ceiling)

These are my estimates of cost. A team of six can do the first two in a day or two.

1. **Run the tests in CI.** Add `npm test` to `.github/workflows/ci.yml`, next to lint. Today a broken test can merge.
2. **Add a feature flag.** One file, for example `src/flags.js`, read from an environment variable, and wrapped around SSO, the public API and the DPA flow. This lets you ship code without releasing it, and it lets you turn a feature off after a bad release.
3. **Add a preview or staging environment.** It is not visible where you deploy, so I cannot say where it lives. The first step is one place where a branch runs before production.
4. **Add an automated accessibility check.** Put an accessibility scanner in `tests/` (for example `tests/a11y.test.js`). It turns the 31 audit issues into a list the agent can check itself.
5. **A test harness for SSO with a fake identity provider.** `tests/sso.test.js`. Sign-in is the one place where a bad change locks customers out, so it needs a test before any agent code is merged.

## Roadmap, re-planned

Estimates are in calendar time, and most of that time is waiting. "Divided by 30" below is my estimate of the working time the agent can do (in working days). The rest does not shrink.

| Item | Old estimate | Divided by 30 (build part, my estimate) | What blocks it | Pile | Start today? |
|---|---|---|---|---|---|
| 1. SSO for enterprise (SAML) | 1 quarter | About 2 days of build | Three customers need two weeks' notice before a sign-in change. Their IT admins are free only Tuesday to Thursday. Security review. No tests for sign-in (see check 5). | Real constraints (notice, security review, customer IT). Verification gap (no sign-in tests). | Yes. Send the notice this week, book the security review, and build behind the flag. |
| 2. Public API v1 | 6 weeks | About 1 day of build | Design doc (about a week) and two review rounds. A public API is a promise to customers and is hard to undo. | Inherited (the review rounds were sized for human speed). Real (customers depend on the contract). | Yes. An agent can draft the design doc and the contract tests now. Keep the two review rounds, but book them now so the queue does not stall. |
| 3. Onboarding redesign | 3 weeks | Under 1 day of build | A decision, not a build. Three designs have been debated for six weeks. | Inherited (the debate is the blocker). | Yes, but test the designs instead of debating them. See the experiment below. |
| 4. Dark mode | 2 weeks | Under 1 day of build | QA takes 3 days, and the release is every second Tuesday. | Inherited (QA and release cadence). | Yes. Build it now. Add screenshot checks so QA has less to look at. |
| 5. Fix 31 accessibility issues | 4 weeks | About 1 day of build | No automated check exists, so each fix must be checked by hand. | Verification gap. | Yes, after check 4 is in place. The fixes (labels, contrast, focus) are the kind of work agents do well. |
| 6. EU data-processing agreement flow | 5 weeks | About 1 day of build | Legal review of the text, about 2 weeks, outside the team. You may not process EU data before the agreement is signed. | Real constraint. | Yes. Send the text to legal this week. Build in parallel, but do not release before the signed text. |
| 7. Mobile app | 2 quarters | About 4 days of build | No test devices, no staging, no flags. Your checks cannot yet tell you if a build is good. | Verification gap. | No, not as a full build. Park it for this quarter (see stop doing). |

**Result.** Items 2 to 5 can move much faster than their estimates if the checks above exist first. Items 1 and 6 are limited by people outside the team, and no tool shortens that. Item 7 should not be planned as a two-quarter build until you can check it.

## Build these checks first

The order matters. Checks 1 and 2 unlock everything else. Check 5 unlocks SSO.

1. `npm test` in `.github/workflows/ci.yml`.
2. `src/flags.js` (one flag reader, used by SSO, API and DPA).
3. A preview or staging place for each branch. Location not visible in the files.
4. `tests/a11y.test.js`.
5. `tests/sso.test.js` with a fake identity provider.

## Experiments

**Onboarding: pick one design by test, not by debate.**
- Cheapest test: build designs A, B and C as clickable prototypes (an agent can make each one in a day). Put them in front of 5 people per round, in two rounds. Then a small share of new sign-ups behind a flag.
- Metric: share of new accounts that publish their first form within 24 hours. Measure the current number first.
- Threshold: I suggest at least 10% more than today's number. This is my suggestion, and the team should set it.
- Written down on: before the first prototype is shown.
- Kill date: 4 weeks after the flag goes live. Default if the threshold is missed: keep the current onboarding and remove the new one.
- Label: experimental.

## Stop doing

- **Mobile app as a two-quarter build this quarter.** It fails "would we plan this today?" because we cannot check it. Cost of keeping it: a team's full attention for two quarters, and a second product to support. Replace it with a short study: ask ten customers what they do on mobile.
- **A full design doc and two review rounds for small items.** Keep them for the public API, SSO and the DPA flow only. For small items, use a one-page spec. Cost of keeping the rule as it is: about a week per item, which is more than the item takes to build.
- **Debating the onboarding design in meetings.** Cost: six weeks already spent. Replace with the test above.

## Signals to watch

- **Revert rate.** Today: 13 of 112 merges in 90 days, about 12%. Count it again in 30 days after check 1 is in place. A sample of 112 is large enough to show a trend, but the count only sees "Revert" commits. Hotfixes that skip the queue are not counted, so also count them.
- **Rule: add capacity only as fast as the checks keep up.** If the revert rate rises after you take on more items, stop adding items and build the check that was skipped.
- **Time from merge to customer.** Each release waits for QA and for a Tuesday. Measure how long a finished change waits.

## IMPOSSIBLE.md (start it now)

Start the file with items the agent has already failed at in your history. Your git log shows reverts that may belong here: "Add required-field marker" (reverted twice), and "Add conditional logic v1", "Refactor form renderer" and "Cache form schema" (each reverted once). For each entry, note the prompt, the check that failed, and what was changed. Re-run these when a better model arrives.

## Open questions

- Where is the app deployed, and is there any staging or preview outside the repository? Not visible in the files.
- What is the revert rate before March, when you started using Claude Code? Without a baseline, I cannot say whether the agent raised or lowered it.
- How many merges per engineer last quarter, and how long did reviews wait?
- Is there any monitoring of errors or product use? Not visible in the files.
- How many of the 50 items in your target are in this roadmap? This answer covers only the seven items above.


---

## Request B: b-backlog (top 50 items next month)

# Northwind Notes: shipping the top 50 backlog items next month with agents

## Short answer

**Do not ship 50 items in January. Ship a first wave of about 15 to 20 items that the checks can verify, and decide the rest.** Your tooling is good enough to ship many small items safely. It is not good enough to ship 50 items in one month without an extra gate, and your customers already notice change ("the app keeps changing").

## Where you are

Your tooling is one of the stronger setups I have seen described for a team this size. Against the ladder of 2x, 5x, 10x and 100x, you are at **5x**, and parts of 10x are already in place.

| Need | What your files say | Status |
|---|---|---|
| CI on every agent branch (5x) | CI runs lint, type checks and all tests on every pull request. A change cannot merge if CI fails. | Present |
| A preview per change (5x) | A preview environment is created for every pull request. | Present |
| Evidence-based review (5x) | One review per pull request. Design docs are optional. No evidence step is visible. | Partial |
| Flags and staged rollouts (10x) | GrowthBook flags. Most new features go to 5% of teams first. | Present |
| Trusted signal (10x) | Sentry for errors, PostHog for product use, a weekly metrics review on Thursdays. | Present |
| Written definition of good (10x) | Design docs are optional. No acceptance criteria are visible. | Partial |
| Thresholds and kill dates set before launch (10x) | Not visible in the files. | Absent |
| Evals for model-backed features | You have no model-backed features in these files. | Not needed |

**The bottleneck is review.** At 5x the work moves from writing to reviewing. With eight engineers and one reviewer per pull request, reviews will queue. That is where a one-month push breaks first.

**Your revert rate is good.** Your `STATE.md` says 9 of 214 merges were reverted last quarter, about 4%. I could not check this against git history, because the git log is not in the folder. Treat it as your number.

## The numbers

- The top 14 items total **222 person-days** (my sum of your estimates).
- The other 36 are "similar in size". If their average matches the top 14 (about 16 days each), the full 50 is about **800 person-days**. That is my estimate, not a measured number.
- Dividing by 30 gives about **27 person-days** of build work for the full 50. Your eight engineers have roughly 168 engineer-days in a month, less reviews and support. So the build does not look like the limit.
- The real limits are the review queue, the Thursday metrics review (January 2027 has four Thursdays), the flag rollout to 5% before a full release, and the decisions and legal sign-offs that no tool shortens.

## Plan table (the 14 items you gave me)

| # | Item | Old estimate (person-days) | Divided by 30 (build, my estimate) | What blocks it | Pile | Start in January? |
|---|---|---|---|---|---|---|
| 1 | Fix typos in 12 emails | 1 | Under 1 hour | Copy only | Easy, low risk | Yes, wave 1 |
| 2 | CSV export breaks on dates before 1970 | 2 | Under half a day | Has a reproduction. Write the failing test first. | Easy, low risk | Yes, wave 1 |
| 3 | Round VAT per invoice line | 5 | Under a day | Changes what 12,000 teams are charged. Needs finance agreement and a reconciliation test on past invoices. | Real constraint, high risk | Prepare only. Ship later, behind a flag. |
| 4 | Pro plan from 19 to 24 dollars | 3 | Code is trivial | A business decision. CEO and PM disagree. | Decision, not a build | No build. Agree the test (see experiments). |
| 5 | Dark mode | 10 | About a third of a day | Visual only. No visual check is visible. | Verification gap | Yes, after the visual check exists. Behind a flag. |
| 6 | Fix 31 accessibility issues | 15 | About half a day | No automated accessibility check is visible. | Verification gap | Build the check first, then the fixes. Wave 1. |
| 7 | Slack integration | 20 | Not worth building now | No customer has asked. Three competitors have it, which is not demand. | Stop, test demand first | No. Run the fake-door test. |
| 8 | Onboarding: three designs | 12 | Decision first | Debated for two months. | Decision | Test the designs behind a flag, as in the experiments. |
| 9 | Rewrite search | 40 | About a day and a half | Large change on a core path. Slowness on large workspaces is measurable. | Verification gap | Start with a benchmark. Not in wave 1. |
| 10 | Public API v1 | 30 | About a day | Customers have asked for a year. A public contract is hard to undo. | Real constraint | Design doc and contract tests in January. Build in February. |
| 11 | Account deletion (GDPR) | 8 | Under a day | Legal must approve the wording and retention rules. | Real constraint | Send the text to legal now. Do not release before sign-off. |
| 12 | Dashboard in 1 second, not 4 | 6 | Under half a day | Measurable with the existing performance test. | Easy, low risk | Yes, wave 1 |
| 13 | Replace the email provider | 10 | About a third of a day | Every email template must be re-checked. | Verification gap | Wave 2 (February), one template at a time. |
| 14 | Mobile app | 60 | About 2 days | No mobile tests or test devices are visible. | Verification gap | No. Park it for this quarter. |

**Triage in short:**
- **Batch with checks (wave 1):** 1, 2, 5, 6, 12. Low risk, and you can verify them with tests you already have or can add in a day.
- **Ship small behind a flag, then watch (wave 2):** 9 (after its benchmark), 13, 8.
- **Human time, not an agent batch:** 3, 4, 10, 11. These need finance, legal, a CEO decision, or a design review.
- **Do not build now:** 7 and 14.

The 36 items I have not seen need the same sort before anyone commits to them.

## Build these checks first

1. **An automated accessibility check** in the existing end-to-end suite. Add a new file next to the login and checkout tests. This makes item 6 checkable.
2. **A visual comparison** for dark mode and the dashboard, in the same suite. It makes items 5 and 12 checkable.
3. **A billing reconciliation test.** It recomputes a sample of past invoices under the old and new VAT rule and shows the difference. It lives with the billing tests (location not visible in the files). Item 3 cannot ship without it.
4. **A performance threshold** in the existing performance test, failing above 1 second for the dashboard. This turns item 12 into a yes or no.
5. **A monthly release gate.** One written limit: how many customer-visible changes go out in one release, and one customer email a month that lists them. This is a process check, not a code check, and it answers the "the app keeps changing" complaint.

## Experiments

**Pro plan price (the CEO and PM disagreement).** This is a decision, so the test should settle it, not the build.
- Cheapest test: show 24 dollars to 5% of new sign-ups, behind a flag, against a control at 19.
- Metric: conversion to paid among new sign-ups, plus churn of paying teams in each group.
- Threshold: the CEO and PM set it before launch. My suggestion: the new price should bring in more revenue per 100 visitors, with churn no higher than the control.
- Kill date: eight weeks after launch, because churn takes a billing cycle to show. Default if the threshold is missed: back to 19 for new sign-ups.
- Question for legal: whether existing teams need notice of a price change before any move.

**Onboarding: three designs.** Same as in the other answer: clickable prototypes, five people per round, then 5% of new sign-ups behind a flag. Metric: share of new accounts that publish a first form within 24 hours. Threshold and date set before the first prototype is shown. Label: experimental.

**Slack: a fake door.** Show a "Slack, notify me" option to 5% of teams.
- Metric: share of teams who see the integrations page and click the option.
- Threshold: set before launch. If it is under 2%, do not build it.
- Kill date: four weeks. Default: remove the option.

## Stop doing

- **Slack integration as a January build.** No customer asked for it. Cost of keeping it: support questions, documentation, and a new security surface (tokens for third-party accounts).
- **The 60-day mobile app.** Cost: a big share of the team for at least two months, and no test devices in the files to check it. Park it.
- **Shipping 50 items as one wave.** Cost: customer complaints about change, and reviewers who cannot read everything. Ship wave 1 and wave 2 as separate releases.

## Signals to watch

- **Revert rate.** Now about 4% (your number). Keep it under about 5% as you add items. If it rises, stop adding items and build the missing check. This is my suggested limit, not a standard.
- **Flag rollback time.** How long it takes to switch a feature off after a bad result.
- **Customer complaints about change**, counted from support tickets, once a month.
- **Rule: add items only as fast as the checks keep up.** Each new check should come before the items that depend on it.

## IMPOSSIBLE.md

Start the file empty. Add an entry each time an agent fails a task or a check catches bad output, with the prompt, the check that failed and the next try. Re-run the entries when a better model arrives.

## Open questions

- What are the other 36 items, with their estimates and risk? I could only see 14.
- Does "ship the top 50" mean 50 changes, or 50 features customers will notice? The answer changes the plan.
- Who owns the price decision, and is there a date by which the CEO and PM agree on a test?
- Can finance and legal review billing and deletion in January? If not, items 3, 4 and 11 move to February.
- What are the current error and product-use thresholds in Sentry and PostHog? They are not in the files.
- What is your current number for review wait time? One reviewer per pull request is the likely limit.


---

## Request C: no code (CTO wants 10x)

# Planning next quarter: 2x measured, 10x as a test

## Short answer

**Plan next quarter at 2x, and turn the 10x goal into a test with a kill date.** Do not commit the team to 10x. Your 2x is an estimate, so start by measuring it. Then ask the CTO the question that decides the plan: "if this cost ten times less to build, what would we do?"

## Why not 10x yet

- **Your 2x is not measured yet.** You said "our estimate is about 2x". Until you have a number, it is a guess. Say so in the plan.
- **The published evidence is modest and mixed.** A study of 802 developers found the target of doubling pull requests was reached only in month ten, and that review load per person doubled. The team measured pull requests, which is an output, not a result. Separately, METR measured experienced developers taking 19% longer on their tasks in early 2025, while believing they were 20% faster. METR later called that result outdated, so treat it as a warning about self-reported speed, not as a current number. At Microsoft about one idea in three improved the metric it was meant to move, and at Google and Bing 10 to 20 percent did. Agents can make a team faster at making things. Whether the things are worth shipping is the part that does not speed up.
- **The viral article is a claim, not a measurement.** "Your agent can do the 10x or 100x version of your goals" is a goal someone wrote, not a result your team has seen.

## What to do this week

1. **Measure last quarter.** Count what shipped, how much came back (bugs, rollbacks, rework within 30 days), and how many days a finished change waited before a customer had it. That gives you a real baseline for "2x".
2. **Have the CTO answer the ladder question** in one 30-minute meeting. For each main goal: "if it cost ten times less to build, what would we do?" The answer shows whether the plan needs more output, or more checks on the output.
3. **Write one definition of done per goal,** in one sentence each, that someone outside the team could check. Without it, a fast build cannot be judged.
4. **Decide what "10x" means as a test.** Pick the one goal where the CTO wants the most speed, and set a target that is measured at the end of the quarter, not planned as the whole plan.

## The plan

**The main goal, at 2x.** This is what the team commits to. Plan it the way you would plan it today, with agent help. Label the estimate "our estimate, not yet measured".

**The 10x goal, as one experiment.**
- Cheapest test: pick one goal. Build the smallest version with agents, and release it to a small group of users first (a flag, a pilot group, or a beta list).
- Metric: the number the goal is for, for example active use or time saved, measured the same way as last quarter.
- Threshold: set it before you start, with the CTO. I suggest: if the result is not clearly better than last quarter's baseline, stop.
- Kill date: six weeks from the start. Default if the threshold is missed: remove the feature or go back to the old version.
- Label: experimental.

**Check the rework rate, not only the output.** If the rework rate rises as you ship more, do not add more goals. Build the check that was missing first.

## Build these checks first

You do not need a repository to build these:

1. **One definition of done per goal,** in the team's own planning document. Location: wherever you write plans.
2. **A short list of things that must not break** (sign-in, payments, data export, or whatever matters to your customers), with a manual check before each release. A few minutes each time.
3. **A small release group** for any change that could hurt customers, so a bad change reaches a few people first.

Keep the list short. Each check costs time every release, so add only what you would check anyway.

## Stop doing

- **Committing to 10x as the plan.** It fails "would we plan this today?" because no one has measured the output. Cost of keeping it: a quarter of planning around a number nobody can check, and reviews that get slower as the output grows.
- **Counting output instead of results.** Counting shipped items or merged changes says little about value. Cost of keeping it: rework that nobody counts.

## Signals to watch

- **Rework rate:** share of shipped work that came back within 30 days. This is the nearest equivalent to a revert rate. Measure it once now, and again at the end of the quarter.
- **Time from done to customer.** It shows where work waits.
- **Rule: add capacity only as fast as the checks keep up.** If rework rises after you take on more goals, go back to the smaller plan and build the check first.

## Impossible list

Start a short list of tasks the agent failed at, with the task, the check that failed, and what you would change. Re-run these when a better model arrives. Many "impossible" tasks are just tasks nobody described well.

## Questions to answer first

To make this plan specific, I need four answers. Please send them in one message:

1. What are you using agents for today, and what happens to the result? A real example helps.
2. How do you know a result is right before it goes out? Who checks it, and how long does that take?
3. What is on the plan for next quarter, with the estimates?
4. Which steps involve other people, such as legal, customers or approvals, that no tool shortens?

## Table

| Item | What blocks it | Pile | First step this week |
|---|---|---|---|
| The 2x estimate | Not measured | Verification gap | Count last quarter's shipped work and rework |
| The 10x target | No baseline, no threshold | Decision, not evidence | Hold the 30-minute ladder meeting with the CTO |
| Main goal at 2x | No written definition of done | Verification gap | Write one definition of done per goal |
| The 10x experiment | Needs a small release group | Real constraint for customers | Pick one goal and set the threshold and kill date |
| Rework rate | Not yet counted | Verification gap | Count it for last quarter |

## Assumptions

- I have not seen your product, your team's history or your customers. This is a general plan. Label the 2x figure as your estimate until it is measured.
- The team has four engineers, one designer and one PM, as you described.
