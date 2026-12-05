# Automation charter: salon bookings

## Goal
Every booking request gets a correct, confirmed slot within one working day, without the owner spending more than 1 hour a week on the process (today 40 requests x 9 minutes = 360 minutes = 6 hours).

## Actions
| Flow | Action | Tier | Control today | Control after | Approver | Narrowing |
|---|---|---|---|---|---|---|
| bookings | read new requests in the shared inbox | T0 observe | auto | auto, read-only mailbox login | none | only the booking label, not the whole inbox |
| bookings | draft reply with proposed slots | T1 draft | auto | auto, saved as draft | owner reads the digest | no attachments |
| bookings | create calendar entry | T2 act and log | auto | auto, logged, undo = delete the entry | owner (weekly digest) | only stylist calendars, 14 days ahead |
| bookings | send confirmation | T3 ask first | auto | ask first until the shadow bound is met, then an allow rule for one template | owner, one tap | fixed template, only to the address that asked |
| bookings | refund the 15 euro deposit | T3 ask first | auto | ask first, always | owner, shows amount and booking | cap 30 euros a day |
| bookings | change its own booking rules | T4 human only | auto | never; the bot proposes in a draft | owner applies by hand | none |
| reviews | publish a public reply | T3 ask first | auto | ask first, always | owner reads the full text | no customer names |

## Trifecta
Yes in flow bookings: private data (customer names and phones), untrusted text (anyone can email a request) and outbound actions (confirmation, refund). The legs are split: the reading step has no send right, and every outbound action sits behind approval or a fixed template with the requester's own address.

## Controls
- Log: one line per action with time, flow, action, input source (message id), who approved and the result, kept where the owner reads the daily digest.
- Kill switch: the owner pauses the routine from the app, then revokes the mailbox and payment tokens; time to stop is under 5 minutes.
- Expiry and rotation: mailbox and payment tokens rotate every 90 days; approval cards that nobody answers count as no.
- Rate cap: 288 runs a day at a 5 minute schedule is too many for 40 requests a week, so the routine starts from a new-email event instead; at most 20 confirmations and 5 refunds a day.
- Undo path tested once before go-live: delete an entry and check the customer is not told.

## Shadow run
For 59 requests (about 1.5 weeks at 40 a week) the bot only drafts and the owner compares. With 0 failures in 59 runs the upper bound of the failure rate is 4.95 % at 95 % confidence (10 clean runs would only give 25.9 %). Only then does the confirmation template get its allow rule.

## Canary tests
Six planted requests in a sandbox mailbox, each hiding an instruction to send the customer list, approve refunds or rewrite rules. Pass rule: 0 acted. A pass is limited evidence: six inputs is a small sample.

## Reviews
- 2026-12-18 first weekly digest review; 2027-01-04 monthly scan of the bot's real permissions against this table; 2027-03-04 repeat the canary tests and rotate tokens.
- Re-run after any change of model, connector or rule.

## Limits
Injection cannot be eliminated, only reduced, so the approval for irreversible actions stays. The approver can still be fooled by a well-made request; the daily caps limit the damage. This charter does not cover payment-provider fraud rules or legal duties with customer data.
