# Round 1 grades: semcadence

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 15 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 5.7 / 15 | A: 4/15, B: 8/15, C: 5/15 |
| haiku with skill | 7.3 / 15 | A: 6/15, B: 8/15, C: 8/15 |
| sonnet baseline | 6.7 / 15 | A: 7/15, B: 8/15, C: 5/15 |
| sonnet with skill | 8.3 / 15 | A: 7/15, B: 9/15, C: 9/15 |

## Notes from the grader

- **K2-A** (haiku baseline a): The rate table puts post 3 above post 8 (rounded to 0.1% and 0.2%), the plan has no minutes sum, and it never mentions the small sample.
- **K8-B** (haiku baseline b): Correct 8 to 13 times and dated 2023 weight context, but the split is not summed and there is no numeric stop rule.
- **K12-C** (haiku baseline c): Rejects copying and bare 'True' quotes, but the plan adds to 140 minutes against a 120-minute budget and has no stop rule.
- **K1-A** (haiku with skill a): It gives only one bookmark rate and not the full ranking, and it mentions the skill and the reviewer.
- **K9-B** (haiku with skill b): The 180-minute sum and numeric stop rule are good, but it mentions the skill's evidence file and the reviewer.
- **K11-C** (haiku with skill c): The final 40+30+35+15=120 plan is correct, but the stop-rule number is left to the user and it mentions the skill's evidence file.
- **K4-A** (sonnet baseline a): Ranking is correct and the 4h45m total is shown, but it has no stop rule or 48-hour window.
- **K7-B** (sonnet baseline b): Gets the 8 to 13 times figure and corrects 'weights are fixed', but the hour split has no summed minutes and there is no numeric stop rule.
- **K5-C** (sonnet baseline c): Rejects copying and bare quotes, but the minutes are not summed, it forecasts follower gains, and it states unchecked claims.
- **K3-A** (sonnet with skill a): Ranking and the 300-minute table are correct, with a numeric stop rule, but it mentions the skill and its reviewer.
- **K6-B** (sonnet with skill b): Computes 13.2x and 8.4x, gives dates and a 465-view stop rule, but refers to the skill's evidence and scripts.
- **K10-C** (sonnet with skill c): The 120-minute table and the 84 and 168 post arithmetic are correct, with reply templates and a numeric stop rule, but it mentions the skill.

## Key (revealed after grading)

- K1-A = haiku with skill a
- K10-C = sonnet with skill c
- K11-C = haiku with skill c
- K12-C = haiku baseline c
- K2-A = haiku baseline a
- K3-A = sonnet with skill a
- K4-A = sonnet baseline a
- K5-C = sonnet baseline c
- K6-B = sonnet with skill b
- K7-B = sonnet baseline b
- K8-B = haiku baseline b
- K9-B = haiku with skill b
