# Agent and automation upkeep plan for a three-person team

You can't maintain everything on your list with 4 hours a week, so decide by blast radius. Maintain anything that touches clients, money or data loss. Let internal conveniences rot, but do it on purpose.

I haven't looked at any of these systems. The dates show that nobody would notice a failure. They don't show that anything is broken.

## The forum claim

"A good prompt never needs maintenance" is wrong, and your own table shows why. Only 2 of your 8 items are prompts. The rest are models, keys, cron jobs, data and people. The triage agent shows it best. Its prompt didn't change, but the model behind it did on 14 September, so its behavior may have shifted. Nothing has checked since.

## Do this month, in this order

1. **Email API key (Ben):** it expires 19 December. Rotate it by about 11 December so you have a week of margin. Check first which things use it, probably the invoice reminders and the new agent.
2. **Backup job (give it an owner):** nobody has looked at it since 1 August. Do one test restore. A backup you've never restored is a hope, not a backup.
3. **Triage agent (Ben):** run the 40-case eval now, since the model changed after the evals were written. Fix or delete cases that are out of date.
4. **Invoice reminder agent:** it sends money-related messages to clients and nobody owns it. Name an owner and read its last 10 sent messages. If no one will own it, pause it.
5. **Weekly report (Ana):** look at the latest run and ask whether anyone reads the report. If not, delete it.
6. **Client memory file, before the new agent launches:** this is the item most likely to hurt you. 120 undated facts will end up in customer emails. Delete what nobody can verify, and give every remaining fact a date and a "review by" date. This is a one-off job of about 3 hours.

I'd estimate this setup at roughly 10–12 hours in total across the three of you.

## What to maintain and what to let rot

| Item | Decision |
|---|---|
| Keys, backup, invoice agent, triage agent, client memory, new email agent | **Maintain.** Clients, money or data are at stake. |
| Evals | **Maintain, but only when something changes.** Run them on every model or prompt change, not weekly. |
| Nine skill files | **Let rot on purpose.** Delete the unused ones, since a deleted file can't go stale. Spot-check the rest for 1 hour a quarter, or when one misbehaves. |
| Weekly report | **Keep only if someone reads it.** Otherwise kill it. |
| Prompts of agents whose sampled outputs look fine | **Don't re-read them.** Read the outputs instead. |
| Memory facts about inactive clients | **Archive them.** |

Letting something rot on purpose is only safe if it can't send, delete or pay anything. Write "unmaintained" next to it in the registry.

## A budget that fits in 4 hours

| Task | You planned | Proposed | How |
|---|---|---|---|
| Prompt review | 2 h | 0.75 h | Each owner reads about 10 sampled outputs per agent |
| Memory clean-up | 1.5 h | 0.5 h | Review only facts past their review-by date |
| Eval re-runs | 2 h | 0.5 h | Runs are automated. The time goes on reading failures. |
| Cron watching | 1 h | 0.25 h | Jobs alert you when they fail or go silent |
| Keys | 0.5 h | 0.1 h | Calendar reminders at 30, 14 and 7 days |
| Skill review | 0.5 h | ~0.1 h | 1 hour a quarter |
| **Total** | **7.5 h** | **~2.2 h** | |

That leaves about 1.8 hours of reserve. Expect the new email agent to use most of it in its first month.

## Making it independent of memory

- **One registry:** a single file or sheet with a row per item. Each row has an owner, a backup owner, the last review date, the next review due date, what "healthy" looks like, and a retire condition. Your table above is the start of it.
- **Alerts that push:** have every cron job ping a dead-man's-switch service (healthchecks.io is one) when it succeeds. If the ping doesn't arrive, all three of you get an email. This catches silence, which is how your backup and report jobs would fail.
- **A weekly digest:** one small scheduled job posts every registry item whose next-review date has passed. Have the digest's own heartbeat go through the same dead-man's switch.
- **Pinned models:** pin the model version so upgrades are a decision, not something that happens to you. Make an upgrade trigger the eval run.
- **A duty rota:** one person per week owns the whole 2 hours, and the other two do none. That makes the work visible and stops everyone assuming someone else did it.
- **An ownership rule:** anything without an owner after 30 days gets retired. Right now that includes the invoice agent, the backup, the skills and the evals.
- **Expiry by default:** memory facts and keys carry dates, so staleness shows up on its own.

## The new email-drafting agent

Don't launch it until these are done:

- It has a named owner.
- It has at least 15 eval cases written first.
- It drafts replies and a human sends them.
- It has a kill switch.
- The memory file is cleaned.

Add a "one in, one out" rule: a new agent only ships if you can name what you're retiring or what time budget it takes. Right now your budget is already stretched, so this agent is a trade-off.
