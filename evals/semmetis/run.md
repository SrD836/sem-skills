# How to repeat the semmetis evals

You need the Claude Code CLI and Python 3. Run everything from the repository root. One run per case, so expect some spread between runs. The three scenarios are plain text messages (no sample project), so each run needs no working files. In the "with skill" runs the model can read the skill's files but cannot run its scripts (only the Skill and Read tools are allowed), so the answers rely on the arithmetic written in `SKILL.md`.

## 1. With and without the skill, and blind grading, in one command

```
python scripts/run_eval.py semmetis --models haiku,sonnet --grader sonnet --round 1
```

It runs each scenario (`a-*.md`, `b-*.md`, `c-*.md`) twice per model, once with the plugin loaded (`--plugin-dir plugins/semmetis`) and once without, each in an empty temp folder with user settings, CLAUDE.md files and MCP servers switched off. It then gives a grader model `criteria.md`, the scenarios and the shuffled, relabelled answers and asks for 0 or 1 on each of the 14 checks. Answers go to `round-N/<model>-<with-skill|baseline>-<letter>.md`, scores and the label key to `round-N/grades.md`. Use a long timeout: it takes several minutes. To regrade existing answers: add `--skip-runs`.

## 2. By hand

1. One clean working folder per run:
   ```
   mkdir -p /tmp/sem/a-with /tmp/sem/a-without
   ```
2. With the plugin and without it, same model, the whole scenario text as the prompt:
   ```
   cd /tmp/sem/a-with && claude -p --model sonnet --plugin-dir <repo>/plugins/semmetis "Use the semmetis skill for this request.

   $(cat <repo>/evals/semmetis/a-solo-invoicing.md)" > ../a-with.md
   cd /tmp/sem/a-without && claude -p --model sonnet "$(cat <repo>/evals/semmetis/a-solo-invoicing.md)" > ../a-without.md
   ```
   Repeat for `b-team-thirty-percent.md` and `c-agent-pipeline.md`, and again with `--model haiku`.
3. Grade blind: copy the answers to files with random labels, keep the label-to-condition key in a separate file the grader does not see, give a grader model `criteria.md`, the three scenarios and the labelled answers, and ask it to score the 14 checks as 0 or 1 and to check the arithmetic against the expected figures.

## 3. The scripts

```
python plugins/semmetis/skills/semmetis/scripts/test_semmetis.py
```

runs the self-test of the five scripts (triage rules, approval streaks, calibration arithmetic, review sample, sheet lint) against the files in `skills/semmetis/examples/`. The expected figures of the three scenarios in `criteria.md` were also computed with the scripts.

## 4. Trigger test

For each entry in `trigger_eval.json`, run the query in a fresh folder with the plugin loaded:
```
claude -p --plugin-dir <repo>/plugins/semmetis --output-format stream-json --verbose "<query>"
```
Count the run as triggered when the stream contains a Skill tool call that names `semmetis`. Compare with `should_trigger` and report the hit rate for both groups. It has not been run in a published round.

## Honest limits

One run per cell. The grader is a model, not a person. If a second round is run after fixing the skill, the fixes were written after reading failures in the same three cases, so round 2 is not independent evidence. Haiku, Sonnet and the grader are models from Anthropic, which also ran one of the studies the skill cites.
