The sheet is at `<scratchpad>/sembosun-sheet-2026-12-04.md`. It was built from your table only, so nothing here is checked against the actual prompts, jobs or logs.

**The forum claim is wrong.** An agent is a prompt plus a model, data, credentials and the jobs that run it. Your support-triage agent shows the problem: its prompt never changed, but its model did on 2026-09-14, and the 40-case eval has not run since January.

**Act this week (hard flags)**
- **Email API key expires 2026-12-19.** Rotate it by 2026-12-12. Ben. This needs your approval.
- **Triage agent is unverified.** Run the 40-case eval now. Ben.
- **Invoice-reminder agent has no owner** and sends customer-facing money messages. Name an owner this week. If none is found, pausing it needs your approval.
- **Backup cron has no owner** and was last checked in August. Name an owner and do one restore test this month.
- **The new customer-email agent** will read client memory and write to customers. Don't launch it until the eval passes and a person approves every reply for the first four weeks.

**Maintain (each with a named owner)**
- Triage agent: re-check on any model change or eval failure, not weekly.
- Eval set: run automatically monthly and on every change; read only the failures.
- Weekly report: 15 minutes a week reading failure alerts (Ana).
- Backup: alert on failure; quarterly restore test.
- Email key: calendar reminders at 30 and 7 days before expiry.
- Client memory: monthly 30-minute prune; date every new fact when it is written (Ana).

**Let rot on purpose**
- The nine skill files: a quarterly pass, deleting any unused for 90 days.
- Report content: check for failed runs only, not the numbers.
- The 120 undated memory facts: verify one only when an agent uses it and it looks wrong, or when it touches a customer.
- The eval set: stays at 40 cases for now.
- Prompt review: replaced by triggers (model change, eval failure, complaint), with a quarterly backstop.

**Budget.** Your 7.5 h/week estimate doesn't fit in 4 h. The steady state I propose is about 1.5 h/week, leaving about 2.5 h for incidents and the new agent. The one-time setup is roughly 6 hours, front-loaded before 2026-12-19. If it doesn't fit, delay the new agent's launch, not the key rotation or the triage eval.

**Setup that doesn't rely on memory**
1. One register (the sheet) where every item has an owner and a next-due date. An item with no owner is paused.
2. Failures, key expiry and eval failures post to the team channel.
3. Prompt reviews are triggered by events, not the calendar.
4. One 15-minute Monday slot to open the register.
5. A human approves every customer email before it is sent.
6. Anything that deletes, pays, rotates a key or switches a job off stays a draft for approval.

**Assumptions I could not check:** whether the invoice agent and the report send anything outside the team, whether the eval harness still runs, and who the third team member is. I proposed owners by role. Ben and Ana are the only names in your table.

**Drafts awaiting your approval:** D1 rotate the key; D2 pause the invoice agent if no owner by 2026-12-11; D3 delete unused skills after listing them; D4 enable auto-send on the email agent only after four clean weeks.

**Not run:** `plan_lint.py` and `sembosun-reviewer`. The sembosun scripts folder is outside this session's allowed directories, so the linter can't run here. I can run the reviewer on a different model from the one that wrote the sheet, if you want that check.
