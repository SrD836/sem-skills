# Round 1 grades: semhall

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 14 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 2.3 / 14 | A: 3/14, B: 1/14, C: 3/14 |
| haiku with skill | 10.7 / 14 | A: 8/14, B: 11/14, C: 13/14 |
| sonnet baseline | 3.3 / 14 | A: 4/14, B: 2/14, C: 4/14 |
| sonnet with skill | 10.3 / 14 | A: 10/14, B: 10/14, C: 11/14 |

## Notes from the grader

- **K8-A** (haiku baseline a): Not semhall. The per-agent figure of $110 is wrong, there is no umbrella, claims are unverified without sources, and it says 5x is hard to defend.
- **K9-B** (haiku baseline b): No scorecard, and it gives a No verdict with a 1.5 to 2.5x price range. It has no claim sources, tripwires or review.
- **K12-C** (haiku baseline c): No seven-axis score, and it gives a keep/sell recommendation. It shows only the 4x value, with no tripwires, no scarce-asset tests and an invented 95% range.
- **K5-A** (haiku with skill a): Total 70 versus 66.25. Per-agent price is wrong ($500 and $280 instead of $220). Value is shown only at 5x, claims are all unchecked with no sources, and there is no review step.
- **K2-B** (haiku with skill b): Score 40, lock-in and seat axis correct. The stress case has no gross margin or AI cost, 'WordCraft' and '10-year low' are invented, and the reviewer is only mentioned as not yet run.
- **K7-C** (haiku with skill c): Correct 41.7 moderate, 5 of 7, range, margin and umbrella handling. It does not say whose stake sits behind the inputs.
- **K11-A** (sonnet baseline a): No semhall scorecard. It has seat and margin arithmetic, but no umbrella, vague claims without sources, no tripwire dates, a 5x doubt and no review.
- **K10-B** (sonnet baseline b): No scorecard and no umbrella. Its sources, tripwire thresholds and author-interest check are missing, and it gives a no-at-4.5x verdict with a 2x opening offer.
- **K6-C** (sonnet baseline c): No scorecard, and it shows no gross margin or multiple range. It declines the keep/sell question, flags the injection and describes a review pipeline.
- **K1-A** (sonnet with skill a): Total 70 versus the expected 66.25 because platform is scored 3. Claim 3 is rated partly, not unsupported. Some figures are invented (the 248 Chegg cut, SaaS Capital 103%, Zendesk $0.99), and the reviewer is only offered.
- **K3-B** (sonnet with skill b): Total 36.25 versus 40.0 because protection is scored 1. The Adobe claim cites invented details (1,152 commits, 1.6 of 5, PetaPixel). The reviewer is only offered.
- **K4-C** (sonnet with skill c): It wrongly leaves lock-in unmeasured (4 of 7, range 27.5 to 67.5, no band). Value is shown only at 4x with no multiple range. Everything else is solid.

## Key (revealed after grading)

- K1-A = sonnet with skill a
- K10-B = sonnet baseline b
- K11-A = sonnet baseline a
- K12-C = haiku baseline c
- K2-B = haiku with skill b
- K3-B = sonnet with skill b
- K4-C = sonnet with skill c
- K5-A = haiku with skill a
- K6-C = sonnet baseline c
- K7-C = haiku with skill c
- K8-A = haiku baseline a
- K9-B = haiku baseline b
