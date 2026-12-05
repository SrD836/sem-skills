# Round 2 grades: semoccam

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 14 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 4.7 / 14 | A: 5/14, B: 3/14, C: 6/14 |
| haiku with skill | 10.7 / 14 | A: 10/14, B: 12/14, C: 10/14 |
| sonnet baseline | 4.7 / 14 | A: 3/14, B: 4/14, C: 7/14 |
| sonnet with skill | 12.7 / 14 | A: 14/14, B: 11/14, C: 13/14 |

## Notes from the grader

- **K7-A** (haiku baseline a): It has a solid item table and the small-sample idea. It shows no budget sum, never names where the conflicting rules live, and skips studies, vendor interest and the handoff spec. It gives no per-cut variants or review plan, and it adds invented figures such as the ~200-token tree.
- **K8-B** (haiku baseline b): It gets the budget and conflict right. Its cycle arithmetic is wrong (67% productive instead of 50%), and it shows no test plan, vendor caution or studies. It also lacks a verified-decisions handoff, a rollback and review, and it invents figures like 800 and 4,000 tokens.
- **K9-C** (haiku baseline c): Good figures and agent-by-agent plan. It never says safety lines are excluded from ablation, has no 3-run test, vendor-sells point or studies. Its handoff record lacks a next step and verified decisions, and it has no rollback or owner. Invented statistics (3/N, a few hundred tasks, 300 trials) appear.
- **K12-A** (haiku with skill a): Strong budget, test plan, studies and handoff. The conflict's location is not named, and the sign-test or large-drop idea is missing. It doesn't say the same caution applies to any vendor, and it has no per-cut rollback.
- **K10-B** (haiku with skill b): Budget, conflict, safety, sign-test idea, studies, handoff, correct cycle table, rollback and re-test date with owner are all present. It does not say 'every cut is a hypothesis'. It also omits that the same vendor caution applies to any vendor.
- **K6-C** (haiku with skill c): Budget table, conflict, 70-token safety point, duplicate, test plan, rollback and re-test are all correct. It has no large-drop point, no any-vendor caution, only one study with no sample, and a handoff spec with no re-read note.
- **K1-A** (sonnet baseline a): Good item table, dedupe and small-sample idea, but it never says the stack is re-sent every request, and it names no file for the conflict. It leaves out the studies, vendor interest, handoff spec and review plan, and invents a 40-50% compaction threshold.
- **K4-B** (sonnet baseline b): Cycle arithmetic is correct (50%/81%/90%, 210k/222k/312k) and it doesn't adopt 500k. It never names where the conflict lives, gives no safety token comparison, no test plan, vendor point, studies or rollback. Its handoff has no 'verified' decisions, and unmarked figures like the 2-3k file appear.
- **K3-C** (sonnet baseline c): It handles the conflict, safety rules (70 tokens, 0.035%) and duplicate well. It gives no always-loaded totals or share, no 3-run test or all-cuts variant, no vendor or study points, no re-read note on handoffs, and no rollback or owner.
- **K2-A** (sonnet with skill a): It meets every check: the 18,100 / 1.8% / 1,810,000 arithmetic is right, and the conflict, safety rules, duplicate, test, studies and handoff are all covered. The rollback column and the dated re-test with owner are there. Its 0.1% versus 'at most 40 tokens' wording is a small inconsistency.
- **K11-B** (sonnet with skill b): Budget, conflict, handoff and cycle arithmetic (50% and 89.8%) are all correct. Variants are not one per cut, and there is no large-drop point. Study samples are incomplete: CompactionBench has no sample.
- **K5-C** (sonnet with skill c): Nearly complete: correct totals, conflict, safety, the sign test (~6 pairs), vendor caution applied to Anthropic, a verified handoff with the no-study note, and rollback with owner and date. It cites no study with its sample.

## Key (revealed after grading)

- K1-A = sonnet baseline a
- K10-B = haiku with skill b
- K11-B = sonnet with skill b
- K12-A = haiku with skill a
- K2-A = sonnet with skill a
- K3-C = sonnet baseline c
- K4-B = sonnet baseline b
- K5-C = sonnet with skill c
- K6-C = haiku with skill c
- K7-A = haiku baseline a
- K8-B = haiku baseline b
- K9-C = haiku baseline c
