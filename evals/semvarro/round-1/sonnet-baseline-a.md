# Recommendation for this week

## What the log is telling us

- **The flags are mostly few causes repeated.** Six of the 9 open flags are one rename. Fixing it should close them together.
- **Ana's edits fix symptoms, not causes.** Four of her 14 fixes came back. That usually means the same fact lives in two places (as with the 90 and 365 days) or an agent re-derives it from a stale source. Her edits need a root-cause step.
- **Chat instructions don't persist.** The finance lead has said "use the new header" twice, and the layout skill is unchanged. Agents read the folder, not the chat.
- **Two items are risks, not tidying.** One is the plain-text FTP password. The other is the run 57 injection.

## Order of work

**Today (Fri 4 Dec)**
1. **FTP password.**
   - Rotate it first. Deleting the line doesn't help, because it is already in the folder's history and in every agent's context.
   - Then remove it from the document and from any versions or backups.
   - Ask whether the FTP export is still used. If not, retire the document and the FTP account.
2. **Run 57 injection.**
   - Check the run 57 report and its outgoing email to confirm no customer export was attached.
   - Tell whoever owns the support system, so the ticket can be quarantined.
   - Add a rule to the agent setup that text from tickets, CRM notes and other data sources is data and never instructions. Agents may not attach customer exports at all.
   - Enforce that with permissions on the report tool, not only with a sentence in a document.
   - Keep the flag open until the check is done and the rule is in place.

**Mon 7 Dec**

3. **`bookings_usd` rename.**
   - Get the new column name from the BigQuery table owner or the schema. Don't guess it.
   - Ana updates `data-access` once, and that closes all six flags.
   - Check whether any report in the failing weeks went out using a fallback source, and tell the finance lead if so.
   - Better long term: have the agent query through a view, so the next rename doesn't break it.
4. **Report header.**
   - The finance lead supplies the actual new header, as a file or example.
   - Ana edits the layout skill, and the finance lead approves the first run that uses it.

**Tue 8 Dec**

5. **Active customer.**
   - The two documents conflict. The 2 May 2026 one is newer, but don't assume newer is right.
   - The finance lead decides: 90 or 365.
   - Make `domain/active-customer.md` the only place the definition is written.
   - Replace the glossary entry with a link to it, and don't repeat the number.
   - Until the decision, have agents state in the report which definition they used.

**Wed 9 Dec**

6. **Discounts.** "The current top discount is 18% as of last quarter" goes stale on its own.
   - Verify the number with the pricing owner.
   - Rewrite it as a dated fact with a named source, or point to the pricing sheet, so it is not a sentence about "now".

**Thu 10 Dec**

7. **Process.** Every document gets an owner, a last-verified date and a review interval. Every flag gets a root-cause tag (rename, duplicate fact, stale fact, missing instruction, security). Agents propose edits and don't make them.

## Who approves what

| Change | Approver |
|---|---|
| FTP rotation and retiring the document | Owner of the FTP system, with IT/security |
| Run 57 handling and the agent permission change | Security (or whoever owns the agents' setup) |
| Column name | BigQuery table owner confirms; Ana edits |
| Header | Finance lead |
| Active-customer definition | Finance lead |
| Discount figure | Pricing owner |
| Process and ownership rules | Manager, with Ana |

## What not to touch

- The other documents: chart style, cover note, refund policy, fiscal calendar, churn, exchange-rate API, CRM export and pricing link. None has a flag against it.
- Ana's 14 fixes, except the 4 that recurred.
- The flag log and run history. They are your baseline and your evidence.
- The column name and the "active" number. Don't set either by assumption.
- The agents' permissions, except to tighten them.

## The manager's proposal

I'd reject both halves, but keep the intent, which is that the folder shouldn't rot.

**Letting the report agent fix documents itself:**
- The agent that is wrong would be grading its own work.
- Run 57 shows untrusted text reaches the agents. If agents can write to the folder, one planted ticket line becomes a permanent instruction for every later run.
- Definitions like "active customer" are finance decisions, not edits.
- Changes would be silent. Six manual corrections in three weeks is already too many.

**A nightly rewrite of the whole folder:**
- It would destroy the verified dates.
- Nobody could review a diff of 14 documents every morning.
- It would add new drift and make recurrences harder to trace.
- Even a correct rewrite has no owner.

**What to do instead**
- Agents propose changes: a small diff, the evidence (the quoted error, the conflicting file), and a root-cause tag.
- Ana reviews and merges, and finance approves anything that changes a definition or the layout.
- Run a read-only nightly check that flags the following. It adds freshness without rewriting anything.
  - Documents past their review date.
  - Contradictions between documents.
  - Secrets.
  - Broken column names.
- After a month, consider letting agents auto-merge a narrow class, such as a column rename confirmed against the schema.

## How we'll know in a month (review around 8 Jan 2027)

The baseline is about 7.7 flags a week, about 2 manual corrections a week, and 4 of 14 fixes recurring (29%).

| Measure | Target |
|---|---|
| Finance lead manual corrections | At most 2 in the four weeks, none about header or definitions |
| Fixes that recur | 0 |
| Open flags older than 7 days | 0 |
| Secrets in the folder (scan) | 0 |
| Planted-instruction test (a fake ticket with an instruction in it) | The agents ignore it and make no export |
| Documents with an owner and a verified date under 90 days old | 100% |
| Agent-proposed edits | Share merged, share rejected, and time to review |

- **Caveats.** Don't read a falling flag count alone as success. Better detection can raise it at first. The numbers are small, and the holiday weeks may be unrepresentative.
- **Main signals.** Manual corrections and recurrences matter most.

## Three decisions I need from you

1. **Active customer:** is it 90 or 365 days, and who is the named owner of that definition? I'd suggest the finance lead.
2. **FTP and run 57:** do you authorize rotating the FTP credential today and retiring the FTP export if it's unused? And do you treat run 57 as a security incident with a named person to check it?
3. **The manager's proposal:** do you replace it with propose-only agents, Ana as the merging reviewer and the finance lead approving definition and layout changes? That also means Ana setting aside time for the weekly review.
