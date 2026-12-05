---
type: data-access
owner: data-platform
source: BigQuery project acme-finance, dataset finance
verified: 2026-08-15
---

# Revenue numbers in BigQuery

The monthly bookings live in `finance.bookings_daily`, one row per day and product. Query it like this:

```sql
SELECT FORMAT_DATE('%Y-%m', day) AS month, SUM(bookings_usd) AS bookings
FROM `acme-finance.finance.bookings_daily`
WHERE day >= DATE_SUB(CURRENT_DATE(), INTERVAL 12 MONTH)
GROUP BY month ORDER BY month;
```

Access is read-only through the `report-agent` service account.
