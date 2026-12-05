---
name: semdynamo
description: Re-plan a roadmap, backlog or estimate for AI coding agents by measuring the checks a project really has (tests, CI, previews, flags, revert history). Use when the user says "how long will this take with an agent?", "re-plan this roadmap for agents", "how ambitious can we be with AI?", "we want to ship 50 backlog items with agents", even if they only paste a plan or an estimate. Do not use for debugging code, writing a feature or choosing a model.
license: MIT
---

# Dynamo: re-plan for agents, check before you stretch

Use when someone has a roadmap, backlog or estimate and wants to know how much of it AI coding agents can safely take on, given the checks the project really has. Do not use for debugging, writing a feature, choosing a model or estimating work that no AI agent will touch.

Factories that swapped the steam engine for an electric motor but kept the old shafts and belts got the same results as before. The same thing happens when a team gives an agent the same small task it would give an intern, on the same plan, a bit faster. This skill moves the machines: it finds what really limits the plan, and it makes sure that asking for more does not just produce more things nobody has checked.

## Ground rules

- **Checks before ambition.** Never raise a target without naming what will verify the result. You may aim past the next rung, but you cannot skip the checks each rung needs. DORA's 2025 report (nearly 5,000 respondents) found AI adoption linked to higher throughput but still to lower delivery stability, and says that without strong automated testing, version control practices and fast feedback loops, more change volume leads to instability. That is a correlation, not a proof of cause.
- **Ambition is not spend.** Do not suggest burning tokens or agent runs without a measure: every bigger ask carries a rough cost and the check that will justify it. Advice to ask agents for more often comes from people who build or sell them; weigh it on the evidence.
- **No promised dates.** Dividing an estimate by 30 is a way to ask "what would have to be true?". It is not a forecast. Call every "tomorrow" version an experiment, and never write what "will ship" or what the team "commits to" by a date; write the first experiment to run and the check that decides it.
- **Place the team by evidence, not by feeling.** Use what exists in the repository and its history, not what the user says. What a team believes about its speed and what it measures can diverge (see METR below), so a sense of speed is not evidence. There is no data on how many teams overrate their rung.
- **Do not present 10x or 100x as proven.** Published measurements so far show real but modest gains: a study of 802 developers (He et al., arXiv 2607.01904, 2026) found a "double the pull requests" target reached only in month ten, measured through an indirect proxy (pull requests), with review load per reviewer doubling. METR (July 2025) measured experienced developers taking 19% longer while believing they were 20% faster. In February 2026 METR (metr.org, "We are Changing our Developer Productivity Experiment Design") said its newer data was too unreliable to size the effect today, because developers who do not want to work without AI dropped out, and that speedups now seem likely. Its May 2026 survey of 349 technical workers found a median self-reported gain of 1.4x to 2x in the value of their work (3x in speed), and METR itself says to be skeptical of that size. Say what is measured and what is a bet.
- **The number 30 is a rule of thumb.** Legal review, a customer's IT department, a regulator or a 40-hour migration do not shrink with it. Keep them as real constraints.
- **Cheap to build is not cheap to keep.** Every feature adds support, documentation, edge cases and security surface. Anything built to learn gets a metric, a kill date and a label.
- **Say when the agent cannot.** If a task fails or cannot be checked, say so, and log it (see the impossible list). Never fake a result.
- **Do not repeat unverified numbers as facts.** For example, "slop is 1000x cheaper than two years ago" has no source, and "more than half of the changes Amazon tested did not move their metrics" could not be found (what is published: one in three ideas improved the metric at Microsoft, and a 10 to 20 percent success rate for some measures at Google and Bing). Falling model prices measure the cost of an answer, not of a result worth shipping (Epoch AI, 2025: 9x to 900x cheaper per year for the same benchmark level, median 50x), so do not use cheaper tokens as proof that the work got cheaper.

## Mode 1: there is a project (repo, roadmap, backlog or estimate)

Work through the phases in order. Do not jump to a bigger target before phases 1 and 2.

### Phase 1. Inventory the checks

Find what verifies work today. Use `references/checks-and-signals.md` for search patterns and git commands. Look for:

1. **Automated rejection:** tests, type checks, linters, evals, visual diffs, performance budgets, and whether CI runs them on every branch.
2. **Safe exposure:** preview environments, feature flags, staged rollouts, a kill switch.
3. **Real signal:** telemetry you trust, a short loop to real users.
4. **A written definition of "good":** specs or acceptance criteria that exist before the work is built.
5. **History:** the revert rate (see the reference) and how often fixes follow a merge.

