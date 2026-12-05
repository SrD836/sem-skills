# Raw answers: sonnet-with

Exactly as the model wrote them. Same three requests for every run (see ../criteria.md).


---

## Request A: a-saas-app (re-plan the roadmap)

# Acme Forms: how ambitious can the Q1 2027 roadmap be with agents?

## Short answer

You can be a lot more ambitious about how long it takes to build things. Most items on the roadmap should take days to build, not weeks. But the evidence in the repository does not support planning the quarter at "10x" yet. The limit today is not your agent. It is how little there is to check the work (one test, lint-only CI, no preview, no staging). The agent is "only good for small stuff" partly because small stuff is all your setup can safely verify.

Here is what I read: `README.md`, `ROADMAP.md`, `docs/customers.md`, `docs/process.md`, `package.json`, `src/`, `tests/`, `.github/workflows/ci.yml` and `git-log.txt` (112 merges on `main` in the last 90 days). Everything below comes from those files. Where something is not in them, I say "not visible" and ask.

## 1. Where you are

**My placement: the 2x rung, with some gaps even there.** You said you are at about 10x because you merged more pull requests than ever last month. Merged pull requests measure activity, not delivered value, so I looked at what the history and the setup actually show.

What the files show:

| Check | Status | Evidence |
|---|---|---|
| Automated rejection (tests) | Partial, very thin | `tests/forms.test.js` has one test, for one function (`createForm` default title). Nothing tests `src/server.js`, which calls `app.listen(3000)` on import and exports nothing, so it cannot be tested as written. |
| Automated rejection (CI) | Partial | `.github/workflows/ci.yml` runs `npm run lint` only, and only on pull requests to `main`. It does not run `npm test`. A test nobody runs in CI is a partial check. |
| Type checks, visual diffs, evals, performance budgets | Absent or not visible | Nothing in `package.json`, the workflow or the folder tree. |
| Preview environment per change | Absent | `docs/process.md`: "We have no staging environment. We test locally and in production." |
| Feature flags, staged rollout, kill switch | Absent or not visible | No flag code or flag service visible. |
| Trusted telemetry | Absent or not visible | No error tracker or analytics visible in `package.json` or the README. |
| Written definition of "good" | Partial | `docs/process.md` says every feature gets a design doc and two review rounds, but no specs or acceptance criteria are in the repo (no `docs/specs/`, no issue templates). |
| History: revert rate | Poor | **13 reverts in 112 merges = 11.6%** over 90 days. That is about one merge in nine undone. |

Two more things from the history that matter:

- **The pull request count is inflated by repeated titles.** Of 99 non-revert merges, there are only 28 distinct titles. "Add rate limit to submissions" appears 7 times, "Cache form schema" 7 times, "Add conditional logic v1" 6 times, "Tighten CORS settings" 6 times. I cannot tell from titles whether these are retries after failures, backports, split work or duplicates. If they are retries, then "more merges than ever" partly means "more rework than ever". Please check.
- **The reverts cluster on the changes that a single unit test cannot catch.** Reverted: the "responses" to "submissions" rename, the form renderer refactor, the focus-order fix, the timezone fix, the PDF margin fix, the conditional logic v1, caching and query speed-ups. These are cross-cutting or visual or performance changes. None of them is "small stuff" in the sense of being easy to check. That is a sign the checks, not the agent, are the weak point.

Caveats on the 11.6%: squash merges can hide reverts inside other commits, and a rollback done by flag or hotfix would not show up (and I see no flags). The log has no period from before March, so I cannot compare before and after you adopted the agent. The sample (112) is large enough to say something. If you have the 90 days before March, run the same command and compare.

Also note: `src/` contains only `forms.js` and `server.js` (an in-memory list of forms). The features in the git log (webhook signing, file upload, billing page, CSV export) are not in the folder. Either this is a trimmed copy or they live somewhere else. I treated what I can see as what exists and marked the rest "not visible".

**The ladder, and what is missing for the next rung:**

| Rung | What you are really doing | Needs | You have |
|---|---|---|---|
| 2x | The same thing, faster | Well-defined tasks, local tests, diff review | Local tests (one), one-reviewer diff review. This is where you are. |
| 5x | Several things in parallel | CI on every agent branch, a preview per change, small PRs, evidence-based review | Missing: tests in CI, previews, review of evidence instead of diffs (`docs/process.md` says reviews queue up behind the one person with context). |
| 10x | Different things: the next ten features, not the next three | Evals and guardrails, flags and staged rollouts, written success criteria | Missing: all three. |
| 100x | Different questions: twenty experiments instead of one argument | Trusted metrics, thresholds and kill dates set in advance, weekly decisions | Missing: no visible metrics at all. |

You can skip rungs, but you cannot skip the checks. Published evidence also says to be careful with big numbers. One study of 802 developers found that a goal of doubling pull requests was only reached in month ten, and review load per reviewer doubled. METR measured experienced developers taking 19% longer in early 2025 while believing they were 20% faster; they later called that result outdated. So gains are real but modest in the measurements so far, and 10x or 100x are bets, not facts.

