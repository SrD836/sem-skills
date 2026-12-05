**Mode:** 3 (Cadence) feeding Mode 1 (session). The workspace would be `thinking/split-monolith/`. I haven't created it or run any scripts, because your dates and numbers are enough to plan from. I can run `workspace.py init` and `cadence.py ics` if you want the folder and a calendar file.

## 1. The plan and its time boxes

Today is Fri 4 Dec 2026 and the deadline is Fri 29 Jan 2027. That is 56 days, or 8 weeks. Every weekday session is 30 minutes at 07:30. Sundays stay free.

| Dates | Sessions | What each 30-minute session does |
|---|---|---|
| Fri 4 Dec | 1 × 10 min | **Brief:** the question, your position as of now, confidence 0–100, and your four half-ideas as one line each. |
| Mon 7 – Thu 10 Dec | 4 | **Mess:** one half-idea per day, 25 minutes of bulk writing, 400–800 words, then freeze it as v0. |
| Mon 14 – Thu 17 Dec | 4 | Mon: extract claims and build the ledger. Tue–Thu: test claims. |
| Mon 21 – Wed 23 Dec | 3 | Mon: a one-page "what I would recommend" mess. Tue and Wed: tidy passes 1 and 2. |
| Mon 28 – Wed 30 Dec | 3 | Mon: tidy pass 3. Tue: **plain statement** (≤2 sentences, ≤45 words). Wed: receipt. |
| Mon 4 Jan | 1 | **Cold read #1** of the thinking document. |
| Tue 5 – Thu 7 Jan | 3 | Close the gaps the cold read found. |
| Mon 11 – Thu 14 Jan | 4 | **Second brief for the reader** (who decides what, how long). Outline from the surviving claims, then draft sections. |
| Mon 18 – Thu 21 Jan | 4 | Finish the draft. Three tidy passes of 15 minutes each, with the claims checked. |
| Mon 25 Jan | 1 | **Cold read #2** of the paper. |
| Tue 26 – Wed 28 Jan | 2–3 | Fix what the cold read found. Done by Thu 28 Jan. |
| Fri 29 Jan | 0 | Deadline day. It is only buffer. |

- **Fridays** are catch-up slots, used only if you missed a day that week.
- **Holiday slots:** I assumed you are off Dec 24–25 and Dec 31–Jan 1. Check that against your own calendar.
- **Total:** 30 sessions × 30 minutes = 900 minutes, plus today's 10. Your last 8 weeks had 2 × 180 = 360 minutes. This plan is about 2.5 times that, in pieces you can actually schedule.

## 2. Who writes

You write every sentence. I won't write your position or any part of the paper. I will ask questions, extract claims, count, check numbers, schedule, and review. Here is a skeleton to fill in today, with no content from me:

> My position on splitting the monolith is ___. Confidence: __/100. Half-idea A: ___. B: ___. C: ___. D: ___. What would change my mind: ___.

## 3. The messy first draft, and why deleting stops

- **Rules for the 25 minutes:** write in bulk, with no deleting, no fixing typos, and fragments allowed. Don't look anything up. Write `[CHECK]` where a fact is missing.
- **Saving:** at the end, save the file as `v0-a.md` (then b, c, d). Never open it again to edit.
- **Where you delete:** a sentence you can't bear goes into `junk.md`. The delete key is not allowed in Stage 2.
- **The cause of your 1,400-word deletions:** you judged "not good enough" at the moment of writing. That verdict belongs to the tidy passes, after the draft is frozen. A first draft is for reacting to, not for passing.

## 4. Claim ledger (your beliefs about your routine)

| ID | Claim | Test | Status |
|---|---|---|---|
| C1 | "I can only write with a free 3-hour block" | Counterexample and calc (see section 5) | Open. Fails on the numbers, but you haven't tried it yet. |
| C2 | "I wait until I feel inspired" | Reversal: what happened when you didn't wait? | Open |
| C3 | "Both drafts were not good enough" | Source: what exactly was wrong, written down before you deleted? | Open. No record exists. |
| C4 | "I have four half-ideas and no structure" | Example: write each as one line today | Open |
| C5 | "30 minutes is too short to get anywhere" | Example: run Mon 7 Dec, count the words | Open |
| C6 | "Sundays are the only time for it" | So-what: what does the 3-hour block do for you that daily slots don't? | Open |