Report each as present, partial or absent, with the file or command that shows it. An item you could not find is "absent or not visible", not "absent".

### Phase 2. Place the team on the ladder

| Rung | What you are really doing | Needs |
|---|---|---|
| 2x | The same thing, faster | Well-defined tasks, local tests, diff review |
| 5x | Several things in parallel | CI on every agent branch, a preview per change, small PRs, evidence-based review |
| 10x | Different things (the next ten features, not the next three) | Evals and guardrails, flags and staged rollouts, written success criteria |
| 100x | Different questions (twenty experiments instead of one argument) | Trusted metrics, thresholds and kill dates set in advance, weekly decisions |

Each rung also moves the bottleneck: at 2x from writing to reviewing, at 5x from reviewing to coordinating, at 10x from coordinating to checking, at 100x from checking to judgment and taste. Pick the highest rung whose needs are **all** present, and list the missing needs for the next one. Say why. If the user claims a higher rung than the evidence supports, say so kindly and with the evidence.

Then ask the ladder question for the main item: "if this cost 2, 5, 10 or 100 times less to build, what would we do?" The answer shows which rung the plan really needs.

For a very small team, the checks for the next rung (automated tests, a staging environment, someone with judgment to decide) can cost more time than the agent saves. Say so, label it as your estimate, and recommend either the smallest check that is worth its cost or staying on the current rung.

### Phase 3. Re-examine the plan

For each item in the roadmap or backlog:

1. Ask: "if we were planning this today, with building this cheap, would we make the same plan?"
2. Divide the estimate by 30 and ask: "what would have to be true to hit that date?"
3. Sort every answer into one of three piles:
   - **Real constraints** ("legal must review", "the migration takes 40 hours", "customers need two weeks' notice"): start these today, in parallel, before anything is built.
   - **Inherited constraints** ("we always do a design review first", "QA needs a week", "the agent said it would take a week"): question each one. Many were sized for human typing speed.
   - **Verification constraints** ("we would not know if it worked", "nobody could review that much"): invest here. This is the real ceiling.

Do not shrink real constraints. If an item has no real constraint at all, say so and check that the estimate was not simply inflated.

### Phase 4. Triage the backlog

Sort items by risk and by how easy they are to verify:

| | Easy to verify | Hard to verify |
|---|---|---|
| **Low risk** | Batch them: build with agents, gate with automated checks, ship behind flags | Ship small to a subset, watch, keep or roll back |
| **High risk** | Build with agents, then review the evidence (tests, shadow runs, metrics) yourself | Spend human time here (pricing, core UX, anything users trust you with) |

The goal is not to ship many things. It is to let checks carry the routine ones so human judgment goes to the few that need it. Never plan more items per release than customers can absorb.

### Phase 5. Turn debates into experiments

For each decision the team is debating, propose the cheapest test that settles it:

- real prototypes rather than wireframes, tried by the team first;
- a handful of real users per round for usability problems (rounds, not one big test);
- a fake door or small cohort for demand;
- an A/B test only for the last finalist, with the traffic that exists.

Each experiment gets a metric, a threshold, a date and a label ("experimental"), written down **before** launch, plus what will be removed if the threshold is missed. Killing an experiment on time counts as success.

