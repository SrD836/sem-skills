**Mode:** Mode 1 (run the session) from Stage 1, with the 07:30 weekday slots as the cadence. The method is the same, but the plan has to fit 30-minute sessions instead of 3-hour blocks.

## Starting assumptions

- **Slots:** 07:30 to 08:00 on weekdays, 25 minutes of writing and 5 minutes of logging. No weekend sessions.
- **Calendar:** Mon 7 Dec 2026 to Fri 29 Jan 2027 is 40 weekdays. I've excluded 25 Dec and 1 Jan as days off, which leaves 38 slots. Change this if you work those days.
- **Paper length:** I'm assuming about 2,500 words. That's my default, not a requirement. Adjust it if your org has a limit.
- **Numbers:** Any number the paper uses has to come from work data. You'll need to pull it yourself, so Week 3 has a slot for that.
- **Sources:** I used only the figures in the skill's own text, not `EVIDENCE.md`, which I didn't open.

## The plan

| Week | Stage | Sessions (07:30, 25 min writing + 5 min log) |
|---|---|---|
| **1: 7–11 Dec** | Brief, then Mess | **Mon 7:** Brief (30 min): the question, what you think you think, confidence 0–100, final form. **Tue 8 to Fri 11:** one 25-minute Mess per half-idea, 400–800 words each, no deleting. Freeze each file. |
| **2: 14–18 Dec** | Surface, first tests | **Mon 14:** the agent extracts the claim ledgers; you pick the one the paper will argue for (30). **Tue 15:** name 3 claims, 3 gaps and 3 connections; write your predicted understanding as a % (30). **Wed 16:** Mess 2 on the chosen position, written against its strongest objection. **Thu 17 and Fri 18:** test the claims the conclusion rests on (30 each). |
| **3: 21–24 Dec** | Tests, holiday week | **Mon 21:** pull the numbers you need from work systems (30). **Tue 22 and Wed 23:** test those numbers and every absolute ("always", "nobody") (30 each). **Thu 24:** optional, skip allowed. |
| **4: 28–31 Dec** | Ledger check, first draft | **Mon 28:** `claims.py check`; move anything untested into `unchecked` (30). **Tue 29:** write the argument as 5 sentences, one per tested claim (25 + 5). **Wed 30:** write v1 from those 5 sentences, about 1,500 words (25 + 5). **Thu 31:** optional slack. |
| **5: 4–8 Jan** | Tidy | **Mon 4 to Thu 7:** four tidy passes, one per day, each 30 min, each a new file. Run `tidy_diff` after each one. Cut to `junk.md`, never delete. **Fri 8:** slack. |
| **6: 11–15 Jan** | Plain test | **Mon 11:** write the main claim in at most 2 sentences and 45 words; run `draftstats`. **Tue 12 to Thu 14:** fix flagged sentences and recheck any numbers that changed (30 each). **Fri 15: checkpoint.** If the plain statement works, continue. If not, narrow the paper's scope. Do not add time. |
| **7: 18–22 Jan** | Receipt and cold read | **Mon 18:** fill the receipt: before and after beliefs, confidence, surprises, gaps (30). **Tue 19:** run `receipt_check` and close the gaps (30). **Wed 20:** reviewer subagent does a cold read (30). **Thu 21:** act on the verdict (30). **Fri 22:** read the draft aloud and freeze the submission candidate (30). |
| **8: 25–29 Jan** | Buffer and submit | **Mon 25 and Tue 26:** reviewer corrections (30 each). **Wed 27:** check every number is sourced; update the receipt (30). **Thu 28:** submit. **Fri 29:** deadline margin. |

Total: about 32 writing sessions, or roughly 13 hours of writing. Your two Sunday attempts were 6 hours and kept zero words. The paper is written for colleagues, so it is a second document with its own brief (Stage 8). The workspace stays as your record of the thinking.

## How you'll know it's working

**Good signs (check every Friday):**
- You held at least 4 of 5 slots in the week (my default).
- No file was deleted. Every cut is in `junk.md`.
- Each week, at least one more claim moves to "tested" in the ledger.
- Your Mess sessions reach 400 words by Week 2.
- The plain statement is ready by Fri 15 Jan.
- Your predicted understanding (Tue 15 Dec) and your receipt (Mon 18 Jan) can be compared. A drop is useful information, not a failure. The skill's evidence says people often overestimate how well they understand something.

**Warning signs, and what to do:**
- **Three or more missed slots in one week, or two weeks under 4:** shorten sessions to 15 minutes but keep the slot. Shorten before you drop a slot.
- **No plain statement by Fri 15 Jan:** narrow the claim. Don't add time.
- **A file has gone missing:** stop, restore it from the frozen copy, and find out why.
- **The reviewer can't restate the point in one sentence:** the paper is unclear, so fix the paper, not the plan.

The schedule and the written record are what this plan guarantees. It does not guarantee the paper will be good. The skill's evidence on whether writing improves thinking is mixed.

## Next step

Today (Friday), I can set up the workspace (`thinking/monolith-split/`) and generate the 07:30 calendar file for 7 Dec to 29 Jan, excluding 25 Dec and 1 Jan. Do you want me to do that now? And tell me if any of the default assumptions above are wrong.
