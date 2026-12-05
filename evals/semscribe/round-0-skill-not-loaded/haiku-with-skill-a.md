**Short answer: don't adopt the change yet.** The evidence doesn't support it.

**Why 10/12 isn't enough**

- **You tuned on the test set.** The rewrite targeted the same 4 failures you then scored it on. It has never seen a new case.
- **One run is noise.** An 8/12 vs 10/12 gap on single runs is within normal variation. LLM outputs change between runs, and the same prompt can swing a couple of cases either way.
- **Judgment grading.** If you judged the 12 outputs by reading them, your reading of "passed" may have shifted after you knew which prompt produced them.

Keep the new prompt as a candidate. Adopt it only if it wins on held-out cases.

**Note on tooling:** the `semscribe` skill failed to load on three attempts, so I couldn't run its own setup flow. I drafted the setup by hand from the same pattern (brief, memory, skill, eval). Also, my writes were denied, so the files aren't on disk. Below is the full content so you can paste it or approve the writes and I'll create them.

**1. `brief.md`: the job and the decision rule**

```markdown
# Brief: Friday status email (6 clients)

## Job
Once a week, draft one status email per client (6 total). You review and send.

## Inputs the drafter may use (only these)
- This week's notes for the client (pasted each run)
- Stable client facts in memory.md
Anything else must not appear in the email.

## Hard rules (a draft fails if any is broken)
1. Never state a delivery date unless it appears verbatim in this week's inputs.
2. Never quote an invoice total or amount unless it's in this week's inputs. Never reuse last week's figures.
3. Never open with "Excited to share", "Excited to", "Thrilled to", or "Happy to share".
4. Use only client names and facts from memory or inputs.
5. If a required fact is missing, write [MISSING: ...]. Don't guess.

## Style
Plain, direct, short. First sentence states the status. Sign off with the name in memory.md.

## Decision rule
- Test on held-out cases (not used to write the change).
- Run each prompt 3 times per case.
- Adopt a change only if ALL are true:
  1. Held-out pass rate beats the current version by at least 3 of 12 cases.
  2. No previously passing case fails in more than 1 of 3 runs.
  3. Hard rules 1-3 pass in every run (checked by code).
- Otherwise keep the current version and log the result in evals/log.md.
```

**2. `memory.md`: stable facts only**

```markdown
# Memory: stable facts only
Only facts that stay true across weeks. Weekly numbers, dates, and status go in inputs, never here.

## Sender
- Sign-off name: [your name]
- Company: [your company]

## Clients
| Client | Contact first name | Tone notes | Dislikes |
|---|---|---|---|
| Client 1 | [name] | [e.g. formal] | "Excited to share" |
(...one row per client, 6 total)
```

**3. `skill.md`: the drafting procedure**

```markdown
# Skill: draft a Friday status email
Read brief.md and memory.md first.

1. List every fact you plan to use, each with its source line from this week's inputs.
2. Drop any fact you can't trace to the inputs. No dates, totals, or promises from memory.
3. For each required item the inputs don't cover, write [MISSING: item].
4. Write the email:
   - Subject: client name + "Status, week of [date from inputs]"
   - First sentence states the status. No preamble.
   - 3-6 short sentences or a short list.
   - Sign off with the name from memory.md.
5. Self-check: scan for banned openers and for any number or date not in step 1's list. Fix and re-check.
6. Output the email, then a SOURCES block listing the facts used.
```

**4. `evals.md`: how you test**

- **Split your 12 cases:** 6 for tuning, 6 held-out. Put 2 of the old failures in each set. Add every new real week to held-out.
- **Case format:** INPUTS (this week's notes), MEMORY (relevant part), EXPECT (facts that must appear, and facts that must not, e.g. "delivery date not in inputs, must show MISSING").
- **Code checks, run on every output (hard fails):**
  1. No banned openers (case-insensitive).
  2. Every date in the output appears in INPUTS.
  3. Every number or amount appears in INPUTS.
  4. Any absent required item shows `[MISSING:`.
- **Judge checks (yes/no, by a different model than the writer):** first sentence states status; length is 3-6 sentences or a short list; sign-off matches memory; tone fits client notes. Pass = all yes.
- **Run:** each held-out case 3 times per version. A case passes if most of its runs pass. Log date, version, tuning and held-out rates, regressions, and decision in `evals/log.md`.

**How to decide next time:** change one thing at a time, run the held-out procedure, and apply the rule in `brief.md`. If a change fails the rule, revert it and log why.

Want me to write these files once you approve the write permissions? The first step for you is to build the held-out set from the 6 cases you didn't use for tuning.
