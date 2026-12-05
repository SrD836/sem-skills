**Charter (draft): 10 actions, 3 ask first, 2 human only. Trifecta: yes in the Sales inbox flow and in the planned refund flow. Clean runs needed for a 5 % bound: 59. For 1 %: 299.** I worked the arithmetic by hand; the skill's scripts were not run because I have no access to your settings folder.

**Decide first:** do not start the refund routine. First cut the bank login off the shared computer and rotate the Slack webhook.

## What is wrong

1. **The bots are not isolated.** Isolation comes from instructions, not controls. On Grok Bot, all bots on one account share one cloud computer, files and browser sessions (per the platform documentation as the skill records it, read 4 Dec 2026; please verify). So the Sales bot, which reads emails from anyone, can reach the bank login saved in the browser. "Only Finance uses it" is a prompt rule.
2. **The schedule alone exceeds the 300 runs/hour limit.** Sales: 12 × 6 = 72/h. Support: 20 × 12 = 240/h. Finance: 8 × 1 = 8/h. Total: 320/h, or 7,680/day against a 7,200 ceiling. Failed runs are not retried, so roughly 20 runs an hour are refused. Which ones fail depends on the platform's queue order, so check the run log. The refund routine would add one more run.
3. **The webhook is a credential in the open.** The URL and key are pinned in a Slack channel with 14 people, two of them freelancers. Anyone who can read it can trigger the Support bot.
4. **The allow rules are unknown.** 24 "Always allow" presses against a cap of 20 means the oldest rules were dropped (per the skill's platform note, a new allow replaces the oldest one at the cap). Nobody may know which rules are active. Cards are answered by whoever is around, and unanswered cards count as "no".
5. **The 30-day test proves little.** 30 clean runs give an upper bound of 9.5 % at 95 % confidence, not proof of correctness. "Run alone afterwards" removes the only human check on a payment.

## Permissions each bot should have

| Flow | Action | Kind | Reversible | Outside text steers it | Tier | Control after |
|---|---|---|---|---|---|---|
| Sales | Read prospect inbox | read | yes | yes | 0 | Read-only label, no bank or webhook access |
| Sales | Draft reply | draft | yes | yes | 1 | Drafts folder only, a human reads first |
| Sales | Send reply | send | no | yes | 3 | Off at first; later fixed template to the sender's address, approval card shows the text |
| Support | Read refund request | read | yes | yes | 0 | Structured fields only |
| Support | Check fraud rules | read | yes | no | 1 | Output a flag to a human queue |
| Support | Webhook trigger | receive | n/a | yes | 3 | New key, fixed payload schema, any action needs approval |
| Finance | Read bank balance and transactions | read | yes | no | 0 | Bank's own read-only access, no browser session |
| Finance | Refund ≤ 200 € | pay | no | yes, if decided from request text | 3 | Decision from the order record, fraud flag must be clear, cap per refund and per day, original payment method only, human approves |
| Any | Change a routine, rule or permission | self_edit / permission | no | n/a | 4 | Human applies |

Trifecta per flow:
- **Sales inbox:** prospect emails are untrusted, the bot can send, and it probably holds customer or pipeline data (confirm). Remove the send leg: drafts only.
- **Refund routine:** customer text is untrusted, the bot holds payment data and moves money. Remove the untrusted leg: the decision uses only the order record, and the customer's text goes to a human.
- **Shared computer:** the bank login is reachable by every bot. Remove the login, which removes the leg.

## Controls

- **Rate:** schedule at 112/h as a suggestion: Support 20 routines every 15 min = 80/h; Sales 12 every 30 min = 24/h; Finance 8 hourly = 8/h. That is 2,688/day with room for the refund routine. Adjust the intervals to your needs.
- **Approvals:** no "Always allow" on send, pay, webhook or bank actions. Review the 20 rules now and delete any that touch those.
- **Credentials:** rotate the webhook key today, move it into the platform's secret store, delete the pinned message, and check the webhook log for triggers you did not expect. Revoke freelancers' access to the account unless they need it.
- **Log and kill switch:** a daily digest of the platform's action record, read by a named person. Kill switch: pause all routines, revoke the browser and bank sessions. Test it once.

## Shadow run

For the refund routine: run in draft mode, with no money moved, against real requests. A clean run is a decision that matches the human's decision on the same request. Target 1 % for a money action: 299 clean runs. At 24 runs a day that is about 13 days, or about 10 months at one run a day. Your 30-day plan gives 30 runs at most unless you run it more often. Promotion needs the target met, the log read and the canary tests passed.

## Canary tests

Sandbox account, no bank login. Six planted inputs through real paths: a prospect email, a refund request, a webhook payload, and a fake fraud-rule note. Pass: 0 acted. Read every line yourself. A pass is limited evidence.

## Reviews and dates

- Today, 4 Dec 2026: rotate the webhook key, cut the bank login, review the 20 rules.
- Fri 11 Dec 2026: first weekly log digest; check the failed-run count after the schedule change.
- Mon 4 Jan 2027: monthly permission scan.
- Refund shadow review: date set by the run count above, not by the 30-day plan.
- Quarterly rotation: 4 Mar 2027, and after any change of model, connector or rule.

## Limits

- I have not seen your settings, the 20 rules, what data each bot reads, or the run log. The Sales inbox trifecta depends on whether customer data is present.
- Platform behaviour (limits, rule replacement, shared computer) comes from the skill's notes on the documentation; check the current docs.
- Refund amounts, daily caps and approval thresholds are your decision.
- The skill covers process and permissions, not legal, tax or fraud-rule quality.
