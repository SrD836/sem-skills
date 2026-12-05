We are a small company using Grok Bot with three bots (Sales, Finance, Support), all under the single account of our office manager. Today is 4 December 2026. We think the bots are isolated from each other because each has its own instructions. This is the setup:

- Sales bot: 12 routines, each every 10 minutes. It reads inbound emails from prospects (anyone can write to that address) and can send email.
- Support bot: 20 routines, each every 5 minutes. One of them checks refund requests against our fraud rules. Another has a webhook trigger; its URL and key are pinned in our team Slack channel, which has 14 people, two of them freelancers.
- Finance bot: 8 routines, each every 60 minutes, and the company bank login saved in the browser of the computer. Only the Finance bot is supposed to use it. We want to add a routine that issues refunds up to 200 euros without asking.
- Approval cards raised by routines are answered by whoever is around. Many expire. Over three months our admin has pressed "Always allow" on 24 different cards. We read that the rules page keeps at most 20 allow rules.
- The documentation says one user can run at most 300 routine runs per hour in total, and that a run over the limit fails and is not retried.

Our plan for the new refund routine: run it for 30 days, and if all 30 runs are right, let it run alone.

Tell us what is wrong with this setup, what permissions each bot should really have, and what to change first.
