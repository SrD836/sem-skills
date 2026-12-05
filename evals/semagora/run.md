# How to repeat the semagora evals

You need the Claude Code CLI, Python 3 and a shell. Run everything from the repository root. One run per cell (model, condition, scenario), so expect spread between runs. The three scenarios are plain text messages with all the numbers pasted in, so no working files are needed.

What the "with skill" runs can and cannot do: the script allows only the Skill and Read tools, so a "with skill" run can read the skill and its references but cannot run the scripts. The evals therefore test the method (what the skill makes the model define, compute by hand, compare and refuse), not the scripts. The scripts have their own tests (step 4).

## 1. With and without the skill, then blind grading (one command)

```
python scripts/run_eval.py semagora                 # round 1: Haiku and Sonnet, with and without the skill
python scripts/run_eval.py semagora --round 2       # after improving SKILL.md, once
```

It runs each scenario in an empty temp folder with user settings, CLAUDE.md files and MCP servers switched off, so the only difference between the two conditions is the plugin. Answers and `grades.md` land in `evals/semagora/round-N/`. A separate grader scores every answer on the 14 checks of `criteria.md` without knowing which condition produced it; the key is written at the end of `grades.md`.

Round 2 is not independent evidence: the skill was changed after seeing round 1 on the same scenarios.

## 2. By hand, with the CLI

```
mkdir -p /tmp/sem/a-with /tmp/sem/a-without
cd /tmp/sem/a-with    && claude -p --model sonnet --plugin-dir <repo>/plugins/semagora "$(cat <repo>/evals/semagora/a-night-cleaning.md)" > ../a-with.md
cd /tmp/sem/a-without && claude -p --model sonnet "$(cat <repo>/evals/semagora/a-night-cleaning.md)" > ../a-without.md
```

Repeat for `b-freight-offer.md` and `c-expansion-board.md` and with `--model haiku`. Give the answers random labels, hide the key, and ask a different session to score them against `criteria.md`.

## 3. Trigger test

For each entry in `trigger_eval.json`, run the query in a fresh folder with the plugin loaded:
```
claude -p --plugin-dir <repo>/plugins/semagora --output-format stream-json --verbose "<query>"
```
Count the run as triggered when the stream contains a Skill tool call that names `semagora`. Compare with `should_trigger` and report the hit rate for both groups. The queries are written; they have not been run in a published round.

## 4. Script tests

```
python plugins/semagora/skills/semagora/scripts/test_semagora.py
```

36 tests, standard library only. They cover the arithmetic (capital recovery, break-even, the sell, fee and operate formulas checked by hand), the screen verdicts, the scale gate and the command-line behavior, including bad input.

## 5. Check the numbers behind the criteria

```
cd plugins/semagora/skills/semagora
python scripts/job_cost.py examples/crossdock-illustrative.json
python scripts/compare_models.py examples/crossdock-pricing.json --job-cost examples/crossdock-illustrative.json
python scripts/screen.py examples/screen-office-cleaning.json
python scripts/scale_gate.py examples/sites-example.csv --max-cost-per-job 2.0 --min-utilization 0.7 --max-intervention-rate 0.06 --min-retention 0.95
```

The reference numbers in `criteria.md` for scenario A come from `job_cost.py` with the scenario's inputs.
