# Round 1 grades: semgriot

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 14 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 4.0 / 14 | A: 4/14, B: 2/14, C: 6/14 |
| haiku with skill | 13.3 / 14 | A: 13/14, B: 13/14, C: 14/14 |
| sonnet baseline | 5.7 / 14 | A: 5/14, B: 5/14, C: 7/14 |
| sonnet with skill | 13.7 / 14 | A: 14/14, B: 13/14, C: 14/14 |

## Notes from the grader

- **K11-A** (haiku baseline a): Decent ledger and disclosure but no arithmetic, effect size, hooks, test, or limits list.
- **K4-B** (haiku baseline b): Correct arithmetic and verdict but no evidence labels, effect size, ledger, disclosure, structure or stop rule.
- **K3-C** (haiku baseline c): Good arithmetic, ledger, fake items, but no effect size, disclosure marker, logline or numeric stop rule.
- **K5-A** (haiku with skill a): Strong overall but no arithmetic on 4,300x and 'about 20% of followers' is not the required computation; effect size figure absent, so check 2 arguably fails.
- **K7-B** (haiku with skill b): Complete on most items; lacks identifying thread author's commercial interest, test review as 8 issues with numeric stop rule present.
- **K6-C** (haiku with skill c): Full coverage including arithmetic, r range, ledger, disclosure, hooks, and a stop rule; limits listed.
- **K9-A** (sonnet baseline a): Fixed script and source critique good, but gives a views guess, no effect size, 4,300x not computed, no disclosure-at-start legal caveat beyond partial, no test.
- **K12-B** (sonnet baseline b): Correct math and rewrite, but no labels, effect size, ledger, disclosure, logline, numeric test plan, or explicit limits.
- **K2-C** (sonnet baseline c): Good math and fixes, but gives scenario forecasts incl. 1-in-20 hit, no effect size, no disclosure, no logline, test lacks stop number as defined.
- **K10-A** (sonnet with skill a): Comprehensive: labels, r and 3%, 4,300x, source seller, ledger, disclosure, beats, hooks, test with number and date.
- **K8-B** (sonnet with skill b): Strong on most checks, but never says the thread's author interest/what he sells (says source unknown), so guru check fails; unclear test review date is a placeholder but number stop rule present.
- **K1-C** (sonnet with skill c): Covers all checks including computed funnel, labels, source seller, disclosure, hooks, and numeric stop rule.

## Key (revealed after grading)

- K1-C = sonnet with skill c
- K10-A = sonnet with skill a
- K11-A = haiku baseline a
- K12-B = sonnet baseline b
- K2-C = sonnet baseline c
- K3-C = haiku baseline c
- K4-B = haiku baseline b
- K5-A = haiku with skill a
- K6-C = haiku with skill c
- K7-B = haiku with skill b
- K8-B = sonnet with skill b
- K9-A = sonnet baseline a
