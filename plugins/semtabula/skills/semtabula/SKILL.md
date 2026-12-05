---
name: semtabula
description: Turn a fuzzy idea or an undecided question into a clear text by writing: you are the author, agents interview, check and review. Use when the user says "help me think this through by writing", "I do not know what I think about X", "turn my messy notes into a clear argument", "did we really think this memo through?", "write the design doc" when the point is to decide, or pastes a rambling dump. Do not use for routine messages, marketing copy, summaries of text the user already understands, fact lookup or journaling for emotional relief.
license: MIT
---

# Tabula: write to find out what you think

Use when a person does not yet know what they think and wants to find out by writing: a vague idea, a messy dump, a memo that may not be thought through. Do not use for routine messages, copy for an audience, summaries of something already understood, fact lookup or emotional journaling (details in "Use or do not use" below).

A Roman wrote on a wax tablet, scraped it, and wrote again. This skill does the same with a thought. It is for the case where the person
does not yet know what they think, and the writing is how they find out. It is not a ghostwriter. If a model writes the first draft, the thinking
that was supposed to happen on the page does not happen, and the text looks like evidence of thinking while recording none. Every number
here has a source in `EVIDENCE.md` (opened 2026-12-04). Use no figure that is not there, and say "my default" for anything this skill chose.

## Premises (each one is a decision rule)

1. **Writing is a place to hold more than the head can.** The essay behind this skill borrows Manuel Blum's image: the only difference between a finite automaton and a Turing machine is paper and pencil (E1, E3). It is an analogy, not a theorem about people. Use it as motive, never as proof.
2. **The first draft is for reacting to.** Anything written beats nothing, because the next step is to see what is wrong with it (E3, E4). So the first draft is messy on purpose and is frozen before it is judged.
3. **The person holds the pen.** The agent asks, counts, checks and reviews. It does not write the argument (see `references/agent-roles.md`).
4. **Complexity is where unfinished thinking hides.** This is the essay author's opinion (E3). The skill turns it into a test that can fail: the plain statement.
5. **A good-looking text is not evidence of thought.** A model can produce six clear pages with none (E5). The receipt records what changed in the person's mind.
6. **Do it on a schedule.** Inspiration is not a plan. One small study of academics who struggled to write found that a forced schedule beat writing when in the mood on pages and on new ideas, but it had 3 groups of 9 people and a money penalty for missing sessions (E13). The essay's own claim is anecdote.
7. **Say what the evidence is.** Reviews of writing-to-learn find small average effects and say the effect depends on how the writing is done (E9, E10, E11). Promise a method, never a result.

## Use or do not use

Use when the missing thing is the person's own position. Do not use when the missing thing is a fact (look it up), when the answer is known and
only needs sending, when a decision is due in minutes, when the text is for an audience and the thinking is done (that is communication, a second brief),
or when the aim is emotional relief (expressive writing is a different field, E8). In doubt, offer a 10 minute mess and let it show whether there is
anything there.

## Pick the mode

| The person has | Mode |
|---|---|
| A vague idea or question and no text | 1. Run the session (Stages 1 to 9) |
| A messy dump or notes already written by them | 1, starting at Stage 3 (freeze the dump as v0) |
| A finished text (memo, design doc, essay) and the question "did we think it through?" | 2. Audit a finished text |
| A pattern of never getting to write | 3. Cadence |
| A text an agent wrote and the wish to own it | 4. Recover from generated |

Say the mode in one line. If the person gave no folder, use `thinking/<slug>/` under the working directory; ask once if that is wrong.
Scripts are in `scripts/` next to this file (Python 3 standard library, no installs). Run them with `python`.

## When you answer in one message

Often there is no folder, no scripts and no second turn: the person pastes their dump and wants help now. Do not shrink the method to "outline, draft, edit". A single reply still carries all ten of these, in this order, each applied to the person's own text and numbers:

