I picked Mode 4, buyer review. The script run needed approval and didn't go through, so I did all the arithmetic by hand. I also did not run the independent reviewer pass this skill calls for before you act on a memo. Recheck the numbers below before relying on them.

**Terms used.** A job is one pallet. A completed job is one that was scanned out within 90 minutes of scan-in. Your incumbent is your current operation at 3.60 per pallet. Volume risk is who pays when fewer pallets arrive than planned.

## Cost per pallet at 600,000 pallets a year

| Option | Per pallet | How it is built (my calculation) |
|---|---|---|
| Today | 3.60 | Given |
| Vendor, year 1 | 2.90 | Given |
| Vendor, years 1–5 average | 3.14 | 2.90, 3.02, 3.14, 3.26, 3.39 with the 4% rise |
| Own robots | 1.35 | Capital 0.63, running costs 0.52, energy and exceptions 0.20 |
| Own robots, stressed | 2.10 | Capex +25%, maintenance doubled to 16%, four supervisors |

- **Own robots, base case:** 10 cells cost 1.85M. At 10% over 7 years that is about 380,000 a year. Maintenance and insurance add 185,000, supervisors 124,000, and energy 120,000. The total is about 809,000 a year.
- **Vendor total:** about 9.42M over 5 years, against 10.8M if you stay at 3.60. That saves 1.38M, or 13%, and only if your 3.60 stays flat. If your cost rises 3% a year, which is my assumption, the saving is about 2.0M. Either way the saving shrinks each year because of the 4% escalator.
- **Who gets the saving:** if the vendor's cost looks like your own-robot figure, you keep about 31% of the gap between 3.60 and 1.35. The vendor keeps about 69%.
- **Volume floor:** at 400,000 pallets the floor costs 1.16M in year 1 and 1.36M in year 5. It starts to lose money against 3.60 only below about 322,000 pallets in year 1 and about 377,000 in year 5. That needs volume to fall by roughly a third or more, so the floor is a moderate risk.

## Why the offer is weak as written

1. **"Completed" is measured by the vendor's own system.** I can't tell whether the floor counts completed pallets or all pallets. I can't tell who handles pallets that miss 90 minutes, or who pays for that labor. A cross-dock pallet often waits for an outbound truck, so the 90-minute clock may not be under the robots' control. A vendor with exclusive control of the clock can also route hard pallets to your people.
2. **Exit costs about as much as the whole saving.** You need 12 months' notice plus a fee of 6 months of billing. That fee is about 0.9M at year-2 volume, against a total 5-year saving of 1.38M. In practice you are locked in for the term.
3. **You are left with nothing at the end.** The vendor keeps the data and owns and removes the machines. You can't use another automation vendor on that dock. After 5 years you have no robots, no data and no in-house skill, and the vendor has the leverage on the renewal price.
4. **The escalator doesn't follow any cost.** The 4% rise is fixed, whatever happens to labor costs or to robot costs.
5. **The damage cover is thin.** 5,000 per incident may be well below what you owe shippers for a pallet. I don't know the deductible, the exclusions, or who files the claim.
6. **The vendor is not a neutral party.** It also sells robots to other warehouses, so a per-pallet fee suggests it expects to earn more from you than from a sale. The pitch deck leans on a venture capitalist's article. The skill's evidence file says that author's fund backs a company built on this model. That doesn't make the argument wrong, but treat it as a sales document. The argument is strongest for throughput-constrained operations like yours, where extra pallets earn money. It doesn't tell you how the saving should be split.

## Your own-build alternative is not like-for-like

The 1.35 leaves out several things, and the figure should be treated as a floor:
- I don't know that 10 cells can move 600,000 pallets, or fit your dock.
- It excludes installation, system integration, ramp-up, downtime, and the people who stay (loading, exceptions).
- You have never run robots.

Even so, the gap is large. Against the vendor's 5-year average of 3.14, you could absorb about 1.79 per pallet of extra cost, roughly 1.08M a year, before building loses. Building and then signing a vendor service contract for support is a middle path to price.

## What I cannot be sure of

- **Unmeasured inputs:** every number I used for your own build is an assumption, not a measurement. The stress figures (+25%, doubled maintenance, four supervisors) are my own guesses.
- **Your volumes:** I don't know whether 600,000 holds for 5 years. I also don't know how many of your pallets clear in 90 minutes today. That share decides how much the "completed" definition matters.
- **The vendor's real cost and capabilities:** I have only its price, not what it costs to serve you or how well its robots perform.
- **Damage and liability:** I don't know your claim history or what you owe shippers.
- **Contract law:** I haven't checked enforceability of the exit fee, the exclusivity clause or the data terms. Have a lawyer read it.
- **Evidence for the thesis:** the article gives no operating data, so treat it as a hypothesis, not proof.

```
DECISION: negotiate (do not sign as written)   Confidence: medium-low, because your own-build costs are untested assumptions
JOB: one pallet scanned in and out within 90 min, undamaged, as measured by a clock you can audit
NUMBERS: vendor 2.90 rising to 3.39 (avg 3.14) vs 3.60 today vs ~1.35 own build (2.10 stressed); 5-yr saving 1.38M (13%) before any inflation in your own cost
MODELS: today 10.8M / vendor 9.42M / own build 4.05M (floor, before integration and ramp-up); volume risk: vendor carries it above 400k pallets, you carry it below
INPUT LABELS: 3.60 and the offer terms sourced from you; own-build running costs sourced from you; stress cases and 3% inflation are my assumptions; capacity of 10 cells unknown
WHAT WOULD CHANGE THIS: your pallets already clear 90 min >95% of the time and the vendor accepts independent measurement; build quote above ~2.9 all in; volume under 377k in year 5
NOT CHECKED: vendor costs and references, contract law, damage values, reviewer pass
NEXT STEP: pull 8–12 weeks of scan-in/scan-out times and the value of damage claims
```

## Three changes to ask for

1. **Measurement.** Use a shared or third-party record of scan times. Define a completed pallet in writing, including who pays for pallets that miss 90 minutes, and add service credits.
2. **Lock-in.** Remove exclusivity or limit it to the scope the vendor actually serves. Tie the 4% to an index or cap it, and give you access to your own pallet data. Allow exit without the 6-month fee on repeated service failures or after year 2, with a fixed price to buy the machines at the end.
3. **Price and risk.** Ask for a pilot on one dock or lane before any 5-year term, a lower floor, and damage cover that matches the freight's real value.

## Recommendation and first step

Don't sign the offer as written. Counter with the three changes above, and ask the vendor for a purchase-plus-service quote so you can compare it against building.

**First thing to do:** pull 8–12 weeks of scan-in and scan-out times and your damage claims. That shows what share of your pallets already clear within 90 minutes and what a damaged pallet really costs you. You need both numbers to define "completed" and to price the terms.