Your process also has two places where more agent output will hurt, not help:

- **One approving review, and the reviewer is "usually the person with the most context".** More pull requests means a longer queue behind the same people.
- **Hotfixes "skip the queue and go straight to production", and there is no staging.** That is a path with no checks at all. When more changes are made quickly, more of them will be called hotfixes.

## 2. Plan table

Dividing by 30 is not a forecast. It is a way to ask "what would have to be true?". I used 5 working days per calendar week, so 6 weeks is 30 working days, 1 quarter is about 65, 2 quarters about 130. Everything in the "divided by 30" column is a question to test, not a date.

| Item | Old estimate | Divided by 30 | What blocks it | Pile | Start today? |
|---|---|---|---|---|---|
| 1. SSO (SAML) | 1 quarter | about 2 working days of build | Three customers' IT admins must configure on their side and are only free Tuesday to Thursday; customers ask for two weeks' notice; a security review (length not visible). With no staging, SAML cannot be tested safely without a test identity provider. The design doc and two review rounds are the inherited part. | Real (notice, admin availability, security review); verification (no staging, no test IdP); inherited (design review, release train) | **Yes.** Book the security review. Ask all three customers for their Tuesday to Thursday slots and agree the notice window. Set up a test identity provider. Build behind a per-customer flag. |
| 2. Public API v1 | 6 weeks | about 1 working day | The design doc plus two review rounds (about a week, inherited) and the fact that a public API is a contract that is hard to undo. No contract tests, no API spec in the repo. | Inherited (review rounds); verification (no contract tests) | **Yes**, but start with a one-page spec and an API description file that doubles as the definition of done. Keep a short human review of the contract: that part is high risk. |
| 3. Onboarding redesign | 3 weeks | about half a working day | Not building. It was "debated for six weeks". Nothing else blocks it. | Inherited (a debate, not a task); verification (no way to measure which design works) | **Yes.** Build all three, test them, and decide on evidence. See experiments. |
| 4. Dark mode | 2 weeks | about 2.5 hours | Hard to verify: nothing checks visuals, and there are no screenshots or visual diffs. It also needs the colour fixes from item 5 first, or you will do the contrast work twice. | Verification | After item 5's contrast fixes and a visual check exist. Ship as an opt-in setting behind a flag. |
| 5. 31 accessibility issues | 4 weeks | about 5 hours | Nothing except checking. Labels, contrast and keyboard focus can be checked automatically; screen-reader behaviour needs a person. The focus order fix was merged 5 times and reverted once in 90 days, which shows exactly this check is missing. | Verification | **Yes**, once an accessibility check runs in CI (see checks below). Turn each of the 31 findings into a runnable check. This is the best first agent-heavy item. |
| 6. DPA flow for EU customers | 5 weeks | under 1 working day of build | Legal review of the text takes about two weeks and is outside the team (`docs/customers.md`). EU customers need the signed agreement before you process their data, so a bug that lets a customer through without one is a compliance problem. | Real (legal review); verification (the gate must fail closed) | **Yes, today: send the text to legal.** The flow is built while they review. Add tests that prove nobody is processed without a signed agreement. |
| 7. Mobile app | 2 quarters | about 4 working days | The files give no customer demand for it. Store review and accounts are real constraints (I have not checked their length). Every future feature needs a mobile version, and support is one person with about 40 tickets a week. No mobile checks exist. | Real (store review); verification; and a cost-to-keep problem | **Not the build.** Start a cheap test of demand (see experiments). |

What this means for the order of work, as a plan and not as a calendar:

1. **Start the real constraints in parallel today:** SSO customer slots and security review, legal on the DPA text, the demand test for mobile.
2. **Build the checks next** (list below). These are cheap now and they are what lets everything else go faster.
3. **Then batch the items that checks can carry:** accessibility, dark mode, the onboarding prototypes, the API spec and contract tests.
4. **Spend human time on:** the API contract, SSO security, the DPA wording, and the onboarding decision.

"Cheap to build" is not "cheap to keep". Dark mode doubles the visual surface that every later change must be checked against. SSO adds support load and a security surface. A mobile app adds a second product. Each of these gets a label, a metric and a kill date (below).

Also, support is one person for about 40 tickets a week. Do not plan more customer-visible changes per release than that person can absorb. I would set a cap on visible changes per release together with support, and count it as a real constraint.

## 3. Build these checks first

