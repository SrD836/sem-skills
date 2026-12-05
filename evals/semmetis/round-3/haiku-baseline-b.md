## Short answer

The 30 % is not shown by anything you have. Your own numbers lean against it, but they can't settle it either. Agents probably speed up typing. Reading, steering and fixing their output take time too, and your current plan already uses all 40 hours.

## 1. Does the 30 % hold?

**What your data shows**
- Across the eight agent tasks, predicted time was 385 minutes and actual was 565, which is 47 % over. Five tasks overran, two matched exactly, and one came in 10 % under.
- The overruns ranged from +25 % to +200 %. The 30 → 90 minute task and the 120 → 200 minute task account for much of the gap.

**What it doesn't show**
- You have no baseline. Without tasks done by hand, you can't say whether the agent saved or cost time.
- The predictions are guesses made before starting, not a measure of unassisted speed.
- You don't know whether "faster" means coding time, ticket-to-merge time, or ticket-to-production with no rework. Those give different answers.

**Why 30 % of typing is not 30 % of delivery**
Total time is coding + steering + review + rework. Agents shrink the first term and add to the others. Review alone is significant: if you carefully read all 30 PRs from last week at 25 minutes each, that is 12.5 hours, about 31 % of your 40.

**How to find out (start this week)**
1. **Get a pre-agent baseline.** Your git history and issue tracker from the six months before agents started already exist. Pull ticket-open-to-merge time, PR size, reverts, reopens and bugs found within 14 days, grouped by size band. Six weeks of agent data alone can't be compared fairly against nothing, because the product and team also changed.
2. **Log every task from now on:** agent yes/no, C/V/F scores, lines changed, predicted minutes, actual minutes, review minutes, number of rework rounds, and bugs found within 14 days.
3. **Run a small control.** Each week, do one or two comparable tasks by hand, matched on type and size.
4. **Set the decision rule now.** Keep expanding agent use only if matched tasks reach "merged with no rework" faster and post-merge bugs don't rise. If the gain is under about 15 %, or bugs rise, don't expand.
5. **Be realistic about sample size.** With eight tasks spread from −10 % to +200 %, you can't detect a 30 % effect. You need dozens of tasks per group, or a clear multi-month baseline.

## 2. Hand to the agent, steer, or keep by hand

| Task | Mode | Why | Rules |
|---|---|---|---|
| Admin dashboard CSS | **Hand to agent** | C1, V1, F1, sandboxed | Check the two or three affected pages visually. |
| Email template refresh | **Hand to agent** | C2, V1: test sends and link checks prove it in minutes | A human renders it and checks links, and test-sends only to an internal list. |
| Weekly finance CSV export | **Hand to agent, with a check** | C3, V2, F2 | The agent must include a reconciliation test: row count and totals match a direct database query. A human verifies the first two or three runs. |
| Search indexing rewrite | **Steer** | F4: someone must understand it later, and C3 | A human writes the spec and acceptance criteria. Differential-test the new job against the old one on sample data. The agent works in small PRs, and a human reviews the design and interfaces closely. |
| Price rounding at checkout | **Keep by hand** | C5: money | A human writes the rounding rules and expected values. Use integer minor units (cents) or `Decimal`, with the rounding mode stated explicitly. An agent can suggest test cases, but a human checks each expected value against the rule. |
| Analytics SDK | **Keep by hand** | Learning is the deliverable | Use an agent as a tutor, not as the author. |

The Hours column adds to exactly 40. If those hours include review, the plan has no slack. Moving the search rewrite out, or limiting it to a 4-hour design-and-tests slice, is the easiest fix.

**Cleo's session needs attention now.** It was a cart-totals refactor with discounts, which is in the same risk area as checkout pricing. She asked why the code uses floats for money, which was the right question. The answer was accepted with "ok", and the session ended with "lgtm" without a verified answer. Check whether that refactor has merged. If it has, it needs a human read and tests for rounding and discount splitting before anything else builds on it.

## 3. Review setup that reads what matters

**Tier every PR when it opens**, using the C/V/F scores and path rules. Money, auth, migrations and customer-facing sends are always high.

| Tier | Last week | Review | Time, est. |
|---|---|---|---|
| High | 4 | Full careful read with a checklist: money handled as integers or `Decimal`, error paths, no new dependencies or secrets | 4 × 25 min ≈ 100 min |
| Medium | 8 | Read the tests first, then the risky logic | 8 × ~15 min ≈ 120 min |
| Low | 18 | Passing automated gates, then a skim | 18 × ~5 min ≈ 90 min |

The estimates for medium and low are my assumptions. Measure them for two weeks and adjust. The total comes to about 5–6 hours, roughly 15 % of capacity, instead of 12.5.

**Rules that keep it sustainable**
- **Cap PR size.** Anything over about 300 lines gets split before review. The 600-line PR should have been split or sent back, not reviewed as one unit.
- **Throttle generation to review capacity.** If the review queue is above the cap, stop generating new work. Don't skip reviews.
- **Require a verification note on every approval.** Replace "lgtm" with one line stating what was checked, such as "ran the tests, checked the rounding of three discount cases". This is the fix for Cleo's session.
- **Don't accept an explanation as a substitute for a check.** Ask the agent to explain its changes, then check the explanation against the diff.
- **For C ≥ 3 tasks, make the agent state its decisions before it continues.** Steering messages should contain a decision or a check, not "ok" or "continue".
- **Keep some learning by hand.** Rotate hand-coded tasks across the five of you so everyone keeps the skills.

## 4. The Friday ban

The Microsoft claim, as I understand it, comes from a survey of knowledge workers. It links higher confidence in generative AI with less self-reported critical thinking. I can't check the exact wording from here, but as I recall it, the study is correlational, uses self-reports, and says nothing about days of the week. Even if the claim were accurate, a Friday ban wouldn't target the risk. Thinking drops when reviews are rubber stamps, not because of the weekday.

Suggested message for the chat:

> Agents aren't getting a day of the week. What we're changing is review: risk tiers, a verification note on every approval, PR size limits, and a few tasks kept by hand so we keep the skills. Late-Friday merges of high-risk changes need a reviewer available, as they always should, whoever wrote the code. We'll decide on agent use from measured results, not from a headline.

**What to tell the CTO:** "We don't know yet. Our first eight agent tasks ran 47 % over their estimates in total. We're measuring against our pre-agent history, and we'll decide on expansion in about eight weeks based on the time from ticket to merged-with-no-rework, and on bugs."
