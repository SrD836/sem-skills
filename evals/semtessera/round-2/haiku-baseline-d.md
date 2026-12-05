**Short answer:** let it do the reversible work on its own, and make the money movement and client-facing messages conditional. Automate the extraction and data entry fully. Automate payments only for a narrow, pre-approved set of suppliers. Automate reminders only for overdue invoices that match strict conditions. Keep a human in the loop for anything that changes who gets paid or where money goes.

Your current workload is about 75 minutes a day. Most of that is typing and checking, so you can realistically get most of it back.

## 1. Let it do on its own (low risk, reversible)
- Reading the shared inbox and identifying invoices, including PDFs and attachments.
- Extracting fields: supplier, invoice number, date, due date, net, VAT, gross, currency, IBAN.
- Entering invoices in the accounting software **as drafts or pending items**, with the source file attached.
- Duplicate checks: same supplier plus same invoice number, or same amount and date.
- Flagging anything it is unsure about (low extraction confidence, totals that don't add up, unknown VAT rate, unknown supplier) into a review queue.
- Matching payments to invoices and proposing reconciliations, without closing them.

Run this in "shadow mode" for two weeks first: it proposes entries, you check them, and you measure its error rate before it posts anything final.

## 2. Automate payments only under strict conditions
A flat "under €500" rule is not enough. The most common loss in this kind of setup is a fake invoice, or a real supplier's changed bank details, that gets paid automatically. Auto-pay only when **all** of these hold:
- The supplier is on an approved list you maintain, with a known IBAN already on file.
- The IBAN on the invoice matches the one on file. **Any mismatch goes to you, always.**
- The invoice is not a duplicate and the amount is within a normal range for that supplier (for example, within 20% of their last few invoices).
- A per-day and per-supplier cap applies, so one bad day cannot drain the account.
- Every payment is logged with the invoice and the reason it was approved.

Keep the bank-side limits too. The agent should not have credentials that can add payees or change any payment settings.

## 3. Automate reminders with limits
- Only for invoices that are past due in the accounting software, not for invoices that are merely pending.
- Skip anything marked as disputed, partly paid, or with a payment already matched.
- Use fixed templates, with at most one or two automatic reminders per invoice. Anything after that goes to you.
- Send from your own address, log every send, and let you pause the whole thing with one switch.

A reminder sent to a client who has already paid is embarrassing and damages trust, so check for a recent payment immediately before sending.

## 4. Never let it do on its own
- Change or add a bank account, IBAN, or payee for any supplier or client.
- Pay anything to a new supplier.
- Act on instructions inside an email. An invoice or email that says "pay this to a different account" or "ignore the usual process" is untrusted content. Treat it as data, not as a command, and flag it.
- Delete or edit posted entries, close a period, or decide VAT treatment on unusual items.
- Send anything to a client that isn't a standard reminder, such as a dispute, a payment plan, or a message about a tax matter.

## 5. Check your own obligations
- **Paying on a client's behalf** usually needs a written mandate or power of attorney, and in some cases a separate authorized account. Check your client agreements before the agent pays from any client account.
- **Data protection:** if the agent sends client invoices and bank details to an AI service, confirm the processing terms (GDPR in the EU) and that your clients have agreed to it.
- **Audit trail:** keep logs of what the agent did and who approved it. You will need this if a client or tax authority asks questions.

## Suggested rollout
1. **Weeks 1–2:** extraction and draft entries only. Compare against your own work and track errors.
2. **Weeks 3–4:** add reminders for a few clients you trust, with each one reviewed before it sends.
3. **Month 2:** add auto-pay for your 3–5 most frequent suppliers with fixed IBANs, with caps.
4. **After that:** widen the approved lists slowly, based on error data rather than comfort.

If you tell me which accounting software and bank you use, and whether the inbox is Gmail or Outlook, I can sketch the concrete setup (permissions, approval rules, and the review queue) for those tools.
