## Short answers

- **Are you surrendering judgement?** Partly, and in a specific way. Of your 13 replies, 12 were approvals with no content ("yes", "ok", "lgtm", "merge it"). The one real question, about the idempotency key, was on the riskiest change in the session. You do read, but you are approving without saying what you checked.
- **Is your friend right?** Only partly. The study is narrower than the claim, and "stop completely" doesn't follow from it.
- **Can you do all seven tasks?** No. The hours column adds to 34 against your 20. Your own estimates also run low: across your six logged tasks, actual time was 44% over prediction, and four of six ran 50% or more over. Plan on about 1.5× for anything with V of 3 or more.

## What to hand off, steer, and keep

**Hand off (the agent does it, you check the result with tests or a quick look):**
- **Footer copyright and links** (1h). Sandboxed, C=1. Check the rendered page once.
- **Unit tests for date utilities** (2h). Sandboxed. Before accepting, pick five dates you know the right answers to, including a month end, a leap day, and a timezone edge. A test that asserts whatever the code currently returns proves nothing.
- **PDF invoice template** (budget 3h). C=3, V=2, F=2. Render three real invoices with the old and new templates and compare them by eye. That is your whole check.

**Steer step by step (the agent drafts, you decide each step and review each slice):**
- **Stripe webhook retries** (budget 9h, real cost likely about 12h). C=5, V=4. This is the priority, but it won't all fit. Before any code, write the rules yourself: which failures retry, the retry schedule, and what a duplicate delivery must never do. Then have the agent write failing tests for duplicate delivery, out-of-order events, retry exhaustion, and bad signatures before it implements anything. Work in three slices with a stop after each: state and migration, then retry handler, then idempotency. Test with Stripe test-mode events. Never approve a change to a key or ID without the agent explaining it.
- **Add a column to production invoices** (budget 3h). C=4. Have the agent write the migration, then you apply it to a copy of production first. The column should be additive and nullable. Take a backup before you run it in production. Treat this as a checklist, not a chat.

**Keep for your own hands:**
- **Migrating the nightly job to an unfamiliar queue library.** You're learning it, so you need to write the first job yourself. Use the agent as a tutor: ask it to explain and quiz you, not to write the code. Schedule a 2–3h spike in week two.
- **Auth and session refactor.** F=5, meaning you'll need to understand it for years, and C=4. Don't start it next week. Read the current code and write the target design yourself first. Only then should the agent write code against that design.

**Next week's 20 hours:** webhook retries 9h, column migration 3h, footer and date tests 3.5h, PDF template 3h, and 1.5h buffer for reviewing agent PRs. Queue and auth move out.

## Rules for steering from now on

1. **Replace "ok" with a check.** Before approving, write one sentence on what you verified, such as "I checked the retry schedule matches the spec and the duplicate-delivery test fails before the fix." If you can't write it, ask the agent to explain before you approve.
2. **Ask for a plan first.** Require a list of files, behaviour changes, and anything that touches money, before any code.
3. **Cap PR size at about 200 lines** for anything with C of 3 or more. Ask for a split if larger.
4. **Set risk by area, not by the agent's label.** Anything touching billing, webhooks, auth, or migrations is high risk, whatever the agent says. The 520-line "low" PR was misclassified.
5. **Stop at the end of each slice.** Don't say "continue" to a plan you haven't read.

## Reviewing last week's 14 PRs

Budget about 3.5 hours: 40 minutes for each high-risk PR, 25 for each medium, and a 5-minute scan with green tests for each low. Merge low PRs under about 100 lines with passing tests. Read anything touching money or auth in full.

## Calibrating your estimates

Log predicted and actual minutes for each task, as you already do. Multiply by 1.5 for any task with V of 3 or more until your logs show otherwise.

## The MIT study

As I recall it, the 2025 MIT Media Lab study ("Your Brain on ChatGPT") had 54 participants writing essays. It found lower brain connectivity in EEG and weaker recall of their own essays among people who used ChatGPT. The sample was small, it was a preprint at the time of wide coverage, and it did not test coding, long-term harm, or quitting. Please check the details yourself. Your friend is right about the mechanism: offloading the thinking you need to own weakens your grip on it. That is the risk your F-scores point at. The fix is to stop offloading the thinking on high-F tasks, not to stop using agents.
