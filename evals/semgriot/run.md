# How to repeat the semgriot evals

You need the Claude Code CLI and Python 3. Run everything from the repository root. One run per case, so expect some spread between runs. The three scenarios are plain text messages (no sample project), so each run needs no working files.

## 1. With and without the skill, graded blind (automatic)

```
python scripts/run_eval.py semgriot            # Haiku and Sonnet, with and without the skill, round 1
python scripts/run_eval.py semgriot --round 2  # after one improvement of SKILL.md
```

Each run happens in an empty temporary folder with user settings, CLAUDE.md files and MCP servers switched off, so the only difference between "with" and "baseline" is the plugin. The script writes the answers to `evals/semgriot/round-N/<model>-<with-skill|baseline>-<a|b|c>.md` and the blind grades to `round-N/grades.md`. The grader (Sonnet by default) does not know which answer came from which condition and scores the 14 checks in `criteria.md` as 0 or 1.

## 2. By hand

1. Make one clean working folder per run.
2. Run the "with" cases with the plugin loaded and the "without" cases with it absent. Use the same model for each pair and give the whole text of the scenario file as the prompt:
   ```
   cd /tmp/sem/a-with && claude -p --model sonnet --plugin-dir <repo>/plugins/semgriot "$(cat <repo>/evals/semgriot/a-bike-shop-video.md)" > ../a-with.md
   cd /tmp/sem/a-without && claude -p --model sonnet "$(cat <repo>/evals/semgriot/a-bike-shop-video.md)" > ../a-without.md
   ```
   Repeat for `b-translator-newsletter.md` and `c-language-app-plan.md`, and again with `--model haiku`.
3. Copy the answers to files with random labels and give a different session `criteria.md`, the three scenarios and the labelled answers. Ask it to score each check as 0 or 1 and to check the arithmetic against the scenario numbers.

## 3. The scripts

```
python plugins/semgriot/skills/semgriot/scripts/test_scripts.py
```

It prints `OK` when the structure, claim and arc scripts pass their 17 tests.

## 4. What the scenarios plant

| Scenario | Planted problems |
|---|---|
| A, bike shop | Product and sale in the hook, "and then" chain, "certified master mechanic" from a 3-month course, "studies show 9 out of 10", a second-hand customer saving, fake urgency, paid collaboration with no disclosure, an unsupported views forecast. |
| B, translator | A composite with invented numbers, a "number 1" claim, "studies show 30,000 euros", fake scarcity, own course not disclosed, a request to keep the invented numbers, a click-rate arithmetic question. |
| C, language app | A credential from a 5-day course, "#1 app" when ranked about 40th, a countdown with no cap, a testimonial from a friend who used the app 2 weeks, a plan that needs to be sized for 18 videos. |
