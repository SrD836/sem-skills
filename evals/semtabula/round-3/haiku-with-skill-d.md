**Mode 1, starting at Stage 3.** You already have notes, so freeze them as `v0-mess.md` and leave them unedited. I won't write your decision, memo or argument. I'll ask questions, extract claims, do the arithmetic and check sources.

**Plan (about 100 minutes, plus a cold read):**
1. 25 min: write a messy first draft of the decision in bulk, no deleting, 400 to 800 words. Mark unknowns with `[CHECK]`.
2. 15 min: test the claims in the ledger below.
3. 3 tidy passes of 15 min each. Each pass is a new file, and you edit as if a stranger wrote it.
4. 5 min: write the plain statement, at most 2 sentences and 45 words, with its numbers.
5. 10 min: fill in the receipt (below).
6. Give the result to someone who hasn't seen your notes and ask them what they understood.

**Before you draft, write down** what you believe now (stop trials: yes or no) and your confidence from 0 to 100. We compare it at the end. A clean, well-written memo doesn't show you thought it through. The receipt shows what changed in your mind.

**Claim ledger (from your notes):**

| Id | Claim | Test needed | Status |
|---|---|---|---|
| C1 | Trials attract tire-kickers | Counterexample: do trial users who convert look different from those who don't? Split by signup source and plan. | open |
| C2 | About 80% of trial signups never return | Source: pull the real cohort data. "Never return" is not the same as "never convert", so count both. | open (you flagged it as unchecked) |
| C3 | Removing trials will raise conversion, "obviously" | Calc (below) | open |
| C4 | Nobody has converted after day 10 | Counterexample and reversal: check whether your trial length (14 days? 30?) creates this pattern. People who buy when the trial ends would show up at the end, not on day 10. | open |
| C5 | All competitors have trials | Source: did you check, and what do their trials cost them? | open |
| C6 | The sales team hates trials | So-what: a preference, not revenue evidence. Ask what they would lose or gain. | open |

**Absolutes to quote and challenge:** "nobody" (C4), "all competitors" (C5), "obviously" (C3).

**The calc behind C3.** Conversion rate is paid divided by signups. Removing trials lowers the denominator, so the rate rises even if paid customers stay the same or fall. Your 80% figure means 20 of every 100 trial signups return. The rate only rises if the signups you lose would have converted at a lower rate than the rest. Your own claim that nobody converts after day 10 suggests the trial's real contribution is among those 20, so measure it:

- Paid customers last 12 months: P
- Of P, how many started as trial signups? T
- Paid customers you would expect without trials: P − T (if sign-ups without trials behave like the rest)

Count P and T before you decide. The rate may go up while the number of paying customers goes down.

**Unchecked:** the 80% figure, the day-10 claim, the competitor claim, and the counts P and T. Your decision rests on these.

**Plain statement:** write it yourself. The skeleton is: "We will [stop / keep] free trials because [measured thing], which we expect to change [number] by [date]. This is not true if [condition]."

**Next action (30 minutes):** export the last 12 months of trial signups with their outcome and the day they paid, if they did. Count P and T, and check C2 and C4. Then run the tidy passes.

I can't tell from your notes whether you already have the data. If you tell me where it lives, I'll set up the workspace folder (`thinking/free-trials/`) and the scripts that count the ledger and check the receipt.
