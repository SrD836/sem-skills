# State of the project (Northwind Notes)

A team notes app with 12,000 paying teams. Eight engineers, one designer, one PM, one support person.

## Tooling
- 340 unit tests. Playwright end-to-end tests for login and checkout.
- CI runs lint, type checks and all tests on every pull request. A change cannot merge if CI fails.
- A preview environment is created for every pull request.
- Feature flags with GrowthBook; most new features ship behind a flag to 5% of teams first.
- Sentry for errors, PostHog for product analytics. Weekly metrics review on Thursdays.
- Design docs are optional; small changes go straight to a pull request. Each pull request needs one review.

## Context
- We use Claude Code for most changes. Reverts last quarter: 9 of 214 merges.
- The CEO wants the top 50 backlog items shipped next month with agents. The 14 items below are the first of them; the other 36 are similar in size.
- Customers get a product email every month. Support says people already complain that "the app keeps changing".
