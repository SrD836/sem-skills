**Mode: 2 (audit the finished memo), then 4 (recover ownership of it).** I have not seen the memo or the sources, only the five lines, so the checks below use only those lines.

## What the five lines already show

Before opening anything, the memo's own numbers conflict:

- **Tickets:** 1,250 to 1,100 is a drop of 150, or 12%. The memo also says 18%. Either the two figures measure different things or one is wrong.
- **Payback:** $180,000 over 9 months needs $20,000 of savings per month. At $14 per avoided ticket, that means about 1,430 avoided tickets a month. The memo's own drop is 150 a month, which gives about $2,100 a month and a payback nearer 86 months. The 9-month claim can only hold if the memo counts savings it never shows.
- **"Universally prefer":** an absolute. Unless a survey covers that exact question, it is unsupported, and one counterexample breaks it.
- **"$14 per avoided ticket":** a number with no shown inputs. It needs handle time and loaded cost per agent hour.

Treat the memo as unverified until these are settled. Do not send it with these figures.

## Step by step, about 6 hours

**1. Decide the Monday question (15 min).** Options are to send the memo with only verified numbers, or to tell the VP it is still being checked and ask for Tuesday. Do not present unverified figures as facts to a VP, and you are responsible for them even though a model drafted them.

**2. Write your "before" (20 min, before reopening the memo).** On a blank page, write what you believed about the investment and your confidence from 0 to 100. "I wanted the budget" is an honest entry. This is the before-state of the receipt.

**3. Build a claim table (1.5 h).** List all 11 numbers and the 3 sources. For each: page, the claim, the source, whether the source says it, and how you will test it. Mark anything unsourced as `unchecked`. Do not replace a missing number with a plausible one. If you save the memo as a plain text file, I can run `claims.py extract` on it to produce the ledger.

**4. Fix the internal arithmetic (30 min).** Decide which ticket figure is correct and what period and definition each uses. Write the payback as a calculation with steps. If the payback needs savings the memo never mentions, name those savings or drop the claim.

**5. Pull the real data (1.5 h).**
- Ticket counts from your ticketing system, monthly, for 6 to 12 months before and after launch.
- Average handle time per ticket type.
- Loaded cost per agent hour from finance.
- The breakdown of the $180,000 from whoever owns the budget.

Then recompute the avoided tickets and savings yourself. Check whether the drop could come from seasonality or a product change instead of automation.

**6. Open the 3 sources (45 min).** For each one, find the sentence that supports the claim. If a source does not say it, cut the claim or mark it open.

**7. Rewrite the weak lines (1 h).**
- Replace "universally" with what the data or survey shows, or say no survey was done.
- Replace each unsupported number with a calculation from step 5, or remove it.
- Add one rejected alternative, such as a smaller pilot, and say why you rejected it. A memo that considers no alternative is a warning sign.

**8. Write your "after" and check the result (30 min).** Record what changed in your mind, what surprised you, and what is still unchecked. Then state the main claim in at most 2 sentences and 45 words. If it cannot be stated plainly, the thinking is not finished.

**9. Decide on Sunday, not Monday morning (30 min).** Either send the verified version, or send a shorter memo that requests a pilot or a later review date. Keep a 30-minute buffer for surprises in the data.

## What I cannot tell you yet

Whether the investment is good. The five lines show that the memo's arithmetic does not support its payback and that its sources are unchecked. They do not show that automation is a bad idea. Only the real ticket data and cost figures can answer that, and if the data supports the investment, the memo can be sent with confidence.

If you paste the full memo as text, I can run the claim extraction and the consistency checks on all 11 numbers.
