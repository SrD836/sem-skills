**Mode:** Audit of a finished text (Mode 2), with the plan for Stages 4 to 8 done in one reply. I have not run the scripts because the memo isn't in a file. If you save it as a text file, I can run the claim extractor and the number checker on it.

**Short answer:** No, you have not thought this through yet. The memo makes a case for a conclusion you chose before the numbers were checked, and a fluent six-page text can exist with no thinking behind it. Your own page 5 contradicts your page 2, and the payback claim fails on arithmetic you can do in two minutes. Don't send it Monday as written.

## Your 10-step plan (about 4 h 45 min, with 1 h spare)

1. **Before opening anything (5 min):** Write down your confidence, 0 to 100, that the investment pays back in 9 months. Write what would change your mind. Keep it for step 7.
2. **Freeze the memo as v0 (2 min):** Save a copy and don't edit it. You'll compare against it.
3. **Build a number table, 11 rows (30 min):** For each number: where it came from, whether you opened the source, whether you computed it, and whether it is from your own data.
4. **Pull the raw ticket counts (60 min):** Get monthly totals for at least 12 months before and 6 months after launch. Find where 1,250 and 1,100 come from, and what baseline produces 18%.
5. **Open the 3 sources (60 min):** For each, write the exact sentence that supports your claim, or "does not support." Cut any claim whose source doesn't say it.
6. **Redo the payback calculation (45 min):** Use the real savings and the full cost, including ongoing costs over time (see the calculations below).
7. **Remove absolutes, then cold-read (60 min):** Rewrite or delete "universally." Give a colleague who knows nothing about the project, or the `semtabula-reviewer` agent, the plain statement only. Ask what they think you are asking for.
8. **Decide (30 min):** Send a shorter memo with only what's verified, send the full memo with the payback claim corrected, or ask the VP for a few more days.
9. **Write a 3-line note to the VP** explaining what changed, if you revised the memo.
10. **Buffer (rest):** Keep it for steps 4 and 5, which take longer if the data is messy.

## The claim ledger

| ID | Claim (page) | Test needed | Status |
|---|---|---|---|
| C1 | Tickets fell 18% after launch (p2) | Source + calc from raw data | Conflicts with C2 |
| C2 | 1,250 to 1,100 per month (p5) | Calc: this is **12.0%**, not 18% | Conflicts with C1 |
| C3 | Pays back in 9 months (p3) | Calc (see below) | **Fails on the memo's own numbers** |
| C4 | $14 agent time per avoided ticket (p4) | Source; fully loaded cost? | Open |
| C5 | Customers universally prefer automation (p4) | Counterexample or survey | Likely fails; one counterexample breaks "universally" |
| C6 | 3 cited sources | Open each, check the claim | Open |

## The calculations (only your numbers)

- **Drop in volume:** 1,250 to 1,100 is 150 fewer tickets, which is 150 / 1,250 = 12.0%.
- **Baseline for 18%:** 1,100 / 0.82 ≈ 1,342. So an 18% drop needs a different starting month, and you must say which.
- **Monthly saving at 150 fewer tickets:** 150 × $14 = $2,100. Payback: $180,000 / $2,100 ≈ **86 months (about 7 years)**.
- **Monthly saving at 18% of 1,250 (225 tickets):** 225 × $14 = $3,150. Payback: ≈ **57 months (about 5 years)**.
- **Best case, all 1,250 tickets eliminated:** 1,250 × $14 = $17,500 per month. Payback: ≈ **10.3 months**. So a 9-month payback from ticket savings alone is impossible, even at zero tickets.
- **What 9 months requires:** $180,000 / 9 = $20,000 per month, which is 20,000 / 14 ≈ **1,429 avoided tickets per month**. That is more than your total monthly volume.

**Open questions that could change these:** Is the $180,000 one-time or annual? Does the memo count savings beyond agent time? Does it include the cost of running the automation? If the memo has other savings, it must name them and show them. Otherwise C3 is wrong, and the honest version of the memo says so.

## Absolutes and unsourced claims

- **"Universally prefer" (C5):** Ask for a survey with a sample size and question wording. If you don't have one, change it to a measured statement or delete it. One customer who prefers a human breaks "universally."
- **Sources never opened:** Treat every citation as unverified until you've read it. Mark each as "supports," "partly supports," or "does not support."

## What the record should show

Your own memo shows the problem. Your before-confidence from step 1 is the baseline. If the payback calculation fails, the honest result is "I was wrong about the payback," and that goes into the note to the VP, not into a rewrite that hides it. A text that reads well proves nothing about your thinking, and a model can produce one with none.

## Plain statement skeleton (fill in with your numbers)

"Automation costs $___ [one-time / per year]. Measured ticket volume fell from ___ to ___ per month after launch, which is ___%, from source ___. At $___ per avoided ticket, that saves $___ per month, so payback is ___ months. The main risk is ___."

If the payback comes out well beyond 9 months, the thing to test next is whether the budget buys something other than ticket savings, not whether the sentence can be polished.

## Unchecked and limits

- I have not verified any figure in the memo. I have only checked the arithmetic on the numbers you gave me.
- I don't know your cost base, your ticket definition, or what the 18% was measured against. These could change the calculations.
- I can't promise that the method makes your thinking better. It makes the gaps visible.

## Next action

Tonight, for 5 minutes: write your confidence number from step 1 and the one thing you'd need to see to change it. Tomorrow morning, start step 4 (the raw ticket data), because every other step depends on it.
