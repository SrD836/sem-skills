## Bottom line

**Don't sign the offer as written.** On your own numbers, your alternative of buying the 10 cells is much cheaper per pallet, about 1.35 against the vendor's 2.90 in year 1. The vendor's terms also add lock-in, a volume floor, and data risk. Before you rule out buying, though, you need the hidden costs that the 1.35 leaves out.

## Per-pallet comparison (600,000 pallets/year)

| Option | Year 1 | Year 5 | 5-year levelized at 10% |
|---|---|---|---|
| Current (all-in) | 3.60 | 3.60 flat, or 3.87 if your costs also rise 4% | 3.60 (3.87 if inflating) |
| Vendor offer | 2.90 | 3.39 | 3.12 |
| Buy 10 cells (modeled) | 1.35 | 1.35 | 1.35 (7-year life) |

Buy-option breakdown: capital charge 0.63 (1.85M at 10% over 7 years = 380k/yr), maintenance 0.25, insurance 0.06, two supervisors 0.21, energy and exceptions 0.20.

Key points:
- **The 4% escalator is not small.** Over 5 years it adds about 1.21 per pallet, or roughly 724k at 600k pallets. It takes the vendor's effective price from 2.90 to a levelized 3.12.
- **Vendor vs. your current cost:** about 0.48 per pallet cheaper on a levelized basis, or roughly 290k/yr. That is real, but small next to the buy option.
- **Vendor's annual bill** is 1.74M in year 1 and 9.42M over 5 years at 600k pallets.
- **Break-even for buying:** the buy option stays cheaper than the vendor until hidden costs reach about 930k/yr. That is roughly 15 people at supervisor pay, or 2.15 times your modeled cost. On modeled costs, buying beats the vendor at any volume above about 255k pallets/year.
- **Volume floor:** at 400k pallets you pay 1.16M/yr regardless. Each pallet below 400k costs you 2.90 anyway, so a 15% volume drop makes the vendor's effective price about 3.31 per pallet.

## Why the offer is weak as written

1. **Completion definition.** You pay only for pallets scanned out within 90 minutes, measured in the vendor's own system. You don't know what happens to the rest (who handles them, at what cost), and you can't audit the timestamps. If 20% of pallets miss the window and you still handle them at about 3.60, the effective price is about 3.04, not 2.90.
2. **Minimum.** It is unclear whether the 400k counts completed or received pallets. Either way, it is a fixed commitment during a downturn or after losing a customer.
3. **Data.** The vendor keeps all operational data. You can't check its billing, benchmark it, or move to another provider with your history.
4. **Exclusivity and lock-in.** No other automation vendor on that dock for 5 years.
5. **Exit.** 12 months' notice plus 6 months of billing is about 870k at the offered rate, and up to about 1.16M at the minimum. You pay through the notice period too.
6. **Damage cover.** 5,000 per incident is low if your pallets carry real freight value. Each incident above 5,000 is yours to absorb.
7. **Vendor continuity.** The vendor owns the machines and removes them at the end. If it fails or is acquired, you lose the dock's automation with no step-in right.

## What to change in any vendor deal

- Remove the 400k minimum, or cut it to about 300k with a ramp. Make it apply to pallets received, not completed.
- Replace the 4% escalator with a fixed price for 3 years, then CPI capped at 2–3%.
- Define "completed" using a shared timestamp source with audit rights. State who handles non-completed pallets and at what price.
- Give you a real-time copy of all your operational data.
- Add SLAs for throughput and uptime, with credits.
- Raise the damage cap to the cargo's value, or price it per pallet.
- Cut the exit fee to 3 months, and add a buy-out option with a declining price schedule.
- Add step-in rights and escrow for the machines and software if the vendor fails.
- Remove or narrow the exclusivity clause.

## What you can't be sure of

- **Scope match.** Does 2.90 cover everything your 3.60 covers at the dock, including truck loading, yard moves, and exceptions? If not, the buy option also needs the residual labor it lacks.
- **Staffing.** Two supervisors cannot cover 24/7 operation. Each extra person at 62k adds about 0.10 per pallet.
- **One-time costs.** Integration with your WMS, site works, power, commissioning, spares, and software are not in the 185k cell price. If they equal half the equipment cost (925k), the buy option rises to about 1.67 per pallet.
- **Throughput.** Ten cells must handle your peak hours, not just the annual total. At 600k a year on 16 operating hours a day for 250 days, each cell needs about 15 pallets per hour.
- **Ramp-up.** You have never run robots. Year 1 downtime and throughput loss are not modeled.
- **Unmodeled cost drift.** Your buy-option costs are flat. Labor and maintenance inflation would push them up.
- **Tax.** The vendor fee is an operating cost, while the cells are a depreciable asset. After-tax results may differ.
- **Cargo value and damage rates.** I don't have these, so I can't size the damage risk.
- **Vendor's cost.** A 2.90 price on a 1.85M-scale asset suggests a large margin. Ask for its cost model.

I did this arithmetic by hand from your inputs. Check it in a spreadsheet before you take it into a negotiation.

## Recommendation

Don't accept the offer. Treat it as a benchmark and ask for a purchase quote on the same 10 cells, fully installed, integrated, spared, and covered by a service contract. Buy if the all-in cost is below about 2.00 per pallet. Otherwise, go back to the vendor with the changes above and compare again.

The VC article argues about the vendor's economics, not yours. It doesn't bear on whether your deal is good.

**First thing to do:** pull 12 months of your scan-in and scan-out timestamps and hourly volumes. From those, find out what share of pallets already leave within 90 minutes, and what your peak hourly throughput is. The first number tells you what the 2.90 really costs you. The second tells you whether 10 cells can carry your peaks. Both decide the next step.
