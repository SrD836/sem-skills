# How to repeat the semoccam evals

You need the Claude Code CLI and Python 3. Run everything from the repository root. One run per case, so expect some spread between runs. The three scenarios are plain text messages (no sample project), so each run needs no working files. The runs allow only the Skill and Read tools, so the with-skill runs cannot execute the scripts: they have to do the arithmetic by hand, with the formulas in `SKILL.md`.

## 1. With and without the skill, and blind grading, in one command

```
python scripts/run_eval.py semoccam --models haiku,sonnet --grader sonnet --round 1
```

It runs each scenario (`a-*.md`, `b-*.md`, `c-*.md`) twice per model, once with the plugin loaded (`--plugin-dir plugins/semoccam`) and once without, each in an empty temp folder with user settings, CLAUDE.md files and MCP servers switched off. It then gives a grader model `criteria.md`, the scenarios and the shuffled, relabelled answers and asks for 0 or 1 on each of the 14 checks. Answers go to `round-N/<model>-<with-skill|baseline>-<letter>.md`, scores and the label key to `round-N/grades.md`. Use a long timeout: it takes several minutes. To regrade existing answers add `--skip-runs`; for a second round add `--round 2`.

## 2. By hand

1. One clean working folder per run: `mkdir -p /tmp/sem/a-with /tmp/sem/a-without`.
2. With the plugin and without it, same model, the whole scenario text as the prompt:
   ```
   cd /tmp/sem/a-with && claude -p --model sonnet --plugin-dir <repo>/plugins/semoccam "Use the semoccam skill for this request.

   $(cat <repo>/evals/semoccam/a-model-migration.md)" > ../a-with.md
   cd /tmp/sem/a-without && claude -p --model sonnet "$(cat <repo>/evals/semoccam/a-model-migration.md)" > ../a-without.md
   ```
   Repeat for `b-compaction-and-habits.md` and `c-agent-team.md`, and again with `--model haiku`.
3. Grade blind: copy the answers to files with random labels, keep the label-to-condition key in a separate file the grader does not see, give a grader model `criteria.md`, the three scenarios and the labelled answers, and ask it to score the 14 checks as 0 or 1 and to check the arithmetic against the scenario numbers.

## 3. The scripts

```
python plugins/semoccam/skills/semoccam/scripts/test_semoccam.py
```

runs the self-test of the six scripts (inventory, tool lint, ablation report, compaction calculator, handoff check, sheet lint). It starts about twenty Python processes, so it takes a minute or two on a slow machine.

## 4. Trigger test

For each entry in `trigger_eval.json`, run the query in a fresh folder with the plugin loaded:
```
claude -p --plugin-dir <repo>/plugins/semoccam --output-format stream-json --verbose "<query>"
```
Count the run as triggered when the stream contains a Skill tool call that names `semoccam`. Compare with `should_trigger` and report the hit rate for both groups. It has not been run in a published round.

## Honest limits

One run per cell. The grader is a model, not a person. If a second round is run after fixing the skill, the fixes were written after reading failures in the same three cases, so round 2 is not independent evidence.
