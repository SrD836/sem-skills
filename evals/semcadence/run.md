# How to repeat the semcadence evals

You need the Claude Code CLI and a shell. Run everything from the repository root. One run per case, as in the published rounds, so expect some spread between runs. The three scenarios are plain text messages (no sample project), so each run needs no working files.

## 1. With and without the skill

1. Make one clean working folder per run so no run sees another's output:
   ```
   mkdir -p /tmp/sem/a-with /tmp/sem/a-without /tmp/sem/b-with /tmp/sem/b-without /tmp/sem/c-with /tmp/sem/c-without
   ```
2. Run the "with" cases with the plugin loaded and the "without" cases with it absent (check `/plugin list` in a normal session first). Use the same model for each pair, and give the whole text of the scenario file as the prompt:
   ```
   cd /tmp/sem/a-with && claude -p --model sonnet --plugin-dir <repo>/plugins/semcadence "$(cat <repo>/evals/semcadence/a-designer-ranking.md)" > ../a-with.md
   cd /tmp/sem/a-without && claude -p --model sonnet "$(cat <repo>/evals/semcadence/a-designer-ranking.md)" > ../a-without.md
   ```
   Repeat for `b-founder-schedule.md` and `c-photographer-quotes.md`, and again with `--model haiku`.

   The published rounds did the same with isolated subagents instead of the CLI: each run got only the scenario text and, for the "with" runs, the instruction to read `SKILL.md` and the two files in its `references/` folder first. The "without" runs were told to read nothing. All runs were told to answer in English only and to write the answer to a file.

## 2. Blind grading

1. Copy the answers to files named with random labels and the scenario letter (for example `K7-scenarioA.md`) and keep the label-to-condition key in a separate file the grader does not see.
2. Give a grader model (a different session, ideally not the one that produced the answers) `criteria.md`, the three scenario files, the list of allowed figures in `plugins/semcadence/skills/semcadence/references/evidence.md` and the labelled answers. Ask it to score each of the 15 checks as 0 or 1, check the arithmetic against the scenario numbers and list factual errors and unverified figures.
3. Write the scores to `grades.md` and add the key at the end, after grading.

## 3. Fidelity to the post

Give a reviewer the post text and the skill files. Ask it to list the ideas in the post that a reader can act on, mark each as covered, partly covered or missing, and list anything in the skill that contradicts the post (see `fidelity.md` for the format).

## 4. Trigger test

For each entry in `trigger_eval.json`, run the query in a fresh folder with the plugin loaded:
```
claude -p --plugin-dir <repo>/plugins/semcadence --output-format stream-json --verbose "<query>"
```
Count the run as triggered when the stream contains a Skill tool call that names `semcadence`. Compare with `should_trigger` and report the hit rate for both groups. The 20 queries are written but have not been run in a published round yet.
