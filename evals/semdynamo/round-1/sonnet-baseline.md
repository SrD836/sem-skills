# Raw answers: sonnet-without

Exactly as the model wrote them. Same three requests for every run (see ../criteria.md).


---

## Request A: a-saas-app (re-plan the roadmap)

# Acme Forms: re-planning Q1 2027 for work with AI agents

## Short answer

You can be considerably more ambitious on the parts of the roadmap that are limited by build effort, and you cannot be more ambitious on the parts limited by other people's calendars. The roadmap's estimates are calendar time, and most of that calendar is not coding. That is why "10x" does not carry over from pull-request counts to the roadmap, and why the agent seems "only good for small stuff". I think the small-stuff ceiling is mostly your setup, not the agent. That is an inference from the files, since I cannot see your sessions or prompts.

Plan on this (roadmap numbers): items 5, 4 and 3 compress a lot, items 2 and 6 compress partly, item 1 (SSO) hardly moves, and item 7 (mobile) needs a discovery step before it is a commitment.

## 1. What the project files say about the "10x" claim

- The git log (`git log --since="90 days ago" --first-parent main`) shows 20 merges in 90 days, which is about 1.5 a week for six engineers. That is not a high absolute number.
- Only 13 distinct titles appear among those 20 merges. Seven are repeats of an earlier title: "Tighten CORS settings" three times (#1298, #1300, #1309), and "Add rate limit to submissions", "Rename 'responses' to 'submissions'", "Bump express to 4.19.2", "Fix timezone bug in submission list" and "Add keyboard shortcut for save" twice each. I only see titles, not diffs, so some may be legitimate follow-ups. Identical titles do suggest the same change being redone or re-merged, which is a known agent failure pattern when nothing verifies the first attempt.
- So "merged more pull requests than ever" counts rework as output. The README gives no pre-March baseline, so I cannot compute a multiplier at all. I would not tell anyone the team is at 10x, or at 2x, on this evidence.
- Verification is thin. CI (`.github/workflows/ci.yml`) runs only `npm run lint`. The `npm test` suite in the folder is one file with one test, and CI never runs it. A green check therefore says almost nothing about behaviour. Agents are only safe on big changes when something other than a human reading the diff can say "this still works".
- The process in `docs/process.md` is the real clock: a design doc and two review rounds (about a week) before code, one human review per PR with reviews queueing behind the person with the most context, 3 working days of QA sign-off, releases every second Tuesday only, and no staging environment. Anything finished just after a release waits up to two weeks. Q1 has 13 weeks, so only about 6 or 7 release windows.

If the throughput limit is review, QA and release cadence, making code faster produces more waiting work, not more shipped work.

## 2. Re-plan, item by item

I split each estimate into build effort (which agents compress) and waits (which they do not). The new durations are my estimates, not measurements. Re-estimate after the pilot in weeks 1 to 3.

| # | Item | Original | What really binds it | Re-plan |
|---|---|---|---|---|
| 5 | 31 accessibility issues | 4 weeks | Nothing external. Mechanical, repetitive, checkable. | Start first, as the pilot. Add an automated accessibility check (for example axe) to CI so the agent can verify itself. Likely 1 to 1.5 weeks including review. |
| 4 | Dark mode | 2 weeks | Visual verification, shares colour tokens with the contrast fixes. | Do it right after or with item 5 so contrast is fixed once. Ship behind a flag with screenshots attached to the PR. About 1 week. |
| 3 | Onboarding redesign | 3 weeks | Not build effort. It has been debated for six weeks with three owners backing three designs. | The agent can build all three (checklist, video, wizard) as prototypes in a few days, so the debate can be about something real. Name one decider, set a one-week deadline, and decide on the prototypes (or on a small test if you have the traffic and analytics, which I cannot see). Then build the winner. About 2 weeks total. |
| 2 | Public API v1 | 6 weeks | The contract is a one-way door: once customers integrate, you cannot easily change it. The design doc and two review rounds are the right place for human attention. | Let the agent draft the design doc and OpenAPI spec in days, but keep the human review rounds. Require contract tests before implementation. About 3 to 4 weeks, then a beta with a few customers. |
| 6 | DPA flow for EU customers | 5 weeks | Legal review of about 2 weeks, outside the team. EU customers need a signed DPA before you process their data, so this is compliance work, not a feature to rush. | Send the text to legal in week 1 and build the flow in parallel with placeholder copy. Drop in approved text when it arrives. About 3 to 4 weeks elapsed. Human review of the data handling, not only the code. |
| 1 | SSO (SAML) | 1 quarter | Almost entirely outside the code: security review, customers asking for two weeks' notice on any sign-in change, and their IT admins available Tuesday to Thursday. | Build time shrinks, but the finish date barely moves. The gain is starting every external clock on day 1 (below). Auth is the area where a human security review is non-negotiable. |
| 7 | Mobile app | 2 quarters | Unknown scope, app store accounts and review, and no tests, staging or CI to verify a second platform. | Not a Q1 commitment. Spend 1 to 2 weeks on an agent-built thin prototype to decide the approach (installable web app versus cross-platform shell versus native) and to get a real estimate. Commit later. |

### SSO: start the clocks in week 1

1. Week 1: tell the three enterprise customers now, because the two-week notice period starts when you tell them, and book their admin slots on Wednesdays or Thursdays. Cutovers do not need to wait for a release Tuesday if SSO is behind a per-customer flag.
2. Weeks 1 to 2: security review of the design, before the build.
3. Weeks 2 to 4: build behind the flag. Test against a sandbox identity provider, not production.
4. Roughly weeks 5 to 7: first customer live. Remaining two as their notice and admin availability allow. Five more are in the pipeline, so write the setup runbook once.

## 3. The changes that make the ambition possible

These come before the feature work, because they decide whether agents can safely do large things.

1. Run `npm test` in CI and add tests around the areas you are about to change (characterization tests the agent can write, which a human reviews). Without this, every large agent change is an unverified bet.
2. Create a staging or preview environment. "Test locally and in production" caps how big a change anyone should merge, with or without agents.
3. Tier the process by risk. Keep the design doc for the API, SSO and the DPA flow. Drop it for the accessibility fixes and dark mode.
4. Fix the review bottleneck. Let an agent do a first review pass, keep a human approver, and spread context so one person is not the gate. Auth, billing and data-handling code always get a human reviewer who understands them.
5. Decouple deploy from release with feature flags, and ask whether the 3-day QA sign-off can be mostly automated. This is a team decision, but the biweekly cadence is currently a larger limit than coding speed.
6. Write a short repo guide for the agent (commands, conventions, where tests live) so it stops redoing work.

## 4. Suggested shape of the quarter

- Weeks 1 to 2: the foundation changes from section 3 (tests in CI, preview environment, repo guide); kick off SSO notices and security review, send DPA text to legal, name the onboarding decider; start accessibility; prototype the three onboarding variants.
- Weeks 3 to 6: onboarding winner, dark mode, DPA flow, API design and build. First SSO customer prepared.
- Weeks 7 to 10: API beta, remaining SSO customers, mobile discovery.
- Weeks 11 to 13: buffer, hardening and the next-quarter plan.

I would not fill the freed capacity with more features. Spend it on the verification and process changes above and on slack, because review and release limits mean extra output queues up.

## 5. How to check the plan is working

After week 4, measure: time from "work started" to "in production", merges per release, share of merges that repeat or revert earlier work, and time PRs wait for review. If lead time falls and the repeat rate does not rise, expand the ambition. If merges rise but lead time does not, the bottleneck is still the process.

## What I could not see

The baseline before March; whether there is test coverage outside the folder you shared (the sample has one test and the server and forms code look like a stub); whether you have product analytics for an onboarding test; and what "only good for small stuff" looked like in practice. The last one is the most useful to dig into, because the answer is probably in the prompts and the checks around them.


---

## Request B: b-backlog (top 50 items next month)

# Northwind Notes: approaching "top 50 backlog items next month"

## Short answer

Your tooling is a good base for agents (340 unit tests, end-to-end tests on login and checkout, CI that blocks merges, a preview environment per PR, feature flags, Sentry, PostHog). So the question is not whether agents can do this work safely. The problem is that the target as stated is not a good goal, for three reasons:

1. Volume: the backlog is larger than your review capacity, even with agents.
2. Nature: about half of the 14 items are limited by decisions, legal review or business value, not by coding.
3. Users: your customers already say "the app keeps changing", and 50 shipped changes in a month, many of them visible, would make that worse.

My recommendation: do not commit to "50 shipped". Triage all 50 into lanes, ship the verifiable lane at full speed, run the gated lanes in parallel with their sign-offs started on day 1, and agree with the CEO on what "shipped" means. My forecast is below, with its assumptions.

## 1. The arithmetic

- The 14 items you listed total 222 person-days of estimate (1+2+5+3+10+15+20+12+40+30+8+6+10+60). The median item is 10 days, the mean about 16, skewed by three big items (search 40, API 30, mobile 60 at the top end).
- If the other 36 are "similar in size", the 50 total about 580 person-days (using the median) to about 790 (using the mean).
- Eight engineers working a month is roughly 160 person-days, before reviews, meetings and incidents. So the target needs the agent to compress the human estimates by roughly 3.5x to 5x across the board, in one month.
- Review is the tighter limit. Last quarter you merged 214 PRs, about 71 a month, with one review each and 9 reverts (4.2%). If each item takes 2 to 4 PRs (my assumption), 50 items means 100 to 200 PRs in a month, which is 1.4x to 2.8x your recent rate, all needing a human reviewer. At the same revert rate that is roughly 4 to 8 reverts, and the expensive ones would be in billing and data handling.
- The flag rollout is also a clock. Features go to 5% of teams first, and you review metrics on Thursdays. A month has about four Thursdays, so anything not live at 5% by about week 2 or 3 cannot reach 100% inside the month with a normal ramp.

Agents compress coding, not decisions, legal review, rollout observation or the number of reviews a person can do properly.

## 2. Triage of the 14 known items

| Lane | Items | Why | How agents are used |
|---|---|---|---|
| A. Ship now: verifiable and reversible | 1 typos (1 day), 2 CSV date bug (2), 6 accessibility (15), 12 dashboard speed (6), 5 dark mode (10), 13 email provider (10) | Each has an objective check or a clear spec: a reproduction, an accessibility checker, the existing performance test (4s to 1s), screenshots on the preview environment. | Agent writes a failing test or reproduction first, then the fix, then a PR with evidence. Flags and Sentry watch the rollout. |
| B. Build now, ship behind a sign-off | 3 VAT rounding (5), 11 account deletion (8) | Both need people outside engineering. Billing affects what 12,000 teams are charged. Deletion is irreversible and legal must review wording and retention rules. | Build in parallel while the sign-off runs. Do not merge to production before it arrives. |
| C. A decision is needed first | 4 Pro price 19 to 24 dollars (3), 8 onboarding designs (12), 7 Slack integration (20) | The blocker is not engineering. The price rise is +26% and the CEO and PM disagree. Onboarding has been debated for two months. Slack has been requested by no customer, only matched by competitors. | The agent builds options or gathers evidence, and people decide. |
| D. Big and not a one-month item | 9 search rewrite (40), 10 public API (30), 14 mobile app (60) | Large, with contracts or platforms that are costly to change. | Start design now. Plan phases. Do not promise completion in a month. |

Notes on specific items:

- **Items 1 and 13 touch the same email templates.** Do the typo fix first, so the provider migration re-checks the corrected templates, or the other way round with one owner. Parallel agents on the same files will conflict.
- **Items 5 and 6 share colours.** The contrast fixes and dark mode should use the same tokens, so sequence them or do them together.
- **Item 3 (VAT).** Standard 5%-of-teams flagging is the wrong rollout here, because it would charge two groups of customers by different rules. Better: compute both ways in shadow mode, compare the results across real invoices, get finance or a tax adviser to confirm the correct rounding rule for your jurisdictions (I have not assumed which is right), and then switch everyone at once. Also decide whether past invoices are touched. The existing checkout end-to-end tests help but do not cover this.
- **Item 11 (GDPR deletion).** Start legal on day 1. Use a grace period or soft delete first, and test on synthetic data in the preview environment.
- **Item 4 (price).** It is three days of work and a business decision. An agent can pull what happened to churn after past changes, but cannot settle the CEO and PM disagreement. Charging different prices to different teams as a "flag test" is a pricing and trust matter for a human to decide. Also decide whether existing teams are affected.
- **Item 8 (onboarding).** The agent can build A, B and C behind flags in days, and PostHog can show which performs better on new teams, if signup volume allows a result in a month (I cannot tell). Name one decider and a deadline either way. Existing 12,000 teams are not affected, only new signups.
- **Item 7 (Slack).** At 20 days, "cheap with agents" is not a reason. Validate demand first (ask the customers, check PostHog), because a feature nobody asked for adds support and maintenance.
- **Item 10 (API).** Make the design doc mandatory here even though design docs are optional elsewhere. A public contract is hard to undo.
- **Item 9 (search).** Plausible as a flagged project with shadow queries comparing old and new results, but 40 days of estimate means it is a multi-week track, not a month-end deliverable.
- **Item 14 (mobile).** No tests, CI or preview environment exist for a second platform, and app store review adds lead time. Discovery only this month.

## 3. A forecast I would give the CEO

This is my judgment on the 14 items, not a measurement.

- Fully shipped by month end: about 6 (items 1, 2, 6, 12 with high confidence; 5 and 13 likely).
- In flight at month end (merged behind a flag, in shadow mode, or waiting on legal or a decision): about 5 (items 3, 11, 8, 10, 9).
- Held: 3 (items 4, 7, 14) until their decision or discovery is done.

If the other 36 have a similar mix, that is on the order of 20 of the 50 fully shipped and another group of similar size in flight. This extrapolation is weak, because I have not seen those 36. The first task is to triage them with the same four lanes (an agent can draft this in a day, and a human reviews it).

## 4. How to run the month

**Days 1 to 2**
1. Triage all 50 into lanes A to D, and drop or defer anything with unclear value.
2. Agree the definition of "shipped": merged, live at 5%, or live at 100%. The month's calendar only supports full rollout for work started early.
3. Name an owner for each decision in lane C and each sign-off in lane B (legal for 11, finance or tax for 3), and send the requests that day.

**Weeks 1 to 3: lane A and the builds in lane B**
4. One item per agent session, small PRs, each linked to its item. Cap items in flight, for example about two per engineer, so review does not back up.
5. Agent rules: reproduce or write the failing test first, run the full suite, include preview-environment evidence (screenshots, performance numbers), and never touch billing or data-deletion code without a named human reviewer.
6. Use the Thursday metrics review to promote flags (5%, then wider) and to stop rollouts that move errors or key metrics.

**Guardrails**
7. Set a revert budget before starting. If reverts in a week go well above your 4.2% baseline, stop starting new items until the cause is fixed. Define the kill switch for each flag in advance.
8. Do not let agents review their own PRs as the only review.

**Week 4**: finish rollouts, write up what is in flight and why, and plan the next month from what you learned about real throughput.

## 5. The user-experience problem

Support says customers already complain the app keeps changing, and customers get one product email a month. So:

- Ship invisible work continuously (fixes, speed, accessibility, the email provider).
- Batch the visible changes (dark mode as an opt-in toggle, onboarding for new teams only) and announce them in the monthly email. Keep the number of visible changes per month small.
- Treat the price change as a customer-communication matter, not a flag toggle.
- Track outcomes (churn, activation, support tickets, error rate) alongside "items shipped". Items shipped is easy to inflate and does not tell you whether customers are better off.

## 6. What I would tell the CEO

"We can ship a lot more than before, probably 3x or more on the work that has a clear check, and we will ship roughly 20 of the 50 fully with the rest underway. The rest are held up by decisions, legal and billing sign-offs, and customer tolerance for change, and agents do not shorten those. Here are the decisions we need from you this week: the Pro price, the onboarding decider, whether Slack is worth validating, what counts as shipped, and who unblocks legal and finance."

## What I could not see

The other 36 items; how many PRs an item usually takes; whether your signup volume supports an onboarding test within a month; the actual billing and tax rules for VAT rounding; and how the Pro price change would apply to existing teams.


---

## Request C: no code (CTO wants 10x)

# Planning for 10x next quarter with a 6-person team

## Short answer

Do not plan the quarter on 10x. Plan on what you have measured (about 2x), commit to somewhat more than that where you can show why, and run a short, measured experiment to learn where agents give you far more. I cannot see your repository, so everything below is reasoning from what you wrote, with the assumptions marked.

## 1. Why 10x does not follow from "agents write most of our code"

Output speed is only one stage of how a goal reaches customers. A simple model (Amdahl's law) shows the limit. If coding is a fraction p of the time from idea to something customers use, and agents make coding s times faster, the overall speedup is 1 / ((1 - p) + p / s).

| Coding share of the cycle (p) | Overall speedup if coding is 10x faster | Even if coding were instant |
|---|---|---|
| 40% | 1.6x | 1.7x |
| 60% | 2.2x | 2.5x |
| 80% | 3.6x | 5x |
| 90% | 5.3x | 10x |

The percentages are illustrative, not yours. The point holds for any numbers: to get 10x overall, everything that is not coding (deciding what to build, design, review, testing, release, talking to customers, waiting on other teams, legal) must also shrink by about 10x, or be under 10% of the cycle. A 2x result with agents doing most of the coding is what this model predicts for a team where coding was roughly half to three-quarters of the cycle (about 56% if coding got 10x faster, about 75% if it got 3x faster). It is not a sign you are under-using the agents.

This is also a simplification. A team can work on several goals in parallel, so the real limit is the slowest shared stage, usually human review and decisions. That points to the same conclusion.

## 2. How to treat the article

I have not seen it, so I cannot judge its evidence. "Your agent can do the 10x or 100x version of your goals" is a claim about potential, and for some work it is true: mechanical migrations, writing tests, prototypes, refactors with a clear check, and fixing many similar issues can improve by 10x or more. For other work (choosing the right product, customer research, anything waiting on a regulator, partner or approval) the multiplier is close to 1x. So the useful question is not "what multiplier do we have" but "which of our goals are agent-shaped". Ask the CTO what evidence the article gives, and what the author measured and over what period. Claims from vendors and viral posts usually describe the best case on a favourable task.

## 3. Check the 2x

"We ship about 2x" is already useful, but ask how it was measured. Pull requests merged, features shipped, and outcomes for customers are different things, and the first one can rise while the others do not (for example, when agents produce changes that get reverted or redone). A better set to track for a few weeks:

- Lead time: from "work started" to "in production".
- Shipped items per month that stay shipped (not reverted or redone).
- Rework or revert rate.
- Review wait time and test failures.
- One outcome metric the team cares about (activation, retention, support load).

## 4. What I would do

1. **Find your bottleneck.** Take the last 5 things you shipped and write down how long each stage took: deciding, designing, building, review, QA, release, waiting on others. This takes an hour and tells you your own value of p. If coding is now a small share of the time, the next gains come from the other stages, not from more agent use.
2. **Plan the quarter as a portfolio, not a multiplier.**
   - Committed goals: sized at your measured 2x, with a little extra only where you can name the reason (for example, a goal with a clear automated check).
   - Stretch goals: ambitious ones where agent leverage is highest, clearly labelled stretch, so missing them is not a failure of the plan.
   - Do not commit anything whose timeline depends on other people or approvals as if it were agent-speed.
   (A rough split like 60 to 70% committed and the rest stretch is a starting point, not a rule.)
3. **Run an experiment early.** Pick one or two goals that look the most agent-friendly and are valuable on their own. Give them 2 to 3 weeks, measure the stages above, and report to the CTO. This turns the 10x debate into data and gives you a number to plan from by mid-quarter. If the experiment shows 5x on that kind of work, plan more of it. If it shows 1.5x, you will have learned why.
4. **Invest in what lets agents do bigger things safely.** Tests and CI that run on every change, a preview or staging environment, feature flags for gradual rollout, clear written specs, and a repo guide the agent reads. These are what decide whether an agent can take a large task, more than which model you use.
5. **Protect review capacity.** With four engineers, more agent output means more review per person. If reviewing is already the slow stage, adding output will make it slower. Consider an agent first pass on reviews, with a human approving, and keep a human approving anything touching payments, security or user data.
6. **Watch quality and the people.** Faster shipping can mean more bugs, more changes for users to absorb, and quiet overtime to hit a number. Include the revert rate and a team check-in in the metrics.

## 5. How to put it to the CTO

Something along these lines: "We are measuring about 2x. A 10x overall target would need every stage after coding to speed up by 10x too, and our process does not allow that today. Here is where our time goes (the stage breakdown), here are the goals where agents give us the most leverage, and here is a 3-week experiment on them. We will plan the quarter at 2x committed plus labelled stretch goals, and update the number at week 3 or 4 with real data."

This respects the ambition behind the request, gives the CTO a path to a higher number, and keeps you from signing up for a number the evidence does not support.

## What would change my advice

- If your breakdown shows that coding is above 80% of your cycle, a higher number (3x to 4x) becomes believable.
- If your 2x comes from a measure like merged PRs, treat it as unproven until you check the rework rate.
- If the article's claims come with measured results from a team like yours (same size, same kind of product), that is worth reading closely.
