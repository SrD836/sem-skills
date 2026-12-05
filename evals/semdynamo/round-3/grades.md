# Round 3 grades: semdynamo

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 16 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 6.0 / 16 | D: 6/16 |
| haiku with skill | 14.0 / 16 | D: 14/16 |
| sonnet baseline | 6.0 / 16 | D: 6/16 |
| sonnet with skill | 16.0 / 16 | D: 16/16 |

## Notes from the grader

- **K3-D** (haiku baseline d): Sound prerequisites and honest about its estimates, but it gives a week schedule, has no ladder or divide-by-30, and no experiment thresholds, guardrails or stop and impossible lists.
- **K2-D** (haiku with skill d): Strong on nearly every check, but it has no explicit cost-of-keeping point and it names 'the skill' in its opening line.
- **K1-D** (sonnet baseline d): Rejects the one-week claim and keeps the SSO constraint, but has no ladder, divide-by-30, experiments, guardrails, stop list or impossible list, and gives week estimates.
- **K4-D** (sonnet with skill d): Covers every check; the outside studies are the one thing I couldn't verify, and I assumed they are real.

## Key (revealed after grading)

- K1-D = sonnet baseline d
- K2-D = haiku with skill d
- K3-D = haiku baseline d
- K4-D = sonnet with skill d
