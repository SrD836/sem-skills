# Measuring the loop

The post gives no results (E1). The only way to know whether a knowledge factory pays for itself in your case is to measure it. All recipes and thresholds here are mine.

## 1. The success test (build it first)

10 to 20 tasks from the workflow, each with a description of a good result written before the factory exists:

- Real past runs are best: the input, the output a person accepted, and what they had to change.
- Keep them out of the knowledge folder and out of the curator's reach, or you will be grading it on its own homework.
- Score each result 0 or 1 on 5 to 8 yes/no checks (right numbers, right definition used, house style, no invented source, delivered in the right form). Write the checks before running anything.

## 2. Three arms

| Arm | Agent gets |
|---|---|
| A | No knowledge folder |
| B | The folder as it was at launch |
| C | The folder after N curator cycles |

Run each task in each arm at least 3 times and report the mean and the spread, because agents vary between runs. If C does not beat B by more than the spread, the loop has not added value yet (say so). If B does not beat A, the launch knowledge is not useful: fix that before curating.

## 3. Ablations (one change at a time)

| Ablation | Question it answers |
|---|---|
| No flag channel: curator reads traces and corrections only | Do flags add signal beyond what traces show? |
| No curator: agents edit the folder | Does a separate curator beat agents editing directly? (concurrent writers lose facts in one test, E6) |
| Full rewrites instead of deltas | Does the delta rule matter in your case? (E7 found a large loss from rewriting) |
| No owner approval for domain changes | How many wrong definitions would have gone live? Count, do not guess. |

## 4. Loop metrics (`scripts/loop_metrics.py`)

| Metric | How it is computed | Read it as |
|---|---|---|
| Open flags and median age | Open flags; median days since raised | The curator is behind if age keeps growing |
| Flag to fix | Median days between a flag and its `fixed` resolution | Speed of the loop |
| Sticking | Fixed problems that were flagged again after the fix / fixed problems | High means fixes treat symptoms |
| Acceptance | Fixed / (fixed + rejected + wontfix) | Low means noisy flags |
| Evidence share | Flags with evidence / all flags | Low means the curator cannot check them |
| Corrections per week | Human corrections (`kf_flags.py correction`) by ISO week | A falling line means people fix less by hand, if runs stayed constant |
| Flags per run | Flags / `--runs` | Rising and falling mean different things; see below |

Warning thresholds in the script (20% sticking, 14 days, 50% acceptance, 80% evidence) are rules of thumb. Replace them with your own after a month of history.

## 5. Traps

- **Fewer flags is not proof.** It may be better knowledge, or agents that stopped flagging. Plant a known error (rename a column in a test copy) and check it gets flagged within a run or two. Repeat the drill every few weeks.
- **More flags is not proof either.** A new workflow, a new data source or a flag-happy prompt can raise the count with no change in quality.
- **Grading your own work.** Have a different model or person grade the success test, blind to the arm.
- **Counting fixes, not outcomes.** A merged change is not a success. The success test and the sticking rate are.
- **One lucky cycle.** Expect spread. A single cycle that looks good is a story, not a result.
- **Vendor numbers.** Gains reported by a company for its own agent, with no control group, are context, not a benchmark (E5).

## 6. What to report

A table of the three arms with mean and spread; the loop metrics for the period; cost (curator tokens, reviewer minutes, number of documents); the three biggest misses (flags that should have fired and did not, fixes that came back, definitions the owner rejected); and the decision: continue, change, or stop.

## 7. Stop rules

Stop or shrink the factory when: C does not beat B after three cycles; sticking stays above your threshold after the curator has read the earlier fixes; review minutes per cycle exceed the time people spent fixing the same errors by hand (use the correction counts as the baseline); or the workflow stops running.