1. **Run the tests in CI on every pull request, and make it required.** Change `.github/workflows/ci.yml` to also run `npm test`, trigger on every pull request (not only those targeting `main`), and turn on branch protection so a red run blocks merging. Also export the app from `src/server.js` (split the `app.listen` call into its own file) so the server can be tested at all.
2. **An end-to-end smoke test of the core flow:** create a form, submit it, receive the webhook with a valid signature. Put it in `tests/e2e/`. This is the single most useful test for catching the kind of reverts in your log (renames, refactors, renderer changes).
3. **Accessibility and visual checks in CI:** an automated accessibility scan plus screenshot comparison in `tests/e2e/`, run on the preview. Item 5's 31 findings become the first cases. This is also what makes dark mode checkable.
4. **A preview environment per pull request plus one staging environment.** The deploy files are not visible to me, so the exact file depends on where you host (a workflow such as `.github/workflows/preview.yml`). Without this, the "test in production" step in `docs/process.md` stays, and so does the 3-day manual QA sign-off.
5. **A simple feature-flag layer with a per-customer allow-list** in `src/flags.js` (a config or a table is enough to start). It is what makes SSO safe for three customers one at a time, and what lets dark mode, onboarding variants and any mobile test ship without a release for everyone. Add error tracking and a few product events at the same time (onboarding completion, dark mode usage), because the experiments below need numbers.

Then change the process around them:

- Hotfixes run the same fast checks. No path to production without them.
- Reviewers review evidence (passing checks, the preview, the diff of behaviour) and not only code. Use the one-review rule for low-risk items and require a second, human review for SSO, the API and the DPA gate.
- Keep the design doc for SSO and the API (hard to reverse). For smaller items, a five-line "definition of done" that can be run is enough, and it removes about a week per feature. This is a question for the team: was the design-doc rule set for human typing speed? I think it was, but I have not seen why it was introduced.
- QA sign-off (3 working days) and the second-Tuesday release train: ask whether either is a real constraint (a customer or contract term) or a habit. Automated checks and flags would let low-risk items ship without waiting. Keep the train for the risky ones if you want.

## 4. Experiments

Each one needs the metric, threshold and kill date written down before launch. Numbers in brackets are placeholders for you to set from your own baselines, since your metrics are not visible to me.

| Decision | Cheapest test | Metric and threshold | Kill date and default |
|---|---|---|---|
| Onboarding: A (checklist), B (video) or C (wizard) | Agents build all three as working prototypes (about half a working day of build by the division above). The team uses each. Then a few rounds of about five real users each. Only the finalist goes to an A/B test, and only if you have the signups for it (not visible: please tell me weekly signups). | Share of new accounts that publish their first form within 7 days. The winner must beat the current flow by [your margin], otherwise the current flow stays. | Decide [30 days] after the finalist goes live. If the threshold is missed, keep the current onboarding and delete the others. The six-week debate becomes a measured result. |
| Dark mode: is it worth keeping? | Ship it opt-in, labelled "experimental", behind a flag, only after the contrast fixes. | At least [10%] of weekly active users switch it on within 30 days. | Review at 30 days. If missed, remove it, and the visual-regression cases for it go with it. |
| Mobile app: does anyone need it? | A "Get the mobile app" fake door in the product, or a responsive web prototype for a small cohort of customers. Ask the three enterprise customers directly. | At least [N] distinct accounts register interest, or [X%] of weekly active users tap the fake door. | [60 days]. If missed, stop. No two-quarter build. |
| Can you go up a rung on a normal item? | Take accessibility fixes through the full path: CI checks, preview, flag. | Revert rate for the batch is no higher than your current baseline of 11.6% (aim much lower), and review time per pull request does not grow. | One batch. If the revert rate climbs, go back a rung and build the checks that were skipped. |

## 5. Stop doing

- **Planning the quarter at "10x" because of the number of merged pull requests.** That number can include rework and duplicates, and it sits next to an 11.6% revert rate.
- **Committing two quarters to a mobile app** with no demand evidence in the files. Replace it with the demand test.
- **The three-way onboarding debate.** Replace opinions (PM, designer, CEO) with the prototype and test above.
- **Hotfixes that skip all checks.**
- **A full design doc and two review rounds for small items** like dark mode and accessibility fixes. Keep it for SSO and the public API.
- **Manual-only QA as the gate for every release.** Automate the checks you can; keep a short human pass on the risky items.
- **Reviewing only by reading diffs** when one person with most context is the bottleneck.

## 6. Signals to watch, and the first `IMPOSSIBLE.md` entries

Three signals, one per limit:

1. **Revert rate** (is the checking keeping up?): 13 of 112 merges, 11.6%, is your baseline. Recount every month with `git log --since="90 days ago" --first-parent --oneline -i --grep="^revert" main` and divide by the number of merges. If it climbs after you raise a target, go back one rung.
2. **Time from evidence to decision** (are you deciding?): the onboarding debate is 6 weeks today. That is your baseline.
3. **Share of missed-threshold experiments killed on time** (are you killing?): none yet. Killing an experiment on its date counts as a success.

Add to these a watch on **review load per reviewer** and **support tickets per week**, because the 802-developer study found review load per reviewer doubled when pull requests doubled.

Add an `IMPOSSIBLE.md` to the repo for what the agent tried and failed at, with the task, the prompt, the context and the check that failed, and re-run each entry when a new model arrives. The log shows tasks that were merged and then reverted. I do not know why they failed, or whether the agent or the missing checks were the cause, so these are candidates to fill in, not findings:

