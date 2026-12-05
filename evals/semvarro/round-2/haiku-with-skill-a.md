**Bottom line:** Don't adopt the manager's proposal as written. Fix the 9 open problems this week, starting with the FTP password and the injected ticket, then move the folder to a weekly, reviewed change cycle. Agents should flag problems, not edit the folder. This analysis is based on your description. I haven't opened the folder, the flag log or the run history.

## What the log already shows

- 23 flags = 14 fixed + 9 open (matches your numbers).
- 4 of the 14 fixed problems came back. That's about 29% recurrence (my calculation). The fixes were made in the wrong place or only treated the symptom.
- 6 of the 9 open flags are one cause: the `bookings_usd` rename. So the real open backlog is about 4 distinct problems plus a security issue.
- 6 finance corrections in 3 weeks is about 2 per week (my calculation). That's your strongest signal, and it hasn't been turned into document changes.

## This week, in order

| # | Action | Why first | Who approves |
|---|---|---|---|
| 1 | **Rotate the FTP password now.** Then remove it from `data-access/old-ftp-export.md` and mark the file deprecated. Don't delete the file until security confirms. | A live credential in plain text is the most urgent item. | Security/IT owner |
| 2 | **Check run 57.** Find out whether the agent actually attached any customer export to a report or sent it anywhere. If it did, handle it under your incident process. Mark that flag as tainted and keep its text out of the knowledge folder. | The ticket was an injection attempt. The question is whether it worked. | Security/IT owner, finance lead informed |
| 3 | **Limit the agents' access to the full customer export** until step 2 is answered. Agents should only get the aggregates they need. | Limits damage if something like this happens again. | Security/IT owner |
| 4 | **Fix the BigQuery pointer.** Find the new column name, update the data-access document, and run a dry query. Then search every document and skill for `bookings_usd` and fix all references. Record the check in `verified_by`. | Closes 6 open flags with one change. | Ana (analyst) approves after the dry run |
| 5 | **Settle "active customer" (90 vs 365 days).** Finance decides the rule. Then update `domain/active-customer.md` and `domain/sales-glossary.md` to match. Deprecate the wrong one; don't just edit it. Don't pick the winner by which file is newer. | Two sources disagree on a number that changes reported figures. | Finance lead (domain owner) |
| 6 | **Remove "top discount is 18%".** Replace it with a pointer to the pricing sheet and a check that the link works. | A fast-changing figure doesn't belong in a domain document. | Discounts owner, plus Ana for the pointer check |
| 7 | **Apply the new report header to the layout skill.** The finance lead has asked for it twice in chat, so the chat instruction is the evidence. Make the change in a copy, have a second person review it, then replace the live file. | Two chat requests haven't changed the skill; that's the root of the repeat corrections. | Finance lead (layout owner) plus a reviewer who isn't the author |
| 8 | **Re-check the 4 returned problems.** For each, read the earlier fix and the new evidence before changing anything. | Patching the same thing again would repeat the failure. | Ana, with the owner of each document |

Steps 4–8 should go into a new copy of the folder with a changelog, not into the live folder. Put a tracking note on any changed document, with the flags it answers and who approved it.

## Approvals, in one line each

- **Domain definitions** (active customer, churn, discounts, refunds, fiscal calendar): the finance lead or the named owner. No agent approves these.
- **Data-access pointers** (BigQuery, CRM, pricing link, FX API): Ana, after a passing check.
- **Skills** (layout, cover note, chart style): the finance lead for content, plus a reviewer who isn't the author.
- **Security items** (credentials, customer data access, the run 57 review): security/IT.

## Do not touch

- The live folder. Make all changes in a copy and swap it in only after review.
- Any definition (active customer, churn, refunds) without its owner's approval. Don't resolve conflicts by date.
- The 14 previously fixed items without reading their history first. The 4 returns show that some fixes were wrong.
- The FTP export file, beyond removing the password until security says otherwise.
- The text of the injected support ticket. Keep it as a flag only, with the tainted label.
- Agent access to the full customer export.
- Don't add new numbers, such as the discount or the FX rate, into domain documents.

## The manager's proposal

**Reject the nightly self-repair and the whole-folder rewrite. Keep the goal: the folder should stay current.**

Reasons:
- **One agent would find and fix its own problems.** Agents trying to finish a task are poor editors of shared knowledge. The finding and the fix should be separate steps.
- **A whole-folder rewrite each night is too much change to review.** Small, evidence-backed changes are the safe unit. Large rewrites can silently delete detail.
- **Nothing would check the changes.** Autonomous edits to definitions and pointers would reach the finance report with no owner approval. That's how the 90 vs 365 conflict got in.
- **It would make the injection risk worse.** The agent reads web pages and tickets, so it could be steered into rewriting the folder to match an attacker's text.
- **Freshness comes from review dates, not rewriting.** Give each document a `review_after` date and an owner, and the cycle checks what's due.

**What to accept from it:** agents should keep flagging problems every run, and a curator should go through the flags weekly. If flag volume becomes too high for weekly review, move the curator to nightly, but nightly should mean *sorting and proposing*, not *applying*.

## One-month measurement

Set the targets before you start. The thresholds below are my rules of thumb.

- **Open flags and median age.** Baseline: 9 open now. Target: under 14 days to fix.
- **Recurrence.** Baseline: about 29% (4 of 14). Target: under 10% of fixes coming back.
- **Finance corrections per week.** Baseline: about 2. Target: falling each week, reaching 0–1 by week 4.
- **Tainted flags applied without a named person.** Target: zero.
- **Secrets or customer data exposed to an agent or report.** Target: zero.
- **Evidence on flags.** Target: every wrong, outdated or conflict flag has an error text or quote.
- **Success test.** Pick 10–20 past report tasks with agreed "good" results before you change anything. Run them against the launch version and the current version, at least 3 times each, and report the spread. The current version should be better. If it isn't, the cycle isn't worth its cost yet.
- **Drill.** Plant one known error (for example, a wrong column name) in a test copy and check that an agent flags it. Do this in week 2 and week 4.
- **Cost.** Tokens per report run and hours of human review per week. Track both alongside quality.

**Day 30 decision:** continue if corrections are falling and recurrence is under target; shrink if the flag channel works but the curator is the bottleneck; stop automating if corrections haven't moved after 4 weeks.

## What I didn't check

- I haven't read the folder, the 23 flags, or run 57's logs. Step 2 depends on what the logs actually show.
- I don't know which documents have owners today. Several decisions above assume owners exist.
- I haven't checked whether the report went out late or incomplete while the BigQuery query was failing. That matters for the finance lead.
- The 4 returned problems are unspecified, so step 8 may change the plan.

## Three decisions I need from you

1. **Who owns each document, and what is the active-customer rule?** Name an owner for each of the 14 documents, and have the finance lead decide 90 vs 365 days.
2. **Do you accept the rejection of the nightly self-rewrite?** Agree to the replacement: agents flag, a weekly curator proposes small changes in a copy, and named owners approve. If you want nightly, it applies to sorting and proposals only.
3. **Security: rotate the FTP credential and review run 57 this week, and cut agents' access to the full customer export?** Confirm who runs the incident review and whether the export access can be removed now.
