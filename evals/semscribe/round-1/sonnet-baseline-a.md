**Keep the change, but not because the score went up.** 8/12 to 10/12 is a difference of two emails, from a single run, on the same 12 cases you used to write the new prompt. The model's output varies from run to run, and you tuned the prompt to those exact failures. That result is too weak to count as proof. Adopt it provisionally because the changes are cheap and sensible, then judge it on new Fridays.

Before you adopt it, check two things. Did the 2 newly passing emails fix the failure types you targeted? Did any of the 8 that passed before now fail?

The invented date and the stale invoice total are probably not wording problems. Claude invents a date when it has no date, and it quotes last week's total when it has no current one. The fix is to give it this week's facts as input every time, and to make it write `[CONFIRM: delivery date]` when a fact is missing.

## What you write (four small files)

```
friday-status/
  memory/
    clients.md        # the 6 clients: name, contact, tone notes, current projects
    style.md          # banned openers ("Excited to share"), length, sign-off, 2 emails you liked
  skill/SKILL.md      # the procedure below
  weekly-input.md     # you fill this in each Friday: dates, invoice totals, what shipped
  evals/
    cases/            # one file per past email: its inputs and your pass/fail verdict
    checklist.md
    log.md            # one line per Friday
```

**Memory rule:** memory holds only stable things, such as tone and client preferences. It never holds dates or amounts. Those come from `weekly-input.md` every week, so nothing can go stale.

**SKILL.md procedure:**
1. Read `clients.md`, `style.md` and `weekly-input.md`.
2. Draft one email per client using only facts in `weekly-input.md`.
3. Where a fact is missing, write `[CONFIRM: ...]` and never guess.
4. Check the draft against `checklist.md` and fix it before showing it to you.
5. Never open with "Excited to share" or similar. Start with the most useful fact.

## What you test (binary checks)

| # | Check | How |
|---|---|---|
| 1 | Every date in the email appears in the inputs, or is marked `[CONFIRM]` | by eye, 30 seconds |
| 2 | Invoice total matches this week's input exactly | by eye |
| 3 | No banned opener or phrase | search the text |
| 4 | Nothing claimed that isn't in the inputs | by eye |
| 5 | Needed under 5 minutes of editing | your stopwatch |

Checks 1, 2 and 4 are the failures you actually saw. Check 5 is the one that matters most, because the 15 minutes is your real cost.

Your 12 old emails are now your practice set. To test properly, you need three more things:
- Add each real Friday's inputs and verdict as a new case. Six emails a week gives you new cases quickly.
- Add a few deliberately hard cases: a week with no delivery date, a week where the invoice didn't change, a client with an unusual tone.
- Run each case 3 times, not once, so you can see how much the output varies.

## How you decide next time

- **Making a change:** change one thing at a time. Keep it if it fixes its target, breaks nothing that passed before, and holds across the 3 runs. With about 12 cases, a gap of 1 or 2 is noise.
- **Final judgment:** after 4 Fridays (24 emails), compare against your baseline of 8/12 passing and about 15 minutes of editing. Keep the setup if the pass rate is clearly higher and your editing time has dropped, for example to 5 to 8 minutes. If not, revert.
- **Any real failure:** an invented fact or a wrong amount in a draft means you add that case to the set, then fix the cause.
- **Log:** after each Friday, write one line in `log.md` with the date, passes out of 6, editing minutes, and what went wrong.

If you give me your current prompt, your new prompt and a few sanitized client details, I can create these files for you. I can also draft the first `weekly-input.md` template.
