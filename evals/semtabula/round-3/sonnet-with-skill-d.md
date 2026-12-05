**Mode 1, from Stage 3 (your notes are the dump).** I assume you have about 90 minutes and no workspace folder. If that's wrong, say so and I'll cut stages.

## 1. Plan (about 90 minutes)
- 25 min: messy draft (v0)
- 15 min: claim ledger and tests
- 3 × 10 min: tidy passes (30)
- 5 min: plain statement
- 10 min: receipt
- 5 min: cold read, done by someone else before the decision is due

## 2. You write, I don't
I won't write your conclusion or your memo. I ask, extract claims, count, check and review. Fill in this skeleton in your own words:
- "We should / should not stop trials because ___."
- "The strongest reason against my view is ___."
- "I would change my mind if ___."

## 3. Messy first draft
Write 400 to 800 words in 25 minutes. Don't delete or fix anything, and mark facts you'd have to look up with `[CHECK]`. Save the result as `v0-mess.md` and don't edit it. If you want to delete something, move it to `junk.md`. Your bullet notes are too short to count as the draft. They're a seed.

## 4. Claim ledger

| Id | Claim | Test needed | Status |
|---|---|---|---|
| C1 | About 80% of trial signups never come back | Source: pull the actual number from your product data | open ("I think, not checked") |
| C2 | Free trials attract tire-kickers | Counterexample: do any trial users who looked like tire-kickers convert? | open |
| C3 | The sales team hates trials | So-what: why do they hate them (lead quality? time spent?), and does the cost show in numbers? | open |
| C4 | All competitors have trials | Source: name each one, and check that "all" is true | open |
| C5 | Signups drop but conversion goes up, "obviously" | Calc and reversal (below) | fails as stated |
| C6 | Nobody has converted after day 10 | Counterexample: query the data | open |

## 5. Calculations
- **C5.** Paying customers = signups × conversion rate. Removing trials helps only if the new signups S′ and new conversion c′ satisfy S′ × c′ ≥ S × c. That means c′/c ≥ S/S′. For example, if signups halve, conversion must **double** just to break even. A higher conversion rate alone proves nothing, because it can rise while total customers fall. You gave no numbers for the drop in signups or the rise in conversion, so "obviously" fails.
- **C1.** If 80% never return, 20% do, so 20 of every 100 signups. Even if all your converters are inside that 20, removing trials can't lift conversion beyond 5× (100/20). Whether removal cuts the 80% or the 20% is the unknown that decides the question.
- **C6.** If nobody converts after day 10, the data argues for a trial of 10 days or fewer. It doesn't argue for no trial.

## 6. Absolutes and unsourced claims
- "**All** our competitors have trials". Which ones? Does any competitor without a trial do well?
- "**Nobody** has ever converted after day 10". Give a counterexample or the query that shows none.
- "**Obviously**". Your own calc above contradicts it.
- "80% (I think, not checked)" is unsourced.

That makes 3 absolutes and 1 unsourced number. One is contradicted by your own arithmetic (C5).

## 7. Record of thinking
Before drafting, write down what you believe now ("stop trials: yes/no") and a confidence from 0 to 100. At the end, compare it with what you believe then. Record surprises and how each gap closed. A good-looking memo proves nothing about your thinking, because a model can produce one with no thinking behind it. The receipt records what changed in your mind.

## 8. Plain statement
Write your conclusion in at most 2 sentences and 45 words, with its numbers, for example "We should ___ because ___ % of signups ___." If you can't, go back to testing claims instead of polishing.

## 9. Cold read
Give the final text to someone who hasn't seen your notes, such as a colleague or the `semtabula-reviewer`. Ask them to say in two sentences what they understood, then compare that with what you meant. Schedule it before the decision date.

## 10. Unchecked, limits, next action
- **Unchecked:** C1 (80%), C4, C6, and the real change in signups and conversion. Any conclusion resting on these has to say so.
- **Limits:** this method gives you a structure for your thinking. It doesn't guarantee a correct decision.
- **Next action:** set a 25-minute timer now and write v0 without stopping. Tell me when it's done and I'll extract the ledger from it.
