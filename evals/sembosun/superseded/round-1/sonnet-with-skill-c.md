**Do first: renew the email key before 2026-12-19. That is 15 days away, and a silent expiry would stop your agents.** Ben has to approve and do the renewal, so it is a draft until they do.

The forum claim doesn't hold for your own list. Four of your eight items aren't prompts: the key, the cron jobs, the memory file and the backup. The support-triage prompt is also a counter-example. It is 287 days old, and its model was upgraded 81 days ago with no change to the prompt and no eval re-run. A good prompt can still go stale when what sits around it changes. The failure patterns here are a checklist of questions from the skill, not findings from a study. The dates are yours.

## What the audit found

| Item | Days since touched | Flag |
|---|---|---|
| Support-triage agent | 287 | Model changed, prompt and eval untouched |
| Weekly report job | 177 | Nobody has looked at a run |
| Invoice-reminder agent | 277 | No owner |
| Client memory file | 247 | 120 undated facts |
| Backup job | 125 | No owner, no check that a restore works |
| Eval set | 323 | No owner, never re-run |
| Nine skill files | 297 | Low value, so it goes on the let-rot list |
| Email key | n/a | 15 days to expiry |

Your plan needs 7.5 h a week against 4 h available. That is 187.5 % load, and the backlog would grow without limit. At 80 % you could spend 3.2 h, so about 4.3 h has to go. The 80 % target is a rule of thumb from queueing theory, not a forecast for your calendar.

## Maintain
Each item has an owner, a dose and a floor for a bad week. Owners are my proposals for you to approve.

- **Key (Ben):** renew it, then set calendar alerts 30 and 7 days before every expiry.
- **Backup (third teammate, to be named):** check the last-success time on Fridays and restore one file once. Then restore a file every quarter.
- **Weekly report (Ana):** check last-success on Fridays and open one report. If nobody opens it in 4 weeks, switch it off (a draft for you to approve).
- **Support triage (Ben):** read 5 results each Friday and re-run the eval after any model change.
- **Eval set (Ben):** re-run it now, then every quarter, and add the latest failures as cases.
- **Memory (Ana):** do one cleanup pass now, then date every new fact when it is written.
- **Invoice reminders (Ana):** read last month's sent reminders each month and run 5 test cases.
- **New reply agent (Ben):** drafts only, with a human sending every reply. Read 10 drafts a week.

## Let rot on purpose
- Weekly prompt review (2 h).
- Weekly watching of the cron jobs (1 h).
- Weekly eval re-runs (2 h).
- Weekly memory clean-up (1.5 h).
- Skill files that no agent calls. Delete or archive only after you approve.

Each one is a dated decision with an accepted loss and a revisit date of 2027-03-05. Weekly prompt review and eval re-runs become event-driven or quarterly. Watching the cron jobs becomes a heartbeat: each job records "last success" in one place, and an alert fires when a run is late, not only when it fails.

## The budget
Steady state is about 1.6 h a week, which is 40 % of your 4 h. The one-off startup work is 7.75 h (my estimate). Spread over 6 weeks, the first six weeks come to 2.9 h, which is 72 %.

## So it doesn't depend on memory
- One 30-minute Friday 15:00 check for all three of you.
- Calendar alerts for key expiries.
- Quarterly review on 2027-03-05 and a yearly one on 2027-12-03.
- Deletion rule: an item not done in 90 days is deleted or moved to let-rot, never carried over.

## The new reply agent
Don't launch it until four things are done:
- The memory file is dated.
- The key is renewed.
- It has a named owner.
- 10 eval cases from real customer emails are added.

Without the memory pass it would draft replies from undated client facts. Its 0.5 h a week is already in the budget. If it takes more, something else has to leave.

## Open questions for you
- Who is the third teammate?
- Does anyone read the weekly report?
- Which of the nine skill files are in use?
- Is the 4 h only for upkeep?
- Do the 40 eval cases cover invoice reminders?
- Has the backup ever been restored?
- Which agents use the key that expires?

The sheet passed all 7 `plan_lint.py` checks. It is saved at `<scratchpad>/sheet.md`. I haven't run `sembosun-reviewer` on it. I can run it on a different model from the one that wrote the sheet (me), which is what the skill recommends before you rely on it. Want me to?
