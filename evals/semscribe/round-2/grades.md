# Round 2 grades: semscribe

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 8 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 3.0 / 8 | D: 3/8 |
| haiku with skill | 5.0 / 8 | D: 5/8 |
| sonnet baseline | 3.0 / 8 | D: 3/8 |
| sonnet with skill | 8.0 / 8 | D: 8/8 |

## Notes from the grader

- **K4-D** (haiku baseline d): Says 4 vs 1 could be chance and not to call it proven, and notes self-rating, but no ranges, no per-case value, no overlap statement, a vague memory answer, and no dated plan.
- **K2-D** (haiku with skill d): Gives counts with ranges, overlap, sign-test rule and blind regrading, but wrongly says p≈0.38 is fine yet never states the 8-point-per-case idea, memory advice lacks the 'only what agent can't infer' point, and it has no dated plan.
- **K3-D** (sonnet baseline d): Gives sign-test p≈0.375 and says not proven, and notes blind judging, but no counts with ranges, no 8-point note, no overlap, and no dated plan, and the memory advice lacks the short dated file points.
- **K1-D** (sonnet with skill d): Covers every check: counts with ranges, sign-test rule, 8 points per case, overlap, hold off announcing, self-judging bias, short dated memory file, and a dated plan with the keep rule.

## Key (revealed after grading)

- K1-D = sonnet with skill d
- K2-D = haiku with skill d
- K3-D = sonnet baseline d
- K4-D = haiku baseline d
