# Raw answers: sonnet-with2

Exactly as the model wrote them. Same three requests for every run (see ../criteria.md).


---

## Request A: a-saas-app (re-plan the roadmap)

# Acme Forms: re-plan for working with agents

## Short answer

You can be a lot more ambitious than "small stuff", but not on the basis you are using now. The README says you are at about 10x because you merged more pull requests than ever. The repository does not support that. Pull requests merged is an indirect proxy (a study of 802 developers that tracked a "double the pull requests" target found it reached only in month ten, with review load per person doubling). Your own history shows 13 reverts in 112 merges, and CI never runs your tests. Evidence puts you at **2x at best, and thin even there**.

The agent is "only good for small stuff" because nothing in the project can tell you whether a big result is right, so only small results are safe to accept. Build the checks first, then hand the agent the larger version of the task as a probe. Below, most of your roadmap is limited by customers, legal, QA and release rules, not by how fast code gets written.

Nothing here is a forecast. Every "divided by 30" figure is a way to ask "what would have to be true?", and every shortened version is an experiment.

---

## 1. Where you are

### 1.1 Inventory of checks

An item I could not find is marked "not visible", not "absent". The `src/` folder I was given is tiny (an in-memory list of forms and two routes), while the git log mentions webhooks, billing, uploads and analytics. So I may be looking at a partial copy. Open question 1 asks about this.

