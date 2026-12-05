**Keep the change, but only provisionally.** Don't treat 10/12 as proof it's better.

- **The test isn't independent.** You wrote the new prompt after seeing those 12 failures, then scored it on the same 12. The prompt may simply have been fitted to those cases.
- **The gap is two emails, from one run.** Sampling noise alone can move the score by two. "Score went up" only means something on cases the prompt hasn't seen, or averaged over repeated runs.
- **Prompt wording can't fully fix two of the failures.** An invented delivery date and last week's invoice total are missing-input problems. If the model doesn't have this week's facts, it will fill the gap. "Excited to share" is the only purely stylistic failure.

Adopting it costs nothing, because you can roll back instantly. The cost comes from believing it works and stopping to check. So use it, and let the next few Fridays confirm it.

## What you write (3 files)

**1. `friday-email/SKILL.md`** (the instructions, in your own words)
```
Write the Friday status email for ONE client from the inputs I paste.

Inputs I always provide: client name, this week's work done, next steps,
delivery dates (only these), this week's invoice total (only this).

Hard rules:
- Use only dates and amounts that appear in the inputs. If one is
  missing, write "[TBC – need from the owner]" instead of guessing.
- Never use last week's email as a source of numbers.
- Do not open with "Excited to share", "Thrilled", or similar.
  Open with the most important fact for the client.
- <your length / tone / structure rules here>
End with a list: "Facts I used from inputs" and "Placeholders left".
```

**2. `memory/clients.md`** (stable facts only)
One short block per client, covering the contact name, tone preference, things to avoid, and recurring quirks. Don't put weekly numbers here. Stale numbers in memory are how last week's invoice total gets quoted.

**3. `evals/cases.md` plus `evals/log.md`**
Your 12 marked emails, each with its inputs, its pass/fail and the reason. Also a running log that gets one row per Friday.

## What you test

Each check is a yes/no question you can answer in seconds.

| Check | How |
|---|---|
| No banned opener | Automatic: search the first line for "Excited", "Thrilled", "Delighted" |
| Every date in the email appears in my inputs | Quick scan, or ask Claude to list each date with its source |
| Invoice total matches this week's input | Compare by eye |
| Would I send it with under 2 minutes of edits? | Your judgment, recorded as pass/fail |

The first three are the failure types you already found. Make them hard rules where any single failure means the email fails.

Also split your cases:
- **The 12 old cases are now your regression set.** They tell you whether a prompt change broke something, but they can't show improvement.
- **Every new Friday email is a fresh test.** Six per week means 18 fresh cases in three weeks, which is a real sample.
- Run the old 12 three times each on the new prompt, and expect some wobble.

## How you decide next time

For every future prompt change, write down before you test what you expect to improve. Then:

1. Run it on the regression set (3 runs each). Reject it if any hard-rule check regresses.
2. Run it live for 3 Fridays, logging per email: hard-rule failures and minutes spent fixing.
3. **Keep it if:**
   - There are zero invented dates or amounts across the 18 emails.
   - Fixing time is clearly below your 15-minute baseline. I'd use under about 8 minutes as the bar.
4. **Revert if** any invented fact reaches a draft without a placeholder, or fix time hasn't moved.
5. Change only one thing at a time, so you know what caused the result.

The real metric is your 15 minutes per email. Pass rates are only a proxy for it.

## One thing to do today
Look at the 2 emails that still fail on the new prompt. If they fail on dates or amounts, the fix is the inputs rule above, not more prompt wording.

I can write these files to a folder of your choice, with your 12 cases pre-filled in `cases.md`. If you want that, tell me where to put them and paste the old failing outputs.
