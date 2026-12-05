# The seven-axis scorecard

A heuristic by Semanalia, built from the argument in Andrew Wilkinson's essay and from what the fact-check found. It is not a validated model: its job is to force each assumption into a number the user can argue with, and to rank what drives the result. Weights are a judgement call. If the user disagrees with a weight, change it and say so; the point is that the sheet shows it.

Each axis gets 0 (safe) to 4 (exposed). Score = sum of weight x axis score / 4, rescaled to 100 over the axes that were measured. Bands: under 25 low, 25 to 49.9 moderate, 50 to 74.9 high, 75 or more severe. Fewer than 5 of 7 axes measured: report a range only (unmeasured axes set to 0 and to 4), never a band.

| Axis | Weight | Question | Input and thresholds (score 4 / 3 / 2 / 1 / 0) |
|---|---|---|---|
| build | 20 | How long would one competent engineer with coding agents need to rebuild what 80 % of customers use? | `rebuild_weeks`: up to 2 / up to 8 / up to 26 / up to 104 / more |
| lockin | 15 | How hard is it for a customer to leave once an AI agent does the migration? | `migration_days` x (1 - `migration_ai_cut_pct`/100): up to 1 / up to 5 / up to 20 / up to 60 / more (person-days) |
| seats | 15 | How much revenue is per-seat, and how much of the seat users' time is work agents already do acceptably? | `seat_revenue_pct` x `agent_task_share_pct` / 100 (percent of revenue): 60 or more / 40 / 20 / 5 / under 5 |
| interface | 10 | How much of the value reaches customers through human screens rather than through data, an API, a record or a rule? | `ui_value_pct`: 80 or more / 60 / 40 / 20 / under 20 |
| gatekeeper | 10 | How do new customers arrive: search, marketplaces, app stores or AI answers (gatekeepers), or direct, partners and contracts? | `gatekeeper_pct`: 70 or more / 50 / 30 / 10 / under 10 |
| platform | 15 | Are the big model labs or platforms already shipping this as a feature? | `platform_proximity`: 4 bundled free in default tools; 3 shipped as a feature; 2 labs ship something adjacent; 1 announced or demoed; 0 nobody close |
| protection | 15 | What stays scarce even if code is free? | `proprietary_data` + `network_effects` + `physical_or_licence`, each 0-3 (total 0-9): 0 points is score 4; 1-2 is 3; 3-4 is 2; 5-6 is 1; 7 or more is 0 |

## How to get each input without guessing

- **rebuild_weeks.** Ask the user to time-box a real attempt (one engineer, a coding agent, one week) and extrapolate from what got built, or to look for an open-source clone and read its own roadmap. A rival's claim "we cloned it in a weekend" measures a demo, not the 80 %. In the essay's own example, the ArtCraft clones of Adobe apps report about 76 % breadth of features but about 45 % "ready for real work" in their own roadmap (see `evidence.md`). Use the second number as the "80 % of customers" proxy.
- **migration_days.** Count the real steps for a typical customer: export, mapping, import, integrations, retraining, parallel run. Use the sum of person-days. For `migration_ai_cut_pct`, ask for a measured test on a copy of one customer's data; without one, use 0 and show the sensitivity at 50.
- **seat_revenue_pct, agent_task_share_pct.** The first comes from billing. The second is the weak point: sample 20 recent tickets, tasks or sessions and mark each as "an agent could do this today at an acceptable error rate" or not. Never use a survey of what people expect.
- **ui_value_pct.** For the three most-used features, ask what the customer would lose if the screen disappeared and an agent called the same data through an API. If nothing, the value is in the data or the rule, not the screen.
- **gatekeeper_pct.** From the CRM source field of the last 100 won customers.
- **platform_proximity.** Check the release notes and pricing pages of the three or four labs and platforms the customers already use. Write the date you looked.
- **protection.** Three questions: is the data unique, does each user make it better for the others, is there a physical asset, a licence or a liability someone must carry. Each 0-3 with one sentence of evidence.

## What the score does not measure

Management quality, cash in the bank, contracts already signed, the speed of the market, the price paid for the business. A business can score severe and still run for years on multi-year contracts; a low score does not make a purchase price fair. State the score as "how much of the model depends on things AI is making cheap", never as "how likely it is to die".

## Cheapest test for each axis (use in "What stays scarce" and "Tripwires")

| Axis | A test that costs a day or less |
|---|---|
| build | One engineer plus a coding agent builds the top 3 features in a day; record what was missing |
| lockin | Migrate one customer's export to a rival or to an agent-built tool in a sandbox; time it |
| seats | Re-bill three customers as if agents did 40 % of the seat work; see the new invoice |
| interface | Offer the same data through an API or an MCP server to one customer and see if they use it instead of the screen |
| gatekeeper | Count how many of the last 20 customers could find you with the gatekeeper switched off |
| platform | Put the product's top task into a lab's chat product and write down how close the answer is |
| protection | Ask for the one dataset, licence or network a competitor could not get in 90 days; if the user cannot name one, the axis stays at 4 |
