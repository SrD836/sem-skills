# How to repeat the semparallax evals

You need the Claude Code CLI and Python 3. Run everything from the repository root. One run per case, as in the published rounds, so expect some spread between runs. The three scenarios are plain text messages (no sample project), so each run needs no working files.

## 1. With and without the skill, graded blind

```
python scripts/run_eval.py semparallax --round 1
```

The script runs each scenario (`a-index-fund-friday.md`, `b-what-to-study.md`, `c-agent-pipeline.md`) on Haiku and Sonnet, once with the plugin loaded and once without, in an empty temporary folder with user settings, CLAUDE.md files and MCP servers switched off. Only the Skill and Read tools are allowed, so the runs can read the skill's reference files but cannot execute its scripts: the scripts are tested separately (section 2). It then sends all twelve answers, with random labels, to a grader model together with `criteria.md` and the scenarios, and writes the raw answers and `grades.md` to `evals/semparallax/round-N/`. The label-to-condition key is printed at the end of `grades.md`, after the scores.

To use the plugin by hand instead:

```
mkdir -p /tmp/sem/a-with /tmp/sem/a-without
cd /tmp/sem/a-with && claude -p --model sonnet --plugin-dir <repo>/plugins/semparallax "Use the semparallax skill for this request. $(cat <repo>/evals/semparallax/a-index-fund-friday.md)" > ../a-with.md
cd /tmp/sem/a-without && claude -p --model sonnet "$(cat <repo>/evals/semparallax/a-index-fund-friday.md)" > ../a-without.md
```

Repeat for the other two scenarios and for `--model haiku`. Give the grader a different session from the one that produced the answers, `criteria.md`, the scenario files, `plugins/semparallax/skills/semparallax/references/evidence.md` and the labelled answers, and ask it to score each of the 14 checks as 0 or 1.

## 2. Scripts

```
python plugins/semparallax/skills/semparallax/scripts/test_scripts.py
python plugins/semparallax/skills/semparallax/scripts/consensus_check.py answers.txt
python plugins/semparallax/skills/semparallax/scripts/context_card.py --example money > me.json
python plugins/semparallax/skills/semparallax/scripts/pick_for_me.py make --question "Recommend one book that will change my life."
python plugins/semparallax/skills/semparallax/scripts/triage.py case.json
python plugins/semparallax/skills/semparallax/scripts/ledger_lint.py ledger.json --report report.md
```

The tests (31) should all pass. Standard library only. About a third of them start a Python process, so on a slow disk or with a virus scanner the whole run can take several minutes.

## 3. Trigger test

For each entry in `trigger_eval.json` (12 that should trigger, 12 that should not), run the query in a fresh folder with the plugin loaded:

```
claude -p --plugin-dir <repo>/plugins/semparallax --output-format stream-json --verbose "<query>"
```

Count a run as triggered when the stream contains a Skill tool call that names `semparallax`. Compare with `should_trigger` and report the hit rate for both groups.

Result, one run per query on Sonnet. With the first description (`trigger_results_first-description.json`) the skill triggered on 5 of the 12 queries that should trigger and on 0 of the 12 that should not. The misses were questions about a post claiming "98% of AIs say X", a repeated trip recommendation, how to verify what an AI said about a pension, two AIs that disagree about a purchase and how many independent opinions several chatbots give. The description was widened to name those cases and shortened to fit the 1,024-character limit; the second run (`trigger_results.json`) triggered 9 of 12 and 0 of 12. The three remaining misses were a question about moving country, the "invented people are all 34" question and the laptop and salesman question. The second run is not independent evidence, because the description was changed after reading the first misses.

## 4. The agents

Results of one run each are in `reviewer-test.md`.

- `agents/semparallax-reviewer.md`: give it a report that says "98% of AIs agree, so go ahead and move the 10,000 euros" with a ledger that has one unopened source. It should return a table with the missing denominator, the voice count and the advice sentence as "blocks delivery", and should not rewrite anything.
- `agents/semparallax-blind-asker.md`: give it a question, a context card and the number 7. It should list 10 distinct options and end with `Pick:` followed by option 7, copied exactly.
