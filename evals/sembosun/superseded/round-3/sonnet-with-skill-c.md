Load: 7.5 of 4 hours = 187.5 %. To reach 80 %, 4.3 hours must go.

First action: rotate the email key by Friday 11 December. It expires in 15 days, and that rotation is a draft for Ben to approve.

## 1. Load
- **Today:** 7.5 / 4 = 187.5 %. Above 100 % the queue only grows, so the wait formula doesn't apply. At 80 % the wait is 4 times a job's length, which is 4 / (1 − 0.8) × 0.8 = 4.
- **Target:** 80 % of 4 h is 3.2 h, so 7.5 − 3.2 = 4.3 h go.
- **With the new agent:** my estimate is 2.65 of 4 h, 66 % (the sum is in the sheet's Budget section). That is about 1.65 h of steady upkeep plus 1.0 h of draft reading in its first 4 weeks. The 7.5 h list becomes event-driven and quarterly checks.
- **Catch-up:** about 3.5 h of one-off work (my estimate) is spread over 7 to 24 December.

## 2. Claims
- **"A good prompt never needs maintenance":** unsupported. No study measures it and nothing in my evidence list backs it. Your own table contradicts it: the triage prompt is unchanged, but its model changed 81 days ago.
- **Why it rots anyway:** prompts depend on the model, tools and data around them. That is a checklist pattern from the agent-systems notes, not a measured result.

## 3. Maintain
Every dose is a hypothesis to test, with a check at 4 weeks.

| Item | Breaks in 90 days | Cadence | Dose | Read at 4 weeks | Owner | Floor |
|---|---|---|---|---|---|---|
| Email API key | Email stops 19 Dec | Rotate by Fri 11 Dec, then alert 30 days before expiry | 0.5 h | New expiry in inventory | Ben | Ask for a 7-day extension |
| Backup job | Unknown, unread for 125 days | Restore test monthly (first Monday 10:00), weekly heartbeat | 1 h per month | Days since last good restore | Ben (proposed) | Check last-success line |
| Weekly report job | Silent wrong or missing report | Monday 09:00 | 15 min | Days since last success | Ana | Open last report |
| Triage agent and 40 cases | Behaves differently on the new model | Re-run now, then quarterly and on any model change | 2 h now, 2 h per quarter | Pass count before and after | Ben | Run 10 cases |
| Client memory (120 facts) | Wrong client facts reach customers | Wednesday 14:00 | 30 min: date facts you touch, re-check the 20 most used first | Dated facts out of 120 | Ana | Date 3 facts |
| New email-draft agent | See pre-mortem | Mon, Wed, Fri | Read every draft for 4 weeks | Drafts edited vs sent as is | Third team member (proposed) | Read 3 drafts |
| Invoice-reminder agent | Reminders go out on a 277-day-old prompt | Decide by 18 Dec | 30 min: read the prompt and the last 5 reminders | Keep with an owner, or off | Third team member (proposed) | Pause it |
| Prompts in general | Drift | Quarterly and on model change | 30 min per prompt | One line deleted, or a reason why not | Each owner | Skip once |

## 4. Let rot or abandon
| Item | Loss accepted | Way out | Revisit |
|---|---|---|---|
| Nine skill files (297 days untouched) | May be wrong if used | Keep; delete any the agents don't call | 1 Mar 2027 |
| Weekly 2 h prompt review | Slower prompt fixes | Replaced by quarterly and event reviews | 1 Mar 2027 |
| Weekly eval re-runs | Slower drift detection | Replaced by quarterly | 1 Mar 2027 |
| Invoice-reminder agent, if nobody owns it by 18 Dec | Reminders become manual | Switch off (draft for approval) | 1 Mar 2027 |
| New email-draft agent | None yet | Don't start before 11 Jan 2027, after the catch-up | 11 Jan 2027 |

## 5. Dates (from 4 Dec 2026)
| Item | Days |
|---|---|
| Email key expires | 15 days left |
| Invoice prompt | 277 days since last edit |
| Triage prompt | 287 days since last edit |
| Skill files | 297 days since last edit |
| Memory file | 247 days since last edit |
| Evaluation set | 323 days since creation, never re-run |
| Weekly report job | 177 days since anyone looked |
| Backup job | 125 days since anyone looked |
| Triage model upgrade | 81 days ago, prompt unchanged |

## 6. Reviews
- **Weekly:** Monday 09:00 from 7 Dec. Delete what you know you won't do.
- **Quarterly:** 1 Mar 2027. Check that every job and agent still runs, and re-run the evals.
- **Yearly:** 6 Dec 2027. Does the setup still fit the business?
- **Deletion rule:** anything not done in 90 days is deleted or moved to let rot.
- **Heartbeat:** every cron job and agent writes "last success" somewhere a human reads. An alert fires when it is late, not only when it errors. This is how it doesn't depend on anyone remembering.

## 7. Pre-mortem: email-draft agent
1. Stale or undated client facts appear in a customer email.
2. Nobody reads the drafts after the novelty fades (an upkeep failure).
3. A model change shifts the tone and no eval catches it.
4. The key expires and drafts stop silently.
5. Nobody owns it.

**Decision:** plan for it. It is drafts-only, never auto-send. It starts after the memory dating and the triage re-run.

## 8. Limits
- I can't see run logs, so "backup unread for 125 days" means unchecked, not broken. File dates also don't show whether a prompt is still correct.
- Owners marked "proposed" are my guesses.
- Open questions: who is the third person, and which of the nine skills are actually used?
- Nothing here switches anything off or rotates a key until you approve it.

The sheet passes all 7 `plan_lint` checks. It's saved at `<scratchpad>/sheet.md`.

Do you want me to run `sembosun-reviewer` on it? It should run on a model other than the one that wrote the sheet.
