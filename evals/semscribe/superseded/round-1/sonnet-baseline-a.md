I couldn't write the files, because the write permission wasn't granted. Nothing was created. The full setup is below, so you can paste it into files yourself or re-run me with write access.

## Should you keep the change?

**Keep it provisionally, but don't count 10/12 as proof.**

- **You tuned on the test.** You wrote the new prompt after seeing those 12 failures, then scored it on the same 12. A prompt that says "never open with Excited to share" will always fix those two emails. That says nothing about next Friday.
- **2 emails out of 12 is within noise.** You ran it once, and LLM output varies from run to run. 8/12 against 10/12 could easily be 9/12 against 9/12 on another run.
- **Two of your four failures aren't tone problems.** The invented date and the stale invoice total happen when the model lacks the fact and fills the gap. A prompt tweak only partly fixes that. The durable fix is to give it a `facts.txt` each week and make it write `[CONFIRM: …]` when something is missing.
- **The change is low-risk, so adopt it while you test it.** It costs nothing to use. Just don't call it validated.

## What to write (4 small files)

1. **`SKILL.md`**: your rewritten prompt, plus these rules, each traced to a real failure:
   - Use only dates that appear in `facts.txt`. If a date is missing, write `[CONFIRM: delivery date]`.
   - Use only this week's invoice total from `facts.txt`.
   - Never open with "Excited to share", "Thrilled" or similar. Open with the single most important fact.
   - End with a list of every open `[CONFIRM]`.
2. **`memory/clients.md`**: 3–4 lines per client on how they like to be addressed, what they care about, and what to avoid. Fill it in once.
3. **`memory/failure-log.md`**: one line each time you fix something by hand. If the same failure shows up twice, it becomes a rule.
4. **`facts.txt`, each Friday**: per client, what was delivered, the confirmed next date and the current invoice total. This takes you about 3 minutes and removes the two worst failures.

## What to test

**Pass means all four are true:**
1. Every date is in `facts.txt`.
2. The invoice total is this week's.
3. It doesn't open with "Excited to share" or similar.
4. You'd send it with under 2 minutes of edits.

- **Automate 1–3 with a short script.** It checks that every `$` amount and date in the draft appears in `facts.txt`, and that no banned phrase appears. You judge item 4 by reading.
- **Dev set:** your 12 old cases. Use them only for debugging.
- **Holdout set:** the next 12 real emails, which is two Fridays. Don't tune the prompt on them.
- **Three nasty cases:** one with the delivery date missing, one where the invoice total changed, and one with a quiet week. The right behavior in each is `[CONFIRM]`, not a guess.
- **Run each case 3 times**, because output varies.

## How to decide, written before you see results

- **Keep v1 permanently** if, across 12 fresh emails, at most 1 fails, none has a wrong fact, and your average fix time is under 5 minutes.
- **Roll back to the old prompt** if 3 or more fail, or if any wrong date or total reaches a client.
- **In between:** change one rule, re-run, and log it. Never change two things at once.
- **Any future prompt** must pass everything the current one passes. Don't count a new prompt as better just because the total went up.

Also track **minutes spent fixing**. Your starting point is about 15 minutes per email. That number matters more than pass counts, and you haven't measured it for v1 yet.

If you grant write access, I'll create the folder, the script and the score sheet in one go. If you paste your rewritten prompt, I'll fold it into `SKILL.md`.
