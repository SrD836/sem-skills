## Short answer

Your team is right that this is rotting, but the forum claim is wrong. A prompt with no maintenance still goes stale because the model underneath changes (your support-triage agent already proved this), client facts drift, keys expire, and cron jobs fail without telling anyone. Your 7.5 hours a week is too much, but most of it can be replaced by automation. Target about 2 hours a week in steady state, and keep the rest for the new drafting agent.

## This week, in order

1. **Backup job (owner: unassigned).** Nobody has looked at a run since 1 August. Check that it ran last night, then do one real restore to a scratch location. A backup you have never restored is a hope, not a backup.
2. **Email API key (Ben).** It expires 19 December, 15 days from now. Rotate it by 12 December so you have a buffer, and store the new key where the agents read it, not only in one person's notes.
3. **Support-triage agent (Ben).** The model changed on 14 September and the prompt has not been checked since. Run the 40-case eval set against the current model before anything else. Expect some failures to show up here.
4. **Invoice-reminder agent (unassigned).** Give it an owner. Check the last few months of reminders it sent, since mistakes here cost money and annoy customers.
5. **Weekly report (Ana).** Read the last two outputs. Do not spend time on it beyond that.

## Maintain (keep)

| Item | What "maintained" means | Owner |
|---|---|---|
| API key | Expiry date in a shared registry, alert 30 days before, rotate in a secret store | Ben |
| Backup job | Automated restore test monthly, alert on failure or on no run | Third person |
| Support-triage prompt | Re-run eval on any prompt or model change, plus a monthly check | Ben |
| Invoice-reminder prompt | Same as support-triage, plus a monthly read of sent reminders | Third person |
| Eval set | This is the instrument that makes everything else cheap. Fix it, add about 10 cases from real failures, and run it automatically | Third person |
| Weekly report | Failure alert on the job, not a manual look | Ana |

## Let rot on purpose (and say so)

"Let it rot" should mean retire it or make stale data harmless, not ignore it.

- **Nine skill files:** list which ones any agent actually calls. Delete the unused ones. Review the rest once a quarter, not weekly.
- **Client memory (120 undated facts):** stop cleaning it by hand. Facts older than about 180 days without re-verification should expire, meaning the agents stop using them until someone confirms them. Do not spend 1.5 hours a week refreshing them.
- **Weekly eval re-runs:** replace with event-triggered runs (prompt or model change) plus one monthly run. Weekly runs of an unchanged prompt tell you nothing new.
- **Manual watching of cron jobs:** replace with alerts. Silence should be the alarm.

## Revised time budget

| Cadence | Task | Time |
|---|---|---|
| Weekly (rotating person) | Check the status dashboard: job heartbeats, last eval pass rate, key expiry, stale-facts count | 20 min |
| Weekly | Review only the eval failures and stale-facts list | 20 min |
| Monthly | Review the two prompts against eval results | 1 h |
| Monthly | Backup restore test (mostly automated) | 15 min |
| Monthly | Memory expiry sweep | 30 min |
| Quarterly | Skill inventory | 15 min |

That comes to about 1.5 hours a week plus about 0.5 hours averaged from the monthly tasks, so roughly 2 hours. Your original 7.5 hours was mostly manual watching and weekly re-runs that automation can do instead.

## Setting it up so it doesn't depend on memory

- **One registry file** (a shared sheet or a markdown file in the repo) with one row per asset: owner, review cadence, last reviewed date, expiry date, and "what breaks if this rots." The registry is the source of truth, not anyone's head.
- **Dead-man's-switch alerts.** Each cron job and the backup pings a heartbeat URL on success. If the ping does not arrive, you get an alert. This catches both failures and jobs that silently stop running.
- **Eval as a gate.** Store prompts in git. A change to a prompt file or a model ID triggers an eval run. Pin the model version explicitly, so an upgrade is a deliberate change with an eval run, not an automatic surprise.
- **Expiry dates in the registry** with a scheduled check that flags anything due within 30 days.
- **Memory facts get metadata:** `source`, `last_verified`, and `expires`. The agents ignore expired facts. This makes the stale-facts list something a script produces.
- **Rotating owners.** Each person owns the items in the table above, and one person per week checks the dashboard. "Nobody" should not appear in the owner column.

## The new customer-reply drafting agent

This is the riskiest addition. Before it goes live:

- **Drafts only.** A person reviews and sends every reply. Do not let it send automatically.
- **Shadow mode first.** Run it for about two weeks alongside human replies, and track how often people edit the drafts and why.
- **Do not connect it to the client memory until the facts have dates and sources.** Otherwise it will confidently send stale client details. Expired facts should be unavailable to it.
- **Add its own eval cases** from real customer emails, including requests it must refuse or escalate, such as refunds or legal questions.
- **Give it a named owner and a kill switch** (for example, a setting that turns off drafting and sends emails to the normal queue).
- **Minimise customer data** in prompts and logs, and check your retention obligations.

## Assumptions

I have not seen the prompts, the cron setup, or the registry, so the owner assignments and time estimates are a starting point. Adjust them once you see what the jobs actually do. If you tell me where the prompts and memory live (a repo, a folder, or a tool), I can draft the registry file and the expiry-check script.
