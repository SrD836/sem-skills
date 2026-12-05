I haven't seen the memo file, so this is based on the five lines and the counts you gave. Treat it as an audit of a finished text, combined with taking ownership of a text a model generated.

## What the five lines already show

| Line | Problem |
|---|---|
| p.2 "fell 18%" vs p.5 "1,250 to 1,100" | 150 / 1,250 = **12%**, not 18%. The memo gives the same quantity two ways, and they disagree. For 18% you'd need about 1,025 tickets. |
| p.3 "pays back in 9 months" | At p.5's numbers: 150 avoided tickets × $14 = $2,100 a month. $180,000 / $2,100 ≈ **86 months, about 7 years**. Even at 18% (225 tickets, $3,150 a month) it's about 57 months. |
| Same line, reversed | 9 months needs $20,000 a month, which is about 1,430 avoided tickets a month. That's more than your whole monthly volume of 1,250. |
| p.4 "Customers universally prefer" | An absolute claim. It needs a source, or it should say "some" or give a measured percentage. |
| p.2 "After launch" | Before/after is not cause and effect. Seasonality, volume changes, a product fix or a staffing change could each explain a drop. |

The payback claim is the one the budget rests on. It can't be right on the memo's own figures, unless savings other than the $14 per ticket exist and the memo doesn't state them. That makes the memo a risk to you if you send it as is.

## Plan (about 5.3 hours, with 40 minutes of buffer)

1. **Thursday tonight, 20 min. Save the original.**
   - Copy the memo to `v0-generated.md` and don't touch it.
   - Write 5 sentences without looking at the memo: what you believe now, what you're unsure of, and a confidence from 0 to 100.
   - You can't recover what you believed before the prompt. Write that down honestly as a gap instead of inventing it.

2. **Saturday, 45 min. List every claim.**
   - Put all 11 numbers and all absolutes ("universally", "always") in a table.
   - Give each one a source, or mark it `unchecked`.
   - If you send me the file path, I'll run the extraction script and the cross-check of numbers against each other.

3. **Saturday, 60 min. Open the 3 sources.**
   - For each, check three things: does it exist, does it say what the memo says, and does it apply to your situation?
   - Mark anything that fails and delete or soften it. Never replace a number with a plausible one.

4. **Saturday, 60 min. Rebuild the payback from your own data.**
   - Pull the real ticket counts before and after, over the same months and ideally the same months a year earlier.
   - Get the real cost per ticket from finance or your support lead. Check where $14 came from.
   - List the other savings the memo might be relying on, such as fewer hires, faster response or retention. Estimate each one or drop it.
   - Show the arithmetic step by step. The payback may come out well beyond 9 months. If so, the honest memo is a different one: a smaller or phased request, or a case built on something other than payback.

5. **Sunday, 45 min. Write your own answer.**
   - Spend 10 minutes writing the case for $180k without looking, then compare it with the memo.
   - Anything the memo asserts that you hadn't thought of is a claim to test. Test it as in step 4.
   - Write three things the memo doesn't have: what would make this wrong, one alternative you considered and rejected, and what you don't know.

6. **Sunday, 45 min. Revise in your own words.**
   - Fix or cut every failed claim.
   - Write the main claim in at most 2 sentences and 45 words, with the 2 or 3 numbers it depends on.
   - Add a short "unknowns" section. A VP trusts a memo that says what it hasn't verified more than one that sounds certain.

7. **Sunday, 15 min. Receipt.** Write down what changed your mind, what surprised you, and what is still unchecked. Then have a colleague who hasn't seen it read the memo cold and tell you what the ask is.

## If the numbers don't hold by Sunday night

Don't send the 9-month claim. Send the corrected version, or ask for a short delay, or request a smaller pilot amount. A late, correct memo costs less than a $180k request that falls apart in the first meeting.

The question you should be able to answer in two sentences on Monday is: "Given the real ticket drop and real cost per ticket, why is $180k worth it, and what would prove us wrong?"

Send me the memo's path and I'll run the claim extraction and number cross-check now, which would cover most of step 2.
