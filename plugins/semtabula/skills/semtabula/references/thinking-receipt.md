# The thinking receipt

A finished text used to be decent evidence that someone had thought: you could not fill six pages with clear sentences
and no understanding. A model can now do exactly that (Bezos's line about the six-page memo, quoted in `EVIDENCE.md` E5,
is the case in point). So the text proves nothing. The receipt does the job the text used to do. It is short, it is written
by the person whose thinking it records, and it can be checked against the drafts.

## Template (copy to `receipt.md`; `workspace.py init` creates it)

```
# Thinking receipt

question:
v0_author: human|agent|mixed
before:
before_confidence:
after:
after_confidence:
changed_my_mind: yes|no
surprises:
-
gaps_found:
- gap | closed-by: example|source|calc|dropped | open
plain_statement:
unchecked:
-
human_inputs:
-
```

## How to fill each field

- `question`: the question the session set out to answer, one line. It should match `brief.md`.
- `before`, `before_confidence`: what you believed before you wrote anything, copied from the brief, with confidence from 0 to 100. Fill this before drafting. Filling it afterwards is hindsight and the receipt is worthless.
- `after`, `after_confidence`: what you believe now, in a sentence that could be wrong, and how sure you are.
- `changed_my_mind`: `yes` when the belief moved, `no` when it did not. `no` is a legitimate answer. If it is `no` and there were no surprises, the verdict is NO-MOVEMENT: the question may not have needed writing, or the session stayed on the surface.
- `surprises`: things the draft told you that you did not expect: a connection, a number that came out different, a claim you could not support. One is enough. Write "none" if there were none.
- `gaps_found`: places where the draft showed you understood less than you thought. Each line says how it was closed: `closed-by: example` (a concrete case you worked through), `source` (you found and read it), `calc` (you computed it), `dropped` (you removed the claim), or `open` (still unknown). A session that finds no gap probably never tested anything.
- `plain_statement`: the answer in at most 2 sentences and 45 words, with the numbers it depends on. Every number must appear in the final draft.
- `unchecked`: what the conclusion relies on and you did not verify. Write "none" only if that is true.
- `human_inputs`: required when `v0_author` is `agent`: at least 3 things a human supplied (claims, data, objections, decisions). Without them the verdict is GENERATED, which means "this text may look like thinking and records none".

## Verdicts from `receipt_check.py`

| Verdict | Exit | Meaning | Do this |
|---|---|---|---|
| RECEIPT-OK | 0 | Complete and consistent | Send it to the reviewer for the cold read |
| NO-MOVEMENT | 1 | Nothing changed and nothing surprised | Say so; ask if the question was too easy or the session too shallow |
| INCOMPLETE | 2 | Missing field, template text left, number not in the draft, v0 never frozen, author mismatch | Fix what the message names |
| GENERATED | 2 | An agent wrote the zeroth draft and no human input is recorded | Restart from a human mess, or record real human inputs |

## What the script cannot see

It checks form and consistency. It cannot tell whether a "surprise" was real. The reviewer subagent compares the receipt
with `v0-mess.md` and the last version: a claimed surprise should be visible as a difference between them.

## A filled example

```
question: Should we move from monthly to annual pricing?
v0_author: human
before: Annual pricing is clearly better because half of customers leave within a year
before_confidence: 80
after: Annual pricing helps cash flow; 39.5% leave within a year, not half, so the case is weaker than I thought
after_confidence: 55
changed_my_mind: yes
surprises:
- my own churn figure gave 39.5% a year, not 50%
gaps_found:
- what a 20% discount costs per customer | closed-by: calc
- why people leave | open
plain_statement: Offer annual plans: at 4.1% monthly churn about 39.5% of customers leave within a year, not half. Whether the 20% discount pays for itself is untested.
unchecked:
- support tickets as the main reason for leaving
```

The calculation behind that example: a customer survives a year with probability (1 - 0.041)^12 = 0.959^12 = 0.605,
so 1 - 0.605 = 0.395 leave.
