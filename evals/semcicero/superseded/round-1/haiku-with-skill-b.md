I could not read the semcicero skill files: the permission to read `C:\Users\user\.claude` was denied. The scripts (`lift_calc.py`, `plan_audit.py`) therefore did not run. I worked the method by hand from your brief. The reviewer agent was not run because nothing is about to be published. Tuan Le's post is also something I know only from your summary, so I have not checked its quotes or the 72%/22% figure.

## Verdict: do not ship either change as proposed

**1. The 20-second "Analyzing 14 airline databases" screen fails the ethics gate.** Your check takes under one second, so the screen would show work that is not happening. That is a false statement about the product, made to users who are deciding whether to hand over a claim. The labor-illusion research (Buell & Norton, 2011) is about making real effort visible, not inventing it. A fabricated "14 databases" claim is also a checkable factual claim you may not be able to support. Under EU consumer rules on misleading commercial practices, this is a legal exposure, not just a copy choice. Please check that with counsel.

**2. "You are losing up to 600 euros" changes the claim, not just the frame.** Loss framing studies hold the outcome constant and vary the wording. Here the new headline asserts something different: that the user is already losing money. About 1 in 5 cases can get 600 euros, and most get 250 or nothing. For most visitors the headline is false. The 72%/22% figure also comes from a risky-choice experiment, so it does not establish that a factual claim about someone's entitlement will convert better. Even if it did, a result that wins by misleading people should not be shipped.

**3. The test as designed cannot answer the question.** Using your numbers:

| Quantity | Per month | Per arm, 2 weeks (50/50) |
|---|---|---|
| Visitors | 3,000 | ~700 |
| Completed checks (2%) | 60 | ~14 |
| Claim starts (30% of completers) | 18 | ~4 |

- Detecting 30% → 40% claim-start among completers, at 80% power and alpha 0.05, needs about 356 completers per arm. At 60 completions a month, that is roughly 12 months.
- Detecting a 50% relative lift in completion (2% → 3%) needs about 3,800 visitors per arm, roughly 2.5 months.
- In two weeks you will have about 8 claim starts across both arms. Any difference you see will be noise.

## What to do instead

1. **Remove the fake progress screen.** If you want the result to feel substantive, show real steps the check actually performs, such as the distance calculation and the applicable regulation, each shown only when it runs.
2. **Use accurate copy, and test that.** For example: "Your flight may qualify for up to €600. Most eligible claims are €250." Show the amount that applies to this flight, based on the check's own output.
3. **Pre-register the test.** Pick one primary metric (claim starts per completed check, or per visitor). Set the minimum effect worth detecting, for example a 30-point relative lift. Compute the required sample from that. Write down a review date and a stop rule as a number, such as "stop at N completions per arm or on [date], whichever is later, no peeking." At your volume, that is likely 3 to 6 months, not 2 weeks.
4. **Track complaints and refunds** on the claims that start, by arm. If you earn a success fee, misleading copy raises refund, chargeback and regulatory risk, and that cost can exceed any conversion gain.

Open questions: Do you have the actual claim-start-to-payout data, so the value per claim is known? Does the check genuinely compute the per-flight amount, so the new copy can state it accurately? Which country's consumer rules apply to your visitors?
