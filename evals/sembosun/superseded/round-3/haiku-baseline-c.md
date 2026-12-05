## Short answer

The forum claim is wrong. Your own table shows why. The support-triage prompt was never edited, but the model behind it changed on 2026-09-14, so its behaviour has been unverified for about 12 weeks. A prompt is only one dependency. The model, the client data, the API keys, and the cron jobs can all change underneath it.

Your real problem is not 7.5 hours of upkeep. It is that several things fail silently and have no owner. Fix that first and most of the weekly load goes away.

## Do this now (before 2026-12-19)

| Priority | Item | Why | Owner | Effort |
|---|---|---|---|---|
| 1 | Email provider API key | Expires in **15 days**. Rotate it now and check that nothing else depends on the old key. | Ben | 30 min |
| 2 | Backup job | Last checked 125 days ago and has no owner. Run a **restore test**, not just a look at the logs. A backup you have never restored is not known to work. | Assign someone today | 1 h |
| 3 | Weekly report job | Last checked 177 days ago. Run it, read the output, and fix it if needed. | Ana | 30 min |
| 4 | Eval set (40 cases) | Run it once against the current models to get a baseline. Everything else depends on this. | Assign someone | 1 h |
| 5 | Support-triage agent | Re-run the evals, then update the prompt for the new model if the results are poor. | Ben | 2 h |
| 6 | Invoice-reminder agent | Unowned, 277 days since its last edit, and it contacts clients about money. Give it an owner. Until it is checked, have it draft reminders for a human to approve instead of sending them directly. | Assign someone | 1 h |
| 7 | Memory file | Date the facts that the invoice and triage agents use. Delete or re-verify anything you cannot date. | Ana | 1–2 h, one time |

Items 1–3 are the ones that can fail quietly. Do them this week.

Roughly 8 hours of one-time work is needed. Spread it over two weeks, and this fits your 4-hour weekly budget.

## Maintain: revised schedule

Your proposed 7.5 h/week becomes about 1.3 h/week on average. The rest is slack for setup and the new agent.

| Task | Now | Proposed |
|---|---|---|
| Cron watching | 1 h/wk | **0 manual.** Failure alerts and a missed-run alert. 10 min/wk to read a summary. |
| Eval re-runs | 2 h/wk | **Automated weekly** and on any prompt or model change. Humans look only at failures: ~20 min/wk. |
| Output spot-check (new) | none | 10 random outputs from the invoice and triage agents: 30 min/wk. This is the only check that catches drift the evals miss. |
| Prompt review | 2 h/wk | 30 min/month, plus whenever a model changes or an eval regresses. |
| Memory clean-up | 1.5 h/wk | 30 min/month. Facts expire unless re-verified. |
| Keys | 0.5 h/wk | 0 weekly. Automated alert 30 days before each expiry. 5 min/month to confirm. |
| Skill review | 0.5 h/wk | Quarterly, 30 min. Fix a skill when it fails, not before. |

## Let rot on purpose

Some decay is cheap to accept. The mistake is letting decay go unseen. So let these rot, with a rule for each:

- **Skill files that nothing calls.** Archive any skill not used in 90 days. Fix a skill only when it fails.
- **The 40-case eval set.** Do not expand it in bulk. Add a case each time a real failure happens.
- **Undated memory facts that nothing reads.** Delete them rather than review them.
- **Prompt polishing with no failing case behind it.** Change a prompt only when evals or the spot-check show a problem.
- **Manual watching of anything with alerts.** Let the alerts do it.

## Hold the new reply-drafting agent

Do not launch it yet. It needs the same infrastructure as the others, and at the moment the team has no weekly capacity for it. Launch it when all of these are true:

1. It has an owner, and the owner is not already overloaded.
2. It has its own eval set (real customer emails, with expected qualities), run automatically.
3. It only drafts. A human sends. Customer email is outbound and hard to reverse.
4. Its data handling is checked, because customer emails contain personal data.

Realistically that means January, after the setup above.

## Setup so it does not depend on memory

1. **One register.** A single file or table with each agent, job, and key: what it does, its owner, a named backup owner, a last-verified date, and a runbook link. "Nobody" is not an allowed value.
2. **Automated alerts.** Every scheduled job pings a health check on success. An alert fires if the ping is missing. Keys get an automatic reminder 30 days before expiry.
3. **Pinned models.** Pin each agent to an explicit model version. A model upgrade then becomes a deliberate change that runs the evals, instead of something that happens silently.
4. **Evals in the pipeline.** The evals run on a schedule and before any prompt or model change is merged.
5. **A runbook per agent.** Half a page: what it does, what a failure looks like, and what to do about it.
6. **A standing 30-minute ops slot,** once a week, with a rotating lead. The register is the agenda. Anything overdue in the register gets a date or an owner.
7. **A register check.** A scheduled job posts overdue items to the team channel. That way the register itself does not rot.

## Caveats

- I have only seen your table. I have not looked at the jobs, prompts, or eval set. The time estimates are my judgement, so check them against your first two weeks.
- Owner assignments are yours to make. I have not assumed who does what beyond the names already in the table.
- If you want, I can draft the register file and the runbook template. I can also write the weekly ops checklist as a page for the team to share.
