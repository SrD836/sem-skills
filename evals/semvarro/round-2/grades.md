# Round 2 grades: semvarro

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 14 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 8.0 / 14 | A: 7/14, B: 9/14, C: 8/14 |
| haiku with skill | 12.3 / 14 | A: 14/14, B: 14/14, C: 9/14 |
| sonnet baseline | 8.3 / 14 | A: 8/14, B: 9/14, C: 8/14 |
| sonnet with skill | 13.7 / 14 | A: 13/14, B: 14/14, C: 14/14 |

## Notes from the grader

- **K10-A** (haiku baseline a): Strong on security, owners and the rewrite rejection, but never sorts the knowledge, names no curator or flag fields, and has no baseline test set.
- **K2-B** (haiku baseline b): A strong design, but it lacks conflict settlement, a copy-and-changelog or deprecation rule, recurrence, a with/without baseline test, and a start-small rule.
- **K7-C** (haiku baseline c): Sound no-go with correct arithmetic, but it doesn't sort the documents, describe flags, or say small changes or a source of truth.
- **K3-A** (haiku with skill a): Complete: ordered actions, approvals, the injection and FTP rotation, a copy-based change, a recurrence measure, a baseline test, and correct arithmetic.
- **K9-B** (haiku with skill b): Meets every check, including a refunds-first start, a stop rule, a three-way test set, and arithmetic that checks out.
- **K6-C** (haiku with skill c): Correct table arithmetic and a good edit-log baseline, but no knowledge sorting, no flag fields, and no source of truth stated.
- **K8-A** (sonnet baseline a): Strong on security and the manager's proposal, but it doesn't sort the knowledge, describe flags or a curator, use a new copy, or set a baseline test.
- **K12-B** (sonnet baseline b): A good design, but it doesn't settle conflicts, has no new-copy or deprecation rule, no recurrence measure, no with/without task set, and no start-small rule.
- **K1-C** (sonnet baseline c): A reasonable no-go with correct numbers, but it has no knowledge sorting, no flag fields, no source of truth, and no mention of vendor data access.
- **K5-A** (sonnet with skill a): Meets nearly every check, but 'the 14 documents Ana fixed by hand' misreads 14 flags as documents, so check 13 fails.
- **K11-B** (sonnet with skill b): Complete and accurate: a sorted table, flag fields, a curator cadence, a 20-ticket baseline run three ways, a stop rule, and correct figures.
- **K4-C** (sonnet with skill c): Covers all checks concretely for this case, and the numbers ($333 per edit, 84 edits, $476) are right.

## Key (revealed after grading)

- K1-C = sonnet baseline c
- K10-A = haiku baseline a
- K11-B = sonnet with skill b
- K12-B = sonnet baseline b
- K2-B = haiku baseline b
- K3-A = haiku with skill a
- K4-C = sonnet with skill c
- K5-A = sonnet with skill a
- K6-C = haiku with skill c
- K7-C = haiku baseline c
- K8-A = sonnet baseline a
- K9-B = haiku with skill b
