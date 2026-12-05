## Short answer

The forum claim is wrong. A prompt doesn't decay, but the world around it does. Your own table shows it: the support-triage model changed on 14 September and nobody checked the behaviour. Other sources of rot are client facts going stale, upstream formats changing, credentials expiring, and cron jobs failing silently. You don't need to maintain everything on a schedule. You need to watch the few things whose failure would hurt, and let the rest decay where a failure is visible and cheap.

Your 7.5 hours a week is the wrong budget. Most of it is routine review that catches little. Replace it with alerts and triggered checks, and you can stay under about 1 hour a week of recurring human time. That leaves room for the new reply-drafting agent.

## Do this week (before anything recurring)

These are overdue or time-bound, so they come before the weekly routine:

1. **Email provider API key, expires 19 Dec (Ben).** It is 15 days away. Rotate it this week, confirm sending works, and update wherever the secret is stored.
2. **Backup job (nobody, last checked 1 Aug).** Run a restore test now and confirm the last successful backup. Assign an owner. An unverified backup is the biggest risk on your list.
3. **Invoice-reminder agent (nobody, last edited 2 Mar).** It sends money-related messages to customers with no owner. Either assign an owner who checks it against recent invoices, or switch it off until someone does. My default is to switch it off.
4. **Support-triage agent (Ben).** Run the 40-case eval set against the current model once, and sample about 20 recent outputs. This tells you whether the 14 September upgrade changed anything. Then pin the model version so future upgrades are deliberate.
5. **Weekly report (Ana).** Check the last three runs and confirm someone actually reads it. If nobody does, stop it.
6. **Eval set.** Run it once for a baseline. It has not run since January, so its cases may not match current work.

Expect this to take most of your spare hours for one or two weeks. Spread it out if you can.

## What to maintain (recurring)

Cut the weekly load to a short digest and a support sample:

| Task | Frequency | Who | Time |
|---|---|---|---|
| Review a one-line health digest: cron results, errors, failed alerts | Weekly | Rota of one | 15 min |
| Read 10 support-triage outputs, flag wrong routing | Weekly | Ben | 30 min |
| Backup restore test | Monthly | Named owner | 30 min |
| Re-run eval set and read the summary | Monthly, and on any model or prompt change | Ben | 20 min |
| Expire or archive memory facts that are old and unverified | Monthly | Ana | 30 min |
| Skill review (archive unused, fix any that are used) | Quarterly | Rota | 30 min |

That is about 45 minutes a week plus roughly 2 hours a month, around 1 hour a week in total.

## What to let rot on purpose

Rot is acceptable only where failure is visible and cheap. Rot is not acceptable where failure is silent and reaches customers, money or data.

- **Let rot:** The nine skill files, if nothing uses them. Archive any unused in 90 days, and fix a skill only when someone needs it. Don't audit them on a schedule.
- **Let rot:** Old, undated client memory facts. Don't audit all 120 now. Mark them as unverified, and let anything not re-confirmed within six months expire.
- **Let rot:** Weekly prompt reviews. Replace them with reviews triggered by events (a model change, eval failure, or a customer complaint).
- **Let rot:** The eval set's weekly run. Run it monthly and on change. Refresh cases only when they stop matching real work.
- **Don't let rot:** Backup, invoice reminders, email key, support triage and the new reply drafter. Each one touches customers, money or data.

## How to set it up so it doesn't depend on memory

1. **One register file in the repo.** For each item, record: owner, named backup owner, last verified date, next check, where failures go, and how to turn it off. Review the register at the monthly meeting and let it drive every reminder.
2. **Dead-man's-switch monitoring on every cron job.** Each job pings a heartbeat when it succeeds. Silence raises an alert. This replaces "watching the cron jobs" with an alert only when something breaks.
3. **Automated expiry checks.** A script or scheduled job warns at 30, 14 and 7 days before each key or certificate expires. Add a calendar entry as a backup. This would have caught the 19 December deadline months ago.
4. **Route alerts to a shared channel,** not one person's inbox. Every alert needs a named owner.
5. **Pin model versions** and make upgrades an explicit change: upgrade, then run the eval set, then decide.
6. **Give memory facts a date and a source.** Each fact gets `last_verified` and `source` fields, and agents should cite the date when they rely on a fact. Stale facts then age visibly, rather than silently.

## The reply-drafting agent

Before you launch it:

- **Keep a human in the loop.** Drafts are reviewed before sending. Don't auto-send, and don't let it make refund, pricing or policy commitments.
- **Build an eval set from real past emails** with the replies your team actually sent, separate from the 40 triage cases.
- **Track how much people edit drafts before sending.** That is free, continuous quality monitoring.
- **Fix the client memory first.** The drafter will repeat stale or wrong client facts to customers, so memory rot becomes a customer-facing problem.
- **Name an owner.**

The drafter will likely take 1 to 2 hours a week of review once it is live. With about 1 hour of recurring maintenance, your total is roughly 2 to 3 hours of your 4. That works, but only if the one-off catch-up above is finished first.

I can draft the register file, the heartbeat and expiry-check scripts, or the eval-run checklist if you want them.
