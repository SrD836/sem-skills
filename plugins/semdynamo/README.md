<p align="center">
  <img src="https://raw.githubusercontent.com/SrD836/sem-skills/main/assets/skills/semdynamo.svg" alt="semdynamo: what it does and how it scored with and without the skill" width="560">
</p>

# semdynamo

> **Re-plan a roadmap, backlog or estimate for AI coding agents from the checks your project really has.** In a blind test on a new case written after the last edit, answers with the skill passed 14 of 16 checks (Haiku) and 16 of 16 (Sonnet), against 6 and 6 without it. One case, one run per model ([details](https://github.com/SrD836/sem-skills/blob/main/evals/semdynamo/README.md)).

**Install:** `/plugin marketplace add SrD836/sem-skills`, then `/plugin install semdynamo@sem-skills`. Or [download the zip](https://semanalia.com/skills/semdynamo.zip). Other agents: copy `skills/semdynamo/` into your skills folder.

**Example.** A small SaaS says it is at 10x, but CI runs only the linter and there is one test. It is placed on the 2x rung, each backlog item is divided by 30 and sorted by what blocks it, and the first fix is to run the tests in CI. More in the [worked example](https://github.com/SrD836/sem-skills/blob/main/plugins/semdynamo/skills/semdynamo/SKILL.md) inside `SKILL.md` and a [real case](https://github.com/SrD836/sem-skills/tree/main/examples/semdynamo). Source post: [002-osmani](https://semanalia.com/posts/002-osmani/).

**Does it trigger by itself?** With all 21 plugins loaded and Haiku answering, it was invoked in 6 of 6 runs (2 relevant requests, 3 repetitions each; 4 of 6 before the description was rewritten) and in 0 of 3 runs of 1 near-miss request ([results](https://github.com/SrD836/sem-skills/blob/main/evals/semdynamo/trigger_results.json)). If it does not fire, name it: "use the semdynamo skill".

Re-plan a roadmap, backlog or estimate for AI coding agents, and build the checks before you ask for more. It measures what verification your project really has (tests, CI, previews, flags, revert history), places your team on the 2x / 5x / 10x / 100x ladder by evidence, and tells you what blocks each item and what to build first.

From the Semanalia post [Can Your Agent Do More Than You Ask?](https://semanalia.com/posts/002-osmani/), which reads and fact-checks Addy Osmani's article "Your Ambition is your Agent's Bottleneck". The article's idea is that the job you give an agent is the ceiling of what you discover about it. The fact-check found that the idea holds, with one condition: raise the target only as fast as your checks can keep up. This skill is that condition turned into a procedure.

## What it does

1. **Inventory the checks.** Looks for tests, CI, previews, feature flags, telemetry, written specs and the revert rate in git history.
2. **Place the team.** Puts you on the ladder by what is present, not by what you say, and lists what is missing for the next rung.
3. **Re-examine the plan.** For each item: would we plan this today? Divide the estimate by 30 only to ask what would have to be true, and sort the answers into real, inherited and verification constraints.
4. **Triage the backlog** by risk and ease of verifying.
5. **Turn debates into experiments** with a metric, a threshold and a kill date.
6. **Build the checks first,** then set guardrails (revert rate and two more signals) and start an `IMPOSSIBLE.md`.
7. **Report** with a fixed structure and a plan table.

With no code, it asks four questions and gives a plain plan.

## Before and after

We tested it (one run per case, so treat the numbers as a sanity check, not a benchmark) on two sample projects and one question with no code, with Claude Haiku and Claude Sonnet, graded blind on 16 checks per answer. Without the skill the models gave reasonable general advice but skipped most of the checks: 16 and 20 points out of 48. With it they scored 41 and 46 out of 48: they looked at what the project really verifies, placed the team on the ladder by evidence, kept legal and customer constraints unshrunk and ended with a plan table. A second round after small fixes scored 38 and 43, which we read as noise. The sample projects, the checks, the raw answers and the scores are in [`evals/semdynamo`](https://github.com/SrD836/sem-skills/blob/main/evals/semdynamo/README.md); a worked case is in [`examples/semdynamo`](https://github.com/SrD836/sem-skills/blob/main/examples/semdynamo/README.md).

## Evidence

Every claim, figure and rule that a reader could doubt is traced to a primary source in [EVIDENCE.md](EVIDENCE.md), checked on 2026-12-03, with what the evidence does not show. The ladder and the "divide by 30" exercise come from one essay and are expert opinion; the studies support the "check before you stretch" parts. The strongest sources:

- DORA, State of AI-assisted Software Development 2025: AI as an amplifier, higher throughput with lower delivery stability unless the checks are strong.
- He et al., arXiv 2607.01904 (802 developers, 196,212 pull requests): a "2x" target reached in month ten, review load per reviewer doubled.
- METR, arXiv 2507.09089 (randomized trial, 2025) and its February and May 2026 updates: what people believe about their speed against what was measured.
- Kohavi, Tang and Xu (2020) and Faulkner (2003): how often experiments fail, and how much a five-user test varies.
- David, "The Dynamo and the Computer" (American Economic Review, 1990): the factory analogy.

## Install

**Claude Code**

```
/plugin marketplace add SrD836/sem-skills
/plugin install semdynamo@sem-skills
```

**Codex, Cursor, Gemini CLI or any agent that reads `SKILL.md`:** copy `skills/semdynamo/` (with its `references/` folder) into your agent's skills folder.

**ChatGPT, Claude or Gemini in the browser:** use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/semdynamo.md).

Then ask: "Re-plan this roadmap for agents" or "How ambitious can we be with our agent on this backlog?"

## Limits

- It judges your checks by reading your files. Checks that live in other systems (a staging environment managed by another team, a dashboard) show up as questions, not findings.
- The "divide by 30" step is a rule of thumb from the post, with no study behind it. It finds blockers; it does not predict dates, and it does not shrink legal, customer or regulatory steps.
- Published measurements of AI coding gains are modest where they exist (for example, a documented "2x" target reached in month ten). Nothing here promises 10x or 100x.
- It is a planning aid, not a guarantee. A rung is a hypothesis you test with your own numbers.

## Inspired by

- [be-delusional](https://github.com/DannyMac180/skills) by Dan McAteer (MIT): the idea of naming the small ceiling inside a request and pushing the target by an order of magnitude, paired with an invariant and a proof bar.
- [Superpowers](https://github.com/obra/superpowers) (MIT): skills as ordered phases with a fixed output and evidence required before claiming something works.
- [Spec Kit](https://github.com/github/spec-kit) (MIT): writing down what "good" means before anything is built.

No text or code was copied from these projects.

## Sources

Addy Osmani, "Your Ambition is your Agent's Bottleneck" (X, 2 December 2026); Felix Rieseberg, "How to be more ambitious" (13 October 2026); Paul A. David, "The Dynamo and the Computer" (1990); DORA, State of AI-assisted Software Development 2025; He et al., arXiv 2607.01904; METR (July 2025, February 2026 and May 2026); Eliyahu Goldratt, The Goal (1984); Kohavi, Tang and Xu, Trustworthy Online Controlled Experiments (2020).

Version 1.1.0 ([changelog](https://github.com/SrD836/sem-skills/blob/main/CHANGELOG.md)) · License: MIT · Author: Semanalia
