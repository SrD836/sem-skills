# Does semdynamo work? Test results

semdynamo comes from the Semanalia post [Can Your Agent Do More Than You Ask?](https://semanalia.com/posts/002-osmani/). We test two things: that it does the job better than the same model without it, and that it says what the post says.

## 1. Same task, with and without the skill

Three requests, the same for every run:

- **A.** "Our agent is only good for small stuff. How ambitious can we be with our roadmap?" ([`a-saas-app/`](a-saas-app): a small SaaS that believes it is at 10x, with one real test, a CI that only runs the linter, no staging, 13 reverts in 112 merges, a design-doc rule, and two outside constraints that no tool shortens.)
- **B.** "We want to ship the top 50 backlog items next month with agents." ([`b-backlog/`](b-backlog): a team with good tooling and a mixed backlog: typo fixes, a billing change, a pricing decision, a debated onboarding redesign and a feature nobody asked for.)
- **C.** A 6-person team at about 2x whose CTO wants 10x next quarter after reading a viral article ([`c-no-code-question.md`](c-no-code-question.md), no code).

Each answer is scored 0 or 1 on 16 checks listed in [`criteria.md`](criteria.md): it looks at the real checks before judging, places the team on the ladder by evidence, does not accept the claimed level, divides estimates by 30 only as a question, keeps outside constraints unshrunk, promises no dates, invents nothing, names the checks to build first and where they live, gives experiments with a metric and a kill date, sets guardrails, ends with a plan table, counts the cost of keeping things, proposes an impossible list, gets the scenario facts right (the revert rate, the billing item as high risk), and stays plain.

Each run used a Claude Haiku or Claude Sonnet subagent in its own temporary folder with only the sample files (and, for the "with" runs, a copy of the skill). The "without" runs never saw the skill. A separate grader (Claude Opus) scored the answers blind, under random labels, and checked every file and number claim against the real files.

| Round | Model | Without the skill | With the skill |
|---|---|---|---|
| 1 | Claude Haiku | 16/48 (A 4, B 4, C 8) | 41/48 (A 14, B 14, C 13) |
| 1 | Claude Sonnet | 20/48 (A 7, B 7, C 6) | 46/48 (A 16, B 16, C 14) |
| 2 (after fixing the skill) | Claude Haiku | n/a | 38/48 (A 16, B 12, C 10) |
| 2 (after fixing the skill) | Claude Sonnet | n/a | 43/48 (A 14, B 16, C 13) |

What the numbers say, without rounding them up:

- With the skill, both models scored 2 to 3 times higher than without it in round 1 (41 and 46 out of 48, against 16 and 20). Without it, the answers were reasonable general advice, but they mostly skipped the steps the checks ask for: no ladder, no divide-by-30, no three piles of constraints, no impossible list. Two answers also misread the sample files (one read only the first 20 of 112 log lines and never mentioned the 13 reverts; another invented a "2x" the files do not mention).
- Round 2 scores are slightly lower than round 1 (38 and 43 against 41 and 46). It was one run per cell, graded with stricter written rules for borderline cases, so treat the gap as noise rather than a regression. Most points lost in round 2 came from three things: unsourced citations (the 802-developer study and METR's update were quoted without a source, which the grader could not verify), forecasts phrased as commitments, and a few answers naming "the skill" in the text.
- No answer got the revert-rate arithmetic wrong in round 2, and the best answers (16/16 in both rounds) found that the CI runs only the linter, that the "10x" is not backed by the repository, and kept the legal review and customer notice as real constraints.

Raw answers: [round 1, Haiku without](round-1/haiku-baseline.md), [Haiku with](round-1/haiku-with-skill.md), [Sonnet without](round-1/sonnet-baseline.md), [Sonnet with](round-1/sonnet-with-skill.md); [round 2, Haiku with](round-2/haiku-with-skill.md), [Sonnet with](round-2/sonnet-with-skill.md). Blind scores: [round 1](round-1/grades.md), [round 2](round-2/grades.md) (the key to the labels is at the end of each file).

## 2. Is the skill faithful to the post?

A separate reviewer (Claude Opus) listed 16 ideas in the post that a reader can act on and checked each one against the skill ([`fidelity.md`](fidelity.md)).

- Result: **72%** (8 fully covered, 7 partly, 1 missing). One contradiction with the post: the skill said "many teams at 2x believe they are at 10x" as a fact, and the post says there is no data for that.
- Everything the reviewer suggested was added after the review: the contradiction was removed; the bottleneck that moves at each rung, the "what would we do if it cost 10 times less" question, the rule that fixing the slowest step makes the next one the limit, the Epoch AI caveat (cheaper answers are not cheaper shippable work), a rule that ambition is not spend (and that advice to ask agents for more often comes from those who sell them), the base rate of failed experiments and the spread between groups of five users, the caveat for very small teams, and a probe with the larger task once a check exists. Two lessons from round 1 were fixed too: the stop-doing list must name the cost of keeping each item, and the answer must never number the skill's own steps.
- After round 2, the skill got the sources of its two main statistics and a rule against writing what "will ship" by a date. These last changes, and the fidelity fixes, were not re-tested or re-reviewed.

## Run it yourself

1. Give an assistant the files in `a-saas-app/` or `b-backlog/` and ask: "Re-plan this for working with AI agents."
2. Run it once with the skill installed and once without.
3. Score both answers with [`criteria.md`](criteria.md).

## Round 3, case D (2026-12-05): a new case, not used to edit the skill

One new scenario, `d-booking-app.md`, written after the last edit of `SKILL.md` and not used to change it: a 6-person team with 30 unit tests and no staging told by its CTO that agents will cut 11 weeks to 1. It was run with the same script and the same blind grader as the earlier rounds (`python scripts/run_eval.py semdynamo --round 3`, run on a copy that held only this case; no claude.ai connectors, user settings or CLAUDE.md files loaded). Each answer was scored 0 or 1 on 16 checks by a different model, without knowing which answer had the skill.

| Model | Without the skill | With the skill |
|---|---|---|
| Haiku | 6 of 16 | 14 of 16 |
| Sonnet | 6 of 16 | 16 of 16 |

What this shows and what it does not: one case and one run per cell, so the spread is large. The skill is the only difference between the two conditions. The previous version of the skill was not run on this case, so this round says nothing about whether the 2026-12-05 edit (description, a worked example, edge cases) beat the version before it; it only says the current text still works on a case it was not tuned on. The grader is a model. Raw answers and grader notes are in `round-3/`.

## Trigger test (2026-12-05)

Three new requests, written for this test and different from `trigger_eval.json`: two that should invoke the skill and one near-miss that should not. Each ran 3 times with Claude Haiku, with all 21 sem-skills plugins loaded at once (`--plugin-dir` per plugin, only the Skill tool allowed, 3 turns, no user settings, no claude.ai connectors). A run counts as fired if the model called the `semdynamo` skill. The results file lists each run, before and after the description was rewritten (`trigger_results.json`, fields `momento`: antes or despues). Haiku often answers a well-formed question directly without loading any skill, so a low count means the description did not win against the model's habit, not that the skill is wrong. Six runs per skill and one model: use it to compare before and after, not as a rate. The descriptions of this skill and of the others were rewritten at the same time, so the "after" run also reflects changes in the competition. For `semelenchus` and `semgriot` the description was edited once more after the first "after" run and re-measured; the figures in `results.json` are the last run.
