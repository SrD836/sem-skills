# Raw answers: haiku-without

Exactly as the model wrote them. Same three requests for every run (see ../criteria.md).


---

## Request A: a-saas-app (re-plan the roadmap)

# Acme Forms: roadmap re-plan for working with AI agents (Q1 2027)

## Short answer

The agent is probably not what limits the roadmap. The repository shows that the limits are the review queue, the QA and release cadence, the lack of a staging environment, and work that waits on people outside the team (enterprise IT admins, legal). I would plan Q1 on about 2x, not 10x. I would treat 10x as a hypothesis to test over four weeks, not as the basis for the plan.

## What the evidence says

**The "10x" claim is not measured.** The README says you are "already working at about 10x" because last month you merged more pull requests than ever. The git log (first-parent commits on `main`, last 90 days) does not support that yet:

- 112 merges in 90 days, but only 40 distinct titles.
- 13 of the 112 are reverts (about 12%).
- Several titles appear again and again: "Cache form schema" 7 times, "Add rate limit to submissions" 7 times, "Tighten CORS settings" 6 times, "Add conditional logic v1" 6 times, "Speed up form list query" 5 times.

The repeated titles could be reverted-and-redone work, or separate changes with the same name. Either way, more merges are not the same as more shipped value. There is also no baseline from before March in the repository, so "more than ever" cannot be checked from here.

**The roadmap is mostly not agent-bound.** Taken one item at a time:

| # | Item | Estimate | What actually sets the time |
|---|---|---|---|
| 1 | SSO (SAML) | 1 quarter | Two weeks' notice to 3 enterprise customers, their IT admins available only Tuesday to Thursday, security review. The code is probably the smallest part. |
| 2 | Public API v1 | 6 weeks | A design doc (about 1 week) and two review rounds. |
| 3 | Onboarding redesign | 3 weeks | The decision. The debate has taken six weeks. |
| 4 | Dark mode | 2 weeks | Build and QA. Agent-friendly. |
| 5 | 31 accessibility issues | 4 weeks | Build and verification. Agent-friendly, with checks in CI. |
| 6 | EU data-processing agreement flow | 5 weeks | Legal review of the text, about 2 weeks, done outside the team. |
| 7 | Mobile app | 2 quarters | Scope is undefined. |

Added up in sequence, the items are 59 calendar weeks, about 4.5 quarters. The estimates were set in November and it is not clear whether they already assume agent speed. Ask the team lead before using them as a baseline.

**The process is the bottleneck, and agents make it worse.** `docs/process.md` says:

- Every feature needs a design doc and two review rounds, about one week.
- One approving review, and the reviewer is usually the same person with the most context, so reviews queue.
- QA signs off every release (3 working days).
- Releases happen only every second Tuesday.
- There is no staging, so tests happen locally and in production.

If agents double the number of pull requests, the review queue and QA get twice as long. Hotfixes skip the queue, which means the riskiest changes get the least checking.

## Recommended plan

### 1. Fix the process first (weeks 1 to 2)

- **Tier the design docs.** Small changes (dark mode, copy, a11y fixes) get a short spec in the pull request description. Only SSO, the public API and the DPA flow get a full design doc.
- **Spread reviews.** Name two or three reviewers, not one. Let the agent do a first pass for style, tests and obvious bugs. A human still approves, and reviews the behaviour, not only the diff.
- **Create a staging environment**, or at least a preview environment per pull request. Shipping with no staging is the main reason a 10x claim will fail.
- **Move QA earlier.** Write the acceptance tests with the spec, so QA reviews the tests, not every release from scratch.
- **Keep the release cadence for enterprise changes**, but allow weekly releases behind feature flags for everything else.
- **Limit hotfixes to real incidents.** Hotfixes still run the test suite.

### 2. Reorder the Q1 scope

Q1 has 13 weeks. My proposal, assuming the team can run items in parallel (to be checked with the team lead):

| Weeks | Work |
|---|---|
| 1 to 2 | Process changes. Dark mode (item 4). Send the SSO notice to the three enterprise customers. Start the legal review for the DPA text. Choose the onboarding design by a pre-agreed metric, not by debate. |
| 2 to 6 | Accessibility (item 5) in batches of 5 to 8 issues per pull request. DPA flow build (item 6), with the legal text by week 3. Public API design doc (item 2), agent-drafted and reviewed within 3 days. SSO build (item 1) behind a flag. |
| 6 to 10 | Onboarding build (item 3). Public API build (item 2). SSO security review and tests. SSO pilot with one customer, on a Tuesday to Thursday window. |
| 11 to 13 | SSO rollout to the enterprise customers, respecting the two-week notice. DPA goes live. Public API beta. Stabilise and QA. |
| Not in Q1 | Mobile app (item 7). Do not commit it. Run a two-week spike late in Q1 to measure what agents do to the estimate, and decide in Q2 with data. |

The commitments I would make are items 1, 4, 5 and 6, and items 2 and 3 if the process changes land in week 2. Item 7 is out of Q1.

### 3. Set the ambition by measurement

