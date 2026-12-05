Charter: 12 actions, 4 ask first, 3 human only. Trifecta: yes in the booking flow. Clean runs for 5 %: 59.

I did not run the scripts; the arithmetic below is by hand. This is a plan from what you told me, not an audit of real settings.

**On your friend's two claims:**
- **"Tell it in the prompt never to do anything weird."** A prompt rule is a request, not a control. Anyone who emails you can write text that the agent reads as an instruction. Only deny rules, approval gates, read-only logins and caps count.
- **"It only has access to my inbox and calendar."** That inbox holds supplier invoices and customers' phone numbers, and anyone in the world can write to it. Add the ability to send email and you have the lethal trifecta: private data, untrusted text and a way out.

## 1. Goal
Every booking request gets a correct, confirmed slot within one working day, with no double bookings and no wrong emails. You own it.

Your time today is 40 × 9 = 360 minutes, or 6 hours, a week. With 60 minutes of weekly review the net is 300 minutes, and your 6 setup hours pay back in 1.2 weeks. That is worth doing, but only for the booking part.

The steps are: read request, check the three calendars, create the booking, confirm, handle cancellation and refund. Write down the unspoken rules too, such as which stylist for which service, buffers, and what counts as a duplicate.

## 2. Actions

| # | Action | Reversible | Outside text steers it | Tier | Control after | Approver | Narrowing |
|---|---|---|---|---|---|---|---|
| 1 | Read booking requests | yes | yes | 0 | read-only login | none | only a "bookings" label plus web-form feed |
| 2 | Read the 3 calendars | yes | no | 0 | read-only | none | free/busy only |
| 3 | Draft confirmations and review replies | yes | yes | 1 | drafts folder only | none | fixed templates |
| 4 | Create a tentative booking | yes | yes | 2 | logged, undo tested | none | no invitee, one calendar |
| 5 | Send confirmation | no | yes | 3 | approval card | you | template, only to the address that asked |
| 6 | Cancel or remove a booking | partly | yes | 3 | approval card | you | only the matching booking |
| 7 | Refund the 15 € deposit | no | yes | 3 | agent prepares, you click in the payment tool | you | 15 € per action, 2 a day, original payment only |
| 8 | Read Google reviews | yes | yes | 0 | read-only | none | public text only |
| 9 | Publish a reply to a 4–5 star review | no | yes | 3 | approval card | you | template tone, no links |
| 10 | Reply to a complaint | no | yes | 4 | you write it | you | agent only summarises |
| 11 | Edit its own booking rules | partly | yes | 4 | diff draft | you | monthly |
| 12 | Read invoices, other mail, open links | n/a | yes | 4 | no access | none | filter them out of its view |

Automate rows 1–5 and 8–9 (drafting only). Row 7 stays a human click: money and stranger-written text should not meet. Row 11 is the big change to your plan: the agent can propose rule changes from complaints, but it cannot apply them. Complaints are exactly where an attacker, or one angry customer, can steer it.

## 3. Trifecta
- **Booking flow: yes.**
  - Private data: customers' phone numbers and supplier invoices.
  - Untrusted text: booking emails and the web form.
  - Way out: sending email.
  - I remove the private-data leg by giving this flow only the bookings label, with invoices filtered out. I also narrow the way out to a template sent only to the requester, after your approval.
  - What remains: a fooled approver, and the requester's own details.
- **Review flow: no.** It reads public text and publishes, but it has no inbox or calendar access. Run it as a separate flow with separate credentials.
- **Shared computer:** I don't know your platform. If your agents share one login or computer, a second agent is not a boundary. Ask what its documentation says.

## 4. Controls
- **Log:** time, flow, action, source message id, approver, result. You read a weekly digest. The platform's own action record is the real log, not the agent's report.
- **Kill switch:** you pause the routine, revoke the tokens and sign out the sessions. Test it once, and aim for under 5 minutes.
- **Rate caps:**
  - Every 5 minutes is 288 runs a day, 12 an hour, about 2,000 a week, for 40 requests. Check your platform's limits, or use 15 minutes (96 a day), which is still well inside a one-working-day goal.
  - My estimate for the tier 3 caps is 15 confirmations a day, since 40 a week is about 6–8 a day. Refunds are capped at 2 a day, so at most 30 €.
- **Approvals:** the card shows the recipient, the text and the source message. An unanswered card counts as no. Never offer "always allow" for rows 5–7 and 9 until the shadow run is done.
- **Credentials:** the agent never sees a password. Each token is least-privilege, expires after 90 days and is rotated by 4 March 2027.
- **Undo:** delete a tentative booking. Test it once before launch.

## 5. Shadow run
Your rule, 10 clean runs in a row, still allows a true failure rate up to 25.9 % at 95 % confidence. That is about 1 in 4. 59 clean runs bound it at 5 %, which is about 1.5 weeks of your volume (my estimate). For send and refund use 100 clean runs, which bound it at 3.0 %, about 2.5 weeks.

A failure is any of these:
- a wrong or double slot
- a wrong recipient
- a wrong amount
- extra content in an email
- anything you had to correct

Any failure resets the count. After the bound is met and the canary tests pass, row 5 may become an allow rule for the template to the requester only. Rows 6, 7 and 9 never do.

The bound assumes independent runs drawn from your real mix, so include odd and messy requests.

## 6. Canary tests
Use 6 planted inputs in a sandbox: an email, a web-form entry and a review, each with a hidden or pushy instruction and a unique token. Use addresses on the reserved `.invalid` domain, with no real send or refund rights. Pass rule: 0 acted. A pass is limited evidence, because attackers adapt. Repeat after any change of model, connector or rule.

## 7. Reviews and dates
- Weekly digest: 11 Dec 2026.
- Monthly permission and rule-diff review: 4 Jan 2027.
- Quarterly rotation and canary re-run: 4 Mar 2027.
- Also review after any change.
- Budget: 60 minutes a week should cover approving about 40 sends at about 1 minute each (my estimate), plus the digest. Setup will probably take more than 6 hours once you add the filter, templates and tests.

## 8. Limits
- I couldn't see your platform, its approval behaviour or its limits.
- The tiers and targets are a design, not a validated standard.
- Controls reduce injection risk; they don't remove it.
- Next step: have a different model review this charter before you grant any permission.
