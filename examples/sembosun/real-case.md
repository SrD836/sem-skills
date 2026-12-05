# A real run of sembosun

The request below was sent to Claude Sonnet with the `sembosun` plugin loaded (round 5 of the evals, graded in evals/sembosun/round-5/grades.md by the blind grader). The answer is unedited. It is one run, not a promise of what every run will say.

## Request

I coordinate a volunteer food bank (three other volunteers help), a community garden plot, a monthly newsletter, the club website and two Discord bots for the group. I have 7 hours a week in total for keeping all this running. Right now: food bank rota 3 hours, garden 2, newsletter 1.5, website 1, bots 1. I also want to start a weekly podcast, 2 hours. A thread I saw says "everything decays ten times faster than you think, so check everything weekly". The website SSL certificate expires in 12 days and the garden plot lease renews on 1 March. Give me a maintenance plan.

## Answer

Load: 8.5 of 7 hours = 121 %. To reach 80 %, 2.9 hours must go. With the podcast: 10.5 of 7 = 150 %, and 4.9 hours must go.

## 1. Load
- Now: 3 + 2 + 1.5 + 1 + 1 = 8.5 of 7 hours, which is 121 %. You are already over budget before the podcast.
- With the podcast: 8.5 + 2 = 10.5 of 7 hours, which is 150 %.
- Target: 80 % of 7 is 5.6 hours, so 2.9 hours go now. With the podcast it would be 4.9.
- A queue-wait formula (rho / (1 - rho)) gives 4 times a job's length at 80 %. Above 100 % it has no steady state, because work only piles up. This is an illustration, not a forecast, since a calendar is not a random queue.

## 2. Claims
- "Everything decays ten times faster than you think": **unsupported**. I know of no study that measures this multiple, and the thread gives no source.
- "Check everything weekly": **unsupported** as a universal rule. Checking all five areas weekly would itself use up the 7 hours. Choose the cadence by what breaks in 90 days.
- Supported: things do decay without upkeep, and a small dose is often enough.

## 3. Maintain
Every dose below is my estimate and a hypothesis to test. Your three volunteers aren't named, so I've put you as owner of every row. Name the rota volunteers who should take the reminders.

| Item | What breaks in 90 days | Cadence | Dose | Read in 4 weeks | Owner | Floor |
|---|---|---|---|---|---|---|
| Food bank rota | Shifts uncovered, clients turned away | Mon 18:00 and Thu 18:00 | 2.5 h; ask a volunteer to send reminders | Shifts uncovered at 0 | You | Check next week's cover, 10 min |
| Garden plot | Weeds, missed lease paperwork | Sat 10:00 | 1 h (winter dose) | Plot photo, lease checklist done | You | Lease check only |
| Newsletter | A month missed, readers drift | Last Wed of month, plus a Fri slot | 1 h, shorter format | Issue sent on time | You | 5-line note |
| Website | SSL expires, site shows a warning | Thu 2026-12-17 deadline, then monthly | 0.5 h, plus a one-off renewal this week | Certificate shows more than 60 days left | You | Renew the certificate only |
| Discord bots | Silent failure, token expiry | Fri 17:00 | 0.5 h, a "last success" check | Both bots answered in the last 7 days | You | Check both are online |

Total: 2.5 + 1 + 1 + 0.5 + 0.5 = 5.5 of 7 hours, which is 79 %. The 1.5 hours left over is slack.

## 4. Let rot or abandon
| Item | Loss accepted | Way out | Revisit |
|---|---|---|---|
| Podcast (2 h) | No podcast, no new audience | Defer | 2027-03-07, start only if load is under 80 % |
| Weekly check of everything | Slow problems found late | Replace with the cadences above | 2027-03-07 |
| Garden extras in winter | A tidier plot | Cut to 1 h until spring | 2027-03-07 |
| Newsletter length and bot features | Shorter issues, no new bot features | Shrink | 2027-03-07 |

## 5. Dates (from 2026-12-05)
- SSL certificate: expires 2026-12-17, 12 days left. Renew it this week and turn on auto-renewal if your host offers it.
- Garden lease: renews 2027-03-01, 86 days left. I don't know the notice deadline. Check it, because it may fall earlier.
- Quarterly review: 2027-03-07, 6 days after the lease date.

## 6. Reviews
- **Weekly**, Sunday, first on 2026-12-13, 15 minutes: delete anything you know you won't do.
- **Quarterly**, 2027-03-07: confirm bots, certificate and lease still work, and cross out stale items.
- **Yearly**, 2027-12-05: does the whole setup still fit your life?
- **Deletion rule**: an item not done in 90 days is deleted or moved to let rot, never carried over.

## 7. Pre-mortem: podcast
It's a year from now and the podcast failed. These are the reasons:
1. It had no free slot and took hours from the food bank or newsletter (upkeep).
2. Editing and publishing time was never budgeted, so episodes slipped (upkeep).
3. Early episodes got few listeners and your motivation faded.
4. Nobody else owned it, so one bad week stopped it.

**Decision: skip for now.** Revisit on 2027-03-07. If you want it sooner, it must displace something named, such as the newsletter. It must not squeeze the food bank.

## 8. Limits
I haven't seen your real week, the lease terms or how your bots and certificate are set up. This is not legal advice on the lease. All hour figures are my estimates and the plan promises no outcome. I haven't had the sheet reviewed. Say if you'd like an independent review before you rely on it.
