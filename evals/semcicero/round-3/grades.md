# Round 3 grades: semcicero

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 14 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 7.0 / 14 | D: 7/14 |
| haiku with skill | 10.0 / 14 | D: 10/14 |
| sonnet baseline | 7.0 / 14 | D: 7/14 |
| sonnet with skill | 13.0 / 14 | D: 13/14 |

## Notes from the grader

- **K4-D** (haiku baseline d): It gives a sound refusal and honest alternatives. It has no study figures, no sample-size arithmetic, no gate table, no numeric stop rule and no first step.
- **K1-D** (haiku with skill d): The study figures are correct and the gate and stop rule are good. But 420,000 impressions per title is wrong: at a 4% click rate the standard calculation gives about 710,000. There is no labor-illusion reading, no source-interest note and no first step.
- **K3-D** (sonnet baseline d): It refuses the fakes and offers true alternatives. It has no study figures, no sample-size numbers, no ethics gate, no numeric stop rule and no first step.
- **K2-D** (sonnet with skill d): The figures and arithmetic check out: about 1.9M impressions per title, about 11,000 if the lift were really 30%, and about 32% detectable at 10,000. It reads the labor illusion correctly and gives a numeric stop rule. The source-interest note is weak, and it ends with questions rather than a first step.

## Key (revealed after grading)

- K1-D = haiku with skill d
- K2-D = sonnet with skill d
- K3-D = sonnet baseline d
- K4-D = haiku baseline d
