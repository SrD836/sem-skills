# Maintenance plan for your agents and automations

The forum claim is wrong, and your own table shows why. The triage prompt hasn't changed since February, but the model under it changed in September, so its behaviour may have changed too. The key expires in 15 days, the backup job hasn't been checked in four months, and your client facts go stale on their own. A good prompt only controls one of those risks.

Your 7.5 hours is also more than you have: 4 hours is about 53% of that. Calendar-based upkeep for everything won't fit, so some items have to be driven by events or alerts, and some have to be dropped on purpose.

## Do first (this week and next)

These are ordered by how hard the deadline is and how bad a silent failure would be.

1. **Email API key (Ben), by about 10 December.** It expires on 19 December. If it lapses, the invoice reminders, the triage agent and the new reply-drafting agent can all fail at once. Rotate it now and put the next expiry in a calendar with 30-, 14- and 7-day warnings.
2. **Backup job (nobody owns it).** Give it an owner today, then do an actual restore test. Nobody has looked at it since 1 August, and a backup you haven't restored from is only a hope.
3. **Triage agent (Ben).** Run the 40-case evaluation set against the current model. It was built for exactly this situation: the model changed in September and the prompt didn't. Expect some of the 40 cases to be out of date too, so fix those as you go.
4. **Weekly report job (Ana).** Check the last few runs. It hasn't been reviewed since June, so it may have been failing or producing wrong output for months. Add an alert for when it fails or doesn't run.
5. **Memory file (Ana).** This is the riskiest asset once the email-drafting agent exists, because it will turn undated client facts into text sent to customers.
   - Spend one sitting on the 120 facts. Check each one and give it a date and a source.
   - Delete what you can't verify, or tag it "unverified, don't state to customers".
6. **Invoice-reminder agent (nobody owns it).** It writes to clients about money. Read a sample of its recent output. If it's fine, assign an owner. If you can't find an owner, pause it.

I estimate this catch-up at about 7 hours in total, spread over two weeks. That is a one-off cost and sits outside the weekly budget.

## Let rot on purpose

"Let rot on purpose" means you decide it, write it down and give it an end date. It doesn't mean forgetting it.

- **Nine skill files:** drop the weekly review. Check once which ones are actually used and delete the rest. Review the survivors quarterly or when one misbehaves. Anything unused by the end of January gets deleted.
- **Calendar-based prompt review for agents with no complaints:** replace it with event-driven review. Review a prompt when the model changes, when someone complains, or when the owner's business rules change.
- **Weekly memory clean-up:** replace it with write-time hygiene (below) and a monthly sweep.
- **Weekly eval re-runs:** replace them with automatic runs.

## A budget that fits in 4 hours

These numbers are my estimates, not measurements.

| Task | Your plan | Proposed |
|---|---|---|
| Prompt review | 2 h | 0.75 h (event-driven) |
| Memory clean-up | 1.5 h | 0.75 h (monthly sweep plus dating at write time) |
| Eval re-runs | 2 h | 0.5 h (automatic, you only read failures) |
| Watching cron jobs | 1 h | 0.25 h (alerts, you only react) |
| Keys | 0.5 h | 0.1 h (calendar expiry reminders) |
| Skills | 0.5 h | 0.1 h (quarterly) |
| **Total** | **7.5 h** | **about 2.5 h** |

That leaves about 1.5 hours of slack. Use it for the new agent, which will need roughly an hour a week while it settles in.

## Making it not depend on anyone remembering

1. **One registry, one page.** Give each item a row with:
   - a named owner (a person, never "nobody")
   - the trigger for review
   - the next review date
   - what "broken" looks like
   - a retirement date
   
   If an item can't get an owner, it gets retired. With three people and eight items, spread them evenly. Right now Ana and Ben hold everything that has an owner, and the third person holds nothing.
2. **Alerts for silence, not just errors.** Every cron job should report success to a channel or a heartbeat service. An alert should fire when the success message *doesn't* arrive. Backups also need a scheduled automatic restore or integrity check.
3. **Evals that run themselves.** Run them monthly and whenever the model or a prompt changes. Pin the model version where your provider allows it, so upgrades aren't silent. When a failure appears, it goes to the item's owner.
4. **Memory hygiene at write time.** Every new fact needs a date and a source. Facts older than about six months get treated as unverified, and the agents must not state them to customers.
5. **Calendar events for everything dated,** with the owner invited. This covers key expiry, the monthly memory sweep and the quarterly skill check.
6. **A weekly overdue digest.** Send one message listing every registry item past its review date. If it's long for three weeks running, retire something instead of working harder.

## The new reply-drafting agent

Don't launch it until the key is rotated and the memory file is dated. Then require these before go-live:

- a named owner
- an eval set of about 20 cases, including cases where the memory facts are stale or wrong
- drafts only, with a human approving every send (you said it drafts, so keep it that way)
- a retirement or review date in the registry

A good rule going forward is that no new agent ships without an owner, an eval and an end date. Without that rule, the new agent is just next year's rotting item.
