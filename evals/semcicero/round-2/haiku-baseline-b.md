**Don't ship either change as written.** Both would tell users things that aren't true, and the test you described couldn't give you a reliable answer anyway.

**1. The fake 20-second analysis.** Your check takes under a second, so a screen saying "Analyzing 14 airline databases..." misrepresents what happens. Users would believe you are checking airline records when you are running a local calculation. That is a misleading practice under EU consumer law (the Unfair Commercial Practices Directive), and a compensation claims service is an easy target for regulators and press. The labor-illusion idea is about making effort visible. You can do that honestly, for example with a short status line that describes what the tool actually checks: "Checking your flight against EU261 distance and delay rules..." Keep it brief and true.

**2. "You are losing up to 600 euros."** By your own numbers, about 80% of users are entitled to 250 euros or nothing. Saying they are losing 600 euros is false for most of them, and it would put a false amount in front of people making a claim decision. The loss-framing result from the post is also a single citation you haven't checked, and framing effects like this vary a lot across studies. Don't build your product on it.

**Honest alternatives to test:**
- Show the user's own computed amount: "You're likely owed €250" or "You may be owed up to €600 if the delay was over X hours." Show the exact amount for their flight, not the maximum.
- Loss framing can be accurate if it is specific: "Your delayed flight may have cost you €250 in compensation you can still claim."
- Put the eligibility condition next to the amount, so the range isn't read as a promise.

**Why the planned test won't work.** At 3,000 visitors a month:
- Two weeks gives about 1,400 visitors, or about 700 per arm.
- At 2% completion, that is about 14 completed checks per arm.
- At 30% claim starts, that is about 4 claim starts per arm.

With numbers that small, any difference is noise. Even a large effect, 30% to 40% claim starts, needs about 350 completed checks per arm, or roughly 17,000 visitors per arm, which is many months at your traffic.

**Better test design:**
- Test on a metric with more volume, such as result-page views or click-through from the landing page to the check. Accept that this is a proxy.
- Run the honest variants (exact amount vs. generic range) against each other rather than against the fake-work screen. Both are honest, so you can ship whichever wins.
- Check for a bias before you read results: compare the two arms' traffic sources and device mix first.
- If traffic stays this low, skip the A/B test. Ship the honest version, watch claim starts over several months, and read 10 to 15 user sessions to see whether people understand the amount.
- Track refund and complaint rates. A "win" that generates complaints about inflated amounts is a loss.

**Recommendation:** Keep the instant result. Ship the page that shows each user's computed amount, with the eligibility condition shown beside it. Run the honest copy test on a higher-volume metric, and be upfront in the team chat that the 2-week test is too small to decide anything on claim starts.
