## Verdict: do not ship either change

Both changes make the product say things that aren't true, and the test can't detect a real effect at your traffic anyway.

**1. The 20-second "Analyzing 14 airline databases" screen.** The check takes under a second. Showing a fake progress bar tells users the tool did work it didn't do. The labor illusion effect depends on people seeing real effort. Fake effort is a false claim about your process, and it's the kind of thing a user, journalist, or regulator can check. Your results will also be judged on accuracy, so a discovered fake delay costs trust on the claims that matter most. Under EU consumer rules (I'm not a lawyer, so get counsel to confirm), a false process claim like this is a likely misleading practice.

**2. "You are losing up to 600 euros."** The 600 euro figure applies to about 1 in 5 cases. For the other 4 in 5, the message says they're losing money they aren't losing. "Up to" describes a maximum, but "you are losing" is a present-tense statement about the user's own situation, and it's false for most people. Loss framing works best when the loss is real. Here it would push people into claims based on a misleading amount.

The 72% vs 22% figure comes from a study I haven't verified, and it measures a different thing (choices in a framed scenario), not a conversion rate on a claims site. I'd leave it out of any internal argument.

## What the numbers show

I couldn't run the skill's `lift_calc.py` (reading `C:\Users\user\.claude` was denied), so these are my hand calculations (two-sided α = 0.05, 80% power):

- Funnel: 3,000 visitors × 2% = **~60 completions/month** → 30% start a claim = **~18 claims/month**.
- A 2-week test gives **~1,500 visitors, ~30 completions, ~9 claims in total**, about 15 completions and 4–5 claims per arm.
- Detecting completion going from 2.0% to 2.6% (a 30% relative lift) needs **~9,800 visitors per arm**, roughly 13 months at your traffic.
- Detecting claim-start going from 30% to 40% needs **~360 completers per arm**, about 12 months of completions.

A 2-week test can't tell you whether the change works, whichever way it comes out. A "winner" would be noise.

## Honest versions you could test

Only use copy that is true for each user, and state the real range:

- Results: "Your flight may qualify for up to €600, depending on distance and delay. Typical amount: €250. Check your amount." Show €600 only when the flight meets the €600 criteria.
- Progress: remove the fake screen. If a loading state is needed, show the real steps (for example "Checking flight distance and delay"), and only if they actually happen.
- Urgency: only if there's a real deadline. Name the date and the rule it comes from.

## Test design for the honest versions

- **Primary metric:** claim-start rate per completer. Completions are secondary, since clicks are cheap and easy to inflate.
- **Guardrails:** refund or cancellation requests, support tickets containing "misleading" or "why did it say," and chargebacks. Track them per arm.
- **Duration:** minimum 8 weeks, fixed before launch. Review date: two months after launch.
- **Stop rule:** stop immediately if the guardrail rate in the new arm is more than 1.5× the control's or any consumer complaint cites a misleading amount. Otherwise, call a winner only if the claim-start lift is ≥10% relative with a 95% CI that excludes zero. If the test doesn't reach that by the review date, keep the old page and don't claim a result.
- **Randomization:** per visitor, with a fixed split, and the same results logic in both arms so the only difference is the copy.

## Open questions

1. Is the 1-in-5 figure from your own case data? If so, how was it counted, and what's the distribution for the 250 and 0 outcomes?
2. Does the "up to 600" wording match what your own eligibility rules produce for each user?
3. Has a lawyer reviewed the current copy for EU consumer-law compliance?
4. Did I read the source post correctly? I'm working from your summary and haven't checked the quotes.

I did not publish, post, or send anything. The skill's reviewer agent and plan-audit script weren't run, since the skill files were blocked. If you grant read access to the skill folder, I can rerun the checks with the script and reviewer.
