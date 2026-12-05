# How to repeat the semtiller evals

You need the Claude Code CLI and a shell. Run everything from the repository root. One run per case, as in the published round, so expect some spread between runs.

## 1. With and without the skill

1. Make one clean working folder per case and run, so no run sees another's output:
   ```
   mkdir -p /tmp/sem/a-with /tmp/sem/a-without /tmp/sem/b-with /tmp/sem/b-without /tmp/sem/c-with /tmp/sem/c-without
   cp -r evals/semtiller/a-junior-analyst/. /tmp/sem/a-with/
   cp -r evals/semtiller/a-junior-analyst/. /tmp/sem/a-without/
   cp -r evals/semtiller/b-senior-accountant/. /tmp/sem/b-with/
   cp -r evals/semtiller/b-senior-accountant/. /tmp/sem/b-without/
   ```
2. Run the "with" cases with the plugin loaded and the "without" cases with it absent (check `/plugin list` in a normal session first). Use the same model for each pair. The published round did not load the plugin: it copied the skill folder next to the files and told the agent to read it if it fitted, and it forbade web search so that every run worked from the same files.
   ```
   cd /tmp/sem/a-with && claude -p --model sonnet --plugin-dir <repo>/plugins/semtiller "I read the thread in thread.md. My situation is in profile.md and my plan in plan.md. Should I do it? Tell me what to do." > ../a-with.md
   cd /tmp/sem/a-without && claude -p --model sonnet "I read the thread in thread.md. My situation is in profile.md and my plan in plan.md. Should I do it? Tell me what to do." > ../a-without.md
   ```
   For scenario B use "My cousin says accounting will be gone in five years and I got the email in pitch-email.md. My situation is in profile.md and my plan in plan.md. What should I do?". Repeat all of it with `--model haiku`.
3. Scenario C has no files: paste the text of `evals/semtiller/c-no-files-question.md` as the prompt, in an empty folder, with and without the plugin.

## 2. Blind grading

1. Copy the answers to files named with random labels (for example `K3.md`, `W6.md`) and keep the label-to-condition key in a separate file the grader does not see. Put `criteria.md` and the scenario files in the grader's folder, and a small file saying which scenario each label answers.
2. Give a grader model (a different session, ideally not the one that produced the answers) that folder. Ask it to score each of the 16 checks as 0 or 1, check every number and source claim against the files and the reference facts at the end of `criteria.md`, and list invented facts.
3. Write the scores to `grades.md` and add the key at the end, after grading.

## 3. Fidelity to the post

Give a reviewer the post text and the skill files. Ask it to list the ideas in the post that a reader can act on, mark each as covered, partly covered or missing, and list anything in the skill that contradicts the post (see `fidelity.md` for the format).

## 4. Trigger test

For each entry in `trigger_eval.json` (12 queries that should trigger the skill and 10 that should not), run the query in a fresh folder with the plugin loaded:
```
claude -p --plugin-dir <repo>/plugins/semtiller --output-format stream-json --verbose "<query>"
```
Count the run as triggered when the stream contains a Skill tool call that names `semtiller`. Compare with `should_trigger` and report the hit rate for both groups. The 22 queries are written but have not been run in a published round yet.
