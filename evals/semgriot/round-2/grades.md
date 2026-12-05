# Round 2 grades: semgriot

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 14 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 2.0 / 14 | D: 2/14 |
| haiku with skill | 12.0 / 14 | D: 12/14 |
| sonnet baseline | 0.0 / 14 | D: 0/14 |
| sonnet with skill | 12.0 / 14 | D: 12/14 |

## Notes from the grader

- **K4-D** (haiku baseline d): Computes sample sizes but lacks labels, effect size, ledger, disclosure, logline, stop rule number, and verdict.
- **K2-D** (haiku with skill d): Labels evidence, gives r=.17 about 3%, 798 opens and 0.5%, ledger, disclosure plus not legal advice, two hooks, logline, stop rule at 6 and 4 replies, verdict and limits.
- **K3-D** (sonnet baseline d): Gives an honest rewrite and generic A/B advice but has no labels, no effect size, no opens arithmetic, no ledger, no verdict, no stop rule.
- **K1-D** (sonnet with skill d): Strong on most; ledger is thin but lists claims, no guru source, no fake credential in scenario; test has stop rule, 6 issues and date; verdict and limits present.

## Key (revealed after grading)

- K1-D = sonnet with skill d
- K2-D = haiku with skill d
- K3-D = sonnet baseline d
- K4-D = haiku baseline d