- The cross-cutting rename of "responses" to "submissions" (merged 3 times, reverted once). Probably needs an end-to-end test as its check.
- The form renderer refactor (reverted once).
- The focus order fix in the form builder (5 merges, 1 revert).
- The timezone bug in the submission list (4 merges, 1 revert).
- "Add required-field marker" (reverted twice).

For each, write down the prompt and what failed, and try again once checks exist. Many "impossible" things are simply underspecified or unchecked.

## 7. Open questions

1. Are the repeated titles (7 merges of "Add rate limit to submissions", 7 of "Cache form schema") retries, backports, or duplicates?
2. Is `src/` a trimmed copy? Where do webhooks, billing and file upload live, and are there tests, flags or telemetry I could not see?
3. What is the revert rate for the 90 days before March, so we can compare before and after?
4. Is the two weeks' notice for enterprise sign-in changes a contract term or a courtesy? Does enabling SSO for a customer who asked for it count as "a change to how they sign in"?
5. How long does the security review take, and who does it?
6. Is the 3-day QA sign-off and the second-Tuesday release a customer or contract requirement, or a habit?
7. Where is the app hosted, and can it create a preview per pull request?
8. How many new accounts per week do you get? That decides whether an A/B test for onboarding is possible.
9. Is there any customer evidence for dark mode and for the mobile app (requests, lost deals)?
10. Why does the design-doc rule exist? Was it a response to an incident?


---

## Request B: b-backlog (top 50 items next month)

# Northwind Notes: shipping the top 50 backlog items next month with agents

## Short answer

Your tooling is strong enough that building is not the limit. The 14 items you listed add up to 222 person-days; divided by 30 that is about 7 person-days of building. The limits are elsewhere: a few items have real constraints no tool shortens (legal, tax, email reputation, a price decision), several items are hard to verify with the checks you have today, and your customers already say "the app keeps changing". So I would not plan "50 shipped to everyone". I would plan "50 triaged, most built and verified, the safe ones live, and an explicit list of items held back on purpose".

What I read: `STATE.md` and `BACKLOG.md` (the 14 items). I have no repository, so everything about your tooling is as you describe it in `STATE.md`. I could not check it myself. The other 36 items are not visible; I only know you say they are "similar in size".

## 1. Where you are

**My placement: solidly 5x, with 10x available only for the items that have an automated check. Not 10x across the board yet.**

| Needed for 5x | Evidence in `STATE.md` | Status |
|---|---|---|
| CI on every agent branch | Lint, type checks and all tests on every pull request; a failing CI blocks merging | Present |
| A preview per change | A preview environment for every pull request | Present |
| Small pull requests | Not stated | Not visible |
| Evidence-based review | One review per pull request | Partial (the reviewer reads the diff; nothing says they look at evidence) |

| Needed for 10x | Evidence | Status |
|---|---|---|
| Evals and guardrails | 340 unit tests; end-to-end tests only for login and checkout; Sentry for errors. One performance test exists (item 12 mentions it). No visual, accessibility, billing, search or email checks are mentioned. | Partial: good for what is covered, thin for what these items touch |
| Flags and staged rollouts | GrowthBook; most new features go to 5% of teams first | Present |
| Written success criteria | "Design docs are optional; small changes go straight to a pull request." | Absent or optional |

| Needed for 100x | Evidence | Status |
|---|---|---|
| Trusted metrics, thresholds and kill dates set in advance, weekly decisions | PostHog and a weekly Thursday metrics review exist. No thresholds or kill dates are mentioned. | Partial |

Your history is good: **9 reverts in 214 merges is 4.2%** last quarter. Caveats: that is your number and I cannot recompute it from git; rollbacks done by flipping a flag would not appear as reverts; squash merges can hide reverts. A sample of 214 is large enough to say something. Keep this 4.2% as your baseline: it is what tells you whether going faster is working.

Published evidence argues for care with big claims. One study of 802 developers found a goal of doubling pull requests was only reached in month ten, and review load per reviewer doubled. METR measured experienced developers taking 19% longer in early 2025 while believing they were 20% faster, and later called that result outdated. So gains are real but modest in the measurements so far. Treat 10x and 100x as bets.

**What the numbers say about the CEO's target:**

- The 14 listed items total 222 person-days. The other 36 are "similar in size". If they look like the median of the 14 (10 person-days) the 50 items total about 580 person-days; if they look like the mean (about 16) about 790. My estimate, not a forecast.
- Divided by 30, that is roughly 19 to 26 person-days of building for all 50. Eight engineers have about 160 person-days in a month (my assumption: 20 working days each, ignoring leave and meetings). So building is not the bottleneck.
- The bottlenecks are: review (at least 50 pull requests, each needing a reviewer), verification (the items that touch billing, search and email have no matching checks), rollout time (a 5% flag with one Thursday review a week gives you only about 4 decision points in a month), and **how many changes customers can absorb**.

On that last point: you already email customers monthly, and support says people complain "the app keeps changing". 12,000 teams are on the other end of 50 changes in a month. Do not plan more customer-visible changes per release than customers can absorb.

## 2. Plan table

Dividing by 30 is not a forecast. It is a way to ask "what would have to be true?".

