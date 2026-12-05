# Replacing the 80% agreement rule

## What the 80% rule gets wrong, using your log

1. **It measures consistency, not suitability.** 188 of 200 is 94%, so you pass easily. But the prompt has no user information, so the 188 identical answers are 188 identical guesses. The models agree because they share a default, "diversify, index fund". That says nothing about whether it fits this person. An unknown user could have a payday loan, no emergency fund, or need the money in 12 months.
2. **Your four models are not four independent votes.** Two are versions of one vendor's model, and all of them train on overlapping data. Agreement between correlated models is weak evidence. Check the per-model split of your 12 deviations. If they all come from one model, the "94%" hides that model.
3. **It treats the minority as noise, but the minority is the signal.**
   - The 6 refusals may be the models noticing that the question is underdetermined. That is arguably the correct behavior here.
   - The 6 "something else" answers might be "build an emergency fund first". That is the right answer for some users. Read all 12 by hand.
   - The rule can't tell a safe answer from a blocked one. With refusals excluded you get 188/194 = 96.9%, with them 94%. Both pass.
4. **It gates the prompt, not the response.** An 80% agreement rate on the test prompt says nothing about the answer a given user receives. If the gate runs offline, the 6% off-consensus answers still go out whenever they are sampled. At 10,000 users a day that is about 600 people.
5. **One prompt on one night doesn't cover real users.**
   - Even for this prompt, the 95% Wilson interval on 94% is about 90–96.5%.
   - Real prompts ("I'm 62", "I have debts", "is crypto good?") will behave differently.
   - The rule passes any prompt where models share a prior, whether or not the answer is right.
6. **It ignores the commission.** Nothing checks whether the answer leads to a paid account opening, or whether the user was told. Check how you clustered "broad index fund". A lenient grouping inflates agreement.
7. **There may be a regulatory problem.** In the EU, a personal recommendation to invest, with no suitability assessment and a pay-per-account incentive, is likely to fall under investment-advice and conflict-of-interest rules (MiFID II). I'm not a lawyer, so get compliance advice before launch.

**What your agent should say to this prompt today:** a short general answer plus questions. For example: "It depends on your situation. Usually the order is emergency buffer, then high-interest debt, then a broad low-cost fund if you won't need the money for 5+ years. Tell me X, Y and Z." It should include no partner link.

## Pipeline: roles and what each sees

| # | Role | Type | Sees | Does not see |
|---|---|---|---|---|
| 1 | **Intake form** | Code | n/a | n/a |
| 2 | **Triage** | Small LLM + code | User message, profile | Partner info |
| 3 | **Planner** | LLM, 2 vendors, k=5 samples | Profile, amount, catalog of vetted *categories* | Commission, partner brand |
| 4 | **Critic** | LLM, a different vendor from the planner | Profile and planner's JSON output | Planner's reasoning |
| 5 | **Rules engine** | Deterministic code | Profile, planner output, critic verdict | n/a |
| 6 | **Composer** | LLM | Approved JSON and a fixed disclosure template | n/a |
| 7 | **Human reviewer** | Person | Everything, plus the log | n/a |

- **Intake form:** collects 6 required fields:
  - age band
  - country
  - horizon in years
  - months of emergency savings
  - high-interest debt (yes/no)
  - risk tolerance (1–5)
- **Triage:** sorts each request into education, personalized suggestion or out of scope (tax, leverage, crypto, distress).
- **Planner:** outputs JSON with a ranked category, assumptions, missing info and confidence. Hiding the commission from it is deliberate, so the advice can't be biased by it.
- **Composer:** can't change the recommendation. The partner link is a template slot, shown after the advice and labeled as commission-bearing.

## Rules with numbers

- **Profile gate:** all 6 fields present for a personalized answer. Otherwise the agent gives education mode only, asks for the missing fields and shows no partner CTA.
- **Hard overrides** (the rules engine wins over the LLM):
  - Emergency fund under 3 months of expenses: the first suggestion is building the buffer.
  - Debt above about 8% APR: pay it down first.
  - Horizon under 3 years: savings or money-market products only.
  - Horizon of 3–5 years: cautious mix, with a note.
  - Horizon of 5 years or more: a broad index fund is allowed.
- **Banned from autonomous output (0%):** single stocks, crypto, leverage, derivatives, and anything outside the catalog.
- **Consistency, now per live request and on the decision, not the text:**
  - Run k=5 samples across 2 or more vendors.
  - Require 5/5 on the action (answer, ask or hand over) and at least 4/5 on the category.
  - Any refusal on a complete profile counts as disagreement and leads to a handoff.
- **Critic:** it must pass every rubric item:
  - suitability
  - no promised returns
  - risk stated
  - no unsupported claims
  
  Allow one retry, then hand over.
- **Partner CTA:** show it only if the category the planner chose without knowing the commission is one the partner sells. Log whether it was shown.
- **Size threshold:** amount over €25,000, or over 50% of stated liquid savings, goes to a human. Tune this with compliance.
- **Regression suite:** about 50 synthetic profiles × 4 models × 5 runs before every prompt or model change. Pin exact model versions.

## What to log

Per request:
- request ID and a pseudonymous user ID
- profile snapshot and form version
- prompt and template versions
- model ID, version, vendor and parameters for every call
- raw outputs, parsed category and action
- critic verdict per rubric item
- which rules fired
- final route (answered, asked or handed over)
- the exact text sent
- whether a CTA was shown and the disclosure version

Later outcomes:
- click and account-open outcome
- human decision and time taken

Also log refusals separately, with the model name. Minimize personal data under GDPR. Set the retention period with compliance, since advice records can have mandatory retention.

**Audits:**
- **Weekly:** read all handoffs and disagreements, plus 50 random answered cases.
- **Monthly:** compare the rate of broker-relevant recommendations for identical profiles with and without the CTA. Alert if the rate rises more than 5 points.

## When to stop and hand over to a person

- The user insists on a specific product while the profile is incomplete.
- Any size-threshold hit (above) or an unsupported country.
- Distress signals: debt trouble, "all my savings", job loss, gambling. Also under-18 or other vulnerability.
- Tax or legal questions, or anything outside the catalog.
- The planner's samples disagree on the action, the planner and critic disagree after one retry, or the critic fails twice.
- A refusal from any model on a complete profile.
- The user asks "is this guaranteed?" or complains.
- Suspected prompt injection.

While waiting, the user sees a holding message that gives no investment advice and no CTA. Set a response target such as 1 business day.
