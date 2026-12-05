# Maintenance plan for your agents and automations

You're right to worry, but I can't tell from this list whether anything is broken yet. The list shows nobody has looked, which is different from things failing. So the first job is to measure.

On the forum claim: a good prompt only fixes the prompt. Most of your risks sit outside it, and your own table shows three examples:
- **The model changed.** On 14 September the model behind the triage agent was upgraded and the prompt wasn't touched. Its behavior may have shifted, and nobody has checked.
- **The key expires.** The email key runs out on 19 December, whatever the prompt says.
- **The data aged.** 120 undated client facts from April are now eight months old.

## What to maintain, in priority order

**This week:**
1. **Email API key (Ben).** It expires in 15 days. Rotate it by 11 December, confirm the agents still send, and revoke the old key. If it lapses, the invoice reminders and the new reply agent both fail silently.
2. **Backup job.** Nobody has looked at a run since 1 August. A backup nobody has restored from is only a hope. Check that recent runs succeeded and do one test restore. Give it an owner today.
3. **Invoice-reminder agent.** It has no owner, it sends money-related messages to clients, and its prompt dates from March. Read its last 10 outputs. If they're fine, assign an owner. If you can't find one, switch it off, because an unowned agent that writes to clients is the worst thing to leave running.
4. **Support-triage agent.** Run the 40-case eval set against the current model. This gives you a baseline, and it also shows how stale the eval set is. Fix or replace the cases that no longer match how you work.

**Within the next three weeks:**
- **Weekly report job (Ana).** First ask whether anyone reads the report. If nobody does, delete the job. If someone does, check the last few runs.
- **Client memory file (Ana).** Do a one-time pass of about 3 hours. Delete what you can't verify. Put a date and source on every fact you keep. Then add a rule that any fact older than 90 days gets re-confirmed or dropped. This matters most before the new agent goes live, because it will quote these facts to customers.

## What to let rot on purpose

Let something rot only if it fails loudly, costs little when it fails, and doesn't touch clients, money or data.
- **The nine skill files.** Don't review them weekly. Spend 30 minutes once to delete any you don't use, and fix the others only when one misbehaves. Dead skills are clutter, so deleting them beats leaving them.
- **Routine prompt polishing.** A stable agent with no complaints and a passing eval doesn't need its prompt reviewed every week. Edit a prompt only when an eval fails, the model changes, or a person complains.
- **Growing the eval set.** Keep the 40 cases. Add a case only when a real failure shows up.
- **The weekly report, if nobody reads it.** Let it die.

## The new email-drafting agent

I'd hold off launching it until the basics below exist. It faces customers and reads the memory file, so it carries the highest risk of the lot. If you go ahead, set it up like this:
- Give it a named owner.
- Have it draft only, with a human clicking send.
- Write about 15 eval cases from real emails before launch.
- Add a kill switch.
- Budget about 1 hour a week for it during its first two months.

A good rule going forward is that no agent ships without an owner, a review-by date and a way to turn it off.

## Fitting into 4 hours a week

The 7.5-hour plan assumes people do manual checking. Most of that can be automated, so the human time goes only to failures.

| Task | Planned | Realistic |
|---|---|---|
| Watching cron jobs | 1 h | 0.25 h. Use alerts instead of watching (see below). |
| Backup restore test | not planned | 0.15 h a week (a 30-minute test once a month) |
| Keys | 0.5 h | 0.1 h. Use calendar reminders at 30, 14 and 7 days before expiry. |
| Eval re-runs | 2 h | 0.5 h. Run them automatically on a schedule and whenever the model changes. Humans read only the failures. |
| Prompt review | 2 h | 0.5 h. Read about 10 real outputs per agent each week, and edit only when something looks wrong. |
| Memory clean-up | 1.5 h | 0.5 h, once dated entries and expiry rules exist |
| Skill review | 0.5 h | 0 h weekly, with a 1-hour review each quarter |
| New email agent | not planned | 1 h |
| **Total** | 7.5 h | about 3 h, which leaves a 1-hour buffer |

The one-time catch-up (key, backup, memory pass, eval baseline) needs roughly 8 to 10 hours. Spread it over three weeks and let it take priority over the steady-state tasks.

## Making it not depend on anyone remembering

1. **One registry file.** For every agent, job and key, record the owner, what it does, when it was last verified, the next review date, and what triggers a review. Everything on your list gets a named person. If one person holds more than three items, move some.
2. **A weekly health-check job that posts to a shared channel.** It should report:
   - last run and success state of each cron job
   - days until each key expires
   - age of the oldest memory entry
   - latest eval pass rate
   - any item past its review date, with its owner's name
3. **Dead-man's-switch alerts for the cron jobs.** Each job pings a monitoring service when it finishes. If the ping doesn't arrive, the service alerts you. This also covers the health-check job, so a silent failure of the watcher gets noticed.
4. **Triggers instead of schedules where possible.** A model change, a key within 30 days of expiry, or a failed eval should each create a task automatically. Nobody should have to remember to look.
5. **A fixed weekly slot.** Use one 1-hour block, with the person on duty rotating each week among the three of you. The channel post tells whoever is on duty what to look at.
6. **Auto-pause.** If an item stays red for two weeks with no owner response, the system pauses it, starting with anything that writes to clients.

The checks only help if someone acts on them. That's why every item needs a named owner and an automatic fallback to pausing it.