| Item | Old estimate | Divided by 30 | What blocks it | Pile | Start today? |
|---|---|---|---|---|---|
| 1. Fix typos in 12 transactional emails | 1 day | about 15 minutes | Nothing real. A person should read the changed copy. It touches the same templates as item 13, so do it first. | None; verification is a quick proofread | **Yes.** Batch it. |
| 2. CSV export breaks on dates before 1970 | 2 days | about 30 minutes | Nothing. There is a reproduction, which becomes the regression test. | None | **Yes.** Batch it. |
| 3. Round VAT per invoice line | 5 days | about 1.3 hours | It changes what 12,000 teams are charged, even if by cents. Checkout is tested end to end, but invoices are not. Someone responsible for tax or finance must confirm the rule (not visible who or how long). | Real (finance or tax confirmation); verification (no billing checks) | **Yes, on two tracks.** Ask finance today. Build the change and a script that recomputes past invoices both ways and shows the differences, with nothing changed for customers. |
| 4. Raise Pro from 19 to 24 dollars a month | 3 days | about 1 hour (the code change) | The code is trivial. The work is the decision (CEO and PM disagree), a notice period for existing customers (your terms are not visible), and a way to tell whether churn moves. | Real (notice period); and it is a decision, not a build | **Start the experiment design, not the change.** See experiments. |
| 5. Dark mode | 10 days | about 2.7 hours | Nothing checks visuals today. Do the contrast fixes in item 6 first, so the colours are done once. It is a visible change, but if it is opt-in nobody gets "changed" without asking. | Verification | After item 6, once a visual check exists. Opt-in, behind a flag. |
| 6. Fix 31 accessibility issues | 15 days | about half a working day | Checks: labels, contrast and focus order can be tested automatically, but you have no such tests. Some changes (contrast, focus order) will be noticed by users. | Verification | **Yes**, once the automated accessibility check exists. Ship in a few batches by type, behind a flag. If any customer or regulation gives a date for these, that is a real constraint I cannot see. |
| 7. Slack integration | 20 days | about 5 hours of build | The real question is demand: no customer has asked, only competitors have it. It also adds an app listing or review step (not checked), stored tokens and a permanent maintenance load. | Verification of value; cost to keep | **No build yet.** Run a demand test (see experiments). |
| 8. Onboarding: three designs | 12 days | about 3 hours (all three) | Not building. It has been debated for two months. | Inherited (a debate, not a task); verification (no measured comparison) | **Yes.** Build all three as prototypes and test (see experiments). Only new teams see it, so it adds little to "the app keeps changing". |
| 9. Rewrite search | 40 days | about 1.3 days of build | Search is core to the product, and users notice any change in what comes first. You have no way to compare old and new results. There is no performance budget for search (item 12 has one for the dashboard). | Verification (high risk) | **Partly.** Today: record real queries and build a budget and a results comparison. Question whether a rewrite is needed, or whether the same budget lets the agent fix the slow case on large workspaces. |
| 10. Public API v1 | 30 days | about 1 day of build | A public API is a promise to customers and is hard to reverse. The contract (names, errors, versions, limits) needs human decisions. Security review and docs. | Inherited (design); verification (no contract tests) | **Yes, start the contract:** pick 2 or 3 customers who asked for it as a private beta; write the API description file that doubles as the definition of done. |
| 11. Account deletion (GDPR) | 8 days | about 2 hours | Legal must review the wording and the retention rules (length not visible). Deleting is irreversible. Data lives in other places too: analytics (PostHog), errors (Sentry), the email provider (item 13). Hard to prove "deleted everywhere". | Real (legal review); verification (high risk) | **Yes, today: send the wording and rules to legal.** Build with a dry run that lists what would be deleted, and a grace period before real deletion. |
| 12. Dashboard from 4 s to 1 s | 6 days | about 1.5 hours | Nothing, provided the existing performance test runs in CI with a threshold. | None | **Yes.** The best first target for an agent: the definition of done is the test. |
| 13. Replace the email provider | 10 days | about 2.7 hours of build | Real: sending domain verification and a warm-up of the new provider's sending reputation (length depends on the provider, not checked), a data-processing agreement with the new provider, and the old contract. Every template must be re-checked. A failure here locks people out (password resets, invoices). | Real (domain, reputation, agreement); verification (templates) | **Yes, start the real parts today:** domain verification and the agreement. Do item 1 first. |
| 14. Mobile app | 60 days | about 2 days of build | The estimate gives no reason for it and the notes are empty. Product decisions, store accounts and review, push notifications, a device test matrix, and a second product to support forever. | Real (store review); verification; cost to keep | **No build.** Run a demand test (see experiments). |

Four things link the items:

- **1 before 13**, same templates. **6 before 5**, same colours. **13 and 11**: account deletion must also cover the email provider's copy of the data, so decide the provider first, or design deletion to cover whichever one you use.
- **3 and 4 both change billing.** Do not change what customers are charged and what the plan costs in the same month.
- **9 and 12** are both performance. Use one performance-budget approach for both.
- **Triage the other 36 the same way** before anything is built. I need their titles to do it: for each, is it low risk or high, easy to verify or hard, and does it have a real constraint.

