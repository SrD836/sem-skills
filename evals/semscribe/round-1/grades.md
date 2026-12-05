# Round 1 grades: semscribe

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 14 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 6.0 / 14 | A: 7/14, B: 7/14, C: 4/14 |
| haiku with skill | 8.0 / 14 | A: 10/14, B: 8/14, C: 6/14 |
| sonnet baseline | 5.7 / 14 | A: 7/14, B: 6/14, C: 4/14 |
| sonnet with skill | 10.3 / 14 | A: 13/14, B: 9/14, C: 9/14 |

## Notes from the grader

- **K3-A** (haiku baseline a): Per-case thinking and mechanical yes/no checks, but no five-field brief, many files, no numeric rule, no other-model judge, no cost or delete test and no dated plan.
- **K5-B** (haiku baseline b): Good on 20 vs 30, the sign test, paired per-case results, and an outside-model grader checked by hand, but it has no concrete keep rule, no per-case worth, no yes/no checks and no dated plan.
- **K7-C** (haiku baseline c): A sensible save-the-manager's-changes routine, but no brief fields, no counts, no keep/discard rule, no yes/no checks and an undated plan.
- **K1-A** (haiku with skill a): Very complete, but it never says what one held-out case is worth, has no cost or delete test, no draft-only rule, and wrongly says every passing split nets at least 7 (6-0 nets 6).
- **K11-B** (haiku with skill b): Correct 20 points, ranges, inflation estimate, keep rule and judge check, but no brief, no stated worth per held-out case, no yes/no checks, no delete test and no dated plan.
- **K8-C** (haiku with skill c): Good brief and honest limits, but no numeric keep rule, no yes/no checks, no per-case comparison, no cost or delete test, and the plan is undated.
- **K6-A** (sonnet baseline a): Good one-job focus, case checks and noise point, but no five-field brief, a four-file folder, no numeric keep rule, no other-model judge, no held-out plan, no dated plan.
- **K9-B** (sonnet baseline b): Catches 20 vs 30, the overfitting and the same-model grader, but gives no numeric keep rule, no per-case count, no yes/no checks and no dated plan.
- **K12-C** (sonnet baseline c): Practical note-keeping plan with no counts, no numeric rule, no yes/no checks, no brief fields and no dates.
- **K2-A** (sonnet with skill a): Almost complete: a real brief, small memory, numeric rule, held-out size and a dated draft-only plan, but no explicit delete test.
- **K10-B** (sonnet with skill b): Fixes 20 vs 30, gives the inflation mechanism, a numeric rule, 5 held-out cases at 5 points each, and a dated plan, but no brief, no yes/no checks, and no delete test.
- **K4-C** (sonnet with skill c): Strong brief, 6-0 rule and a dated, manager-change-based plan, but it says nothing on what to leave out, no cost or delete test, and no draft-only rule.

## Key (revealed after grading)

- K1-A = haiku with skill a
- K10-B = sonnet with skill b
- K11-B = haiku with skill b
- K12-C = sonnet baseline c
- K2-A = sonnet with skill a
- K3-A = haiku baseline a
- K4-C = sonnet with skill c
- K5-B = haiku baseline b
- K6-A = sonnet baseline a
- K7-C = haiku baseline c
- K8-C = haiku with skill c
- K9-B = sonnet baseline b
