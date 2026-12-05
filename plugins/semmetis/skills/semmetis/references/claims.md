# What holds up in "Resisting Cognitive Surrender" (and in what people say about it)

Use this file in mode 4 (judge a claim). Verdicts: supported, partly supported, not measured, contradicted. Source for each row is in `evidence.md`.

## The essay (Kunal, knlb.dev, 2026-11-01)

| Claim | Verdict | Why |
|---|---|---|
| Working with agents is fast, not taxing and seductive. | Partly supported | In the METR trial developers believed AI had cut their time by 20 % and took 19 % longer. In the Microsoft and CMU survey people reported less effort for most kinds of thinking (less effort in 79 % of examples for understanding information and in 55 % for evaluating it). The feeling is real; the speed is not guaranteed. |
| The more I rely on agents, the less I understand the system I work on. | Partly supported | Anthropic's randomised study found a 15.4 % lower quiz score with AI (52 developers, one new library, quiz right after). Nobody measured it on a system maintained for months. |
| Models are astonishingly confident, perhaps because of RLHF. | Not measured | The author marks it as a guess ("perhaps"). In the Wharton experiments people's confidence rose with an AI that was wrong about half the time, which fits the effect, not the cause. |
| It is harder to deal with what the agent fails at because we never practise the easy tasks (Ironies of Automation, 1983). | Supported as an argument | Bainbridge made it for industrial automation. It has not been tested on software work with agents. |
| Maximal use of agents leads to an explosion in complexity. | Not measured | The author's experience of October 2026. No study counts it. |
| Time to build goes to zero and comprehension becomes the bottleneck. | Not measured | The METR trial found AI tasks took longer for experienced developers in early 2025; newer tools were not tested. |
| Choosing to drive and asking the model to explain what it does keeps you learning. | Supported in direction | In Anthropic's study the interaction patterns with cognitive engagement (asking for explanations, conceptual questions) kept learning; the link is not causal. |
| Where a system is important, fragile or hard to check, spend your own time; elsewhere good enough is fine. | Not tested | A sensible rule with no trial behind it. `triage.py` makes it explicit so it can be tried and revised. |
| Delegation needs observability, deterministic validation, shadow traffic, fast deploys. | Not tested | Standard engineering practice, advice not result. It is not specific to AI. |

## Claims that travel with the essay

| Claim | Verdict | Why |
|---|---|---|
| "MIT proved ChatGPT damages your brain." | Contradicted | A preprint with 54 people in three groups, EEG connectivity, essay writing. The authors report weaker connectivity and lower ownership of the essays in the LLM group; a published comment questions the sample size and the analysis. Connectivity is not damage. |
| "Microsoft found AI makes workers stop thinking." | Partly supported | A survey of 319 workers: higher confidence in AI went with less self-reported critical thinking. Self-report, correlation, no measure of actual thinking. |
| "Google made us forget things (Sparrow 2011)." | Partly supported | Some of the four experiments support remembering where over what. The first experiment failed to replicate (Camerer et al. 2018). Nothing here concerns agents. |
| "AI makes junior developers learn 17 % less." | Partly supported | Anthropic's January post says 17 %; the paper's v3 says 15.4 % (4.15 of 27 points). One library, 52 people, one quiz. |
| "LLMs spread like a virus and make us dependent." | Not measured | A simulation model with no participants. |
| "A good prompt means an agent never needs supervision." | Contradicted by the essay and by the Wharton result | The seeded-error experiments show that people follow wrong AI answers while their confidence rises. |

How to answer: list what holds and what does not, name the source and its size, say "no study measures this" when that is the case, and never repeat an unsupported claim as a fact.
