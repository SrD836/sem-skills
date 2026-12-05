## 1. Verdict

**Triage: 7 tasks: 1 by hand, 2 drive, 2 delegate with gates, 2 delegate. Hours you must hold: 8 + 6 + 9 = 23 of 40 hours = 57.5 %.**

- Capacity is 40 hours, not 20, because your 20 hours a week run for the two weeks the tasks cover. That is 11.5 hours a week against your 20. If your hours column counts the agent's time rather than yours, tell me and I will redo it.
- Reading the pull requests adds about 3 hours a week (part 5). Together that is 14.5 of 20 = 72.5 % (my estimate).
- **Alarm:** your last session has a run of 7 approvals, and you merged a payment change after only one question.
- **Bias:** you run 44 % slower than your own predictions.
- I did the arithmetic by hand. No script ran.

## 2. Triage table

The scores are yours.

| Task | C/V/F | Class | Rule | Why |
|---|---|---|---|---|
| Footer | 1/1/1 | DELEGATE | 3 | Sandboxed, cheap, reversible |
| Stripe retries | 5/4/4 | BY_HAND | 2 | Costly and hard to check |
| Queue migration | 3/3/4 | DRIVE | 1 | You are learning it |
| PDF template | 3/2/2 | DELEGATE_WITH_GATES | 7 | Medium cost, checkable by diff |
| Add column in production | 4/2/3 | DELEGATE_WITH_GATES | 7 | V=2, so gates work. The production run stays a draft for you. |
| Auth refactor | 4/3/5 | DRIVE | 4 | You will live in this code |
| Date tests | 2/1/2 | DELEGATE | 3 | Sandboxed, a test proves it |

## 3. Alarms

Your 13 replies, numbered:
- **Engaged (3):** #1 (the request), #9 ("why did you change the idempotency key?") and #13 ("merge it").
- **Approvals (10):** #2–8, #10, #11 and #12.
- 10 + 3 = 13.

The longest run is 7, from #2 to #8. It depends on whether "looks good" counts as an approval word. If it doesn't, the longest run is 4. The threshold of 5 is a choice of this skill, not a finding. The alarm fires on a payment task.

Your one real question (#9) landed on the idempotency key, which is the right place. After the answer you went back to "yes", "do it" and "lgtm", and merged. That is drift, but counting approvals can't show whether you read what you approved.

- **Rule for payments and auth:** lower the threshold to 3 approvals in a row. That is also my choice, not a finding.
- **Restart rule:** after more than 2 new agent sessions to fix what the last one broke, read the failing path yourself.
- **Self-test:** if you can't explain a diff in a minute, the task goes back to DRIVE.

## 4. Calibration

- Predicted 30 + 60 + 20 + 90 + 15 + 45 = 260 minutes. Actual 45 + 55 + 40 + 150 + 15 + 70 = 375 minutes.
- Bias = (375 − 260) / 260 = **+44 % slower than predicted**.
- Only 2 of 6 tasks land within 25 % (60/55 and 15/15).
- Six tasks is far below the 20 per mode needed to say anything about speed. I can't tell whether the agent makes you faster, because you have no matched baseline. Keep logging, and pad predictions on agent work for now.

## 5. Gates and reading plan

Tests, reviews or "it passed" reports written by the agent that wrote the change are not a check. Use tests you wrote first, a different model with different instructions, a deterministic validator, or your own read.

| Task | Deterministic check | Metric you read | Rollback | Owner |
|---|---|---|---|---|
| Footer | Link-check script, plus a visual look | 404 count | Revert the commit | you |
| Date tests | You insert 3 deliberate bugs into the utilities and the tests must fail | Coverage and mutations caught | Revert | you |
| PDF template | Before you start, render 10 real past invoices with the old template. Compare totals and text extraction against the database. | Render errors and time in the job logs | Redeploy the old template | you |
| Production column | Run the migration on a restored backup copy. Check row counts before and after. | Query errors in the database logs | Down-migration tested on the copy | you |

You run the production migration yourself after approving it. It is a draft until then.

**Reading plan.**
- Reading all 14 pull requests is 14 × 20 min = 280 min = 4.7 h.
- Read the 2 high-risk, the 520-line one and the 4 medium (7 reads), plus 2 of the other 7 low ones drawn with a written seed (for example 20261204). That is 9 × 20 = 180 min = 3 h a week.
- `review_sample.py` did not run.

## 6. Drive and by hand

**Stripe retries (by hand, 8 h).** You write it. First step: write in your own words every state a failed payment can pass through, and what the idempotency key is for. Afterwards, ask a different model to attack your code. That is advice, not a check. Your own check is to replay the same event twice with the Stripe CLI in test mode and assert exactly one effect.

**Queue migration (drive, 6 h).**
- First step: read the library's quickstart yourself, then write 5 lines on what the nightly job does today.
- You type the first job. The agent explains every new flag and concept.
- Run it in shadow beside the old job. Switching the old job off is a draft for you to approve.
- Afterwards you must be able to explain what happens if the worker dies mid-invoice.

**Auth refactor (drive, 9 h).**
- First step: you write characterisation tests of today's login, logout and expiry. Commit them first, and any diff that touches them is a stop.
- Then take small steps, one per pull request, each one you can explain in a minute.

**Hand floor.** I suggest 4 hours a week with no agent, and the Stripe work covers it. This is your hypothesis. Nobody has measured the right dose. Review it on 4 January 2027, and review the whole sheet again on 4 March 2027. A row unused for 90 days leaves.

**Next week:**
- Monday: Stripe by hand.
- Tuesday: start the characterisation tests for auth.
- Wednesday: hand the footer and date tests to the agent.
- Thursday: PDF render baseline.
- Friday: the reading plan, plus your first calibration log entries.

## 7. Claims

| Claim | Verdict | Source, size and limit |
|---|---|---|
| "MIT proved ChatGPT damages your brain" | **Not supported as stated** | Kosmyna et al. is a preprint with 54 participants in 3 groups of 18 and 18 in session 4. It is an essay-writing task with EEG. It found weaker connectivity in the LLM group, which is not damage. A published critique disputes the sample and the analysis. |
| "So stop using agents completely" | **Not supported** | Nothing measures that. The nearest evidence concerns how you use the agent. |
| Less learning with AI | **Partly supported** | Anthropic (Shen and Tamkin): 52 developers, a quiz 15.4 % lower (d = 0.738, p = 0.010), no significant time difference. It was one short task with an unfamiliar library. It says nothing about months. The patterns that kept learning asked for explanations. This is the case for DRIVE on your queue task. |
| "The work is faster" | **Not measured for you** | METR: 16 developers, 246 tasks, 2025 tools. They predicted 24 % faster and took 19 % slower. That doesn't transfer to you, but your own log (+44 %) is a warning. |
| Surrendering judgement | **Plausible** | Shaw and Nave: 1,372 participants. Accuracy fell 15 points when the AI was wrong, and confidence rose. They tested puzzles, not code. |

On your question: you are drifting on the risky work, not surrendering across the board. Question #9 shows your judgement works when you use it.

## 8. Limits

- I saw one session and six log rows. I can't see your code, tests or rollback practice.
- The classes are the essay's rule of thumb made explicit, and nobody has tested them.
- Anthropic made Claude and ran one of the studies cited. Kunal, the essay's author, works at an AI lab.
- I can have `semmetis-reviewer` check this sheet on a different model before you rely on it. Say if you want that.
