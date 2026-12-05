<p align="center">
  <img src="https://github.com/SrD836/sem-skills/blob/main/assets/covers/semparallax.svg?raw=true" alt="semparallax: look at a shared AI answer from a second position, with its score with and without the skill" width="720">
</p>

# semparallax

> **What you get:** find out whether an answer several AIs agree on is a default for a stranger or fits you: count the agreement over both denominators, name the context the AIs lacked, build second-position prompts and open the claims at the source. In our test (one round, checks written after the skill) it passed 40 (Haiku) and 42 (Sonnet) of 42 checks with the skill against 22 and 24 without.

**Install** (Claude Code):

```
/plugin marketplace add SrD836/sem-skills
/plugin install semparallax@sem-skills
```

Or [download the zip](https://semanalia.com/skills/semparallax.zip), or use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/semparallax.md) in a browser. From the Semanalia post [Do All AIs Give Everyone the Same Advice?](https://semanalia.com/posts/027-same-advice/).

**Example**

Input: "ChatGPT, Gemini and Claude all told me to put my 8,000 euros in an index fund. Since they all agree, can I trust it?"

> **Default for a stranger, high stakes, hold.** The question carried none of the 8 context fields for money (country, age and horizon, emergency fund, high-interest debt, income stability, goal, risk tolerance, what you already hold). On an illustrative sample of 12 answers from 3 families, 81.8 % of the named answers said "broad index fund" (75.0 % of all answers, 95 % interval 52.3 % to 94.9 %). That says how repeatable the default is, not that it is right for you. Rule: do not move the money until the three claims in your ledger are opened at the regulator's documents and you have talked to one licensed adviser with no stake in the product.

Decide whether advice from an AI, or an answer several AIs agree on, can carry a decision. It counts the agreement over both denominators and by independent model family, lists the personal context the AI did not have, builds second-position prompts (say who you are, or ask for ten options and pick one with a number you draw), sends the key claims to the primary source and sets a hold when the stakes are high and nothing is checked.

From the Semanalia post [Do All AIs Give Everyone the Same Advice?](https://semanalia.com/posts/027-same-advice/), which reads Cody Collier's experiment [AI is giving everyone the same advice](https://a90.com/experiments/same-advice/) (65 AIs from 30 companies, the same everyday questions, almost the same answers) and checks it. The check found that the headline 98% for "an index fund" is 596 of the 608 answers that named something (91.7% of all 650, because 42 declined), that "index fund" is a category (asked for one ETF, the top answer is 47.8%), that 65 models are fewer than 65 voices, that the outside evidence on active against index funds points the same way and still says nothing about one person, and that adding context moves the answer to a lane that everyone like you shares. This skill turns that into a procedure.

The name is the astronomer's parallax: the shift you see in an object when you look at it from two places.

## What it does

1. **Case card.** The question as asked, the answers and who gave them, the amount at stake, whether it can be undone, the deadline and who profits.
2. **The context gap.** The high-impact facts the question did not contain. Two or more missing means the answer is the default for a stranger.
3. **Agreement, honestly.** Top-answer share over the answers that named something and over all asks, a 95% interval, and independent sources: versions of one model are one voice.
4. **Triage.** Shared default, default for a stranger, too few voices, no consensus, high stakes, conflict of interest. A hold when the stakes are high and the claims are not opened at source.
5. **A second position.** Say who you are, or ten options and a number you draw, checked by a script so the model cannot slip its favourite back in. A blind asker that never sees the first answer.
6. **Check at the source.** A claims ledger with a denominator, a source and "opened" for every claim; the regulator, the tax agency, official statistics or the product's own document.
7. **A decision rule** with a date and a number, and a reviewer agent that can block the report.

It never recommends a product, a ticker, a treatment or a contract, and it never forecasts a return. It says once that it is an AI from a vendor whose models may be among those compared.

## What is in the plugin

| Part | What it is |
|---|---|
| `skills/semparallax/SKILL.md` | The method in 8 phases, three modes (an answer to check, an agent system to design, a "all AIs say X" claim), edge cases and the report format. |
| `skills/semparallax/references/` | The evidence table, a map of stakes, missing context and primary sources by domain, and the worksheets. |
| `skills/semparallax/scripts/consensus_check.py` | Shares over both denominators, a Wilson interval, independent families and a verdict. |
| `skills/semparallax/scripts/context_card.py` | The "About me" block for a domain, the missing high-impact fields, and a refusal to print IBANs, e-mails, phone numbers or ID numbers. |
| `skills/semparallax/scripts/pick_for_me.py` | Builds the ten-options prompt with a number drawn on your side and checks the reply picked that number. |
| `skills/semparallax/scripts/triage.py` | The rules of phase 4 as a script, with a HOLD exit code. |
| `skills/semparallax/scripts/ledger_lint.py` | Fails a figure without a denominator, a claim without a source, a source nobody opened, and report language that tells people what to buy or promises a return. |
| `skills/semparallax/scripts/test_scripts.py` | 31 tests. Standard library only. |
| `agents/semparallax-blind-asker.md` | A second voice that sees only the bare question and the context card, lists 10 options and picks yours. Same family as the main agent, so it counts as one voice. |
| `agents/semparallax-reviewer.md` | A read-only reviewer: redoes the arithmetic, counts families, checks the hold and every figure, and returns a table. It never rewrites or contacts anyone. |
| `commands/second-opinion.md` | The `/semparallax:second-opinion` command. |

## Before and after

We tested it on three requests (a 38-year-old in Valencia who wants to move 10,000 euros on Friday after 17 of 20 AI answers said an index fund, with a card debt, no emergency fund and a brother-in-law at a broker; a parent deciding a degree by Monday after 5 of 6 assistants said computer science and a coach selling a 900-euro course; and a developer whose app auto-sends an answer when 80% of runs agree), with Claude Haiku and Claude Sonnet, graded blind on 14 checks per answer, one run per case. Without the skill: 22 of 42 for Haiku and 24 of 42 for Sonnet. With it: 40 and 42. The answers without the skill were sound on the practical side (pay the debt first, keep an emergency fund, be wary of the seller) but rarely gave both denominators, counted independent families, said they were themselves an AI from a vendor in the comparison, named primary documents, or ended with a dated rule; some named product types or invented example returns.

The checks were written after the skill, to ask for what it adds, so a high score with the skill is expected and a ceiling is reached; one run per cell means some spread; the grader is a Sonnet model, one of the two tested; and the runs could read the skill's files but could not execute its scripts, which are tested separately. Details in [evals/semparallax/run.md](https://github.com/SrD836/sem-skills/blob/main/evals/semparallax/run.md) and the raw answers and grades in [evals/semparallax/round-1](https://github.com/SrD836/sem-skills/tree/main/evals/semparallax/round-1).

## Install

In Claude Code:

```
/plugin marketplace add SrD836/sem-skills
/plugin install semparallax@sem-skills
```

Then ask for a check ("I asked three AIs where to put 8,000 euros and all said an index fund, can you check it?") or run `/semparallax:second-opinion`. Without Claude Code, paste the version in [chat/semparallax.md](https://github.com/SrD836/sem-skills/blob/main/chat/semparallax.md) into any chat assistant.

The scripts need Python 3 and nothing else:

```
python skills/semparallax/scripts/consensus_check.py answers.txt
python skills/semparallax/scripts/context_card.py --example money > me.json
python skills/semparallax/scripts/pick_for_me.py make --question "Recommend one book that will change my life."
python skills/semparallax/scripts/triage.py case.json
python skills/semparallax/scripts/ledger_lint.py ledger.json --report report.md
```

## Limits

- It checks the process, not the product. It does not say whether a fund, a degree or a treatment is right for you.
- Agreement between models is a fact about the models. The skill says so each time, and asks for a source outside them.
- The study behind it used API defaults, one wording, English and dollars, and models reached through one provider. Chat apps add memory and personalisation. The figures here are from that study and the outside sources in [EVIDENCE.md](EVIDENCE.md), read on 4 December 2026.
- A blind asker from the same model family is one voice. For a real second opinion use another vendor's model or a person who advises on this and has no stake.
- Anthropic is an interested party: 4 of the 65 models in the study are Anthropic's, and Claude helped prepare the post and this skill.
- Not legal, medical or financial advice. In Spain, the CNMV and the tax agency publish the primary guides the skill points to.

## License

MIT. See [LICENSE](LICENSE).