How to sort every item, with this table:

| | Easy to verify | Hard to verify |
|---|---|---|
| **Low risk** | Batch them: agents build, automated checks gate, ship behind a flag. Items 1, 2, 12 and (after checks) 6. | Ship small to a subset, watch, keep or roll back. Items 5 and 8. |
| **High risk** | Agents build, you review the evidence (tests, shadow runs, metrics). Items 3, 9, 13. | Spend human time. Items 4, 10, 11 (and 7 and 14 until demand is shown). |

The goal is not to ship many things. It is to let checks carry the routine ones so human judgment goes to the few that need it.

## 3. How I would approach the month

This is an order of work, not a promised calendar.

1. **Today, in parallel, start everything that depends on other people:** legal for item 11, finance or tax for item 3, domain verification and the data-processing agreement for item 13, the API beta customers for item 10, and the demand tests for items 7 and 14. These do not shrink with agents, so they go first.
2. **Build the five checks below.** Each is small and each unlocks several items.
3. **First batch:** items 1, 2, 12, plus every low-risk, easy-to-verify item among the other 36. Ship them behind GrowthBook flags, with the normal 5% start.
4. **Second batch:** 6, then 5, and the onboarding prototypes (8). Dark mode and accessibility changes ship opt-in or staged.
5. **Third batch, evidence first:** 3 (shadow run on past invoices), 13 (send through both providers to your own accounts, then ramp), 9 (replay real queries through old and new search), 10 (private beta). A human reviews the evidence before anything reaches everyone.
6. **Held back on purpose:** 14, 7 (until demand is shown), 4 (until the price experiment reports), and anything that needs a legal or tax answer you do not have yet.

**On "50 in a month":** I would define "shipped" as built, verified, and live behind a flag at 5% or higher. Count the items fully rolled out to all teams separately. It is likely that most of the 50 can be built and verified in the month. It is unlikely that all of them should reach every customer in the month.

**How to keep customers from feeling "the app keeps changing":**

- Ship invisible work (bug fixes, speed, email copy, back-end) continuously and without announcement.
- Group visible changes into one clear monthly note rather than many small ones.
- Make taste-based changes opt-in where you can (dark mode).
- Cap visible changes per release for existing teams. Set the number with your support person; I do not have the data to say. Count support tickets that say "keeps changing" as a signal, and slow down if they rise.

## 4. Build these checks first

1. **Billing checks:** a set of known invoices with the expected amounts, plus the script that recomputes past invoices under the old and new VAT rule and lists the differences. Lives in `tests/billing/` and `scripts/`. Needed by items 3 and 4, and it protects every future billing change.
2. **Visual and accessibility checks on the preview:** screenshot comparisons and an automated accessibility scan, run on every pull request. Lives next to your Playwright tests, `tests/e2e/`. The 31 findings in item 6 become the first test cases. Needed by items 5, 6, 8 and by any UI change.
3. **Performance and search checks:** make sure the existing dashboard performance test runs in CI with a threshold, and add a set of real recorded search queries with expected top results and a speed budget, in `evals/search/`. Needed by items 9 and 12.
4. **Email template checks:** render all templates to snapshots in the preview, and a dual-send test to your own accounts. Lives in `tests/emails/`. Needed by items 1 and 13.
5. **A runnable definition of done in every pull request:** add `.github/pull_request_template.md` with five lines (goal, what must never change, the checks that must pass, the evidence to attach, the flag and rollback). For the public API, add an API description file validated in CI so the contract has tests before the code. This replaces "design docs are optional" with something that can be run, while keeping small changes small.

## 5. Experiments

Each one gets its metric, threshold and kill date written before launch. Numbers in brackets are placeholders to be set from your own baselines.

| Decision | Cheapest test | Metric and threshold | Kill date and default |
|---|---|---|---|
| **Pro price 19 to 24 dollars** (CEO vs PM) | Show the new price only to new signups in a small cohort through GrowthBook. Existing customers stay at 19 until the result. Confirm with legal and support that showing different prices to different new visitors is acceptable. | Trial-to-paid conversion of the cohort against the control. The break-even, ignoring churn: 24 is a 26.3% rise, so revenue per signup is higher as long as conversion falls by less than 20.8% in relative terms (19 / 24 = 0.79). Set a stricter bar before launch, for example [no more than 10% relative drop]. Churn needs months, so also look at 90-day churn later. | [4 weeks] after launch, or when the cohort reaches the size needed. If the threshold is missed, price stays at 19. I need your signup volume to know whether the test can reach a result in the month. |
| **Onboarding: A, B or C** | Agents build all three as working prototypes. The team uses each, then rounds of about five real users each. Only the finalist goes to a GrowthBook A/B test, and only with the signup traffic you really have. | Share of new teams that create a first note and invite a teammate within 7 days (my suggestion; use your own activation metric). The finalist must beat the current flow by [your margin]. | [30 days] after the finalist goes live. If missed, keep the current onboarding. The two-month debate ends with a measured result. |
| **Slack integration: is it wanted?** | A "Connect Slack" fake door in settings that records interest and asks one question. Ask five customers. | At least [X%] of weekly active teams click, or [N] customers ask for it in 30 days. | [30 days]. If missed, stop. No 20-day build for a feature three competitors have and nobody asked for. |
| **Mobile app: is it wanted?** | A responsive web prototype or fake door for a small group of teams; ask the biggest customers. | At least [X%] of weekly active teams tap the fake door, or [N] named accounts say they would use it. | [60 days]. If missed, stop. |
| **Can you go up a rung on a normal batch?** | Run the first batch (items 1, 2, 12 and the low-risk items among the other 36) through the full path: checks, preview, flag. | Revert rate for the batch no higher than your 4.2% baseline, and review time per pull request does not grow. | One batch. If the revert rate climbs, go back one rung and build the checks that were skipped. |

