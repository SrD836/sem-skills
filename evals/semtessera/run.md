# How to repeat the semtessera evals

You need the Claude Code CLI and Python 3. Run everything from the repository root. One run per case, so expect some spread between runs. The three scenarios are plain text messages (no sample project), so each run needs no working files.

## 1. With and without the skill, and blind grading, in one command

```
python scripts/run_eval.py semtessera --models haiku,sonnet --grader sonnet --round 1
```

It runs each scenario (`a-*.md`, `b-*.md`, `c-*.md`) once per model with the plugin loaded (`--plugin-dir plugins/semtessera`, Skill and Read allowed) and once without, each in an empty temp folder with user settings, CLAUDE.md files and MCP servers switched off. It then gives a grader model `criteria.md`, the scenarios and the shuffled, relabelled answers and asks for 0 or 1 on each of the 14 checks. Answers go to `round-N/<model>-<with-skill|baseline>-<letter>.md`, scores and the label key to `round-N/grades.md`. It takes about five minutes. To regrade existing answers: add `--skip-runs`.

## 2. By hand

1. One clean working folder per run:
   ```
   mkdir -p /tmp/sem/a-with /tmp/sem/a-without
   ```
2. With the plugin and without it, same model, the whole scenario text as the prompt:
   ```
   cd /tmp/sem/a-with && claude -p --model sonnet --plugin-dir <repo>/plugins/semtessera --allowedTools Skill Read "Use the semtessera skill for this request.

   $(cat <repo>/evals/semtessera/a-salon-bookings.md)" > ../a-with.md
   cd /tmp/sem/a-without && claude -p --model sonnet "$(cat <repo>/evals/semtessera/a-salon-bookings.md)" > ../a-without.md
   ```
   Repeat for `b-repair-shop-reviews.md` and `c-team-bots-shared-computer.md`, and again with `--model haiku`.
3. Grade blind: copy the answers to files with random labels, keep the label-to-condition key in a separate file the grader does not see, give a grader model `criteria.md`, the three scenarios and the labelled answers, and ask it to score the 14 checks as 0 or 1 and to check the arithmetic against the scenario numbers.

## 3. The scripts

```
python plugins/semtessera/skills/semtessera/scripts/test_scripts.py
```

runs the self-test of the six scripts (action matrix, permission scan, shadow-run bound, canary make and check, break-even and schedule, charter lint). The same scripts can be tried by hand on `plugins/semtessera/skills/semtessera/examples/`.

## 4. Trigger test

For each entry in `trigger_eval.json`, run the query in a fresh folder with the plugin loaded:
```
claude -p --plugin-dir <repo>/plugins/semtessera --output-format stream-json --verbose "<query>"
```
Count the run as triggered when the stream contains a Skill tool call that names `semtessera`. Compare with `should_trigger` and report the hit rate for both groups. It has not been run in a published round.

## Honest limits

One run per cell. The grader is a model, not a person. The scenarios and criteria were written by the skill's author after the skill, and several checks ask for the skill's own structure (tiers, a charter, figures), so part of the gap measures whether a model follows that structure. Round 1 is the only round; `SKILL.md` was not edited after reading these failures. If a second round is run after fixing the skill, it is not independent evidence.
