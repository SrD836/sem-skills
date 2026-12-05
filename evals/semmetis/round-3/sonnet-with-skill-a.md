## 1. Verdict

**Triage: 7 tasks: 1 by hand, 2 drive, 2 delegate with gates, 2 delegate. Hours you must hold: 8 + 6 + 9 = 23 of 20 hours = 115 %.**

Alarm: your last session had 11 approvals out of 13 messages, and the longest run was 7 in a row. Your predictions run 44 % too low. I ran no scripts, so everything is hand arithmetic from the skill's rules.

## 2. Triage table

| Task | C | V | F | Class | Rule | Why |
|---|---|---|---|---|---|---|
| Footer | 1 | 1 | 1 | DELEGATE | 3 | Sandboxed, cheap, reversible |
| Stripe webhook retries | 5 | 4 | 4 | BY_HAND | 2 | Money, and only a deep read can check it |
| Queue library migration | 3 | 3 | 4 | DRIVE | 1 | You are learning it |
| PDF template | 3 | 2 | 2 | DELEGATE_WITH_GATES | 7 | A comparison can check it |
| Add column in production | 4 | 2 | 3 | DELEGATE_WITH_GATES | 7 | Easy to check, but a production change |
| Auth and session refactor | 4 | 3 | 5 | DRIVE | 4 | You will live in it |
| Date utility tests | 2 | 1 | 2 | DELEGATE | 3 | Sandboxed |

The scores are yours. The classes are the essay's rule of thumb written down, and nobody has tested them.

## 3. Alarms

Your 13 replies, numbered:

- **Engaged (2):** #1 (the request) and #9 ("wait, why did you change the idempotency key?").
- **Approvals (11):** #2–8 and #10–13.
- **Counts:** 11 + 2 = 13.
- **Longest run:** 7, #2–8, starting at "yes". That is above the threshold of 5, which is a choice of this skill and not a finding.
- **Second run:** #10–13 is 4 long, which is under the threshold.

The only real question was about a payment idempotency key, and the answer was "yes", then "merge it". Counting approvals cannot tell whether you read what you approved.

**What to do:**
- Read that merged webhook change by hand first thing Monday. It is the start of the Stripe task anyway.
- Rule for next week: after any two approvals in a row, say in your own words what the last diff did.

## 4. Calibration

- **Predicted:** 30 + 60 + 20 + 90 + 15 + 45 = 260 minutes.
- **Actual:** 45 + 55 + 40 + 150 + 15 + 70 = 375 minutes.
- **Bias:** (375 − 260) / 260 = **+44 %**, so you are slower than you predict.
- **Within 25 %:** 2 of 6 (the 60→55 and 15→15 tasks).

Six tasks is far too few to say anything about speed. The log does not say which mode each task used. Treat your 23 hours as probably low, but I won't invent a corrected figure. In the METR trial, developers also misjudged their own speed.

## 5. Gates and reading plan

Tests, reviews or "it passed" reports from the same agent that wrote the change are not checks. Use a deterministic validator, a held-out test, another model with different instructions, or your own read.

| Task | Deterministic check | Metric you read | Rollback | Owner |
|---|---|---|---|---|
| Footer | Link checker on the built page | Visual diff | `git revert` | You |
| Date tests | Break the date code on purpose; the tests must fail (mutation run) | Mutation score from the tool | Delete the file | You |
| PDF template | Old and new PDFs for 5 real invoices, totals matched to the cent against the database | PDF error rate in logs | Flag or revert | You |
| Add column | Run on a restored copy of production; schema diff | Lock time and query latency | A down-migration you have run on the copy | You |

The production migration stays a draft until you approve it.

**Reading plan for 14 PRs.** Reading all of them is 14 × 20 min = 4.7 h. My proposal:
- Read the 2 high-risk PRs and the 520-line one.
- Read 2 of the 4 medium PRs and 2 of the other 7 low ones. Draw them with a written seed, for example 20261204.
- That is 7 reads × 20 min = 140 min = 2.3 h.

## 6. Drive and by hand

**Stripe (by hand, 8 h).** You write the retry logic. Use the agent only to explain Stripe docs, and to critique your diff afterwards. Be able to explain how the idempotency key is built and what a duplicate delivery does.

**Queue migration (drive, 6 h).**
- **First step:** read the library's quickstart, then write down in a note how the nightly job fails and retries today.
- **Who does what:** you type the job definition. The agent explains every new flag and concept.
- **What you must be able to explain:** what happens on a crash mid-job, and how you replay a job.

**Auth refactor (drive).**
- **First step:** write tests of current behaviour (login, logout, expiry, reset), then make small steps you choose.
- **What you must be able to explain:** every change, in your own words.

**Overload.** At 115 % the plan asks for more judgement than you have. These are the options, each with its cost:
- Defer the auth refactor. This is the biggest cut: 14 of 20 hours = 70 %, plus 2.3 h of reading = 16.3 h by my estimate. The cost is that auth stays as it is.
- Migrate one job to the queue library instead of the whole nightly job. The cost is slower learning.
- Anything else I'd cut moves something toward a gated hand-off. That costs checking power.

**Hand floor:** 4 h a week with no agent. This is your hypothesis, because nobody has measured the dose. Stripe meets it next week. Review it on 4 January 2027.

## 7. Claims

| Claim | Status | Source and limit |
|---|---|---|
| "MIT proved ChatGPT damages your brain" | Not supported | Kosmyna et al.: 54 people in 3 groups of 18, essay writing, EEG, preprint. Weaker connectivity is not damage. A published critique disputes the sample and the analysis. It is not about coding agents. |
| "Agents hurt learning" | Partly supported | Anthropic study of 52 developers, one unfamiliar library. The AI group scored 15.4 % lower on a quiz, with no significant time difference. Three of six interaction patterns kept learning. It is a short task, and Anthropic made Claude. |
| "Agents make you faster" | Not measured for you | METR: 16 developers, 246 tasks, 2025 tools. They were 19 % slower, though they believed they were faster. It is old tools and a small group. |

So your friend is wrong to say "stop completely". But you are right to worry about the pattern in your last session.

**Are you surrendering your judgement?** In that session, on the highest-cost task, yes. That is one session, and I can't see the rest. Surrender is fine when it is a decision, as with the footer. It is not fine on payment code.

## 8. Limits

I did not see your code or the agent's messages. I did not run the scripts or the reviewer. Run `semmetis-reviewer` on a different model before relying on this sheet. Review the sheet on 4 January and 4 March 2027, and drop any row you haven't used in 90 days. The essay's author works at an AI lab, and Anthropic ran one of the studies cited.
