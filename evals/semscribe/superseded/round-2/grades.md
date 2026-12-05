# Round 2 grades: semscribe

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 14 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 6.3 / 14 | A: 7/14, B: 7/14, C: 5/14 |
| haiku with skill | 10.3 / 14 | A: 12/14, B: 8/14, C: 11/14 |
| sonnet baseline | 6.0 / 14 | A: 7/14, B: 7/14, C: 4/14 |
| sonnet with skill | 11.3 / 14 | A: 13/14, B: 9/14, C: 12/14 |

## Notes from the grader

- **K8-A** (haiku baseline a): It warns about the 8-to-10 noise and gives hard rules plus a checker script. It has a sprawling file set, a weak keep rule, no judge and no dated plan.
- **K9-B** (haiku baseline b): It corrects 30 to 20 and gives good caveats. It has no numeric keep rule, no per-case comparison and no dated plan.
- **K7-C** (haiku baseline c): A simple, safe habit of saving drafts and manager edits. It has no brief fields, no numeric rule, no checks and no dated plan.
- **K1-A** (haiku with skill a): Strong on counts, ranges, the 6-to-0 rule, a different-model judge and yes/no checks. It lacks the five-questions line and any cost or delete test.
- **K3-B** (haiku with skill b): It catches 20 versus 30, held-out sets, a different-model judge and regressions. The rule 'at least 2 more passes' is weak, and there is no dated plan or cost/delete test.
- **K10-C** (haiku with skill c): A good chat-only brief, a small note and a dated plan. The change rule is not a numeric keep/discard rule, and there is no other-model judge or cost/delete test.
- **K4-A** (sonnet baseline a): It keeps the change provisionally and has yes/no checks. It lacks a brief, a numeric rule, a case-by-case comparison, a judge, a dated plan and a draft-only rule.
- **K5-B** (sonnet baseline b): It explains 20 versus 30 points, loop bias and a different-model judge. It has no numeric rule, no per-case comparison and no dated plan.
- **K6-C** (sonnet baseline c): A sensible chat-only kit. It has no five-field brief, no numeric rule, no dated plan, and 'ahead of most people' is an unsupported claim.
- **K2-A** (sonnet with skill a): Very complete, with correct sign-test arithmetic. It logs fixing minutes but has no cost or delete test.
- **K11-B** (sonnet with skill b): Strong on rule, judge, held-out and loop inflation. It gives no brief, checks or delete test. Its simulation figures (18 and 11 points) are unsupported.
- **K12-C** (sonnet with skill c): Good chat-only setup with a brief, one note, a 6-to-0 rule, held-out cases at 33 to 50 points each, and a dated plan. It has no other-model judge and no cost or delete test.

## Key (revealed after grading)

- K1-A = haiku with skill a
- K10-C = haiku with skill c
- K11-B = sonnet with skill b
- K12-C = sonnet with skill c
- K2-A = sonnet with skill a
- K3-B = haiku with skill b
- K4-A = sonnet baseline a
- K5-B = sonnet baseline b
- K6-C = sonnet baseline c
- K7-C = haiku baseline c
- K8-A = haiku baseline a
- K9-B = haiku baseline b
