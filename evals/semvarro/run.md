# How to repeat the semvarro evals

You need the Claude Code CLI, Python 3 and a shell. Run everything from the repository root. One run per cell (model, condition, scenario), so expect spread between runs. The three scenarios are plain text messages: the knowledge folders and logs they describe are pasted into the text, so no working files are needed.

What the "with skill" runs can and cannot do: the script allows only the Skill and Read tools, so a "with skill" run can read the skill and its references but cannot run the scripts or start the subagents. The evals therefore test the method (what the skill makes the model ask, check, refuse and propose), not the scripts and not the agents. The scripts have their own tests (step 4); the subagents had a one-off smoke test by hand (step 5).

## 1. With and without the skill, then blind grading (one command)

```
python scripts/run_eval.py semvarro                 # round 1: Haiku and Sonnet, with and without the skill
python scripts/run_eval.py semvarro --round 2       # after improving SKILL.md, once
```

It runs each scenario in an empty temp folder with user settings, CLAUDE.md files and MCP servers switched off, so the only difference between the two conditions is the plugin. Answers and `grades.md` land in `evals/semvarro/round-N/`. A separate grader scores every answer on the 14 checks of `criteria.md` without knowing which condition produced it; the key is written at the end of `grades.md`.

Round 2 is not independent evidence: the skill was changed after seeing round 1 on the same scenarios.

## 2. By hand, with the CLI

```
mkdir -p /tmp/sem/a-with /tmp/sem/a-without
cd /tmp/sem/a-with    && claude -p --model sonnet --plugin-dir <repo>/plugins/semvarro "$(cat <repo>/evals/semvarro/a-weekly-report-mess.md)" > ../a-with.md
cd /tmp/sem/a-without && claude -p --model sonnet "$(cat <repo>/evals/semvarro/a-weekly-report-mess.md)" > ../a-without.md
```

Repeat for `b-support-team-design.md` and `c-vendor-pitch.md` and with `--model haiku`. Give the answers random labels, hide the key, and ask a different session to score them against `criteria.md`.

## 3. Trigger test

For each entry in `trigger_eval.json`, run the query in a fresh folder with the plugin loaded:
```
claude -p --plugin-dir <repo>/plugins/semvarro --output-format stream-json --verbose "<query>"
```
Count the run as triggered when the stream contains a Skill tool call that names `semvarro`. Compare with `should_trigger` and report the hit rate for both groups. The queries are written; they have not been run in a published round.

## 4. Script tests

```
python plugins/semvarro/skills/semvarro/scripts/test_semvarro.py
```
Tests on the sample in `plugins/semvarro/skills/semvarro/examples/revenue-report`: audit findings, a secret that is never printed, flag validation (evidence rule, secret refusal, per-run limit, duplicates), the curator queue lanes, a delta applier that leaves its input byte-identical and refuses rewrites and unsafe text, and loop metrics. Each test is run in-process; one test starts real command lines.

## 5. The agents

The subagents are not part of the scored runs. On 2026-12-04 each was run once by a general-purpose agent that followed its definition on the sample folder (curator: 1 applied, 3 parked, the tainted flag left alone; reviewer: ACCEPT WITH CHANGES; scout: 5 flags with evidence). Their feedback changed the definitions (an unrecorded approver in the changelog, how to read earlier fixes, what "run" means in a drill, no choosing by date). One run each is a smoke test, not an evaluation. To repeat it by hand, from the repository root:

1. `semvarro-scout`: give it `plugins/semvarro/skills/semvarro/examples/revenue-report/knowledge` and three tasks; it should raise flags with evidence and stay under the cap (10 in a drill, 5 in production).
2. `semvarro-curator`: give it the same folder, `flags.jsonl` and a new output folder; it should leave the tainted flag alone and write deltas that `apply_delta.py` accepts.
3. `semvarro-reviewer`: give it the output folder and the old folder; it should accept a clean result and reject one where a domain change has no approver.
