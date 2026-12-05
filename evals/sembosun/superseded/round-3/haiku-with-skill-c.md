I couldn't read the sembosun skill file or its scripts, because the tool denied access to that folder. So I applied the audit from your brief and didn't run `plan_lint.py` or `sembosun-reviewer`. Treat the sheet below as a draft. It needs a lint pass and an independent review before you rely on it.

# Maintenance sheet, drafted 2026-12-04

## Verdict

The forum claim is wrong. A good prompt only fixes the prompt. The rest of the system changes underneath it. Your own inventory shows this: the support-triage model was upgraded on 2026-09-14 and the behaviour was never rechecked. Models, client facts, invoice rules and API keys all change, and cron jobs fail without telling anyone.

Your proposed 7.5 h/week is about double your 4 h. Most of it is manual watching that can be automated. The steady-state cost I'd recommend is about 1.1 h/week, plus a one-off catch-up of about 8 h over the next three weeks.

## Hard flags, most urgent first

1. **Email API key expires 2026-12-19** (15 days). Owner Ben. Rotate by 2026-12-18. If it lapses, anything that sends email stops, possibly silently. *Rotation is a draft action: it needs your approval.*
2. **Backup cron not checked since 2026-08-01** (4 months), no owner. A backup you have never restored is not proven. Run a restore test.
3. **Weekly report cron not checked since 2026-06-10** (about 6 months), owner Ana. It may have been failing for months.
4. **Support-triage model changed 2026-09-14, prompt not rechecked** (about 11 weeks). Behaviour may have drifted. Run the eval set and compare.
5. **Eval set (40 cases) never re-run, no owner.** It is the only instrument that would show you rot, and nobody has used it in 11 months.
6. **Invoice-reminder prompt: no owner, last touched 2026-03-02.** It affects money and has no one responsible.
7. **Memory: 120 client facts, none dated.** Undated facts can't be verified, and they feed client-facing output. Check your data-retention obligations for client data here.
8. **Nine skill files: no owner, last touched 2026-02-10.** Some are probably unused.

## Maintain

| Item | Owner | Dose | Why it stays |
|---|---|---|---|
| Backup job | Rotating (see below) | Automated failure alert, plus restore test monthly (30 min) | An unrestored backup is not a backup |
| Weekly report cron | Ana | Automated failure alert, plus monthly 10-min look at output | Cheap to automate; silent failure is the risk |
| Eval set (40 cases) | Ben | Scheduled weekly run (automated), failures reviewed monthly (30 min); extended before any new agent | It detects rot for everything else |
| Support-triage prompt | Ben | Event-driven: any model change triggers an eval run and prompt review within 1 week; otherwise quarterly (1 h) | Model upgrades change behaviour |
| Invoice-reminder prompt | Assign one named owner now | Quarterly review (1 h); monthly sample of 5 sent reminders (15 min) | Money-affecting, currently unowned |
| Email API key | Ben | Reminders at 30, 14 and 7 days before expiry; rotation runbook written once | Expiry is a date, so use a date alarm |
| Memory (client facts) | Ana | Monthly spot check of 20 facts (30 min); date every fact at source; quarterly clean-up | Stale client facts create wrong replies |
| Skills (the ones in use) | Rotating | Quarterly review (30 min), and on any model change | Cheap, and they go stale with the model |

## Let rot on purpose

