# What holds up in "Automate Anything with Grok Bot"

The article is by lauren (@poteto), posted on X on 18 November 2026 (card: 3.2 million views, 18,710 likes, 2,670 reposts, 1,317 replies at capture). The text is about 2,216 words. Use this file when the user pastes it or a similar piece. Every verdict names its source in `evidence.md`.

## What the author sells

The article is a guide to a product made by the author's employer. Her GitHub profile lists @xai-org as her company and "Software Engineer @xai-org & @react compiler core team" as her bio (read 4 December 2026), the X card for the embedded bot reads "De x.ai", and the closing section asks the reader to install "Dr Eggbot", a bot she built. Nothing is hidden; the guide is also a product page. Say it plainly and move on.

## Holds up

| Claim | Why it holds |
|---|---|
| Confusing the process with the goal is a common mistake; start from the goal | Sound planning. The platform's routine guide asks for the owning bot, the schedule, the input source, the expected result and the approval boundary before it saves a routine |
| A bot needs the context you apply without noticing: which source wins, what counts as done, when to ask | True of any delegate. Her prompt template includes "when you should ask me for help", the one place the article touches escalation |
| Start with a few real examples, including ones that went wrong, and ask the bot what you forgot | Practical and testable; the platform's advice is similar: do a one-time task, make it reliable, write the method as a skill, then automate |
| Letting a bot see feedback and data (reviews, logs of timestamps) can show why a process fails | The car-repair example is plain arithmetic once four timestamps are logged |
| Unique, consistent IDs let data from several apps be joined | Standard data practice |
| A routine can start on an event or on a schedule; without one the bot works only when asked | Confirmed by the routine triggers documentation (schedules, email, Slack, GitHub, webhooks) |

## No evidence, or goes further than the evidence

| Claim | What is known |
|---|---|
| "Bots really can do anything that you can do on a computer" | The documentation lists steps a bot hands to the person (single sign-on, passkeys, CAPTCHAs, bank card verification) and actions that need an approval card. Platform limits also apply (at least 5 minutes between scheduled runs, 300 runs an hour per user) |
| "Just a year or two ago, automation was limited to those with technical know-how" | No-code automation services existed long before: Zapier says it began in 2011 and IFTTT was founded in 2010. What is new is that an agent improvises, and that is also what makes its behaviour harder to predict |
| "The more data you have available to the bot, the better it can help" | No result is shown. Every connected source is also something an attacker can read or steer (OWASP LLM02, LLM01); collect the minimum |
| A bot can improve itself by reading feedback | No before-and-after is shown. The safe version is a bot that proposes and a human who applies; a bot that rewrites its own rules is a permission change |
| A bot may find a more efficient process than yours | Plausible, untested in the article. Ask for it, then decide as a human |
| "Dr Eggbot will create high quality bots" | The author's own product; no evaluation is shown |

## What the article leaves out

By count on the article's own text, the words approval, permission, security, risk, safe, privacy and password appear 0 times; goal appears 27 times, process 22 and feedback 11. The article never mentions that:

- outside text (an email, a review, a web page) can carry instructions that steer the bot (OWASP LLM01);
- an action such as send, pay or delete cannot be taken back, and an approval controls an action but does not reverse work already done (Grok Bot documentation);
- all of a user's bots share one computer, so a second bot is not a boundary (Grok Bot documentation);
- a bot with private data, outside text and a way to send can be made to leak (Willison, 16 June 2025; EchoLeak, CVE-2025-32711, in Microsoft 365 Copilot, arXiv 2509.10540);
- a log, a kill switch and caps are needed, and an unanswered approval has to count as no.

This is not a criticism of what a how-to chose to cover: the platform's documentation covers these points, and they are the content of the charter. It is a statement of what a reader following only the article would not have been told.

## Order of the reply

1. What holds up, briefly. 2. What has no evidence, with the source. 3. What the author sells. 4. What the article leaves out and what to do about it, which is the charter. No verdict on the author.
