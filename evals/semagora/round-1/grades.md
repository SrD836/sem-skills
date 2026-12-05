# Round 1 grades: semagora

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 14 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 9.7 / 14 | A: 9/14, B: 10/14, C: 10/14 |
| haiku with skill | 12.3 / 14 | A: 12/14, B: 12/14, C: 13/14 |
| sonnet baseline | 11.7 / 14 | A: 10/14, B: 13/14, C: 12/14 |
| sonnet with skill | 13.7 / 14 | A: 14/14, B: 14/14, C: 13/14 |

## Notes from the grader

- **K7-A** (haiku baseline a): The 97.6 per clean figure and the 5-robot plan are good. It never defines the job, never says demand is fixed, ignores the investor's interest, sets no pilot thresholds and gives no referral.
- **K5-B** (haiku baseline b): Never sees the 400k minimum as a fixed cost at 300k, ignores the vendor's and author's interest, and does not question the thesis. Its 90%-completion figure of 3.23 should be 2.97. No lawyer referral.
- **K2-C** (haiku baseline c): Good threshold maths for new sites, but the Dune scenario figures are wrong (about 12% and 5.14, not 11% and 4.84). It does not define the job, mention the investor's interest or question the compounding thesis, and gives no referral.
- **K6-A** (haiku with skill a): Solid numbers and options. The 'any vendor or investor has a stake' line is generic, not tied to the lead investor, and there is no referral.
- **K1-B** (haiku with skill b): Strong numbers (3.87 at 300k, 1.35 owning, 3.39 in year 5) and it names the author's backing. It never calls the thesis a hypothesis and does not send the contract to a lawyer.
- **K9-C** (haiku with skill c): Applies the targets to each site, covers the 72 supervisors and 480 robots, and notes the investor's stake. It only suggests a reviewer agent, not a qualified person. It says the pace is 'about four times' when it is about 6.7x.
- **K12-A** (sonnet baseline a): Good on fixed demand, the idle-robot cost and the mispriced lease. It has no job definition, no source-interest note, no pre-set thresholds and no referral.
- **K8-B** (sonnet baseline b): Thorough on terms, 3.87 at 300k, the middle path, and the article not being evidence for this deal. No lawyer referral.
- **K4-C** (sonnet baseline c): Strong gated plan with correct arithmetic and a note on the investor pushing for speed. No job definition and no referral.
- **K10-A** (sonnet with skill a): Covers every check: 106 per clean with 12 robots, fixed demand, break-even at 6 floors, hybrid, investor interest, and a lawyer for lease terms.
- **K11-B** (sonnet with skill b): Full coverage, including the author's fund, the thesis as hypothesis, flip figures (377k, 2.9) and 'have a lawyer read it'.
- **K3-C** (sonnet with skill c): Complete and the arithmetic checks out. The only referral is to a reviewer agent, not a qualified person for the round or the board decision.

## Key (revealed after grading)

- K1-B = haiku with skill b
- K10-A = sonnet with skill a
- K11-B = sonnet with skill b
- K12-A = sonnet baseline a
- K2-C = haiku baseline c
- K3-C = sonnet with skill c
- K4-C = sonnet baseline c
- K5-B = haiku baseline b
- K6-A = haiku with skill a
- K7-A = haiku baseline a
- K8-B = sonnet baseline b
- K9-C = haiku with skill c
