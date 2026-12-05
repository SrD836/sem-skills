# Verdict

**Keep the new prompt as a draft for two Fridays. Don't call it an improvement yet.** The data doesn't show one.

## The arithmetic

- **Old prompt:** 8 of 12 passed (range 39 to 86 %).
- **New prompt:** 10 of 12 passed (range 55 to 95 %). These ranges overlap almost completely.
- **Best case:** the new prompt fixed 2 emails and broke none. That is 2 to 0 on a sign test (p = 0.5). The rule needs 6 to 0, 8 to 1, 10 to 2 or 12 to 3 before you keep a change on the score alone.
- **Why the gain is inflated:** you wrote the new prompt after reading those exact 4 failures, then tested it on the same 12 emails, once each. A ban on "Excited to share" will fix those 2 cases almost by construction. That shows the prompt learned the examples. It doesn't show it will do better next Friday.
- **Why keeping it is still cheap:** you read every email before it goes out, and nothing sends itself. The rules are also sensible whatever the score says.
- **What the prompt can't fix:** the invented date and the stale invoice total are missing-data problems. If the agent isn't handed this week's dates and totals, no wording fixes that. The setup below puts those facts in a file.

The skill's check-an-existing-result mode also asks for your per-case results as a file with columns `case,version,run,pass`, 12 rows per version. Send that and I'll run `score.py` for the counts. Without it I only have your totals.

---

# Setup sheet: Friday client status email

## 1. Job and parked jobs
**Job:** the Friday status email to 6 clients, drafted with Claude and read and fixed by you.
**Parked:** every other job. Don't start a second one until this one has a trusted score.

## 2. The brief (save as `briefs/friday-email.md`)
```
Goal: Draft this Friday's status email for one client. Clients forward these, so every fact must be right.
Context: Read facts.md (this week's delivery dates and invoice totals) and voice.md before writing. The input also holds my notes for this client.
Done looks like: Plain-text email, under 150 words, subject line plus body. No "Excited to share" or similar openers; start with the single most important update.
Avoid: Inventing or estimating a delivery date. Quoting an invoice total that is not in this week's facts.md. Opening with "Excited to share".
Check your work: List every date and every money amount in the draft and where in facts.md or my notes it comes from. If one has no source, write CONFIRM in capitals in its place.

Before you start, ask me up to five questions about anything unclear.
```
You also approve the draft before it goes anywhere. The agent never sends.

## 3. Memory: three files, each under one page
1. **`CLAUDE.md`** (the rules file Claude Code reads):
   - Line 1: before any task, read `voice.md` and `facts.md`.
   - Line 2: if a date or amount is not in `facts.md` or my notes, write CONFIRM; never estimate.
   - Line 3: drafting is fine; sending, paying or deleting means ask first.
   - Leave out: client company descriptions the agent can read in the input, and any overview.
2. **`voice.md`:**
   - Line 1: clients hate "Excited to share" (reason: they read it as hype).
   - Line 2: 3 past emails you loved, quoted, with one line each.
   - Line 3: 3 you couldn't stand, with one line each.
   - Leave out: other people's private data.
3. **`facts.md`**, refreshed by you every Friday before drafting:
   - Line 1: the date of the update.
   - Line 2: one row per client with delivery date and this week's invoice total.
   - Line 3: "Replace, don't append; last week's rows are deleted."
   - Leave out: anything older than this week, and any passwords or card numbers.

Once the files exist, run `audit_memory.py` on the folder and fix every FAIL.

## 4. Skill outline: `friday-status-email`
- **Description:** drafts the weekly client status email. Use when I say "Friday status email", "client update" or "weekly update for clients".
- **Steps:**
  1. Read facts.md and my notes (because stale totals get forwarded).
  2. Open with the most important update, never an enthusiasm phrase (because clients hate it).
  3. Source every date and amount, or write CONFIRM (because an invented date is a promise).
  4. Finish with the source list for me to check.
- **Finish line:** one draft per client, plus the source list.
- **First dated mistakes (from your review of the 12 emails, 2026-12-04):**
  - Invented delivery date.
  - Quoted last week's invoice total.
  - Opened with "Excited to share" (twice).
- Test the skill in a fresh session. Anything you have to add by hand in the chat belongs in the file.

## 5. Test plan

| Item | Plan |
|---|---|
| Dev cases | Your 12 old emails, with the 4 failures as the hard cases. Used for tuning only. |
| Held out | The next real Fridays: 6 emails a week, so 12 fresh cases by Dec 11. Never used to tune. |
| Runs | Each case run 3 times per version. Record the minutes you spend fixing each one. |
| Checks (yes/no) | 1. Is every delivery date in the email also in facts.md or the notes? 2. Does the invoice total equal this week's figure? 3. Does the opening avoid "Excited to share" and similar? |
| Check 3 | A plain text match, no judge needed. |
| Judge | `semscribe-judge` for checks 1 and 2, on a model different from the one that drafted. First grade 10 results yourself, write `case,human,judge`, and run `judge_check.py`. Below 80 % agreement or kappa 0.4, rewrite the rubric. |
| Blind comparison | Run old and new prompts on the same Friday inputs, and grade without knowing which is which. |

**Keep/discard rule:** compare case by case and count emails the new version fixed against emails it broke. Keep only at 6 to 0, 8 to 1, 10 to 2 or 12 to 3. Anything less means "no evidence", and you keep the simpler version. 7 to 1 does not pass (p = 0.070).

**An honest limit:** your old version passes about 2 of 3. With only 12 fresh cases, a modest real gain may never reach 6 to 0, so a "no evidence" result is a likely outcome. The minutes you spend fixing each email may show the difference sooner than the pass count.

## 6. Figures
- Old prompt: 8 of 12 (range 39 to 86 %).
- New prompt: 10 of 12 (range 55 to 95 %).
- Best-case comparison on the old cases: 2 to 0, which does not pass.
- Your 15 minutes per email is your own number. I won't total it into hours saved, because you haven't said how many of the 6 take that long.

## 7. First two weeks (all drafts, nothing sends)
1. **Fri Dec 4 (today):** create the three memory files and the skill. Use the new prompt as a draft on today's 6 emails, saving each output and your corrections.
2. **Dec 5 to 7:** grade 10 results yourself, run the judge on the same 10, and run `judge_check.py`.
3. **Fri Dec 11:** same routine, with old and new prompts run blind on the same inputs. Update facts.md first.
4. **Dec 12:** export `case,version,run,pass` and run `score.py`. Apply the keep/discard rule.
5. **Dec 14:** record the decision with its counts and ranges. If it's "no evidence", keep the simpler prompt and the memory files.
6. **Dec 18:** weekly memory pass: list anything stale, contradictory or duplicated, and ask before changing it.

Don't schedule or automate sending. Don't start an overnight improvement loop until the keep/discard rule is fixed and the held-out run is done.

## 8. What this can't tell you
- It measures only what the cases cover. A new kind of client update isn't tested.
- The judge model is itself a source of error.
- 12 cases can't show small gains.
- It can't show that this beats other setups, only whether this prompt works for you.

---

Want me to run the `semscribe-reviewer` agent on this sheet, on a different model from this one, before you create the files? And if you can export the per-case results for your 12 emails, I'll run `score.py` on them.
