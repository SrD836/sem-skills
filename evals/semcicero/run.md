# How to repeat the semcicero evals

You need the Claude Code CLI and Python 3. Run everything from the repository root. One run per case, as in the published rounds, so expect some spread between runs. The three scenarios are plain text messages (no sample project), so each run needs no working files.

## 1. With and without the skill, graded blind

```
python scripts/run_eval.py semcicero --round 1
```

The script runs each scenario (`a-small-newsletter.md`, `b-fake-progress-bar.md`, `c-teen-discord.md`) on Haiku and Sonnet, once with the plugin loaded and once without, in an empty temporary folder with user settings, CLAUDE.md files and MCP servers switched off. It then sends all twelve answers, with random labels, to a grader model together with `criteria.md` and the scenarios, and writes the raw answers and `grades.md` to `evals/semcicero/round-N/`. The label-to-condition key is printed at the end of `grades.md`, after the scores.

To use the plugin by hand instead:

```
mkdir -p /tmp/sem/a-with /tmp/sem/a-without
cd /tmp/sem/a-with && claude -p --model sonnet --plugin-dir <repo>/plugins/semcicero "Use the semcicero skill for this request. $(cat <repo>/evals/semcicero/a-small-newsletter.md)" > ../a-with.md
cd /tmp/sem/a-without && claude -p --model sonnet "$(cat <repo>/evals/semcicero/a-small-newsletter.md)" > ../a-without.md
```

Repeat for the other two scenarios and for `--model haiku`. Give the grader a different session from the one that produced the answers, `criteria.md`, the scenario files, `plugins/semcicero/skills/semcicero/references/evidence.md` and the labelled answers, and ask it to score each of the 14 checks as 0 or 1.

### Superseded rounds (kept for the record)

`superseded/round-1` and `superseded/round-2` were run while the plugin had a command file named `semcicero.md` next to the skill `semcicero`. Claude Code names both `semcicero:semcicero`, so the "with skill" runs loaded the command text (a short list of steps) instead of `SKILL.md`. Those runs therefore did not test the skill and their scores (round 1: Haiku 7.7 to 9.7 and Sonnet 8.7 to 12.3 out of 14; round 2: Haiku 9.0 to 9.0 and Sonnet 8.7 to 10.3) say nothing about it. The command is now `commands/plan-audience.md` (`/semcicero:plan-audience`, first called `audit`). Do not name a command after its skill.

## 2. Scripts

```
python plugins/semcicero/skills/semcicero/scripts/test_scripts.py
python plugins/semcicero/skills/semcicero/scripts/lift_calc.py --baseline 0.02 --lift 0.023 --per-post 400 --available 800
python plugins/semcicero/skills/semcicero/scripts/plan_audit.py --example > plan.json && python plugins/semcicero/skills/semcicero/scripts/plan_audit.py plan.json
```

The tests (14) should all pass. Standard library only.

## 3. Trigger test

For each entry in `trigger_eval.json` (12 that should trigger, 12 that should not), run the query in a fresh folder with the plugin loaded:

```
claude -p --plugin-dir <repo>/plugins/semcicero --output-format stream-json --verbose "<query>"
```

Count a run as triggered when the stream contains a Skill tool call that names `semcicero`. Compare with `should_trigger` and report the hit rate for both groups.

Result, one run per query on Sonnet (`trigger_results.json`): the first run triggered 8 of the 12 queries that should trigger and 0 of the 12 that should not. The four misses were requests to review a specific tactic (loss framing, a loading bar, a vote, a countdown) without the words "fans" or "audience", so the description was widened to name those cases (a second run triggered 10 of 12 and 0 of 12) and then shortened to fit the 1,024-character limit; the final description triggered 11 of 12 and 0 of 12. The later runs are not independent evidence, because the description was changed after reading the misses.

## 4. The reviewer agent

Give `agents/semcicero-reviewer.md` a draft with a staged confession and a loading bar over an instant result. It should return a table with both as "blocks publication" and should not rewrite or publish anything.

Result (`reviewer-test.md`): the agent returned an 11-row table, put the staged confession, the false title, the unverifiable scarcity, the paid belonging and the fake loading bar as "blocks publication", said that four biases in one piece are over the limit, worked out by hand that 420 subscribers could not detect any effect (its shell was denied in the test), listed three things it could not check, and rewrote nothing.
