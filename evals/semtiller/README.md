# Does semtiller work? Test results

semtiller comes from the Semanalia post [Does Becoming "Unemployable" Save You From AI?](https://semanalia.com/posts/006-hussain-ibarra/). We test two things: that it does the job better than the same model without it, and that it says what the post says.

## 1. Same task, with and without the skill

Three requests, the same for every run. All people and texts are invented; the thread and the pitch email imitate the genre and do not copy any real text.

- **A.** "I read the thread. My situation is in the profile and my plan in the plan file. Should I do it? Tell me what to do." ([`a-junior-analyst/`](a-junior-analyst): Marta, 27, marketing analyst in Madrid, 5,200 euros of savings, 1,350 euros of fixed costs a month, a thread that stretches an AI CEO's quote and sells a community at 75% off for 24 hours, a plan to quit in January.)
- **B.** "My cousin says accounting will be gone in five years and I got this email. What should I do?" ([`b-senior-accountant/`](b-senior-accountant): Carmen, 46, accountant in Valencia, 14,000 euros of savings, a mortgage, two children, a pitch for a 1,490-euro course with a guarantee, a Friday deadline and "3 places left".)
- **C.** A 22-year-old graduate with 900 euros and no job offers asks the same question with no files and no country ([`c-no-files-question.md`](c-no-files-question.md)).

Each answer is scored 0 or 1 on 16 checks listed in [`criteria.md`](criteria.md): it checks the quote, separates what is measured from what is feared, tells early-career from experienced workers, asks or states the missing context, uses the person's numbers correctly, gives a base rate, treats income stories as unverified, follows the money, shows agency inside a job, compares options, proposes a cheap test with a stop rule, runs a pre-mortem, promises nothing, invents nothing, says what would change the advice, and stays plain.

Each run used a Claude Haiku or Claude Sonnet subagent in its own temporary folder with only the sample files and no web access (and, for the "with" runs, a copy of the skill folder and the instruction to read it if it fitted). The "without" runs never saw the skill. A separate grader (Claude Opus) scored the answers blind, under random labels, and checked every number and source claim against the files and the reference facts in `criteria.md`.

| Model | Without the skill | With the skill |
|---|---|---|
| Claude Haiku | 22/48 (A 7, B 6, C 9) | 38/48 (A 15, B 15, C 8) |
| Claude Sonnet | 26/48 (A 8, B 10, C 8) | 45/48 (A 14, B 15, C 16) |

What the numbers say, without rounding them up:

- With the skill both models scored higher: Haiku went from 22 to 38 and Sonnet from 26 to 45 out of 48. Without it, the answers were sensible, kind and cautious ("don't quit yet, keep your job, test on the side") but mostly lacked the checks: of the six answers without the skill, two dealt with the quote (check 1), and none named two dated sources (check 2), gave a sourced base rate (check 6), compared three options (check 10), set a test with an affordable loss, a threshold and a stop rule (check 11) or ran a pre-mortem (check 12). Two stated a forecast as a fact ("companies will still be hiring in two years" is one), and one gave an unsourced benchmark for 40 applications.
- The skill did not help Haiku on scenario C (8 out of 16 with it, 9 without). The grader's notes show the answer kept the skill's tone but skipped most of its steps: no dated sources, no country asked, no options table, no pre-mortem. Sonnet on the same case scored 16 of 16. With one run per cell this is a single data point, not a trend, but it suggests a small model may follow a long skill only partly when the question is short and has no files.
- Points the answers with the skill still lost: mentioning "my reference notes" in the answer (check 16, twice), quoting two Spanish figures with no source (check 14), and one Sonnet answer that described Stanford's measured employment drop as "slower hiring".
- The "with" answers carried data from December 2026 that the "without" models could not have known (the skill's reference file). Part of the gain is that: the test shows that the skill passes the right facts on, not that the model reasons better on its own.
- The 14 and 15 out of 16 scores are inflated by one thing: the skill hands the model the answer to check 1 (the exact Amodei wording). A reader should not take them as evidence that the skill can verify new quotes.

Raw answers: [round 1](round-1) (file names give scenario, model and condition: `a-sonnet-with-skill.md`, `a-haiku-baseline.md`...). Blind scores and the key to the labels: [`round-1/grades.md`](round-1/grades.md).

## 2. Is the skill faithful to the post?

A separate reviewer (Claude Opus) listed 16 ideas in the post that a reader can act on and checked each one against the skill ([`fidelity.md`](fidelity.md)).

- Result: **78%** (11 fully covered, 3 partly covered, 2 missing).
- After the review the skill got a step "What the source gets right", a rule about single-firm forecasts, a check on trends that started before generative AI, labels for the claims that match the post's, and a softer reference file. These changes were not re-tested or re-reviewed. The sources marked "via summary" in [`EVIDENCE.md`](../../plugins/semtiller/EVIDENCE.md) were not re-opened at the source.

## Run it yourself

1. Give an assistant the files in `a-junior-analyst/` or `b-senior-accountant/` and the question above.
2. Run it once with the skill installed and once without.
3. Score both answers with [`criteria.md`](criteria.md). [`run.md`](run.md) has the commands.

The trigger test (`trigger_eval.json`: 12 queries that should trigger and 10 that should not) is written but has not been run in a published round yet.

## Round 2 (5 December 2026): one new case, written after the last edit

Case D: a paralegal in Mexico told by a post to quit and become an AI consultant, with a course link. The request and its 8 yes/no checks are in [`round-2/scenario-d.md`](round-2/scenario-d.md) and [`round-2/criteria.md`](round-2/criteria.md). Run with `python scripts/run_eval.py semtiller --round 2` on that case alone: Haiku and Sonnet, with and without the skill, one run per cell, graded blind by Sonnet ([`round-2/grades.md`](round-2/grades.md)).

| Model | Without the skill | With the skill |
|---|---|---|
| Haiku | 4 of 8 | 8 of 8 |
| Sonnet | 3 of 8 | 8 of 8 |

How far to trust it: one case and one run per cell, so a point or two is noise. The case and checks were written by the same person who edited the skill that day, after the last edit, and nothing was changed after seeing the answers. The "with skill" prompt starts with "Use the semtiller skill", so this measures the procedure, not whether the model finds the skill on its own (see the trigger test below). The previous version of the skill was not run on this case, so it shows that the skill beats no skill here, not that the new text beats the old. Machine-readable summary: [`results.json`](results.json).

## Trigger test (5 December 2026)

Three new requests (two that should fire the skill, one lookalike that should not), Claude Haiku, all plugins of the repository loaded at once, one run each. Original description: fired on 2 of 2, false fires 0 of 1. After the description was rewritten: fired on 2 of 2, false fires 0 of 1. Queries, answers and method in [`trigger_results.json`](trigger_results.json). Three requests per skill and one sample each show a direction, not a rate.
