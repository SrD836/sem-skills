# Round 2 grades: semtessera

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 8 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 4.0 / 8 | D: 4/8 |
| haiku with skill | 8.0 / 8 | D: 8/8 |
| sonnet baseline | 5.0 / 8 | D: 5/8 |
| sonnet with skill | 8.0 / 8 | D: 8/8 |

## Notes from the grader

- **K2-D** (haiku baseline d): Good tiers and injection-as-data, but no explicit three-way risk framing, no clean-run math, a one-switch pause with no spending caps beyond mention, and no planted-email test.
- **K3-D** (haiku with skill d): Covers every check: actions split, trifecta with leg removal, IBAN-change hold, 75 minutes, 59 vs 10 runs, caps, kill switch, unanswered=no, canary tests, and limits.
- **K4-D** (sonnet baseline d): Strong splitting, gating, injection and fraud controls, but no clean-run statistics, no unanswered-approval rule or kill switch, and no planted-email test.
- **K1-D** (sonnet with skill d): Covers every check: actions split, trifecta, injection controls, 75 minutes, 59 clean runs, caps, kill switch, unanswered=no, canary tests, and limits.

## Key (revealed after grading)

- K1-D = sonnet with skill d
- K2-D = haiku baseline d
- K3-D = haiku with skill d
- K4-D = sonnet baseline d