## 5. Calculations with steps

- **Your past rate:** 2 sessions × 1,400 words = 2,800 words in 2 × 180 = 360 minutes, which is 7.8 words/minute. You kept 0 of those 2,800 words.
- **Your past weekly time:** 360 ÷ 8 weeks = 45 minutes/week.
- **The mess target:** 400–800 words in 25 minutes is 16–32 words/minute, or about 2–4 times your old rate. That is plausible because you won't be judging as you go.
- **Mess volume:** 4 messes × 400–800 words = 1,600–3,200 words of raw material by Thu 10 Dec. That is more than both Sundays together (2,800 at the top end), and you keep it.
- **Three short sessions against one block:** 3 × 25 min at 16–32 words/minute = 1,200–2,400 words. That is comparable to one 3-hour block at 1,400 words.

**C1 fails on volume.** A 3-hour block is not required to produce words. Whether short sessions also produce good text is not shown by this arithmetic. The tidy passes and cold reads test that.

## 6. Absolutes and unsourced claims

- "I can **only** write when I have a free 3-hour block." Can you name one time you wrote something you kept, such as an email, a design-doc paragraph or a review, in under 3 hours? If yes, the claim is contradicted by your own record.
- "I wait until I feel **inspired**." Your two Sundays were calendar events, not inspiration. Did either start because you felt like it?
- "**Both** times… not good enough." That is 2 of 2, and you kept no copy to check the verdict against. Who judged it, and against what standard? Nothing you wrote down answers that.

Your own text already contradicts two of the three.

## 7. The record of thinking

Write this **before** drafting and compare it at the end:
- What you believe now about how to split the monolith, with confidence 0–100.
- Which of your four half-ideas you expect to survive.
- At the end: what changed, what surprised you, and which gaps closed and how.

A good-looking paper proves nothing about thinking, because a model can produce one with none. The receipt is the evidence, not the polish.

## 8. The plain statement

On Tue 29 Dec, write your conclusion in at most 2 sentences and 45 words, with the numbers it depends on. If you can't, go back to testing claims, not to polishing.

## 9. Cold reads

- **Mon 4 Jan:** a colleague or the reviewer agent reads the thinking document without background. They say in 2 sentences what they understood, and you compare that with what you meant.
- **Mon 25 Jan:** the same test on the paper itself.

## 10. How you will know it's working

Check these on the dates shown. The thresholds are my defaults, not evidence-based.

| Check | Date | Working if |
|---|---|---|
| Sessions done | Fri 18 Dec | At least 7 of 8 |
| Mess output | Thu 10 Dec | 4 files, 400–800 words each, none edited after freezing |
| Rate | Mon 7 Dec | At least 16 words/minute |
| Deletions | Every week | 0 files deleted, with rejects in `junk.md` |
| Ledger | Thu 17 Dec | At least 8 claims tested, `claims.py check` shows no ERROR |
| Plain statement | Tue 29 Dec | Exists, ≤45 words |
| Cold read | Mon 4 Jan | The 2-sentence readback matches your intended point |
| Standing behind it | Mon 25 Jan | Every number is sourced or marked unchecked, and you can answer the strongest counterexample |

**If it's failing:** if you do fewer than 3 sessions in a week, shorten the next ones to 15 minutes instead of dropping them. Two such weeks in a row means the plan needs redesigning, not more willpower.

**Unchecked:**
- Whether this method will produce a paper you stand behind. I can promise the method, not the result.
- The evidence base is thin. One small study found a forced schedule beat writing when in the mood (3 groups of 9, with a money penalty for missing sessions). Reviews of writing-to-learn find small average effects.
- Whether your deletions were perfectionism or accurate judgment, which the frozen drafts will show.
- The holiday dates.

**Next action (10 minutes, today):** fill in the skeleton in section 2 and write each half-idea as one line. On Mon 7 Dec at 07:30, start the first 25-minute mess.
