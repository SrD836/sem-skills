I wouldn't keep the change yet. The 10/12 result doesn't show the new prompt is better:

- **You tuned on these 12 cases.** You read the failures and wrote the fix for them, so passing them is expected.
- **Two cases is within normal variation.** One run per case can easily produce 8/12 or 10/12 from the same prompt.
- **A total hides regressions.** The new prompt could fix all four failures and break two cases that passed before, and the score would still go up.

I tried to create the setup files in `<scratchpad>/friday-status\`, but writing there wasn't permitted, so nothing is on disk yet. Here is the setup in full. Tell me to write it, or grant write access, and I'll create the files.

## What you write

**`prompt.md`** is the only thing you change. Merge these hard rules into your current prompt:
1. Use only facts in this week's DATA block. No figures from earlier weeks or from memory.
2. Never state a date, amount, delivery date, or deadline that isn't in DATA. If it's missing, leave it out.
3. Never write "excited," "thrilled," "delighted," or "excited to share," and don't open with a sentence about being happy to share.
4. Open with the client's first name and go straight to the update.
5. Under 150 words. Bullets only if DATA has more than 3 items.
6. Output only the subject line and body.

Those rules target your four failures. The invented date and the old invoice total are the stale-data and guessing problems, which rules 1 and 2 address.

**Per-client data**: for each Friday, save that week's source numbers as `cases/<client>-<date>/facts.txt`. Write them in the same form the emails use ("March 4", not "2026-03-04").

**No memory folder or skills yet.** Stable facts go in the prompt. Weekly numbers come in fresh each week. A skill only pays off once you repeat the same instructions across several tools.

## What you test

The 12 old cases are now a **dev set**. Use them for fixing, not for deciding.

You need about 6 **held-out** cases from recent or upcoming Fridays, frozen before you edit the prompt again. If you don't have the old source data, start saving it now.

**`check.py`**, a small script with no API calls, flags:
- banned phrases,
- dollar amounts not in that week's facts,
- month-day dates not in that week's facts,
- required text missing from an optional `case.json`.

It can't catch wrong claims in ordinary wording, so you still read every draft.

**Each run**: a fresh chat per case, two full runs (run-a and run-b) to measure consistency. A case passes only if it passes both.

## How you decide next time

Write this rule down before testing. Keep a new prompt only if, on the held-out set:
- zero automated failures in both runs;
- zero regressions, meaning no case the old prompt passed now fails;
- at least as many drafts sendable unedited as the old prompt;
- average editing time under 5 minutes (you're at about 15).

Otherwise revert and log why. Change one thing per run, and log each change in a results table with the date, the change, both scores, and the decision.
