# Figures semscribe may use

Only these, plus the user's own numbers. Anything else: say you do not have it. Sources and how each was checked: `../../../EVIDENCE.md`.

## From published sources

- Context files for coding agents (Gloaguen and others, arXiv 2602.11988): no general gain in task success, inference cost up by more than 20 % on average, instructions followed, repository overviews not helpful. Code repositories only.
- Claude Code documentation: target under 200 lines per `CLAUDE.md`; it reads `AGENTS.md` only when no `CLAUDE.md` exists in the working directory or above.
- Sycophancy: five assistants tested agreed with user views over truthful answers across four text tasks (Sharma and others, 2023).
- Self-preference: an evaluator model can score its own outputs higher than others' while people rate them equal (Panickssery and others, 2024).
- Pass or fail rather than a 1 to 5 scale, with a written critique, when starting an eval (Husain, 2024).
- Eval scores are samples: report standard errors, compare versions per case, and plan the sample size (Miller, 2024).
- The 18 models tested grew less reliable as the input grew (Chroma technical report, 14 July 2025). Input length only; it does not measure session age.

## Computed here (my estimates, repeatable)

Range for k passes of n cases (Wilson, 95 %):

| k of n | share | range |
|---|---|---|
| 14 of 20 | 70 % | 48 % to 85 % |
| 16 of 20 | 80 % | 58 % to 92 % |
| 17 of 20 | 85 % | 64 % to 95 % |
| 18 of 20 | 90 % | 70 % to 97 % |
| 3 of 5 | 60 % | 23 % to 88 % |
| 4 of 5 | 80 % | 38 % to 96 % |

Exact two-sided sign test on cases that improved against cases that got worse: 6 to 0 gives p = 0.031, 8 to 1 gives 0.039, 10 to 2 gives 0.039, 12 to 3 gives 0.035; 5 to 0 gives 0.063, 7 to 1 gives 0.070 and 9 to 2 gives 0.065, so those do not pass.

Simulation: every variant has a true pass rate of 70 %, a loop keeps a change when the observed score is strictly higher, 20 tries, 10,000 repetitions. Average gain with nothing improved: 18 points with 20 runs per try, 11 with 60, 8 with 100. A held-out set of 5 cases then shows 4 or 5 passes in 53 % of repetitions.

One case out of 20 is 5 points. One case out of 5 is 20 points.
