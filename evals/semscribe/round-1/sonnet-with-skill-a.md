# Should you keep the change?

**Not on this evidence. Keep the old prompt as the default until a fresh test says otherwise.** The new prompt isn't proven worse. The 12-case run just can't show it's better.

- **The scores overlap.** 8 of 12 is 67% (range 39 to 86%). 10 of 12 is 83% (range 55 to 95%). The change is 2 cases, or 17 points, and one case is worth 8 points here.
- **The cases weren't a fair test.** You wrote the new prompt after reading those 12 emails and their 4 failures, then tested on the same 12. It may have learned those cases.
- **The keep rule can't be met on these cases.** I'd keep a change only if cases that improved outnumber cases that got worse by at least 6 to 0, 8 to 1, 10 to 2 or 12 to 3. Only 4 of your 12 cases failed before, so at most 4 could improve. The best possible result is 4 to 0, which is below 6 to 0.
- **It was one run per case.** Claude's drafts vary between runs, so a single run can flip a case by luck.

Adopting it as a draft costs little. Don't call it "fixed" or delete the old prompt yet.

# Setup sheet: Friday client status email

**Parked jobs:** none yet. Add them to this list when they come up.

## 1. Brief (five fields)

- **Goal:** Draft the Friday status email to each of my 6 clients. I send it after fixing it, so it must be right without edits.
- **Context:** Read `AGENTS.md`, `clients.md` and `voice.md` first. This week's facts come from `this-week.md`, which I paste each Friday.
- **Finished looks like:** One email per client, plain text, under 150 words (my estimate, adjust to your usual length), starting with the status itself.
- **Avoid:** Never open with "Excited to share". Never state a delivery date or an invoice total that isn't in `this-week.md`. If one is missing, write "TBC" and list it under "Missing facts".
- **Check yourself:** Before finishing, list every date and amount in each email next to its source line in `this-week.md`. Ask up to five questions before starting.

## 2. Memory (three files, each under one page)

- **`AGENTS.md`** (use `CLAUDE.md` if you run Claude Code).
  - Line 1: Job: the Friday status email, 6 clients, I review before sending.
  - Line 2: Never send. Drafts only.
  - Line 3: Dates and amounts come only from `this-week.md`. Reason: a wrong date gets forwarded.
  - Leave out: anything the agent can infer, such as client overviews or generic email advice.
- **`clients.md`**
  - Line 1: Last updated 2026-12-04.
  - Then one line per client: contact name, what they care about, any phrase they dislike (dated).
  - Leave out: invoice totals and delivery dates. They go stale, so they belong in the weekly input.
- **`voice.md`**
  - Three of your passed emails and one failed one, with a one-line reason each.
  - Rejection rules, dated. Start with: "Excited to share" is banned, clients hate it (2026-12-04).

I'd skip `handoff.md` for now. The job is one short session per week.

## 3. Skill: `friday-status-email`

- **Description:** "Use when I say 'Friday status email', 'client updates', or 'draft this week's emails for my clients'."
- **Steps and reasons:**
  1. Read `this-week.md`. Dates and totals come only from there, because the agent invented a delivery date once.
  2. Draft one email per client from `clients.md` and `voice.md`.
  3. Run the source check: each date and amount maps to a line in `this-week.md`. This catches the stale invoice total.
  4. Scan the first words for banned openers.
  5. Output the drafts, then "Missing facts". Stop there.
- **Dated mistakes:** 2026-12-04, invented delivery date. 2026-12-04, quoted last week's invoice total. 2026-12-04, two emails opened with "Excited to share".
- **Extra file:** the three loved emails sit next to the skill as examples.

Both fact errors are input problems more than prompt problems. Pasting the weekly facts in and forcing "TBC" for gaps probably does more than rewording the prompt. That is a hypothesis, so the test below covers it.

## 4. Test plan

| Item | Plan |
|---|---|
| Dev cases | Your 12 old emails, including the 4 failures. Used to debug only. |
| Held-out cases | The next 12 real emails: today (2026-12-04) and 2026-12-11. Run once, never tuned on. |
| Versions | A = old prompt. B = new prompt plus skill and memory. Same inputs for both. |
| Runs | 3 per case per version, so 72 drafts for the held-out set (my estimate). Record cost and seconds. |
| Checks | Yes/no only. 1) Every date appears in `this-week.md`. 2) Invoice total matches `this-week.md`. 3) Doesn't open with "Excited to share". 4) Missing facts are marked TBC. |
| Judge | `semscribe-judge` on a different model from the one that drafts. Checks 1 to 3 are mostly string matching, so grade those with a script or by eye. |
| Judge check | Grade 10 outputs yourself, write `case,human,judge`, run `judge_check.py`. Below 80% agreement or kappa 0.4, rewrite the rubric. |

**Keep/discard rule:** Keep B only if, comparing case by case, B-better to A-better is at least 6 to 0, 8 to 1, 10 to 2 or 12 to 3. Anything less is "no evidence", so keep the simpler version. A 7 to 1 result does not pass. Report every score as "k of n (range)", for example "10 of 12 (55 to 95%)". `score.py results.csv --baseline A --candidate B` applies this.

The held-out set has 12 cases, so one case is about 8 points. The test can't show small gains.

## 5. Next two weeks

1. **Today, 2026-12-04:** Create the three memory files and `this-week.md`. Save today's 6 inputs and your final fixed emails.
2. **Today:** Run A and B on today's inputs, 3 times each. Mark every draft pass or fail against the four checks. Send nothing automatically.
3. **2026-12-05:** Grade 10 outputs yourself and run `judge_check.py` on the judge's grades.
4. **2026-12-11:** Repeat with the next 6 inputs, same A and B, no prompt edits in between.
5. **2026-12-11:** Run `score.py` on all 12 fresh cases. Apply the rule above.
6. **2026-12-12:** If B passes, make it the default and note the date in the skill. If not, keep A and add only the cheap fixes (the weekly facts file and the "TBC" rule). Retest on the next 6.

Your current 15 minutes per email is your own number. Track minutes fixed per email during both weeks, so you can check whether the setup helps.

## 6. What this can't tell you

It measures only what your cases cover. A judge model is itself a source of error. 12 cases can't show small gains. None of this says the setup will save a set amount of time.

I can write the three memory files and the skill file into your project folder, or run `semscribe-reviewer` on this sheet. Tell me which you'd like.
