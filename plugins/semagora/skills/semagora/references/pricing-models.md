# Pricing models and their arithmetic

Four ways to earn from a machine that lowers the cost of a job, and the formulas `compare_models.py` uses. All money is in one currency. The shares and discounts are assumptions; the script prints them as such.

## The models

| Model | You sell | You carry | The customer carries | Ceiling on your value |
|---|---|---|---|---|
| A. Sell | The machine, once | Build cost until sold | Volume, uptime, supervision | A share of the buyer's lifetime saving |
| A2. Sell plus per-use | Machine, then consumables, service or usage | Build cost, then service work | Volume | Share of saving plus a share of each use (Intuitive Surgical earns 84% of revenue from recurring items, E11) |
| Lease or RaaS by the month | Access to the machine | Capital and maintenance | Volume (the fee is fixed) | Fee over the term |
| C. Fee per completed job | Each accepted job | Capital, running cost, volume | Their own customers | A share of the saving per job |
| B. Operate | The finished service to the end customer | Everything: capital, running, sales, volume, liability | Price only | The whole margin of the service |

Moving down the table you take more risk and keep more of the value. What the article argues is that where autonomy changes the economics of the service, B holds the most value. What it does not show is who survived the risk: Cruise is the counterexample (E12), and Kiva shows an acquirer that kept the machine for its own warehouses after other companies had bought it (E3, E5).

## Formulas

Let `r` be the cost of capital, `n` the life in years, `AF = (1 - (1 + r)^-n) / r`, `jobs` the completed jobs per unit per year, `inc` the incumbent's cost per job, `run` your running cost per job (excluding capital), `build` the cost to make one unit, `price` the market price per job.

- Gross saving per job: `inc - run`. Lifetime value of a unit to a buyer: `PV = (inc - run) x jobs x AF`.
- Full cost per job for whoever owns the machine: `run + capital charge`, where capital charge = `build x r / (1 - (1 + r)^-n) / jobs` (job_cost.py also nets the residual value).
- **A, sell.** Price `P = s x PV`, where `s` is the share of the saving a buyer will pay (assumption, default 0.5). Supplier NPV per unit: `P - build`. Customer NPV: `PV - P`.
- **C, fee.** Fee per job `f = inc - k x (inc - full)`, where `k` is the share of the net saving the customer keeps (assumption, default 0.3). Supplier cash per year: `(f x (1 - o) - run) x jobs`, where `o` is overhead as a share of revenue (default 0.08). NPV: that times `AF`, minus `build`.
- **B, operate.** Revenue per job `price x (1 - d)`, where `d` is the discount needed to win customers (default 0.10). Same cash formula and NPV.
- **Stress.** Multiply `jobs` by a factor `f` between 0 and 1. A is unchanged (the buyer carries volume). B and C scale with `f`. Break-even volume factor = `build / PV of cash at planned volume`.

Hand check with round numbers (these are not market data): incumbent 50, running cost 20, build 40,000, 1,000 jobs a year, `r` 10%, `n` 5 so `AF` = 3.7908. Gross saving 30; PV = 30 x 1,000 x 3.7908 = 113,724; at `s` = 0.5 the machine sells for 56,862 and the supplier nets 16,862. If you operate at a market price of 70 and a discount of 10%, revenue is 63, cash per job 43 (no overhead), PV 163,004, NPV 123,004 at full volume, break-even at 40,000 / 163,004 = 25% of planned volume. The test suite checks this arithmetic.

## What the numbers leave out

- **Ramp-up.** The formulas assume planned volume from year 1. A real service takes months to find customers; model it by running the script at a stress volume and by shortening the life.
- **Cost of winning customers.** Overhead covers it only roughly. In a fragmented market you win one contract at a time (the article's own point), and each costs sales time.
- **Financing structure.** NPV uses one cost of capital. Debt secured on machines, vendor financing and equity each cost different amounts; a lender may need the machines to be sellable, which favors standard hardware.
- **Residual value and obsolescence.** Machines that are replaced in three years are not five-year assets.
- **Price response.** If you cut price to win customers, competitors may follow. The discount is a placeholder for that fight.

## Choosing, in plain terms

- Throughput test failed: **A or A2**. A cheaper job does not become a larger one.
- Throughput passed, fragmented market, you can finance and run a fleet: **pilot B** on one narrow task and watch the scale gate.
- Throughput passed but the capital or operating skills are missing: **C** with a floor on volume, or **lease with a usage fee**.
- Customers want your results, not your machine, but want to keep their customer: **C**. It is also what a buyer should ask for (see `buyer-side.md`).
- Unknown demand: **A2** until demand is measured, and then revisit.

Each choice is reversible in one direction more easily than the other: you can move from selling to operating by building a pilot; moving from operating back to selling means abandoning customers and capital already spent. Say so in the memo.