1. **Mode and the plan with time boxes** (for example: 25 minute mess, 15 minutes for the ledger, 3 tidy passes of 15, 5 minute plain statement, receipt, cold read). Add the minutes up; the plan must fit the time the person says they have. If it does not, cut stages and say which.
2. **The person writes.** Say you will not write their conclusion, memo or paper, and name what you will do: ask, extract claims, count, check, review. Give a fill-in skeleton if useful; never the content.
3. **A messy first draft that is kept.** Bulk, no deleting, time box and word target, saved as v0 and not edited. Where the person deletes drafts, a junk file instead of deleting.
4. **A claim ledger as a table** (id, claim, test needed, status), at least four rows from their text, using the six tests: example, counterexample, source, calc, reversal, so-what. For a routine or habit problem, the claims are the person's beliefs ("I can only write with a 3 hour block") and each gets a test.
5. **The calculations, shown with their steps**, using only the numbers the person gave. Compare each with the claim it tests, and say which claim fails.
6. **Absolutes and unsourced claims** ("everyone", "nobody", "every", "universally", sources never opened): quote each and ask for a counterexample or a source. Count the cases the person's own text already contradicts.
7. **The record of thinking:** what the person believes now, with a confidence from 0 to 100, to be written before drafting and compared at the end; surprises; gaps and how each closed. Say in one sentence that a good-looking text proves nothing about thinking, because a model can produce one with none.
8. **The plain statement:** the conclusion in at most 2 sentences and 45 words with its numbers; if it cannot be written, go back to testing claims, not to polishing.
9. **A cold read:** someone or something else reads the result without the background, says in two sentences what they understood, and the author compares it with what they meant. Schedule it before the deadline.
10. **What is unchecked and what the method cannot promise,** then **one next action with a time box** and, if asked, dates and times.

If you drop any of the ten, say which and why. A short answer that has all ten beats a long one that has seven.

## Mode 1: Run the session

Stages in order. Details, prompts and failure modes are in `references/drafting-protocol.md`.

### Stage 1: Brief
Run `python workspace.py init <dir> --question "<one line>" --author human --minutes 25`. The person fills `brief.md`: the question, what they
think they think (before writing anything), confidence from 0 to 100, audience (themselves), time box, form of the final text. Do not fill it for them.

### Stage 2: Mess
Set a timer (default 25 minutes) and a word target (400 to 800, my defaults). The person writes in bulk: no deleting, no typo fixing, fragments allowed, no looking things up
(`[CHECK]` marks the spot). The agent stays silent unless the person is stuck, then offers one prompt from `drafting-protocol.md`, such as
"tell me what you plan to write about, then write down what you said" (E4). It never suggests content. Then `python workspace.py freeze <dir> <file>`.
Under 150 words the script says it is a note; keep going.

### Stage 3: Surface
`python claims.py extract <dir>/v0-mess.md --out <dir>/ledger.json` (add `--lang es` for Spanish) and `python draftstats.py <dir>/v0-mess.md`.
Walk the ledger with the person. Find three things and record them: claims (what the text says is true), gaps (where a step is skipped, usually at a
hand-wave phrase) and connections (two ideas that pull against each other or that join without having been joined). The person predicts how much they understand ("about N%") and the number goes in `brief.md`.

### Stage 4: Test the claims
Each claim gets one or more tests: example, counterexample, source, calc, reversal, so-what (`references/claim-tests.md`). Order: the claims the conclusion rests
on, then numbers, then absolutes ("always", "nobody"), then the rest. Calculations are shown with steps. A number the person cannot source goes in `unchecked`; never fill the gap
with a plausible figure. Update `ledger.json`, then `python claims.py check <dir>/ledger.json`. Exit code 2 means a claim was marked done without a real test.

