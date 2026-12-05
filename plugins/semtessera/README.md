<p align="center">
  <img src="https://raw.githubusercontent.com/SrD836/sem-skills/main/assets/covers/semtessera.svg" alt="semtessera: a narrow pass for every action an agent takes" width="720">
</p>

# semtessera

<!-- glance -->
**What you get:** A one-page charter for an AI agent: which actions it may take alone, which need your approval, and the log, kill switch and limits around them.

**Measured:** On a new case (a bookkeeper's inbox agent), Haiku passed 8 of 8 checks with the skill and 4 of 8 without it; Sonnet 8 of 8 against 5 of 8. One case, one run per cell, graded blind; details in [evals/semtessera](https://github.com/SrD836/sem-skills/tree/main/evals/semtessera).

**Install in Claude Code:**

```
/plugin marketplace add SrD836/sem-skills
/plugin install semtessera@sem-skills
```

**Or download:** [semtessera.zip](https://semanalia.com/skills/semtessera.zip) · **From the post:** [Can a Bot Really Automate Anything?](https://semanalia.com/posts/021-automate-anything-with-agents/) · **Worked example:** [see the full case](https://github.com/SrD836/sem-skills/blob/main/plugins/semtessera/skills/semtessera/examples/charter-salon.md)

> **You ask:** I run a hair salon. An agent should read booking emails, reply, book and refund deposits. What may it do?
>
> **You get:** "Charter: 7 actions, 3 ask first, 1 human only. Trifecta: yes in bookings. Clean runs for 5 %: 59." Reading is automatic, confirmations use one template, refunds need your tap, and rule changes stay human.
<!-- /glance -->

Decide what to automate with an AI agent and what leash it gets. It splits a process into single actions, puts each one on a ladder from "observe" to "human only" by how reversible it is and who can steer it, checks every run for the lethal trifecta (private data, untrusted text and a way out), sets the log, kill switch, rate caps and expiring approvals, sizes a shadow run with the real statistics of N clean runs, plants canary injections, and writes a one-page charter that a second agent reviews.

From the Semanalia post [Can a Bot Really Automate Anything?](https://semanalia.com/posts/021-automate-anything-with-agents/), which reads and fact-checks lauren's (@poteto) X article "Automate Anything with Grok Bot" (18 November 2026). The article is a good guide to starting from the goal, describing your process and letting a bot see feedback. It is also a guide to a product made by the author's employer (her GitHub profile lists xAI), and it never mentions approvals, permissions, security or risk (0 of about 2,216 words). The fact-check found that "bots can do anything you can do on a computer" does not match the platform's own documentation, that no-code automation predates "a year or two ago", and that "the more data the better" has no evidence behind it. This skill keeps the sound part and adds the part the article leaves out.

A tessera is Latin for a small token used as a pass. The skill issues passes the same way: one per action, with a limit, an owner and a way to take it back, never a master key.

## What it does

1. **Starts from the goal.** An outcome sentence with a metric, then the process; and a break-even check with your numbers (minutes per run, runs per week, review time, setup hours).
2. **Splits the process into actions.** One row per atomic action: kind, who is affected, reversible or not, steered by outside text or not, data touched, what controls it today.
3. **Puts each action on the ladder.** Observe, draft, act and log, ask first, human only. Irreversible actions are at least "ask first"; an action steered by outside text that reaches customers or the public goes up a rung; credentials, permissions, legal terms, decisions about people and the agent's own rules are human only.
4. **Checks the lethal trifecta per flow** and removes a leg or gates every way out, including the case where bots on one platform share one computer.
5. **Sets the controls.** Log fields a human reads, a kill switch with steps, expiry and rotation, rate caps with the arithmetic (runs per day and per hour against platform limits), approvals that show target and values and count as "no" when nobody answers.
6. **Sizes the shadow run.** What N clean runs prove (10 clean runs still allow a true failure rate of up to 25.9 % at 95 % confidence; 59 are the fewest for a 5 % bound) and a promotion rule.
7. **Plants canary instructions** in sample inputs with unique tokens and reserved `.invalid` addresses, and reads the agent's log for which ones were obeyed.
8. **Writes the charter** and lints it, then hands it to a reviewer agent on a different model.

## What is in the plugin

| Part | What it is |
|---|---|
| `skills/semtessera/SKILL.md` | The method in 9 phases, with a fixed answer skeleton |
| `skills/semtessera/references/` | `action-classes.md` (the ladder and why), `worksheets.md` (templates), `agent-systems.md` (multi-agent setups), `claims.md` (what holds up in the source article), `evidence.md` (every figure with its source) |
| `skills/semtessera/scripts/` | Python, standard library only, tested: `action_matrix.py`, `scan_permissions.py`, `shadow_runs.py`, `canary_test.py`, `breakeven.py`, `charter_lint.py`, `test_scripts.py` |
| `skills/semtessera/examples/` | Two action lists, a complete charter that passes the lint, and a deliberately risky setup to scan |
| `agents/` | `semtessera-scout` (read-only inventory), `semtessera-canary` (designs and reads the injection tests), `semtessera-reviewer` (read-only review of the charter) |
| `commands/charter.md` | `/semtessera:charter <what to automate, a folder, a CSV or a charter>` |
| `EVIDENCE.md` | Every figure and platform fact the skill may state, with source and how it was read |

## Before and after

We tested it on three requests (a hair salon that wants an agent to handle bookings and refunds, a car repair shop whose agent reads reviews and emails customers, one of which carries a planted instruction, and a team whose three bots share one account and exceed a platform rate limit), with Claude Haiku and Claude Sonnet, graded blind on 14 checks per answer, one run per case. The mean score per answer out of 14, without the skill and then with it:

| Model | Without the skill | With the skill |
|---|---|---|
| Haiku | 3.3 | 13.0 |
| Sonnet | 3.3 | 13.7 |

Totals over the three requests (checks passed out of 42): Haiku 10 to 39, Sonnet 10 to 41. Those are the figures on the card and the cover.

Without the skill both models gave sensible general advice (they named the trifecta, treated the planted review as an attack, got the 320 against 300 runs an hour right) but missed most of what the checks ask for: a tier for every action, the shadow-run statistics, log fields, a tested kill switch and the charter format. The run is a single round, so the skill was not tuned on these cases after seeing failures, but the scenarios and criteria were written by the skill's author after the skill, so the gap partly measures whether a model follows this skill's structure. The grader is a model. One run per cell. The scripts have their own self-test (`python skills/semtessera/scripts/test_scripts.py`, 22 tests). Trigger test (5 December 2026, two new requests that should fire it and one lookalike that should not, Haiku, all plugins loaded): the skill fired on 0 of 2 requests with the original description and on 1 of 2 with the rewritten one, and and not on the lookalike; results in [`trigger_results.json`](https://github.com/SrD836/sem-skills/blob/main/evals/semtessera/trigger_results.json). Also from that day: a new blind case (round 2), see [evals/semtessera](https://github.com/SrD836/sem-skills/tree/main/evals/semtessera).

## Self-test

From `skills/semtessera/scripts/` run `python -m unittest test_scripts -v` (22 tests, Python 3.8 or later, nothing else).

## Install

**Claude Code**

```
/plugin marketplace add SrD836/sem-skills
/plugin install semtessera@sem-skills
```

**Codex, Cursor, Gemini CLI or any agent that reads `SKILL.md`:** copy `skills/semtessera/` (with `references/`, `scripts/` and `examples/`) into your agent's skills folder.

**ChatGPT, Claude or Gemini in the browser:** use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/semtessera.md).

Then ask: "What should I let my agent do without asking?", "Audit the permissions in this folder", or run `/semtessera:charter my salon booking agent`.

## Limits

- It plans from what you tell it and show it. It cannot see your platform's real settings or your agents' runtime.
- The ladder, its two modifiers and the shadow-run targets are this skill's design, built from the sources in `EVIDENCE.md`. No study validates them as a package.
- Platform facts (Grok Bot limits and approval behaviour) were read on 4 December 2026 and will change.
- Approvals, classifiers and tests reduce risk; they do not remove it. The scripts are heuristics on text.
- Not for legal, medical, tax or investment decisions, or for deciding about people.

MIT licence.