| Check | Status | Evidence |
|---|---|---|
| Unit and integration tests | **Partial** | One test, `tests/forms.test.js`, covers only `createForm`. `npm test` exists in `package.json`. |
| Tests run in CI | **Absent** | `.github/workflows/ci.yml` runs only `npm ci` and `npm run lint`. A test nobody runs is a partial check at best. |
| CI on every branch | **Partial** | The workflow triggers on `pull_request` to `main` only. Whether merging is blocked when it fails (branch protection) is not visible. |
| Linter | **Partial** | `eslint` is a dev dependency and runs in CI. I see no `eslint.config.*` file, and ESLint 9 needs one. Check that `npm run lint` actually lints. |
| Type checks | **Not visible** | Plain JavaScript, no `tsconfig.json`. |
| Evals, visual diffs, performance budgets, contract tests | **Not visible** | No such folders or config files. |
| Preview or staging environment | **Absent** | `docs/process.md`: "We have no staging environment. We test locally and in production." |
| Feature flags, staged rollout, kill switch | **Not visible** | Nothing in `src/` or `package.json`. Every release goes to everyone, every second Tuesday. |
| Telemetry you trust | **Not visible** | The log mentions "Migrate analytics events to v2" (#1238), but nothing says what is measured or watched. |
| Short loop to real users | **Partial** | Support gets about 40 tickets a week with one person on them (`docs/customers.md`). That is a slow, noisy signal. |
| Written definition of "good" | **Partial** | `docs/process.md` requires a design doc and two review rounds, but there is no `docs/specs/` folder and the roadmap rows have no acceptance criteria. |
| Human review | **Present, strained** | One approving review per PR, "usually the person with the most context, so reviews queue up". QA signs off every release (3 working days), manually. |
| Hotfix path | **Risk** | Hotfixes "skip the queue and go straight to production". |

### 1.2 History

Command used (the output is in `git-log.txt`): `git log --since="90 days ago" --first-parent --oneline main`.

- Merges in 90 days: **112**. Revert commits: **13**.
- **Revert rate: 13 / 112 = 11.6%** (13.1% if you count only the 99 non-revert merges in the denominator).
- 11 of the 28 distinct change titles (39%) were reverted at least once. "Add required-field marker" was reverted twice. "Rename 'responses' to 'submissions'" was merged, reverted, then merged again twice (#1306, #1307).
- 23 of the 28 titles appear more than once, 71 of 99 non-revert merges in all. "Add rate limit to submissions" and "Cache form schema" appear 7 times each. This could be legitimate follow-up work, or the same task being redone. I cannot tell from titles alone; it is a count, and the explanation is my guess.
- None of the 13 revert commits carries a PR number. If they were pushed straight to `main`, they skipped CI entirely (CI only runs on pull requests). This is an inference; the GitHub revert button, for example, would produce a PR.

Caveats on the number: squash merges can hide reverts inside other commits, a team can roll back with a flag instead (you have no flags), and 112 merges is a usable sample but not a large one. There is no pre-March baseline in the files, so I cannot say whether the rate rose after you moved to agents. If you have one, it is the most useful number you could add.

### 1.3 Rung on the ladder

| Rung | Needs | Acme Forms today |
|---|---|---|
| 2x: the same thing, faster | Well-defined tasks, local tests, diff review | Diff review: present. Local tests: one test. Well-defined tasks: roadmap items have no acceptance criteria. **Barely met.** |
| 5x: several things in parallel | CI on every agent branch, a preview per change, small PRs, evidence-based review | CI runs lint only. No preview. Review queues up and I see no evidence attached to PRs. **Missing 3 of 4.** |
| 10x: different things | Evals and guardrails, flags and staged rollouts, written success criteria | **Missing all three.** |
| 100x: different questions | Trusted metrics, thresholds and kill dates set in advance, weekly decisions | Missing. |

**Placement: 2x, on the weak side.** The highest rung whose needs are all present is 2x, and even there the "local tests" need is met by a single test. The 10x claim is not supported by the repository. It is a reasonable thing to believe from the inside (METR measured experienced developers taking 19% longer in early 2025 while believing they were about 20% faster, and later called that result outdated), which is why the skill asks for evidence in the repo and history, not for how the team feels.

Missing for the next rung (5x):
1. Tests that run in CI on every agent branch (`ci.yml` runs lint only).
2. A preview environment per change.
3. Evidence-based review, so reviewers check test output and a preview rather than reading every diff.
4. Small PRs (the titles suggest they are small, which is good).

A note on size: six engineers is large enough that these checks pay for themselves. I would not recommend staying at 2x.

### 1.4 The ladder question for the biggest item

"If SSO cost 2, 5, 10 or 100 times less to build, what would we do?" Nothing would change. The three customers' IT admins still need two weeks' notice, are only available Tuesday to Thursday, and the security review is still a person's time. The build was never the limit for this item, so the plan for it needs the 2x rung plus calendar discipline, not a higher rung.

---

## 2. Plan table

Working days: 1 week = 5 days, 1 quarter = 13 weeks = 65 days, 2 quarters = 130 days. "Divided by 30" is an experiment label, not a forecast.

| Item | Old estimate | Divided by 30 | What blocks it | Pile | Start today? |
|---|---|---|---|---|---|
| 1. SSO (SAML) | 1 quarter | about 2 working days | Customers' IT admins (Tue to Thu), two weeks' notice, security review, release every second Tuesday plus 3 days of QA. Also no way to test a SAML login (no test identity provider, no tests). | **Real**, plus a verification gap | **Yes, the real constraints.** Send the notices, book the security review, set up a test identity provider. Build behind a flag as soon as flags exist. |
| 2. Public API v1 | 6 weeks | about 1 working day | Design doc and two review rounds (`docs/process.md`). Nothing checks the contract. A public API is hard to undo once customers integrate. | **Inherited** (a week of docs for every feature) and **verification** | **Yes.** The agent drafts an OpenAPI spec; book the two reviews now. This is the one item where the design doc earns its week. |
| 3. Onboarding redesign (A, B or C) | 3 weeks | about half a day | Not building: it has been debated for six weeks. The PM, the designer and the CEO each prefer a different one. No flag, no metric. | **Inherited** (the debate) and **verification** | **Yes, as an experiment** (section 5). Build all three prototypes. |
| 4. Dark mode | 2 weeks | about 3 hours | Hard to verify visually (no visual diffs), 3 days of QA, release cadence. | **Verification** | Prototype yes. Shipping waits for a flag and a visual check. |
| 5. 31 accessibility fixes | 4 weeks | under 1 working day | The audit is a checklist, so it is easy to verify, except keyboard focus order. "Fix focus order in form builder" has 5 merges and 1 revert in your own history, so that class of fix needs a real check. | **Verification** | **Yes, as the first probe**, after the automated accessibility check exists (section 4, check 4). |
| 6. DPA flow for EU customers | 5 weeks | about 1 working day | Legal review of the text, about 2 weeks and outside the team. High risk (data processing agreement). | **Real** | **Yes, today:** send legal the draft or the questions now. The agent can draft the flow while legal reviews. The floor is two weeks regardless of the build. |
| 7. Mobile app | 2 quarters | about 4 working days | Nothing in the files says why it is on the roadmap. A new platform means a new codebase with no checks, store review and release rules (general knowledge, not in your files), and one support person on 40 tickets a week. | **Inherited**, and it fails "would we plan this today?" | **No.** See "Stop doing" and the demand test in section 5. |

### How I sorted them (risk against how easy to verify)

| | Easy to verify | Hard to verify |
|---|---|---|
| **Low risk** | 5 accessibility fixes (batch, gated by an automated check, except focus order) | 4 dark mode (opt-in flag to a small group, watch, keep or roll back), 3 onboarding (experiment) |
| **High risk** | 2 public API (once the contract tests exist: build with the agent, review the evidence yourself) | 1 SSO, 6 DPA flow, 7 mobile (spend human time here) |

The goal is to let the checks carry the routine items so human judgment goes to SSO, the API contract and the DPA text.

### Process rules to question

- **Design doc plus two review rounds for every feature.** Sized for human typing speed. Keep it for the API and SSO, where the cost of being wrong is high. For the rest, the agent drafts a one-page spec with a runnable definition of done, and one reviewer reads that.
- **Release every second Tuesday plus 3 days of manual QA.** Moving to flagged releases lets low-risk items ship on any day and leaves QA for the risky ones.
- **Hotfixes straight to production, with no staging and no CI on the revert path.** Whatever the reason, this is your most dangerous process rule given a 11.6% revert rate. Make the revert path go through the same tests, even if the review is skipped.

---

## 3. Build these checks first (five, in this order)

Each one is the smallest check that closes a gap from section 1. Do these before asking the agent for the bigger versions.

1. **Make CI run the tests and make that mandatory.** Add `- run: npm test` to `.github/workflows/ci.yml`, trigger it on `push` to `main` as well as pull requests, and set it as a required status check in the repository settings (not visible to me). Then replace the single test in `tests/forms.test.js` with a small golden-path suite in `tests/` (create form, submit, list submissions, webhook delivery) so a green run means something. Confirm `npm run lint` works (add `eslint.config.js` if missing).
2. **A preview environment per pull request.** A workflow file `.github/workflows/preview.yml` that deploys each branch to its own URL. This ends "we test locally and in production" and is a need of the 5x rung.
3. **A feature flag with a kill switch.** A small module `src/flags.js` (a flag table or environment-driven, with a percentage rollout and an off switch) used by SSO, dark mode and onboarding. This is how a revert becomes flipping a switch instead of a commit, and it is a need of the 10x rung.
4. **An automated accessibility check in CI.** For example an accessibility scan of the form builder page in `tests/a11y/`, run in `ci.yml`. It turns the 31 audit items into something the agent can be told to make pass, and it is the gate for dark mode contrast too. Keyboard focus order still needs one manual pass.
5. **A contract test for the API, and a test identity provider for SSO.** `openapi.yaml` at the repository root plus `tests/api.contract.test.js` that checks every route against it. For SSO, a test SAML identity provider in a container used by `tests/sso/`. Without these, the two biggest items are unverifiable.

The cost: probably a couple of engineer-weeks in total (my estimate, nothing in the files measures it). Against that, one revert-heavy quarter and a week of QA per release. If the check for a rung costs more than the agent saves, stay one rung lower; at your size I do not think that is the case.

### Then raise the ask

Once check 1 and check 4 exist, give the agent the larger version of a task as a probe, for example:

```text
Goal: fix all 31 accessibility issues in docs-audit (labels, contrast, keyboard focus) across the form builder.
Guardrails: no change to the public API, form data or billing; no visual change beyond what an issue requires.
Definition of done: npm test and the accessibility check pass in CI; list each of the 31 issues with the commit that fixes it and how it was verified; keyboard focus order demonstrated on the preview URL.
Do not script the steps. If you cannot meet the definition of done, stop and tell me what is missing.
```

Cost guard (no token figures exist in your files, so this is a rule, not a price): if an agent run fails the same check twice, it stops and goes to `IMPOSSIBLE.md` instead of being re-run again and again.

---

## 4. What a re-plan looks like (an order, not dates)

1. **Start the real constraints today, in parallel:** SSO customer notices and security review, legal review of the DPA text, the API design reviews.
2. **Build checks 1 to 3** (tests in CI, preview, flags). Nothing risky ships before these.
3. **Run the first probes:** accessibility (item 5), then the prototypes for onboarding (item 3) and dark mode (item 4).
4. **Build checks 4 and 5**, then SSO and the API behind flags.
5. **Mobile stays out** until the demand test says otherwise.

Honest expectation: SSO and the DPA are limited by customers and legal, so whatever the build time, their floor is about two weeks plus the next release slot (my estimate, not a promise). The accessibility, dark mode and onboarding items are where agents can compress the plan most, once the checks exist.

---

## 5. Experiments

Written down before launch. Missing the threshold means removal, and killing on time counts as a success. Expect most to fail: published rates are about one idea in three improving the metric at Microsoft and 10 to 20 percent at Google and Bing.

| Decision | Cheapest test | Metric and threshold | Kill date and default |
|---|---|---|---|
| Onboarding: A (checklist), B (video) or C (wizard) | Build all three as real prototypes behind a flag. The team uses each first. Then rounds of about 5 real users per variant (several rounds, since results vary a lot between groups; Faulkner 2003 found 55 to 99 percent of problems found by 5 users). An A/B test only for the last two finalists, new sign-ups only. | Metric: share of new accounts that publish their first form within 7 days. Threshold: your current baseline plus a margin written down in advance (I do not have your baseline, so I will not invent one). | Four weeks after launch. If no variant beats the current onboarding, keep the current one and delete all three. |
| Mobile app: do customers want it? | Fake door: a "Get the mobile app" button in the dashboard that records clicks and offers a waitlist. Also count how many sessions already come from phones. | Share of weekly active accounts that click or join the waitlist; threshold set before launch. | 30 days after launch. If the threshold is missed, mobile is off the roadmap and the button is removed. |
| Dark mode: is it worth keeping? | Opt-in setting behind the flag for a small group. | Share of that group that turns it on and keeps it for 30 days; threshold set before launch. | 30 days. If missed, remove it, so you do not carry a dark theme on every future UI change. |

All three need telemetry I cannot see; check 3 (flags) plus an analytics event per experiment is the minimum.

---

## 6. Stop doing

| Stop | Why, and the cost of keeping it |
|---|---|
| **The mobile app on this roadmap** | Fails "would we plan this today?" (no stated reason). Cost of keeping: a second codebase with no checks, store review, extra support load on one person already handling about 40 tickets a week, and more security surface. |
| **Debating onboarding** | Six weeks of debate cost more than building all three prototypes. Replace it with the experiment above. |
| **Design doc plus two review rounds for everything** | Costs about a week per feature. Keep it for the API and SSO only. |
| **Letting the revert path skip CI** | Cost of keeping: reverts that break things again with no check. |
| **Merging the same change title repeatedly** (23 of 28 titles repeat) | If this is rework, it is review load and revert risk. Find out why (open question 3) before raising volume. |

---

## 7. Signals to watch

- **Revert rate: 11.6% today (13 of 112 merges over 90 days).** Recount the same way each month. Also count flag switch-offs as reverts once flags exist.
- **Rework:** share of merges whose title repeats an earlier one (71 of 99 today, from my count).
- **Time from evidence to decision** (how long an experiment sits finished before someone decides) and **the share of missed-threshold experiments killed on time.**
- **The rule: add a zero only as fast as the checks keep up.** If the revert rate climbs after you raise the target, go back one rung and build the checks you skipped. After each fix, find the new slowest step before raising the target again (at 2x the limit moves from writing to reviewing, at 5x to coordinating, at 10x to checking).

### First `IMPOSSIBLE.md` entries

The log tells me what was reverted, not the prompt, context or model, so those fields are "unknown" and the entries are candidates, not proof the agent cannot do them. Re-run each when a new model arrives, with a better input and a better check.

```markdown
# IMPOSSIBLE.md

## Fix focus order in form builder
- Date and model: unknown (Claude Code since March)
- Task and prompt: unknown; 5 merges and 1 revert (f7eaed4) in the last 90 days
- Context given: unknown
- Check that failed: none exists automatically; the revert shows a human found the problem
- Suspected cause: missing check (keyboard focus is not covered by any test)
- Next try: after the accessibility check exists, with a recorded keyboard walk-through as part of the definition of done

## Add conditional logic v1
- Date and model: unknown
- Task and prompt: unknown; 6 merges and 1 revert (8d512c9)
- Context given: unknown
- Check that failed: none visible; only the existing single test
- Suspected cause: vague goal and missing check
- Next try: write the behaviour as runnable cases in tests/ first, then give the agent the task

## Rename 'responses' to 'submissions'
- Date and model: unknown
- Task and prompt: unknown; merged, reverted (d33296c), then merged twice more
- Context given: unknown
- Check that failed: none visible
- Suspected cause: missing check (a rename touches every layer, so only an end-to-end test shows what broke)
- Next try: golden-path suite from check 1 as the gate

## Cache form schema
- Date and model: unknown
- Task and prompt: unknown; 7 merges and 1 revert (b23c6f5)
- Suspected cause: not sure (caching bugs show only under load or stale data)
- Next try: add a test for stale-schema behaviour, then retry
```

---

## 8. Open questions

1. Is `src/` the whole application? The git log mentions webhooks, billing, file uploads and analytics that are not in the folder I was given.
2. What was the revert rate and merge count before March? Without it I cannot say whether agents changed quality.
3. Why do 23 of 28 change titles repeat? Rework, re-opened pull requests, or several small PRs for one feature?
4. Are the 13 reverts direct pushes, or merged PRs with a differently formatted title?
5. Is branch protection on, so that a failing CI blocks a merge?
6. Does `npm run lint` pass? Is there an ESLint 9 config outside the folder I saw?
7. What telemetry exists, and what is your baseline for new-account activation (needed for the onboarding experiment)?
8. Which identity providers do the three SSO customers use, and has a security review slot been requested?
9. Who drafts the DPA text, and is legal available now?
10. Why is the mobile app on the roadmap, and who asked for it?
11. Does QA's 3-day sign-off catch real problems today? If it never does, it is an inherited constraint; if it does, it is a verification check you should keep and automate.


---

## Request B: b-backlog (top 50 items next month)

# Northwind Notes: approach for "the top 50 backlog items next month, with agents"

## Short answer

Your tooling is good enough to **build** most of these quickly. It is not a reason to **ship all 50 to 12,000 teams in one month**, and the files show why: support already says people complain that "the app keeps changing", you send one product email a month, and six of the first 14 items are risky and hard to verify (pricing, search, public API, account deletion, email provider, mobile app). So the approach is: build widely, ship selectively, let the checks carry the routine items, and spend human judgment on the few that need it. None of the numbers below is a promised date; "divided by 30" only asks what would have to be true.

I recommend the CEO's goal be reworded from "50 items shipped" to "50 items decided, and every one that is safe to ship, shipped". I will say what I mean by safe below, and I extrapolate to the other 36 only with a clear label.

---

## 1. Where you are

### 1.1 Inventory of checks (from `STATE.md`)

| Check | Status | Evidence |
|---|---|---|
| Automated rejection | **Present** | 340 unit tests; CI runs lint, type checks and all tests on every pull request; a change cannot merge if CI fails. |
| End-to-end coverage | **Partial** | Playwright covers login and checkout only. Dashboard, export, search, invoices and settings have no end-to-end net. |
| Evals, visual diffs, performance budgets | **Not visible** | A "performance test" exists for the dashboard (item 12 refers to it), but no evals or visual-diff checks are listed. |
| Preview per change | **Present** | A preview environment for every pull request. |
| Feature flags and staged rollout | **Present** | GrowthBook; most new features ship behind a flag to 5% of teams first (5% of 12,000 is 600 teams). |
| Real signal | **Present** | Sentry for errors, PostHog for product analytics, weekly metrics review on Thursdays. Automatic rollout guardrails (a flag turning itself off on bad metrics) are **not visible**. |
| Written definition of "good" | **Absent or not visible** | Design docs are optional. I see no per-item success criteria. |
| Review | **Partial** | One review per pull request. Whether reviewers check evidence (preview, test output) or read every diff is not visible. |
| History | **Present** | Reverts last quarter: 9 of 214 merges, **4.2%**. |

Caveats on the 4.2%: if you roll back with a flag instead of a revert commit, those are not counted (squash merges can also hide reverts); 214 merges is a reasonable sample; and I have no figure from before you adopted agents, so I cannot say whether it rose. About 71 merges a month (214 divided by 3) is your current pace.

### 1.2 Rung on the ladder

| Rung | Needs | Northwind |
|---|---|---|
| 2x | Defined tasks, local tests, diff review | Present. |
| 5x | CI on every agent branch, a preview per change, small PRs, evidence-based review | CI: yes. Preview: yes. Small PRs and evidence-based review: probably, but not visible. |
| 10x | Evals and guardrails, flags and staged rollouts, written success criteria | Flags and staged rollouts: **yes**. Guardrails: not visible. Written success criteria: **no**. Evals: not visible, and end-to-end tests cover two areas. |
| 100x | Trusted metrics, thresholds and kill dates set in advance, weekly decisions | Weekly metrics review exists; thresholds and kill dates before launch are not visible. |

**Placement: 5x, with 10x half-built.** The highest rung whose needs are all present is 5x. For 10x you are missing written success criteria per change and rollout guardrails, and your end-to-end net covers two flows. At 5x the bottleneck has moved from reviewing to coordinating; at 10x it moves from coordinating to checking. For this month it is a third thing: **how many visible changes your customers and your one support person can absorb, and how many human decisions are needed.** That is the real ceiling, not typing speed.

The ladder question applied to the whole ask: "if these 50 items cost 100 times less to build, what would we do?" You would not ship all 50 to everyone. You would run more small experiments, kill most, and ship the few that won. Cheap building makes it tempting to ship everything; it does not make customers more tolerant of change.

---

## 2. Re-examine the backlog

### 2.1 Does the build time shrink?

The 14 items add up to **222 person-days** (median 10, mean 15.9). Divided by 30 that is about 7.4 person-days. If the other 36 are really "similar in size" (the team's description; I cannot see them), the 50 total roughly 500 person-days by the median or 790 by the mean, so about 17 to 26 person-days after dividing by 30. Eight engineers have about 160 person-days in a month. So building is not the binding limit. What would have to be true to ship them is:

- **Review capacity.** About 71 merges a month today. If each item is even one pull request, that is 50 more (70% more than now); realistically items are several PRs each (my assumption). At your 4.2% revert rate, 121 merges would mean about 5 reverts, and 71 about 3. Whether reviewers can keep up with one review each is the thing to ask.
- **Checks for the risky items,** which do not exist yet (section 4).
- **Customers absorbing the change** (section 3).
- **Real constraints outside the team** (legal, tax, DNS), which no tool shortens.

### 2.2 Plan table (the 14 items I can see)

Estimates are person-days from `BACKLOG.md`; "divided by 30" is an experiment label, not a forecast.

| Item | Old estimate | Divided by 30 | What blocks it | Pile | Start today? |
|---|---|---|---|---|---|
| 1. Fix typos in 12 transactional emails | 1 | under 1 hour | Someone to proof the copy. Sequence it before item 13 so templates are corrected once. | Easy | Yes |
| 2. CSV export breaks before 1970 | 2 | about 30 minutes | Has a reproduction: write the failing test first. | Easy | Yes |
| 3. VAT rounded per invoice line | 5 | about 1 hour | Changes what 12,000 teams are charged. Tax and finance sign-off. Customers may see different invoice totals. | **Real** (tax and finance) plus **verification** | **Yes, the sign-off.** Ask finance or your tax adviser today. |
| 4. Pro plan from 19 to 24 dollars | 3 | about 2 hours | It is a decision, not a build. CEO and PM disagree. Churn cannot be seen inside a month. | **Verification** (a judgment call) | Build the flag today; do not ship to everyone (section 5). |
| 5. Dark mode | 10 | about 3 hours | No visual-diff check; a visible change to everyone. | **Verification** | Yes, behind a flag, as an opt-in setting. |
| 6. 31 accessibility issues | 15 | about half a day | The audit is a checklist, so it is easy to verify (except keyboard focus order, which needs a manual pass). | Easy | Yes, once an automated accessibility check is in CI. |
| 7. Slack integration | 20 | about 1 day | Nobody has asked for it. Three competitors have it. | **Inherited** (copying competitors) | **No** (section 6). Run a demand test instead. |
| 8. Onboarding: A, B or C | 12 | about 3 hours | Not building: two months of debate. | **Inherited** (the debate) | Yes, as an experiment. |
| 9. Rewrite search | 40 | about 1 day | No way to say whether new results are better. Core feature. | **Verification** | Build the relevance and speed check first; maybe not the rewrite itself (section 4). |
| 10. Public API v1 | 30 | about 1 day | Public contract customers will build on, so mistakes are costly to undo. Design docs are optional today. | **Verification** plus customer input | Yes: write the contract (OpenAPI) first and ask 3 to 5 customers to review it. |
| 11. Account deletion (GDPR) | 8 | about 2 hours | Legal must review the wording and retention rules. Deletion is irreversible, and completeness across every data store is hard to check. | **Real** (legal) plus **verification** | **Yes, the legal review, today.** |
| 12. Dashboard in 1 second instead of 4 | 6 | about 1.5 hours | An existing performance test measures it. | Easy | Yes, and use it as the **first probe** (see below). |
| 13. Replace the email provider | 10 | about 2.5 hours | Every template must be re-checked. New sending domain records (DNS) and a new provider's sending reputation take time to build up (general knowledge, not in your files). Deliverability shows only in production over days. | **Real** (DNS, warm-up) plus **verification** | **Yes, the DNS and provider set-up today.** Roll out gradually (section 4). |
| 14. Mobile app | 60 | about 2 days | No customer evidence in the files, new codebase, new release channel, one support person. | **Inherited**, and it fails "would we plan this today?" | **No.** |

### 2.3 Triage by risk and how easy it is to verify

| | Easy to verify | Hard to verify |
|---|---|---|
| **Low risk** | **Batch:** 1 typos, 2 CSV dates, 6 accessibility, 12 dashboard speed. Agent builds, CI gates, ships behind a flag. (24 person-days of the 222.) | **Ship small, watch, keep or roll back:** 5 dark mode, 7 Slack, 8 onboarding. |
| **High risk** | **Build with agents, then you review the evidence:** 3 VAT rounding (compare old and new on past invoices before anything is switched on). | **Spend human time here:** 4 pricing, 9 search (until an eval exists), 10 public API, 11 account deletion, 13 email provider, 14 mobile. |

So of the 14: **4 batch, 3 ship small, 1 review the evidence, 6 need human judgment.** If the other 36 look the same, that is roughly 9 batch, 8 ship small, 3 evidence, 15 human judgment. That is an extrapolation from 14 items with unknown risk (similar size does not mean similar risk), so treat it as a first guess, and do the same triage on the other 36 before committing. Do not plan more items per release than customers can absorb.

### 2.4 First probe

Item 12 is the ideal first big ask because its definition of done can be run:

```text
Goal: make the dashboard load in 1 second instead of 4 on large workspaces.
Guardrails: no change to what the dashboard shows or to data, permissions or billing.
Definition of done: the existing dashboard performance test passes at 1 second or less; all 340 unit tests and the Playwright tests pass in CI; show the before and after numbers on the preview URL.
Do not script the steps. If you cannot meet the definition of done, stop and tell me what is missing.
```

If it cannot reach 1 second, that is an `IMPOSSIBLE.md` entry (section 6), not a reason to re-run it ten times.

---

## 3. How many visible changes can customers take

You send one product email a month and support already hears "the app keeps changing". So I would separate changes by what an existing team sees:

- **Silent or only better:** 1, 2, 12, 13 (if it works), most of 6. Ship these normally. Mention only the faster dashboard.
- **Visible to existing teams:** 5 dark mode (make it an opt-in setting so nothing changes unless a team chooses it), 4 pricing (new sign-ups only), 10 API (new, opt-in), 11 deletion (a new setting).
- **Visible only to new teams:** 8 onboarding.

My suggestion, not a measured figure: no more than 3 to 5 changes that existing teams will notice in this month's email, with the rest off by default or silent. Watch support tickets about changes and PostHog for the first signs of trouble before adding more.

---

## 4. Build these checks first (five)

1. **Success criteria on every change.** A pull request template at `.github/pull_request_template.md` with four fields: the metric, the threshold, the flag name, the kill date. This is the missing 10x need and makes each item an experiment.
2. **Rollout guardrails.** A written list of guardrail metrics (error rate in Sentry, checkout completion and sign-up completion in PostHog) with thresholds, who watches them, and a rule that a flag is switched off when one trips. Put it in `docs/guardrails.md` and, if GrowthBook supports automatic stops in your plan (not visible to me), turn that on. Practise the switch-off once.
3. **End-to-end and accessibility coverage beyond login and checkout.** Add Playwright specs for dashboard, CSV export, search, invoice view and settings under `tests/e2e/`, plus an automated accessibility scan and a screenshot check on key screens for dark mode (`tests/a11y/`, `tests/visual/`). Items 2, 5, 6 and 12 touch screens that are untested.
4. **A search quality and speed check** before any search rewrite: a set of real queries with expected results from large workspaces at `evals/search/queries.jsonl`, plus a latency benchmark, and a way to run the old and new search side by side without users seeing the new one. Also check whether the slowness can be fixed without a rewrite (item 9 may be a smaller problem than its 40 days).
5. **Two item-specific harnesses.** An invoice comparison script (`scripts/vat-shadow.ts`) that computes VAT per line and per total over past invoices and lists every difference, and an account deletion test (`tests/e2e/delete-account.spec.ts`) that creates an account with data in every store, deletes it, and verifies nothing remains that retention rules do not allow.

Cost: I cannot price these from your files. They are a few days each at human speed, and they are what lets the other items move.

---

## 5. Experiments

Each gets a metric, a threshold, a date and a label, written down before launch, plus what is removed if it misses. Expect most to fail: published rates are about one idea in three improving the metric at Microsoft and 10 to 20 percent at Google and Bing.

| Decision | Cheapest test | Metric and threshold | Kill date and default |
|---|---|---|---|
| **Pro price 19 to 24 dollars** (CEO against PM) | A flag, shown to new sign-ups only (existing teams keep 19). | Revenue per sign-up must not fall. Break-even arithmetic: 24 is 26% higher than 19, so conversion to Pro can fall at most 1 minus 19/24 = 20.8% (relative) before revenue per sign-up goes down. Set your threshold from that. This ignores churn, which needs several billing cycles to see, so one month cannot settle the CEO's churn claim. | Written before launch; default is to keep 19. Check that your sign-up traffic is large enough for the test. |
| **Slack integration: does anyone want it?** | A "Notify Slack" button in settings that records clicks and offers a waitlist, plus 5 customer calls. | Number of teams that click or join, threshold set in advance. | 30 days. If missed, do not build it. |
| **Onboarding A, B or C** | Build all three behind a flag. Team tries them first, then rounds of about 5 real users per variant (several rounds, since results vary a lot between groups: 55 to 99 percent of problems found by 5 users in Faulkner's 2003 test). An A/B test only for the last two finalists, new teams only. | Share of new teams completing a key first action within 7 days (take your baseline from PostHog), threshold written first. | 4 weeks after launch. If no variant beats the current onboarding, keep it and delete the three. |
| **Mobile app** | Look at the share of PostHog sessions from phones; add a fake door in the web app. | Threshold set in advance. | 30 days. Default: no app. |

---

## 6. Stop doing, and signals

### Stop doing

| Stop | Cost of keeping it |
|---|---|
| **Slack integration as a build** | "No customer has asked." Slack's connection means stored access tokens (security surface), a dependency on Slack's rules, documentation and support load. Demand test first. |
| **Mobile app on this plan** | A second codebase with no checks, store review (general knowledge), support load on one person. |
| **Shipping the price change to everyone** | A trust cost with 12,000 paying teams that is hard to reverse, and a debate a small test can settle. |
| **Rewriting search before checking it** | A core feature with no way to tell if the new one is better. |
| **Announcing 50 changes** | Support already hears that the app keeps changing. Each extra visible change adds attention cost for customers. |

### Signals to watch

- **Revert rate: 4.2% today (9 of 214 merges last quarter).** Count flag switch-offs as reverts too. If it climbs after you raise the target, go back one rung and build the checks you skipped. My suggestion, not a measured rule: treat a doubling (about 8%) as the point to pause new items.
- **Support tickets about changes** (no baseline in the files; start counting now).
- **Time from evidence to decision,** using the Thursday metrics review: with about four a month, each experiment should be decided in one.
- **Share of missed-threshold experiments killed on time.**
- **Rule:** add a zero only as fast as the checks keep up. After each fix, find the new slowest step before raising the target.

### `IMPOSSIBLE.md`

Nothing in the files records an agent failure, so I will not invent any. Create the file with the template and let the probes fill it:

```markdown
# IMPOSSIBLE.md

What our agent tried and could not do. Re-run each entry when a new model arrives, with a better input and a better check.

## <short name of the task>
- Date and model: <date, model name and version>
- Task and prompt: <what was asked, verbatim or linked>
- Context given: <files, docs, tools>
- Check that failed: <the test, review or metric, and what it showed>
- Suspected cause: <vague goal | missing check | model limit | not sure>
- Next try: <what to change, and when>
```

Likeliest first entries: the dashboard probe (item 12) if it misses 1 second; the search eval (item 9) if the agent cannot beat the current relevance.

---

## 7. Order of work this month (an order, not dates)

1. **Today, in parallel, the things no tool shortens:** finance or tax sign-off on VAT rounding (3), legal on deletion (11), DNS and provider set-up for the email switch (13), customer reviews of the API contract (10), recruiting users for onboarding rounds (8).
2. **First wave:** batch items 1, 2, 12 (probe) and 6; build checks 1 to 3.
3. **Second wave:** flagged items 5 and 8, the VAT shadow comparison (3), the price test for new sign-ups (4), the Slack and mobile demand tests.
4. **When checks 4 and 5 exist:** search evaluation and side-by-side run (9), the public API behind a flag (10), deletion (11), gradual switch of the email provider (13).

I would expect items 9, 10, 11 and 13 to be the ones that do not finish inside the month, because their limit is legal, DNS or verification, not the build. That is my estimate. The honest forecast for "50 items" is: a large share built, a smaller share shipped, a few decided against, and all of them known to be safe or not.

---

## 8. Open questions

1. What are the other 36 items, and how do they sort by risk and verifiability?
2. What do end-to-end tests cover beyond login and checkout? What is the real rule for pull request size and review?
3. Are rollout guardrails configured in GrowthBook, or is the 5% stage checked by hand on Thursday?
4. What was the revert rate and merge count before you adopted agents?
5. Who owns the tax and finance decision on VAT rounding, and is there a customer-notice requirement?
6. How many new sign-ups a week do you get, and what is your onboarding baseline? Both set whether the price and onboarding tests can reach a result.
7. What is the weekly volume of support tickets about changes?
8. Is legal available this week for item 11?
9. Who decides items 4, 7 and 8, and by when? The disagreement between CEO and PM does not go away by itself.
10. Why is the mobile app in the top of the backlog?


---

## Request C: no code (CTO wants 10x)

# Planning for "10x next quarter" with a 6-person team

## The premise first

The article's claim that your agent "can do the 10x or 100x version of your goals" is not something I can confirm from what you have told me, and it is not proven in published measurements. What exists is modest. One study of 802 developers found that a target of doubling pull requests was reached only in month ten, measured through an indirect proxy (pull requests), with the review load per person doubling. METR measured experienced developers taking 19% longer in early 2025 while believing they were about 20% faster, and later called that result outdated. Advice to ask agents for much more often comes from people who build or sell them, so weigh it on evidence from your own work.

Your own "about 2x" is an estimate, not a measurement. That does not make it wrong; it means it is a feeling until you have a number. And I cannot place you on the ladder (2x, 5x, 10x, 100x) without seeing how results get checked, which you have not described. So I will ask four questions, then give a plan that holds up under either answer. I will label each assumption.

## Four questions that change the plan

Short answers are fine, and a real example pasted in is better than a description.

1. What do you use agents for today, and what do you do with the result? (Paste one real recent example if you can.)
2. How do you know a result is right before it goes out? Who checks it, and how long does the check take?
3. What is planned for next quarter, with the estimates? (Even a rough list of the 5 to 10 biggest items.)
4. Which steps involve other people (legal, customers, approvals, partners) that no tool shortens?

## The plan, on the assumptions I have to make

**Assumptions (mine, replace them with your answers):** results are checked mostly by a person reading them, there are some automated tests but not on every change, there is no way to show a change to a small group of customers first, and next quarter's plan is a normal list of features with a few outside dependencies.

### 1. Where you are on the ladder

- **2x means doing the same things faster.** It needs well-defined tasks, some automatic tests, and a person reviewing the result. If that matches your situation, you are at 2x, and the estimate is plausible.
- **5x means several things in parallel.** It needs every change tested automatically before it merges, a way to look at each change running before it goes live, small changes, and reviews that look at evidence rather than reading every line.
- **10x means doing different things:** the next ten features instead of the next three. It needs automated quality checks for the work the agent does, a way to release to a few customers first and switch off instantly, and written success criteria for each item.
- **At each step the limit moves.** At 2x the slow part is reviewing; at 5x, coordinating; at 10x, checking the work; at 100x, deciding what is worth doing. If you ask for 10x without the checks, you get 10 times as many things nobody has verified, and a reviewer queue that grows.

So the honest answer to the CTO is: **plan for what you can verify, not for the number in the article.** If your answers to question 2 show that checks are mostly "a person reads it", the next rung is 5x, not 10x, and the work this quarter is the checks that make 5x safe. Treat 10x as a stretch you try on one or two items, not a commitment for the whole plan.

To make your 2x a number: pick a measure that cannot be gamed by sheer volume (for example, finished changes that stayed in place for a month, not the count of changes), and compare it with the same measure from before you adopted agents. Expect it to be less flattering than the feeling.

### 2. Take your biggest item and ask three things

Pick the largest item on next quarter's plan. I do not know yours, so as an illustration: say it is estimated at 6 weeks.

1. **Would we plan it the same way today,** knowing that building is much cheaper? Often the answer reveals that the plan was shaped by how slow building used to be (a long design phase, a big batch of work, one big release).
2. **Divide the estimate by 30:** 6 weeks (30 working days) becomes about 1 working day. This is a question, not a forecast: what would have to be true for that to happen? Sort every answer into three piles:
   - **Real constraints:** legal review, a customer's IT department, a regulator, a partner's schedule, a notice period. These do not shrink. Start them today, in parallel, before anything is built.
   - **Inherited constraints:** "we always do a design review first", "QA needs a week", "the agent said a week". Question each one. Many were sized for human typing speed.
   - **Verification constraints:** "we would not know if it worked", "nobody could review that much". This is where you invest, because it is the real ceiling.
3. **Do not shrink the real constraints.** If an item has no real constraint at all, check whether the original estimate was just inflated.

For a team of six, one honest caution (my estimate, not measured): the checks for the next rung can cost more time than the agent saves. If building a particular check would take weeks, build the smallest one that is worth its cost, or stay on the current rung for that kind of work.

### 3. Which check to build first, and one experiment

**First check:** the one that catches the most common way a result goes wrong today. If it is "wrong behaviour nobody noticed", it is an automatic test of the main user journey that runs on every change before it can be accepted. If it is "it looked right but customers disliked it", it is a way to show the change to a small group first, with a one-step way to switch it off. Write down where it lives (one test file, one setting, one dashboard), name an owner, and finish it before asking the agent for bigger tasks. Once it exists, give the agent the larger version of one real task as a probe, with a clear definition of done that can be run, and an instruction to stop and say what is missing if it cannot meet it. You only learn the agent's ceiling from what you ask, and neither of you can judge it before it has tried against a check.

**One experiment (a template, fill in your own numbers):**

- **Decision being debated:** whether a 10x-sized goal is reachable for item X this quarter.
- **Cheapest test:** give the agent the full goal as a probe with a runnable definition of done, run it on one item, and record the result.
- **Metric and threshold:** for example, "the result passes every check, needs no more than one round of human fixes, and is still in place and unrevised 30 days later". Write the threshold down before you start.
- **Kill date and default:** a fixed date. If the threshold is missed, the 10x target for that kind of work is dropped for the quarter, and the failure is logged (see the impossible list). Killing it on time counts as a success.

Expect most experiments to fail. Published rates are about one idea in three improving the metric at Microsoft, and 10 to 20 percent at Google and Bing.

### 4. What to stop doing, and what it costs to keep it

- **Planning the whole quarter at an assumed multiplier.** The cost of keeping it: a plan that is certain to be missed, and a team that learns the plan is fiction.
- **Building a feature just because it is now cheap.** Cheap to build is not cheap to keep: each feature adds support, documentation, edge cases and security surface. Anything built to learn something gets a metric, a kill date and a label.
- **Counting output volume as progress** (changes merged, tickets closed). Count what stayed in place and what customers used.
- **Long inherited approvals for low-risk changes,** while keeping the human time for the few decisions that need judgment (pricing, core experience, anything customers trust you with).

### 5. Signals to watch

- **Revert rate or its nearest equivalent:** the share of finished changes that had to be undone or urgently fixed within a few weeks. Count it for the quarter before you changed anything, then every month after. If you do not track it, start counting by hand now.
- **Time from evidence to decision:** how long a finished experiment waits before someone decides.
- **The share of missed-threshold experiments that were killed on time.**
- **The rule:** add a zero only as fast as the checks keep up. If the revert rate climbs after you raise the target, go back one rung and build the checks you skipped. After each improvement, find the new slowest step before raising the target again.

### 6. The impossible list

Keep a short running document of what the agent tried and failed at: the task, the instruction you gave, the context, the check that failed, your guess at the cause (vague goal, missing check, model limit, not sure) and when to retry. Re-run each item when a new model comes out, with a better input and a better check; many "impossible" tasks are simply underspecified. It also stops you from re-running the same failing task over and over, which costs money without producing anything.

### What I would tell the CTO, in two sentences

Plan next quarter at the pace you can verify, aim a few specific items at 10x as experiments with a written threshold and a kill date, and spend the first weeks on the checks that make that safe. If the experiments pass, raise the target next quarter with evidence; if not, you have lost a few weeks and learned where the ceiling is.

---

## Summary table

Assuming the plan items are the ones you share in answer to question 3 (rows are placeholders until then).

| Item | What blocks it | Pile | First step this week |
|---|---|---|---|
| Biggest item on next quarter's plan | Whatever remains after dividing its estimate by 30 and sorting answers | Depends on the answer, mostly real or verification | Write down the divided-by-30 version and sort each blocker into real, inherited or verification |
| Anything needing legal, a customer's IT, a regulator or a partner | Their calendar, not your build speed | **Real** | Start the request now, in parallel, before building anything |
| Checking whether results are correct | No automatic check that runs on every change, or a single overloaded reviewer | **Verification** | Name the one check that would have caught your last bad change, and who builds it |
| Your "2x" | Not measured, only felt | Unknown | Choose one measure that cannot be gamed by volume and count it for before and after |
| The CTO's 10x target | Missing checks for 10x and unproven in the literature | **Verification** and judgment | Agree on one probe item with a written threshold and kill date |
| Things the agent cannot do yet | Unclear goal, missing check, or a real model limit | Inherited or verification | Start the impossible list with the next task that fails, and re-run it when a new model arrives |
