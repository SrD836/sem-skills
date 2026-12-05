The 7.5 hours of upkeep you listed doesn't fit in 4, and most of it shouldn't be done at all. I've written a maintenance sheet that uses about 1.75 h/week, which is 44% of your 4 hours (my estimate). It passes the skill's 7-point lint check. I haven't had it reviewed yet.

The forum claim is wrong, and your own table shows it. The triage agent's model changed in September under an unchanged prompt. The email key expires on its own schedule, and client facts go stale. None of those live in the prompt.

## Do this week
1. **Email provider key (expires 19 Dec).** Ben should rotate it. I haven't touched it. The new email-draft agent will share this key, so rotate before it launches.
2. **Backup job.** Nobody has looked at it since 1 Aug and it has no owner. Restore one backup as a test (about 1 h). A backup nobody has restored may not work.
3. **Support-triage agent.** Run the 40-case eval on the current model now (about 1 h). It has never been run, and the model changed in September. That gives you a baseline.
4. **Owners.** Assign one to every item, plus a backup. I proposed:
   - **Ben:** key, triage agent, eval set.
   - **Ana:** weekly report, memory file.
   - **Third person:** backup job, invoice agent.

## What to maintain
Each item gets a cadence, a dose, an owner, and a minimum to keep doing if time runs short.

| Item | Cadence and dose |
|---|---|
| Triage agent | Weekly: sample 10 outputs. Run the eval after any model or prompt change. |
| Invoice-reminder agent | Weekly: sample 5 sent reminders. It touches money, so it needs an owner now. |
| Backup job | Failure alert, plus a weekly "all green" message. Restore test quarterly. |
| Weekly report job | Failure alert. Read one report a month. |
| Email key | Calendar reminders at 30, 14 and 7 days before every expiry. |
| Memory file | Date every new fact. Review the facts the agents actually use, quarterly. |
| Eval set | Run it monthly and on any change. Add every real failure as a new case. |

## What to let rot on purpose
- **Nine skill files:** review one only when an agent output fails or a model changes.
- **Scheduled prompt review (2 h/week):** replaced by sampling outputs. Edit a prompt when the samples show a defect.
- **Full memory clean-up (1.5 h/week):** replaced by dating new facts and the quarterly review. Facts nobody uses can age.
- **Editing the 40 eval cases for its own sake:** only add failures.

## Making it independent of memory
- **Calendar and alerts:** recurring calendar events with a named owner. Cron failure alerts go to all three of you, not one inbox.
- **Silence is an alarm:** if the weekly "all green" message doesn't arrive, treat it as a failure.
- **Owners and backups:** every item has an owner and a backup, so one person being away doesn't stop it.
- **Adding a new automation:** it needs an owner and a dose in the sheet. If the budget is full, something moves to "let rot" first.

## New email-draft agent
It adds about 1 h/week for its first 4 weeks (you review every draft), then 0.25 h. That is 69% of your time during burn-in and 50% after, so it fits. I'd hold the launch until these are true:
- It has a named owner.
- 15 eval cases are written.
- A human sends every reply.
- The off switch is documented.
- The key is rotated.

## One-time setup
It fits inside the 4 h/week:
- **Week of 7 Dec (about 2.75 h):** rotate the key, test a restore, run the baseline eval, and agree owners.
- **Week of 14 Dec (2 h):** set up the cron alerts and the weekly "all green" message.
- **Late Dec or early Jan (2 h):** date the memory facts that are in use, and archive the rest.

The sheet also covers a pre-mortem and a review date of 8 Jan 2027, and it keeps every deleting, paying, key-rotating or switch-off action as a draft for the owner to approve. I used "Person C" in the sheet because you didn't name the third person, and the owner assignments are my proposal.

I can run `sembosun-reviewer` on the sheet for a read that isn't anchored on mine. It should run on a model other than Sonnet 5.5, which wrote the sheet. Do you want that?

Sheet: `<scratchpad>/maintenance-sheet.md`. That is session scratch space, so copy it somewhere durable.
