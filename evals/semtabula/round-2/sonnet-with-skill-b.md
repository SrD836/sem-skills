**Mode:** 2, auditing a finished text, with pieces of Mode 4, because a model wrote the memo and you want to own it. I haven't run the scripts. There's no folder yet, so everything below comes from your five lines and your numbers.

## 1. Plan (about 320 of your 360 minutes, 40 spare)

| Block | Min | When |
|---|---|---|
| Write what you believed before the memo, with confidence 0–100 (see 7) | 10 | Tonight |
| Messy draft: why 180,000 and not 90,000 or 0, in your own words | 25 | Sat |
| Open the 3 sources | 45 | Sat |
| Ledger and calculations with real data (monthly ticket counts, cost per ticket) | 45 | Sat |
| Check the 11 numbers | 60 | Sun |
| 3 tidy passes on the memo, 20 each | 60 | Sun |
| Plain statement | 10 | Sun |
| Receipt | 15 | Sun |
| Cold read by someone who hasn't seen it | 20 | Sun evening |
| Fixes after the cold read | 30 | Sun evening |

If the sources turn out bad, cut the tidy passes to one. Don't cut the source and number checks.

## 2. Who writes

You write. I won't write your conclusion or rewrite the memo. I will ask questions, extract claims, do the arithmetic, and review. The memo is about 2,900 words from a 60-word prompt, so roughly 48 words of memo for each word you wrote. The thinking has to come from you now, on the page.

## 3. Messy first draft

Write 400–800 words in 25 minutes. Don't look at the memo, don't delete, and fragments are fine. Mark anything you'd need to look up with `[CHECK]`. Save it as `v0-mess.md` and don't edit it. If you're tempted to delete something, put it in `junk.md`. Starter prompts: "The strongest reason to fund this is…", "The strongest reason to say no is…", "If the VP asks me one hard question, it will be…".

## 4. Claim ledger

| id | Claim | Test | Status |
|---|---|---|---|
| C1 | Tickets fell 18% (p2) | calc, source | **Fails**: see 5 |
| C2 | 1,250 → 1,100 (p5) | calc, source | Open: find the real monthly series |
| C3 | Pays back in 9 months (p3) | calc | **Fails** on ticket savings alone: see 5 |
| C4 | $14 per avoided ticket (p4) | source | Open: where does the 14 come from? |
| C5 | Customers universally prefer automation (p4) | counterexample, source | Open, likely false as worded |
| C6 | Fall was caused by the launch | reversal | Open: what else changed that month? |
| C7 | $180,000 is the right amount | so-what | Open: what does it buy, and what would half buy? |

## 5. Calculations

- **18% vs 1,250 → 1,100:** (1,250 − 1,100) / 1,250 = 150 / 1,250 = **12%**, not 18%. For 18%, you'd need 1,250 × 0.82 = 1,025. The memo states the same quantity two ways, and they disagree.
- **Payback:** 180,000 / 9 months = 20,000 a month needed. At $14 a ticket, that's 20,000 / 14 ≈ 1,429 avoided tickets a month. Your total volume was 1,250.
- **Payback at your own figures:**
  - 150 avoided tickets × $14 = $2,100 a month. 180,000 / 2,100 ≈ **86 months**, about 7 years.
  - Even the 18% reading gives 225 × 14 = $3,150 a month, and 180,000 / 3,150 ≈ **57 months**.
  - Eliminating every ticket gives 1,250 × 14 = $17,500 a month, and 180,000 / 17,500 ≈ 10.3 months.
  
  So a 9-month payback can't come from $14-per-ticket savings alone. Either other savings exist and the memo doesn't show them, or the claim is wrong.

C1 and C3 fail. The memo's central selling point is the payback, and it's the claim that breaks.

## 6. Absolutes and unsourced claims

- "Customers **universally** prefer automated answers." What's your counterexample? Start with the 1,100 tickets a month still reaching a human, and check complaints or opt-outs. Or what's the source?
- "After launch, support tickets fell 18%." "After" is not "because of". What else changed that month: seasonality, a pricing change, a product fix?
- The 3 cited sources are all unopened. Until you read them, treat them as claims with a footnote.

Your own memo contradicts itself in 2 places (18% vs 12%, and 9 months vs the savings). There's 1 absolute with no source. Five of the 11 numbers are in your five lines (18, 1,250, 1,100, 9, 14), and the other 6 are unchecked.

## 7. Record of thinking

Tonight, before reopening the memo, write on paper what you believe about the expansion and your confidence from 0 to 100. You said you can't tell what you believed before asking the model. Write what you believe now, and mark it as written after the fact. On Sunday, write it again and compare. Also note any surprises (the 12% and the 86 months should be two) and each gap and how it closed. The memo reads well, but that proves nothing about thinking, because a model can produce six clear pages with none.

## 8. Plain statement

Write it yourself in at most 2 sentences and 45 words, with the numbers it rests on. If you can't write it without contradicting the arithmetic above, go back to testing claims. Polishing won't fix it.

## 9. Cold read

Sunday evening, give the revised memo to someone who hasn't seen it, with no background. Ask them to say in two sentences what they understood and what they'd ask the VP. Compare their answer with your plain statement. If you can't find a person, I can run the `semtabula-reviewer` agent on it instead.

## 10. Unchecked, limits, next action

- **Unchecked:** whether automation caused the drop, the $14 figure, what $180,000 buys, and all 3 sources. I haven't seen your data, so I can't say which numbers are right, only which ones disagree with each other.
- **Limits:** this method won't guarantee a better decision. It makes the gaps visible before the VP finds them. You may end up with a smaller ask, a longer payback, or a delay.
- **Fallback:** if the numbers don't reconcile by Sunday night, send the VP a short note on Monday with the corrected figures, or ask for a few more days. A corrected memo is better than a confident wrong one.
- **Next action, 10 minutes tonight:** do the belief and confidence note from 7. Don't open the memo until you've written it.

I can generate a calendar file for the Saturday and Sunday blocks if you want one.
