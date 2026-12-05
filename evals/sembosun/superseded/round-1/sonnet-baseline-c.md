# Agent upkeep plan

Your 7.5 hours of weekly upkeep doesn't fit in your 4 hours. It also has the wrong shape: it's calendar-driven review of things that mostly work. I'd cut it to about 3 hours, spend most of that on checks that run themselves, and keep the rest as slack for the new agent. The hour figures below are my estimates, so adjust them after a month of real data.

## The forum claim is wrong
A good prompt is one input among several. Your own table shows what actually rots:
- **The model changed under the triage agent.** It was upgraded on 14 Sept and nobody has checked it since. The prompt didn't change, but the behavior may have.
- **The data changes.** Client facts go stale, and keys expire on 19 Dec.
- **Silent jobs fail silently.** Nobody has looked at the backup job since August or the weekly report since June, so you don't know whether they work.

## Do this week (urgent)
1. **Email API key (expires 19 Dec).** Ben rotates it by about 11 Dec, with a week of margin. Then add reminders for 30, 14 and 7 days before every future expiry.
2. **Backup job.** Do a test restore, not just a look at the logs. A backup that has never been restored is a hope. The person without an owned item above (probably you) takes this.
3. **Triage agent.** Run the 40-case eval set against the current model now. It's the first time anyone will have run it, so expect some cases to be outdated. Replace them with recent real tickets that went wrong.
4. **Weekly report.** Ana checks the last few runs and confirms it still produces correct output.
5. **Invoice-reminder agent.** It's 9 months old, has no owner, and writes to clients about money. Assign an owner and run a few real examples through it this week, or switch it off. An unowned agent should be off.

## What to maintain
These get the 3 hours:

| Item | New cost | How |
|---|---|---|
| Evals | ~1 h | They run automatically on three triggers: a model change, a prompt change, and monthly. A human reviews only the failures and adds a case whenever a real mistake happens. |
| Cron jobs (report, backup) | ~0.5 h | Add failure alerts and a "didn't run" alert, so silence also raises an alarm. Do a restore test each quarter. |
| Client memory | ~0.75 h | See below. |
| Prompts | ~0.5 h | Review only when a trigger fires (failing evals or a model change), not on a schedule. |
| Keys | ~0.25 h | Calendar alerts, with rotation done when they fire. |
| Skills | ~0.1 h | A quarterly check only. |

**Client memory** is your biggest hidden risk, because the new email agent will quote it to customers. Give every fact a date, a source and a review-by date. Tell agents to treat facts older than about 6 months as unverified. Do a one-time triage of the 120 facts now, deleting the ones you can't confirm, and from then on fix facts as you notice them. Don't do a weekly clean-up.

## What to let rot on purpose
- **The nine skill files.** Nobody has touched them in 10 months. Check which ones any agent actually uses and archive the rest. Review the survivors quarterly, not weekly.
- **Scheduled prompt reviews of working agents.** A prompt that passes its evals doesn't need a weekly read.
- **Anything internal, low-stakes and easy to reverse.** Let it drift, but keep failure alerts on it.

Rotting should be a decision with a rule: if an item has no owner at its next check, it gets switched off, not left running.

## The new customer-email agent
This is the highest-risk item you have, because it's customer-facing. Before it goes live:
- Give it a named owner and its own eval set of 20 to 30 real emails.
- Start in draft-only mode, with a human approving every send for the first month.
- Budget about 1 extra hour a week for that month. That fits in your slack, but only if the cuts above happen first.
- Make sure it reads only dated, reviewed memory facts.

## Making it not depend on memory
1. **One registry file.** One row per item with owner, last verified, next check and a "switch off if overdue" rule. Have a small script post any overdue rows to your team chat every Monday.
2. **No item without a named owner.** Spread them: Ben has two items plus the key, Ana has two, and the third person takes invoices, evals and backup.
3. **Triggers instead of vigilance.** Pin the model version so an upgrade is a deliberate change that automatically runs the evals. Run the evals on every prompt edit.
4. **Alerts that fire on silence.** Each cron job pings a monitor when it succeeds, and the monitor alerts you when a ping is missing.
5. **One fixed 45-minute slot a week.** Put it on the calendar. Its agenda is the overdue list and the failed evals, nothing else.
6. **Review the plan after one month.** If real costs differ from my estimates, move the hours around. Don't add more.
