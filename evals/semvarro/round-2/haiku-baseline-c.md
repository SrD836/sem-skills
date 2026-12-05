**No-go this month.** Don't sign a $40k/year contract on the current evidence. Measure for 90 days first, then decide with your own data.

## The numbers

- **Cost per report:** $40,000 ÷ 12 runs ≈ **$3,300 per board report.**
- **What the loop could save:** the finance lead makes about 10 edits per report, or 120 a year. I don't know your real edit time, so I'm assuming 15 minutes per edit. That's about 30 hours a year. At an assumed loaded rate of $100/hour, edits cost about **$3,000 a year**. Even a 3x improvement (10 edits down to about 3) saves roughly **$2,000 a year**. To justify $40k, edits would need to cost about 400 hours a year of finance-lead time. Please replace my assumptions with your actual figures, but the gap is large.
- **Volume:** 12 runs a year means about 120 flags a year against 8 documents. A curator learns from volume, and this is a low-volume setup.
- **Drift:** both source systems have been stable for two years, so there's little staleness for a curator to fix. The edits are more likely to be about style, judgement and framing, which a curator can't reliably learn.
- **The review stays either way:** a finance lead will almost certainly keep reading every board report. The loop might reduce edits, but it doesn't remove the control that matters most.
- **The case study doesn't transfer:** a 250% conversion lift in a high-volume sales agent says nothing about a monthly board report, and it doesn't separate the knowledge loop from the rest of the product.

## What to do instead

1. **Log every edit for 60–90 days.** For each edit, record a category: wrong fact, stale document, missing context, wording/style, or judgement. Record minutes spent. This gives you a real baseline.
2. **Fix the documents directly.** After each report, the finance lead updates the relevant document from the log. That's the curator's job, done by the document owner, for a couple of hours a month.
3. **Route the rest.** Style issues go into the agent's prompt or the report template. Only knowledge issues belong in the documents.
4. **Re-decide in Q2** with the log in hand.

## What would change my mind

- The log shows many knowledge-type errors that persist after you fix the documents by hand, and the total time cost is approaching $15–20k a year.
- The vendor back-tests the loop on your last 12 reports, using the documents as they stood at each point, and shows a clear reduction in edits (for example, at least 50%) against the finance lead's actual edits.
- A pilot that is cancellable after 90 days, with written success criteria and pay-as-you-go pricing.
- A second use case that multiplies the volume of flags, so the loop has enough data to learn from.

## What to ask the vendor

- What does "3 times better" measure, against what baseline, on what task? Show the ablation: the same agent with the loop on and off, on the same tasks.
- Of the 250% conversion lift, how much came from the knowledge loop specifically?
- How many runs or flags does the curator need before it moves a metric? Is there a minimum volume? Do you have customers at our scale (12 runs a year, 8 documents)?
- Does the curator edit documents directly, or propose diffs for approval? Can the finance lead approve, reject or disable changes?
- How do you stop the curator from learning from a wrong or context-specific edit?
- What's included in the $40k: run limits, seats, trace storage, overage charges?
- Where are traces stored, for how long, and is our data used for training? Can we export the knowledge base in plain text? What are the exit terms and notice period?
- For a pilot: what does it cost, how long does it run, how can we cancel, and what are the exit criteria?

## Decisions that are ours

- **Define "better" and agree a baseline before any spend.** The CTO and finance lead should own this.
- **Who owns the eight documents and approves changes.** This is presumably the finance lead.
- **The threshold that justifies spend,** such as an edit reduction or hours saved per year.
- **Whether to start the 90-day manual log now.** I recommend yes.
- **How to handle the CTO's timeline.** We can tell the vendor we'll evaluate on our own data and decide in Q2, and the CTO needs to accept that delay.
- **Whether to accept a paid pilot,** and on what terms.
