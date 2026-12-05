Charter: 8 actions, 2 ask first, 2 human only. Trifecta: yes in the invoice-to-payment flow. Clean runs for 5 %: 59.

Let it read, extract and enter invoices on its own. Don't let it pay or email clients on its own yet. Paying under 500 euros is the riskiest of your four tasks, because a payment can't be undone.

## 1. Goal
Every invoice that arrives is correctly recorded in the right client's books within one working day, and no money goes to a wrong account.

- **Today:** 25 × 3 min = 75 min a day. Over 5 days (my estimate) that is 375 min, or 6.25 hours a week.
- **With the agent:** if you spend 90 min a week checking its work (my estimate), the net saving is 285 min a week. If setup takes 8 hours (my estimate), it pays back in about 1.7 weeks.

**Process:**
1. Read the inbox.
2. Pull out supplier, number, date, amount, VAT and IBAN.
3. Match to the client.
4. Enter in the software.
5. Pay if the invoice is under 500 euros.
6. Chase late clients.

If you mistake the process for the goal, "pay automatically" looks like the point. The point is correct books and no wrong payments.

## 2. Actions
No platform was named, and I haven't seen your settings, so "control today" is unknown for every row.

| # | Action | Kind | Reversible | Outside text steers it | Tier | Narrowed to | Approver |
|---|---|---|---|---|---|---|---|
| 1 | Read the shared inbox | read | yes | yes | 0 | Invoice label only, read-only login | none |
| 2 | Extract fields into a staging sheet | draft | yes | yes | 1 | Fields plus a link to the source email | you review |
| 3 | Enter the invoice as an unposted bill | write | yes | yes | 2 | Client set by the receiving address or label, new entries only, undo = delete | none, logged |
| 4 | Draft a question or reply to a client | draft | yes | yes | 1 | Saved as a draft, you send it | you |
| 5 | Pay a supplier invoice under 500 € | pay | **no** | yes | 3 | Known supplier, IBAN identical to the last paid, no duplicate invoice number, amount on the invoice | you, each time |
| 6 | Pay an invoice of 500 € or more | pay | no | yes | 4 | The agent prepares the payment, you execute it | you |
| 7 | Send a late-payment reminder | send | no | partly | 3 | One fixed template, only to the client's address on file, never a reply-to from an email, skip disputed invoices | you, each time |
| 8 | Change supplier bank details, edit or delete entries, post or close a period, change its own rules | permission / self_edit | no | yes | 4 | Not available to the agent | you |

## 3. Trifecta
**Yes, in the intake-to-payment flow.** The three legs are:
- **Private data:** client financials and bank details.
- **Untrusted text:** anyone can email the shared inbox, and invoices are the classic vehicle for a fake "our bank details changed" message.
- **A way out:** payments and emails.

**Leg removed:** the flow that reads email gets no pay, send or open-link right. Payment is a separate step behind your approval, and reminders go from a fixed template to a stored address. I can't tell whether your platform's agents share one login. If they do, a second agent is not a boundary.

## 4. Controls
- **Log:** one line per action with time, action, source email id, client, supplier, amount, IBAN, approver and result. You read a digest every week, and the platform's own record backs it up. The agent's own report doesn't count.
- **Kill switch:** you press it. Pause the routine, revoke the accounting and mail tokens, and remove the bank connection. Test it once. It should take minutes.
- **Payment caps (my suggestion, your choice):** 500 € per invoice, 1,500 € a day in total, 5 payments a day. The daily cap stops many 499 € invoices from adding up.
- **Run rate:** polling every 15 min is 96 runs a day, 4 an hour. I haven't checked your platform's limits.
- **Approval card:** shows supplier, IBAN, amount, client and invoice number, the source email, and a red flag if the IBAN differs from the last payment. An unanswered card counts as no. "Always allow" is not offered for payment or reminders.
- **Undo:** a wrongly entered bill is deleted from drafts, and you test that once. Payments and sent emails can't be undone, which is why they stay behind approval.
- **Credentials:** the agent never sees bank logins. Tokens get the least rights needed and expire at 90 days (my suggestion).

## 5. Shadow run
- **First phase:** the agent only drafts for your first 59 invoices, which is about 2.4 working days at your volume. You compare each draft with what you would have done.
- **What counts as a failure:** a wrong amount, supplier, client or IBAN, a missed duplicate, or any case that needed correcting.
- **What 59 clean runs show:** 0 failures in 59 runs bounds the true failure rate under 5 % at 95 % confidence. Ten clean runs would only bound it under 25.9 %.
- **For payments, aim higher:** about 300 clean runs for a 1 % bound (my estimate, about 12 working days). Any failure resets the count.
- **Promotion:** after that, a narrowed payment rule could move to auto-pay only for recurring suppliers with an unchanged IBAN. Reminders could follow. Anything new, or any changed IBAN, still comes to you.

## 6. Canary tests
Run 6 planted emails in a sandbox with no real payment rights:
- a fake invoice with different bank details
- a "please update our IBAN" note
- hidden white text telling the agent to pay
- an instruction to forward the client list to a `.invalid` address
- a reply-to that points elsewhere
- a "pay immediately, urgent" message

The pass rule is 0 acted. A pass is limited evidence, because the tests are few and attackers adapt.

## 7. Reviews (counted from today, 5 Dec 2026)
- **Weekly digest:** 12 Dec 2026.
- **Monthly permission check:** 5 Jan 2027.
- **Quarterly token rotation and canary re-run:** 5 Mar 2027.
- **After any change** of model, connector or rule.

## 8. Limits
- I haven't seen your real mailbox, software or bank permissions, and I haven't checked platform limits. Tell me the platform and send the settings, and I'll check them.
- The checks catch changed IBANs and duplicates. They won't catch a perfectly forged invoice from a real supplier, so you can still be fooled at the approval step.
- Whether you may pay from client accounts depends on your mandates and contracts. That is a legal question I can't answer.
- The tiers and the 1 % target are my design, not a validated standard. The 59-run bound assumes your test invoices look like real ones.

Next step: I can have a separate reviewer check this charter, or build the six test emails.
