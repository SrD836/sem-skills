<p align="center">
  <img src="https://github.com/SrD836/sem-skills/blob/main/assets/covers/semhall.svg?raw=true" alt="semhall: what stays scarce when code costs nothing" width="720">
</p>

# semhall

> **What you get:** a one-page exposure sheet for a software or subscription business, with every number shown: a seven-axis score, the seat squeeze, what lock-in is worth, margins after AI costs, a fact-check of "software is dead" claims and dated tripwires. In our latest test (round 2, four cases) it passed 42 (Haiku) and 46 (Sonnet) of 56 checks with the skill against 4 and 8 without.

**Install** (Claude Code):

```
/plugin marketplace add SrD836/sem-skills
/plugin install semhall@sem-skills
```

Or [download the zip](https://semanalia.com/skills/semhall.zip), or use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/semhall.md) in a browser. From the Semanalia post [Is Software Really Starving to Death?](https://semanalia.com/posts/012-software-starving-to-death/).

**Example**

Input: "We sell a 30 dollar per seat helpdesk tool: 200 customers, 10 seats each. A sample of 20 tickets showed agents could handle 8. Moving off us takes about 6 person-days and an AI could do half. Two big platforms bundle a free answering agent..."

> **Exposure: 70.0 / 100 (high), coverage 7 of 7. Biggest driver: seats.**
>
> | Axis | Input (your data) | Score | Points |
> |---|---|---|---|
> | Seats | 100 % per seat x 40 % of time agents can do = 40 % of revenue | 3 | 11.25 |
> | Lock-in | 6 days x (1 - 50 %) = 3.0 days | 3 | 11.25 |
> | Build | 20 person-weeks (a rival's claim, not tested) | 2 | 10.0 |
>
> One step better on build cost would cut the score by 5.0 points, the most of any axis. Heuristic, not investment advice.

Audit how exposed a software or subscription business is to AI and turn it into a one-page exposure sheet with numbers. It scores seven axes (cost to rebuild, lock-in once an AI does the migration, per-seat revenue, dependence on screens, dependence on gatekeepers, how close the big platforms are, and what is protected), works out the seat squeeze, what lock-in is worth per month, the margin after AI running costs and the revenue-times-multiple arithmetic at your own multiples, checks the claims of a "software is dead" essay against sources, names what stays scarce and sets dated tripwires.

![semhall skill card](https://github.com/SrD836/sem-skills/blob/main/assets/skills/semhall.svg?raw=true)

From the Semanalia post [Is Software Really Starving to Death?](https://semanalia.com/posts/012-software-starving-to-death/), which reads and fact-checks Andrew Wilkinson's article "Software Ate the World. Now It's Starving to Death." (X, 30 November 2026). Wilkinson, co-founder of the holding company Tiny, argues that AI will make software as cheap as aluminium foil and that margin moves to cheap compute, physical assets, proprietary networks and distribution without a gatekeeper. The fact-check found that the shutdowns, the share-price falls and the move toward per-outcome pricing are real, and that several figures do not add up (Adobe is worth about 85 billion dollars, not 200; "two thirds" of Chegg's staff; "over half" of coding spend for one product; Excel in 8 seconds is a straight line from a single run). This skill turns the useful question, "what stays scarce here?", into a procedure with numbers.

It is named after Charles Martin Hall, who in 1886 found a way to make aluminium cheaply and turned a royal luxury into foil.

## What it does

1. **Scores seven axes** from numbers you can measure, with weights and cut-offs written down, and says which axes were not measured. Fewer than five measured gives a range, not a band.
2. **Works out the seat squeeze.** Revenue per customer before and after agents take over part of the seat work, the blended effect with partial adoption, and the price per agent or per task that holds revenue flat.
3. **Prices lock-in.** What it costs a customer to leave, the payback of leaving, and the monthly "umbrella" the vendor can charge above the alternative, today and when an AI does part of the migration.
4. **Stresses margins.** Gross and operating margin after a price cut, lost volume and AI running costs; revenue times the multiples you supply, as arithmetic, never as a price target.
5. **Fact-checks the story.** A ledger of the checkable sentences in an essay, each marked supported, partly supported, unsupported or not checked with a dated source, and a check of "X times faster every year" lines.
6. **Names what stays scarce** for this business, with a test of a day or less for each candidate.
7. **Sets tripwires**: metrics, numeric thresholds, dates and owners.
8. **Runs inside a system of agents**: a collector and analyst that fill an input file with a source and a date for every number, a reviewer on a different model, and hand-offs that a later run can compare.

## What is in the plugin

| Part | What it is |
|---|---|
| `skills/semhall/SKILL.md` | The method in 9 phases with a fixed answer skeleton |
| `skills/semhall/references/` | `scorecard.md` (axes, thresholds, how to measure, cheapest tests), `evidence.md` (every figure with source), `claims.md` (what holds up in the essay), `worksheets.md` (input file and sheet), `agent-systems.md` (roles and hand-offs), `allowed_figures.txt` |
| `skills/semhall/scripts/` | Python, standard library only, tested: `exposure_score.py`, `seat_squeeze.py`, `switch_calc.py`, `margin_stress.py`, `trend_calc.py`, `claims_ledger.py`, `plan_lint.py`, `test_scripts.py` |
| `agents/` | `semhall-analyst` (collects inputs, runs the scripts, drafts the sheet) and `semhall-reviewer` (read-only review of the finished sheet) |
| `commands/exposure.md` | `/semhall:exposure <what to audit, a business.json, an essay or a sheet>` |

## Before and after

We tested it on three requests (a helpdesk founder with per-seat revenue and a thread of claims, a buyer weighing a dental-software business with four lines from the essay, and a holding company designing an agent pipeline with an instruction hidden in a pricing page), with Claude Haiku and Claude Sonnet, graded blind on 14 checks per answer, one run per case. Totals are checks passed out of 42 (3 cases x 14), without the skill and then with it.

| Model | Without the skill | With the skill |
|---|---|---|
| Haiku | 7 of 42 | 32 of 42 |
| Sonnet | 10 of 42 | 31 of 42 |

Without the skill both models gave sensible general advice but skipped most of what the checks ask for: a scored scorecard, the lock-in umbrella, the margin arithmetic with the stated formula, claims marked against sources, dated tripwires and a reviewer. Three of the six baseline answers also gave a buy, sell or keep verdict, which the skill refuses to give. These are the results of round 1 (a second round with a fourth case was run on 5 December 2026: Haiku 42 of 56 with the skill and 4 without, Sonnet 46 and 8; see the evals folder), run after the command was named `exposure` so that it does not hide the skill; nothing was changed in the skill after the run. The with-skill answers lost points for calling a figure "invented" when it is in the skill's `evidence.md` but not in the grader's shorter list of allowed facts, and for judgement calls on single axes (for example a platform proximity of 3 instead of 2). One run per cell, the grader is a model, and the three cases were written by the author of the skill, so treat the numbers as a sanity check, not a benchmark. The scripts have their own self-test (`python skills/semhall/scripts/test_scripts.py`).

## Install

**Claude Code**

```
/plugin marketplace add SrD836/sem-skills
/plugin install semhall@sem-skills
```

**Codex, Cursor, Gemini CLI or any agent that reads `SKILL.md`:** copy `skills/semhall/` (with `references/` and `scripts/`) into your agent's skills folder.

**ChatGPT, Claude or Gemini in the browser:** use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/semhall.md).

Then ask: "How exposed is my SaaS to AI agents? Here are my numbers", "What happens to our revenue if agents do half the seat work?", "Does this essay about software being dead hold up?" or run `/semhall:exposure my product`.

## Limits

- It works from what you tell it. It cannot see your billing, CRM, contracts or a competitor's code, and it asks when an input is missing.
- The seven axes and their weights are one reasonable design by the author, not a validated model. Two good analysts could choose differently. The sheet shows every input so you can argue with it.
- The score ranks what a model depends on; it is not a probability that a business fails, and it does not measure management, cash, signed contracts or the price paid for a business.
- Public figures change monthly. Each one in [EVIDENCE.md](EVIDENCE.md) has a date; re-check after 90 days.
- It does not give investment, legal, tax or accounting advice, price targets or valuations. Anything that changes a price, cancels a contract or contacts a customer stays a draft for you to approve.

## Inspired by

- [Superpowers](https://github.com/obra/superpowers) (MIT): skills as ordered phases with a fixed output, and "evidence before assertions" as a rule.
- Queueing and unit-economics arithmetic that anyone can recompute; nothing was copied from a project or a paper.

No text or code was copied from these projects.

## Evidence

Every claim and figure the skill uses, with its source, how it was read and what it does not show, is in [EVIDENCE.md](EVIDENCE.md). The short version: the public data support the parts (the drop in Stack Overflow questions, share prices and multiples, published per-outcome pricing, an Excel clone built in about 50 hours at about 11,700 dollars of API usage). They do not test the scorecard as a whole.

## Sources

Andrew Wilkinson, "Software Ate the World. Now It's Starving to Death." (X, 30 November 2026); Stack Exchange API; The Batch; CNBC; Jamin Ball (Clouded Judgement); Meritech; Damodaran (NYU Stern); Kyle Poyar (Growth Unhinged); Intercom, Salesforce and Zendesk pricing pages; SEC filing of Chegg; CNN; TechCrunch; Inc42; Menlo Ventures; PhotoCraft repository and press coverage; Matthew Berman (Forward Future); METR; Skift; Tiny press release of 13 May 2026; USGS Mineral Commodity Summaries 2026; Marc Andreessen (a16z, 2011).

License: MIT · Author: Semanalia
