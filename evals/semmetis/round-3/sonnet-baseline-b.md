# Summary

You can't tell whether the 30% is real from what you have now. Your data shows slipping estimates, not speed. Next week, hand the cheap checkable work to agents, steer one task, and keep the two high-stakes or learning tasks by hand. For review, spend your reading time by risk instead of reading everything. The Friday ban rests on a study that doesn't support it.

## 1. Does the 30% hold?

**Your timing data can't tell you.** Your eight tasks add up to 385 predicted minutes and 565 actual, which is 47% over. Five of the eight overran by more than 20%. One came in under, and two matched exactly. The worst were 30→90 and 120→200. This shows the team underestimates agent-assisted work. It says nothing about speed, because you have no baseline without the agent. If the CTO's 30% came from estimates or self-reports, it is probably inflated. The 2025 METR trial found experienced developers were slower with AI tools while believing they were faster. I'm citing that from memory, so check it before you quote it.

**Review is a hidden cost.** Last week's 30 PRs at 25 minutes each would be 12.5 hours of careful reading. That is 31% of your 40 hours, and it is the same size as the speed-up being claimed.

**Your plan has no slack.** The task table sums to exactly 40 hours. If those hours exclude review, you are already over capacity. At a 47% overrun, 40 planned hours become about 59.

**How to find out:**
- **Pull history first.** Use tickets and git to get cycle times (first commit to merge, and to a stable production state) for comparable work before about 23 October. This is cheap, but it is confounded by Black Friday and holiday load.
- **Randomize where it's safe.** For low-risk tasks (C≤2), assign "agent" or "by hand" by coin flip within the same task type and the same person. Never randomize high-risk work. Measure the whole path: start to merged, plus review minutes, rework, and defects or reverts within 30 days. Don't count PRs or lines.
- **Expect it to be slow.** If task durations vary by about ±70% (my assumption), detecting a 30% effect needs roughly 80 tasks per arm. Fewer tasks will only show large effects, so plan for two to three months.
- **Ask the CTO** what the 30% was measured on.

## 2. Hand over, steer, or keep

| Task | Decision | How |
|---|---|---|
| Admin CSS (3h) | **Hand over** | The sandbox protects you. A before/after screenshot is the review. |
| Email templates (4h) | **Hand over** | Use render previews or snapshot tests. Make sure nothing can send real mail outside staging. |
| Finance CSV exports (5h) | **Hand over, with a gate** | Write the acceptance test first: totals reconcile to the database, and finance spot-checks one export. |
| Search indexing (12h) | **Steer** | F=4, so a person must understand it. A human writes the design and the acceptance checks, such as diffing old and new index output on a snapshot. The agent works in small PRs, and a human reads every line. |
| Price rounding (6h) | **Keep by hand** | C=5. A human defines the rules with finance (rounding mode, tax and discount order, integer cents or decimal). A human writes the tests and the code. An agent may generate edge cases or give a second opinion, and it doesn't write the fix. |
| Analytics SDK (10h) | **Keep by hand** | Learning is the point. Use the agent as a tutor after an honest attempt, and for boilerplate or tests afterward. Then have that person explain the SDK to the team. |

That is 12 hours handed over, 12 steered, and 16 kept by hand. Don't spend any saved hours on extra scope until you've measured. If the week overruns, drop something from the handed-over group first and protect rounding.

## 3. Cleo's session

Of eight replies, seven were approvals ("yes", "ok", "continue", "lgtm"). The one real question was "why does this use floats for money?", which is the right question. It was followed by "ok" and "lgtm", so the answer didn't change anything. This is one session, and it is a process problem more than a Cleo problem. The opening prompt also never specified a money type.

- **Audit that change now.** Check whether the cart-totals refactor merged, and whether it feeds the checkout rounding bug.
- **Make approval cost something.** Before approving a plan, the approver writes one line saying what it does.
- **Require evidence.** The agent must report which tests it ran and what it is unsure about.
- **Answer questions in writing.** A question like the one about floats gets a written answer before work continues.

## 4. Review setup

- **Classify by area, not just size.** Anything touching money, auth, personal data or migrations is high-risk regardless of size.
- **Cap diff size.** Send back anything over about 400 lines to be split. The 600-line "low" PR is the example. No one can read it carefully in 25 minutes.
- **Set the bar for approving.** The person who steered the agent owns the PR. Approving means "I can explain this".
- **High-risk (4 PRs):** the human writes the tests before the agent starts. Two reviewers read it. That is 8 reads × 25 minutes, or 200 minutes.
- **Medium (8 PRs):** one careful read of the diff, not the agent's summary. Revert the change and confirm the new tests fail. That is 200 minutes.
- **Low (about 17 PRs):** CI, lint, types and visual diffs gate it, then a 5-minute skim each. Add a careful read of a random 1 in 6 as an audit, and use the defects found to tune the tiers. That is about 85 + 75 = 160 minutes.
- **Total:** about 9.5 hours instead of 12.5, aimed at where it matters.
- **Protect people.** Cap careful reviews at about two per person per day. Rotate reviewers, and don't let someone be the only reviewer of what they steered, except on low-risk work.

## 5. The Friday ban

The study they probably mean is the Microsoft Research and CMU survey of about 319 knowledge workers, from 2025. As I remember it:
- It was self-reported and correlational.
- It found that people with more confidence in AI reported less critical-thinking effort.
- It wasn't about developers or about Fridays.
- It didn't measure lost skill.

"AI makes people stop thinking" overstates it. A weekday ban also doesn't fix the failure you actually have. Cleo's rubber-stamping, if it's typical, can happen Monday to Thursday. It would also forbid safe hand-offs like CSS on Fridays.

**What to say:** "We take the concern seriously, but the study doesn't support a Friday rule. We'll decide by task risk instead."

Add a small deliberate by-hand quota, such as the SDK and rounding work. Add a weekly 30-minute session where someone explains a randomly chosen agent PR. If people like a voluntary no-agent day, that's fine, as long as nobody cites the study as the reason.
