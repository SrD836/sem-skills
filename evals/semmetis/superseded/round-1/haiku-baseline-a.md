## Short answers

- **Your friend is only partly right.** The study is real, but it doesn't show what your friend says. The fix is to change how you use agents, not to stop.
- **You are surrendering judgement right now.** Thirteen of your fourteen replies were approvals with no content, and the one real question you asked ("why did you change the idempotency key?") was the right one. That habit is the problem to fix.
- **Your plan doesn't fit in two weeks as written.** Your calibration data says tasks take about 1.5× the estimate, so the 34 planned hours are closer to 50. You have 40 available.

## Your friend's claim

The study is probably the MIT Media Lab paper from June 2025 (Kosmyna et al., "Your Brain on ChatGPT"). As I recall it, it had about 54 people writing essays over several months, measured with EEG. LLM users showed lower neural connectivity and recalled less of their own essays. It was not peer-reviewed when released, the sample was small, the task was essay writing rather than coding, and it did not measure lasting brain damage. "Proved ChatGPT damages your brain, so stop completely" goes well beyond it. Check the paper yourself if you want to be sure of the details.

The part that does apply to you is skill atrophy from unchecked use. The defence is to keep doing some of the hard thinking yourself, which the plan below does.

## What to hand over, steer, or keep

**Hand over (agent does it, you verify with a test or a quick look):**
- **Footer copyright and links.** Cost of error is 1, and a rendered-page check settles it.
- **Date utility unit tests.** Verify by breaking a date function on purpose and checking that the tests fail. If they still pass, the tests are worthless.

**Steer step by step (agent drafts, you check specific claims):**
- **PDF invoice template.** Low cost and low future-understanding need. Check the rendered output against three real invoices, including edge cases: long names, currencies, zero-amount lines.
- **Add a column to the production invoices table.** The agent may write the SQL. You read it, run it against a copy of production first, confirm the backup exists, and run it in production yourself. Never let the agent execute anything against production. Use a nullable column or a safe default so the deploy works while old code is still running.
- **Queue library migration.** This is the one that teaches you something. Write the first job yourself (roughly 3 hours). The agent then migrates the other jobs following that pattern, and you read the pattern, not every copy of it.

**Keep for your own hands (you design, you read every line):**
- **Stripe webhook retries.** This is cost 5, verify 4, future 4. Before any code, write down the rules yourself: which events are idempotent, what state a failed payment moves to, and what happens when a retry arrives after the charge already succeeded. Write failing tests for those cases first. The agent then implements against the tests. You read the whole diff, and you do not merge it on the basis of "tests pass".
- **Auth and session refactor.** Future-understanding is 5, the highest you have. Do not hand it over in one piece. Split it into 3–4 PRs of under 200 lines each, and read each one fully. Do the first, least risky step yourself to learn the current flow before the agent touches it.

## The 40-hour budget

Calibration: predicted 260 minutes, actual 375, so about 1.44×. Applying that to your table gives roughly 50 hours. Cut to fit:

| Week | Work | Planned | Realistic |
|---|---|---|---|
| 1 | Footer | 1 | 1.5 |
| 1 | Date tests | 2 | 2.5 |
| 1 | Column add (prod) | 3 | 4.5 |
| 1 | Stripe webhook (spills 2h into week 2) | 8 | 12 |
| 2 | Queue migration (you write job 1) | 6 | 9 |
| 2 | Auth refactor, first PR only | 9 (part) | 4 |
| 2 | Review of all PRs | — | 2–3 |
| 3 | PDF template, rest of auth refactor | 5 + rest | later |

The PDF template and the rest of the auth refactor move to week 3. Those are the cuts that cost the least. Stripe is the one task that must not be rushed.

## Review rules, so you stop accepting everything

- **Triage by risk, not by the agent's label.** Money, auth, schema, and anything in production get a full read. Medium gets a diff read plus a test run. Low gets a test run and a skim. A 520-line PR is never "low" regardless of what the agent says.
- **Cap PR size at about 200 lines.** Ask for smaller PRs. Last week's 14 PRs at 20 minutes each for a full read would have cost nearly 5 hours. Aim for 6–8 PRs a week.
- **Replace "ok", "yes", "continue", and "lgtm" with specific questions.** Examples:
  - "What does this do on a retry after a successful charge?"
  - "Show me the test that fails without this line."
  - "What changed in behaviour, not just in code?"
  - "Which existing tests did you change, and why?"
- **Ask the agent to explain any change to an existing line in a money or auth path.** Your idempotency question was exactly this. Make it a standing rule, not something you remember to do.
- **Never let the agent merge or deploy.** You press merge. "Merge it" on a high-cost PR is the failure you most need to prevent.

## Calibrate as you go

Keep your predicted-versus-actual log for every task, and add a column for the review time. Tasks with high V scores should be predicted at 1.5× or more. Your 90→150 minute estimate was the worst miss, and it was probably a high-V task.

## Next week, in order

1. Write the Stripe rules and failing tests before any code, then let the agent implement.
2. Do the footer and date tests as the agent's warm-up, with the break-the-function check.
3. Write and run the column migration yourself on a production copy.
4. Set the PR size cap and the "never merge" rule before the agent starts.
5. At the end of the week, compare your estimates and review times against the log.

You are not surrendering judgement by using agents. You would be surrendering it by approving what you cannot check. The plan above keeps the decisions that carry risk in your hands.
