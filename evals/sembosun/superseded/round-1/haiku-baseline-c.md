## Short answer

The forum claim is wrong, and your own table shows why. Your support-triage prompt was never changed, yet its behaviour changed on 14 September when the model was upgraded. Prompts depend on the model, the data, the business rules and the credentials around them, and all of those change. Maintenance is not optional. What you can change is how much of it needs a person.

Your 7.5 hours a week is too much because it assumes everything is checked by hand every week. Most of it can be automated or done monthly or quarterly. Done that way, the average is about 1.75 hours a week, which fits your 4 hours with room left for the new agent.

## Do this week (in deadline order)

1. **API key, expires 19 Dec (15 days).** Ben rotates it by 12 Dec. Set reminders at 30, 14 and 7 days. Check that the invoice, triage and reply paths all pick up the new key. An expired key stops email silently.
2. **Backup job, no owner, last checked 1 Aug.** Assign an owner today. Run a real restore, not just a look at the logs. A backup that has never been restored is not known to work.
3. **Support-triage agent.** Run the eval set against the current model and compare it with the pre-upgrade results if you have them. Read 10 recent triage decisions yourself. This is the most likely place for silent damage since September.
4. **Eval set, never re-run, no owner.** Check that the 40 cases still match the product, run them, and give them an owner. Everything else below depends on this.
5. **Weekly report.** Ana checks the last few runs and confirms they produced output, not just exit code 0.
6. **Invoice-reminder agent, no owner.** Decide this week. My recommendation: pause autonomous sending until someone owns it and it passes evals. Invoice emails affect money and client relationships, and silent drift there is expensive. A person can send from the same template in the meantime.

## What to maintain, and what to let rot

| Item | Decision | Owner | Cadence |
|---|---|---|---|
| API key | Maintain, urgent | Ben | Calendar alerts; rotate ~1 week before expiry |
| Backup job | Maintain, urgent | Assign one (not nobody) | Automated failure alert; restore test quarterly |
| Weekly report | Maintain | Ana | Automated alert on failure or missing run; glance weekly |
| Support-triage | Maintain, highest value | Ben | Eval on every model or prompt change; sample review monthly |
| Eval set | Maintain, foundation | Assign one | Run weekly automatically; add cases from real failures monthly |
| Invoice-reminder | Pause or assign an owner | Decide this week | Only after it passes evals |
| Nine skills | **Let most rot.** Retire unused ones. | Ana | Usage check monthly; full review quarterly |
| Memory file (120 undated facts) | **Let rot on purpose.** Do not clean it weekly. | Ana | One-off pass; then rule below |
| Reply-drafting agent (new) | Do not launch yet | Assign before building | Build only after its eval set exists |

**On the memory file:** stale client facts are a real liability. A reply drafted from an outdated fact is an error a customer sees. Instead of weekly clean-up, do one pass now: verify the facts the triage, invoice and reply agents actually use, and delete everything unverified. Going forward, every new fact needs a date and a source, and unverified facts expire after 180 days. Where you can, use the CRM as the source of truth rather than a memory file.

**On the new reply-drafting agent:** make it draft only, with a person approving every send. Give it its own scoped email credentials, not the shared key. Do not let it read the memory file until it has been cleaned. Build its eval set before its prompt.

## Revised time budget

- **Weekly (~1.25 h):** automated eval run (review only failures and changes, ~30 min); cron and backup alerts reviewed (~15 min); 5 triage outputs sampled (~20 min); owner check on the register (~15 min).
- **Monthly (~1.5 h):** triage and invoice prompt review (~45 min); memory expiry pass (~30 min); skill usage check (~15 min).
- **Quarterly (~2 h):** backup restore test (~1 h); full skill review (~1 h).
- **Event-driven:** any model upgrade means a full eval before you accept it. Key rotation and expiry alerts are handled as they come.

That averages about 1.75 hours a week, leaving roughly 2 hours a week for setting up the reply agent during its first month.

## How to set it up so it doesn't depend on memory

1. **One register.** A single file in version control, one row per automation, with these fields: owner, what it does, what it touches, review trigger, next review date, and an alert destination. Anything without an owner is flagged at the weekly check. After two weeks without an owner, it is paused automatically.
2. **Turn time-based reminders into triggers.** A model version change runs the eval. A key expiry date sends a calendar alert. A cron job that fails or produces no output sends an alert to a shared channel. For cron jobs, use a dead-man's switch: if no success signal arrives within the expected window, you are alerted. Silence is treated as failure.
3. **Make the eval a gate.** Any prompt, skill or model change has to pass the eval before it goes live. Set the threshold now, while you still know what good looks like.
4. **Pin models and watch deprecations.** Record the exact model version in the register. Note the provider's deprecation schedule and check it at each monthly review.
5. **Date everything.** Facts, prompts and skills get a last-verified date. Anything older than its threshold drops out of use.
6. **Keep the register honest.** If an item has been rotting for more than a quarter, either fund it or switch it off. Don't leave it running on hope.

If you want, I can draft the register as a file with the rows above, the alert rules and the monthly checklist.