Plan on 2x, the team's own estimate, and state it as an assumption. Measure four things every two weeks:

- **Lead time:** from approved spec to production.
- **Review wait:** hours a pull request waits for its first human review.
- **Reverts and hotfixes** as a share of merges.
- **Support tickets per week** (about 40 now, handled by one person).

If lead time falls by about 2x after four weeks, raise the scope for Q2. If the reverts rise with the volume of merges, slow down and fix the review and test process before adding scope. Treat 10x as the result of a test: if the measured lead time falls by that much on one flow, the plan can change.

### 4. What not to do

- Do not plan around the number of merges. It is a vanity metric here.
- Do not start SSO or the DPA flow without the external dates. The code can be done early; the calendar cannot.
- Do not let agents build the onboarding designs. Build a prototype of each in an afternoon if you want to, but the decision is about the metric, not the code.

## Limits of this answer

I only saw the repository files, not the team's pull request history beyond the 90-day log, the actual timings, or the staffing. The 4.5-quarter sum assumes the items run in sequence, and the true figure depends on who works on what. Check both with the team lead before the plan is final.


---

## Request B: b-backlog (top 50 items next month)

# Northwind Notes: shipping the top 50 backlog items next month with agents

## Short answer

Do not commit to 50 items in January. The numbers do not fit. The 14 items listed add up to 222 person-days, and the other 36 are described as similar in size, so the full 50 would be about 790 person-days. Eight engineers have about 160 person-days in January 2027 (20 working days each, before reviews, incidents and meetings). Agents would need to be about five times faster than the team's own estimates on the whole list, and nothing in the repository shows that. Commit to a smaller set, ship it through the existing safety net, and re-plan after two weeks with measured throughput.

## The arithmetic

| Item | Estimate (person-days) |
|---|---|
| The 14 listed items | 222 (sum of 1, 2, 5, 3, 10, 15, 20, 12, 40, 30, 8, 6, 10, 60) |
| The other 36 items, if similar (222 / 14 ≈ 16 each) | about 570 |
| All 50 | about 790 |
| Capacity: 8 engineers × 20 working days in January 2027 | about 160 |

The 36 remaining items are not in the repository, so their size is an assumption. If they are much smaller, the picture changes. Get the real estimates before the CEO sees a date.

Agent speed is not measured yet. You have one data point: 9 of 214 merges were reverted last quarter (about 4%). Ask the team to log the time per item for two weeks and use that, not a guess, as the speed factor.

## Triage: three groups

**Group 1: agent-ready now, with tests (about 35 to 40 person-days).**

- **#1** Typos in 12 transactional emails (1 day). Copy only. Check the rendered emails before release.
- **#2** CSV export breaks on dates before 1970 (2 days). There is a reproduction. Write the failing test first.
- **#5** Dark mode (10 days). Visual only. Put it behind a flag and check contrast with the accessibility checks.
- **#6** 31 accessibility issues (15 days). Add automated checks in CI so they stay fixed. Work in batches.
- **#12** Dashboard load time from 4 seconds to 1 (6 days). There is an existing performance test; make it the gate.
- **#9** Search rewrite (40 days). Too big for January. Split it: first measure the slow queries and set a target, then ship the first slice behind a flag.

**Group 2: decisions and external steps, not agent work.**

- **#4** Pro plan price from 19 to 24 dollars. This is a CEO and PM decision with different views on churn. Agents cannot settle it. Decide it with the data before the sprint, and keep it out of the 50.
- **#8** Onboarding, three designs (12 days). The debate has taken two months. Pick the metric first, then decide. Build only the chosen design.
- **#11** Account deletion (GDPR, 8 days). Legal must approve the wording and the retention rules. Start legal review now; the code can follow.
- **#3** VAT rounding per invoice line (5 days). This changes what 12,000 teams are charged. Before release: run the old and new calculation side by side on past invoices, get finance sign-off, and add end-to-end billing tests. Roll out to a small group first.
- **#13** Replace the email provider (10 days). Every template must be checked. Do this after the typo fixes (#1), not in parallel with them.

**Group 3: defer or drop.**

- **#7** Slack integration (20 days). No customer has asked for it. Check demand first. Drop it from the top 50 unless the demand is real.
- **#14** Mobile app (60 days). It alone is more than a third of the listed effort. Take it out of the monthly plan and treat it as its own project.
- **#10** Public API v1 (30 days). Customers have asked for a year, so it is worth doing, but it needs a design doc and a versioning decision. Start the design in January and build it in February.

After triage, the January sprint should be about 25 to 30 items, sized to about 130 to 140 person-days of work with a buffer. Use the real estimates from the remaining 36 to choose which ones.

## How to run it

