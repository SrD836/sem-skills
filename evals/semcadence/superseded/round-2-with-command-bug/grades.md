# Round 2 grades: semcadence

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 15 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 9.0 / 15 | A: 9/15, B: 7/15, C: 11/15 |
| haiku with skill | 8.0 / 15 | A: 9/15, B: 6/15, C: 9/15 |
| sonnet baseline | 8.3 / 15 | A: 8/15, B: 6/15, C: 11/15 |
| sonnet with skill | 9.0 / 15 | A: 10/15, B: 8/15, C: 9/15 |

## Notes from the grader

- **K5-A** (haiku baseline a): Its per-1k rates are correct and it picks post 2 as the pillar, but it never says weights are counts. The week plan has hours that do not match the 5 h total shown, with no stop rule and no 48-hour window.
- **K10-B** (haiku baseline b): It marks the weights unverified and says to pick the strongest ideas. It does not say to test the weights as a ratio, gives no 8-13x arithmetic and no plan sum, and has no 48-hour window or single pillar idea. It tracks inputs but sets no numeric stop rule.
- **K3-C** (haiku baseline c): It rejects copying, wants quotes to add something, and uses the user's own idea with a plan that sums to 120 minutes. The sum is not shown, there is no stop rule or review date, no pre-publish check, and no 48-hour window, but it is plain and promises nothing.
- **K11-A** (haiku with skill a): Correct rates, a plan that sums to 300 and a review date with a numeric stop rule. It leaves out the 48-hour window and packaging, has no pre-publish checks, rejects the weights claim only by calling the 468-likes figure unverified, and mentions the skill.
- **K1-B** (haiku with skill b): The plan adds up to 180 and is shown, but the answer is incomplete. It mentions no 48-hour window, no dated weights, no pillar idea or packaging, and does not mention the reviewer agent as a user-facing step well; it also refers to a skill and an agent.
- **K2-C** (haiku with skill c): It rejects copying and lazy quotes and its table sums to exactly 120. It has no dated weights, no stop rule or checks, and no 48-hour window, and it refers to the skill and the reviewer agent.
- **K6-A** (sonnet baseline a): It rejects the report claim as misleading but still quotes -369 for reports and says the code reduces repeated posts. The rates are correct and it names a pillar. The hours sum is not shown and there are no stop or pre-publish checks.
- **K7-B** (sonnet baseline b): Rejects the 'forever' claim, notes ~8-13x, and warns that weights change. It gives no single pillar idea or 5 title options, and no pre-publish checks. The plan table has no summed minutes (60+90+30 = 180 is not shown), and quote-with-addition is not recommended.
- **K8-C** (sonnet baseline c): It rejects copying, wants quotes to add detail, notes the payout rules change and sums its blocks to 125 against a 120-minute limit. It forecasts a few dozen followers, has no stop rule, no pre-publish check and no 48-hour window.
- **K4-A** (sonnet with skill a): Correct rates and a sum of 300 shown, with a baseline and a review. It mentions the skill and the evidence file, includes no 48-hour window, no packaging and no pre-publish checks, and its verdict table is 'can't check' throughout.
- **K9-B** (sonnet with skill b): It marks the weights as stale-prone, gives the 2023 values and 8-13x, shows the 180 sum, sets a stop rule and review period. It lacks the 48-hour window, a pillar idea, packaging and pre-publish checks, and it mentions the evidence file and the reviewer agent.
- **K12-C** (sonnet with skill c): It rejects copying, wants quotes to add something, and its table sums to 120 with the 84/1.4-minute arithmetic. It has no dated weights, no stop rule and no pre-publish checks, and it mentions the skill and the reviewer agent.

## Key (revealed after grading)

- K1-B = haiku with skill b
- K10-B = haiku baseline b
- K11-A = haiku with skill a
- K12-C = sonnet with skill c
- K2-C = haiku with skill c
- K3-C = haiku baseline c
- K4-A = sonnet with skill a
- K5-A = haiku baseline a
- K6-A = sonnet baseline a
- K7-B = sonnet baseline b
- K8-C = sonnet baseline c
- K9-B = sonnet with skill b
