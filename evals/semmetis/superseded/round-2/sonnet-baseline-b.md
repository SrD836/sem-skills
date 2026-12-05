# Verdict

The 30 % claim is **unproven**, not refuted. The Friday ban isn't supported by the evidence behind it. A tiered review setup fits your hours. Reading every agent PR carefully doesn't.

## 1. Does 30 % hold?

Your data can't say. The eight estimates compare predictions with actuals, and you have no baseline without the agent.

- **What they do show:** you predicted 385 minutes and the tasks took 565, which is 47 % over. The median task ran 41 % over. Five of the eight overran, two were on target and one finished faster. The two largest tasks overran the most (120 → 200 and 30 → 90).
- **What they don't show:** how long the same tasks would have taken by hand.
- **"Faster" isn't defined.** It could mean output (PRs and lines), time to merged-and-stable, or total person-hours including review and rework. Output is the easiest to inflate. Last week's 30 PRs would cost about 12.5 hours (30 × 25 min) to read carefully, and that time lands on you.
- **Perception can be wrong.** METR's 2025 randomised trial found experienced developers were slower with AI while believing they were faster. Those tools were earlier than yours, so treat it as a warning, not a verdict.

**How to find out (six weeks, report around 15 January):**
1. At task start, flip a coin per task (stratified by size and risk) to decide agent or by hand. Exclude learning tasks, since speed isn't their goal.
2. Log all human hours: steering, review, rework, and bug fixes within 14 days of merge. Also log reverts and incidents.
3. Compare medians and ratios. With about 20–30 tasks the interval will be wide, so you'll only detect a large effect. Say that up front.
4. For a free, confounded baseline, pull cycle times for similar tickets from before the agents.
5. Don't run the Friday experiment at the same time, because it would muddy the result.

**To the CTO:** "Our estimates run about 47 % low. We have no evidence for or against 30 %, and we'll have a measured number by mid-January."

## 2. What to hand over, steer or keep

| Task | Mode | Human role |
|---|---|---|
| Admin CSS (C1, V1) | **Hand over** | Check a screenshot. |
| Email templates (C2, V1) | **Hand over** | Render preview, one skim. |
| CSV exports (C3, V2) | **Hand over, with a hard check** | Reconcile totals against a source query and last month's finance export. One reviewer. |
| Search indexing (C3, V2, F4) | **Steer** | A human writes the design and a test comparing old and new index output on a snapshot. The agent drafts. The author must be able to explain it, since it will be maintained. Run it on staging data. |
| Price rounding (C5, V3, F3) | **Human-led** | A human decides the rule (integer cents or decimal, and the rounding mode) and writes the tests first. The agent only does mechanical edits. Two readers. |
| Analytics SDK (learning) | **By hand** | One person writes it. The agent can answer questions but doesn't author. |

**Hours:** your task estimates total 40 h, but two weeks is 80 person-hours. Scaled by the 47 % overrun, the tasks are about 59 h. Add about 19 h of tiered review (below) and you're at about 78 of 80 hours. Reading everything carefully would add about 25 h and break the budget. Don't add scope.

## 3. Cleo's session

Of eight replies, six were bare approvals ("yes", "ok", "continue", "yes", "ok", "lgtm"). The one real question was "why does this use floats for money?", and the answer got an "ok". That's a real flag that was dropped, and it sits in the same area as your highest-cost task. Check whether that cart code is merged and whether it touches the rounding bug. This is one session and a process problem, not a Cleo problem: approval costs nothing, and the opening instruction ("handle discounts") had no rounding rule or tests.

## 4. Review setup

- **Tier by risk.** Authors label PRs, but anything touching money, payments, auth or migrations is automatically high, whatever the label. The 600-line "low" PR shows labels drift.
- **High (about 4 a week):** tests agreed by a human before the code, two readers (neither the one steering the agent), and the author's note of what they verified. About 200 minutes.
- **Medium (about 8):** one careful 25-minute read, starting with the tests and the risky hunks. About 200 minutes.
- **Low (about 18):** CI plus a quick skim, which I've assumed at 5 minutes (about 90 minutes). Add a weekly audit of 3 random low PRs read fully (about 75 minutes). If the audit finds problems, tighten the tiers.
- **Total:** about 9.4 h a week, against 12.5 h for reading everything.
- **Size cap:** reject or split PRs over a set size (say 400 lines) unless they're mechanical and come with the generating command.
- **Budget and queue limit:** set a review budget of about 10 h a week. When the queue exceeds it, stop the agents opening new PRs, because review capacity is your real throughput limit.
- **Protect the team:** rotate a daily review lead, keep careful-read blocks to about 90 minutes, and put review time on the board as work.
- **Make approval cost something:** the reviewer writes one line on what they checked, and any "why?" question must be answered before merge.

## 5. The Friday ban

I believe the chat means Microsoft Research and Carnegie Mellon's 2025 survey of 319 knowledge workers. Please check the link. If so, it was self-reported and correlational. It found that people who trusted the AI more reported using less critical thinking, and people more confident in their own skills reported using more. It didn't show that AI makes people stop thinking, it didn't study developers, and it said nothing about days of the week.

A ban would also miss the problem. You'd think on Friday, then rubber-stamp the rounding fix on Tuesday. It would slow Fridays, breed resentment and confound your measurement.

**Say instead:** "The risk is cheap approval and unpracticed skills, so we'll fix that directly. Risky work stays human-led, every PR needs a real review note, and each person gets a hand-written learning task each sprint, like the SDK. If people want agent-free time, make it a voluntary block. We'll revisit it with our own data in January."
