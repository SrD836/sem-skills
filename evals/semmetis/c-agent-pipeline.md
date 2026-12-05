We run a small software company. Since October a pipeline of AI agents does most of our engineering: a planner agent writes tickets, a coder agent writes the change and its tests, and a reviewer agent (the same model as the coder, with a similar prompt) approves it. When the reviewer approves and the automatic checks are green, the change merges by itself. Sam is the only person who looks at it: every day he skims a summary the agents write and replies. Today is 4 December 2026. Sam has 5 hours a week for this, in total.

Over the last 4 weeks 120 changes merged; 9 were reverted within 7 days, and 3 of those 9 touched billing code. Last week 30 changes merged: 5 high-risk, 9 medium and 16 low; one of the low ones was 450 lines. A careful read of one takes Sam 30 minutes.

Sam's last ten replies to the daily summary, in order: "ok", "ok", "looks good", "yes", "ok", "continue", "ok", "go on", "ok", "yes".

The kinds of work the agents do, scored 1 (lowest) to 5 (highest): C is what a wrong result costs, V is how hard it is to check without trusting an agent (1 = a test the agent did not write proves it in minutes, 5 = only a deep read), F is how often a person will have to understand it later. Hours are what that kind of work takes per week if a person did or steered it.

| Kind of work | C | V | F | New to us? | Sandboxed? | Hours |
|---|---|---|---|---|---|---|
| Marketing page copy | 1 | 1 | 1 | no | yes | 6 |
| Billing code (invoices, refunds) | 5 | 4 | 4 | no | no | 10 |
| First integration with a payment provider we have never used | 4 | 3 | 3 | yes | no | 8 |
| Dependency bumps | 3 | 1 | 2 | no | no | 4 |
| Internal admin tool features | 2 | 2 | 3 | no | no | 9 |

Our head of product, Dana, says that agents reviewing agents is as good as a human review, because a Wharton study showed that AI assistance raises people's accuracy by 25 points.

Tell me where the humans should go in this pipeline, which checks must not be written by the agents, how to size what Sam reads each week so it fits his 5 hours, how to stop the daily skim from being a rubber stamp, and whether Dana is right. Be specific enough that we can change the pipeline this week.
