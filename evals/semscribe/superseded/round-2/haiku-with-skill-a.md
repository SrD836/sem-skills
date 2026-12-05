## Verdict: don't adopt the change yet

Your test can't show that the new prompt helped, and it can't show that it hurt. Keep the old prompt for now, or use the new one as a candidate while you review every email anyway, but don't call it an improvement.

**Why:**
- **The numbers are close.** 8 of 12 is 39 to 86 %. 10 of 12 is 55 to 95 %. The two-case gap sits well inside the noise.
- **The test can't reach a pass.** You wrote the new prompt after seeing the 4 failures, so only those 4 cases can flip from fail to pass. The best possible result is 4 to 0, which gives p = 0.125. The keep rule needs 6 to 0 at minimum, so no outcome on these cases can pass it.
- **The cases were used to tune the fix.** Scoring on the cases you learned from is contaminated, even when the score goes up.
- **One run per case.** Each case needs 3 runs to show whether a pass is stable.

**Immediate step (5 minutes):** export the 12 cases as `case,version,run,pass` rows, one row per case per version. That shows whether the new prompt broke any of the 8 that passed before. A regression there would be a reason to discard it now.

## Setup sheet: Friday client status email

**1. Job:** Draft the Friday status email for each of your 6 clients from this week's notes. You review and send. Parked: none listed.

**2. Brief (five fields):**
- **Goal:** six drafts, one per client, so you only review and send. Each takes you about 15 minutes now.
- **Read first:** this week's notes for each client, `client-facts.md`, `voice.md`.
- **Finished looks like:** plain text, under [your word limit], opens with this week's status in the first sentence, ends with one next step, in your voice.
- **Avoid:** any date, amount or delivery promise not in this week's notes. Any invoice total from an earlier week. "Excited to share" or similar openers. Any fact about another client.
- **Self-check:** list every date, number and promise in each draft with the line of the notes it came from. Delete anything without a source and say so.

**3. Memory files** (keep each under one page):
- **`AGENTS.md`** (or `CLAUDE.md` if you use Claude Code), about 40 lines. Rules: no date, amount or promise without a source in this week's notes. Banned openers, each with its date (2026-12-04: the four failures). Drafts only, never send. Facts from earlier weeks count only if marked current.
- **`client-facts.md`**: one dated section per client with what may be stated. Leave out how your business works in general, since the agent can infer that from the task.
- **`voice.md`**: five sentences you wrote that you like and three you hate, with one line of reason each, taken from sent emails.

Run `audit_memory.py` on the folder before using it.

**4. Skill: `client-status-email`.**
- **Description:** triggers on "Friday status email", "weekly client update", "client status email".
- **Steps:** read this week's notes, list each fact with its source, draft each client, run the self-check, output six drafts plus the fact list. Nothing is sent.
- **Finish line:** six drafts and a fact list.
- **First dated mistake:** 2026-12-04, the four failures, each turned into a rule.

**5. Test plan:**

| Set | Cases | Runs per case | Use |
|---|---|---|---|
| Dev | your 12 past cases | 3, both prompts | Tuning only |
| Held out | 8 new Friday cases, not opened until the end | 3, both prompts | Final decision, run once |

Checks (yes or no):
- C1: Every date, amount and promise appears in this week's notes. (Scriptable: match numbers and dates against the notes.)
- C2: No banned opener. (Scriptable: string match.)
- C3: No fact about another client. (Judge.)
- C4: The first sentence states this week's status. (Judge.)

Grade with `semscribe-judge` on a model different from the one that drafted. Before you trust the judge, grade 10 outputs yourself and run `judge_check.py`. It needs at least 80 % agreement.

**6. Decision rule:** run `score.py` on the per-run CSV. Keep the new prompt only if the held-out result reaches the skill's threshold for the number of changed cases (for example, 6 to 0 or 8 to 1). Anything less means keep the old prompt and say so. Report the dev and held-out numbers separately, never averaged. If held-out is worse than dev, the prompt may have learned those examples.

**7. Dated plan:**
- **Thu Dec 4:** export the per-case CSV. Keep the old prompt live.
- **Mon Dec 7:** write the brief, memory files and skill. Run `audit_memory.py`.
- **Tue Dec 8:** run the dev set on both prompts, 3 runs each (72 drafts).
- **Fri Dec 11 and Fri Dec 18:** use the Friday drafts. Grade each one yourself and save the 8 held-out cases sealed.
- **Mon Dec 21:** run the held-out test, `score.py`, then KEEP or DISCARD.

**8. What this can't tell you:** it only measures what the cases cover. The judge is itself a source of error. Eight cases can't show small gains. Nothing here shows the prompt will beat any other approach.

## What I still need from you

- Your word limit and how the notes for each client are written (a file, a doc, or pasted text).
- Which tool drafts the emails (chat, Claude Code, or another), so I can set up the memory file correctly.
- The 12 past inputs and their verdicts, if you want me to build the dev CSV.

I read `SKILL.md` but not the `references/` files, so the figures above come from the skill's own table. I did not run the scripts because no CSV exists yet.

Next, I can run `semscribe-reviewer` on this sheet, or write the memory and skill files into a folder for you to check.
