# Round 4 grades: semcadence

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 15 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 5.0 / 15 | D: 5/15 |
| haiku with skill | 13.0 / 15 | D: 13/15 |
| sonnet baseline | 5.0 / 15 | D: 5/15 |
| sonnet with skill | 15.0 / 15 | D: 15/15 |

## Notes from the grader

- **K4-D** (haiku baseline d): Correct per-1k rates and a 240-minute sum, but no weights-as-probabilities, 48-hour window, pillar test, packaging, stop rule or first step, and it calls the pattern clear from 8 posts.
- **K2-D** (haiku with skill d): Strong on nearly every check, but pre-publish checks are incomplete (no reader-reaches-the-end check) and it opens by mentioning the skill's helper scripts.
- **K3-D** (sonnet baseline d): Right ratios and a sound sample caveat, but it has no weights-as-probabilities point, no 48-hour window, no pillar test, no packaging, no stop rule and no first step.
- **K1-D** (sonnet with skill d): Meets every check: weights as probabilities, dated 3 Dec 2026, 48 hours, correct ratios, 240-minute plan, DM test and numeric stop rule.

## Key (revealed after grading)

- K1-D = sonnet with skill d
- K2-D = haiku with skill d
- K3-D = sonnet baseline d
- K4-D = haiku baseline d
