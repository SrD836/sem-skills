**Mode 4: buyer review.** I computed the figures by hand because the script run needed approval, and no independent reviewer has checked them. An independent check would help before you sign.

## What the options cost per pallet

Definitions:
- A **completed pallet** is one scanned out within 90 minutes of scan-in, as counted by the vendor's own system.
- **Take-or-pay** means you pay for at least 400,000 pallets a year whether or not you send them.

| Option | Year 1 at 600k | At 400k | At 300k | Year 5 at 600k |
|---|---|---|---|---|
| Today (3.60, assumed flat) | 3.60 | 3.60 | 3.60 | 3.60 |
| Vendor offer | 2.90 | 2.90 | **3.87** (you pay for 400k) | 3.39 |
| Buy 10 cells | 1.35 | 1.92 | 2.50 | 1.35 |

- **Vendor price path:** 2.90, 3.02, 3.14, 3.26, 3.39. The 5-year average is 3.14.
- **Vendor saving:** against a flat 3.60, it falls from 0.70 per pallet in year 1 (about 420,000) to 0.21 in year 5 (about 124,000). Over five years that is about 1.4M, and it only holds if today's cost stays flat and is fully avoidable.
- **Your own cells:** the capital charge is about 380,000 a year (1,850,000 over 7 years at 10%). Maintenance and insurance add 185,000 and supervisors 124,000, so the fixed cost is 689,000 a year. Add 0.20 per pallet for energy and exceptions.
- **Break-even volume:** buying beats the vendor's year-1 price above about 255,000 pallets a year. It beats today's 3.60 above about 203,000.
- **Stress tests:** capex up 25% gives 1.58 at 600k and 2.28 at 400k. Doubling the supervisors adds 0.21.

Buying looks about 1.5 per pallet cheaper, but I don't trust that gap. It leaves out:
- Whether 10 cells can move 600,000 pallets inside 90 minutes. You didn't give a capacity figure.
- Installation, integration with your warehouse system, safety work, spare parts and downtime.
- Dock labour the robots don't replace, such as loading and unloading.
- A learning curve, since you have never run robots.

A gap that large usually means either the vendor's margin or costs missing from my list. Probably both.

## Accept?

**Not as written. Negotiate, and test before committing.** Three problems in the offer:

1. **The vendor controls the measurement.** Completion is counted by its own system and it keeps all the data. You can't audit your bills, you can't prove poor performance, and you can't switch later.
2. **The volume risk is yours, and the price climbs.** You pay for 400,000 pallets whatever you send. The 4% yearly rise eats most of the saving by year 5.
3. **You are locked in.** No other automation vendor on the dock for 5 years, and exit takes 12 months' notice plus a fee of 6 months of billing. That is about 435,000 if it means the minimum volume, or about 870,000 at 600k pallets. It is ambiguous, so get it defined.

**Changes to ask for:**
1. **Measurement and data:** completion is measured from your own warehouse-system scans, or a joint log you can audit. You get a copy of all data about your pallets. Pallets that miss 90 minutes are not billed, and a service-level penalty applies.
2. **Volume and price:** a minimum of about 250,000 pallets, or a ramp-up with shortfall credits. Cap the yearly rise at 2% or at inflation, and step the price down above 600,000 pallets.
3. **Exit and exclusivity:** exclusivity limited to the zones the robots automate. A fixed, written exit fee. Termination for cause if service levels are missed. A right to buy the machines at residual value.

Also check the damage cover. 5,000 per incident may be well below the value of some freight loads. Ask about deductibles, exclusions, and who is liable to your customers.

## Decision memo

```
DECISION: negotiate, then a short pilot; do not sign as drafted   Confidence: low, because 10-cell capacity and the vendor's real costs are unknown
JOB: a pallet scanned out within 90 minutes of scan-in, undamaged; counted by YOUR scans, not only the vendor's
NUMBERS: own cost 1.35/pallet (capital 0.63, running 0.72) at 600k; vendor 2.90 rising to 3.39; today 3.60; saving 0.70 falling to 0.21 per pallet; own cells break even vs vendor at ~255k pallets
MODELS: buy: capital at risk 1.85M, you carry volume and operating risk | fee: no capital, you carry 400k take-or-pay and lock-in | today: no change
DEMAND TEST: does extra volume find buyers? Not shown; the 400k minimum becomes a fixed cost if volume drops
INPUT LABELS: sourced = none. Measured by you = 3.60, 600k, offer terms, cell cost. Assumption = 3.60 stays flat, 10 cells can handle 600k, no extra costs beyond your list
INTEREST: the vendor earns recurring revenue and learns from your data while selling to rivals; the article's author is a venture investor, and who he backs is unchecked
THESIS STATUS: "run the service" is a hypothesis; it rests on the throughput test, and the buyer carries that risk here
PILOT THRESHOLDS: set before the pilot, e.g. cost per pallet under 3.00 all-in, 90-minute completion above 95%, interventions under 6%
WHAT WOULD CHANGE THIS: volume under ~300k (fee gets worse); verified 10-cell capacity and install cost (buying gets better or worse); vendor accepts audit, cap and exit terms
NOT CHECKED: cell capacity, integration cost, vendor financial strength, insurance wording, whether the article's author backs this vendor
REFERRAL: a lawyer for the contract; an accountant for the capex and financing
NEXT STEP: ask the vendor for the written terms on data access, completion audit and exit fee, and a 90-day pilot on one dock lane
```

## What you cannot be sure of

- **Whether buying works at all for you.** The 1.35 depends on capacity, integration cost and your own ability to run robots.
- **Today's 3.60.** If it rises with wages, the vendor's 4% rise looks better than I showed. If some of it is fixed overhead, the vendor saves you less.
- **The vendor's reliability.** It is a supplier that also sells to your competitors. Its financial strength and exit behaviour are unchecked.
- **The article.** I haven't seen the article your vendor quotes. Find out who wrote it and which companies their fund backs.

## Recommendation and first step

Don't sign as written. Ask the vendor for a 90-day pilot on one lane, with you auditing completion from your own scans. In parallel, get a firm quote and capacity guarantee for the cells.

**First thing to do this week:** send the vendor the three change requests above, and ask for a written definition of "6 months of billing". Have a lawyer review the contract and an accountant review the buy case before you decide.
