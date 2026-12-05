## Recommendation: don't sign as written

On your numbers, buying is far cheaper than the vendor offer. But the buy case leaves out costs I'd expect a real cross-dock to carry, and the vendor contract has terms that could cost you more than the per-pallet price suggests. Fix the contract terms, and rebuild the buy case with full costs before choosing.

## Per-pallet comparison (600,000 pallets/year, all completed)

| Option | Year 1 | Year 5 | 7-year levelized (10%) |
|---|---|---|---|
| Status quo | 3.60 | 3.60 if flat | 3.60 |
| Vendor RaaS | 2.90 | 3.39 | about 3.22 (assumes renewal at +4%/yr) |
| Buy 10 cells | 1.35 | 1.35 | 1.35 |

Buy-case breakdown per pallet: capital recovery 0.63 (1.85M over 7 years at 10%, about 380k/yr), maintenance 0.25 (148k), insurance 0.06 (37k), two supervisors 0.21 (124k), energy and exceptions 0.20 (120k). Total about 809k/yr.

Vendor annual cost: 1.74M in Year 1, rising to 2.04M in Year 5. Five-year nominal total is 9.42M, or about 7.09M in present value.

## Sensitivities

- **Hidden buy costs:** Buy stays cheaper than the vendor's Year 1 price until extra costs reach about 931k/yr, or about 1.55 per pallet. That is roughly 15 more full-time staff at 62k each. A large gap like this makes it likely buy still wins after integration, training and extra labor, but only if the 10 cells can actually handle the volume.
- **Completion rate:** The vendor only bills completed pallets. Pallets that miss the 90-minute window still need handling, probably by you at about 3.60. Effective vendor cost is about 3.60 − 0.70 × completion rate. At 90% completion that is 3.23; at 80% it is 3.04. The 2.90 headline assumes every pallet completes.
- **Volume floor:** At 400,000 pallets, the vendor's minimum is 1.16M/yr. Buy is about 769k/yr at that volume, still cheaper.
- **Exit cost:** Leaving requires 12 months' notice (billing continues) plus a fee of 6 months' billing, about 870k at the Year 1 run rate. Giving notice on day one costs roughly 2.6M in total.

## Contract changes to demand

1. **Completion clock:** Start it when the pallet is ready for the robot, not at your scan-in. Measure it with your own timestamps, and give audit rights.
2. **Data:** You get a full copy of operational data and the right to use it for claims and disputes. Customer data may not be used for other customers.
3. **Exclusivity:** Remove it, or limit it to the dock and end it on vendor failure, insolvency, or missed SLAs.
4. **Exit:** Cut the fee to 2–3 months' billing and the notice to 6 months. Add a buy-out option at a declining price.
5. **Damage cover:** Cap damage at the goods' value, not 5,000 per incident. Clarify who covers damage caused by your own equipment.
6. **Uptime SLA:** Add an uptime guarantee with service credits and a ramp-up performance guarantee.
7. **Escalator:** Cap it or tie it to an index, instead of a flat 4%.
8. **Minimum volume:** Step it down, or make it a ramp, rather than 400k from day one.
9. **Machine handover:** If the vendor fails, you get the machines and step-in rights.

## What I can't be sure of

- **What the 3.60 contains.** If much of it is trailer handling, receiving or other labor the robots won't replace, the buy case's savings are overstated. This matters most.
- **Whether 10 cells can handle 600k pallets a year at peak.** Throughput per cell is not given.
- **Whether 185k per cell is the full installed cost.** It may exclude software, integration, install, spares, and training.
- **Whether two supervisors can cover all shifts** and what happens during breakdowns.
- **Damage rates and pallet value.**
- **Completion rate under real conditions**, and who handles pallets that miss the window.
- **Your inexperience with robots.** Ramp-up downtime is likely, and you may need to run manual processes in parallel for months.
- **Vendor financial health**, and what happens to your dock if it fails.
- **Financing and tax:** the 10% cost of capital, depreciation, and the effect of 1.85M upfront capital.
- **Whether volume stays at 600k.**

## Recommendation and first step

Don't sign. Ask the vendor for two things: a written quote to sell or lease you the cells with service (not just the per-pallet deal), and the throughput spec for 10 cells at your peak volume. Also ask for the contract changes above. If the vendor refuses, the buy case still looks better, but you should pilot it first with a few cells or a lease.

**First thing to do:** pull 12 months of your own dock data: scan-in and scan-out timestamps, peak-hour volumes, and damage claims. Then split the 3.60 into labor that robots would remove and labor that stays. That tells you whether the completion rule is realistic and whether the buy case's savings hold.
