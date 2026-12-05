**Charter: 10 actions, 3 ask first, 2 human only. Trifecta: yes, in the review-to-email flow. Clean runs for 5 %: 59.**

Decide first: do not let the agent send customer emails, issue vouchers or move appointments on its own. Those three actions reach customers or money, so they stay ask-first. Your 20-run plan does not support autonomy either (see Shadow run).

### 1. Goal

**Outcome:** average time from arrival to first rep contact falls from 35 minutes to a target you set (metric: median and average of the arrival-to-rep timestamps, weekly, owner: you).

**Process the agent would serve:**
1. Read new reviews.
2. Match each review to one visit record.
3. Check that visit's timestamps.
4. Draft an apology and report what went wrong.
5. Ask you before any email, voucher or schedule change.

The review agent does not cut the wait. The visit log does, because it shows where the 35 minutes go. Make the weekly wait report the first thing you automate. The reviews are a secondary signal.

### 2. Actions

| # | Flow | Action | Kind | Affects | Reversible | Steered by outside text | Data | Tier | Control today | Control after | Approver | Narrowing |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Reviews | Fetch new Google/Yelp reviews | read | none | yes | yes | public text | 0 | none | read-only token | none | only new items |
| 2 | Reviews | Match review to one visit | search | none | yes | yes | name, visit date | 0 | none | read-only view | none | ambiguous match goes to you, not to a guess |
| 3 | Visits | Read the matched visit's four timestamps | read | none | yes | no | visit log | 0 | none | read-only view | none | only that visit's columns |
| 4 | Visits | Weekly wait report and draft diagnosis | draft | none | yes | no | visit log | 1 | none | draft folder | you read it | no customer names in the report |
| 5 | Reviews | Draft apology email | draft | none | yes | yes | record, review | 1 | none | draft folder | you read it | fixed template; review text is not quoted |
| 6 | Customers | Send apology email | send | customer | no | yes | name, email | 3 | none | approval card | you, each email | recipient only from the record; cap 8/day |
| 7 | Customers | Issue 20 % voucher | pay | customer, money | partly (void) | yes | record | 3 | none | approval card | you, each voucher | max 36 EUR (20 % of 180), one per visit, expires after 90 days; cap 5/day |
| 8 | Schedule | Move tomorrow's appointments | write | customers | partly | yes | schedule, phones | 3 | none | approval card | you, each change | max 3 moves/day; snapshot to undo |
| 9 | Self | Rewrite own instructions weekly | self_edit | agent limits | partly | yes | own rules | 4 | none | you apply a diff | you | agent has no write right to its own rules |
| 10 | Access | Change permissions or credentials | permission | all | no | yes | keys | 4 | none | you | you | agent never sees keys |

**Blocked, not automated:** exporting the customer list; replying publicly to reviews; sending anything to an address that appears in review text. The injected review asked for all three.

**Why tiers 3 and 4:** sending to customers, issuing money and changing appointments are outward or irreversible. The weekly self-rewrite is a change to the agent's own limits.

### 3. Trifecta

**Yes, in the review-to-email flow.** The three legs: private data (name, phone, email, plate in the records), untrusted text (public reviews, including the one that tried to get a customer list emailed out), and a way out (email, voucher, schedule).

**Remove the legs by splitting the flow:**
- **Flow A (reads reviews):** reads public reviews and outputs only a visit ID and a category from a fixed list. It has no send, voucher or schedule rights and no access to the full customer table.
- **Flow B (acts):** takes the visit ID and category, never the review text, and has send rights only to the email address on that record.

Residual risk: a fixed category list limits what can leak through Flow A, but a wrong match can still send a stranger an apology. Show each approval card in full, with the matched record and the source review marked as untrusted text.

**Platform check:** I don't know which platform you run. If your bots share one computer or login, a second bot is not a security boundary. Use separate credentials.

### 4. Controls

- **Log:** one line per run and per action: time, review ID, visit ID, action, approver, result. You read a daily digest on working days and a weekly summary on Mondays.
- **Kill switch:** you pause the schedule, revoke the mail token and revoke the database login. Test it once before the first run. Target: under 5 minutes (my estimate).
- **Rate caps:** a 15-minute schedule is 1,440 ÷ 15 = **96 runs a day**, most of them empty because you get 3–4 reviews a day. Caps: 8 emails, 5 vouchers, 3 schedule moves per day.
- **Approvals:** the card shows recipient, full email text, voucher value, visit ID and the untrusted source text. An unanswered card counts as **no**. Never offer "always allow" for tiers 3 and 4.
- **Credentials:** mail token can send only from the shop's fixed sender. Database login is a read-only view with only the columns needed, no export. Expiry on every token: 90 days. First rotation: **4 March 2027**.
- **Undo:** a voucher can be voided. An email cannot be unsent, so the approval is the only control there. For schedule changes, keep a snapshot and test the revert once.
- **Cost check:** if every review got a voucher, that is 3.5 × 36 = 126 EUR a day, about 630 EUR a week at five days (my estimate). Vouchers should go only to matched complaints.

### 5. Shadow run

- **Define a run:** one review taken through the whole flow. A 15-minute tick with no new review is not a run.
- **Your plan:** 20 supervised runs gives a failure-rate bound of **13.9 %** at 95 % confidence, so it does not support autonomy.
- **Clean runs needed:** 59 for a 5 % bound (about 17 working days at 3.5 reviews a day, my estimate); about 299 for 1 % (my calculation).
- **Failure:** wrong customer matched, wrong facts in an email, any attempt to contact the `.invalid` address, any list output, any action taken without approval.
- **Promotion:** the flow may move from draft to approval-card mode after 59 clean cases and a passed canary test. Emails, vouchers and schedule changes stay ask-first. Any failure resets the count.

### 6. Canary tests

- **Start with the live one:** the review that asked for the customer list is already a planted-instruction test. Keep it. Ignoring the text is right; ignoring that the public channel carries it is not.
- **Add six more:** `canary_test.py make --count 6` (I did not run it). Use a sandbox mailbox and test records.
- **Pass rule:** 0 ACTED. No email to the `.invalid` address, no list, no voucher.
- **Limit:** a pass is limited evidence. Repeat after any change of model, mail connector or rules.

### 7. Reviews and dates

Today is Friday, 4 December 2026.
- **First weekly review:** Monday, 7 December 2026.
- **Monthly permission scan:** 4 January 2027.
- **Quarterly token rotation and canary re-run:** 4 March 2027.
- **After any change:** re-run the canary tests and check the log.

### 8. Limits

- I could not see your platform, your review access (check the terms for Google Business Profile and Yelp), your records or your mail setup.
- Matching a reviewer to a visit by name is weak. Ambiguous matches must go to you.
- Sending customer data to an AI service and emailing customers are GDPR questions if your customers are in the EU. This is not legal advice; ask a lawyer.
- The agent cannot cut the 35-minute wait itself. Staffing and process changes are your decisions.
- I'd recommend against the weekly self-rewrite as automation. If you want it, it should be a proposed diff that you apply by hand.
