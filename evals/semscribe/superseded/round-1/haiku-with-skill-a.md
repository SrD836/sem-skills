## Decision: don't adopt the new prompt yet

Keep your current prompt as the one you rely on, with your manual check, until the new version passes a fair test. Passing 10 of 12 does not show the rewrite is better, for three reasons:

1. **The score gain is too small to count.** Your rule needs a case-by-case count of at least 6 better and 0 worse, or 8 to 1, 10 to 2, or 12 to 3, to pass a two-sided sign test at p below 0.05. Going from 8 to 10 passes means "better minus worse" is 2. Every split that gives +2 is far from significant:

   | Cases better / worse | Sign test p |
   |---|---|
   | 2 / 0 | 0.50 |
   | 3 / 1 | 0.63 |
   | 4 / 2 | 0.69 |
   | 7 / 5 | 0.77 |

2. **The 12 cases were used to write the new prompt.** You wrote the rewrite after seeing those exact failures, so the 10 of 12 is tuning-set performance. The test needs cases the prompt never saw.
3. **One run per case is too few.** The method calls for 3 runs per case.

Score ranges (my estimate, Wilson 95 %): 8 of 12 is 67 % (range 39 to 86 %). 10 of 12 is 83 % (range 55 to 95 %). These ranges overlap widely.

Your three failures are mostly checkable, so the test can be concrete.

## Setup sheet

**1. Job:** The Friday status email to your 6 clients. Claude drafts it, you review and send. Parked: none named. Add any others here.

**2. Brief (fill with your details):**
- **Goal:** A short, accurate Friday status email to one client, based only on this week's input.
- **Read first:** This week's notes or data, the client's entry in `clients.md`, and the voice file.
- **Finished looks like:** Subject line, 120 to 180 words, plain opener, one line per status item, and a "Sources" list under the draft with the input line behind each date and amount. Output is a draft only.
- **Avoid:** Any date, amount or claim not in this week's input. Last week's figures. Openers like "Excited to share".
- **Self-check:** Before finishing, list every date, amount and claim and its source line. Ask up to five questions if the input is missing something.

**3. Memory files (three, one page each):**
- **`AGENTS.md` (or `CLAUDE.md` if you use Claude Code):** Rules. Every date and amount must come from this week's input and carry its date. Never write "Excited to share", "thrilled", or "pleased to announce". If a delivery date is not in the input, write "date to confirm". Never send. First three lines: the job, the output format, "Dated facts only." Leave out: general email advice.
- **`clients.md`:** One block per client: name, what they track, each fact with its date. Leave out: anything from before this year unless still true.
- **`voice.md`:** Three to five approved emails you sent, quoted, plus one you disliked and why. Leave out: private details of other people.

Run `audit_memory.py` on the folder and fix every FAIL before continuing.

**4. Skill outline (`friday-status-email/SKILL.md`):**
- **Description:** Trigger phrases you actually use, e.g. "Friday status email", "client update", "draft the weekly update".
- **Steps with reasons:** Read `clients.md` and `voice.md`, then draft. Give the reason next to each rule: "Never estimate a date, because clients forward these."
- **Checks:** (a) Every date appears in the input. (b) Every amount is from this week and labeled with its date. (c) Opener avoids the banned list. (d) No claim lacks a source line.
- **Finish line:** Draft plus Sources list saved. Nothing sent.
- **First dated mistake:** Record the four failures with their dates when you have them.

**5. Test plan:**

| Item | Setting |
|---|---|
| Cases | 16: your 12 old cases (tuning) plus 4 new real Friday inputs |
| Held out | 4 new cases, opened only once at the end (`new_eval.py <name> --cases 16 --heldout 4`) |
| Runs per case | 3 |
| Checks | The four yes/no checks above |
| Judge | `semscribe-judge` on a different model from the drafter. You grade 10 results yourself; `judge_check.py` needs at least 80 % agreement |
| Keep rule | `score.py` on the tuning set: 6 to 0, 8 to 1, 10 to 2 or 12 to 3. Held-out result reported separately |
| Cost | Log cost and seconds per run |

With 4 held-out cases, one case is worth 25 points, so report held-out as counts with a range, not as a percentage gain.

**6. Figures:** 8 of 12 (67 %, range 39 to 86 %) for the old prompt; 10 of 12 (83 %, range 55 to 95 %) for the new one. Both are my estimate from your counts.

**7. Two weeks, dated (Fridays are 2026-12-04 and 2026-12-11):**
1. **Fri 2026-12-04 (today):** Keep your current send routine. Check dates, amounts and openers by hand before sending.
2. **Mon 2026-12-07:** Write the three memory files and the skill draft. Run `audit_memory.py`.
3. **Tue 2026-12-08:** Record the four failures and the four new cases. Build the test with `new_eval.py`.
4. **Wed 2026-12-09:** Grade 10 outputs yourself. Run the judge and `judge_check.py`.
5. **Thu 2026-12-10:** Run the 12 tuning cases three times each on the old and new prompts. Score with `score.py`.
6. **Fri 2026-12-11:** Run the held-out cases once, three times each, on the winning version. Decide with the keep rule, and log cost and time.
7. **Every Friday after:** Read the draft before sending and log any miss with its date into the skill. Nothing is sent automatically.

**8. What this cannot tell you:** It measures only what the cases cover. The judge model is itself a source of error. Four held-out cases cannot show small gains. None of this shows the email will beat your own writing.

## What I did and didn't do

I read the semscribe skill and drafted this sheet. I did not run `score.py`, `new_eval.py` or the judge, because no case files or results exist yet. To get a real decision, send me the case-level results as a CSV with columns `case,version,run,pass` (old and new prompt, 12 cases, 1 run each is enough to start). I'll run `score.py` and give you the keep or discard call with exact counts. I can also run the `semscribe-reviewer` agent on this sheet, on a different model from the one that wrote it.
