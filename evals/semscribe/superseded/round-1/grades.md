# Round 1 grades: semscribe

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 14 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 6.0 / 14 | A: 8/14, B: 6/14, C: 4/14 |
| haiku with skill | 8.7 / 14 | A: 14/14, B: 5/14, C: 7/14 |
| sonnet baseline | 7.7 / 14 | A: 9/14, B: 7/14, C: 7/14 |
| sonnet with skill | 10.0 / 14 | A: 13/14, B: 5/14, C: 12/14 |

## Notes from the grader

- **K6-A** (haiku baseline a): Concrete files and checker script, holdout, but no k-of-n ranges, no numeric keep rule and no judge.
- **K12-B** (haiku baseline b): Corrects 20 points, per-case flips, hand-label judge check, holdout, but no keep rule, brief, or dated plan.
- **K7-C** (haiku baseline c): Simple chat routine, rejects 99.9%, but no five-field brief, no counts rule, no held-out, no delete test.
- **K9-A** (haiku with skill a): Covers ranges, 6-0 rule, 25 points per held-out case, different-model judge checked on 10, dated 7-step plan, cost log.
- **K8-B** (haiku with skill b): Fixes 20-point error, same-model judge, held-out, ratchet; but no real brief/memory/numeric keep rule, no case-by-case, no dated plan, and says 'noise' without hedging promises okay.
- **K3-C** (haiku with skill c): Brief with goal-like details and a log, 5 yes/no questions, draft-only, but no ranges, no judge, and no loop point.
- **K2-A** (sonnet baseline a): Gives noise point, small files, yes/no checks, holdout, minutes fix time, but numeric rule is only fails counts and no judge or case-by-case.
- **K1-B** (sonnet baseline b): Corrects 20 points, explains ratchet, checks judge vs ~20 labels, held-out, but no numeric keep rule, no brief, no dated plan.
- **K10-C** (sonnet baseline c): Chat-only doc memory, yes/no checklist from corrections, simple plan, but no brief fields, counts, or cost/delete test.
- **K4-A** (sonnet with skill a): Gives ranges, 6-0/8-1 rule, case-by-case, different-model judge, yes/no checks, minutes log, but no held-out size and the 'best possible 4 improved' argument is sound; plan is the next 4 Fridays.
- **K5-B** (sonnet with skill b): Catches 20 points and the ratchet but says '+29% relative' and 'one case is 5 points'; no keep rule or brief or plan.
- **K11-C** (sonnet with skill c): Thorough brief, memory, checks and rule for later, but no case-by-case comparison scoring needed in C and the plan has 7 rows with a late 10-week test; cost/time and delete test absent.

## Key (revealed after grading)

- K1-B = sonnet baseline b
- K10-C = sonnet baseline c
- K11-C = sonnet with skill c
- K12-B = haiku baseline b
- K2-A = sonnet baseline a
- K3-C = haiku with skill c
- K4-A = sonnet with skill a
- K5-B = sonnet with skill b
- K6-A = haiku baseline a
- K7-C = haiku baseline c
- K8-B = haiku with skill b
- K9-A = haiku with skill a
