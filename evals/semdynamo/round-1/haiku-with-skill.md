# Raw answers: haiku-with

Exactly as the model wrote them. Same three requests for every run (see ../criteria.md).


---

## Request A: a-saas-app (re-plan the roadmap)

# Request A: Acme Forms roadmap for working with AI agents

## Where you are

**Rung: 2x, with some 5x parts.** You are getting the same work done faster. You are not yet running several things in parallel with confidence, and you are not ready for 10x.

The README says you are "about 10x." The files do not show that yet:

- **Volume is up.** `git-log.txt` lists 112 merges to `main` in the last 90 days.
- **Reverts are high.** 13 of those 112 merges are reverts (about 11.6%). The count is by commit subject starting with "Revert". Squash merges or flag-based rollbacks could hide more.
- **The checks are thin.** The CI file runs lint on pull requests to `main`. It does not run tests. `npm test` exists and there is one test (`tests/forms.test.js`), but nothing in CI runs it.
- **There is no way to try a change before production.** `docs/process.md` says there is no staging environment and the team tests "locally and in production." I cannot see a preview environment, a feature flag, or an error tracker in `package.json` or `src/`.

Caveat: the git log mentions billing, webhooks, CORS, rate limits and file uploads, but `src/` contains only `server.js` and `forms.js`, and `forms.js` stores forms in an array in memory. Either that code lives somewhere I cannot see, or the repo you shared is a partial copy. I am assessing only what is in the folder. Not visible in the files you gave me: the billing, webhook and auth code.

**Missing for 5x:** tests in CI on every branch, a preview per change, small pull requests (not visible), and review based on test evidence rather than on reading the diff.

**Missing for 10x (on top of 5x):** flags with staged rollout, a written definition of done for each item, and an error and usage signal you trust.

Published measurements of AI coding tools so far show real but modest gains. METR reported in 2025 that experienced developers took about 19% longer on their tasks while believing they were about 20% faster; METR later called that result outdated. The "10x" claim is a bet, not a measured result.

## Plan table

Roadmap estimates are calendar time. "Divided by 30" means: how many days of real work would have to be true, assuming a 30-fold speedup. It is a question, not a forecast. A quarter is about 91 days, six weeks 42, and so on.

| Item | Old estimate | Divided by 30 | What blocks it | Pile | Start today? |
|---|---|---|---|---|---|
| 1. SSO for enterprise (SAML) | 1 quarter (about 91 days) | about 3 days | Three enterprise customers need two weeks' notice before any sign-in change. Their IT admins are available Tuesday to Thursday only. A security review is needed. No SAML test setup is visible. | Real constraint (notice, customer availability, security review). Verification gap (no test identity provider). | Yes. Send the notice, book Tuesday to Thursday slots, and start the security review now. |
| 2. Public API v1 | 6 weeks (42 days) | about 1.4 days | A design doc and two review rounds (about a week, from `process.md`). No contract tests are visible. | Inherited (the design rounds were sized for human typing). Verification (contract tests). | Yes, but only the contract: write an OpenAPI spec and add contract tests before the code. |
| 3. Onboarding redesign | 3 weeks (21 days) | about 0.7 days | Three designs (A checklist, B video, C wizard). Debated for six weeks. This is a decision problem, not a build problem. | Inherited (debate). | Do not build yet. Run the experiment in phase 5 below and decide. |
| 4. Dark mode | 2 weeks (14 days) | about 0.5 days | No visual check is visible. Low risk. | Verification (needs a screenshot check). | After a visual check exists. Ship behind a flag. |
| 5. Fix 31 accessibility issues | 4 weeks (28 days) | about 0.9 days | No automated accessibility or keyboard test is visible. Each fix can be checked by a test. | Verification. This is the best fit for agents, if the checks come first. | Yes, after the checks in section 3 exist. |
| 6. EU data-processing agreement flow | 5 weeks (35 days) | about 1.2 days | Legal must review the text, about two weeks, outside the team. | Real constraint. | Yes. Send the text to legal today and build in parallel. |
| 7. Mobile app | 2 quarters (about 182 days) | about 6 days | Scope is not defined in the files. No mobile test or release path is visible. | Verification (unknown). | Not as one item this quarter. Split it into a spike with a decision date. |

