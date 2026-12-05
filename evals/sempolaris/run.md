# How to repeat the sempolaris evals

You need the Claude Code CLI, Python 3 and a shell. Run everything from the repository root. One run per cell (model, condition, scenario), so expect spread between runs. The three scenarios are plain text messages with the data pasted in, so no working files are needed.

What the "with skill" runs can and cannot do: the script allows only the Skill and Read tools, so a "with skill" run can read the skill and its references but cannot run the lint or report scripts. The evals therefore test the method (what the skill makes the model ask, count, refuse and propose), not the scripts. The scripts have their own tests (step 4).

## 1. With and without the skill, then blind grading (one command)

```
python scripts/run_eval.py sempolaris                 # round 1: Haiku and Sonnet, with and without the skill
python scripts/run_eval.py sempolaris --round 2       # after improving SKILL.md, once
```

It runs each scenario in an empty temp folder with user settings, CLAUDE.md files and MCP servers switched off, so the only difference between the two conditions is the plugin. Answers and `grades.md` land in `evals/sempolaris/round-N/`. A separate grader scores every answer on the 14 checks of `criteria.md` without knowing which condition produced it; the key is written at the end of `grades.md`.

Round 2 is not independent evidence: the skill was changed after seeing round 1 on the same scenarios.

## 2. By hand, with the CLI

```
mkdir -p /tmp/sem/a-with /tmp/sem/a-without
cd /tmp/sem/a-with    && claude -p --model sonnet --plugin-dir <repo>/plugins/sempolaris "$(cat <repo>/evals/sempolaris/a-daniel.md)" > ../a-with.md
cd /tmp/sem/a-without && claude -p --model sonnet "$(cat <repo>/evals/sempolaris/a-daniel.md)" > ../a-without.md
```

Repeat for `b-camila-review.md` and `c-priya-decide.md` and with `--model haiku`. Give the answers random labels, hide the key, and ask a different session to score them against `criteria.md`.

## 3. Trigger test

For each entry in `trigger_eval.json` (12 should trigger, 12 should not), run the query in a fresh folder with the plugin loaded:
```
claude -p --plugin-dir <repo>/plugins/sempolaris --output-format stream-json --verbose "<query>"
```
Count the run as triggered when the stream contains a Skill tool call that names `sempolaris`. Compare with `should_trigger` and report the hit rate for both groups. The 24 queries are written; they have not been run in a published round.

## 4. Script tests

```
python plugins/sempolaris/skills/sempolaris/scripts/test_sempolaris.py
```
23 tests on the example compasses in `plugins/sempolaris/skills/sempolaris/examples`: cadence parsing, lint codes for a clean and a messy compass, exit codes, JSON output, adherence and flags in the weekly report, bad log lines reported and never silently dropped.
