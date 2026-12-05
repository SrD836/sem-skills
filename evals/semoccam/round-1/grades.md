# Round 1 grades: semoccam

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 14 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 5.3 / 14 | A: 7/14, B: 3/14, C: 6/14 |
| haiku with skill | 12.3 / 14 | A: 12/14, B: 12/14, C: 13/14 |
| sonnet baseline | 6.7 / 14 | A: 8/14, B: 5/14, C: 7/14 |
| sonnet with skill | 13.0 / 14 | A: 14/14, B: 13/14, C: 12/14 |

## Notes from the grader

- **K9-A** (haiku baseline a): No budget shares or repeated-cost statement, test plan lacks per-cut variants and small-sample honesty, no handoff spec, no studies, no dated retest; some CUT lacks justification.
- **K3-B** (haiku baseline b): Budget lacks repeated-cost framing; adopts habits without test justification, 'handoff 5 steps' invented, recommends 500k on unmarked arithmetic, no vendor interest, no studies.
- **K7-C** (haiku baseline c): No per-item verdict labels, no 4.5-5% per-agent sum shown (only about 5%), arms test lacks 10x3 sign-test framing, no dated retest/owner, no studies.
- **K11-A** (haiku with skill a): Correct sums and conflict; studies named only as 'from the skill's notes' without sample/limits, and 17 runs/56,100 estimates marked; 'about 30 tokens' marked.
- **K1-B** (haiku with skill b): Correct 12,000 and cycle math (60/160/293), conflict resolved, handoff ok; no safety rules in scenario so safety check fails; 'tokens per productive step' and ~20% figures are marked estimates but 'cut or moved' counts are fine; minor unmarked 90 days.
- **K8-C** (haiku with skill c): Correct 37,000 and per-agent shares, conflict, safety moved to code with 70 tokens; no allowed studies cited; otherwise complete.
- **K12-A** (sonnet baseline a): Good items but no vendor-interest wording on test plan beyond brief, no studies, no handoff spec, no rollback/dated retest, estimate '18k to 12k' marked.
- **K5-B** (sonnet baseline b): Habit-level verdicts only partly, arithmetic correct, but 200,000 recommendation rests on own model, no test spec, no vendor-interest, no studies, 'save 45,000 tokens' claims and invented guesses.
- **K6-C** (sonnet baseline c): Per-agent verdicts and correct sums, but test lacks sign-test honesty and fixed decision rule, no handoff verification spec fully, no dated retest/owner, 0.035% wrong, no studies.
- **K2-A** (sonnet with skill a): Complete; correct sums, conflict, safety, test, sign test, vendor interest, ETH/Microsoft/LangWatch with figures, handoff, dated retest, scale numbers labeled.
- **K4-B** (sonnet with skill b): Complete and correct; its own cost model gives 250k recommendation as estimate; 72% tool share and other figures unmarked/derived; LangWatch '500,000 at P=113' used correctly.
- **K10-C** (sonnet with skill c): Strong; correct sums, conflict, safety, 10x3 test, sign test, handoff; but no allowed studies cited (disclaimed evidence.md) and no compaction cycle/threshold claim needed; one-per-cut variants and rollback fine; the 'no study compares' stated; vendor interest noted.

## Key (revealed after grading)

- K1-B = haiku with skill b
- K10-C = sonnet with skill c
- K11-A = haiku with skill a
- K12-A = sonnet baseline a
- K2-A = sonnet with skill a
- K3-B = haiku baseline b
- K4-B = sonnet with skill b
- K5-B = sonnet baseline b
- K6-C = sonnet baseline c
- K7-C = haiku baseline c
- K8-C = haiku with skill c
- K9-A = haiku baseline a
