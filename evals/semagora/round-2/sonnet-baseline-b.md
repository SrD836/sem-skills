# Recommendation up front

**Don't sign as written. Counter with changes, and don't treat the buy option as a fallback until you've priced it properly.** The headline price is fine. The terms around it are where the risk sits.

## Per-pallet comparison (600,000 pallets a year)

| Option | Per pallet | Per year | 5-year total |
|---|---|---|---|
| Today | 3.60 | 2.16M | 10.80M (assumes your cost stays flat) |
| Vendor offer | 2.90 in year 1, rising to 3.39 in year 5. The average is 3.14 and the discounted average is 3.12. | 1.74M rising to 2.04M | 9.42M |
| Buy 10 cells | About 1.35 | About 0.81M | 4.0M cash, or 3.5M discounted |

**Vendor offer.** I assumed the 4% rise starts in year 2. It saves about 1.38M over five years, or about 1.1M in present value at 10%. That is a saving of roughly 13%, not 19%, because of the escalator. If your own costs would rise about 3% a year, the real gap is somewhat larger. The 4% escalator is not a fixed saving, because it moves with the contract rather than with your costs.

**Buy 10 cells.**
- Capital of 1.85M over 7 years at 10% costs about 380,000 a year.
- Maintenance is 148,000, insurance 37,000, supervisors 124,000, and energy and exceptions 120,000.
- That totals about 809,000 a year, or 1.35 per pallet.
- If you count only 5 years with nothing left over, it is about 1.53 per pallet.

**The buy figure is not a real quote.** It is far below both the offer and your current cost. It leaves out:
- Installation and integration with your warehouse system.
- Software licences.
- Floor and dock changes.
- Spares and downtime.
- Any manual work the cells can't do.
- Whether 10 cells can actually move 600,000 pallets a year.

You have about 1.8 per pallet (roughly 1.07M a year) of room for missing costs before buying loses to the offer. That room is large, but a team that has never run robots can burn through it, and the offer's price may include things your build cost leaves out.

## The terms that matter more than the price

1. **"Completed" is measured by the vendor's own system, on both the scan-in and the scan-out.** The vendor gets paid only for pallets that clear in 90 minutes. That gives it a reason to delay the scan-in, or to deprioritise the awkward pallets. The contract doesn't say who handles the pallets that miss the window, or whether they are free to you.
2. **The exit costs about as much as the whole saving.**
   - You pay 12 months' notice plus 6 months of billing, which is roughly 0.9–1.0M.
   - The five-year saving is about 1.4M nominal.
   - You are also locked into one vendor, so leaving means rebuilding the dock.
3. **Exclusivity and removal of the machines.**
   - You can't use any other automation on the dock for five years.
   - At the end the machines leave and the vendor keeps the data.
   - You will have no robot know-how, no data and a dock built around someone else's equipment.
4. **The 400,000 minimum.** It is 67% of your current volume. If volume fell to 300,000 you would pay for 400,000, which is about 3.87 per pallet actually moved.
5. **Insurance.** The 5,000 per incident cap may be below the value of a single load, and below what your customers can claim from you.
6. **Vendor risk.** The vendor owns the machines. If it fails or is sold, there is no step-in right and no escrow in the contract.
7. **The VC article.** It argues for the vendor's business model, not for this contract. Selling the service can align incentives, but it can also lock you in. The vendor also serves other warehouses, so ask what it does with your data and who else can see it.

## What to change

- **Measure completion from your own warehouse-system scans.** Give yourself audit rights. Pallets that miss 90 minutes are handled at no charge or at a stated rate, with service credits for misses.
- **Cap the escalator** at inflation, or about 2%, or freeze the price for three years.
- **Lower the minimum** to 300,000 or about 60% of current volume. Waive it, and give credits, when the vendor's machines are down.
- **Narrow the exclusivity** so you can still use manual labour and another vendor for expansion.
- **You own your pallet and customer data.** The vendor gets anonymised aggregates only and must provide an export.
- **Raise the insurance cap** to your largest realistic pallet value, and have the vendor cover customer claims.
- **Improve the exit.**
  - Allow termination for cause, for service failure, for vendor insolvency or sale, and for a sustained fall in volume, with no fee.
  - Cut the fee to about 3 months and let it decline over time.
  - Add a machine buy-out option and transition help.
  - Require the dock to be left usable.
- **Start with a paid pilot** on part of the volume, with acceptance tests, while your manual process stays ready as a fallback.

## What I can't be sure of

- **Your 3.60.** I don't know how much is truly avoidable. Building costs, redundancy and supervisors may stay, and the saving shrinks if they do. I also don't know how fast the 3.60 would rise.
- **The buy cost.** The throughput and the missing items listed above are guesses. I'd want an installed, integrated quote.
- **What the vendor's price includes.** I don't know how many pallets would meet the 90-minute rule, or what happens to those that don't.
- **Volume.** I don't know whether 600,000 holds, rises or falls, and the offer's value depends on it.
- **The vendor's survival,** whether its machines reach the 5 years, and how it uses your data.
- **Whether the 4% rise starts in year 2 or applies from the start.** This affects the average price.
- **Tax and accounting treatment.** I ignored both.

## The first thing to do

Send the vendor a written redline covering the changes above, with a pilot proposal. In the same message, ask for three things:
- Its measured completion rate at comparable sites.
- Its throughput per cell.
- Its uptime history.

Their answers will also show whether the buy option is real. If they refuse changes to the data, exclusivity and exit terms, walk away.