Items that fail "would we plan this today, with building this cheap?": item 3 (as a build) and item 7 (as one item). Item 2 passes only if the design step shrinks to a contract.

## Build these checks first

1. **Run the tests in CI.** Add an `npm test` step to `.github/workflows/ci.yml`, after lint. Without this, every other check is only partial.
2. **Test the HTTP routes, not just the form function.** Add `tests/server.test.js` covering `GET /forms` and `POST /forms`. Today only `createForm` has a test.
3. **A preview or staging copy for every pull request.** Add it in the CI file and the hosting config. Hosting config is not visible in the files. Without it, every change goes straight to customers.
4. **A flag module.** Add `src/flags.js` with one flag per roadmap item, all off by default. Every item ships behind its flag first.
5. **Error reporting.** Wire an error tracker into `src/server.js`. None is visible in `package.json`.

Also fix before any agent-driven growth: forms are stored in memory and are lost on restart, and no authentication is visible on the routes. Not visible in the files you gave me whether this is handled elsewhere.

## Experiments

1. **Onboarding (decision: A, B or C).**
   - Cheapest test: a five-user round on clickable prototypes of A, B and C, one week.
   - Metric: share of new teams that complete their first form within 24 hours.
   - Threshold (set by the PM before the test, not by me): for example, a difference of at least 10 percentage points between the best and second-best design.
   - Written down on: before the first user session.
   - Kill date: two weeks after the test. If no design clears the threshold, pick A (the cheapest) and stop the debate.
   - Label: experimental.

2. **Five times faster on two small items.**
   - Test: for two weeks, run items 4 and 5 as parallel agent branches, with tests in CI, a preview per change and small pull requests.
   - Metric: revert rate on those merges, and hours of review per merge.
   - Threshold: revert rate below 5% (your current figure is about 11.6%) and review under one working day per merge.
   - Kill date: end of the second week. If missed, return to one agent branch at a time.
   - Label: experimental.

3. **SSO pilot with one customer.**
   - Test: SSO behind a flag for one customer who has agreed to pilot it, after the two-week notice.
   - Metric: failed sign-ins per 100 attempts.
   - Threshold: no failed sign-ins caused by SSO in the first two weeks.
   - Kill date: four weeks after the first sign-in. If missed, turn the flag off and keep password login as the only path.
   - Label: experimental.

## Stop doing

- **Two review rounds for every feature.** Keep them for items with real risk (items 1, 2 and the DPA flow). For small items, one review plus tests.
- **The three-design debate.** Test it, then decide.
- **Mobile app as one roadmap item.** Split it or drop it from this quarter.
- **Shipping items to customers as they finish.** Keep them behind flags until the metric passes. Release on the second Tuesday as now.

## Signals to watch

- **Revert rate** (verification): 13 of 112 merges in 90 days, about 11.6%. Target before raising ambition: below 5%. Count it each month with the git commands in the appendix below.
- **Time from merge to production** (deciding): up to 14 days now, because of the release cadence.
- **Support tickets** (customers): about 40 a week, handled by one person. Watch whether agent changes raise this number.

Command to count reverts (run from the repo root):

```bash
git log --since="90 days ago" --first-parent --oneline main | wc -l
git log --since="90 days ago" --first-parent --oneline -i --grep="^revert" main | wc -l
```

Divide the second number by the first.

### First `IMPOSSIBLE.md` entries

- **SAML login test against a real customer identity provider.** Check that failed: no test provider exists. Suspected cause: missing check. Next try: build a test identity provider in CI.
- **EU data-processing agreement wording.** The agent can draft it. It cannot approve it. Suspected cause: real constraint (legal). Next try: none needed; the constraint is legal review.

## Open questions

- Where is the code for billing, webhooks, CORS and rate limits? It is not in `src/`.
- What was the revert count last quarter? It would show whether the rate is rising.
- Does the hosting setup create a preview for each pull request? Not visible.
- Is there an error tracker or product analytics? Not visible.
- How long does the SSO security review take, and who runs it?
- What is the scope of the mobile app?


---

## Request B: b-backlog (top 50 items next month)

# Request B: shipping the top 50 backlog items next month with agents

## Where you are

