Load: 7.5 of 4 hours = 187.5 %. To reach 80 %, 4.3 hours must go.

## 1. Load
- 7.5 h planned against 4 h available is 187.5 %. A load above 100 % means the backlog grows without limit, so the wait multiple can't be computed. At 80 % the multiple is 4 (0.8 / 0.2), and at 55 % it is about 1.2.
- 80 % of 4 h is 3.2 h, so 7.5 − 3.2 = 4.3 h go.
- The new agent adds an upkeep cost I estimate at 0.75 h a week (my estimate). That would take the load to 8.25 h, or 206 %.
- Proposed steady state (my estimates): about 2.2 h, or 55 %. The 4.5 h of one-off catch-up work is spread over December on top of it.

## 2. Claims
- **"A good prompt never needs maintenance": unsupported.** No study measures it. Your own table is a counter-example: the triage prompt is unchanged, but the model under it changed 81 days ago. Prompts, memory, jobs and keys decay because the things around them change.
- **Your 7.5 h list is a guess too.** Nothing says those hours are the right dose, so treat every dose below as a hypothesis to test.

## 3. Maintain
Every dose is a hypothesis, with a read-out in 4 weeks. I proposed the owners marked *, because the table named nobody. Please confirm them; the third teammate's name is missing.

| Item | Breaks in 90 days | Cadence | Dose | 4-week read-out | Owner | Floor |
|---|---|---|---|---|---|---|
| Backup job | A failed backup goes unnoticed (unseen for 125 days) | Heartbeat daily; restore test monthly, first Fri 2027-01-08 | Alert if the last success is more than 26 h old; restore one file, 15 min | Restore worked? Alert fired in a test? | Ben* | Read the heartbeat, 2 min |
| Weekly report job | Wrong or empty reports (unseen for 177 days) | Heartbeat; Fri slot | Same alert; skim the latest report, 10 min | Reports on time, last-success shown | Ana | Check the heartbeat only |
| Triage agent and eval set | Silent behaviour change after the model upgrade | Re-run the eval now, then on every model change and quarterly | Re-run the 40 cases, add the 5 latest failures; read 10 live outputs weekly (15 min) | Pass rate before and after, recorded | Ben | Read 3 outputs |
| Invoice-reminder agent | Wrong reminders reach clients (277 days) | Monthly, first Fri | Read 5 sent reminders against the invoices | 5 of 5 correct | Third teammate* | Read 1 reminder |
| Client memory file (120 undated facts) | Stale facts get used in replies | One-off 1.5 h in December, then on every new fact | Add a date to each fact. Delete or re-check facts you can't confirm. Expire facts at 180 days (hypothesis) | Share of facts dated: 100 % | Ana | Date new facts only |
| Email API key | Email stops on 2026-12-19 | Calendar alerts at 30, 14 and 7 days, then a yearly reminder | Rotate once, 0.5 h | New key in use, old key revoked | Ben | Rotate by 12-18 |
| Skill files | Instructions describe an old setup | Quarterly, 0.5 h | Open only the skills used by kept agents | Used skills reviewed | Ana* | Skip the unused ones |

## 4. Let rot or abandon
| Item | Loss accepted | Way out | Revisit |
|---|---|---|---|
| Weekly 2 h prompt review of all prompts | A prompt problem is found later, through its outputs | Replace it with weekly sampling plus the eval | 2027-03-05 |
| Weekly 1 h watching the cron jobs | Slower manual detection | Heartbeat alerts replace it | 2027-03-05 |
| Weekly memory clean-up | Facts about idle clients go stale | Use the one-off clean-up and the 180-day expiry | 2027-03-05 |
| Weekly key and skill checks | None that matter | Replace them with event reminders and the quarterly check | 2027-03-05 |
| Skill files no kept agent uses | The skill is lost | Delete after 90 days untouched (2027-03-05) | 2027-03-05 |
| New email-reply agent | Delayed benefit | Defer to week 5, starting 2027-01-08 (not before) | 2027-01-08 |

## 5. Dates (from 2026-12-04)
- Email API key expires 2026-12-19, in **15 days**.
- Days since last touched:
  - Backup job: 125.
  - Weekly report job: 177.
  - Triage prompt: 287, and 81 since the model upgrade.
  - Invoice prompt: 277.
  - Skill files: 297.
  - Memory file: 247.
  - Eval set: 323 days since creation, never re-run.

## 6. Reviews
- **Weekly:** Fridays, 15 min, shared calendar slot, first on 2026-12-11. Delete any task you know you won't do.
- **Quarterly:** 2027-03-05. Check every job and agent still runs and still does its job, and cross out dead checklist items.
- **Yearly:** 2027-12-03. Ask whether the whole setup still fits the team.
- **Deletion rule:** anything not done in 90 days is deleted or moved to let-rot, never carried over.
- **Doesn't depend on memory:** calendar events and heartbeat alerts (late, not only failed) go to a shared channel. Every item carries an owner and a review date in its file header.

## 7. Pre-mortem: email-reply agent
How it fails in a year:
1. It uses stale, undated client facts and sends a wrong claim to a customer (upkeep).
2. It has no owner, like the invoice agent (upkeep).
3. A model change shifts its tone silently, and no eval exists to notice (upkeep).
4. Drafts get approved unread.
5. Key expiry stops delivery, as on 12-19.

**Decision: plan for it.** Start only after catch-up. It makes drafts only, with a human sending, a named owner and 15 starter eval cases. Its 0.75 h goes in the budget.

## 8. Limits
I can't see runs, logs or the bill. File dates show when something was saved, not whether it is right. All hours are my estimates, except yours.
