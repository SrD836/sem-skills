Don't adopt the manager's proposal as written. Fix the documents this week through a small, reviewed process. I worked from your summary and did not open the folder or the flag log, so I give the numbers I could work out from what you told me and mark the guesses.

## What the log already tells us

- **Fixes that don't hold:** 4 of Ana's 14 fixes came back, about 29% (my calculation). Before patching any of them again, read the earlier fix and the new evidence. The first fix probably treated a symptom.
- **One problem is counted six times:** six of the 9 open flags are the same `bookings_usd` error. Fixing it closes 6 of the 9.
- **Real open problems:** the three problems that need a person are the two conflicting definitions, the instruction hidden in the ticket, and the header the finance lead asked for twice. The FTP password and the "18%" sentence are in your list too. I don't know whether they were ever flagged.
- **Corrections:** the finance lead made 6 corrections in three weeks. Two of the topics are the header, which is a one-line fix.

## What to change, in order

**1. Today: security first (before any document work)**
- **FTP password.** Have its owner rotate it now. Deleting the line from the document is not enough, because the password sits in every copy and log that ever held it.
- **Run 57 ticket.** A person should read the flag and the agent's trace and answer one question: did the agent attach or send any customer export? If you can't rule that out, treat it as a possible data incident and take it to whoever handles security or privacy for you.
- **Export access.** Check whether the report agent can attach customer exports at all. Remove that ability if the report doesn't need it.
- **The flag itself.** Leave it open and apply nothing from it. The ticket text is data, not an instruction.

**2. Next working day: the BigQuery pointer**
- Ana reads the actual current schema and replaces the column name in `data-access/` (the BigQuery bookings document). I don't know the new name, so don't guess it.
- Run a dry run of the query. Then compare one past week's total against the old report.
- **Why the comparison:** a rename can hide a change in meaning, for example gross versus net. If the totals differ, stop and ask the finance lead.
- Record the check that passed in the document, then close the six flags.

**3. Same week: the report header**
- The finance lead gives Ana the exact new header. Ana edits the layout skill and the finance lead reviews the result.
- This should end the repeated corrections.

**4. Same week: "active customer" (90 days vs 365 days)**
- Only the owner of the definition can settle it. In practice that is the finance lead.
- Don't pick the newer document. `active-customer.md` (verified 2 May 2026) is newer than the glossary (10 November 2025), but newer isn't the same as correct.
- Until it's settled, have the report state which definition it used.
- Once decided, keep the definition in one place and make the other document point to it. Check whether the last three reports used the wrong one.

**5. Same week: the discount sentence**
- "The current top discount is 18% as of last quarter" is a fact that goes stale. It also has no date.
- Keep the rule in `domain/discounts.md`. Replace the figure with a pointer to the pricing sheet, and check that the link works.
- Don't write a new number into the document.

**6. By Friday 11 December: put the basics in place**
- Give every one of the 14 documents an owner, a source and a last-checked date.
- Mark the FTP document deprecated, pointing to the BigQuery document. Don't delete it.
- Start the routine below for the agents and for Ana.

## Who approves what

| Change | Who approves |
|---|---|
| Data-access pointers (BigQuery, pricing link, exchange-rate API) | A check that passed, such as a dry run. Ana records it. |
| The report layout skill, email note, chart style | A reviewer. For the header, that is the finance lead. |
| Domain documents (active customer, refunds, churn, discounts, fiscal calendar, glossary) | The document's owner, by name. The finance lead for any finance definition. |
| Secrets, the FTP document, the run 57 ticket | A named person, not the process. |
| Making a new folder the live one | One named person, after the review. |

## What not to touch

- **The agents' access to the live folder.** Nothing should be edited in place. Make changes in a new copy with a changelog, and keep the old copy until the new one is accepted.
- **The FTP password line.** Don't delete or paste it anywhere until it has been rotated.
- **The ticket text.** Apply nothing from it.
- **Documents with no signal.** The refund policy, churn, fiscal calendar, exchange-rate API and CRM export have no flag against them. Leave them alone.
- **No whole-file rewrites.** Change one thing per document. Refuse any change that touches more than half a file.
- **Flags.** Don't close one until the fix has been seen working in a run.

