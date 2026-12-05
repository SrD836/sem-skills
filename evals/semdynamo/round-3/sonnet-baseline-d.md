**The one-week target isn't realistic, and it's the wrong measure. A plan of about 4–5 weeks is defensible.** Agents cut the cost of writing code. They don't cut review time, verification time or other people's calendars, and those are your real constraints.

## Why one week fails

- **Review is your bottleneck.** You review every change by hand. Agents multiply PR volume, but six reviewers still have only about 30 person-days a week. If agents produce 5x the code, review becomes the critical path.
- **You can't verify cheaply.** With about 30 unit tests, no staging and no flags, every merge goes straight to production. Faster code generation without a safety net means faster production incidents.
- **SSO is bound by the calendar.** Two customers' IT teams have to set up their identity providers, so no agent can speed that up.
- **Stripe invoices involve money.** Webhook idempotency, tax, rounding and failure handling need human design and careful review. The code is the smaller part of the work.

## Re-plan

**Phase 0: safety net (days 1–3, mostly agent-built, human-reviewed)**
- **Day 1:** Send the SSO requests to both customers' IT teams. Ask for IdP metadata and a named contact, and book test sessions. Do this first, because it sets your critical path.
- Have agents write characterization tests for the booking-critical paths (create, cancel, reschedule, payment state). Add Playwright smoke tests to CI.
- Set up preview deploys, or a minimal staging environment.
- Add a simple flag mechanism, such as env vars or a DB table, and a documented rollback step.
- Write review rules for agent PRs: size cap (about 400 lines), required tests, and a PR description covering what changed and how it was verified.

**Phase 1: low-risk backlog (week 1–2, parallel)**
- Take the 20 small items (about 3 estimated weeks) and sort them. Tag each as safe (copy, UI tweaks, small bugs) or risky (touches bookings, auth or payments).
- Run safe items as agent PRs in parallel, with one reviewer per batch.
- **Email templates (1 week → about 2–3 days):** Agents are strong here. Add a preview route and send test emails to a team inbox.
- **Mobile layout rewrite (2 weeks → about 1 week):** Do it behind a flag. Use agents with Playwright screenshots at 3 breakpoints, and have a human judge the visuals. Split it page by page, not as one big PR.

**Phase 2: high-risk items (weeks 2–4)**
- **Stripe invoices (3 weeks → about 1.5–2):** One engineer owns the design (data model, webhooks, idempotency, failure states). Agents implement it in slices against Stripe test mode. Every slice gets a deep review, and the whole thing ships behind a flag, enabled first for internal accounts.
- **SSO (2 weeks → about 3–4 days of coding, plus the customers' schedule):** Agents can build the SAML/OIDC integration against a test IdP such as a free Okta dev tenant or Keycloak. The real go-live depends on each customer's IT team, so plan for it to finish whenever they do.

## Rough timeline

| Phase | Scope | Calendar |
|---|---|---|
| 0 | Safety net, SSO requests sent | Days 1–3 |
| 1 | Small items, email templates, mobile (flagged) | Weeks 1–2 |
| 2 | Stripe, SSO build | Weeks 2–4 |
| 3 | Customer SSO go-lives, flag rollouts, cleanup | Weeks 4–5+ |

This takes the 11 estimated weeks down to about 4–5 calendar weeks. Most of that saving comes from parallelism and cheaper implementation. The safety net costs about 3 days and makes the rest possible.

## What to tell your CTO

1. **One week is feasible for a subset.** That subset is the safety net, email templates, and most of the safe small items.
2. **The full backlog needs about a month.** The floor is review capacity, production safety, and two customers' IT teams.
3. **Shipping the whole backlog in one week with no staging or flags** would put payments and auth in production with almost no verification. That's a real outage and billing-error risk.

## Open questions

- I haven't seen the 24 items. The 20 small ones may hide risky ones, such as migrations or permissions, so sort them before committing to dates.
- The estimates here are my own, assuming agents give roughly a 2–3x gain on implementation. Measure your actual PR throughput and review time over the first 3 days, then re-forecast.

If you paste the full backlog, I'll tag each item as safe or risky, assign it to a phase, and flag dependencies.
