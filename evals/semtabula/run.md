# How to repeat the semtabula evals

You need the Claude Code CLI, Python 3 and a shell. Run everything from the `skills-repo` root. One run per cell (model, condition, scenario), so expect spread between runs. The three scenarios are plain text messages: the notes and memo lines they describe are pasted into the text, so no working files are needed.

What the "with skill" runs can and cannot do: the script allows only the Skill and Read tools, so a "with skill" run can read the skill and its references but cannot run the scripts. The evals therefore test the method (what the skill makes the model ask, check, refuse and propose), not the scripts. The scripts have their own tests (step 4).

## 1. With and without the skill, then blind grading (one command)

```
python scripts/run_eval.py semtabula                 # round 1: Haiku and Sonnet, with and without the skill
python scripts/run_eval.py semtabula --round 2       # after improving SKILL.md, once
```

It runs each scenario in an empty temp folder with user settings, CLAUDE.md files and MCP servers switched off, so the only difference between the two conditions is the plugin. Answers and `grades.md` land in `evals/semtabula/round-N/`. A separate grader scores every answer on the 12 checks of `criteria.md` without knowing which condition produced it; the key is written at the end of `grades.md`.

Round 2 is not independent evidence: the skill was changed after seeing round 1 on the same scenarios.

## 2. By hand, with the CLI

```
mkdir -p /tmp/sem/a-with /tmp/sem/a-without
cd /tmp/sem/a-with    && claude -p --model sonnet --plugin-dir <repo>/plugins/semtabula "$(cat <repo>/evals/semtabula/a-rewrite-decision.md)" > ../a-with.md
cd /tmp/sem/a-without && claude -p --model sonnet "$(cat <repo>/evals/semtabula/a-rewrite-decision.md)" > ../a-without.md
```

Repeat for `b-generated-memo.md` and `c-no-routine.md` and with `--model haiku`. Give the answers random labels, hide the key, and ask a different session to score them against `criteria.md`.

## 3. Trigger test

For each entry in `trigger_eval.json`, run the query in a fresh folder with the plugin loaded:
```
claude -p --plugin-dir <repo>/plugins/semtabula --output-format stream-json --verbose "<query>"
```
Count the run as triggered when the stream contains a Skill tool call that names `semtabula`. Compare with `should_trigger`. The queries are written; they have not been run in a published round.

## 4. Script tests

```
python plugins/semtabula/skills/semtabula/scripts/test_semtabula.py
```
Unit tests for the analysis scripts and the calendar, plus an end-to-end run through the workspace commands (init, freeze, status, a tampered v0 reported with exit code 2) and a check that the shipped example session (`skills/semtabula/examples/pricing-session`) is consistent. On some machines every Python start takes several seconds, so the full run can take a few minutes.
