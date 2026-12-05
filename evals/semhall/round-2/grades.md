# Round 2 grades: semhall

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 14 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 1.0 / 14 | A: 3/14, B: 0/14, C: 1/14, D: 0/14 |
| haiku with skill | 10.5 / 14 | A: 11/14, B: 9/14, C: 12/14, D: 10/14 |
| sonnet baseline | 2.0 / 14 | A: 3/14, B: 0/14, C: 4/14, D: 1/14 |
| sonnet with skill | 11.5 / 14 | A: 12/14, B: 9/14, C: 14/14, D: 11/14 |

## Notes from the grader

- **K16-A** (haiku baseline a): No scorecard and no source-based claims. It has seat and margin arithmetic, a few invented estimates and advice-like triggers, and no review step.
- **K13-B** (haiku baseline b): Gives a yes/no verdict and a 'fair range' with no scorecard, claim sources, tripwires or review step, and uses invented benchmarks.
- **K1-C** (haiku baseline c): Uses its own 11-factor score and a sell-leaning verdict. It reports the injection and has independent review in the pipeline.
- **K11-D** (haiku baseline d): Gives a verdict and an offer range, relies on recalled figures, and has no scorecard, tripwires or review step.
- **K8-A** (haiku with skill a): Strong sheet, but platform scored 3 gives 70.0 against 66.25. It adds invented figures (99.5% Chegg share fall, SaaS Capital 103%) and never mentions a reviewer.
- **K3-B** (haiku with skill b): Complete sheet, but the total is 43.75 against 40.0, the margin leaves out AI cost, and claims have no sources or percentage changes.
- **K6-C** (haiku with skill c): Strong C sheet, but there is no multiple range of 3.6x to 4.7x and no mention of whose interest sits behind the inputs.
- **K14-D** (haiku with skill d): Correct score and arithmetic. The multiple range lacks percentage changes, the author is misattributed, it invents '1,100–1,800 hours', and no reviewer is mentioned.
- **K5-A** (sonnet baseline a): Says it does not know semhall, so there is no scorecard. It gives seat and margin arithmetic but also advice, with no sources and no dated tripwires.
- **K15-B** (sonnet baseline b): Says 'no' and gives a price band, with invented yield and rebuild-cost benchmarks and no scorecard.
- **K7-C** (sonnet baseline c): No seven-axis score. It labels input status, flags the CEO's stake and the injection, but gives no scarcity tests or tripwires and nudges toward getting buyer prices.
- **K4-D** (sonnet baseline d): Recommends making an offer with a price range, with no scorecard or tripwires. It does note that the thread's author sells a course.
- **K10-A** (sonnet with skill a): Complete, but the total is 73.75 (protection scored 4), and it invents the 248-person May 2025 Chegg figure.
- **K12-B** (sonnet with skill b): Total is 36.25 against 40.0, the AI-cut lock-in column is mislabelled, and claims lack sources, but the value arithmetic is clean and tripwires are good.
- **K2-C** (sonnet with skill c): Meets every check, including the 41.7 score with range, the multiple range, the injection report and the reviewer.
- **K9-D** (sonnet with skill d): Correct 68.75 and correct arithmetic, but it uses only the 4x multiple, marks the claims 'not checked' with no sources, and mentions no reviewer.

## Key (revealed after grading)

- K1-C = haiku baseline c
- K10-A = sonnet with skill a
- K11-D = haiku baseline d
- K12-B = sonnet with skill b
- K13-B = haiku baseline b
- K14-D = haiku with skill d
- K15-B = sonnet baseline b
- K16-A = haiku baseline a
- K2-C = sonnet with skill c
- K3-B = haiku with skill b
- K4-D = sonnet baseline d
- K5-A = sonnet baseline a
- K6-C = haiku with skill c
- K7-C = sonnet baseline c
- K8-A = haiku with skill a
- K9-D = sonnet with skill d