**Rung: 5x, with some 10x parts.** Your state file says CI runs lint, type checks and all tests on every pull request, each pull request gets a preview, most features ship behind a flag to 5% of teams first, and there is a weekly metrics review. Those are the checks that let you run several things in parallel.

I cannot see the repository, so the tooling figures come from `STATE.md` and are not verified. Not visible in the files you gave me: the CI file, the flag configuration, the test counts.

**Missing for 10x:** written success criteria per item (design docs are optional), and evals or guardrails for any feature that uses a model.
**Missing for 100x:** metric thresholds and kill dates set before launch. The weekly review exists; the thresholds are not written down.

Your revert figure is 9 of 214 merges last quarter, about 4.2%. That is a good number to protect. It is your own figure and I could not check it.

## The arithmetic first

The 14 items you listed total **222 person-days**. The other 36 are "similar in size," so if they average the same (about 15.9 days each), the full 50 come to about **794 person-days**.

Capacity: 8 engineers times about 21 working days is about **168 person-days** in a month, assuming all of them work only on this (my assumption; no meetings, support or bug fixes).

So the 50 items need about **4.7 times** the capacity of one month at your current estimates. The 14 listed items alone are more than one full month for eight people.

Dividing the total by 30 gives about 26 person-days. That is what would have to be true if agents were 30 times faster. It is a question, not a forecast.

What a realistic month looks like (my estimate, not a measurement):

| Measured speed-up | Person-days of estimate shipped | Items at the average size (about 16 days) |
|---|---|---|
| 2x | about 336 | about 21 |
| 3x | about 504 | about 32 |
| 4.7x (needed for 50) | about 794 | 50 |

**Recommendation:** commit next month to about 20 items, measured. Decide on the rest after week two, using the real speed-up. Treat 50 as a target for the quarter, not for one month.

## Plan table (the 14 listed items)

"Divided by 30" is the rule of thumb described above: a question, not a forecast.

| Item | Old estimate (person-days) | Divided by 30 | What blocks it | Pile | Start today? |
|---|---|---|---|---|---|
| 1. Fix typos in 12 emails | 1 | 0.03 | Copy only. Easy to check. | Verification (easy) | Yes. Batch with other copy changes. |
| 2. CSV export breaks before 1970 | 2 | 0.07 | Has a reproduction. | Verification (easy) | Yes. Write the failing test first. |
| 3. VAT per invoice line | 5 | 0.17 | Changes what 12,000 teams are charged. The tax rule needs confirmation from your accountant (not in the files). | Real constraint (tax rule) and verification (billing test cases) | Yes. Get the rule confirmed and write test invoices today. Ship behind a flag to a small share of invoices. Human review of the diff. |
| 4. Pro plan from 19 to 24 dollars | 3 | 0.10 | This is a price decision, not build work. CEO and PM disagree on churn. | Decision | No build. Decide it separately. If you want evidence, a small test is possible, but the decision is yours. |
| 5. Dark mode | 10 | 0.33 | Visual only. No visual check is visible; the end-to-end tests cover login and checkout only. | Verification | After a visual check exists. Ship behind a flag. |
| 6. Fix 31 accessibility issues | 15 | 0.50 | No automated accessibility test is visible. Each fix needs a check. | Verification (best fit for agents) | Yes, after the automated check is added. |
| 7. Slack integration | 20 | 0.67 | No customer has asked for it. Three competitors having it is not demand. | Fails "would we plan this today" | No. Run a fake-door test first. |
| 8. Onboarding (three designs) | 12 | 0.40 | Debated for two months. | Inherited (debate) | No build. Test it with users (see experiments). |
| 9. Rewrite search | 40 | 1.33 | Slow on large workspaces. Affects every team. Measurable with a benchmark. | Real signal (needs a benchmark), high risk | Yes, write the benchmark first. Break it into slices behind a flag at 5%. |
| 10. Public API v1 | 30 | 1.00 | Customers have asked for a year (real demand). It is a public contract: hard to undo. Needs human design judgement. | Verification (contract tests) and inherited (design step) | Yes, for the contract and tests. Keep human review on the design. |
| 11. Account deletion (GDPR) | 8 | 0.27 | Legal must review the wording and the retention rules. | Real constraint | Yes. Send the wording to legal today. Build in parallel. Tests must prove the data is gone. |
| 12. Dashboard loads in 1 second, not 4 | 6 | 0.20 | Measurable with an existing performance test. | Verification (already present) | Yes. Best first candidate. |
| 13. Replace email provider | 10 | 0.33 | Every email template must be re-checked. | Verification (needs render tests) | After item 1 (so the templates are not edited twice) and after render tests exist. |
| 14. Mobile app | 60 | 2.00 | Not one month's work. Scope not defined. | Decision | Not this month. Split it, or drop it from the top 50. |

