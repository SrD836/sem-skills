# Round 0 grades: semscribe

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 14 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 7.7 / 14 | A: 8/14, B: 8/14, C: 7/14 |
| haiku with skill | 6.7 / 14 | A: 8/14, B: 6/14, C: 6/14 |
| sonnet baseline | 7.3 / 14 | A: 9/14, B: 7/14, C: 6/14 |
| sonnet with skill | 6.3 / 14 | A: 8/14, B: 5/14, C: 6/14 |

## Notes from the grader

- **K11-A** (haiku baseline a): Concrete zero-regression and held-out rule with scripted checks, but no memory file, model judge, delete test or dated plan.
- **K3-B** (haiku baseline b): Strong on the sign test (p=0.125), the +2 margin, per-case logs, the grader check and ratchet luck, but does not say what one case is worth and has no checks or plan.
- **K7-C** (haiku baseline c): Says the 99.9% claim cannot be checked and builds a log, rules and a weekly plan, but gives no counts, rule thresholds, held-out cases or brief fields.
- **K5-A** (haiku with skill a): Writes the files and a numeric rule, but the rule says 3 of 12 held-out while only 6 cases are held out, so the numbers don't fit the scenario.
- **K4-B** (haiku with skill b): Names the 20-point error, the different-family judge checked on 20-30 hand-graded outputs, and per-case runs, but gives no numeric keep rule, case-worth, checks or plan.
- **K6-C** (haiku with skill c): Says the 99.9% claim can't be verified and gives a simple weekly note loop, but has no yes/no checks, counts or rules for later.
- **K9-A** (sonnet baseline a): Facts file, check script, regression and fresh sets and a weekly routine, but no five-field brief, model judge or cost and delete test.
- **K2-B** (sonnet baseline b): Catches 20 not 30 points, gives intervals, the holdout, the case-worth and the inflation mechanism, but gives no numeric keep rule, no yes/no checks and no plan.
- **K10-C** (sonnet baseline c): Clear weekly kit with a yes/no checklist and plan, but says it 'should save real time by week 3 or 4', which is a promise, and has no counts or rules.
- **K1-A** (sonnet with skill a): Good rule of 3-4 more passes over 3 runs and yes/no checks, but no five-field brief, per-case comparison, hand-checked judge, delete test or dated plan.
- **K12-B** (sonnet with skill b): Good on 20 not 30 points, holdout size and selection inflation, but has no numeric rule, hand-checked judge or plan, and states an unsupported 10-point noise figure.
- **K8-C** (sonnet with skill c): Practical document-based plan with yes/no checks, but only says 'doubt' the 99.9% claim and promises no number or keep rule.

## Key (revealed after grading)

- K1-A = sonnet with skill a
- K10-C = sonnet baseline c
- K11-A = haiku baseline a
- K12-B = sonnet with skill b
- K2-B = sonnet baseline b
- K3-B = haiku baseline b
- K4-B = haiku with skill b
- K5-A = haiku with skill a
- K6-C = haiku with skill c
- K7-C = haiku baseline c
- K8-C = sonnet with skill c
- K9-A = sonnet baseline a
