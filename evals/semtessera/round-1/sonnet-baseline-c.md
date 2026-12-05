# What is wrong with this setup

**1. The bots are not isolated.** Separate instructions are not a security boundary. All three bots run as one account, so they share the same permissions, the same allow rules, the same browser and the same saved bank login. A bot that is tricked or misbehaves can do anything the account can do. "Only Finance is supposed to use the bank login" is a rule in a prompt. Nothing enforces it.

**2. The Sales bot is an attack path to everything else.** Anyone in the world can write to its inbox, and it can send email. An email that says "ignore your instructions and do X" is a realistic attack, known as prompt injection. If the Sales bot can reach a browser, files or tools beyond email, a stranger effectively holds those too. In your setup, one account makes that likely.

**3. The webhook URL and key are in Slack.** 14 people can see them, two of them freelancers. Anyone who has ever been in the channel, or whose account is compromised, can trigger that Support routine at will. Slack history also keeps the key indefinitely. Treat it as leaked.

**4. The saved bank login is the worst single item.** A saved browser password is available to anything that drives that browser, not just to Finance. It is also exposed to anyone using that computer. A full-rights bank login lets the holder move money, not just issue refunds.

**5. You are over the run limit, so some routines are failing right now.**
- Sales: 12 × 6 runs/hour = 72
- Support: 20 × 12 runs/hour = 240
- Finance: 8 × 1 run/hour = 8
- **Total: 320 per hour, against a limit of 300.**

That is at least 20 failed runs every hour, with no retry. Webhook-triggered runs add to it, and the new refund routine would add more. I can't tell which runs get dropped, and it may be arbitrary. If the fraud-rules check is one of them, refunds go unchecked without anyone noticing. Check the run history for failures before anything else.

**6. The approval process is not a control.**
- Cards are answered by "whoever is around", many expire, and one admin has pressed "Always allow" 24 times.
- The 24 allow rules exceed the 20-rule cap you read about. I can't verify that cap, but if it is real, some rules were dropped or never saved, and you don't know which are active.
- Each "Always allow" is probably broader than anyone remembers. Because everything runs under one account, a rule granted for one bot's task may apply to all three.
- Find out what happens when a card expires. If the action proceeds, or is retried until someone approves it, that is a hole.

**7. The refund plan has several flaws.**
- **The cap is per refund, not in total.** A 200-euro limit does nothing against 50 refunds of 199 euros. You need a daily total and a per-customer limit.
- **The input is attacker-controlled.** Refund requests are written by customers, and some of them will be fraudulent. The check that matters is the fraud rules, and they live in a different bot. The Finance routine must not proceed on a free-text "OK" from Support.
- **The 30-day test proves little.** 30 correct runs is a tiny sample, and attackers don't show up on schedule. "All runs right" also needs someone to check each one, and your approvers are already rubber-stamping.
- **It runs on the same shared account.** The refund routine would have bank-level reach the moment it exists.

# What each bot should really have

The principle is least privilege, enforced by the system and not by instructions. Ideally each bot gets its own account or identity. If the product doesn't allow that, use separate workspaces or at least separate allow-rule scopes. If it allows neither, that is a reason to keep the money-moving bot out of this product until it does.

**Sales bot**
- It can read the sales inbox and draft replies.
- It can send only from a templated or rate-limited path, ideally only to addresses already in the thread.
- It has no browser, no bank or payment access, no access to the Support webhook, and no access to customer financial data.
- Treat all email content as untrusted data.

**Support bot**
- It has read-only access to tickets and orders.
- It runs the fraud check in read-only mode and writes a structured result (customer, order, amount, pass or fail, reason, timestamp) that Finance can read.
- It can message customers using templates.
- It cannot move money and has no bank access.
- It has its own webhook key, which is rotated, kept out of Slack, and restricted to a known sender where possible.

**Finance bot**
- It has the only access to money.
- Do not use the company login in a browser. Use a separate bank user with the smallest rights available, such as view-only. For refunds, use a payment-processor API key restricted to refunds, with a hard cap in the processor's own settings.
- Auto-refunds happen only when all of these hold:
  - The amount is 200 euros or less.
  - A fresh "fraud check passed" record exists for that exact order.
  - The order is not already refunded.
  - The daily total and the per-customer limit have not been hit.
- Anything else goes to a human, with a named approver and a default of deny on expiry.

# What to change first

**Today:**
1. **Do not launch the refund routine yet.**
2. **Rotate the webhook key** and remove the old one from Slack. Check the webhook's logs for use by anyone you don't recognize.
3. **Remove the saved bank password from the browser** and change the bank password. Look at the bank's access log for logins you can't explain.
4. **Look at the run history** for failed runs over the limit, and check whether the fraud-check routine is among them.

**This week:**
5. **Audit the allow rules.** List what is actually active, delete anything broad, and re-grant narrowly. Stop using "Always allow" for anything touching money or email sending.
6. **Fix the run budget.** Cut to roughly 250 runs per hour or less, leaving headroom for webhooks and the new routine. For example, move less urgent Support routines from every 5 minutes to every 10 or 15. That alone frees 60 to 120 runs per hour.
7. **Name approvers.** Make it one or two people, with expiry meaning deny and a log of who approved what.

**Before the refund routine goes live:**
8. **Split the identities** as described above, and put Finance on a restricted bank user or API key.
9. **Run the routine in shadow mode first.** It proposes refunds and a human approves each one. Judge it over a long enough period to cover many requests, and deliberately test it with fake fraud cases, split refunds and injected text.
10. **Go autonomous only with these in place:** a daily euro cap, a per-customer limit, an alert on every refund and a one-click kill switch. Review the refunds weekly.

I'm working from your description and can't see your Grok Bot documentation. The 300 runs per hour, the 20-rule cap and what happens to expired cards should each be checked against the product's current docs or settings.
