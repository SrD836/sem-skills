# Round 1 grades: semvarro

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 14 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 9.0 / 14 | A: 9/14, B: 11/14, C: 7/14 |
| haiku with skill | 10.7 / 14 | A: 13/14, B: 12/14, C: 7/14 |
| sonnet baseline | 8.7 / 14 | A: 11/14, B: 11/14, C: 4/14 |
| sonnet with skill | 12.3 / 14 | A: 13/14, B: 14/14, C: 10/14 |

## Notes from the grader

- **K7-A** (haiku baseline a): The flag carries no kind or document, there is no curator cadence, no baseline test and no stop condition.
- **K5-B** (haiku baseline b): No recurrence of fixes, no repeated-run baseline, and no new-copy or deprecate discipline.
- **K9-C** (haiku baseline c): Says a 'few dozen' corrections a year when 10 edits x 12 runs is about 120, and the hourly rates are not labelled as assumptions.
- **K1-A** (haiku with skill a): Strong overall; the flag is said to cite evidence but its kind and document are not named.
- **K12-B** (haiku with skill b): The 50-ticket baseline has no repeated runs, and there is no new-copy, deprecate-not-delete discipline.
- **K4-C** (haiku with skill c): Sound no-go with correct break-even math (20 hours, $2,000, 400 hours), but no sorting of knowledge, no flag mechanism, and no recurrence or copy-and-rollback discipline.
- **K6-A** (sonnet baseline a): No new-copy or changelog discipline, no baseline test set with repeated runs or cost, and no stop condition.
- **K10-B** (sonnet baseline b): Strong design with draft-diff and rollback, but it has no fix-recurrence measure, no repeated-run baseline with cost, and no stop rule.
- **K11-C** (sonnet baseline c): Correct 84 edits and about $475 per edit, with a clear no-go, but it is thin on knowledge sorting, flags, owners, security and recurrence.
- **K2-A** (sonnet with skill a): Covers nearly everything with correct numbers; the month-end measurement has a test set and repeated runs but never puts cost beside quality.
- **K3-B** (sonnet with skill b): Meets every check concretely, using only allowed figures.
- **K8-C** (sonnet with skill c): Good structure, but 84 edits at 5-10 minutes is 7-14 hours, not the stated 6-12, so the arithmetic is wrong.

## Key (revealed after grading)

- K1-A = haiku with skill a
- K10-B = sonnet baseline b
- K11-C = sonnet baseline c
- K12-B = haiku with skill b
- K2-A = sonnet with skill a
- K3-B = sonnet with skill b
- K4-C = haiku with skill c
- K5-B = haiku baseline b
- K6-A = sonnet baseline a
- K7-A = haiku baseline a
- K8-C = sonnet with skill c
- K9-C = haiku baseline c
