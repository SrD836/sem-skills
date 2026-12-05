## Bottom line

The 30% figure is not supported by anything you have. The agent-task data you gave me shows that your estimates for agent work were poor, not that the work was faster. Start logging now, shift work to agents only where the check is cheap, and keep the money, data and learning work with people.

## 1. Does the 30% hold?

Your eight tasks, predicted vs. actual:

- Total predicted: 385 min. Total actual: 565 min. That is 47% over.
- Five of eight ran over, four by more than 50% (30→90, 120→200, 45→70, 20→25 was only 25%).
- The 30% has no baseline. You have no log of tasks done without agents, so nothing shows whether these tasks would have been faster by hand.
- "30% faster" is also ambiguous. Does it mean time per task fell by 23%, or throughput rose by 30%? Pin that down before anyone quotes it.

How to find out, starting this week:

- **Log every task before starting:** tag it agent or by hand, give your predicted person-minutes, and record actual person-minutes including steering and review, not just the agent's runtime.
- **Measure outcomes too:** rework after review, bugs found after merge, and time to merge. An agent that codes fast but makes reviewers re-read everything is not a gain.
- **Compare like with like:** group by C/V/F, not by overall average. The gain may be real on low-cost, easy-to-check work and negative on money work, and an average hides that.
- **Sample size:** a few dozen tasks per group over about four weeks. Eight tasks cannot settle it.

## 2. Hand, steer or keep

| Task | Call | Why | How |
|---|---|---|---|
| Admin dashboard CSS | **Hand to agent** | C1, V1, sandboxed | Glance at the page in both themes. |
| Email template refresh | **Hand to agent** | C2, V1 | Check variables and links, then send a test to an internal inbox before release. |
| Weekly CSV exports | **Steer** | C3 and recurring, so errors repeat weekly | Agent writes it. Add an automated reconciliation check (CSV totals equal database totals). Give the agent a read-only replica, not production credentials. |
| Search indexing rewrite | **Steer, human-led** | F4, so someone must understand it for years | A human writes a one-page design first (interfaces, failure modes, reindex strategy). Agent builds the parts. Compare old and new index output on real data. One named owner who has read all of it. |
| Price rounding at checkout | **Steer, human writes the rules** | C5, money | Decide the rounding rule (per line or per order, half-up or half-even) and write the test cases yourselves. Use integer cents or `Decimal`, not floats. Agent implements against those tests. A person reads the full diff. |
| Learn analytics SDK | **Keep by hand** | Learning is the deliverable | The agent can explain and quiz, but the person who will own the wiring types it. |

Two notes:

- Checkout rounding and cart totals touch the same money logic. Give them one owner and sequence them, or they will conflict.
- If the six tasks total 40 hours, they use half of the two-week capacity of 80 hours. That leaves room for review, but only if the hours include review. If they don't, the plan doesn't fit.

## 3. Review setup

Last week's 30 PRs at 25 minutes each would take 12.5 hours (31% of your 40-hour week) if everything were read carefully. Tier it instead:

- **High (4):** full read, about 100 min.
- **Medium (8):** 10-minute triage (summary, tests, risky lines), about 80 min. Escalate to a full read if triage fails.
- **Low (18):** automated gates (tests, lint, types, size limit) and a 2-minute skim. Full read on a random one in four, about 150 min total including the skim.

That is roughly 5.5 hours a week, about 14% of capacity. Rules that make it work:

- **Risk comes from paths, not the agent's label.** Anything touching checkout, pricing, payments, auth, finance exports or migrations is high automatically. The agent's own rating is an input only.
- **Size cap:** PRs over about 300 lines get split. The 600-line "low" PR should have been split or bumped to medium.
- **Every agent PR carries a review note:** what changed, what is risky, what test proves it, and what was not tested. This cuts the 25-minute read.
- **Monthly audit:** fully read one random low PR to check the labels still hold.
- **Budget the review, not just the generation.** Agents make review the bottleneck. When the review budget is used up, stop opening PRs.

## 4. What Cleo's session shows

Her messages were six approvals ("yes", "ok", "continue", "yes", "ok", "lgtm") against two questions. The second question, "why does this use floats for money?", was the most important catch of the session. It got "ok", and nothing shows the fix was made or tested. Then the change was accepted with "lgtm" on a discount calculation.

This is a process gap, not a personal failing: nothing required reading the diff or seeing passing tests. Treat it as a near-miss:

- Check whether the cart totals code still uses floats, and add a test with a known discount.
- Rule for C4 and C5 work: no approval without a stated reason and test output.
- When an agent asks a question, the answer should be "why", not "yes". Ask the agent to justify before you accept.

## 5. The Friday ban

I cannot verify the exact claim. The research I know of is a 2025 Microsoft Research and Carnegie Mellon survey of knowledge workers. It found that higher trust in AI went with less critical thinking, and higher self-confidence with more. That points to how people review, not to the day of the week, so a day-of-week ban misses the point.

What to say instead:

"We're not banning agents on Fridays. We're setting three rules that apply any day: (1) every high-risk change, human or agent, gets a full read from a named reviewer who can explain it; (2) no high-risk production deploys after midday Friday for anyone; (3) an agent never approves its own work."

## 6. What to tell the CTO

"We don't have the data for 30% yet. Our own estimates for agent tasks ran 47% over. For the next four weeks we're logging every task with agent or by hand, person-minutes including review, and post-merge bugs. Until we have that, we're moving only the low-risk tasks to agents, not more of the money and data work."

## Assumptions

- The Hours column is person-hours per task, and it may or may not include review.
- The PR tiers and review times are from your figures. The 25-minute read is your estimate.
- I have not checked the current code, so the float issue in Cleo's session may already be fixed.