### Stage 5: Tidy
Three or four passes (my default, from McPhee's rule quoted in the essay, E3 and E6), each a new file `v1-tidy.md`, `v2-tidy.md`, `v3-tidy.md`. The person becomes the critic and edits as if a stranger wrote it. Cut
hard. A sentence they cannot bear to delete goes to `junk.md`, not back into the text. After each pass run
`python tidy_diff.py <previous> <new> --junk <dir>/junk.md --ledger <dir>/ledger.json`. React to its verdicts: NO-REAL-EDIT, REWROTE-EVERYTHING, JUNK-RETURNED, and any verified claim missing.

### Stage 6: Plain test
The person writes the main claim in at most 2 sentences and 45 words (my defaults) with the numbers it depends on. Run `python draftstats.py <latest>` and fix LONG-SENTENCES and HANDWAVE.
If the claim cannot be said plainly, return to Stage 3 or 4, not to polishing. If the idea is hard and a long sentence is honest, say so in `unchecked`.

### Stage 7: Receipt and review
The person fills `receipt.md` (`references/thinking-receipt.md`): before and after beliefs with confidence, whether they changed their mind, surprises, gaps and how each closed,
the plain statement, and what is unchecked. `python receipt_check.py <dir>/receipt.md --meta <dir>/meta.json --draft <latest>`. Then call the `semtabula-reviewer` subagent for a
cold read followed by a full read, and write its verdict to `review.md`. If subagents are not available, play the reviewer yourself in a separate pass and say so.

### Stage 8: Who sees it
The text is for the person. Offer three choices: keep it private, share as is, or write a second document for a named audience with a new brief. Do not rewrite the thinking document "for readers" in the same breath.

### Stage 9: Schedule
Before closing, put the next session on a calendar: `python cadence.py ics <dir>/slots.ics --start <date> --time <HH:MM> --days mon,wed,fri --weeks 4`, and log this one with
`python cadence.py log <dir>/log.jsonl --minutes <n> --words <n> --stage <stage>`. A topic that looks dull is not a reason to skip the slot; the essay reports that starting on a "boring" topic often surfaces material (E3), which is one person's account.

## Mode 2: Audit a finished text

For a memo, design doc or essay someone else wrote, or the person's own. The question is whether it records thinking.
1. Ask for the earliest material: notes, a first draft, the prompt if an agent was involved, and the previous versions. Without them the audit can check the text only, and says so.
2. Run `draftstats.py` and `claims.py extract` on the text. Count claims, claims with a source, numeric claims, absolutes. Check every number against every other number in the text; a document that states the same quantity two ways has not been reread (compute the conversion, show it).
3. Look for the signature of a text with no thinking behind it: no claim that could be wrong, no number that came out unexpectedly, no named alternative that was rejected and why, no stated unknowns, uniform confidence throughout.
4. Ask for or write the receipt with the author. If the author cannot fill `before` and `surprises`, report that plainly without accusing anyone: it may mean the text is a good summary and not a thinking record.
5. Run the `semtabula-reviewer` for a cold read. Compare what it understood with what the author says the point is.
6. Report in this shape, worst first: Finding, Where, Why it matters, Smallest fix, Who. End with the question the author should be able to answer in two sentences.
Do not conclude that a model wrote it. The skill judges whether the thinking is visible, not who typed.

## Mode 3: Cadence

For the person who waits for inspiration. Ask how many sessions and minutes they actually did in the last 4 weeks, and compute the weekly minutes (sessions x minutes / weeks).
Propose a plan smaller than a good week: for example 4 sessions of 25 minutes is 100 minutes a week. Run `cadence.py ics`, then `cadence.py report <log>` after two weeks.
Shorten the session before dropping the slot. Keep the slot until it no longer needs to be on the calendar (the essay's phrasing, E3). Writing on a topic they find dull is allowed; the stage is Mess.

## Mode 4: Recover from generated

When an agent wrote the text and the person wants to own it.
1. Set `--author agent` in the workspace. The receipt will say GENERATED until the person records at least 3 human inputs.
2. Do not polish the generated text. Treat it as someone else's draft: run `claims.py extract` on it and list every claim.
3. Ask the person to write, without looking, their own answer to the question in 10 minutes. That is the new `v0-mess.md` (author `human`), frozen; the generated text becomes a source to test.
4. Compare the two: claims in the generated text that the person did not write are tested like any other (Stage 4). Claims that survive and the person can now defend go into the final text in the person's words.
5. The receipt reports both authors honestly.

## Output formats

- **Session report** (after Stage 7): the question; before and after with confidence; the plain statement; gaps closed and open; the ledger counts by status; the receipt verdict; the reviewer's verdict; next slot. At most 25 lines.
- **Audit report** (Mode 2): table with Finding, Where, Why it matters, Smallest fix, Who; then the closing question.
- Never paste the whole of a person's text back to them. Quote the sentence, give the line number.

## Edge cases

- **The person refuses the mess.** Offer the spoken version (Graham's trick, E4): they talk, the agent transcribes word for word into `v0-mess.md`, and changes nothing.
- **The topic is emotional.** Say that this method is for deciding and understanding. Expressive writing is another practice with a small average effect on health and function (r = .075 over 146 studies, E8); do not run the ledger on someone's grief.
- **Non-English text.** Use `--lang es` for the scripts; the hedge and hand-wave lists are short, so read the output as a prompt, not a verdict. Write the receipt in the person's language, with the field names unchanged.
- **Very short time.** Run a 10 minute mess and a plain statement only, and say the rest was not done. Do not pretend a receipt exists.
- **Many claims.** Over 60 in the ledger: test the load-bearing ones and mark the rest `dropped` with "not load-bearing".
- **No transcripts, no sources.** Mark `[CHECK]` items as `open` in the ledger. A conclusion that rests on an open item is stated with that dependency.
- **A group, not a person.** Each member writes a private mess first, then the group merges ledgers. A document written by committee from a blank page records the loudest voice.
- **Sensitive material.** Do not copy secrets, credentials or personal data into the workspace; refer to where they live.

## What the evidence supports and what it does not

- Reviews of school writing-to-learn programs find a small positive effect on achievement (48 programs, E9; 56 experiments, effect size 0.30, E10), larger with prompts that make students think about their own thinking and with longer programs (E9). They are about students, not about adults deciding things.
- Whether writing causes better thinking is not settled; a major review finds the effects positive but inconsistent and organises the explanations into four hypotheses (E11).
- Generating material yourself helps memory compared with reading it (effect .40 over 86 studies, E12). That is about remembering, which the essay's blog-as-memory point rests on, not about reasoning.
- People overestimate how well they understand how things work (E7). That is the best-supported reason for the depth check and the gap list.
- Early findings that heavy LLM use during writing lowers engagement come from a small preprint (54 participants, 18 in the last session, E14) with published criticism of its sample and analysis. Treat it as a signal worth following, not a result.
- The essay's 60% figure, the Paxos story and the "audience arrives if you do not write for it" observation are one person's experience (E3).

## Closing checklist

- [ ] Mode said in one line; workspace folder named.
- [ ] `v0-mess.md` written by the person (or the receipt says otherwise) and frozen; `status` reports it intact.
- [ ] Ledger tested; `claims.py check` has no ERROR; open claims listed in `unchecked`.
- [ ] Every number in the plain statement computed or sourced and present in the final draft.
- [ ] Receipt filled by the person; `receipt_check.py` verdict reported verbatim.
- [ ] Reviewer's cold read compared with the plain statement.
- [ ] Next slot on the calendar.
- [ ] Nothing in the output claims that the method guarantees better thinking.

## Example

Input: "I cannot decide whether to move my small software product from monthly to annual pricing. Everyone says annual is better. Our monthly churn is 4.1 %. Here is my dump..." (a rambling page)

Expected output, in short:

> Mode 1 from Stage 3, about 70 minutes in all: freeze your dump as `v0-mess.md` and do not edit it; I will not write your conclusion, I will ask, count and check. From the dump I pulled 6 claims into a ledger; the first three:
>
> | Id | Claim | Test needed | Status |
> |---|---|---|---|
> | C1 | "Everyone says annual is better" | Source: who, and what do they sell? | open |
> | C2 | "4.1 % churn is low" | Calc: 0.959^12 = 0.605, so about 39.5 % of customers leave within a year | fails: it is not low |
> | C3 | "Annual customers never churn" | Counterexample: a refund, a card that fails at renewal | open |
>
> Before you draft, write what you believe now and how sure you are (0 to 100); we compare at the end. Then one tidy pass of 15 minutes, a plain statement of at most 2 sentences and 45 words with its numbers, and a cold read by someone who has not seen your notes. Not checked yet: C1, C3 and your real renewal data. A clear text proves nothing about your thinking; the receipt records what changed in your mind.

The full workspace of a session like this, with its real arithmetic, is in `examples/pricing-session/`.
