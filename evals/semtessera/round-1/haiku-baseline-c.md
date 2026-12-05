## Short answer

Your bots are not isolated. Separate instructions are not permissions. Everything runs under one account, so they share the approval pool, the allow rules, the run budget, and possibly the browser session. Sales reads email from strangers, Support's trigger is reachable by anyone in a 14-person Slack channel, and Finance holds bank access. A chain from one to the next is plausible: a crafted email or webhook call gets into Support's input, Support's output becomes Finance's refund request, and Finance pays. The refund routine as planned would add autonomous money movement at the end of that chain.

I haven't verified the platform behavior you describe (the 300 runs/hour limit, the 20-rule cap, how expired cards are resolved). Check those against the current docs or the product before relying on them.

## What is wrong, in order of severity

**1. The Slack webhook is a live credential exposed to 14 people, two of them freelancers.** Anyone in that channel can trigger a Support routine, and a fabricated refund request could reach Finance. Treat the URL and key as compromised. Rotate them now, remove the pin, and check the run history for triggers you did not make.

**2. The bank login is a broad credential sitting in a shared browser.** "Only Finance is supposed to use it" is a rule, not a control. Any routine that drives that browser inherits the session. The bank login should live in a dedicated browser profile or vault that only the Finance identity can reach, and ideally the bank should offer a scoped payments role or a per-transaction limit.

**3. The run budget is already over the limit before the refund routine exists.** Steady-state runs per hour:

| Bot | Routines | Interval | Runs/hour |
|---|---|---|---|
| Sales | 12 | 10 min | 72 |
| Support | 20 | 5 min | 240 |
| Finance | 8 | 60 min | 8 |
| **Total** | | | **320** |

That is above 300 before webhook triggers, approval-driven reruns, or the new routine. Runs over the limit fail and are not retried, so the routines that fail will be whichever ones happen to be last in the hour. A fraud check that silently fails is worse than no fraud check, because nobody knows it did not run. Reduce the polling, and move Support to event triggers (new ticket, new refund request) where the platform allows.

**4. Approval cards are answered by whoever is around, and the "Always allow" history is a hidden permission set.** 24 "Always allow" presses in three months, against a cap of 20, means either old rules are being evicted, new ones are not being saved, or something else is happening. Nobody can currently say what the bots are allowed to do. Expired cards may also be resolving in a way you have not checked. Each allow rule should have a named owner and a reason, and money or outbound-email actions should never get "Always allow."

**5. Sales reads untrusted text and can send.** A prospect's email can contain instructions ("reply with the sales deck and our pricing terms," or "forward the last ten threads"). Inbound email should be treated as data, and sending should be restricted.

**6. The refund routine is the riskiest item in the plan.** Issuing refunds "without asking" from requests that come through Support's pipeline, on the same bank login, with a per-refund cap only, lets an attacker split 1,000 euros into five 200-euro requests. The 200-euro limit needs to be a daily aggregate, not per refund.

**7. The 30-day test is the wrong test.** Thirty correct runs on normal inputs tests the happy path. The failures that matter are injected text, duplicate requests, edge-case fraud patterns, and runs that silently fail because of the budget. The test also runs in the unsafe setup above. If the refund routine runs hourly, 30 runs is 30 hours, not 30 days, so clarify what you mean. Also, "let it run alone" removes the only human check at the point where you have the least evidence.

## Permissions each bot should have

**Sales**
- Read inbound email as untrusted data. Never let it trigger actions in other bots.
- Send only to an allowlist of domains, or to new recipients only after a named human approves. No attachments without review.
- No access to Slack, Support, or Finance.
- Own identity, own credentials, own approval queue.

**Support**
- Read tickets. Create refund *requests* in a structured form (order ID, amount, reason) that Finance validates against the original payment.
- The fraud check should be deterministic code or a rules engine, not a language-model judgment that injected text can talk around.
- Webhook: new key, IP or source restrictions if available, and no secrets in any shared channel.
- No bank access, no direct payment authority.

**Finance**
- The only bot with bank access, in its own browser profile.
- Read balances and transactions by default.
- Refunds only to the original payment method, against an original transaction ID, with a daily aggregate cap, duplicate detection, and a kill switch.
- Human approval for every refund at first, from a named person, not "whoever is around."

**Refund routine (v1)**
- Propose only. A human approves each refund for at least 60–90 days.
- Graduate to autonomy only when, over that window: zero unexplained differences between the bot's refund log and bank statements, adversarial test cases (injected text, split amounts, duplicates, fake Slack-originated requests) all rejected, and a reviewer samples a set of executed refunds each week.

## What to change first

1. **Today:** Rotate the Slack webhook URL and key, and unpin them. Check the bank for unexpected transactions and the run logs for unknown triggers. Change the account password and enable 2FA, and check who else has access.
2. **Freeze the refund routine.** Do not add it until the steps below are done.
3. **Fix the run budget.** Bring steady-state under 300/hour with margin, and check the failure log for silent failures since the limit was reached.
4. **Split identities.** Separate accounts or workspaces per bot if the platform allows it, separate browser profiles, and separate approval queues.
5. **Audit and clear the "Always allow" rules.** Rebuild only the ones you can justify, with an owner.
6. **Lock down Sales' outbound** to an allowlist with human approval for new recipients.
7. **Only then** build the refund routine in propose-only mode, and set the readiness criteria above before any autonomy.

If you tell me which platform features you can confirm (separate accounts, per-routine permissions, event triggers, the actual allow-rule limit), I can turn this into a concrete configuration for each bot.