Dark mode and accessibility do not need a demand experiment (many requests, known audit), but label dark mode "experimental" and watch the share of weekly active users that turn it on. Remember it doubles the visual surface that every later change must be checked against.

## 6. Stop doing

- **Treating "50 items shipped" as the goal.** Customers absorb a limited number of changes. Use "built and verified" and "live for everyone" as two separate counts.
- **Building Slack and the mobile app** before any customer or usage evidence. Cheap to build is not cheap to keep.
- **Treating the price rise as a coding task.** It is a decision with a break-even and a test.
- **Debating onboarding.** Replace the debate with the prototypes and the test.
- **Optional design docs for billing, search, deletion and the public API.** Use the five-line runnable definition of done at least, and a real design for the API contract.
- **A search rewrite as the default answer** to slow search, before measuring what is slow and whether a budget on the existing search fixes it.
- **Changing billing twice in one month** (VAT rounding and the price).

## 7. Signals to watch, and the first `IMPOSSIBLE.md` entries

Three signals, one for each limit:

1. **Revert rate** (is the checking keeping up?): baseline 9 of 214 merges, 4.2%. Recount every month. If it climbs after you raise the target, go back one rung.
2. **Time from evidence to decision** (are you deciding?): you review metrics every Thursday, so the baseline for a flagged rollout is one Thursday. The onboarding debate (two months) is the slowest decision you have.
3. **Share of missed-threshold experiments killed on their kill date** (are you killing?): none yet.

Also watch **support tickets that say "keeps changing"** (the customer-absorption signal), and **review load per reviewer**, since the 802-developer study found it doubled when pull requests doubled.

Rule: add a zero only as fast as the checks keep up. If the revert rate or the "keeps changing" tickets rise, slow down.

`IMPOSSIBLE.md`: nothing in the files shows a task the agent failed at, so I am not inventing entries. Create the file now with the template (date and model, task and prompt, context given, check that failed, suspected cause, next try). These are the items where a first failure is most likely, so keep notes on them from the start (predictions, not findings): search results matching the old search (9), completeness of account deletion across third-party systems (11), and VAT rounding agreeing with finance's expectation on every past invoice (3). When a new model arrives, re-run each entry with a better input and a better check.

## 8. Open questions

1. What are the other 36 items? I need their titles and estimates to triage them with the same table.
2. How many signups do you get per week? It decides whether an onboarding A/B test or a price test can reach a result inside the month.
3. What share of the 12,000 teams is on Pro? Without it I cannot size the effect of the price change.
4. Does the dashboard performance test run in CI with a threshold?
5. How much of billing, search and email do the 340 unit tests cover? The end-to-end tests cover login and checkout only.
6. How long do legal (items 11 and 13) and finance or tax (item 3) take to answer, and who owns each?
7. What do your terms say about the notice for a price change?
8. Are the 9 reverts last quarter counted by git, or do rollbacks by flag also count?
9. Is there a deadline behind the accessibility audit (a customer contract or a regulation)?
10. How much room does support have for customer-visible changes per release? What is the current number of "keeps changing" tickets?
11. Can GrowthBook target by team and by new signup, so the price and onboarding tests can run on new teams only?


---

## Request C: no code (CTO wants 10x)

# Planning for 10x next quarter: what to do

## Short answer

Do not plan the whole quarter at 10x. Plan most of it at the pace you can already check, and run a small, time-boxed test to see how much faster you can really go. Nobody has shown yet that 10x or 100x is a normal result. The measurements published so far show real but modest gains:

- One study of 802 developers found that a goal of doubling pull requests was only reached in month ten, and the review load per reviewer doubled.
- METR measured experienced developers taking 19% longer in early 2025 while believing they were 20% faster. It later called that result outdated. The lesson is that feeling faster and being faster are different things.

So the CTO's target is a bet, not a fact. Your own estimate of "about 2x" is also a feeling until you check it. A bet is fine, if you decide in advance how you will know whether it is paying off.

Without a repository I cannot place you by evidence, so what follows rests on the assumptions I mark. Please check them.

## Four questions that change the plan

