## Short answer

Your friend is wrong about the conclusion but right to worry about the mechanism. The MIT Media Lab study (Kosmyna et al., 2025) had 54 people write essays with or without ChatGPT while wearing EEG caps. Its authors reported weaker brain connectivity and poorer recall of their own essays during those sessions. It was a small preprint, it covered essay writing rather than coding agents, and it did not show lasting damage. Nothing in it supports stopping agent use entirely. The risk it points to, that you stop engaging with output you produced, is the one you should manage. Your own data shows you may already be sliding into it.

## What your own data says

- **You are surrendering judgement in places.** Your replies were "yes", "continue", "ok", "yes continue", "looks good", "go on", "lgtm", "merge it". Those are approvals with no content. The one time you asked a real question, "why did you change the idempotency key?", it was about the highest-cost code you have, and you asked after the change was made. Asking was the right instinct. It came too late.
- **"Faster" is not established.** Your predictions totalled 260 minutes and the actuals totalled 375, about 44% over. You were under on five of six tasks. The 90-minute task took 150. Either the agent's speed is offset by review and rework you are not counting, or you are not estimating the agent's errors. Measure before you conclude it saves time.
- **The 14 PRs are a triage problem.** Reading all 14 carefully would take about 4.7 hours, and your "low" label is unreliable: one low-risk PR was 520 lines. Risk does not track size, so you need to check size separately.

## What to hand off, steer, or keep

**Hand off (agent works, you verify by test or render):**
- **Footer copyright and links** (C1 V1). Check the rendered footer on one page.
- **Date utility tests** (C2 V1). Confirm the tests fail when you break a function. Tests written by the agent for its own code can pass trivially.
- **PDF invoice template** (C3 V2). Agent drafts it; you render three sample invoices: a long customer name, a zero-tax invoice, and a multi-page one. Read the diff once.

**Steer step by step (you approve each step with a specific question):**
- **Add a column to production invoices** (C4 V2). The agent writes the migration. You approve the SQL and rollout order, using expand-then-contract: add a nullable column, deploy code that writes it, backfill, then add constraints. Run it on a copy of production first. Never let the agent run it against production.
- **Queue library migration** (C3 V3, you want to learn it). Write the first job yourself. Once you have the pattern, the agent can do the rest. Ask it to explain each library concept it uses, then explain it back in your own words. Here the agent is your tutor, not your typist.

**Keep for your own hands:**
- **Stripe webhook retries** (C5 V4 F4). Write the state transitions and the idempotency logic yourself. The agent can draft test cases, which you critique. This is exactly the bug class your idempotency question was about.
- **Auth and session refactor** (C4 V3 F5). Defer it to January. It is the code you will most need to understand later, and at a 44% overrun it would take about 13 hours, not 9. If you must start it, write the design first and let the agent make only small, tested moves.

## Replace your approval habit

- Stop replying "ok", "continue", or "lgtm" to anything rated C≥3. Reply with a required answer: "Before I approve, list each decision you made that I did not specify, and each file touched outside this task."
- No merge on C≥4 work without pasted test output and a one-paragraph explanation, in your words, of what changed.
- Send back any PR over 300 lines and ask the agent to split it.

**PR triage:** Read the 2 high-risk PRs in full (about 40 minutes). Give each medium PR a 10-minute checklist review. For low PRs, confirm tests pass, check the diff stat, and skim for 5 minutes. Anything over 300 lines goes back to be split.

## Next week (Mon 7 to Fri 11 December), 20 hours

| Day | Work | Hours |
|---|---|---|
| Mon | Footer (agent, you check render); date tests (agent, you break three functions) | 3 |
| Tue | PDF template (agent drafts, you render three samples) | 4 |
| Wed–Thu | Production column migration: agent writes it, you approve SQL, dry run on a copy | 4 |
| Thu–Fri | Queue library: you write the first job by hand, agent explains the concepts | 5 |
| All week | PR triage | 4 |

Total: 20 hours.

**Week after (14–18 December):** webhook retries by hand, about 12 hours (8 estimated × your observed 1.44 ratio). Remaining queue migration, about 3 hours. PR triage, about 5 hours.

**Log for both weeks:** for each task, record the C score, minutes predicted, minutes actual, and whether review caught a defect or one reached you later. Until that log proves otherwise, multiply your predictions by 1.5. If the agent is saving time, the log will show it. If it is not, you will see that too.
