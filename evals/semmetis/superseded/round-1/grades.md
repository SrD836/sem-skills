# Round 1 grades: semmetis

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 14 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 5.0 / 14 | A: 4/14, B: 5/14, C: 6/14 |
| haiku with skill | 11.0 / 14 | A: 10/14, B: 12/14, C: 11/14 |
| sonnet baseline | 5.7 / 14 | A: 5/14, B: 6/14, C: 6/14 |
| sonnet with skill | 12.3 / 14 | A: 13/14, B: 12/14, C: 12/14 |

## Notes from the grader

- **K6-A** (haiku baseline a): It has only three groups and miscounts the replies (13 of 14). It lacks load, bias and within-25% figures, gates and interested parties, though the MIT caveats are good.
- **K10-B** (haiku baseline b): It has three groups, misreads Cleo's session (two questions) and gives no load percentage, within-25% count, gates, hand floor, study sample sizes or interested parties.
- **K1-C** (haiku baseline c): It has good tiers, the 7.5% figure and the correlated-reviewer point. It gives no session count, no 360%, no gates, no Wharton sample size and no interested parties.
- **K12-A** (haiku with skill a): The groups, run of 7, +44% and 2 of 6 are right. It uses 58% instead of 115%, its gates have no numbers to read, and the review plan has no seed or read-all figure.
- **K7-B** (haiku with skill b): The groups, 70% load, no-alarm session, gates and hand floor are right. It leaves the within-25% count unresolved (3 plus a boundary case) and never says self-written checks are invalid.
- **K11-C** (haiku with skill c): It has the right groups, the 360% load, a run of 10 and a good no-agent-written-checks list. It omits the 7.5% and 33% figures, a numeric hand floor and the 15-hour read-all figure.
- **K3-A** (sonnet baseline a): Sound rules and steering advice, but it miscounts the approvals (12 of 13), skips the 115% load and the run analysis, and has no gates, hand floor or interested parties.
- **K2-B** (sonnet baseline b): It has a sensible rule-based sort and a good measurement plan. It lacks the 70% load, run analysis, within-25% count, gates, hand floor and interested parties.
- **K9-C** (sonnet baseline c): It gets the correlated same-model reviewer and the 7.5% revert rate, and the 300-minute plan fits. It misses the 360% load, the run count, named groups and gates, and gives no Wharton sample size.
- **K4-A** (sonnet with skill a): It is almost fully compliant with correct groups, the 115% alternative, the run of 7 and +44%. It never says plainly that agent-written checks are not a check.
- **K8-B** (sonnet with skill b): It is strong on the session (run of 4, no alarm), +47%, 4 of 8, gates and a seeded sample. Its headline load of 35% is muddled, and it never says same-agent checks do not count.
- **K5-C** (sonnet with skill c): It is strong on 360%, the run of 10, 7.5% and 3 of 9, agent-blocked tests and a seeded sample. It is thin on how to steer and omits the 15-hour read-all figure.

## Key (revealed after grading)

- K1-C = haiku baseline c
- K10-B = haiku baseline b
- K11-C = haiku with skill c
- K12-A = haiku with skill a
- K2-B = sonnet baseline b
- K3-A = sonnet baseline a
- K4-A = sonnet with skill a
- K5-C = sonnet with skill c
- K6-A = haiku baseline a
- K7-B = haiku with skill b
- K8-B = sonnet with skill b
- K9-C = sonnet baseline c
