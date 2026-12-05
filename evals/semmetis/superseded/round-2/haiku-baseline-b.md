## Short answer

The 30 % claim is not supported by anything you have. Your eight-task log shows the opposite direction, and it has no baseline. Delegate the low-cost, easy-to-check work, steer the search rewrite, and keep the price rounding and the SDK learning by hand. Review by risk tier, not by volume.

## 1. Does the 30 % hold?

Your data does not test it:

- **No baseline.** Predicted and actual times are both for agent-assisted work. Nothing shows how long those tasks would have taken by hand.
- **The estimates ran low.** Predicted total was 385 minutes and actual was 565, so tasks took 47 % longer than predicted. The median task was 40 % over. Five of eight ran long, two were on time, and one ran 10 % short.
- **Writing speed is not delivery speed.** Your 30 PRs last week are a count of output, not a measure of finished, correct work. One was 600 lines.

To find out:

1. **Pull a historical baseline.** From the last 3–6 months before agents, take tickets in the same categories (CSS, exports, templates, jobs) and measure start-to-merged-and-deployed time, not coding time. Compare the same categories now. Task mix and holidays will confound this, so treat it as rough.
2. **Run a small paired test for four weeks.** For comparable tasks, alternate agent and by-hand. Log every hour, including review, rework and fixes after merge. Twenty pairs gives a rough answer.
3. **Count the whole cost.** Include review time, rework cycles, reverts, and bugs found in the two weeks after merge.
4. **Decide the threshold before measuring.** For example: "If agent tasks are not at least 15 % faster end-to-end, with no more escaped defects, we don't claim a speedup."

Until then, tell the CTO: "We don't know yet. Our first sample says estimates were 47 % low. We'll report cycle time and escaped defects in four weeks."

## 2. What to hand off, steer or keep

| Task | Mode | Why | How to check |
|---|---|---|---|
| Admin dashboard CSS | **Delegate** | C1, V1, sandboxed | Screenshot check, then a quick skim |
| Email template refresh | **Delegate** | C2, V1 | Send test emails to a seed inbox; check links and rendering |
| Weekly finance CSV export | **Delegate, with a reconciliation test** | C3, V2, low learning value | Totals must match the source system; finance compares one export to a manual one |
| Search indexing rewrite | **Steer** | C3, F4: someone will maintain it for years | A human writes the design and the tests first. The agent implements in small PRs, and a named owner reads each one. Run it against a staging index. |
| Price rounding at checkout | **Keep by hand** | C5: a wrong result costs money directly. V3: hard to verify without reading. | Write the logic yourself using integer minor units, not floats. Agents can draft test cases, which a human reviews. |
| Learn analytics SDK | **Keep by hand** | The learning is the deliverable. If an agent does it, nobody learns it, and F3 means someone must later understand it. | Agent can act as a tutor and explain docs. The person doing the learning writes the wiring. |

Planned hours: 16 by hand, 12 steered-or-delegated for the search work and the easy tasks... more precisely, 12 hours of delegated work, 12 steered, 16 by hand. That sums to 40, which is your whole capacity. **There is no slack**, and review of agent PRs may not be in those numbers. If it is not, you are over budget by about 4–6 hours a week.

**Cleo's session is the warning sign.** Cleo sent six one-word replies ("yes", "ok", "continue", "lgtm"). The only question that read the code was "why floats for money?", and that is the right question. The cart totals function with discounts sits on the checkout money path, so it needs a human read now. Check whether floats were replaced with integer cents. If not, fix it before it ships.

Also: production or finance data should only reach agents read-only, and non-sandboxed work should run in staging.

## 3. Review that reads what matters

Tier each PR by risk and size, not by who wrote it or how it looks:

- **High risk** (money, auth, personal data, schema, anything touching checkout): a second person who did not prompt the agent does a careful read, about 25 minutes. Tests come first.
- **Medium** (new logic, the search rewrite, the finance export): author writes a short note on what they checked. Reviewer reads the diff hot spots, about 10 minutes.
- **Low** (CSS, copy, templates): tests, linter and a visual check, plus a 2–3 minute skim.
- **Size cap:** anything over about 300 changed lines is split or re-classified as medium at least. A 600-line "low" PR is not low.

Require every agent PR to state: what the agent was asked to do, what the author verified, and what the author did not read. "lgtm" alone is not a review. At last week's mix, this tiering costs roughly 4 hours a week (4 high × 25 min, 8 medium × 10 min, 18 low × 3 min), which is affordable if it is budgeted.

To keep skills alive, have each person do at least one hand-written task per sprint, and make the author of any agent-written change explain the risky parts in their own words in the PR.

## 4. The Friday ban

I would not endorse it as stated. The research I recall from Microsoft Research and Carnegie Mellon (CHI 2025) was a self-report survey of knowledge workers. It found that people who trusted AI more reported less critical thinking. It did not show that AI makes people stop thinking, and it said nothing about weekdays. A Friday ban targets the calendar, not the behaviour that causes the problem, which is merging unread changes.

A better message for the chat: "We're not banning a day. No agent-written change merges unless a named reviewer can explain its risky parts. High-risk changes follow our normal deploy rules, and we'll check whether it works in four weeks." If you want a Friday rule, justify it on deploy risk, not on thinking.

## This week

1. Read Cleo's cart totals change and check for floats.
2. Confirm whether the 40 hours include review. If not, cut planned hours.
3. Assign a named owner to each task.
4. Start the baseline pull and the paired test.
5. Adopt the three review tiers and the PR note template.
