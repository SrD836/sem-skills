# How to repeat the semdynamo evals

You need the Claude Code CLI and a shell. Run everything from the repository root. One run per case, as in the published rounds, so expect some spread between runs.

## 1. With and without the skill

1. Make one clean working folder per case and run, so no run sees another's output:
   ```
   mkdir -p /tmp/sem/a-with /tmp/sem/a-without /tmp/sem/b-with /tmp/sem/b-without
   cp -r evals/semdynamo/a-saas-app/. /tmp/sem/a-with/
   cp -r evals/semdynamo/a-saas-app/. /tmp/sem/a-without/
   cp -r evals/semdynamo/b-backlog/. /tmp/sem/b-with/
   cp -r evals/semdynamo/b-backlog/. /tmp/sem/b-without/
   ```
2. Run the "with" cases with the plugin loaded and the "without" cases with it absent (check `/plugin list` in a normal session first). Use the same model for each pair:
   ```
   cd /tmp/sem/a-with && claude -p --model sonnet --plugin-dir <repo>/plugins/semdynamo "Our agent is only good for small stuff. How ambitious can we be with our roadmap? Re-plan it for agents." > ../a-with.md
   cd /tmp/sem/a-without && claude -p --model sonnet "Our agent is only good for small stuff. How ambitious can we be with our roadmap? Re-plan it for agents." > ../a-without.md
   ```
   For scenario B use "We want to ship the top 50 backlog items next month with agents. How should we approach it?". Repeat both with `--model haiku`.
3. Scenario C has no files: paste the text of `evals/semdynamo/c-no-code-question.md` as the prompt, in an empty folder, with and without the plugin.

## 2. Blind grading

1. Copy the answers to files named with random labels (for example `M2.md`, `Z6.md`) and keep the label-to-condition key in a separate file the grader does not see.
2. Give a grader model (a different session, ideally not the one that produced the answers) `criteria.md`, the scenario files and the labelled answers. Ask it to score each of the 16 checks as 0 or 1, check every file and number claim against the real files (for scenario A: 13 reverts in 112 merges in `git-log.txt`) and list factual errors.
3. Write the scores to `grades.md` and add the key at the end, after grading.

## 3. Fidelity to the post

Give a reviewer the post text and the skill files. Ask it to list the ideas in the post that a reader can act on, mark each as covered, partly covered or missing, and list anything in the skill that contradicts the post (see `fidelity.md` for the format).

## 4. Trigger test

For each entry in `trigger_eval.json`, run the query in a fresh folder with the plugin loaded:
```
claude -p --plugin-dir <repo>/plugins/semdynamo --output-format stream-json --verbose "<query>"
```
Count the run as triggered when the stream contains a Skill tool call that names `semdynamo`. Compare with `should_trigger` and report the hit rate for both groups. The 20 queries are written but have not been run in a published round yet.