| What | What happens instead | Why it is safe |
|---|---|---|
| Weekly human watching of cron jobs (1 h/week) | Alerts on failure; human looks monthly | The alert is the watch. A human reading green logs adds little |
| Weekly full prompt review (2 h/week) | Quarterly, plus event-driven after model changes | Prompt text changes slowly; models change fast, so the trigger matters more than the calendar |
| Weekly memory clean-up (1.5 h/week) | Monthly spot check; clean-up quarterly | Client facts change slowly |
| Weekly eval re-run by hand (2 h/week) | Automatic weekly run; humans look only at failures | Running is automated; judging is what needs a person |
| Unused skills among the nine | **Draft:** archive (move, don't delete) after a usage check | Archived skills can be restored. Deleting cannot |
| Undated memory facts unused for 3 months | **Draft:** archive, out of the retrieval set | Same reason: archive, don't delete |

"Let it rot" here means stopping active maintenance *and* recording the decision in the register, so it is visible. It does not mean ignoring it.

## Budget

| Layer | Who | Time |
|---|---|---|
| Weekly: read the alert digest, fix or log anything red | Rotating, one person per week | 0.5 h/week |
| Monthly: eval failures, 20 memory facts, restore test, 5 invoice samples, skill usage check | Rotating | about 1.75 h/month, about 0.4 h/week |
| Quarterly: both prompt reviews, skill review, archive pass | Shared | about 2.5 h/quarter, about 0.2 h/week |
| **Steady state** | | **about 1.1 h/week** |
| One-off catch-up (Dec–Jan): key rotation, restore test, eval baseline, triage prompt check, invoice review, memory pass on facts the reply agent will use | Mixed | about 8 h over three weeks |

Week 1 (4–11 Dec): restore test on backup, check report cron, set up alerts, assign owners.
Week 2 (11–18 Dec): rotate the email key *before 18 Dec* (approval needed), eval baseline run, triage prompt check.
Week 3 (18 Dec onward): invoice review, memory pass. Expect less time over the holidays and plan around that.

## How to set this up so it doesn't depend on memory

1. **One register.** A single table (a file in the repo or a shared sheet) with: item, owner, backup owner, last checked, next due, the dose, and a link to a five-line runbook. Every agent, cron, skill file and key goes in it, including the new reply-drafting agent before it ships.
2. **Alerts, not reminders from people.** Cron failure notifications go to a shared channel. The eval run posts its pass rate weekly and alerts when it drops. Key expiry raises alerts at 30, 14 and 7 days.
3. **A check on the register itself.** A small scheduled job reads the register and alerts when any "next due" date has passed. That way a missed review is also visible.
4. **Rota, not heroes.** Each person takes the weekly digest for one week in three. Every item has a named backup owner, so a holiday doesn't stop it.
5. **Triggers in writing.** "A model changed" starts the eval and prompt review within a week. Put that rule in the register so nobody needs to remember it.
6. **Archive, never delete,** and log every archive in the register.

## Before the new reply-drafting agent goes live

- Give it a row in the register and a named owner.
- Extend the eval set with at least 20 real customer-email cases, reviewed by a human.
- Start draft-only: a person reads and sends every reply for the first weeks.
- Give it only dated client facts.
- Pin the model version and add it to the model-change trigger.
- Budget about 1 h/week for sampling drafts during the first four weeks. Launch once the catch-up is done, around mid-January. Launching now would put it on top of the key, backup and eval backlog.

## Pre-mortem: how this fails

- **The rota stops because "nothing has broken."** Mitigation: the register's overdue check raises an alert when a review is missed.
- **Alerts get ignored.** Mitigation: alerts post to one channel with a named owner for each, and the weekly digest must be read.
- **The key lapses on 19 Dec.** Mitigation: the 30/14/7-day alerts and rotation by 18 Dec.
- **The backup has been silently failing.** Mitigation: restore test this week.
- **The reply agent ships with stale client facts.** Mitigation: the launch gates above.
- **Someone deletes a skill or fact to tidy up.** Mitigation: archive-only rule.

## Draft actions awaiting your approval

- Rotating the email API key (Ben, by 18 Dec).
- Archiving unused skills and undated, unused memory facts.
- Any change that switches a cron job off. This sheet does not switch anything off.

## Not yet done

- `plan_lint.py` has not been run, because I couldn't access the skill's scripts.
- `sembosun-reviewer` has not been run. I'd run it on a different model from the one that drafted this sheet.

Tell me whether you want me to run the lint and reviewer once the script path is accessible, and whether you want the register drafted as a file.
