# How to repeat the semelenchus evals

You need the Claude Code CLI and a shell. Run everything from the repository root. One run per case, as in the published rounds, so expect some spread between runs. The three scenarios are plain text messages (no sample project), so each run needs no working files.

## Automatic

```
python scripts/run_eval.py semelenchus
```

This runs Haiku and Sonnet on each scenario with and without the plugin, in empty temporary folders with user settings and MCP servers switched off, then asks a grader (Sonnet) to score every answer blind on the 14 checks of `criteria.md`. Raw answers and the table go to `evals/semelenchus/round-1/`. Add `--round 2` after changing the skill, and `--skip-runs` to regrade existing answers.

## By hand

1. Make one clean working folder per run so no run sees another's output.
2. Run the "with" cases with the plugin loaded and the "without" cases with it absent. Use the same model for each pair and give the whole text of the scenario file as the prompt:
   ```
   claude -p --model sonnet --plugin-dir <repo>/plugins/semelenchus "Use the semelenchus skill for this request. $(cat <repo>/evals/semelenchus/a-english-interview.md)"
   claude -p --model sonnet "$(cat <repo>/evals/semelenchus/a-english-interview.md)"
   ```
   Repeat for `b-python-screen.md` and `c-guitar-thread.md`, and again with `--model haiku`.
3. Copy the answers to files with random labels and keep the label-to-condition key apart. Give a grader model the scenarios, `criteria.md` and the labelled answers, without telling it which is which, and ask for 0 or 1 on each check. Check any arithmetic yourself against the scenario numbers.

## What the runs cannot test

The runs are single messages, so the agents (`agents/`), the command and the scripts are not exercised by `run_eval.py`. The scripts have their own check: `python plugins/semelenchus/skills/semelenchus/scripts/selftest.py` prints OK. The examiner and the reviewer were each run once by hand on a small case, the tutor was not run on its own (see the plugin README).

## Reading the results

One run per cell and one grader: treat the totals as a sanity check, not a benchmark. If the skill does not clearly beat the baseline (at least 3 more checks on average for both models), fix `SKILL.md` once, rerun with `--round 2` and say that the second round is not independent evidence, because the fixes came from reading the same three cases.
