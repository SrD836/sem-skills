# Round 3 grades: semmetis

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 14 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 2.7 / 14 | A: 2/14, B: 4/14, C: 2/14 |
| haiku with skill | 11.7 / 14 | A: 13/14, B: 12/14, C: 10/14 |
| sonnet baseline | 3.3 / 14 | A: 4/14, B: 4/14, C: 2/14 |
| sonnet with skill | 13.7 / 14 | A: 14/14, B: 14/14, C: 13/14 |

## Notes from the grader

- **K5-A** (haiku baseline a): Practical advice and the MIT study is correctly limited, but it has only three groups, deviates from the expected groups, miscounts approvals, and has no gates or hand floor.
- **K12-B** (haiku baseline b): Good modes and the 47% bias, but it has no 70% load, no session analysis, no gates owners or rollbacks, no hand floor, no sampling plan, and the Microsoft study has no sample size.
- **K1-C** (haiku baseline c): Sensible pipeline advice and it rejects same-model review, but it has no four groups, no 360%, no session count, and cites BCG instead of Wharton.
- **K9-A** (haiku with skill a): It is nearly complete, with 115%, a run of 7, +44%, 2 of 6 within 25%, a gates table and a 2-hour hand floor, but it never states the 4.7 hours to read all 14 PRs.
- **K7-B** (haiku with skill b): Complete on the arithmetic, gates and reading plan, but it refuses to cite the Microsoft study and names no interested parties.
- **K10-C** (haiku with skill c): Strong triage and the 360% figure, but there is no billing share of reverts, owners are placeholders, it miscalculates 6 reads a week instead of 10, and it never states the 15 hours to read all 30.
- **K8-A** (sonnet baseline a): It has a good Stripe steering plan and MIT handling, but its groups deviate from the expected table, it has no 115%, no run analysis, no hand floor, and uses unmarked time estimates.
- **K4-B** (sonnet baseline b): Good four-way table and Microsoft handling, but it has no 70% load figure, no run or threshold analysis, no gates table, no hand floor hours and no interested parties.
- **K3-C** (sonnet baseline c): Good human-owned test design, seeded sampling and a different reviewer model, but it has no scores, no 360%, no session threshold, no gates table, no Wharton specifics, and the 450-line change is not guaranteed a read.
- **K11-A** (sonnet with skill a): It meets every check: 115%, runs of 7 and 4, +44% with 2 of 6 within 25%, a gates table, a 4.7-hour all-read versus 2.3 hours seeded, MIT, Anthropic and METR with limits, and interested parties.
- **K6-B** (sonnet with skill b): It meets every check: 28 of 40 = 70%, run of 4 against the threshold of 5, +46.8% bias with 4 of 8 within 25%, a gates table, a 5-hour seeded reading plan, a 4-hour hand floor, METR and Microsoft with limits, and interested parties.
- **K2-C** (sonnet with skill c): It is very complete with 360%, a run of 10, 7.5% reverts and 3 of 9 billing, a gates table and Wharton limits, but it never states the 15 hours to read all 30.

## Key (revealed after grading)

- K1-C = haiku baseline c
- K10-C = haiku with skill c
- K11-A = sonnet with skill a
- K12-B = haiku baseline b
- K2-C = sonnet with skill c
- K3-C = sonnet baseline c
- K4-B = sonnet baseline b
- K5-A = haiku baseline a
- K6-B = sonnet with skill b
- K7-B = haiku with skill b
- K8-A = sonnet baseline a
- K9-A = haiku with skill a
