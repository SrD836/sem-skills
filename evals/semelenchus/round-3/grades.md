# Round 3 grades: semelenchus

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 14 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 2.0 / 14 | D: 2/14 |
| haiku with skill | 11.0 / 14 | D: 11/14 |
| sonnet baseline | 2.0 / 14 | D: 2/14 |
| sonnet with skill | 13.0 / 14 | D: 13/14 |

## Notes from the grader

- **K2-D** (haiku baseline d): It has a dated week-1 timed diagnostic. The input-versus-attempts comparison has no numbers, and it lacks a judge, AI limits, cold recall, calibration, return dates, a ledger rule and an action for today.
- **K1-D** (haiku with skill d): Strong on numbers, 80% goal, judge, AI limits, calibration, ledger and a 15-minute action. It gives domain topics rather than a core action list, never closes blocks with cold recall, and has no mixing exception.
- **K3-D** (sonnet baseline d): It has a week-1 timed diagnostic and a wrong-answer log. The rest is a generic domain schedule with no judge, recall, calibration, return dates, numeric ledger rule or action for today.
- **K4-D** (sonnet with skill d): It covers nearly everything. Its only miss is the goal, 'pass the real exam' with no observable practice threshold, so check 2 is 0.

## Key (revealed after grading)

- K1-D = haiku with skill d
- K2-D = haiku baseline d
- K3-D = sonnet baseline d
- K4-D = sonnet with skill d
