**Short version:** let it read, extract and draft on its own. Keep a human on anything that moves money or speaks to a client in your name, at least for the first month or two. The 500 euro auto-pay rule is the part I'd change most.

Your volume is about 75 minutes a day (25 × 3 min). Most of that saving comes from the reading and typing, which is the safe part.

## Fully autonomous (low risk, easy to undo)
- Read the inbox, sort mail into invoices, statements, client questions and junk, and download the attachments.
- Extract supplier, invoice number, date, amount, VAT, currency and IBAN.
- Enter invoices in your accounting software as **drafts or unposted entries**, with the PDF attached.
- Check for duplicates (same supplier, number and amount) and flag them.
- Match incoming payments to open invoices and list overdue clients.
- Produce a daily summary of what it did and what needs you.

## Autonomous only after a trial period, with guardrails
- **Posting entries.** Once its drafts match your own entries about 98% of the time over a few weeks, let it post invoices from known suppliers with clean extractions. Anything unusual stays as a draft.
- **First, polite payment reminders.** Use fixed templates, and send only to the client contact already on file. It may send a reminder only if the invoice is verified overdue and no reminder has gone out in the last N days. Draft these for your approval for the first few weeks.

## Needs your approval
- **Payments.** I would not start with auto-pay under 500 euros. The usual fraud is many small amounts: fake invoices, duplicates, and "our bank details changed" emails. The inbox is also untrusted input, because an email can contain text written to manipulate an AI agent. Start with the agent preparing a payment batch that you approve in one click. Later, allow auto-pay only if **all** of these hold:
  - The supplier is already approved and its IBAN is unchanged since the last payment.
  - The invoice isn't a duplicate and fits the supplier's normal pattern.
  - A daily and monthly cap applies, for example 1,000 euros a day in total.
  - You get an immediate log or notification of each payment.
- **Any change to supplier bank details,** and any new supplier. Always verify these by phone or a known contact.
- **Second and later reminders,** disputes, payment plans, and anything a client replies to with a question or complaint.
- **Credit notes, corrections, and unusual VAT treatment.**

## Never autonomous
- Replying to clients about anything beyond the templated reminders.
- Deleting or editing posted entries, or closing periods.
- Filing VAT or tax returns.
- Changing its own permissions or rules.

## Setup points that matter
- **Authority.** Check that your client agreements let you pay from their accounts or prepare payments for them. A mistaken payment is your liability.
- **Separate credentials.** Give the agent its own accounting login and, if possible, a bank role that can only prepare payments, not release them. A cap enforced by the bank is safer than one enforced by the agent.
- **Privacy.** A shared inbox holds client financial data, so check GDPR obligations and your tool vendors' data terms.
- **Audit log.** Keep a record of every action it takes, and spot-check 5 to 10% of entries each week.

If you start with the first two sections and the approve-in-one-click payment batch, you should still get most of the time back, probably 50 to 60 of the 75 minutes. You can raise its autonomy later, once you've seen how often it's wrong.