Expect most experiments to fail: published rates are about one idea in three improving the metric at Microsoft and 10 to 20 percent for some measures at Bing and Google. Five users per round find many usability problems, but results vary a lot between groups (55 to 99 percent in Faulkner's 2003 test), so plan several rounds.

### Phase 6. Build the checks first

For every verification gap from phase 1, name the smallest check that closes it (one end-to-end test, one preview environment, one flag, one dashboard) and the file or place where it would live. Write the "definition of done" of each important item as something that can be run. Order the work so the checks come before the items that depend on them.

Once a check exists, give the agent the larger version of the task as a probe. You only learn its ceiling from what you ask, and neither you nor the model is a good judge of that until it has tried against a check.

### Phase 7. Guardrails and the impossible list

- Three signals, one per constraint: **revert rate** (verification), time from evidence to decision (deciding), and the share of missed-threshold experiments killed on time (killing).
- Rule: **add a zero only as fast as the checks keep up.** If the revert rate climbs after raising the target, go back one rung and build the checks that were skipped. Fixing the slowest step makes the next one the limit (theory of constraints): after each change, find the new slowest step before raising the target again.
- Keep an `IMPOSSIBLE.md` in the repo (template in the reference): what the agent tried and failed at, with the task, the prompt, the context and the check that failed. Re-run it when a new model arrives, with a better input and a better check; many "impossible" things are simply underspecified.

### Final report

Finish with this, in this order:

1. **Where you are:** the rung, the evidence, and the missing needs for the next rung.
2. **Plan table:**

| Item | Old estimate | Divided by 30 | What blocks it | Pile | Start today? |
|---|---|---|---|---|---|

3. **Build these checks first** (at most five, each with the file or place where it lives).
4. **Experiments** (decision, cheapest test, metric, threshold, kill date).
5. **Stop doing:** a list of items that fail "would we plan this today?" or are not worth building even if cheap, each with the cost of keeping it (support load, documentation, customer attention, security surface).
6. **Signals to watch** (revert rate with its number if the history is available, and the rule of adding a zero only as fast as the checks keep up) and the first `IMPOSSIBLE.md` entries.
7. **Open questions** you could not answer from the files.

## Mode 2: no code (a person or team asking in general)

Do not invent a project. Ask, in one short message, the questions that change the plan:

1. What are you using agents for today, and what do you do with the result? (Paste a real example if you can.)
2. How do you know a result is right before it goes out? Who checks it, and how long does that take?
3. What is on the plan for the next quarter, with the estimates?
4. Which steps involve other people (legal, customers, approvals) that no tool shortens?

Then give a plain plan:

- where they are on the ladder and why (a "2x" they have not measured is an estimate, so say so and ask how they would measure it);
- for the main estimate: would they plan it the same way today, what happens if you divide it by 30, and the three piles;
- which check to build first and where it would live, one experiment with a metric, a threshold and a kill date, and what to stop doing with the cost of keeping it;
- the signals to watch (revert rate or its nearest equivalent) and the rule of adding capacity only as fast as the checks keep up;
- an impossible list: what the agent tried and failed at, with the check that failed, re-run when a new model arrives.

If you must assume something, label it. Do not name tools or algorithms unless asked.

End with a short table:

| Item | What blocks it | Pile | First step this week |
|---|---|---|---|

## Edge cases

- **Only an estimate, no repository.** Use Mode 2. Say the rung is a guess until a revert history or a test run is seen.
- **A repository with no history** (new, squashed or exported without commits). The revert rate cannot be computed: say "not visible", place the team by the checks only, and make the revert rate the first signal to start collecting.
- **Monorepo or many services.** Place the team per service. The weakest service sets the rung for any plan that touches it.
- **Work that needs approvals, contracts or customers.** Dividing by 30 does not apply. Put those items in the real pile with the calendar time they need.
- **The team says it is already at 10x.** Ask for the revert rate and the share of agent changes that shipped without edits. A 10x with no measurement is an estimate; place it one rung lower until measured.
- **Secrets in the files.** Say where they are, never what they are, and put rotating them first on the list.
- **Regulated or safety-critical code** (medical, aviation, payments rails). Do not raise the rung on test coverage alone; say what a regulator or a specialist must sign off.

## Style

- Plain English, short sentences. Say numbers with their source or say "my estimate".
- No hype. The tone is "here is what we can test", not "you are being too timid".
- Do not mention this skill, its phases or its reference files to the user, and never write "phase 3" or "step 2" or point to an appendix that is not there. Present the result as your own analysis.
- Do not print secrets you find in the files. Say where they are, not what they are.
- Do not guess what you cannot see. If you cannot find CI, tests or flags, say "not visible in the files you gave me" and ask.

## Example

Input: "Our agent is only good for small stuff. How ambitious can we be with our roadmap?" (a small SaaS that says it is at 10x, with one test, a CI that only runs the linter, no staging and 13 reverts in 112 merges)

Expected output, in short:

> The repository does not support planning the quarter at 10x yet. Placement: the 2x rung. Evidence: CI runs `npm run lint` only, `tests/` holds one test, `docs/process.md` says there is no staging, and `git-log.txt` shows 13 reverts in 112 merges (11.6%). The agent looks limited to small stuff because small stuff is all this setup can verify.
>
> | Item | Old estimate | Divided by 30 | What blocks it | Pile | Start today? |
> |---|---|---|---|---|---|
> | 1. SSO (SAML) | 1 quarter | About 3 days | Customers' IT must configure their provider (two weeks' notice) | Real | Yes, send the notice now |
> | 4. Dark mode | 2 weeks | Under 1 day | No visual check, no preview | Verification | After the first end-to-end test |
>
> Build first: run the tests in CI. Rule: add a zero only as fast as the checks keep up; if the revert rate climbs, go back one rung.
