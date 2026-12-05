## Verdict: don't adopt the new prompt yet

Keep the old prompt in use until the new one passes a fair test. Your result doesn't meet the rule, for four reasons:

1. **The 12 cases were used to write the fix.** Scoring the tuned prompt on the cases that produced the fix measures how well it fits those cases, not how well it works on new ones.
2. **The ranges overlap almost completely.** 8 of 12 is 39 to 86%. 10 of 12 is 55 to 95%. One run each doesn't separate them.
3. **The rule can't be met with these totals.** The keep rule needs a case-by-case count of at least 6 to 0, 8 to 1, 10 to 2 or 12 to 3. Every passing split has a net gain of at least 7 cases. A net gain of 2 (8 to 10) can't pass, whatever the split is.
4. **You don't have the per-case table.** Totals alone can't apply the rule.

Your 15 minutes per email is a real cost, so this isn't a reason to ignore the problem. The four failure types can be checked on every draft today, whichever prompt you use (see check C1 to C3 below).

## The job

Friday status email to six clients, drafted by Claude and sent by you.

**Parked:** every other email and any other recurring task.

## 1. The brief (five fields)

- **Goal:** a Friday status email for one client that you can send with only light edits. Right now it takes you about 15 minutes to fix.
- **Read first:** this week's source notes and invoice data for that client, the client's entry in `clients.md`, and the voice notes.
- **Finished looks like:** subject line, then a body of at most [your word limit] words, one line per item, each item traceable to this week's notes. Any date or money figure comes only from this week's source data.
- **Avoid:** openings such as "Excited to share", any delivery date not in this week's notes, any invoice total not from this week's data.
- **Self-check:** list every date and figure with the line of source it came from. Anything without a source is marked `[NEEDS CONFIRMATION]`, not filled in.
- **Before starting:** ask up to five questions if anything is missing.

Add one line asking the agent what it would change if the email were its own, and what it thinks is missing.

## 2. The memory folder (three files, about one page each)

- **`AGENTS.md`** (or `CLAUDE.md` if that is the tool you use): the rules for this email, with the reason beside each non-obvious one. For example: "Never open with hype phrases. Clients dislike them." Date each rule. Leave out anything the agent can read from the notes themselves.
- **`clients.md`**: one entry per client: what they care about, the current project state with an "as of" date, and what must never be stated without a source.
- **`voice.md`**: three to five real sentences from emails you sent and were happy with, each dated.

Run `audit_memory.py` on the folder and fix each FAIL before you rely on it.

## 3. The skill: `friday-client-status`

- **Description:** include the phrases you actually use when asking for it, such as "Friday status email" or "weekly client update". The agent picks the skill from this line.
- **Steps, with reasons:** read this week's notes first; draft; run the self-check; flag unsourced items. Each step gets its reason, for example "never estimate a date, because the client forwards this email".
- **Corrections log:** the four failures from your review, dated, as the first entries.
- **Finish line:** the draft is ready for you to read, with any `[NEEDS CONFIRMATION]` items listed at the top.

## 4. The test

**Checks (yes or no, each from a failure you saw):**

- **C1, no invented dates:** every date in the draft appears in this week's notes. Check by script or by matching text, not by a judge.
- **C2, no old totals:** every money figure matches this week's invoice data. Check by script.
- **C3, no hype opening:** the first sentence contains none of your banned phrases. Check by string match.
- **C4, every item is accurate to the notes:** graded by a judge, or by you.

C1 to C3 are mechanical, so they don't need a judge. Use the judge only for C4.

**Judge:** the `semscribe-judge` agent, on a different model from the one that drafted. If Claude Haiku 5.5 drafts, use Sonnet 5.5 or Opus 5.5 to judge. Grade 10 drafts yourself, record `case,human,judge` and run `judge_check.py`. If agreement is below 80% or kappa is below 0.4, rewrite C4 and grade again.

**Cases:**

- **Tuning set:** the 12 old cases. You have already used them, so they can't be the final test.
- **Held-out set:** fresh cases you haven't seen while tuning. The fastest honest source is the next six Fridays. Each Friday, generate a draft with both the old and new prompt from the same source data, score both with C1 to C4, send the one that passes, and log both. Six Fridays across six clients is 36 paired cases. Skip any Friday a holiday breaks, and record the gap.

**Runs:** each case run three times, logging pass or fail per run.

## 5. Decision rule

- Build a per-case table: for each case, old pass or fail and new pass or fail. Run `score.py` on it.
- Report every score as "k of n (range)".
- Keep the new prompt only if the held-out cases give at least 6 to 0, 8 to 1, 10 to 2 or 12 to 3 in its favour.
- Otherwise keep the old prompt, or whichever version is simpler, and say there was no evidence.
- Report held-out results separately from tuning results. If held-out is clearly worse than tuning, the prompt may have learned the old examples.

## 6. Dated plan

1. **Fri 4 Dec (today):** keep the old prompt. Start a log of every draft with C1 to C3 results.
2. **Mon 7 Dec:** write the per-case table for the 12 old cases (old and new pass or fail for each). Run `score.py` on it so the current result is recorded properly.
3. **Wed 9 Dec:** write the three memory files and the skill. Run `audit_memory.py`.
4. **Fri 11 Dec:** first paired run: old and new prompts on the same source data. Score both, send the better one, log both.
5. **Fridays 18 Dec to 15 Jan:** keep going, skipping any holiday Friday and recording it.
6. **After about six weeks (around 15 Jan):** run the decision rule on the held-out pairs. Keep or discard the new prompt, and only then roll out any change to the skill.

## What this can't tell you

- It measures only what your cases cover. Clients or situations you haven't seen can still break the email.
- The judge model is itself a source of error, which is why C1 to C3 are mechanical.
- Six held-out cases can't show small gains. The six-Friday plan is slow for that reason.
- Nothing here shows the email will become better than what you'd write yourself.

I haven't created any files yet. I can write the three memory files, the skill and the score table template into your working folder once you confirm the word limit, the banned phrases list and the drafting model. I can also send the setup sheet to `semscribe-reviewer` for a second read.
