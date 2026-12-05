I am a solo developer. I run a small invoicing app with about 300 paying customers and I now do most of my coding with an AI agent. Today is 4 December 2026. I have 20 hours a week in total for the work that needs me: reading what the agent did, steering it, or writing code myself. I suspect I am just accepting whatever it outputs.

These are the seven tasks for next week. I scored each from 1 (lowest) to 5 (highest): C is what a wrong result costs, V is how hard it is for me to check without trusting the agent (1 = a test proves it in minutes, 5 = only a deep read), F is how often I will have to understand it later.

| Task | C | V | F | Learning it? | Sandboxed? | Hours |
|---|---|---|---|---|---|---|
| Footer copyright and links | 1 | 1 | 1 | no | yes | 1 |
| Stripe webhook retries for failed payments | 5 | 4 | 4 | no | no | 8 |
| Migrate the nightly invoice job to a queue library I have never used | 3 | 3 | 4 | yes | no | 6 |
| Rewrite the PDF invoice template | 3 | 2 | 2 | no | no | 5 |
| Add a column to the invoices table in production | 4 | 2 | 3 | no | no | 3 |
| Refactor authentication and session code | 4 | 3 | 5 | no | no | 9 |
| Unit tests for the date utilities | 2 | 1 | 2 | no | yes | 2 |

My replies in the last long session, in order (the agent's messages left out): "add retry logic for the failed payment webhook", "yes", "continue", "ok", "yes continue", "looks good", "go on", "ok", "wait, why did you change the idempotency key?", "yes", "do it", "lgtm", "merge it".

For the last six tasks I did with the agent I wrote down minutes predicted before starting and minutes it took: 30 and 45, 60 and 55, 20 and 40, 90 and 150, 15 and 15, 45 and 70.

Last week the agent opened 14 pull requests: 2 high-risk, 4 medium and 8 low; one of the low ones was 520 lines. A careful read of one takes me 20 minutes.

A friend told me that an MIT study proved ChatGPT damages your brain, so I should stop using agents completely. I would rather not stop; the work is faster with them.

Tell me what to hand to the agent, what to steer step by step and what to keep for my own hands, whether I am surrendering my judgement, and whether my friend is right. Give me something I can follow next week.
