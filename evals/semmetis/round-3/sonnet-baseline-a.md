# Plan for the week of 7 December

## 1. What the numbers say

**Your estimates run low.** Actual time over predicted time was 1.5, 0.92, 2.0, 1.67, 1.0 and 1.56. Overall that is 375 minutes against 260, so you ran about 44% over. Four of six tasks overran by 50% or more. Plan for 1.44× whatever you guess.

**You can't fit all seven tasks.** They total 34 hours, which is 49 hours at 1.44×, against 20 available. Something has to be dropped. I'd rather choose what now than have the week choose for you.

**Your review load is smaller than you think.** Reading all 14 PRs carefully at 20 minutes each is 4h40, about 23% of your week. The problem is where the time goes. Triage by risk instead:

| Tier | Last week | Time each | Total |
|---|---|---|---|
| High | 2 | 45 min | 90 min |
| Medium | 4 | 20 min | 80 min |
| Low | 7 | 5 min (diff skim plus tests green) | 35 min |
| The 520-line "low" | 1 | 30 min | 30 min |
| **Total** | 14 | | **about 3h55** |

The 520-line PR shouldn't be called low just because of what it touches. Past about 400 lines, ask the agent to split it, or confirm that most of it is mechanical and read only the rest.

## 2. Who does what

| Task | Mode | Your planned hours | Why |
|---|---|---|---|
| Footer | **Hand over** | 0.2 | C1/V1. Glance at the diff. |
| Date utility tests | **Hand over** | 0.5 | Give it the edge cases yourself: leap day, month end, timezone and DST. Then break each function on purpose and confirm a test fails. Agent-written tests can pass trivially. |
| PDF template | **Hand over, with a harness** | 1.5 | Before it starts, render 3 real invoices (different tax and total cases) to PDF as references. You check totals and legal fields on those three and skip the full read. |
| Add invoices column | **Steer, and you run it in production** | 1.5 | The agent drafts the migration and the rollback. You read both (they're short), rehearse on a restored backup, take a fresh backup, run it yourself, and verify. Do it Thursday, not Friday. |
| Stripe webhook retries | **Steer, and you own the design** | 7 | C5 and V4: wrong results are expensive and hard to check without trusting the agent. See section 3. |
| Queue library migration | **Your hands for the core** | 3 | You want to learn it, and delegating defeats that. Write the first job, the worker and the failure and retry handling yourself. Use the agent as a tutor: ask it to explain, quiz you and review your code. Port the remaining jobs next week, once you have the pattern. |
| Auth and session refactor | **Defer** | 0 | F5 means it has to live in your head, and 9 hours is more than the budget can carry. Next week it needs characterization tests first, then small reviewed slices. |

Planned total is 13.7 hours. At 1.44× that is 19.7 hours, which leaves almost no slack. So set the order below and the cut rule: **if Stripe isn't done by Thursday midday, drop the queue work and the PDF.**

## 3. Stripe, step by step

1. **You write a one-page spec by hand (about 1.5h).** It covers the idempotency key and what it is built from, the retry limit and schedule, and what happens on a duplicate event, an out-of-order event and a crash halfway through. Stripe delivers webhooks at least once and doesn't guarantee order, so those cases are the point. The agent may not change the key without your explicit approval.
2. **The agent writes tests from your spec first.** You read the tests, because they are your spec in code.
3. **The agent implements in slices of 150 lines or fewer.** You read every line touching idempotency, state changes or money. Replay events in Stripe test mode with the Stripe CLI.
4. **Merge gate.** Write three sentences, from memory, on what the idempotency key is and why it is built that way. The duplicate-replay test must pass. Run one end-to-end pass in test mode. Then merge and watch the logs after deploy.

## 4. Order of the week

- **Mon:** Queue footer, date tests and PDF fixtures with the agent in the morning. Write the Stripe spec. Review the delegated PRs at day's end.
- **Tue and Wed:** Stripe slices.
- **Thu:** The invoices column, then queue core work.
- **Fri:** Review PRs, no production changes, and do the weekly check below.

## 5. Am I surrendering my judgement?

Partly, in a specific pattern, and the evidence is your own log. Of 13 replies, 12 were approvals ("yes", "continue", "ok", "lgtm", "merge it") and one was a question. That question, "why did you change the idempotency key?", was the right instinct on the riskiest code you had. But your next reply was "yes", and a few messages later you merged. I can't tell from the log whether the answer satisfied you or you just moved on.

I only have your replies, not what you read in between, so I can't say more than that. Your C/V/F scoring is real judgement, and it's mostly sound. The failure is in execution: you scored Stripe V4 and then approved it like a footer.

A weekly check keeps this honest:
- **Count** PRs where you asked a question, changed something or ran something yourself, out of PRs merged.
- **Re-read one merged "low" PR** and see whether you still agree with it.
- **Use the explain-back test** on anything high-risk. If you can't state what it does without looking, don't merge.

## 6. Is your friend right?

No, as stated. I'm describing the study as I know it, and I haven't checked for later versions. It's probably the MIT Media Lab "Your Brain on ChatGPT" preprint, about 54 people writing essays while wearing EEG caps. The ChatGPT group showed weaker brain connectivity and remembered less of their own essays. That is a small sample, an essay-writing task, and an early non-peer-reviewed result. It doesn't show damage, and it says nothing about developers using agents.

The useful part is that people who outsource the writing retain less of what they produced. That matches your risk, which is merging code you can't explain. The fix is the tiering above, not quitting.
