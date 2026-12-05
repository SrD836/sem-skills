**1. Verdict**

Triage: 7 tasks: 1 by hand, 2 drive, 2 delegate with gates, 2 delegate. Hours you must hold: 8 + 6 + 9 = 23 of 20 hours = 115 %. Two alarms: 7 approvals in a row last session, and your past estimates ran 44 % short.

**2. Triage table** (scores are yours; rule numbers are from the skill's table)

| Task | C | V | F | Class | Rule | Why |
|---|---|---|---|---|---|---|
| Footer copyright and links | 1 | 1 | 1 | DELEGATE | 3 | Sandboxed, reversible, quick to check. |
| Stripe webhook retries | 5 | 4 | 4 | BY_HAND | 2 | Costly and hard to check. You write the retry and idempotency core. The agent may explain Stripe's documented behaviour. |
| Queue library migration | 3 | 3 | 4 | DRIVE | 1 | You are learning it. Ask for explanations with every change. |
| PDF invoice template | 3 | 2 | 2 | DELEGATE_WITH_GATES | 7 | Not sandboxed, so it needs gates (section 3). |
| Production invoices column | 4 | 2 | 3 | DELEGATE_WITH_GATES | 7 | The agent writes the migration. You run it. |
| Auth and session refactor | 4 | 3 | 5 | DRIVE | 4 | You will live with it for years. Move it out of next week (section 4). |
| Date utility unit tests | 2 | 1 | 2 | DELEGATE | 3 | Sandboxed, and the tests prove themselves. |

**3. Gates for the delegated rows**

| Task | Deterministic check | Metric you read yourself | Rollback | Owner |
|---|---|---|---|---|
| PDF template | Golden files: 10 fixed invoices (long names, VAT, multi-currency), diffed against PDFs you approved yourself | PDF generation errors and render time in logs | Old template behind a flag | You |
| Production column | Migration run on a copy of the production snapshot; old and new code both pass the test suite | Row count and invoice-write error rate for 24 h after release | Down-migration tested on the copy | You |

An agent's "tests pass" is not a check when the agent wrote the tests. Use the fixed golden files and the snapshot, which the agent cannot edit.

**4. Plan for next week**

- **Hand to the agent:** footer, date tests, and drafts of the PDF template and the column migration, each with the gates above. Anything that changes production data stays a draft you run yourself.
- **Steer step by step (DRIVE):** the queue migration. Ask the agent to explain each new concept before it writes code, and ask you to explain it back in your own words.
- **Keep by hand:** the Stripe retry core. Put the 8 hours on your calendar.
- **Move out:** the auth refactor, 9 hours at F = 5. If it cannot wait, cut its scope first.

With the auth refactor moved, the load is 8 + 6 = 14 of 20 hours = 70 %. That leaves about 6 hours for reading PRs and logging predictions.

**5. Reading plan for the 14 PRs** (my estimate; 20 min per read is yours)

- Both high-risk PRs: 2 × 20 = 40 min.
- All four medium PRs: 4 × 20 = 80 min.
- The 520-line PR: about 35 min, since it is larger than a typical read.
- Two of the other seven low PRs, chosen with a written seed so the pick can be repeated: 40 min.
- Total: about 3.3 hours, inside the 6 hours left.

The calibration log is about 10 minutes a task, since you have to write it down.

**6. Alarms**

- **Approvals:** Your 12 replies after the first message: 11 were approvals and 1 was engaged ("wait, why did you change the idempotency key?"). Counted by hand; `rubber_stamp.py` did not run. Approvals 11 + engaged 1 = 12 replies. The longest run is 7 (replies 1 to 7, starting after "add retry logic for the failed payment webhook", your highest-cost task). The threshold is 5, a choice of this skill, so it fires. The last run ends with "merge it" on a change you had not read. Counting approvals does not show you read what you approved.
- **What to do:** for any change with C ≥ 4, do not reply with an approval word. Ask a question about the diff, such as "what does this change do if Stripe sends the same event twice?", and answer it in one sentence yourself.
- **Calibration:** you predicted 260 minutes and took 375. Bias = (375 − 260) / 260 = +44 %. Only 2 of 6 tasks fell within 25 % (60 vs 55; 15 vs 15). Six tasks in one mode is too few to say anything about speed, and nothing shows for hand work. If the 44 % held, your 23 hours would be about 33 hours (my estimate). Log the next 20 tasks before you trust any figure.

**7. Claims**

- **"An MIT study proves ChatGPT damages your brain": contradicted as stated.** The study is a preprint (Kosmyna et al., arXiv 2506.08872) with 54 people in three groups, EEG measured during essay writing. It found weaker brain connectivity, not damage. A published comment questions the sample size and the analysis. It does not test stopping agents.
- **The better-supported version, partly supported:** in a randomised trial (Shen and Tamkin, Anthropic, 52 developers, one unfamiliar Python library, quiz straight after the task), AI users scored 4.15 of 27 points lower (15.4 %). Nothing measures months on a system you maintain.
- **Also supported:** in the METR trial (16 developers, 246 tasks, early-2025 tools), developers believed AI had made them about 20 % faster and took 19 % longer. This is the strongest reason to check your predictions.
- **Stopping agents completely does not follow.** These studies argue for gates, hand work and review, not abstinence.

**8. Limits**

I read `evidence.md` and `claims.md`, but ran no scripts; all counts and sums are by hand. Your scores were used as given. The skill's thresholds (the 5-approval run, the 25 % error band, the class rules) are its own choices, not findings. The hand-floor dose is your hypothesis; no study measures it. Anthropic made Claude and ran the quiz study. The essay's author, Kunal, works at Thinking Machines, an AI lab.

**Your hand floor:** I suggest 2 hours a week of hand-written core logic, reviewed in four weeks. This is a hypothesis, not a measured dose.

**Am I surrendering my judgement?** Your replies show the pattern the essay warns about, most clearly on the highest-cost task. The one question you asked shows you can still read the code. Use the question habit for every C ≥ 4 change, and re-run the approval count after a week.
