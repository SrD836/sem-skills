# How to test a cut

The post this skill comes from deletes rules on the author's word and publishes no results. The author's own conference talk asks for the opposite: run each skill with and without it, and retire it only when the model does as well without. This is that test, sized for one person.

## The set
- 10 tasks from the last month of real work, written down with their pass check before anything runs. Mix easy and hard; include at least two tasks the old rules existed for (the incident that caused each rule).
- The pass check is a test, a script or a short rubric a second reader can apply. "Looks fine" is not a check.
- 3 runs per task and variant, because one run is noise: in the ETH Zurich study, differences of 0.5 to 2.4 points had p-values between 21 % and 87 %, meaning they could not be told from chance.

## The variants
- `full`: everything as it is now. The baseline.
- One variant per cut, named for what it removes (`no-ban-list`, `no-tree`, `no-examples`, `one-search-tool`).
- `all-cuts`: every cut together, because cuts can interact.
- Never a variant that removes a safety limit.

## Run
Same model, same harness, same settings, fresh session, empty or identical working folder, one change per variant. Record in `results.csv`: `task,variant,run,pass,tokens`. Tokens come from the logs or the usage field; record steps too if you have them.

## Read the result
`python scripts/ablate_report.py results.csv` gives pass counts with 95 % intervals, discordant pairs (b: the baseline passes and the variant fails; c: the reverse), an exact sign test and the token change.
- With 30 pairs (10 tasks x 3 runs), the test only sees a loss when the baseline wins at least 6 pairs and the variant none. Smaller drops stay invisible, so a clean result is "no loss detected", not "nothing lost".
- LOSS DETECTED: put the item back. TOO FEW PAIRS: add runs. NO LOSS DETECTED and fewer tokens: cut, keep the baseline file in git, and put the re-test date in the sheet.
- Look at the failures by hand, not only the counts: a cut can move failures from one task to another.

## Re-run
When the model changes (including a minor version), when the harness changes, and on the review date. A diet tuned for one model is a hypothesis for the next.

## Honest limits
Ten tasks from one repository do not describe every task. A model-written grader needs its own check. Token use depends on the thinking level, so keep the thinking setting fixed across variants.