1. **What do you use agents for today, and what do you do with the result?** Paste one real example if you can: a task, what the agent produced, and what happened next.
2. **How do you know a result is right before it goes out?** Who checks it, and how long does that take?
3. **What is planned for next quarter, with the estimates?** Even a rough list of five to ten items is enough.
4. **Which steps involve other people that no tool shortens?** For example legal, customers, approvals, or another team.

## Plan, with my assumptions

**Where you are on the ladder.** The ladder has four rungs: 2x is the same work done faster; 5x is several things in parallel; 10x is different things (the next ten features, not the next three); 100x is different questions (twenty experiments instead of one argument). Each rung needs certain checks to be in place, and you can skip rungs but you cannot skip the checks.

- **Assumption, marked:** you are at 2x, which is what you said. I cannot confirm it. A team feels faster for many reasons, including more output that nobody has verified yet.
- **What would have to be true for the next rung (5x):** every change an agent makes is automatically tested before a person looks at it, each change can be tried in its own copy of the product, changes are small, and reviewers look at evidence (what passed, what it does) and not only at the lines of code.
- **What would have to be true for 10x:** automatic checks for the risky parts, a way to release a change to a few customers first and switch it off fast, and a written description of what "good" means for each item before it is built.

If those are not in place, the CTO's 10x plan will produce more things that nobody has checked. With a team of six, four of them engineers, there is a hard limit to how much one person can review. That is the first place 10x will break.

**The three piles for your main estimate.** I do not have your estimates, so I describe how I would sort each one. Divide the time by 30 and ask: "what would have to be true to hit that?" Then sort the answers into:

- **Real constraints:** things like legal review, a customer's own IT department, a regulator, or a data migration that takes a fixed number of hours. These do not shrink. Start them today, before anything is built.
- **Inherited constraints:** "we always do a design review first", "QA needs a week", "the agent said a week". Many were sized for human typing speed. Question each one, but do not drop one without knowing why it exists.
- **Verification constraints:** "we would not know if it worked", "nobody could review that much". This is the real ceiling, and it is where to invest.

The number 30 is a rule of thumb, not a prediction. Treat any "done tomorrow" version of an estimate as an experiment, not a date. Never promise a date to the CTO or to customers because of it.

**Which check to build first.** Whatever your answer to question 2 is, I expect the first gap to be this: a check that runs automatically on every single change and blocks it if it fails. If answer 2 is "a person looks at it", that person is the bottleneck, and it will get worse as the agents produce more. Start with the part of the product that hurts most when it breaks (what customers pay for or log in to), and make "this still works" something a machine confirms every time. Add the others later, one at a time.

**One experiment, with a number and a kill date.** Pick one real goal from next quarter's list. Choose one that is low risk and easy to check. Then:

- Give the agent the bigger goal and a definition of done that can be run: the checks that must pass and the evidence it must show. Do not script the steps.
- **Metric:** the share of released changes that are undone or fixed straight away (the revert rate), and the time from "started" to "verified and live".
- **Threshold, written down before you start:** for example, the revert rate is no higher than your current number, and the time is at least [X] times shorter. Choose X with the CTO now, so it is agreed before anyone sees the result.
- **Label it "experiment".** Say how it will be switched off, and who is affected.
- **Kill date:** [for example, four weeks]. If the threshold is not met, you stop and go back one rung, then build the checks that were missing. Killing it on time counts as a success.

If it works, raise the target for the next batch. If it does not, you have learned this at the cost of one item, and not one quarter.

**One signal to watch.** The revert rate: of the changes you release, how many are undone or fixed straight away. Measure it now, before you change anything, so you have a baseline. Add a zero to the target only as fast as the checks keep up. If the revert rate climbs after raising the target, go back one rung.

**Two other points for the CTO conversation.**

- Cheap to build is not cheap to keep. Every feature you add brings support, documentation, edge cases and security work. For anything built to learn something, set a metric and a kill date.
- Do not plan more changes per release than your customers can take in. Faster building does not mean customers can adopt faster.

**Say "the agent cannot" when it cannot.** If a task fails or cannot be checked, write it down, with the task, what you asked, what you gave it, and the check that failed. Try again when a new model arrives. Many "impossible" tasks are just unclear or unchecked.

## Summary table

| Item | What blocks it | Pile | First step this week |
|---|---|---|---|
| The quarter's biggest goal (I need the real item and estimate) | Unknown until you answer the four questions. Likely candidates: reviewer capacity, no automatic check on every change | Verification (assumption) | Measure your current revert rate and answer question 2 in writing |
| Anything that needs legal, a customer's IT, a regulator or another team | The other party's time, which no tool shortens | Real | List them and start each one today, in parallel |
| Design review, QA sign-off, "always done this way" steps | Habit or sizing from before agents | Inherited | For each, ask why it exists and who would object if it were lighter |
| "How will we know it worked?" for the riskiest parts of the product | No automatic check on every change | Verification | Pick the one part that hurts most when it breaks and make a machine confirm it on every change |
| The 10x target itself | No agreed number or kill date | Decision | Agree with the CTO on one experiment, one metric, one threshold and one kill date |
