# Evidence behind semscribe

Every claim the skill relies on, where it comes from, and how it was checked on 4 December 2026. "Read at the source" means the page was opened and the passage found. The numbers in the second table are my own calculations.

## Sources

| Claim in the skill | Source | Check |
|---|---|---|
| Context files for coding agents did not generally raise task success and raised cost by more than 20 % on average; repository overviews not helpful; instructions followed | Gloaguen, Mündler, Müller, Raychev and Vechev, "Evaluating AGENTS.md", arXiv 2602.11988 (first version 12 Feb 2026) | Abstract read at the source. Code repositories only. |
| Claude Code reads `AGENTS.md` only when no `CLAUDE.md` exists in the working directory or above; target under 200 lines per `CLAUDE.md` | Claude Code documentation, "How Claude remembers your project" (code.claude.com/docs/en/memory) | Read at the source, 4 Dec 2026. Documentation changes; check the current page. |
| The skill `description` helps Claude decide when to load a skill | Claude Code documentation, "Extend Claude with skills" (code.claude.com/docs/en/skills) | Read at the source. |
| AI assistants agree with the user's views over truthful answers | Sharma and others, "Towards Understanding Sycophancy in Language Models", arXiv 2310.13548 (20 Oct 2023) | Abstract read at the source. |
| An evaluator model can favour its own outputs | Panickssery, Bowman and Feng, "LLM Evaluators Recognize and Favor Their Own Generations", arXiv 2404.13076 (15 Apr 2024; NeurIPS 2024) | Abstract read at the source. |
| Pass or fail judgments with a written critique, not a 1 to 5 scale, when starting | Hamel Husain, "Creating a LLM-as-a-Judge That Drives Business Results" (29 Oct 2024) | Read at the source. A practitioner's guide, not a controlled study. |
| Eval scores are samples; report standard errors, compare per case, plan sample size | Evan Miller, "Adding Error Bars to Evals", arXiv 2411.00640 (1 Nov 2024) | Abstract and structure read at the source. |
| Performance of the 18 models tested becomes less reliable as the input grows | Hong, Troynikov and Huber, "Context Rot", Chroma technical report (14 Jul 2025) | Read at the source. Chroma sells a vector database. It measures input length, not how old a session is. |
| The keep-if-better loop with one editable file, one metric, a fixed evaluation file | Karpathy, `autoresearch` (March 2026) | README and `program.md` read at the source. There the metric is a fixed number on a fixed validation set, not a model's opinion. |

## Calculations

| Figure | How |
|---|---|
| Ranges for k of n (14 of 20: 48 to 85 %, and others in `references/evidence.md`) | Wilson interval, 95 %, computed in Python |
| Keep thresholds 6 to 0, 8 to 1, 10 to 2, 12 to 3 | Exact two-sided binomial sign test at p below 0.05 (6-0: 0.031, 8-1: 0.039, 10-2: 0.039, 12-3: 0.035; 7-1: 0.070 fails) |
| 20 tries on 20 cases gain 18 points with no real change; 11 with 60 runs; 8 with 100 | Simulation: true pass rate 70 % for every variant, keep when the observed score is strictly higher, 10,000 repetitions. Assumes each try gives a fresh draw; real runs on the same cases are partly correlated, so the real inflation is smaller but not zero. |

## What the evidence does not show

No study tests this skill as a whole. The pieces are supported separately. The 20-case size, the "a third hard", the "10 hand-graded results" and the "quarter held out" are working rules, not findings. The context-file study covers code repositories, not the memory of a person or a business.
