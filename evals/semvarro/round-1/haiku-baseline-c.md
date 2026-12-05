**No-go on signing this month.** Revisit with a pilot only if our own edit log shows the edits are mostly knowledge gaps.

**The numbers don't support $40,000 a year**

| Item | Our figure |
|---|---|
| Platform cost | $40,000/yr, about $3,333 per report |
| Finance-lead edit time now | 10 edits × 5–20 min ≈ 10–40 hours/yr |
| Value of that time at $120–200/hr | about $1,200–8,000/yr |
| Break-even | about 200–330 hours/yr, or roughly 2 hours per edit |

Even if the loop removed every edit, which is unrealistic, the time saved would be worth a small fraction of the price. The only case that justifies $40k is avoiding a costly error in a board report, and nothing in the vendor's materials measures that.

**The fit is weak for our volume**

- **The learning signal is thin.** Twelve runs a year means the curator sees a few dozen real corrections a year. It needs recurring patterns, and one-off edits won't give it those.
- **The knowledge is already curated by a human.** The finance lead writes all eight documents and reviews every report. If the edits are judgment or wording calls, a curator can't fix them. If they are gaps or stale facts, the finance lead can fix those directly.
- **The data is stable.** Two systems that have been stable for two years don't produce much drift for a curator to track.
- **The case study doesn't transfer.** A sales agent with high volume and an unstated control says nothing about whether a knowledge loop helps a 12-run report agent.
- **"3 times better" is undefined.** If it means edits per report fall from 10 to about 3, that's a measurable target. The vendor should state it.
- **The eight documents may already fit in context.** If they do, you may not need a platform to get most of the benefit. I haven't measured their size.

**What to do instead (about 4–6 weeks, mostly internal)**

1. **Diagnose the edits.** Have the finance lead tag every edit from the next three reports, or the last three if the history exists, into: wrong or stale fact in a document, missing knowledge, agent misread the data, wording or style, judgment call on the narrative.
2. **Fix the knowledge gaps directly.** Update the eight documents, keep a dated changelog, and load them into the agent's prompt. This is a few hours of finance-lead time.
3. **Measure for 3–6 months** against the baseline of 10 edits per report.
4. **Revisit only if** knowledge-gap edits are a large share (I'd suggest more than 40%) and still recur after step 2. Then run a paid pilot, not a platform contract. Replay the last 12 months of runs with and without the curator, and have the finance lead score the outputs blind.

**Evidence that would change my mind**

- The edit log shows most corrections are recurring factual or knowledge gaps that persist after we fix the documents.
- The vendor's replay of our historical runs shows at least a 50% cut in edits with no new errors, scored blind by the finance lead.
- The pilot is priced by outcome, runs about 90 days, has an exit clause, and lets us export all knowledge and traces.

**Questions to put to the vendor**

1. What exactly is "3 times better," on what metric, against what baseline?
2. How much of any lift comes from the knowledge loop, as opposed to the eight documents or prompt changes? Do you have an ablation with a control?
3. How many runs or corrections does the curator need before it changes anything? Would it learn from 12 runs a year?
4. Who approves curator changes? If the finance lead must, what's the review load per month?
5. Can we replay our own historical runs and edits before paying?
6. What are the exit terms, data export format, and price escalation?
7. How is board-level financial data stored and who can access it?
8. Can you give a reference customer with low run volume and similar review requirements?

**Decisions that are ours**

- Whether to sign now, and how to handle the CTO's push for a decision this month. A reasonable message: "we'll decide in 6 weeks with our own numbers."
- Who owns the eight knowledge documents and how much of the finance lead's time we will commit to tagging edits and maintaining them.
- The target we'll hold the agent to, such as edits per report, and the threshold for starting a pilot.
- Whether we accept any risk in board reporting without a review step, which is the only real argument for spending on the platform.
- The budget ceiling for any pilot.
