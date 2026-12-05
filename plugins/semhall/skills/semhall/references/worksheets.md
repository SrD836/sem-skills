# Worksheets

## 1. Input file (`business.json`)

Fill only what is known; leave the rest out. `exposure_score.py` reports which axes were not measured.

```json
{
  "name": "Example Helpdesk",
  "currency": "$",
  "price_per_seat_month": 60,
  "customers": 400,
  "seats_per_customer": 25,
  "revenue_year": 7200000,
  "cogs_year": 1584000,
  "opex_year": 5000000,
  "rebuild_weeks": 10,
  "migration_days": 15,
  "migration_ai_cut_pct": 0,
  "seat_revenue_pct": 100,
  "agent_task_share_pct": 60,
  "ui_value_pct": 80,
  "gatekeeper_pct": 70,
  "platform_proximity": 2,
  "proprietary_data": 1,
  "network_effects": 0,
  "physical_or_licence": 0,
  "evidence_dates": {"platform_proximity": "2026-12-04"}
}
```

Every number is the user's (mark it "(your data)") or a measurement with a date. If the user gives a range, run the scripts at both ends and show both.

## 2. Exposure sheet (the output; keep these headings, `plan_lint.py` reads them)

```
## Headline
Exposure: <score> / 100 (<band>), coverage <n> of 7. Biggest driver: <axis>.
(or, with fewer than 5 axes: Exposure range <lo> to <hi> / 100, coverage <n> of 7.)

## Scorecard
| Axis | Input (your data) | Score 0-4 | Weight | Points |
|---|---|---|---|---|
| Build cost | 10 person-weeks | 2 | 20 | 10.0 |
| Lock-in | 15 days x (1 - 70 %) = 4.5 | 3 | 15 | 11.25 |
| Seat exposure | ... | ... | 15 | ... |
| Interface dependence | ... | ... | 10 | ... |
| Gatekeeper dependence | ... | ... | 10 | ... |
| Platform proximity | ... | ... | 15 | ... |
| Missing protection | ... | ... | 15 | ... |
Total = sum of points = <n> / 100. If an axis is not measured write n/m and rescale.
One-step sensitivity: improving <axis> by one step lowers the score by <x> points.

## Seat squeeze
price x seats before and after, change in percent, price per agent or per task that holds revenue flat, blended with adoption.

## Lock-in
One-time cost to move, payback in months, umbrella per month, today and with the AI migration cut. Label costs "(your data)".

## Margin and value
Gross margin before and after, operating profit with opex fixed, and a table of value = revenue x multiple for the multiples the user gave. State: arithmetic, not a price target.

## Claims
| Claim | Verdict (supported / partly / unsupported / not checked) | Source and year, or "no source found" |
Also: who wrote the text and what they own or sell, in one line.

## What stays scarce
Three candidates tied to this business, each with the cheapest test (one day or less) and what result would count.

## Tripwires
| Signal (metric) | Threshold | Check date | Owner | If crossed |
Four to six rows; every row has a number and a date YYYY-MM-DD.

## Limits
Heuristic, not a validated model, not investment advice. Inputs are estimates unless measured. What was not seen. What would change the score.
```

## 3. Tripwires worth considering (pick the ones the numbers support)

- Share of new customers from gatekeepers rises above the figure on the sheet.
- A lab or platform ships a feature that does the product's top task (release notes read monthly).
- Net revenue retention falls under 100 %, or seats per customer fall two quarters in a row.
- A customer asks for per-task or per-outcome pricing, or for an API instead of the screen.
- Win rate against a "we built it ourselves with an agent" competitor, counted in the CRM.
- Migration test: days to move one customer to a rival or an agent-built tool, re-run every quarter.
- Gross margin after AI running costs, monthly, against the floor the user set.

## 4. Questions for someone about to buy a software business (not a valuation)

Never give a price or a recommendation. Ask for: revenue split by pricing model, seats per customer over 8 quarters, how customers arrived in the last 100 wins, the data the product holds that customers cannot export, what the three biggest customers would do if an agent built it, the contract length and exit clauses, the last time a customer left and where it went, and the AI running cost per revenue unit. Then run the scorecard on the answers and hand the sheet to the buyer with the open questions on top.
