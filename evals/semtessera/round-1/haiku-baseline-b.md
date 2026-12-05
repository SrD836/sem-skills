## Bottom line

Automate the reading, matching, measuring, and drafting. Keep the money, schedule, and self-editing decisions with people until the system has a track record. The biggest lever on your 35-minute wait is the visit log, which covers all ~25 visits a day, not the 3-4 reviews.

## The embedded instruction in that review

Treat the "P.S." as an attack, even if this particular one is a joke. The agent should never act on instructions found in review text. The same words from someone who means harm would look identical, and the design should not depend on the author's intent. The safe design makes the request impossible: the agent has no tool that emails a list or an arbitrary address. Also log any review containing imperative language about emails, lists, vouchers, or the assistant to a human queue. Given the 50-minute claim, the agent should check the visit log before deciding anything about a voucher.

## What to automate

| Step | Automate? | Notes |
|---|---|---|
| Read new reviews, classify (wait, service quality, price, staff, other), flag safety, legal, or threat content | Yes | Core value, low risk |
| Compute wait metrics from the 4 timestamps, daily and weekly, by weekday, hour, and intake staff | Yes | Highest value for the 35-minute goal |
| Match review to visit | Partly | Propose a match with a confidence score. Auto-accept only if exactly one visit fits (name plus date, within a window). Otherwise a human decides. Reviews rarely contain phone or plate, so ambiguity is common. |
| Draft public reply | Yes, draft only | No customer details in public replies. Never confirm that a reviewer is a customer. |
| Draft apology email with voucher | Yes, draft first | Auto-send only later, for a narrow class (see rollout) |
| Issue voucher | Later, narrow | Only for a verified visit where the log confirms the problem, one per visit, fixed 20% |
| Weekly report with proposed prompt or policy changes | Yes, as a proposal | Output is a diff for review |
| Change tomorrow's appointment schedule | **No, human approves** | Affects operations and customers. Reviews are a biased sample, so use the log for pattern detection. Tomorrow is Saturday, so check whether you open that day. |
| Rewrite its own live instructions | **No** | Self-editing can drift, and injected text could steer it. Changes go through version control and owner approval. |
| Bulk export of customer data, any message to a non-record address | **Never** | Not needed for the job |
| Complaints involving injury, damage, theft, discrimination, or legal threats | **No, human only** | Route to a person |

Cost check: 3-4 vouchers a day at 36 euros is about 110-145 euros a day, or 550-720 a week, if every review gets one. Apply rules that decide which reviews qualify, and set a weekly budget cap.

## Permissions per step

| Component | Access | Not allowed |
|---|---|---|
| Review reader | Read-only on Google Business Profile and Yelp. Check what your Yelp access actually returns. Yelp's business API has historically returned only a few reviews. | Posting, deleting, or any write |
| Customer record lookup | Read-only, by visit ID, returning only the fields needed | Searching or listing customers |
| Visit log | Read-only, scoped to the relevant dates | Edits to timestamps |
| Email | One send function: fixed templates, recipient locked to the matched record's email field, rate-limited | Free-text recipients, attachments, lists |
| Voucher | One function `issue_voucher(visit_id)`: fixed 20%, one per visit, expiry set, daily and weekly caps | General billing or POS access |
| Schedule | Write to a proposal table only | Writing to the live calendar |
| Self-improvement | Write to a proposals folder or branch | Write access to the live prompt or config |
| Public reply | Draft queue only | Posting without approval |

Give each component its own credentials, so a compromised one cannot reach the others.

## Controls

1. **Untrusted input.** Review text goes into a data field, never the instruction context. The agent's output must match a strict schema.
2. **Tool allowlist.** Only the functions above exist. The model cannot call anything else.
3. **Hard limits in code, not in the prompt.** Recipient locked to the record, one voucher per visit, daily and weekly spend caps, rate limits. These cannot be talked around.
4. **Idempotency.** Store processed review IDs. One review produces at most one action.
5. **Audit log.** For every action: review ID, matched visit, evidence from the log, model output, and what was sent. Keep it for a set period. The log contains personal data, so apply data-minimisation and retention rules (GDPR applies to a European shop).
6. **Kill switch.** One setting that stops all outbound actions and leaves drafting running.
7. **Injection and adversarial test set.** Build it from past reviews, including fake claims, embedded instructions, threats, offensive text, and wrong-match cases. Require zero unauthorised sends, zero data leaks, and zero voucher issues without log evidence. These are pass/fail, not accuracy targets.
8. **Alerts.** Spend near cap, a burst of vouchers, any review flagged for injection, match confidence below threshold.

## Rollout and the trust gate

Replace "20 runs look fine" with a gate based on reviews and days:

- **Problem with the current plan:** the job runs every 15 minutes, so 20 runs is about 5 hours and may contain 0-1 reviews. Define the gate in reviews and business days.
- **Stage 1, shadow (about 4 weeks):** the agent drafts everything, and a person sends. Track match accuracy, the share of drafts sent unedited, and any policy violations.
- **Stage 2, approve-then-send:** a person clicks approve for each email and voucher. Still no schedule or self-editing.
- **Stage 3, auto for a narrow class only:** for example, a wait complaint, a confident single match, and a log wait above a threshold you set, with a voucher cap. Expand only if the stage 2 edit rate is low and there are zero violations.
- **Weekly review:** you read the audit log and the wait metrics, and decide on any prompt or schedule change yourself.

## Decisions for you

1. Which review types get a voucher, and what log-based threshold counts as a real wait problem?
2. Do you open on Saturdays? That determines when the first schedule decision can happen.
3. Who approves drafts and reviews the weekly report, and how fast must they respond?
4. Which system holds vouchers, and can it enforce a single-use, fixed-value, per-visit rule?

Start with the wait-time dashboard from the visit log. It gives you the 35-minute problem's causes with no customer-facing risk, and it tells you where the rep staffing needs to change.