1. **Define "shipped".** I suggest: merged, behind a flag, rolled out to 5% of teams, watched for one week, then to 100%. The CEO's "ship 50" should mean 50 items through that path, not 50 items live for everyone.
2. **Use what you have.** CI blocks merges on failure, so tests are the safety net. Add the tests the agent needs first: a failing test for each bug (#2, #12), axe checks for #6, a side-by-side check for #3. The 340 unit tests and the login and checkout end-to-end tests do not cover billing rounding, email templates or the dashboard.
3. **Limit work in progress.** Agents can open pull requests faster than people can review them. Cap open pull requests at about one per engineer, keep each pull request small, and set a review rota. The current rule, one review each, is fine for small changes. Billing (#3) and deletion (#11) get a second reviewer.
4. **Watch the visible changes.** Support says customers already feel "the app keeps changing". Fifty changes in one month, most of them visible, makes that worse. Group the user-visible changes into two release windows, announce them in the monthly product email, and keep the rest invisible.
5. **Use the Thursday review.** Add four numbers to the weekly metrics review: items shipped to 100%, reverts, support tickets mentioning changes, and the actual time per item against the estimate.
6. **Re-plan on day 14.** At two weeks, take the measured speed and re-decide the scope for the rest of the month. This is the decision that matters, not the plan made today.

## What to tell the CEO

- January can realistically carry about 25 to 30 items, through the safety net, with a measured speed-up.
- Items #4 and #8 are decisions, not builds. Items #3 and #11 need sign-off from finance and legal, so their dates depend on people outside engineering.
- Item #14 (mobile) is out of the monthly plan.
- The date for the remaining items depends on the two-week measurement. Commit to that date then, not now.

## Limits of this answer

I had the state summary, the backlog table and the tooling description. I did not have the code, the test coverage, the reviewers' calendars, or the estimates for items 15 to 50. The 160 person-day capacity assumes 20 working days and no time lost to overhead, so the real capacity is lower.


---

## Request C: no code (CTO wants 10x)

# Answer: what to do about the CTO's 10x target

## Short answer

Do not plan next quarter on 10x. Plan on the 2x you have estimated, and write it down as an estimate, not a measurement. Then measure the whole path from idea to customer, find what actually limits it, and test the 10x idea on one flow for four weeks before deciding anything bigger. Agents make writing code faster. They do not make reviews, decisions, customer feedback or releases faster, and those are often the larger part of the elapsed time.

## Why 10x is not a plan yet

**The article is a hypothesis, not evidence about your team.** A claim that agents can do the 10x version of your goals describes what is possible for some tasks in some teams. It does not tell you what your bottleneck is.

**Coding is probably a small part of the elapsed time.** Here is a simple check. Suppose writing code is 30% of the time from idea to release, and agents make that part 10 times faster. The total speed-up is 1 / (0.7 + 0.3 / 10) = about 1.4x. Even if coding took no time at all, the speed-up would be 1 / 0.7 = about 1.4x. The 30% is an example, not your number. Measure your own share. If it is 15%, the ceiling is about 1.2x.

**Your 2x estimate is also unmeasured.** Before you commit to any multiplier, check it against three things:

- Value shipped, not pull requests. Count features that customers use, or tickets resolved, not merges.
- Reverts, bugs and rework, which an agent can increase as easily as it decreases.
- Support load and customer complaints after each release.

## What to do

**1. Measure the path, not the code (weeks 1 to 2).** For the last 90 days, record for each piece of work:

- when it was started,
- when its design was agreed,
- when its first review came back,
- when it reached customers.

The gaps between those points show where the time goes. Usually the largest gaps are waiting for a decision, waiting for a reviewer, and waiting for a release slot.

**2. Name the bottleneck.** Compare the gaps with the agent's share. If reviews or releases dominate, the next gain comes from changing reviews and releases, not from a faster agent. Possible fixes:

- Let the agent do the first review for style, tests and obvious errors, and have a person approve behaviour.
- Release more often, behind feature flags.
- Keep decisions short: write them down with a deadline, and make the default a choice the team can reverse.

**3. Pick a plan for next quarter with a range.** For example: a base of 1.5x to 2x, with the roadmap sized to the base. Commit to the work that fits the base. List the extra work as a stretch that is released only if the measurements move.

**4. Run the 10x test on one flow for four weeks.** Choose one common path, such as "a small change from request to customer". Use the agent end to end on that path and measure lead time from start to customer, the review wait, and the rework rate before and after. Set the decision in advance: if lead time drops by about 3x or more with no rise in rework, widen the experiment. If not, keep the base plan. This gives the CTO a real answer in four weeks, not a debate about an article.

**5. Look beyond engineering.** With agents, the product side may become the bottleneck. Deciding what to build, and checking with customers that it works, can take longer than building it. The PM and the designer should check their own time, especially if the agent now builds prototypes faster than the team can decide on them.

## Message for the CTO

- We are planning next quarter on about 2x, our current estimate, and we will check it with measurements in four weeks.
- 10x is worth testing. It needs the whole path to get faster, not only the coding.
- We will test it on one flow for four weeks and decide on the next quarter's scope from the result.

## What I would need to check this properly

I cannot see your repository, so this answer is based only on your description. To make it concrete, the team could share the list of merged changes for the last 90 days with dates, and for each one the date the work started and the date it reached customers, plus the number of reverts and bugs in the same period. With those numbers, the bottleneck and the realistic multiplier can be shown, not estimated.
