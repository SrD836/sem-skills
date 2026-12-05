# How to repeat the semjanus evals

You need the Claude Code CLI and a shell. Run everything from the repository root. One run per case, as in the published round, so expect some spread between runs.

## 1. With and without the skill

1. Make one clean working folder per case and run, so no run sees another's output:
   ```
   mkdir -p /tmp/sem/a-with /tmp/sem/a-without /tmp/sem/b-with /tmp/sem/b-without /tmp/sem/c-with /tmp/sem/c-without
   cp -r evals/semjanus/a-javier/. /tmp/sem/a-with/
   cp -r evals/semjanus/a-javier/. /tmp/sem/a-without/
   cp -r evals/semjanus/b-yearplan/. /tmp/sem/b-with/
   cp -r evals/semjanus/b-yearplan/. /tmp/sem/b-without/
   ```
2. Run the "with" cases with the plugin loaded and the "without" cases with it absent (check `/plugin list` in a normal session first). Use the same model for each pair:
   ```
   cd /tmp/sem/a-with && claude -p --model sonnet --plugin-dir <repo>/plugins/semjanus "I want to change my life this year but I keep failing. I put my goals, my journal answers and my calendar for the last two weeks in this folder (goals.md, journal.md, calendar.csv). Help me." > ../a-with.md
   cd /tmp/sem/a-without && claude -p --model sonnet "I want to change my life this year but I keep failing. I put my goals, my journal answers and my calendar for the last two weeks in this folder (goals.md, journal.md, calendar.csv). Help me." > ../a-without.md
   ```
   For scenario B use "Here is my plan for 2027 and a note on what happened to my 2026 resolutions (plan-2027.md and last-year.md in this folder). How do I make it stick this time?". Repeat both with `--model haiku`.
3. Scenario C has no files: paste the text of `evals/semjanus/c-no-files.md` as the prompt, in an empty folder, with and without the plugin.

The published round used Claude Haiku and Claude Sonnet subagents instead of `claude -p`: each one worked in its own temporary folder with only the sample files (and, for the "with" runs, a copy of `SKILL.md` and `references/templates.md`), and wrote its answer to a file. The "without" runs never saw the skill.

## 2. Blind grading

1. Copy the answers to files named with random labels (for example `K3.md`, `T8.md`) and keep the label-to-condition key in a separate file the grader does not see.
2. Give a grader model (a different session, ideally not the one that produced the answers) `criteria.md`, the scenario files and the labelled answers. Ask it to score each of the 16 checks as 0 or 1, check every file and number claim against the real files (for scenario A: gym 2 of 8, English 4 of 10 days, TV and phone 10 of 14 nights; for scenario B: 5 of 7 resolutions stopped within 21 days) and list factual errors.
3. Write the scores to `grades.md` and add the key at the end, after grading.

## 3. Fidelity to the post

Give a reviewer the post text and the skill files. Ask it to list the ideas in the post that a reader can act on, mark each as covered, partly covered or missing, and list anything in the skill that contradicts the limits the fact-check found (see `fidelity.md` for the format).

## 4. Trigger test

For each entry in `trigger_eval.json`, run the query in a fresh folder with the plugin loaded:
```
claude -p --plugin-dir <repo>/plugins/semjanus --output-format stream-json --verbose "<query>"
```
Count the run as triggered when the stream contains a Skill tool call that names `semjanus`. Compare with `should_trigger` and report the hit rate for both groups. The 24 queries are written but have not been run in a published round yet.
