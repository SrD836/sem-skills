# Next two weeks: what to hand off, steer, or keep

## The short answer

- Your judgement isn't gone, but you aren't using it where it matters most.
- Your friend is wrong that a study proved damage, and wrong that you should stop. The narrow point underneath is right: passive use makes you understand less.
- Plan around a 40-hour budget (2 × 20 h). Your tasks don't fit it, so one has to wait.

## Am I surrendering my judgement?

Partly, in the session you showed me, and on the task where it costs most.

- **Your replies:** 13 replies. One was the instruction, one was a question, and 11 were bare approvals ("yes", "continue", "lgtm", "merge it").
- **The spec:** The whole spec for a cost-5 payment task was one line: "add retry logic for the failed payment webhook". You handed over the design decisions, not just the typing.
- **The one question:** "Why did you change the idempotency key?" was exactly the right thing to ask. It was also the only one in the session. The next reply was "yes", and I can't see the agent's answer, so I can't tell whether it satisfied you.
- **Your estimates:** You predicted 260 minutes and took 375. Four of six tasks ran 50–100% over, and the other two were on time or 5 minutes early. Multiply your estimates by 1.5 for now. Six data points is thin, but the direction is clear.
- **Do this Monday, first hour:** If that retry code is merged or live, re-read the idempotency-key change line by line. A wrong key on a payment retry can charge a customer twice or skip a charge.

## Who does what

| Task | Mode | Why |
|---|---|---|
| Footer | **Hand off** | Cost 1, a screenshot proves it |
| Date utility tests | **Hand off** | A test proves it. Ask for DST, leap-year, month-end and timezone cases. Skim the test names and break one util on purpose to confirm a test fails. |
| PDF template | **Hand off, with gates** | Customers see it. Render 3–5 real invoices (anonymised) before and after, check the totals in the PDF match the computed totals, and look at long names and page breaks. If the diff touches anything outside the template or styling, stop. |
| Production column | **Steer, and run the prod step yourself** | The agent drafts the migration and a rollback, and you read every line. Rehearse on a restored backup. Make it additive (nullable or defaulted) and deploy it before the code that uses it. |
| Stripe webhook retries | **Keep the core, steer the rest** | See below |
| Queue migration | **Steer, you write first** | You're learning it. See below. |
| Auth refactor | **Defer** | See the budget |

**Stripe retries (cost 5, hard to verify):**
1. Write a plain-text spec before any code (about 1.5 h):
   - which events you handle
   - what the idempotency key is built from
   - retry count and backoff
   - how duplicate and out-of-order events are handled
   - what happens on permanent failure
2. Write or rewrite the idempotency and state-transition function yourself. The agent does the scaffolding and tests.
3. Ask for small PRs. Any hunk that doesn't map to a line of your spec gets a "why?", and you wait for a real answer.
4. Verify in Stripe test mode with the CLI: replay the same event twice, deliver events out of order, make your endpoint return a 500 and then succeed. Passing means exactly one charge, one email and one state change each time.

**Queue library (learning):**
1. Read the concepts docs and write a toy job by hand with no agent code (about 1.5 h).
2. Use the agent as a tutor, asking "why" and "what happens if". Let it do the mechanical porting.
3. Write the retry, crash and duplicate handling yourself. Before each test run, write down what you expect to happen.
4. Run the old and new jobs side by side for several nights and compare outputs before cutting over.
5. At the end, sketch from memory what happens when a worker dies mid-job. If you can't, you haven't learned it yet.

## Budget

Assumptions: the Hours column is time that needs you, and it includes reading each task's PRs. I applied your 1.45× overrun (375 ÷ 260).

| Task | Adjusted hours |
|---|---|
| Footer | 1.5 |
| Date tests | 3 |
| Column | 4.5 |
| Stripe | 11.5 |
| Queue | 8.5 |
| PDF | 7 |
| **Planned** | **36** |
| Auth refactor | 13, deferred |

Your task list adds up to 34 h, about 49 h adjusted, against 40 available. Deferring auth leaves 4 h of slack. Auth has the biggest blast radius and you'd tackle it with tired review attention. If Stripe merges early, spend about 2 h having the agent write characterization tests that pin current auth behaviour. That makes the later refactor checkable.

**Week 1 (7–11 Dec):**
- Mon: re-read the idempotency change, then hand the footer and date tests to the agent.
- Mon–Wed: column migration. Rehearse on a backup, run prod mid-week.
- Tue–Thu: Stripe spec, then small PRs.
- Fri: no deploys. Review and log.

**Week 2 (14–18 Dec):**
- Mon–Tue: finish and merge Stripe, so it runs on real traffic for a few days before Friday.
- Mon–Thu: queue work, with the side-by-side run starting midweek.
- Wed–Thu: PDF template, mostly agent-driven.
- Fri: no deploys. Review and log.

## Reviewing the agent's PRs

- **Risk by path, not by feel:** Anything touching payments, auth, migrations, money maths, dependencies or secrets is at least medium, whatever its size.
- **Read times:** 2 high × 20 min, 4 medium × 20 min, and 8 low × about 7 min (CI green, skim, scope check) comes to about 3 h a week. Reading all 14 carefully would be 4.7 h, which is affordable. The triage frees time for the six risky ones.
- **The 520-line "low" PR:** Cap diffs at about 300 lines. Over that, ask the agent to split it, or review it as medium unless it's generated or mechanical.
- **Before merging a medium or high PR:** Write one sentence: "This could fail by ___; I checked by ___." If you can't, don't merge.
- **Weekly spot check:** Pick one merged low PR at random and explain it without the agent, in 10 minutes.
- **Red flag:** A whole session on a cost-4 or cost-5 task with zero questions or corrections. Don't game it as a metric.
- **Log per task:** Mode, predicted minutes, actual minutes, what you rejected or changed, and any bug found later. Recompute your multiplier after two weeks.

## Is my friend right?

No on both counts.

- **The study:** I assume they mean "Your Brain on ChatGPT" (MIT Media Lab, 2025). It had 54 students writing essays, with EEG. The ChatGPT group showed weaker brain connectivity and worse recall of their own essays. It was a small sample, and only 18 people did the last session. It was a preprint when it came out, and I don't know its current status. The authors objected to "brain damage" headlines. It measured engagement and recall during essay writing, not lasting harm, and not coding.
- **What it does support:** Letting the tool do the thinking means you remember and engage less. That matches your reply log.
- **A closer study:** Anthropic researchers (my maker, so weigh that) ran an experiment where developers learned an unfamiliar library. As I recall, those using AI scored lower on a later comprehension quiz with little speed gain, and those who asked conceptual questions did better than those who delegated the code. I'm going from memory of the January 2026 paper, so check it before quoting it. It supports using the "steer, you write first" mode on your queue task.

Keep the agents. Change how you use them on anything you must understand or answer for.