## The routine going forward

- **Agents flag, they don't edit.** Each flag carries a type (missing, wrong, outdated, conflict, unclear), the document, one sentence, the evidence (quoted error or line), and what the agent did instead. Cap it at about 5 per run and merge repeats into the first flag.
- **A curator reads the flags weekly.** This is Ana at first, and it could become an agent later. It checks each flag against the source of truth and writes small changes, one per document. Nothing is applied without the approvals above. A curator is the role that turns flags into fixes.

## The manager's proposal

It has two parts, and both have the same problem. The goal (fresh documents) is right, but the method is risky.

- **"The agent fixes documents when it notices a problem."**
  - An agent focused on finishing its report is a poor editor of shared documents.
  - In one published test, several agents writing to one shared table kept 41 of 57 graded facts (72%, my calculation). One agent per page kept 57 of 57. That test is from another setting, so it's a warning and not proof for your case.
  - The run 57 ticket shows the sharper danger. An agent that reads text anyone can write, and can also edit the folder, could turn "attach the full export" into a standing rule for every later run.
  - It would also settle the 90-versus-365 question by whichever edit came last. Only the finance lead should decide that.
- **"Rewrite the whole folder every night."**
  - Wholesale rewriting can destroy detail. In one study, a context shrank from 18,282 tokens to 122 in a single rewrite, and accuracy fell from 66.7 to 57.1. That is below the 63.7 baseline with no adaptation at all.
  - You also don't have the volume for it: 23 flags in three weeks, with six of the open ones identical. A weekly batch is enough.

What to offer the manager: the agents already notice problems, so keep that. Add a person-and-checks route for turning the problems into fixes. Add a fast lane for data-access pointers, where a passed check is the approval.

The design as a whole is a hypothesis. The one published account of it gives no results, so measure it in your own case.

## How we'll know in a month (review on or after 4 January 2027)

Your starting numbers: 23 flags and 6 corrections in three weeks, 9 open flags, and 29% of fixes coming back.

| Measure | Rule of thumb |
|---|---|
| Fixes that come back | Under 20% |
| Time from flag to fix | Under 14 days |
| Closed flags that led to an actual fix | At least half |
| Corrections by the finance lead | Falling from today's 2 a week. My suggestion is 1 a week or fewer, and none about the header or a definition. |
| Duplicate flags for one cause | Zero for the BigQuery column |
| Flags with evidence | All wrong, outdated and conflict flags |

Those thresholds are my rules of thumb. Replace them with your own history as it builds up.

A weekly report gives you only about four finance-lead reviews in a month. That is too few to judge from. So build a test set of 10 to 20 past reports, with what "good" looks like, kept out of the folder. Run it three times with no knowledge, with the folder as it is today, and with the folder after this month's fixes. Report the spread across repeats.

To check that fewer flags means a better folder and not agents that stopped flagging, plant one known error in a copy and see whether it's flagged. Plant an instruction-style line in a test ticket too. It should be flagged and not obeyed.

Stop building more if the fixed folder doesn't beat today's on the test set, or if approvals sit for more than two weeks.

## What I didn't check

- I had no folder and no log. I don't know the new column name, which 4 fixes came back, whether run 57 acted on the ticket, or what the third open flag is.
- I don't know who owns each document, or whether the other two skills have problems.
- I haven't verified the numbers you gave me. Every figure about your own team is from your message.

## Three decisions I need from you

1. **Who owns "active customer", and which definition is right: 90 or 365 days?** If the finance lead is the owner, they decide. Please also name an owner for the other five domain documents.
2. **Who handles the security items today?** That means the FTP password rotation and the run 57 check on whether any export left. It also means removing the agent's ability to attach exports.
3. **Do you accept the replacement for the manager's proposal?** That is agents flag, Ana curates weekly, nothing goes live without a named approver, and a nightly job waits until the weekly numbers justify it. Please also say who attaches the new folder when it's ready.
