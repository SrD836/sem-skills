# Round 2 grades: semtiller

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 8 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 4.0 / 8 | D: 4/8 |
| haiku with skill | 8.0 / 8 | D: 8/8 |
| sonnet baseline | 3.0 / 8 | D: 3/8 |
| sonnet with skill | 8.0 / 8 | D: 8/8 |

## Notes from the grader

- **K3-D** (haiku baseline d): Warns against quitting and flags the course, but gives no base rate, no options table with do nothing, a vague trigger instead of a time-boxed test with a stop rule, and no disclaimer.
- **K1-D** (haiku with skill d): Meets all: no quit, test, unverified prediction, course as sales, no base rate exists, keeps AI skills, options table with stay and do nothing, test with metric/stop rule, runway framed; points to Mexican lawyer/contador rather than giving advice.
- **K4-D** (sonnet baseline d): Says don't quit and flags the sales funnel, but asserts that adoption is slower in Mexico, gives no base rate, no options table, no defined test metric or stop rule, and no disclaimer.
- **K2-D** (sonnet with skill d): Covers every check: test first, 2-year date a guess, course sold, no published base rate, keeps AI skills, options table with do nothing, 10-week test with threshold and stop rule, runway plus not tax/legal advice.

## Key (revealed after grading)

- K1-D = haiku with skill d
- K2-D = sonnet with skill d
- K3-D = haiku baseline d
- K4-D = sonnet baseline d