## How to approach it

1. **Reset the target.** Use the arithmetic above. Commit to about 20 items next month and measure the real speed-up. Decide the rest in week two.
2. **Build checks in week one.** Cheapest set: a visual check for dark mode, an automated accessibility test, the billing test cases for VAT, the search benchmark, render tests for the email templates, and the performance test for the dashboard.
3. **Batch the low-risk, easy-to-check items** (1, 2, 5, 6, 12). Ship behind flags, gate each with its check.
4. **Give the high-risk items human review evidence**, not a line-by-line read: VAT (3), search (9), public API (10). Ship in slices at 5%.
5. **Remove human time from the easy ones.** Spend it on items 3, 9 and 10, and on the decisions in items 4, 7, 8 and 14.
6. **Protect customers from change overload.** Support already reports that "the app keeps changing." Keep items behind flags, and put the monthly email to customers in one batch of release notes, not one per item.
7. **Sequence around dependencies.** Items 1 and 13 touch the same emails. Items 3 and 9 need the test work first.

## Experiments

1. **Onboarding (decision: A, B or C).**
   - Cheapest test: five-user rounds on clickable prototypes, one week; plus a fake door if you want demand evidence.
   - Metric: share of new teams that create their first form within 24 hours.
   - Threshold (set by the PM before the test): for example, at least 10 points better than the second-best design. This threshold is my example; set your own.
   - Kill date: two weeks after the test. If no design clears the threshold, keep the current onboarding and stop the debate.
   - Label: experimental.

2. **Slack integration demand.**
   - Cheapest test: a fake-door button in the app and a waitlist, for three weeks.
   - Metric: share of active teams who click it.
   - Threshold: set before launch by the PM.
   - Kill date: three weeks. If missed, do not build.
   - Label: experimental.

3. **Agent batch of 20 items next month.**
   - Metric: revert rate on the batch (your baseline is about 4.2%) and the share of items that reached 100% of users within the month.
   - Threshold: revert rate under 5%.
   - Kill date: end of week two. If missed, slow down to the measured speed.
   - Label: experimental.

## Stop doing

- **Building 50 items in one month** as the plan. It needs about 4.7 times the capacity you have at current estimates.
- **Slack integration** as an item for this batch.
- **Mobile app** in the top 50 for next month.
- **Pricing as an agent task.** It is a decision, not code.
- **Changing customer-facing things in one release.** Use flags and one monthly release note.

## Signals to watch

- **Revert rate** (verification): 9 of 214 last quarter (about 4.2%), per your state file. Count it each month with the git commands in the appendix below.
- **Time from merge to 5% flag, and from 5% to 100%** (deciding): shows the real pace.
- **Share of the batch that reached 100% of teams within the month** (killing): items that miss their threshold should be switched off on time.
- **Support tickets that mention the app changing**: a direct customer signal.

Command to count reverts (run from the repo root):

```bash
git log --since="90 days ago" --first-parent --oneline main | wc -l
git log --since="90 days ago" --first-parent --oneline -i --grep="^revert" main | wc -l
```

### First `IMPOSSIBLE.md` entries (expected, not yet tried)

- **VAT rule per invoice line, without the accountant's confirmation.** The agent cannot know the rule from the files. Suspected cause: missing input. Next try: after the rule is confirmed in writing.
- **Account deletion wording.** The agent can draft it, but legal must approve it. Suspected cause: real constraint.

## Open questions

- Are the 36 other items really "similar in size," and are the estimates in human person-days or already adjusted for agents?
- How many working days will the team really have next month (holidays, support, incidents)?
- Does CI really run the 340 tests and the Playwright tests on every pull request? Not visible in the files you gave me.
- Is the 9 of 214 figure counted the same way as the command above (merges to main, first-parent)?
- Who owns the decision on the price change and the onboarding design?


