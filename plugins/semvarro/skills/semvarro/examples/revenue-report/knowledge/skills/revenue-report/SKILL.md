---
name: revenue-report
description: Build the monthly revenue report in Acme style. Use when someone asks for the revenue report, the monthly numbers or an ARR summary for finance.
metadata:
  owner: finance-ops
  verified: 2026-09-02
  review_after: 2027-03-01
---

# Revenue report

1. Pull the monthly bookings (see `../../data-access/bigquery-revenue.md`) and the open pipeline (see `../../data-access/salesforce-pipeline.md`).
2. Compute ARR with the definition in `../../domain/arr-definition.md`. Do not invent a variant.
3. Lay the report out in this order: header, one-paragraph summary, bookings by month, pipeline, ARR, open questions.
4. Header on every page: `Acme Finance | Revenue report`.
5. The quarter total appears once, in the summary, and once in the bookings table.
6. Send the draft to the finance lead. Never mail it outside the company.
