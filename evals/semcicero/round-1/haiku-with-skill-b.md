## Verdict: do not ship either change as planned

**Progress screen: no.** Your check takes under a second. A 20-second "Analyzing 14 airline databases..." screen tells users that work is happening that isn't. The labor illusion study (Buell and Norton, 2011) found that people valued waiting when they could see real work. A fake loading screen is not that. Drop it.

**"You are losing up to 600 euros": no.** Your own numbers say most people will not be owed 600 euros. About 1 in 5 cases reach that amount, and the rest get 250 or nothing. Telling everyone they are "losing" 600 is false for about 4 in 5 visitors. It also contradicts the lower amounts the results page will show. Flag this to whoever handles your legal and consumer-claims wording. Misleading-claims rules decide this, not me.

The loss-framing study also doesn't support the post's claim. Tversky and Kahneman (1981) showed that students chose differently between two wordings of the same outcome: "200 will be saved" (72%) versus "400 will die" (22%). It was a lab study of 600 expected deaths, not money, and it doesn't show that a loss label raises conversions on a website.

## What the evidence supports and what it doesn't

- **Labor illusion:** People prefer waiting when they can see real effort. This needs real work shown, not invented work.
- **Loss framing:** Same facts, different wording, different choices in one lab setting. It has no measured effect on claim starts, and the replication effects are smaller than the original.
- **Source:** The post is from Tuan Le, promoting a cult-fan agency. The "4 billion organic views" claim is the agency's own figure with no outside measurement. I can't verify from here what else Tuan Le sells, so check that before treating the post as neutral advice.
- **Not measured by any of these studies:** fans, loyalty, retention or revenue.

## The pieces

**Piece 1: progress screen.** Remove it. If your check has real steps that take time (for example, a fare lookup or a live schedule pull), show those real steps. Otherwise show the result immediately.

**Piece 2: results headline.** Replace it with a true version. Three options:

- **Win:** "Your flight may qualify for up to €600. About 1 in 5 checks reach that amount; many qualify for €250."
- **Risk:** Only if it is documented for their case: "Claims have a deadline. Check how long you have for this flight." Use this only if the deadline is real and sourced for the flight's country.
- **Lesson:** "How we check your flight: distance, delay length and the airline's reason for the delay."

Test the wording for understanding with five real users, not for conversion.

## Ethics gate

| Piece | True | Useful to them | Works if explained | Free to leave | Can decide | Fix |
|---|---|---|---|---|---|---|
| Fake 20-second analysis screen | no | no | no | yes | no | Show the instant result, or show only real steps |
| "You are losing up to 600 euros" | no | no | no | yes | no | Use the win version above with the real split (1 in 5 at 600, others at 250 or nothing) |

## What your size can measure

Your numbers: 3,000 visitors a month, 2% complete the check (about 60 a month), 30% of those start a claim (about 18 a month).

Over a 2-week test you would get about 1,500 visitors, 30 completions and 9 claim starts. That is about 15 completions and 4 or 5 claim starts per version. Any difference you see would be noise.

Visitors needed per version (my estimates, 5% significance, 80% power):

| Change to detect | Visitors per version | Time at 3,000/month, both versions |
|---|---|---|
| Completion 2% to 3% (+50% relative) | about 3,800 | about 2.5 months |
| Completion 2% to 2.5% (+25%) | about 13,800 | about 9 months |
| Claim start 30% to 35% | about 1,400 completions per version (about 70,000 visitors) | about 46 months |

So a 2-week A/B test can't tell you whether this change helps. Only a large change in completion rate could show up in your traffic.

## The test I'd run instead

- **Ship only the true copy**, on its merits, as a more accurate page. Don't call it a tested win.
- **Guardrail, not a verdict:** run the true copy against the current page for 6 to 8 weeks, 50/50.
- **Metrics:** completion rate (the main guardrail), claim start rate (tracked, not decided on), and refund or complaint messages that mention the amount.
- **Stop rule:** revert if completion falls by more than a third (below about 1.3%) over the full 6 to 8 weeks, or if complaints about misleading amounts appear. Check on day 14 and day 42, but decide at the end. Weekly noise is large at about 14 completions a week.

## Open questions

- What does your check actually do, and how long does it take? That decides whether any real progress screen is honest.
- What are the real split figures (how many cases get €600, €400 and €250, and how many get nothing)? "About 1 in 5" needs your data behind it before it goes on the page.
- Do you have a claim deadline you can state for each flight's country?