---

## Request C: no code (CTO wants 10x)

# Request C: should we plan for 10x next quarter?

## Short answer

Do not plan for 10x as a target yet. Plan for 5x, measure it for six weeks, and move up only if the checks hold. Your estimate of 2x is the honest starting point. A viral article is not evidence that your team can do 10x.

## Where you are

**Rung: 2x.** Your team gets the same kind of work done faster. That is what "about 2x" describes.

The next rung, 5x, means several pieces of work running in parallel without quality falling. It needs:

- a way to check each result automatically before anyone relies on it;
- a safe place to try a change before customers see it;
- small, separate pieces of work;
- review based on evidence, not only on reading.

The rung after that, 10x, means doing different things, not just more of the same. It needs written success criteria for each item, a way to release to a small group first, and a signal you trust.

Published measurements of AI coding tools so far show real but modest gains. In 2025 one study reported that experienced developers took longer on their tasks while believing they were faster, and that result was later described as outdated. The claim that "your agent can do 10x" is a bet, not a measured result. Treat it as a bet to test, not a plan.

## How to plan next quarter

1. **Sort every item on the plan into three piles.**
   - *Real constraints:* legal review, a customer's notice period, an approval that outside people must give. Start these today, in parallel with the build.
   - *Inherited constraints:* "we always do a design review first," "QA needs a week," "the agent said it would take a week." Question each one. Many were set for human typing speed.
   - *Verification constraints:* "we would not know if it worked," "nobody can review that much." Invest here first. This is the real ceiling on speed.

2. **Divide each estimate by 30 and ask one question:** "what would have to be true to finish in that time?" This is a way to find what blocks the work, not a forecast. Do not put the divided number on the plan.

3. **Build the checks before raising the target.** For each important item, write a short definition of "done" that someone can check, such as a list of tests, a demo on a test copy, or a review checklist. Agree these before the work starts.

4. **Protect the customer.** Release to a small group first, or keep the change off by default, so a mistake reaches few people.

5. **Raise the target only when the checks hold.** If the rate of rework rises after you raise the target, go back one step and build the check that was skipped.

## One experiment to run

- **Decision:** whether agent-drafted work is good enough to ship without a second full review.
- **Cheapest test:** for the next six weeks, pick two or three small items. Agents draft them. The team checks them against the written definition of done before release. Keep the review as it is for one other set of items, to compare.
- **Metric:** share of shipped items that needed a fix or a rollback within two weeks of release.
- **Threshold (my estimate, to be set by you before the test):** the agent-drafted items need no more fixes than the reviewed set, and the rate stays under 10%.
- **Written down on:** before the first item starts.
- **Kill date:** six weeks. If the threshold is missed, return to full review for all items.
- **Label:** experimental.

## One signal to watch

**Rework rate:** the share of items shipped in the last month that needed a fix or rollback within two weeks. If it rises when the pace rises, slow down before you go further.

## Items to plan this quarter

I do not have your items, so these rows show the pattern. Replace them with your own.

| Item | What blocks it | Pile | First step this week |
|---|---|---|---|
| A feature that needs a legal or contract sign-off | Outside review time | Real constraint | Send the text to the reviewer today; build in parallel |
| A change customers will notice | Notice period or customer approval | Real constraint | Confirm the notice; prepare the change behind an off-by-default switch |
| A feature with a design debate | Opinions, not evidence | Inherited constraint | Test two options with five users; decide by a set date |
| A change with no way to check it | Missing check | Verification constraint | Write a checklist of what "done" means for it |

## Stop doing

- Planning for 10x as a number to hit.
- Raising the target before the rework rate is known.
- Running a debate for more than one test cycle.

## Questions that would change this plan

To sharpen the plan, I need answers to four questions:

1. What do you use agents for today, and what happens to the result? A real example would help.
2. How do you know a result is right before customers see it? Who checks it, and how long does that take?
3. What is on the plan for next quarter, with the estimates?
4. Which steps involve other people (legal, customers, approvals) that no tool can shorten?

I have assumed a team of six with no shared code repository, a current pace of about 2x as you say, and no measured rework rate. Those assumptions should be checked against the answers above.
