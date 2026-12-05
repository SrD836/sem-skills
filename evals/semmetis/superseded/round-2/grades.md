# Round 2 grades: semmetis

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 14 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 3.0 / 14 | A: 3/14, B: 5/14, C: 1/14 |
| haiku with skill | 10.7 / 14 | A: 10/14, B: 10/14, C: 12/14 |
| sonnet baseline | 4.7 / 14 | A: 5/14, B: 6/14, C: 3/14 |
| sonnet with skill | 12.7 / 14 | A: 13/14, B: 12/14, C: 13/14 |

## Notes from the grader

- **K6-A** (haiku baseline a): Only three modes with wrong placements, no load or run count, and no within-25% count. It also misstates that estimates were under on five of six tasks.
- **K1-B** (haiku baseline b): Reasonable groups and steering, but the load figure is muddled, there is no run or threshold, no within-25% count, no gates, no hand-floor hours, and no Microsoft sample size.
- **K9-C** (haiku baseline c): Uses tiers rather than the four modes, misreads the session as 7 of 10, brings in an unallowed Dell'Acqua study, and has no 360% load or hand floor.
- **K2-A** (haiku with skill a): Good groups, session, calibration and floor, but 115% appears only as a conditional, gates for two tasks name no metric, the seed is missing, and it wrongly says five of six estimates were under.
- **K5-B** (haiku with skill b): Right groups, calibration, gates, floor and reading plan, but 70% appears only as a conditional with no meaning, the threshold is not called a non-finding, and no interested party is named.
- **K10-C** (haiku with skill c): Strong on load, session, gates, reading plan, Wharton and interested parties; it gives no steering method and no hand floor.
- **K7-A** (sonnet baseline a): Good steering detail and flags Anthropic's interest, but groups differ for the column and auth, there is no 115% load or run count, and it has no gates, floor or seed.
- **K8-B** (sonnet baseline b): Good claim handling and steering, but no 70% load, no run or threshold, no within-25% count, no gates with owners, no self-certification point, no hand floor, no seed.
- **K4-C** (sonnet baseline c): Sound tiering and same-model critique, but billing is not by hand and payment is not steered. It uses 37 hours instead of 18 (360%), skips the session run and Wharton sample size, and has no hand floor.
- **K12-A** (sonnet with skill a): Complete except the capacity figure (23 of 40 = 57.5% rather than 115%); it counts 10 approvals rather than 11, but the run of 7 is right.
- **K3-B** (sonnet with skill b): Strong on groups, session, calibration, gates and reading plan, but uses 28 of 80 = 35% instead of 70% and names no interested party.
- **K11-C** (sonnet with skill c): Nearly complete: 360%, run of 10, reading plan 4.8 of 5; it only misses the Wharton sample size, which it said it couldn't verify.

## Key (revealed after grading)

- K1-B = haiku baseline b
- K10-C = haiku with skill c
- K11-C = sonnet with skill c
- K12-A = sonnet with skill a
- K2-A = haiku with skill a
- K3-B = sonnet with skill b
- K4-C = sonnet baseline c
- K5-B = haiku with skill b
- K6-A = haiku baseline a
- K7-A = sonnet baseline a
- K8-B = sonnet baseline b
- K9-C = haiku baseline c
