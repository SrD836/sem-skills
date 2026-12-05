**No-go for this month.** For one agent, 12 runs a year and 8 documents, $40,000 a year buys a loop you can't use enough to justify it.

## Reasoning with your numbers

- **The signal volume is tiny.** 12 runs at about 10 edits each is roughly 120 corrections a year, all from one person. A knowledge loop needs the same problem to show up across several runs. You have one run a month.
- **Price per unit of work.** $40,000 over 12 runs is about $3,300 per report, or about $330 per hand edit. That is my arithmetic.
- **The best case is small.** If "3 times better" meant 10 edits fall to about 3, you would save about 7 edits per report. At 5 to 10 minutes each (my assumption), that is 6 to 12 hours of finance-lead time a year. Even at a generous hourly rate, that is a small fraction of $40,000.
- **The knowledge already has an owner.** Your finance lead wrote all 8 documents and reads every report. That person is already the source of truth, the reviewer and the correction channel. A curator would route their own corrections back to them for approval.
- **A person editing the documents directly is cheaper.** With 8 documents (below what I'd call curator territory, my rule of thumb), a monthly review does the job. A curator adds a reviewer step and a new place for errors to enter.
- **You don't need a copy of the data.** Two stable systems that hold the numbers should be read live through pointers. Keep the knowledge for definitions and how the report is built.
- **The vendor's evidence doesn't support the claim.**
  - The idea comes from the vendor's own blog, which publishes no measurements.
  - The case study says 250% more conversions but doesn't say how much came from the knowledge loop.
  - The sales agent has a different job: many runs and fast-changing information.
  - The nearest published numbers are mixed. One test had several agents writing one shared table and kept 72% of the facts, against 100% with one writer per page. A rewrite study saw accuracy fall when a context was rewritten with no reliable feedback.
  - So "3 times better" is an unmeasured promise. Ask what it is measured against.

## What to do instead (about a month, little cost)

1. **Log the corrections.** For the next report, have the finance lead record each edit: which document or data source it came from, and whether it fixes the agent's knowledge or is just this month's judgment. That sorting is the key evidence.
2. **Fix the knowledge directly.** Edits that repeat go into the 8 documents. Give each an owner, a source and a last-checked date.
3. **Replace copied numbers with pointers.** Each pointer should say where the data lives, how to query it and how to check it still works.
4. **Add a simple flag field.** The agent notes what it couldn't find or found inconsistent, with evidence. It doesn't edit anything.
5. **Review monthly.** Spend 30 minutes after each report on the flags and the correction log.
6. **Build a baseline.** Collect 10 to 12 past reports with what a good result looks like. Run them without the documents, with the current ones, and after the fixes. Repeat each at least 3 times.

## What would change my mind

- **Most corrections trace to knowledge.** More than half of the ~120 yearly edits are caused by missing or wrong knowledge, and the same ones recur after you fix the documents.
- **The fixes don't hold.** Edits don't fall after your manual fixes, for reasons a curator could address.
- **The scope grows.** You add more agents or workflows, or more people write the knowledge, so signals multiply.
- **The sources start to change.** If the two systems begin changing often, the documents will go stale faster than a monthly review catches.
- **The vendor shows a controlled result.** It should be from a setting close to yours, with the knowledge loop isolated.

## What to ask the vendor

1. What was measured, against what baseline, and over how many runs? What does "3 times better" mean?
2. In the sales case study, how much of the 250% came from the knowledge loop? Is there a control group or an ablation?
3. Do you have a customer with one workflow of around 12 runs a year? What did they gain?
4. Does the curator apply small changes or rewrite documents? Is the old version kept?
5. Who approves changes to definitions, and can approval be required per document?
6. How do you handle text in flags or traces that tells the agent to do something?
7. Can we do a paid pilot of 2 to 3 months with a pass/fail gate and a no-penalty exit? Can we export our documents, flags and change history?
8. How does the price scale with the number of agents, runs and documents?

## Decisions that are yours

- **Timing.** Whether to hold the CTO's timeline or take this to them as a one-month evidence test.
- **Time budget.** How much of the finance lead's time the logging and monthly review may take.
- **Success gate.** What result in the baseline test would justify a pilot, for example edits per report falling from 10 to a number you choose.
- **Who owns the loop.** Who runs the monthly review, and who approves changes to definitions (I'd say the finance lead).
- **Pilot terms.** Whether you'd accept a capped pilot if the evidence turns, and the price and exit terms you'd require.
- **Data sharing.** What the vendor may see of your board-report data.

## What I did not check

I haven't seen your 8 documents or the actual edit history. I'm assuming the edits mix real knowledge gaps with one-off judgment, and the correction log will show the split. I haven't verified the vendor's contract terms or pricing.

If you'd like, I can draft the correction-log template and the document front matter next.
