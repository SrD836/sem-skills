**No-go on the platform this month. Instead, run a free two-month trial of the process it would automate, using your finance lead's existing edits as the signal. Revisit if the trial shows the edits are mostly knowledge gaps and the workflow count grows.**

## The numbers

- **Payback is out of reach on this workflow.** Assume each manual edit takes 10 minutes and the finance lead's time is worth $100/hour (my assumptions; replace them with yours). Current edit time is about 10 edits × 10 min × 12 reports ≈ 20 hours/year, roughly $2,000. Even if the platform removed every edit, it would save about $2,000 against a $40,000 fee. To break even at $100/hour you would need to save about 400 hours/year, about 33 hours per report, which this workflow cannot produce.
- **The signal is small.** 12 runs a year means at most 12 measurable outcomes per year. You cannot tell a 3x improvement from noise in a year of runs, so the vendor's claim cannot be tested on your workflow in any reasonable time.
- **Knowledge drift is low.** The two source systems have been stable for two years, and the 8 documents have one owner who already reads every output. The main risk the curator would address (stale knowledge) is small here.
- **The valuable data is being thrown away.** The roughly 120 edits a year are the best possible signal, and nobody records them. That is the gap to close first.
- **Eight documents is below the size where a curator pays off.** Manual review with a simple audit is enough at this scale (my judgment).

## What to do instead (about 2 months, mostly the finance lead's time)

1. **Log every edit.** For each of the next 3 reports, record what changed, the reason (missing fact, wrong fact, wording, judgment) and which document it should have come from. This takes the finance lead a few minutes per report.
2. **Take a baseline from past reports.** Using the last 6 to 12 reports and the edits she made to them, sort the edits by reason. If most are knowledge gaps, the knowledge approach has something to fix. If most are judgment or narrative, no platform will remove them.
3. **Fix the documents by hand, monthly.** Add an owner, source and check date to each of the 8 documents. Update them from the edit log in a 30-minute monthly review.
4. **Add a data check.** A one-line check per source system that confirms the agent is reading the right fields. This is cheap and catches the failures that matter most in a board report.
5. **Set a target.** For example, edits per report falling from 10 to 5 within 3 months, with no increase in errors reaching the board.

## What would change my mind

- The baseline shows most edits are knowledge gaps, and the manual loop above does not reduce edits after 3 to 4 cycles.
- You add several more recurring agent workflows (say 5 or more, or 50+ runs a year in total), so the platform's fee is spread across enough work to pay back.
- The vendor runs a blinded test on your own past reports with a control group (agent without curator vs. with curator), and shows fewer edits and errors, with the results reported in a form your CTO and finance lead can check.
- Pricing moves to usage-based terms with a pilot exit clause.

## Questions for the vendor

1. What exactly does "3 times better" measure, against what baseline, and in what workflow? Can you share the raw numbers?
2. Can you show a result on a recurring report-type workflow (not a sales agent) with a control group? How many runs did it take to see the effect?
3. How much of the 250% conversion gain did the knowledge loop cause, compared with the agent, the model or the prompt alone?
4. What does the curator read and write? Can it change a document without a human approving it? Can we require approval for definitions?
5. Are our documents exported as plain files we can keep if we leave? What is the exit cost?
6. How are tainted inputs (text in flags or traces that tries to give orders) handled?
7. What is included in the $40,000? Are curator model tokens and review time extra?
8. Can we run a pilot on our last 12 reports with our own edits as the answer key, with a no-fee or refundable exit?
9. Which customers run this on finance or board reporting, and can we speak to one?

## Decisions that are ours

- **Whether the finance lead can own the 8 documents and do the monthly review.** This is the real cost, and it is not in the vendor's price.
- **Whether a board report error is acceptable, and what a reviewed error costs us.** The vendor's value case rests on fewer errors, but we have not measured how many errors reach the board.
- **Who approves a change to a business definition** (for example, what ARR means). The platform does not decide this for us.
- **Whether to tell the CTO that the decision is "not this month, and here is what we will know in 2 months".** The CTO's enthusiasm is a reason to move quickly on the trial, not on the purchase.
- **Which success metric we will accept before any future purchase.** Write this down now, before any vendor numbers arrive.

I did not check the vendor's blog or the sales case study beyond your summary, so my reasoning relies on the numbers you gave me and my stated assumptions. If you give me the real edit times or the finance lead's rate, I can rerun the break-even.
