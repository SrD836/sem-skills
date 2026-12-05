<p align="center">
  <img src="https://raw.githubusercontent.com/SrD836/sem-skills/main/assets/skills/semagora.svg" alt="semagora: what it does and how it scored with and without the skill" width="560">
</p>

# semagora

> **Decide whether to sell the robot, charge per completed job or run the service, with the cost per completed job and the volume risk worked out.** In a blind test on a new case written after the last edit, answers with the skill passed 12 of 14 checks (Haiku) and 14 of 14 (Sonnet), against 6 and 6 without it. One case, one run per model ([details](https://github.com/SrD836/sem-skills/blob/main/evals/semagora/README.md)).

**Install:** `/plugin marketplace add SrD836/sem-skills`, then `/plugin install semagora@sem-skills`. Or [download the zip](https://semanalia.com/skills/semagora.zip). Other agents: copy `skills/semagora/` into your skills folder.

**Example.** Webvan paid about 30 dollars to pick and pack a 100-dollar bag and needed that to be 10, a saving of 20. At an average system price of 5 million, that is 250,000 orders before a buyer recovers the price in savings alone. The maker who sells is paid on day one; the operator who buys carries the volume risk. That is the whole tool-versus-service trade in one line. More in the [worked example](https://github.com/SrD836/sem-skills/blob/main/plugins/semagora/skills/semagora/SKILL.md) inside `SKILL.md` and sample inputs in [`examples/`](https://github.com/SrD836/sem-skills/tree/main/plugins/semagora/skills/semagora/examples). Source post: [022-sell-the-robot-or-the-job](https://semanalia.com/posts/022-sell-the-robot-or-the-job/).

**Does it trigger by itself?** With all 21 plugins loaded and Haiku answering, it was invoked in 6 of 6 runs (2 relevant requests, 3 repetitions each; 0 of 6 before the description was rewritten) and in 0 of 3 runs of 1 near-miss request ([results](https://github.com/SrD836/sem-skills/blob/main/evals/semagora/trigger_results.json)). If it does not fire, name it: "use the semagora skill".

Decide how to sell, or how to buy, work done by a robot or an AI agent: sell the tool, charge a fee per completed job, or run the whole service. It screens a market with four tests, computes the cost of one completed job, compares the three models by who carries the volume and the capital, reads a vendor's per-outcome offer, and gates expansion on numbers that repeat across sites.

From the Semanalia post [Sell the robot, or sell the job it does?](https://semanalia.com/posts/022-sell-the-robot-or-the-job/), which checks Jeson Lee's X article "Don't Sell the Robot." (1 December 2026) against primary sources. Lee runs Savant, a venture fund, and says it invests in a company built on this model, so read [EVIDENCE.md](EVIDENCE.md) and the sources, not only this page.

## What is in the box

| Part | What it does |
|---|---|
| `skills/semagora/SKILL.md` | The method, in six modes: screen a market, price a job, compare models, review an offer as a buyer, gate expansion, read a thesis. Ends with a fixed decision memo |
| `skills/semagora/scripts/screen.py` | Scores the four tests (labor, fragmentation, slow incumbents, throughput) with evidence and returns sell, hybrid or operate |
| `skills/semagora/scripts/job_cost.py` | Cost per completed job split into capital and running cost, break-even utilization and a sensitivity table |
| `skills/semagora/scripts/compare_models.py` | Supplier value of selling, charging per job and operating, at planned and stressed volume, with break-even volume and the customer's saving |
| `skills/semagora/scripts/scale_gate.py` | Checks that thresholds written in advance are met at every site, that cost per job repeats and that growth is not outrunning autonomy |
| `agents/semagora-analyst.md` | Subagent that runs the scripts from your numbers and writes the memo |
| `agents/semagora-reviewer.md` | Read-only subagent that recomputes the memo, finds unlabelled assumptions and checks for overreach |
| `commands/assess.md` | `/semagora:assess screen\|cost\|compare\|buy\|gate\|thesis <file or text>` |
| `skills/semagora/references/` | The four tests, pricing formulas, buyer-side contract terms, limits and counterexamples |

The scripts need only Python 3.8 or newer. `python skills/semagora/scripts/test_semagora.py` runs 36 tests. The example files marked ILLUSTRATIVE use invented numbers to show the format; they are not market data.

## Before and after

We tested the method (not the scripts) on three plain-text scenarios: a robot startup that wants to run a cleaning company where demand is fixed, a freight company reading a per-pallet offer, and a board asking to open 12 more sites. One run per case, graded blind on 14 yes/no checks (42 in total).

| | Without the skill | With the skill |
|---|---|---|
| Round 1, Haiku | 29 of 42 | 37 of 42 |
| Round 1, Sonnet | 35 of 42 | 41 of 42 |
| Round 2, Haiku | 31 of 42 | 42 of 42 |
| Round 2, Sonnet | 33 of 42 | 42 of 42 |

Round 1 gave an average gain of 2.7 checks per scenario for Haiku and 2.0 for Sonnet. That was short of the 3 we had set as the bar, so we edited `SKILL.md` once (the decision memo now has lines for the demand test, whose interest is at stake, pilot thresholds and who to ask) and ran round 2, with gains of 3.7 and 3.0. Round 2 is not independent evidence: the edit came from reading round 1's grader notes on the same scenarios, and several of the new memo lines match checks in the criteria, so part of the gain is format compliance. The baselines were already strong on arithmetic; what they skipped was defining the job, naming the interest of the person advising, calling the thesis a hypothesis, writing thresholds before the data and naming a qualified person to ask. Treat the numbers as a sanity check, not a benchmark. Scenarios, criteria and raw answers are in [`evals/semagora`](https://github.com/SrD836/sem-skills/tree/main/evals/semagora).

## Evidence and limits

Every figure about a real company is traced to a source in [EVIDENCE.md](EVIDENCE.md), opened on 2026-12-04. The article this comes from is a thesis by an investor with no operating data of its own; several of its examples differ in the details from the sources (a Webvan cost quoted per order that the source gives per 100-dollar bag, a Waymo operation that uses fleet partners). The thresholds in the scripts for the screen and the gate are rules of thumb of this skill and are labelled as such. Nothing here is investment, legal or business advice, and the scripts forecast nothing.

## Install

**Claude Code**

```
/plugin marketplace add SrD836/sem-skills
/plugin install semagora@sem-skills
```

**Codex, Cursor, Gemini CLI or any agent that reads `SKILL.md`:** copy `skills/semagora/` (with its `references/`, `scripts/` and `examples/` folders) into your agent's skills folder.

**ChatGPT, Claude or Gemini in the browser:** use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/semagora.md). It cannot run scripts, so it does the arithmetic by hand from what you paste.

Then ask: "Should we sell this robot or run the service?" and give it the job, the costs and the volumes.

## License

MIT.
