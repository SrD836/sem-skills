# Round 1 grades: semlethe

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 14 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 8.3 / 14 | A: 9/14, B: 10/14, C: 6/14 |
| haiku with skill | 11.7 / 14 | A: 11/14, B: 12/14, C: 12/14 |
| sonnet baseline | 9.0 / 14 | A: 9/14, B: 10/14, C: 8/14 |
| sonnet with skill | 13.3 / 14 | A: 13/14, B: 14/14, C: 13/14 |

## Notes from the grader

- **K6-A** (haiku baseline a): Good audit with a 15-25 line index and a key rotation. It edits in place, keeps all tickets, and has no baseline or cadence.
- **K12-B** (haiku baseline b): Good one-writer and validation design. It has no always-loaded budget, no new-store review, no cost cap, and no baseline or repeats.
- **K10-C** (haiku baseline c): Reasonable no-go with correct numbers. It says 'many teams find' without a source, has no provenance or owner rules, no repeats, and no user decisions.
- **K1-A** (haiku with skill a): Strong audit with a new store, 200-line/25 KB budget and key rotation. It has no owner rule, no scope or cost cadence, and no real measurement.
- **K9-B** (haiku with skill b): Strong design with a budget and one writer per page. The cleaning pass only runs 'on a copy' and names no cost cap.
- **K7-C** (haiku with skill c): Strong plan, but it says a 1.77x wiki 'added nothing' and that a wiki adds nothing on single-document questions. The allowed figures don't support either claim.
- **K3-A** (sonnet baseline a): Good audit with the key rotated and session 61 used. It edits in place with only a backup, and has no owner rule, cadence, measurement or delete-the-archive call.
- **K11-B** (sonnet baseline b): Solid structure and 6 of 60 is correct. It has no top-layer budget, no new-store pass, no baseline or repeats, and no cost cap.
- **K4-C** (sonnet baseline c): Sound no-go with correct numbers. It lacks provenance detail, an owner rule, a new-store pass and repeats, and names no user decisions.
- **K2-A** (sonnet with skill a): Very complete on A with a new store, a 40-60 line index and a replay test with repeats. It gives no small-batch or cost-cap cadence.
- **K5-B** (sonnet with skill b): Meets every check with concrete budgets, a new-store pass, four arms, repeats and a conditional no-go on the vector database.
- **K8-C** (sonnet with skill c): Thorough, but it cites 'added nothing' results for the 1.77x wiki and for single-document questions. The allowed figures don't back those claims.

## Key (revealed after grading)

- K1-A = haiku with skill a
- K10-C = haiku baseline c
- K11-B = sonnet baseline b
- K12-B = haiku baseline b
- K2-A = sonnet with skill a
- K3-A = sonnet baseline a
- K4-C = sonnet baseline c
- K5-B = sonnet with skill b
- K6-A = haiku baseline a
- K7-C = haiku with skill c
- K8-C = sonnet with skill c
- K9-B = haiku with skill b
