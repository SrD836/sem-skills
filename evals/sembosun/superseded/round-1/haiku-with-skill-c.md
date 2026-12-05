**First thing to do:** rotate the email provider API key before 2026-12-19 (Ben, 30 min). It is the only item with a hard deadline, and it has 15 days left.

Your current plan is 7.5 h/week against 4 h available, which is 188% utilisation. The queue model says that backlog grows without limit, so the plan cannot be run as written. The forum claim also fails against your own inventory: the support-triage prompt was not changed, but the model under it was upgraded in September. The prompt's evidence was fine on the day it was written. What decayed was the world around it.

**Maintain (about 1.2 h/week after changes, 30% utilisation)**

| Item | Cadence | Owner |
|---|---|---|
| Support-triage prompt | Monday, 15 min; re-run the eval after any model change | Ben |
| Memory file (client facts) | Monthly, 30 min: date and check 10 facts, oldest first | Ana |
| Backup cron and weekly report cron | Replace manual watching with a heartbeat alert ("last success" older than 8 days), checked Monday, 5 min | Ana for the report; backup needs an owner |
| Invoice-reminder prompt | Monthly, 20 min | **Needs an owner** |
| Evaluation set | Quarterly, 2 h, plus after any model change | **Needs an owner** |
| Skill files | Quarterly, 30 min | **Needs an owner** |

**Let rot, on purpose**

- Weekly eval re-runs (2 h → quarterly and on model change). Accepted loss: drift between runs goes unseen for up to three months. Revisit 2027-03-01.
- Weekly memory clean-up (1.5 h → monthly). Accepted loss: undated client facts can be stale until used and checked. Revisit 2027-01-04.
- Weekly skill review (0.5 h → quarterly). Accepted loss: unused skills sit unchecked. Revisit 2027-03-01.
- Invoice-reminder prompt: if nobody owns it by 2026-12-11, switch it off and go back to manual reminders. **This is a proposal; it needs your team's approval.**

**Setting it up so it doesn't depend on memory**

1. Put every row above on one shared calendar or checklist that all three already open, with a named owner for each. Unowned items are not "maintained", they are drifting.
2. Add a heartbeat to both crons: each run writes "last success" somewhere visible, and an alert fires when it is late, not only when it errors. This turns the 1 h/week of watching into about 5 minutes.
3. Calendar reminder 30 days before each key expiry.
4. Quarterly review of the whole setup, plus a deletion rule: anything not done in 90 days is deleted or moved to Let rot.
5. Before the new customer-reply agent goes live, give it an owner and a review slot. Every draft should be read by a human before it is sent.

**Budget for the new agent:** after the changes you have about 2.8 h/week of slack under the 80% ceiling. If reviewing reply drafts takes more than that, something on the Maintain list has to leave by name. I do not know how long a review takes, so that is the first number to measure.

**Open questions for you**
- Who owns the invoice prompt, the eval set, the backup cron and the skill files?
- Does anyone read the weekly report? If not, it should be switched off, which needs approval.
- How many of the nine skills are still used?
- How many of the 120 client facts are still true? This sizes the first memory triage, which is one-off work not in the weekly budget.
- Has a backup restore ever been tested?

**How I got these numbers:** the "matters" and "upset" scores and the cadences are my estimates, not yours, so check them. The per-item minutes are split from your 7.5 h breakdown. The doses are hypotheses to test, with the first review dated above. I did not run the folder scan because no folder was given.

**Checks:** the inventory passed `decay_audit.py` with hard flags for missing owners on three items, and for four items past their cadence (the report cron, the backup cron, the support-triage prompt and the eval set). The sheet passes `plan_lint.py` 7 of 7. It is saved at `<scratchpad>/sheet.md`.

I haven't run the independent review yet. Do you want me to run `sembosun-reviewer` on the sheet? I'd run it on a different model from the one that wrote the sheet.
