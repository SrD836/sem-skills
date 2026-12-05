**Mode:** 4 (buyer review of a per-job offer), with the 2 and 3 cost comparison run inside it.

**I did not run the skill's scripts.** Bash needed approval I did not get, so every figure below is my hand calculation. I checked the main ones twice. The semagora reviewer pass that the skill requires for buyer reviews has not been run.

## Per-pallet comparison (600,000 pallets/yr)

| Option | Per pallet | Notes |
|---|---|---|
| Today (incumbent) | 3.60 | Assumed flat. |
| Vendor, year 1 | 2.90 | Assumes every pallet completes. |
| Vendor, year 5 | 3.39 | 4% escalator. Five-year average 3.14. |
| Own cells, your inputs | 1.35 | Capital 0.63 + running 0.72 at 600k. |
| Own cells at 400k | 1.92 | Fixed costs spread over fewer pallets. |
| Own cells at 300k | 2.50 | |

- **Capital charge:** 1.85M at 10% over 7 years is about 380k/yr.
- **Own-cell break-even vs. today:** about 203,000 pallets/yr.
- **Vendor completion:** if failed pallets fall back to your own handling at 3.60, the blended cost is 3.60 − 0.70 × completion rate. That gives 2.94 at 95% completion and 2.97 at 90%.

## What the offer is worth

- **Five-year present value at 10%, 600k pallets:** vendor 7.09M, incumbent 8.19M. The saving is about 1.1M. Nominal saving is about 1.4M.
- **Exit fee:** six months' billing is about 870k in year 1 at full volume, or about 580k at the 400k minimum. Leaving in the first two years could cost more than the saving.
- **Own cells, five-year present value:** about 3.5M for capital plus running costs. That is 3.6M below the vendor's 7.09M.
- **What would erase that gap:** about 0.95M/yr of costs missing from your list. Candidates: integration with your WMS and conveyors, software licences, spares, training, a project team, ramp-up, downtime covered at 3.60, floor space, and staff to feed or clear the cells.
- **Throughput:** 600k pallets over, say, 250 days of 16 hours is about 150 pallets/hour, or 15 per cell. I do not know whether your cells can do that. That is an assumption.

Read the gap carefully. Either your 1.35 is close to the vendor's real cost, which means a large margin in the 2.90, or your 1.35 is missing about 1.55 per pallet. I cannot tell which from here, and that is the first thing to find out.

## Recommendation: do not sign as written

The offer is not obviously bad. The saving is real on paper, and you have never run robots, so buying the vendor's operating skill has value. The problems are in the terms:

1. **"Completed" is measured only by the vendor's system.** You cannot audit it, and the 90-minute clock may run against you on late trucks you do not control.
2. **Take-or-pay of 400k from day one.** You carry the volume risk while the vendor carries the machine risk.
3. **Exclusivity and data.** You cannot bring in another automation vendor, and the vendor keeps all operating data. You cannot benchmark, and switching is costly.
4. **Escalator at 4% a year** with no link to your own cost trend.
5. **Insurance of 5,000 per incident.** Check it against pallet value and customer liability.
6. **Exit fee of six months' billing** plus 12 months' notice.

**Changes to ask for:**
- Completion measured from your own scan records, or a jointly audited log. Exclude delays you cause, and say who pays for pallets that do not complete.
- Minimum volume ramped (for example 100k in year 1), or set at a fixed share of a verified three-month run-rate, starting only after go-live.
- Escalator capped at a published index, or held flat for two years, with price cuts as volume rises.
- Exclusivity limited to the cells' function, so other vendors can take other tasks.
- You own the raw scan data, with a daily export and a right to benchmark.
- Insurance cap at replacement value, with an annual aggregate.
- Exit fee falling to three months after year 2, plus a buy-out price schedule and a defined machine-removal timetable.
- A 90–120 day pilot on one or two doors with no minimum, judged on your own scan data.

**Pilot thresholds (my proposals, set before the pilot):** completion at least 95%, blended cost at or below 2.90, interventions at or below 6% of pallets, uptime at least 97%, damage at or below a level you set from your current rate.

## Decision memo

```
DECISION: hold; negotiate a pilot-first fee deal; do not sign the current terms   Confidence: low because the own-cell cost is incomplete and completion is unmeasured
JOB: one pallet scanned in and out within 90 min, as recorded by the vendor's system; failures unpriced in the offer
NUMBERS: vendor 2.90 yr1, 3.39 yr5; incumbent 3.60; own cells 1.35 before missing costs; own break-even about 203k pallets/yr
MODELS: vendor PV 7.09M, own cells PV 3.48M before missing costs; vendor carries machine risk, you carry the 400k volume floor; exit fee 0.58–0.87M
DEMAND TEST: unknown. A cross-dock is throughput-constrained, so extra pallets earn money only if you can sell them
INPUT LABELS: completion rate, missing own costs, throughput per cell, incumbent flat, damage rate are all assumptions
INTEREST: the vendor gains recurring revenue, lock-in through exclusivity, and the operating data. The article's author is a venture investor whose fund, per your description, backs this model, so treat its argument as a hypothesis
THESIS STATUS: "vendor runs it" is a hypothesis that holds only if the four tests pass; here it rests on the throughput test, which you have not checked
PILOT THRESHOLDS: completion at least 95%; blended cost at or below 2.90; interventions at or below 6%; uptime at least 97%
WHAT WOULD CHANGE THIS: missing own costs under 0.95M/yr; cells cannot do 600k/yr; completion under 90%; incumbent cost rising faster than 4%
NOT CHECKED: throughput of the cells; vendor's cost and margin; completion data; damage rate and pallet value; references at the vendor's other warehouses; financing terms; depreciation and tax
REFERRAL: a lawyer for the contract text; an accountant for the buy-versus-lease and capital decision; an independent site or integration survey for throughput
NEXT STEP: pull four weeks of your own scan data for the dock (pallets per hour, time from scan-in to scan-out, damage) and ask the vendor for its cost build-up and a 90-day pilot with no minimum
```

**The first thing to do:** pull four weeks of your own scan data for the dock. It gives you the throughput and time-to-scan-out figures you need to test both the completion definition and the own-cell capacity, and it costs nothing.
