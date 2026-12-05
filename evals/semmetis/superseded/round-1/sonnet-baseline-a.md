# Plan for 7–18 December

## 1. Your numbers

**Time budget.** The 7 tasks add up to 34 hours. Your six logged tasks took 375 minutes against 260 predicted, so you run about 1.45× over (median about 1.5×). The overruns came on the bigger or vaguer tasks (20→40, 90→150, 45→70). The well-defined 15-minute task was exact. Scaled by 1.45, the 34 hours become about 49 hours, and you have 40. I'm assuming your hours already include review time. Seven tasks don't fit, so I cut two.

**Your replies.** 12 of 13 were approvals of two words or fewer, and the last two, "lgtm" and "merge it", were on a cost-5 Stripe task. The one real question, about the idempotency key, was the right one. I can't see what you read between messages, so this is only evidence, not proof. Still, it fits your suspicion. You aren't giving up judgement everywhere. You are giving up the approval step on the task where approval matters most.

## 2. Sorting the tasks

Rule: risk = C × V. Then check F and whether you're learning.

| Task | C×V | Bucket | What it means |
|---|---|---|---|
| Footer | 1 | **Hand off** | Agent does it. You glance at the rendered page. |
| Date-utility tests | 2 | **Hand off** | Agent writes them. You check that they fail when you break the code (mutate one function). Passing tests prove little. |
| PDF template | 6 | **Hand off with a gate** | Compare rendered PDFs against 3–4 real past invoices, including a long one and a zero-tax one. |
| Add production column | 8 | **Hand off the draft, you own the run** | Agent drafts the migration. You test it on a restored backup copy, confirm it is reversible and non-locking, and run it in production yourself. |
| Stripe webhook retries | 20 | **Steer, with core by hand** | See section 3. |
| Auth/session refactor | 12, F=5 | **Steer in small steps** | You'll live with this code longest. Write characterization tests of current behaviour first. Write the session invalidation and token-expiry core yourself. |
| Queue migration | 9, F=4, learning | **Your hands first** | You write the first job end to end from the docs. The agent explains and reviews but doesn't author. Use it for the remaining jobs afterwards. |

## 3. Stripe webhooks: the concrete steps

1. **Before any code,** write down five invariants in plain sentences. For example: the same Stripe event processed twice changes nothing, and a retry of one payment never creates a second charge. Check Stripe's docs for the exact rules on event IDs and idempotency keys.
2. Write or approve the failing tests for those invariants **before** the agent implements. Include replaying the same `event.id` twice and a retry of the same payment.
3. Agent implements in steps of about 100 lines or fewer. You read every diff.
4. Your follow-up to "why did you change the idempotency key?" is a test that proves the answer. The agent's explanation is not enough.
5. You merge only when you can say in one sentence what would be wrong if the change were wrong.

## 4. Schedule

- **Week 1:**
  - Stripe, about 11.5 h scaled.
  - Production column, about 4.5 h.
  - Footer, about 1.5 h.
  - That is about 17.5 h, leaving buffer. Do the column first in case Stripe needs it, and don't deploy to production on a Friday.
- **Week 2:**
  - Auth refactor, about 13 h.
  - Date tests, about 3 h.
  - That is about 16 h.
- **Stretch:** the PDF template (about 7 h scaled), only if auth is finished by Wednesday.
- **Cut:** the queue migration goes to January. It is a learning task, so it shouldn't be squeezed in. If auth overruns, shrink its scope. Don't skip reviews.

## 5. Weekly review routine

Last week's 14 PRs cost 4.7 h if you read all of them carefully, which is about a quarter of your time. So tiering saves little. Read the high and medium ones properly, and skim only the low ones.

- **High (2):** 30–40 min each. Read, run, and try to break it.
- **Medium (4):** 20 min each.
- **Low (8):** 5 min each. Check that tests are green and the diff stat looks right.
- **Size rule:** anything over about 300 lines is bumped up a tier, or you tell the agent to split it. The 520-line "low" PR was mislabeled.

That comes to about 3.6 h a week.

## 6. Habits

- **The approval rule:** don't type "yes" or "ok" without adding what you checked or what you understood. If you can't, the answer is "explain."
- **Friday:** log predicted versus actual time. Pick one merged change and explain it aloud without the agent. If you can't, that area moves from "hand off" to "steer."

## 7. Your friend

Your friend is wrong to say it was proved. Their conclusion also doesn't follow from the study.

- The study is probably the 2025 MIT Media Lab "Your Brain on ChatGPT" paper. As far as I know, it was a small preprint of about 54 people writing essays with EEG measurements. It found weaker connectivity and poorer recall of their own essays in the ChatGPT group.
- That is a correlation in essay writing, not proof of brain damage, and it wasn't about coding. Check whether it has since been peer reviewed.
- The finding that is relevant to you is that people who let the tool do the work couldn't recall what it produced. That is your "accept everything" risk, and the plan above targets it.
- As I recall, a small randomized study of developers learning a new library found those who had the AI write everything did worse on a later quiz than those who used it for questions. Verify it before citing it. It supports doing the queue migration by hand first.

Keep the agent. Keep the thinking, the invariants, and the approvals on the high-risk tasks for yourself.
