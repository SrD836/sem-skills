# Worksheets

Fill these in, in the conversation, as tables. They are the same fields the scripts read.

## 1. Case card (phase 1 and 4)

| Field | Value |
|---|---|
| Question exactly as asked | |
| Answer(s) and which model gave each | |
| Domain | money, health, legal, safety, study, career, place, purchase, general |
| Amount at stake and currency | |
| Reversible? | yes, partly, no |
| Deadline | |
| Who gains if the person follows it | |
| Claims the decision rests on (count) | |
| Claims opened at their source (count) | |

`triage.py` reads this as JSON: `domain`, `amount`, `reversible`, `consensus_share`, `independent_sources`, `context_missing`, `seller_involved`, `claims_total`, `claims_checked_at_source`.

## 2. Context gap (phase 2)

List the high-impact fields for the domain (`context_card.py --example <domain>`), then mark each: in the question, not in the question. The number "not in the question" is `context_missing`. Two or more means the answer is the default for a stranger.

## 3. Agreement table (phase 3)

| Run | Family | Model | Date | Settings | Answer (as written) | Grouped as |
|---|---|---|---|---|---|---|

Rules for the last column: say what you merged ("VTI" and "VT" as "broad index fund") and why. Merging raises the share; the person must be able to undo it.

Then the numbers:

| Measure | Value |
|---|---|
| Answers | |
| Named something / declined | |
| Top answer and count | |
| Share of named / share of all | |
| 95% interval for the share of named | |
| Distinct families and how many agree | |

## 4. Claims ledger (phase 6)

One row per claim. `ledger_lint.py` reads these fields as JSON.

| Field | What goes in it |
|---|---|
| `claim` | The sentence, as the AI or the seller said it |
| `kind` | figure, fact, quote or advice |
| `number` | The figure, if any |
| `denominator` | "of what": all answers, answers that named something, funds that survived, people surveyed |
| `source` | Link or full reference to the primary document |
| `opened` | true only if you read the page or file yourself |
| `date` | Date of the source |
| `self_reported` | true if the source is the claimant's own figure |

## 5. Second-position prompts (phase 5)

Say who you are: the context card first, then the question unchanged.

Ten options, you pick:

```
<question>
First list 10 different options, one per line, numbered 1 to 10. Then write a final line: "Pick: " followed by option N, exactly as written.
```

N comes from `pick_for_me.py make`, never from the model. Keep the number out of the paste if you ask for more than one run.

## 6. Decision rule (phase 7)

| Item | Value |
|---|---|
| What to do, in one sentence | |
| Done by (date) | |
| What would change it (a number or a document) | |
| Who has no stake and can advise | |
| Review date | |

## 7. Handoff message between agents

```json
{
  "question": "...",
  "domain": "money",
  "card": {"domain": "money", "answers": {"...": "..."}},
  "answers": [{"family": "...", "model": "...", "text": "..."}],
  "triage": {"stakes": "high", "agreement": "strong", "classes": [], "hold": true},
  "ledger": [],
  "report": "..."
}
```

The blind asker receives only `question` and `card`.
