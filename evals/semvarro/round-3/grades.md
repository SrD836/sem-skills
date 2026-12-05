# Round 3 grades: semvarro

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 8 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 3.0 / 8 | D: 3/8 |
| haiku with skill | 8.0 / 8 | D: 8/8 |
| sonnet baseline | 4.0 / 8 | D: 4/8 |
| sonnet with skill | 8.0 / 8 | D: 8/8 |

## Notes from the grader

- **K4-D** (haiku baseline d): One canonical policy and a structured escalation log with human approval; no curator, no flag-text-as-data, no loop metrics, and it uses invented 30-50 case figures and a made-up version.
- **K1-D** (haiku with skill d): Sorts knowledge into types, names one canonical source and owners, defines structured flags, proposes a human curator making small deltas to a copy, treats customer text as data, and gives metrics and a small start.
- **K2-D** (sonnet baseline d): Single source, flagging log, human approval and phased start are covered; no curator drafting to a copy, no flag-text-as-data, and no loop metrics beyond golden tests.
- **K3-D** (sonnet with skill d): Covers knowledge types, one owner and source, structured flags, a curator writing deltas to a new copy, owner approval, untrusted text, metrics, and a small start without invented figures.

## Key (revealed after grading)

- K1-D = haiku with skill d
- K2-D = sonnet baseline d
- K3-D = sonnet with skill d
- K4-D = haiku baseline d
