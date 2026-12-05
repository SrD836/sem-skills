Load: 7.5 of 4 hours = 187.5 %. To reach 80 %, 4.3 hours must go.

**1. Load**
- Your proposal is 7.5 h of upkeep against 4 h available, which is 187.5 %. Above 100 % the queue never clears, so the backlog grows every week whatever the plan says.
- 80 % of 4 h is 3.2 h, so 4.3 h must go (7.5 − 3.2).
- The plan below is about 1.5 h/week, or 37.5 % (1.5 / 4). The queue-wait multiple is about 0.6 times a job, against about 4 times at 80 %. The 1.5 h includes my estimates for new tasks. I did arithmetic by hand; the scripts did not run.

**2. Claims**
- "An agent with a good prompt never needs maintenance": **unsupported.** Your own log contradicts it. The triage model changed on 2026-09-14 with the prompt untouched, so behaviour can shift without any edit. I know of no study that measures agent upkeep, so treat the forum line as an opinion.
- Your hour figures (prompt review 2 h, eval re-runs 2 h, and so on) are estimates I have not checked.

**3. Maintain**

| Item | What breaks in 90 days | Cadence | Dose | Read in 4 weeks | Owner | Floor |
|---|---|---|---|---|---|---|
| Backup job | Backups fail silently; unchecked for 125 days | Mon, 0.25 h | Read last run and alert status | Days since last verified backup | Third member (not named) | Open the alert email |
| Restore test | A backup never restored may not work | 1st Mon of month, 0.5 h | Restore one file | Pass or fail per month | Third member | 5 min, one file |
| Weekly report | Report silently stops | Mon, 0.25 h | Check last run output | Missed weeks | Ana | Glance at subject line |
| Triage prompt + eval | Wrong replies after model change | Mon sample 0.25 h; monthly 40-case eval 1 h | Read 10 replies; run eval | Wrong share in sample; eval score vs baseline | Ben | Read 3 replies |
| Reply agent (once live) | Drafts drift; customers get bad answers | Mon, 0.25 h | Sample 10 drafts | Wrong share in sample | Third member (proposed) | Sample 3 drafts |
| Email API key | Email stops on 2026-12-19 | One-off 0.5 h now, then a reminder 30 days before each expiry | Renew (a draft for Ben to approve) | Reminder exists | Ben | None |

Every dose is a hypothesis. Re-read this table on 2027-01-04. Owners marked "proposed" are my suggestion; please confirm them.

**4. Let rot or abandon**

| Item | Loss accepted | Way out | Revisit |
|---|---|---|---|
| Invoice-reminder prompt (nobody, 277 days) | Not acceptable to leave unowned; it sends money-related messages | Decide this week: name an owner, or pause it and send reminders by hand. Pausing is a draft for you to approve | 2026-12-11 |
| Nine skill files (nobody, 297 days) | Stale skills stay until the quarterly review | Delete or move any not used in 90 days; no weekly review | 2027-03-01 |
| Memory file (120 undated facts, 247 days) | Old facts stay until the one-time pass | Replace the weekly 1.5 h clean-up with: date each new fact when written, plus one 1.5 h pass by Ana before the reply agent reads it (my estimate) | 2027-03-01 |
| Prompt review at 2 h/week | Slower detection of gradual drift | Cut to the weekly sample and monthly eval above | 2027-03-01 |
| Watching all crons at 1 h/week | A slow failure is caught later | Replace with the alert and monthly restore test | 2027-03-01 |

**5. Dates** (today is 2026-12-04)
- Email API key expires 2026-12-19: **15 days left.** Ben renews this week.
- Invoice-reminder prompt: 277 days since last edit, no owner.
- Triage model changed 2026-09-14: 81 days with no prompt or eval check.
- Backup job: 125 days since anyone looked.
- Weekly report: 177 days since anyone looked.
- Eval set: 323 days old, never re-run.
- Reply agent: set its go-live date only after the baseline eval passes.

**6. Reviews**
- Weekly: Mondays from 2026-12-07, 15 min. Check the weekly items happened; delete any you will not do.
- Quarterly: 2027-03-01, 1 h. Drop unused skills, confirm every automation still runs, cut anything not done.
- Yearly: 2027-12-06. Does the setup still fit the team?
- Deletion rule: anything not done for 90 days is deleted or moved to let-rot. First check 2027-03-04.
- Heartbeat: the backup and report jobs write "last success" somewhere all three see, and alert all three when late, not only on error.
- Model-change trigger: when a provider announces a model change, run the eval that day. This is a checklist item, not memory.

**7. Pre-mortem: the reply-drafting agent**
1. The model changes silently, as triage did, and tone drifts. Nobody samples drafts. *(upkeep)*
2. Nobody owns it, sampling slips for a month, and bad replies reach customers. *(upkeep)*
3. Client facts in memory are stale, so drafts quote old details.
4. The email key lapses on 2026-12-19 and drafts queue unseen.

Decision: **accept only with a plan.** Humans approve every draft (no auto-send), a named owner, a baseline eval before go-live, the memory pass first, and about 0.25 h/week added (my estimate). If no owner is named, skip it.

**8. Limits**
- I did not open `references/evidence.md` in this run, so the only sources I cite are the ones in the skill text, and none covers agent upkeep.
- The scripts did not run; the arithmetic is by hand.
- Open questions: Who is the third member? What does the invoice-reminder agent do, and does it send to clients? Who owns the reply agent?
- Not for health, legal, tax or investment decisions.

I can have the independent `sembosun-reviewer` check this sheet on a different model if you want it.
