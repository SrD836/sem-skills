# How to run the tests for semexample

Cases are the files named `a-*.md`, `b-*.md` and so on; the checks are in `criteria.md`.

## With and without the skill

```
python scripts/run_eval.py semexample --round 1
```

The script runs every case with and without the plugin on Haiku and Sonnet, then grades blind. It writes the answers and `grades.md` to `evals/semexample/round-1/`. Copy the scores into `results.json` (see `docs/how-we-test.md` for the fields) and say in `README.md` whether the round is independent.

## Trigger test

```
python scripts/run_trigger.py semexample
```

It writes `trigger_results.json` next to this file. Put the counts in `results.json` under `trigger`.
