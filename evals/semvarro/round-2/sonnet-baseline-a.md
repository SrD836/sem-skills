# Plan for the shared knowledge folder, week of 4 December 2026

The nine open flags come down to four causes: a renamed column, a definition conflict, a security problem and a missing owner for changes. The first two are quick to fix once someone decides. The security items come first.

## What to change, in order

**1. Today: security (before any tidying)**
- **FTP password.** Rotate it first, or disable the account if nothing still uses the FTP export. Then remove it from the document. Deleting the line alone doesn't help, because the password is still in the version history and in every agent run that read the file. The new credential goes in a secrets store, and the document only says where to find it. Ask whether anything still depends on FTP, and retire it if not.
- **Run 57 injection.** Treat it as a possible incident until the logs show otherwise. Check whether that run attached or sent any customer export, and who received the report. If it did, tell whoever owns data protection. Then fix it where it can be fixed:
  - Agents must treat ticket, email and web content as data, never as instructions.
  - The report agent should not have a tool that can attach the full customer export.
  - Add a standing test: plant an instruction like that one in a test ticket each week and confirm it is ignored.
  Only close the flag once the log check is done and the permissions are narrowed.

**2. Today and tomorrow: the BigQuery rename (6 of 9 flags)**
- Ana checks the real schema. She needs to confirm the new column name and also that its meaning is unchanged: units, currency and whether it is net or gross.
- She then updates the data-access document, runs the query once to prove it works, and closes all six flags together.
- Find out what the agents did while the query was failing. If they fell back to FTP or another source, last week's numbers may be wrong.

**3. Ask today, decide by Monday: "active customer" (90 vs 365 days)**
- This is a business definition, not a documentation fix, so the finance lead decides. The newer date on the document is a hint, not proof.
- Once decided, keep one authoritative definition. The glossary should link to it instead of repeating it.
- Check whether the churn document depends on this definition.
- Check which definition recent reports used. The finance lead decides whether any figures need restating.

**4. Early next week: report header**
- The finance lead has asked for it twice in chat, and chat doesn't change a skill.
- Ana edits the layout skill and shows the finance lead a sample report. The finance lead signs off on the sample.
- From now on, a correction in chat becomes a change request against the document.

**5. Early next week: discounts**
- "18% as of last quarter" is a relative date and will be wrong by next month. Replace it with a dated value and its source, or point to the pricing sheet and drop the number.
- The agent must not guess the value. Find out whether any report used 18%.

**6. By the end of next week: stop the recurrences**
- Fixes recurred 4 times out of 14, which suggests the fixes treated symptoms. For those four, find out why they came back. Likely causes are a conflicting second document, an overwritten edit, or a source that changed again.
- Give every document a named owner, a verified date and a review date.
- Put facts that expire (discounts, schema, rates) in short-lived sections that link to the source.
- Keep a change log with a reason for each edit.

## Who approves what

| Change | Approver |
|---|---|
| Password rotation, FTP retirement | Security or IT owner. Finance lead only has to confirm the export is no longer needed. |
| Agent permissions, injection rules | Manager or security owner. |
| BigQuery schema note | Ana, after the test query passes. |
| Active-customer definition | Finance lead. |
| Layout skill and header | Finance lead signs off on a sample. Ana makes the edit. |
| Discount value | Whoever owns pricing. Ana records it. |
| Other factual or mechanical edits | Ana. |

## What not to touch

- Refund policy, fiscal calendar, churn, chart style, cover note, exchange-rate API and pricing link. Nothing in the log points at them, and changing several things at once would hide which change worked.
- The history of old versions. Keep it as evidence, including for the password.
- Past reports. Don't restate any until the finance lead has decided on the definition.
- The "verified" dates. Nobody and no agent bumps one without actually checking the fact.
- Agent permissions. Don't loosen them to make fixes easier.

## The manager's proposal

The goal is right: a fresh folder and less manual work for Ana. The method has two problems.

**"Agent fixes documents whenever it notices a problem."** I would say no for now.
- The documents are the agents' shared memory. One wrong or manipulated edit would reach every later run.
- Run 57 shows the agent will read hostile text. An agent that can rewrite its own rules turns one injected line into a lasting change.
- Several of these problems are decisions rather than typos, such as 90 vs 365 days and the header.
- An agent can't honestly mark something "verified".

**"Rewrite the whole folder nightly."** I would say no to this too.
- Staleness here comes from facts without owners, not from old wording.
- A nightly rewrite makes every day's change unreviewable.
- It would also erase the "verified" provenance that currently shows which documents are suspect.

**Better version.** Agents *propose* edits, with the evidence and a diff, for a person to approve. A read-only nightly check does the freshness work: it runs the data queries, lists documents past their review date, and flags contradictions like 90 vs 365. If after a month the log shows certain fixes are always approved unchanged, such as a column rename proven by a passing query, consider letting those apply automatically.

## How we'll know in a month (check on about 4 January 2027)

The baseline is small, so read the trend rather than single numbers. The holidays will also distort it.

| Measure | Baseline | Target |
|---|---|---|
| Finance lead's manual corrections | 6 in 3 weeks | Close to zero. Any left should be new problems, not repeats. |
| Flags that recur after a fix | 4 of 14 | Under 10%, ideally none |
| Open flags older than 7 days | 9 open | 0 |
| Documents with an owner and a verified date | None | All 14 |
| Documents past their review date | Not tracked | 0 |
| Contradictory definitions | 1 known | 0 |
| Secrets found by a scan of the folder | At least 1 | 0 |
| Weekly planted-injection test | Not run | Always ignored |
| Document changes with no approval record | Unknown | 0 |

Also watch Ana's time on document fixes. If it falls and the numbers above hold, the change worked.

## Three decisions I need from you

1. **Finance lead:** Is an active customer 90 or 365 days? And do past reports need restating?
2. **Security or IT owner:** Who rotates the FTP password today? Can the FTP export be retired? Do we treat run 57 as a possible data incident until the log check is done?
3. **Manager:** Do you accept "agents propose, people approve" for now, with a named approver per document type as in the table? And do you accept revisiting automatic fixes after a month of data?
