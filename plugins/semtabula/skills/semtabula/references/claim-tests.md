# Testing a claim

A claim in a messy draft feels true because you wrote it. The ledger gives each one a fair trial. Each claim gets one or more
of six tests, recorded in the `test` field joined with `+`, with a `result` that says what the test showed.

| Test | What you do | What counts as done | Typical for |
|---|---|---|---|
| example | Work one concrete case through with real numbers or names | The case is written out, and it could have failed | Any claim; weakest alone |
| counterexample | Search for one case that breaks the claim | You looked, and either found one (then narrow the claim) or say where you looked | "always", "never", "everyone", "nobody", "the only" |
| source | Find the primary source, open it, note author, year and the limit | A citation you opened, with what it does not show | Facts about the world, research claims |
| calc | Do the arithmetic, show the steps, name the base | Steps and units written, result compared with the claim | Anything with a number |
| reversal | State what observation would show it false | A concrete observation, or "none", which means rewrite the claim so something could contradict it | Causal and predictive claims |
| so-what | State what changes in a decision if it is true | A concrete action or "nothing", which means drop it or merge it | Claims that decorate the text |

Status values: `open` (untested), `holds` (survived a test), `changed` (the claim was rewritten after the test; put the new
wording in `result`), `dropped` (removed; the reason goes in `result`).

## Rules `claims.py check` enforces

- `holds` or `changed` needs a `test` and a non-empty `result`.
- A numeric claim needs `calc` or `source`, not only an example. One case is an illustration.
- An absolute claim needs a `counterexample` attempt.
- A `dropped` claim needs the reason.
- Test kinds are only the six above.

It cannot check the truth of the result. That is the reviewer's job.

## Worked example (all numbers computed here)

Draft sentence: "Roughly half of customers leave within a year at our 4.1% monthly churn."
- Type: quant. Flags: unsupported.
- Test `calc`: a customer who survives each month with probability 1 - 0.041 = 0.959 survives 12 months with probability 0.959^12 = 0.605. So 1 - 0.605 = 0.395 leave, about 39.5%, not half.
- Result: claim changed to "About 4 in 10 customers leave within a year at 4.1% monthly churn." Status: `changed`.
- A second check: if the churn is not constant across the year (new customers usually leave faster), this is an approximation. Say that in `unchecked`.

Draft sentence: "Nobody ever cancels an annual plan early."
- Flags: absolute. Test `counterexample`: ask where cancellations of annual plans are recorded; if the data shows even one case (refund requests, chargebacks), the claim is false as written.
- Result: a sentence built from the person's own cancellation log, with its real counts. If they have no log, the status stays `open` and the missing count goes in `unchecked`; the agent never supplies a plausible figure.

## Evidence ladder for `source`

From weakest to strongest, say which rung you stand on: your own memory; one anecdote; a blog post by an expert; one study; several
studies; a meta-analysis. A meta-analysis with a small average effect (the writing-to-learn reviews in `EVIDENCE.md` report
small effects) supports "usually helps a little", not "always works". Quote the limit with the number.

## The depth check

For any mechanism you claim to understand ("this works because..."), write it out step by step as if explaining it to someone who
will ask "and then?" after every step. Where you cannot answer, you have found a gap. People tend to feel they understand
complex phenomena far better than they do, and the illusion is strongest for explanations of how things work (E7). The ledger
column `flags` marks where the draft skipped a step; the depth check is how you find the ones the script cannot.

## What the ledger is not

It is not a truth machine, and it is not a grading of the person. A session with six `open` claims and an honest `unchecked`
list is better than one with twenty `holds` and no sources.
