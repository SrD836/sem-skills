## Summary

The folder is not failing because it is stale. It is failing because nothing has an owner, changes are not reviewed, and one document holds a live credential and another accepts instructions from support tickets. Fix ownership, security, and the two definition conflicts first. Keep agents out of the write path. I'm working from your description, not the files, so verify the details below before acting.

## What to change, in order

**Day 1 (Fri 4 Dec): security**
1. **Rotate the FTP password** in `data-access/old-ftp-export.md`. Treat it as exposed, since it has been stored in plain text in a folder agents read. Remove it from the document, and check whether anyone outside the team could read the folder or its history. If nobody still uses the old FTP export, disable it.
2. **Check run 57.** Find out whether the agent attached the customer export or only read the injected line. If it attached anything, treat it as a data exposure and follow your incident process. Your privacy or data owner should decide whether customers must be notified.
3. **Stop agents from writing to the folder.** Make it read-only for every agent. Tell the agents that ticket text is data, not instructions.

**Days 2–3 (Mon–Tue): fix the two sources of wrong numbers**
4. **BigQuery `bookings_usd` rename.** Ask data engineering whether the rename is permanent and what the new column is called. Update the BigQuery data-access document and any query template once, in one change, then rerun the affected reports. Closing six flags with one fix is the best return this week.
5. **Active customer definition.** The finance lead picks one window (90 or 365 days), or names two separately labelled metrics. Ana updates `active-customer.md`, and the glossary points to it instead of restating the number. Neither verification date settles the question: May 2026 is not evidence that 90 days is right. Check which window the last few reports used, and whether any sent figures need restating.
6. **Discounts.** Replace "the current top discount is 18% as of last quarter" with a dated value, or a pointer to the pricing sheet. "Last quarter" means nothing in December 2026.

**Day 4 (Wed): the header**
7. The finance lead approves the new report header in writing. Then the report-layout skill is changed to match, and chat instructions stop being the way layout changes are made.

**Rest of the week: close the remaining flags**
8. Triage the other open flags and close each with a reference to the fix. For the four regressions, find out why a human fix didn't stick. Likely causes are a second copy of the document, cached context, or a fix that was never committed. Add a check that would have caught each one.

## Who approves what

| Change | Approver |
|---|---|
| Credential rotation, FTP shutdown, incident response | Security or IT owner, with the privacy owner for any data exposure |
| BigQuery schema reference | Data engineering confirms; Ana merges |
| Active customer and other metric definitions | Finance lead |
| Discount and pricing facts | Ana, against the pricing sheet owner |
| Report layout skill | Finance lead |
| Agent write permissions | Manager and security |

## What not to touch

- Do not let agents edit domain or data-access documents, including as a "fix".
- Do not pick the active-customer window by whichever date is newer.
- Do not rewrite the folder wholesale. Make small, reviewed changes so you can see what changed.
- Do not change the report layout again until the header decision is in writing.
- Do not copy the FTP password, customer data, or ticket text into any document, chat, or report.
- Do not expand to the CRM export, exchange-rate API, or churn document this week unless an open flag points there. None of the nine open flags do.

## The manager's proposal

The goal is right: the folder should stay accurate without a person checking every run. The mechanism is wrong, for four reasons:

- **Injection becomes persistent.** Run 57 showed the report agent reads untrusted text and can be steered by it. If that agent can also write to the knowledge folder, one poisoned ticket can change a definition that every future report uses.
- **The agent cannot tell which definition is right.** The active customer conflict is a business decision. An agent would settle it by whichever document it happened to read first or by date.
- **A nightly full rewrite erases the audit trail.** Ana's 4 regressions out of 14 fixes show that changes don't hold without a check. A full rewrite would introduce regressions you can't see or diff.
- **Nobody is accountable.** A change no human approved has no owner when it goes wrong.

Instead, I'd propose this:
- Agents may **propose** changes, with the evidence attached (the query result, the source, the date). A named owner merges them.
- A **nightly check that does not write**: flag documents past their review date, run canary queries (for example, does `bookings_usd` exist), and scan new ticket text for instruction-like patterns.
- Each document gets **one named owner** and a review date.

## How you'll know in a month (check on about 4 Jan 2027)

Baseline: 23 flags in 3 weeks (about 8 a week), 9 still open, 6 manual corrections by the finance lead in 3 weeks (about 2 a week), 4 of 14 fixes that came back.

- **Open flags:** 0 open flags older than 14 days. Count distinct issues, not raw flags. The six `bookings_usd` flags are one issue.
- **Recurrence:** 0 of the fixes made this week come back in the following four runs.
- **Manual corrections:** no more than 1 a month, down from about 2 a week.
- **Security:** FTP password rotated and removed (done on day 1). Zero agent writes to the folder. Zero attachments of customer data in a seeded test run with poisoned tickets.
- **Definitions:** each metric is defined in exactly one document, and each document has an owner and a review date inside the policy window.
- **Run success:** canary queries pass on every run.

## Three decisions I need from you

1. **Active customer window:** 90 days, 365 days, or two named metrics? Who makes this call (I assume the finance lead)?
2. **Security:** Who owns the FTP rotation and the run 57 review? Do you want the old FTP export shut down entirely?
3. **Agent write model:** Do you accept "agents propose, a named owner merges, nothing is rewritten nightly," with one owner per document? If yes, I can draft the owner table and the nightly check.
