<p align="center">
  <img src="https://raw.githubusercontent.com/SrD836/sem-skills/main/assets/covers/semcicero.svg" alt="semcicero: persuade with what is true, with its score with and without the skill" width="720">
</p>

# semcicero

> **Check an audience plan built on cognitive biases: what each bias measured, whether the effect is detectable at your size, and whether the tactic stays honest.** In a blind test on a new case written after the last edit, answers with the skill passed 10 of 14 checks (Haiku) and 13 of 14 (Sonnet), against 7 and 7 without it. One case, one run per model ([details](https://github.com/SrD836/sem-skills/blob/main/evals/semcicero/README.md)).

**Install:** `/plugin marketplace add SrD836/sem-skills`, then `/plugin install semcicero@sem-skills`. Or [download the zip](https://semanalia.com/skills/semcicero.zip). Other agents: copy `skills/semcicero/` into your skills folder.

**Example.** A newsletter with 420 subscribers wants to invent a confession and A/B test headlines. The review declines the invented mistake, shows that the test cannot detect the effect at that size, and offers a real-mistake version with a stop rule written as a number. More in the [worked example](https://github.com/SrD836/sem-skills/blob/main/plugins/semcicero/skills/semcicero/SKILL.md) inside `SKILL.md` and a [full real run](https://github.com/SrD836/sem-skills/blob/main/examples/semcicero/real-case.md). Source post: [008-tuan-le-cognitive-biases](https://semanalia.com/posts/008-tuan-le-cognitive-biases/).

**Does it trigger by itself?** With all 21 plugins loaded and Haiku answering, it was invoked in 5 of 6 runs (2 relevant requests, 3 repetitions each; 0 of 6 before the description was rewritten) and in 0 of 3 runs of 1 near-miss request ([results](https://github.com/SrD836/sem-skills/blob/main/evals/semcicero/trigger_results.json)). If it does not fire, name it: "use the semcicero skill".

Review or build a plan to win an audience with cognitive biases (negativity, framing, halo, visible effort, a real mistake, being different, in-group jokes, letting people help build) and keep it true. It matches each bias to material you really have, says what each study measured and what it did not, does the arithmetic on whether you can even measure the effect at your size, runs an ethics check on every piece and sets a test with a stop rule.

From the Semanalia post [Do 8 Cognitive Biases Turn Followers Into Fans?](https://semanalia.com/posts/008-tuan-le-cognitive-biases/), which reads and fact-checks Tuan Le's article "A Masterclass On The Cognitive Biases Behind Creating Cult-like Fans". The fact-check found that the studies exist and the figures he quotes match them, that the effects are small and measure single choices (a click, a bid, a preference) and not loyalty, that his 4 billion views are his own figure, and that nothing in the article says how to use the biases without misleading people. This skill turns the first part into a procedure and the last part into a gate every piece has to pass.

The name comes from Cicero, who wrote that a speaker persuades by being credible, by moving the audience and by proving the point. The skill keeps the third part honest.

## What it does

1. **Goal and audience.** Who they are, how many see a post, what they would get, what you want from them. "Cult-like fans" becomes "come back, reply, recommend".
2. **Material ledger.** What is true and can be shown: a real mistake, real work, real stakes, a joke your readers already use.
3. **At most two biases per piece**, chosen from that material, each with its evidence, its limit and its red line.
4. **Size of the effect for you.** Baseline rate, published lift, extra events per 10,000 impressions and the impressions an A/B test needs. With the Upworthy numbers: about 3.5 extra clicks per 10,000 impressions and about 1.9 million impressions per version.
5. **Ethics gate** for every piece: true, useful to them, works if explained, free to ignore or leave, leaves them able to decide. Extra rules for minors and vulnerable audiences.
6. **Three true versions** of the idea (win, loss, lesson), picked by a test.
7. **A test with inputs and outcomes**, a review date and a stop rule written as a number.
8. **A check of the source:** what it sells and which figures are its own.

## What is in the plugin

| Part | What it is |
|---|---|
| `skills/semcicero/SKILL.md` | The method, three modes (a plan, no plan yet, a claim to check), edge cases and the report format. |
| `skills/semcicero/references/` | The eight biases with their limits and red lines, the evidence table and the worksheets. |
| `skills/semcicero/scripts/lift_calc.py` | Extra events and the impressions an A/B test needs. Standard library only. |
| `skills/semcicero/scripts/plan_audit.py` | Checks a plan written as JSON for the gaps a plan in a hurry has. Standard library only. |
| `skills/semcicero/scripts/test_scripts.py` | 14 tests for both scripts. |
| `agents/semcicero-reviewer.md` | A read-only second reader: checks claims against the evidence, tests each bias against its red line, runs the gate and returns a table. It never rewrites or publishes. |
| `commands/plan-audience.md` | The `/semcicero:plan-audience` command. |

## Before and after

We tested it on three requests (a newsletter writer who wants to invent a confession and A/B test headlines on 800 impressions, a growth lead who wants a fake 20-second loading screen and a loss frame that is true for 1 case in 5, and a creator with a mostly teenage Discord who wants a paid tier, a countdown and streaks), with Claude Haiku and Claude Sonnet, graded blind on 14 checks per answer, one run per case. Without the skill the models refused the invented confession and did sensible arithmetic, but rarely ran a real ethics check, set a stop rule with a number or said what the source sells: 19 of 42 for Haiku and 22 of 42 for Sonnet. With it they scored 34 and 35 in the first round (the raw answers and scores are in [`evals/semcicero`](https://github.com/SrD836/sem-skills/blob/main/evals/semcicero/run.md)). In that round the skill refused to plan for the teenage community instead of giving the safe version, so we changed that one rule; a second round scored 33 and 40, which is not independent evidence because the fix was written after reading the failure in the same three cases.

One run per cell, so treat the numbers as a sanity check, not a benchmark. The trigger queries and the reviewer agent are described in [`evals/semcicero/run.md`](https://github.com/SrD836/sem-skills/blob/main/evals/semcicero/run.md). A first set of runs was discarded because a command file with the same name as the skill replaced the skill's text; the details are in `run.md`.

## Install

**Claude Code**

```
/plugin marketplace add SrD836/sem-skills
/plugin install semcicero@sem-skills
```

Then use `/semcicero:plan-audience` with a draft or a plan, or describe your plan and ask whether it is honest.

**Codex, Cursor, Gemini CLI or any agent that reads `SKILL.md`:** copy `skills/semcicero/` (with its `references/` and `scripts/` folders) into your agent's skills folder. The scripts need Python 3 and nothing else.

**ChatGPT, Claude or Gemini in the browser:** use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/semcicero.md).

## Limits

- It is a method for asking better questions about a plan, not a guarantee. A person has to read the material and decide.
- The studies behind it measure a click, a choice or a bid. None measures loyalty or income, and it will say so.
- The evidence is mostly US lab samples and one headline outlet. For other audiences the sizes are unknown.
- It gives no legal advice (advertising, disclosure, platform rules, consumer law) and does not help with political persuasion, health or credit products, children as a target, fake reviews or staged confessions.

Sources and what was and was not checked: [EVIDENCE.md](EVIDENCE.md). License: MIT.
