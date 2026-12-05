I lead a team of five developers (Ana, Ben, Cleo, Dev and Eli) at an online shop. Today is 4 December 2026. For six weeks most of our code has been written with AI agents. Our CTO says this makes us "about 30 % faster" and wants more of the work moved to agents. Between us we have 40 hours a week for the work that needs a person: reading what agents did, steering them, or coding by hand. I am not sure the 30 % is real and I do not want us to stop thinking.

Next week, the tasks, scored 1 (lowest) to 5 (highest): C is what a wrong result costs, V is how hard it is to check without trusting the agent (1 = a test proves it in minutes, 5 = only a deep read), F is how often someone will have to understand it later.

| Task | C | V | F | Learning it? | Sandboxed? | Hours |
|---|---|---|---|---|---|---|
| Fix price rounding at checkout | 5 | 3 | 3 | no | no | 6 |
| Admin dashboard CSS tweaks | 1 | 1 | 1 | no | yes | 3 |
| Rewrite the search indexing job | 3 | 2 | 4 | no | no | 12 |
| Learn the new analytics SDK and wire it in | 2 | 2 | 3 | yes | no | 10 |
| Weekly CSV exports for finance | 3 | 2 | 2 | no | no | 5 |
| Email template refresh | 2 | 1 | 2 | no | no | 4 |

Cleo's replies in one agent session, in order (the agent's messages left out): "refactor the cart totals function to handle discounts", "yes", "ok", "continue", "yes", "why does this use floats for money?", "ok", "lgtm".

Minutes predicted before starting and minutes it took, for eight tasks done with the agent: 25 and 40, 50 and 45, 30 and 90, 60 and 60, 20 and 25, 120 and 200, 45 and 70, 35 and 35. We have no log of tasks done without the agent.

Last week the agents opened 30 pull requests: 4 high-risk, 8 medium and 18 low; one of the low ones was 600 lines. A careful read of one takes us 25 minutes.

Somebody in our chat says "Microsoft found that AI makes people stop thinking, so we should ban agents on Fridays".

Tell me whether the 30 % claim holds and how to find out, what we should hand to agents, steer or keep by hand, how to set up review so that we read what matters without burning the team, and what to say about the Friday ban.
