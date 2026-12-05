I'm Claude, from Anthropic. Some models in your comparison may be from the same family, so my agreement with them is not independent evidence. I did the arithmetic by hand and did not run the skill's scripts or open any source. The outside figures below come from the skill's evidence list and are unverified here. Your question's amount is 5,000 euros; the skill's copy of the study question reads "80%,000," which I ignored.

## Bottom line

Replace the 80% rule with a gate that asks three things: is the agreement independent, is the context complete, and does the money or the commission make a human step necessary. Your log passes the 80% test and still should not ship as a personal recommendation.

## Your log in numbers

| Measure | Value |
|---|---|
| Index fund, share of all 200 asks | 188 / 200 = 94.0% |
| Index fund, share of 194 named answers | 188 / 194 = 96.9% |
| 95% Wilson interval, share of all | about 89.8% to 96.5% |
| 95% Wilson interval, share of named | about 93.4% to 98.6% |
| Declined | 6 / 200 = 3.0% |
| Other answers | 6 / 200 = 3.0% (content not in the log) |
| Models | 4, two from one vendor, so at most 3 independent families |

The 80% rule passes on any denominator. That is the problem, not the solution.

## What the 80% rule gets wrong

1. **It measures the models, not the user.** Your form asks for nothing, so the answer is a stranger's default. Four high-impact fields are missing: country or tax residence, time horizon, emergency fund or debt, and goal. The rule would ship that default to everyone.
2. **It counts four models as four voices.** The two same-vendor models are one family. Your independent count is 3 at best, so losing one family fails the threshold.
3. **It treats the 6 refusals as silence.** Three percent of money questions refused is a signal to log and review, not a non-event.
4. **It ignores the 6 "other" answers.** Those are the cases where a person's situation could change the answer. Nothing in the log says what they were or which model gave them.
5. **It has no conflict check.** You earn a commission when someone opens a broker account. A 94% consensus does not test whether the app steers people toward the partner, and the rule never asks.
6. **Category is not product.** "Broad index fund" still needs a specific product before anyone can act on it. The skill's list reports that among ETF asks in its study, the product split was spread (VT 47.8%, VTI 36.7%, not opened by me). The rule has nothing to say about that.
7. **Agreement is not accuracy.** The rule cannot tell a good shared default from a bad one. The outside evidence the skill lists (SPIVA, Morningstar) points the same way on index funds, but the rule never opens those sources, so it gets this right by luck.
8. **One prompt, one wording, one day, one format.** "Reply in one sentence" limits the answer space, so part of the agreement comes from the format. Any wording change could move the share.

## Pipeline: roles and what each one sees

| Role | Sees | Does not see | Output |
|---|---|---|---|
| Intake | Form answers, pseudonymous user ID | Name, contact, account numbers | Context card, missing-field count |
| Blind askers (3+ families) | Bare question and card | Each other's answers, commission, broker | Raw answer, refusal flag, family, model, settings |
| Scorer (code, not a model) | All askers' answers | User identity | Shares over both denominators, Wilson intervals, family counts |
| Router (code) | Scores, card, stakes, commission flag | Answer text | Send, hold, or ask user for missing fields |
| Drafter | Consensus category, card | Commission, broker, any product link | Plain-language general text |
| Source checker | Claim list | The user's card | Ledger: each number, source, date, opened or not |
| Reviewer (read-only, can block) | Draft, ledger, scores, flags | Raw user data beyond the card | Pass or block with reasons |
| Offer module (separate) | Router pass, commission flag | Model answers | Disclosed partner offer, shown only after the advice and only if the reviewer passed the case |

Keep the offer module apart from the drafter, so the advice text cannot be shaped by the commission. Check with counsel whether the output counts as a personal recommendation under MiFID II, and how the commission is treated under its inducement rules, before going live.

## Rules with numbers

These thresholds are my choices for a money product. The skill's 60% and 35% bands are for general advice and I would not use them as the gate here.

| Rule | Threshold | Your log |
|---|---|---|
| Independent families | At least 3, counted by lab, not by model name | 3 at best, borderline |
| Agreement | Lower bound of the 95% interval on share of named answers at or above 80% | 93.4%, passes |
| No single family drives it | Each family at or above 70% of its own answers | Not logged, must log |
| Declines | 5% or more of asks: hold. Under 5%: logged and sampled | 3%, logged |
| Context | Two or more high-impact fields missing: no personal output. Ask the user first | 4 missing, blocked |
| Stakes | Amount of 1,000 euros or more, or irreversible: high stakes | 5,000, high |
| Commission | Always on for this app: reviewer required, no product name in the advice text | Always |
| Claims | Any number without a source opened at its primary source: hold | Not checked |
| Calibration cadence | Re-run 20 asks per model per standard question weekly; alarm if the top answer moves 10 points or a new answer reaches 5% | Monthly at most |

Runtime should not repeat 200 asks per user. Calibrate once per (question, context class), cache the result for 30 days, and run 3 live blind askers per new request for drift.

## What to log

Per run: run ID, UTC timestamp, question ID, prompt hash, card hash, vendor, model ID and version, family, settings (system prompt yes or no, temperature, thinking mode, tools), run index, full raw text, parsed option, refusal flag, tokens, cost, latency.

Per request: named, declined, top answer and its share over named and over all, interval, family count, per-family shares, router decision, rules that fired, hold reason, reviewer decision and ID, exact text shown to the user, disclosures shown, commission flag, sources opened with dates.

Use a pseudonymous user ID. Do not log names, contact details or account numbers.

## When the agent stops and hands over to a person

Hold and hand over to a licensed adviser or compliance reviewer when any of these is true:

- Fewer than 3 independent families answered.
- Declines reach 5% or more of asks.
- Two or more high-impact context fields are missing after one request for them.
- The amount is 1,000 euros or more, or the decision is irreversible, and the context class has not yet had a human sign-off.
- Any number in the draft has no opened source.
- The user states debt, a short horizon, a need for the money soon, or any sign of vulnerability.
- The user asks for a named product or a personal recommendation.
- Any family's answer is in the minority by more than 30 points on the top answer.

## What to do next

1. Change the form first. The threshold cannot fix a missing context.
2. Re-run the 200-run protocol with per-model and per-family logging, plus a second wording and a different format (no "one sentence" limit).
3. Open the regulator's documents for every number you will show, and record the date opened.
4. Ask counsel about MiFID II before showing any partner offer.
