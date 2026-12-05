# Position paper plan: monolith split, due Fri 29 Jan 2027

**Mode:** Mode 1 (run the session), starting at Stage 1, with Mode 3 (cadence) for the calendar. I've done this in one message because there's no folder yet. Every date below assumes Monday–Friday 07:30 sessions. Sundays are off. Dec 24, Dec 31 and Jan 1 are off by my default, so tell me if that's wrong.

## 1. Mode and plan

- **Structure:** 35 sessions of 30 minutes (25 min work, 5 min log). That is 17.5 hours, about 2.9 times your previous 6 hours.
- **Phases:** brief and messy first draft (wks 1), claim testing (wks 2–3), tidy passes (wks 4–6), plain statement and receipt (wks 6–7), expansion into the paper (wks 6–8), cold read and submit (wk 8).
- **Rule:** a missed slot is not a failure. Never make up two slots in one day.

## 2. You write; I don't

I won't write the argument, the paper, or any sentence of it. I will ask questions, extract claims, count words, check numbers, and run the reviewer. For the plain statement, here is a fill-in skeleton, to be completed in your words: *"My position is ___ because ___. I would be wrong if ___."*

## 3. Messy first draft, kept

- **Tue 8 Dec, 07:30:** 25 minutes, 400–800 word target. No deleting, no fact-checking, `[CHECK]` marks gaps.
- **Wed 9 Dec:** finish it if under 400 words, then freeze it as `v0-mess.md`. Nothing is deleted. Anything you want to cut goes to `junk.md`.

## 4. Claim ledger (from your message)

| id | Claim | Test | Status |
|---|---|---|---|
| C1 | "I can only write in a free 3-hour block" | Counterexample: run 5 weekday slots and see | open |
| C2 | "I wait until I feel inspired" | Reversal: what happened when you wrote without it? | open |
| C3 | "The 1,400-word drafts were not good enough" | Source: name the specific flaw. Not stated yet | open |
| C4 | Target length of 2,000 words (my default) | Source: the venue's or sponsor's length rule | open |
| C5 | The four half-ideas are the candidate split options | Example and counterexample for each | open |

Add your four half-ideas as C5a–C5d when you have the list.

## 5. Calculations

- **Past output:** 2 × 1,400 = 2,800 words in 2 × 3 h = 6 h, which is 467 words per hour. Words kept: 0.
- **What that shows:** the output rate was fine. The loss came from judging drafts the next day. So the change is when judgment happens, not how long you write.
- **Capacity:** 35 × 30 min = 1,050 min = 17.5 h.
- **Expansion:** at your past rate, a 25-minute slot yields about 195 words (467 × 25/60). So 1,000 new words need about 5 slots. A 2,000-word total is therefore the default. Longer than that needs more slots, which means cutting elsewhere.

## 6. Absolutes to challenge

- "I **can only** write when I have a free 3-hour block." Ask for a counterexample: any time you wrote something without a block.
- "I **wait until** I feel inspired." Ask for the date and length of the last time you wrote without it.

## 7. Record of your thinking

- **Mon 7 Dec, in `brief.md`, before drafting:** your position in one line, and your confidence that a split can be argued in this paper, from 0 to 100.
- **Mon 18 Jan:** update the receipt with the confidence you have now, any surprises, and whether any belief changed.
- A good-looking text is not evidence of thinking. A model can produce one with none. The receipt is the evidence.

## 8. Plain statement

- **Wed 13 Jan:** two sentences, at most 45 words, with the numbers it depends on. Run `draftstats` on it.
- **If it can't be said plainly:** go back to claim testing. Don't polish.

## 9. Cold read

- **Wed 20 Jan:** run the `semtabula-reviewer` on the tidied thinking document (not the expansion).
- **Mon 25 Jan:** send the full paper to a human reader you choose, with one question: "In two sentences, what is the position, and what would change it?"
- **Wed 27 Jan:** compare their two sentences with your plain statement. Where they differ, you know what to fix.

## 10. Limits, next action, and adjustment rules

**Not checked:** venue length, the audience, and whether your four half-ideas are the real options.

**What the method cannot promise:** a good paper. The evidence that writing improves thinking is small and mixed, so treat this as a method for finding out what you think, not a guarantee.

**Adjustment rules:**
- By **Fri 18 Dec**, if fewer than 8 of 10 slots are done: cut the mess target to 300 words and sessions to 20 minutes.
- By **Wed 13 Jan**, if there is no plain statement: cut scope to 2 claims and email whoever owns the deadline by **Fri 15 Jan** to ask for a one-week extension.
- By **Fri 22 Jan**, if there is no full draft: cut the target to 1,500 words.

**Next action, Mon 7 Dec 07:30 (15 min):** write your position in one line and your confidence from 0 to 100 in a new file called `brief.md`. Then do the first 15 minutes of the mess.

## Signals that it's working

| Signal | Where | Target by |
|---|---|---|
| Sessions completed | session log | 28 of 35 by Fri 22 Jan (80%) |
| `v0` frozen and intact | file on disk | Wed 9 Dec |
| Ledger claims with a real test | `ledger.json` | 8 tested by Fri 18 Dec |
| No whole sections deleted | `tidy_diff` output | every pass |
| Word trend | word counts per version | `v0` 400–800, tidy passes shrinking, total near 2,000 by Fri 22 Jan |
| Plain statement | `draftstats` | at most 45 words by Wed 13 Jan |
| Receipt | `receipt.md` | at least 1 surprise and a stated answer on whether you changed your mind, by Mon 18 Jan |
| Cold read | reader's two sentences | match your plain statement by Wed 27 Jan |

**Warning sign:** if you delete a whole file or section in a session, stop and move the text to `junk.md`.

## Full schedule

| Week | Mon | Tue | Wed | Thu | Fri |
|---|---|---|---|---|---|
| 1 (7 Dec) | 7: brief 15 + mess 15 | 8: mess 25 | 9: finish mess, freeze `v0` | 10: extract claims, walk ledger | 11: gaps, connections, prediction % |
| 2 (14 Dec) | 14: test C1–C2 | 15: test C3–C4 | 16: calculations with steps | 17: absolutes | 18: `claims.py check`, update unchecked |
| 3 (21 Dec) | 21: remaining claims | 22: open sources | 23: final ledger check | 24: off | 25: off |
| 4 (28 Dec) | 28: tidy `v1` pass | 29: `tidy_diff`, react | 30: cut pass | 31: off | 1 Jan: off |
| 5 (4 Jan) | 4: tidy `v2` pass | 5: `tidy_diff` | 6: second cut pass | 7: `tidy_diff` | 8: review `junk.md`, pick outline |
| 6 (11 Jan) | 11: tidy `v3` pass | 12: `tidy_diff` | 13: plain statement | 14: expansion 1 | 15: expansion 2 |
| 7 (18 Jan) | 18: receipt | 19: expansion 3 | 20: reviewer cold read, react | 21: expansion 4 | 22: expansion 5, full draft done |
| 8 (25 Jan) | 25: send to reader, fix 25 min | 26: fix open gaps | 27: compare reader's summary | 28: final edits, freeze | 29: submit, no new writing |

Two things to decide now: (1) the length the venue requires, since 2,000 words is my default and everything above is sized for it; (2) whether to set up the workspace folder. If you give me a folder, I'll create it, run the extraction scripts on your `v0`, and log each session.
