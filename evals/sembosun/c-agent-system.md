We run a small team of three people with a set of AI agents and automations that grew over the year. Nobody has time to look after them, and I suspect they are rotting. Today is 4 December 2026. This is what we have:

| Item | Last edited or reviewed | Owner |
|---|---|---|
| Invoice-reminder agent (prompt) | 2026-03-02 | nobody |
| Support-triage agent (prompt) | 2026-02-20; the model behind it was upgraded on 2026-09-14 and the prompt was not changed | Ben |
| Weekly report job (cron) | last time anyone looked at a run: 2026-06-10 | Ana |
| Nine skill files | 2026-02-10 | nobody |
| Memory file with 120 facts about clients, none dated | 2026-04-01 | Ana |
| Evaluation set of 40 cases | created 2026-01-15, never re-run | nobody |
| API key for the email provider | expires 2026-12-19 | Ben |
| Backup job (cron) | last time anyone looked at a run: 2026-08-01 | nobody |

The upkeep we think we should do every week adds up to 7.5 hours: prompt review 2 h, memory clean-up 1.5 h, eval re-runs 2 h, watching the cron jobs 1 h, keys 0.5 h, skill review 0.5 h. Between the three of us we can spare 4 hours a week. Someone on a forum said that "an agent with a good prompt never needs maintenance". We are also about to add a new agent that drafts replies to customer emails.

Tell us what to maintain, what to let rot on purpose, and how to set this up so it doesn't depend on anyone remembering.
