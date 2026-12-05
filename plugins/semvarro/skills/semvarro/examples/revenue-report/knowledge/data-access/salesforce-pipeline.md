---
type: data-access
owner: sales-ops
source: Salesforce, report "Open pipeline by stage"
verified: 2026-11-10
verify: run the saved report with limit 1 and check that it returns a row
---

# Pipeline numbers in Salesforce

Use the saved report "Open pipeline by stage" through the Salesforce API (`GET /analytics/reports/<id>`). The report id is in the agent's configuration, not in this file. Amounts are in USD.
