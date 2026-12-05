I couldn't write the files because the permission prompts weren't granted, so nothing exists on disk yet. The setup is below. If you approve writes, I can create it as files.

## Should you keep the change?

**Don't count 10/12 as evidence the prompt is better.** Three reasons:

1. **You wrote the new prompt after seeing those 4 failures, then tested it on the same 12.** That checks whether it memorized them. It doesn't check whether it generalizes.
2. **It's one run.** Model output varies between runs. Going from 8 to 10 is a 2-case difference, which is inside normal noise.
3. **A prompt can't fix two of your three failures.** An invented delivery date and last week's invoice total happen when the model doesn't have the true value. The fix is to give it a facts file each week, plus a rule: if a date isn't in the facts, write "date to be confirmed".

The "Excited to share" problem is different. A banned-opener rule plus a string check handles it.

Adopting the new prompt as a trial costs little, because you read every email anyway. Just don't record it as proven. Judge it on new cases, using the rule below.

## What you write (4 small files)

1. **`facts.md`, filled in every Friday (about 5 minutes).** For each of the 6 clients, list:
   - confirmed delivery dates, or NONE
   - this week's invoice total, with the invoice number
   - work done
   - blockers

   This is the main fix for the invented date and the stale total.
2. **`SKILL.md`, the skill (your rewritten prompt plus rules).** It should say:
   - Use only dates and totals from this week's `facts.md`.
   - If a date is missing, write "date to be confirmed". If a total is missing, write "[INVOICE TOTAL MISSING]".
   - Never open with "Excited to share", "Thrilled" or similar. Lead with the most important fact for that client.
   - After the emails, add an "Unverified" section listing every date and dollar figure used and which line of `facts.md` it came from.
3. **`memory/clients.md`, short notes.** Put in the global rules (no hype, no figures that aren't in the facts) and one line per client on tone and what they care about. Add a line only when you fix something that will recur.
4. **`check.py`, a small script (about 40 lines).** Run it as `python check.py draft.md facts.md`. It flags three things:
   - hype openers
   - dates that aren't in `facts.md`
   - dollar amounts that aren't in `facts.md`

   It covers all 4 of your known failures automatically. You still read each email for tone.

## What you test

- **Define pass/fail before testing.** Hard fail means any of: hype opener, a date not in the facts, or a total not in the facts. Soft check: could you send it with under 2 minutes of edits?
- **Each case needs its true facts.** For your 12 old emails, rebuild what the real dates and totals were that week. If you can't, drop that case. Without ground truth, "invented date" can't be tested.
- **Keep two sets.**
  - The **regression set** is the 12 old cases. It only confirms nothing got worse.
  - The **fresh set** is new Fridays the prompt never saw. Save every real Friday as a case (about 2 minutes to mark). Aim for 6 or more before deciding.
- **Run each prompt version 3 times per case.** Log each run as `version, case, run, hard_fail, soft_ok`.

## How you decide next time

Write this rule down now and don't renegotiate it later. Adopt a new prompt only if all three hold:
1. It has zero hard failures on the fresh set, or clearly fewer than the current version, across about 18 or more runs.
2. It has no new kind of failure on the regression set.
3. Your editing time per email isn't higher.

Otherwise keep the current version. Change the skill at most once every 3 weeks, and one thing at a time, so you know what caused any change.

## Weekly routine (about 10 minutes)

1. Fill in `facts.md`.
2. Draft the emails and run `check.py`.
3. Fix the drafts. If a fix will recur, add one line to `clients.md` or one rule to the skill.
4. Save the week as a case.

The 15 minutes of fixing should drop mostly because the facts file removes the date and total errors. Track your fix time each week. That number shows whether this is working, not the pass count.
