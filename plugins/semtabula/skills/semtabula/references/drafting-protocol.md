# Drafting protocol, stage by stage

Every time box and count below is a working default of this skill ("my default"), not a research finding. Change them when
the person's situation asks for it, and say what you changed. The reasons come from the essay that inspired the skill
(Demirbas, 2026) and from Graham's "Writing, Briefly" (2005); see `EVIDENCE.md`.

## Stage 0: Triage (2 minutes, you decide)

Write when the thing to be settled is inside the person: a half-formed view, a decision, how a paper or design fits together,
a connection they suspect. Do not write when the missing piece is a fact (go and look it up), when the answer is already
known and only needs sending, when the decision is due in minutes, or when the goal is to process feelings (expressive writing has
a different aim and a small average effect, E8). If you doubt, run a 10 minute mess and let it show whether there is
anything inside.

## Stage 1: Brief (5 minutes, the person writes)

File `brief.md`. Four lines, in this order, written before any draft:
1. The question, in one line, ending in a question mark.
2. What I think I think, in one or two sentences. Unpolished.
3. Confidence now, from 0 to 100.
4. Audience: me. A second audience means a second document later (Stage 8).

Also fix the time box and the form of the final text (one page, a decision, a review). The confidence number is what makes
the later "I changed my mind" claim checkable.

## Stage 2: Mess (default 25 minutes, 400 to 800 words)

Goal: a zeroth draft you can react to. Rules for the person:
- Produce in bulk. No deleting, no fixing typos, fragments allowed, tangents allowed, no full sentences needed.
- Do not look anything up. Put `[CHECK]` where you would look something up and keep going.
- No critic, and above all not you. The idea is fragile at this stage.

Rules for the agent: it does not write, rephrase or "help" the draft. If the person is stuck it may use one prompt from
the list below, one at a time, and waits. Silence is allowed.

Prompts that move a stuck writer (use the one that fits, never a list):
- "Tell me what you plan to write about, then write down what you said." (Graham's trick, E4)
- "What would you say to a friend who has to decide tomorrow?"
- "What is the concrete case you keep thinking of?"
- "Where does it wobble when you say it out loud?"
- "Which word are you using that you could not define?"
- "What would you bet on, and at what odds?"

End the stage when the time is up or the person stops, not when the text feels good. Run `workspace.py freeze <dir> <file>`.
Under 150 words is a note, so keep going. The frozen file is `v0-mess.md`; it is read-only and hashed, and `status` reports
any later change. It stays because the receipt is checked against it.

## Stage 3: Surface (10 to 15 minutes)

Run `claims.py extract v0-mess.md --out ledger.json` (add `--lang es` for Spanish), then `draftstats.py v0-mess.md`.
Read the list with the person and add what the script missed. Three things to find:
- **Claims**: every sentence that says something is the case, will happen, causes something or should be done.
- **Gaps**: places where the draft skips a step. Hand-wave phrases ("somehow", "and then it just works", "obviously") are the usual place. Mark each in `receipt.md` under `gaps_found` as `open`.
- **Connections**: pairs of claims that pull against each other, or that were not linked and clearly are. These are the "bigger than the authors noticed" moments, and they are the reason to write.

Before testing, the person predicts: "I understand this about N%." Record the number in `brief.md`. At the end of the
session compare it with the count of gaps found. The essay's example of the effect is a reviewer who thought they
understood a paper and found they had understood maybe 60% of it once they wrote the review (E3); that is one person's
account, so treat your own prediction as a calibration exercise and not as a measurement.

## Stage 4: Test the claims (as long as it takes)

See `claim-tests.md`. Order: the claims the conclusion rests on, then numbers, then absolutes, then the rest. Update
`ledger.json` as you go. `claims.py check ledger.json` exits 2 if something is marked done without a real test.

## Stage 5: Tidy (3 or 4 passes of about 15 minutes)

Become the critic. Pretend someone else wrote it. Each pass writes a new file: `v1-tidy.md`, `v2-tidy.md`, `v3-tidy.md`.
- Cut ruthlessly. Take the same pleasure in deleting text that you take in deleting code.
- A sentence you cannot bear to lose goes into `junk.md`, never back into the text. Most of them will not return.
- Keep the order of ideas honest: the order the thinking happened is rarely the order a reader needs. Say it in the order of the argument.
- After each pass run `tidy_diff.py <previous> <new> --junk junk.md --ledger ledger.json`. Read the verdicts: NO-REAL-EDIT means the pass was a read, not an edit; REWROTE-EVERYTHING means check nothing true was lost; JUNK-RETURNED means say why or park it again; a missing verified claim must be restored or consciously dropped (set its status to `dropped` with the reason).
- The reason for several passes is that the pressure to be brilliant on the first pass goes away. The essay credits McPhee for the three-or-four-times rule (E6); the count here is the same, not a measured optimum.

## Stage 6: Plain test (5 minutes)

State the main claim in at most 2 sentences and 45 words, with the numbers it depends on. Then run
`draftstats.py <latest> --lang en` and fix `LONG-SENTENCES` and `HANDWAVE`. If the sentence cannot be written, the
thinking is not finished: go back to Stage 3 or 4, not to polishing. The essay's version of this is "if you can't say it
plainly, you probably haven't thought it through yet" (E3); it is the author's view, so use the test as a prompt for further
work and not as proof either way. Some ideas are hard and only a long sentence is honest; if so, say that in `unchecked`.

## Stage 7: Receipt and review

Fill `receipt.md` (`thinking-receipt.md`), run `receipt_check.py receipt.md --meta meta.json --draft <latest>`, then hand the
workspace to `semtabula-reviewer` for a cold read. Do not skip the receipt because the text looks good; that is the case
it exists for.

## Stage 8: Decide who sees it

The thinking document is for the person. If anyone else needs it, that is a new document with a new brief (its own audience,
its own form), written from this one, and it is a communication task, not a thinking task. The essay's rule is to write for yourself, as
the motive that survives when outside rewards are "far too delayed and too random to steer on"; whether an audience then appears is its author's
experience, not a result (E3).

## Stage 9: Schedule

Put the next session on the calendar before closing: `cadence.py ics slots.ics --start <date> --time <HH:MM> --days mon,wed,fri --weeks 4`.
Log each session with `cadence.py log`. See `SKILL.md`, "Schedule", for the review rule. Shorten the session before you
drop the slot.

## Failure modes seen in practice

| Failure | Sign | Fix |
|---|---|---|
| Editing during the mess | Word count flat after 10 minutes | Stop, restore the last full text, set a word target not a quality target |
| Polishing instead of thinking | Many passes, receipt shows no gap closed | Return to Stage 3 and test claims |
| Agent writes the argument | `v0_author: agent`, no `human_inputs` | Restart from a human mess; the agent asks, the person writes |
| Everything is a claim | Ledger of 80 items | Test the ones the conclusion rests on; park the rest as `dropped: not load-bearing` |
| Receipt written last, from memory | Before and after look suspiciously neat | Fill `before` at Stage 1 from `brief.md` |
