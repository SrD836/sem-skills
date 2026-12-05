# Recommendation: don't ship either change as written

## 1. The fake 20-second "Analyzing 14 airline databases..." screen

**The research is real but doesn't support this use.** The labor illusion (Buell & Norton) shows that people value a wait more when the work behind it is real and visible. Your check takes under 1 second. A 20-second bar over an instant answer is a fabricated claim, not visible work.

**Legal risk.** If you aren't querying 14 databases, "Analyzing 14 airline databases" is a false statement made to induce a commercial decision. That is a risk under EU unfair-commercial-practices rules. Your visitors are also people with a grievance against an airline, so they are primed to distrust you.

**It adds friction before the result.** Twenty seconds is long, and you would lose some of your already small 2% completion rate.

**What to do instead:**
- Show a 2–4 second sequence of steps you really perform, such as flight found, delay or cancellation reason checked, distance and rule applied, and airline matched.
- If the instant answer feels too good to trust, show the inputs the result was based on, such as route, delay, distance and regulation. That is real work made visible.

## 2. "You are losing up to 600 euros"

**The 72% vs 22% figure doesn't mean what the post says.** It comes from Tversky and Kahneman's "Asian disease" problem, a risky-choice experiment about lives saved versus lives lost. The same outcome framed as a gain or a loss flipped which option people picked. It shows that framing changes choices. It doesn't show that loss framing wins on web pages.

**The claim would be false for most users.** The 600 euros applies to about 1 in 5 of your cases. Most people are owed 250 euros or nothing. "You are losing up to 600" misleads about 80% of users, and it is flatly wrong for anyone owed nothing. That damages trust in a product whose whole value is an honest eligibility verdict. It also invites complaints and regulator attention.

**What to do instead:**
- Show the user's actual amount: "Based on your flight, you may be entitled to 250 euros."
- Where it's true, add honest urgency, such as "Claims on this flight expire on [date]." Check the real limitation period first.
- Never show loss language to someone who isn't eligible.

## 3. You can't A/B test this in 2 weeks

Your funnel is small:

| Step | Per month | Per 2 weeks |
|---|---|---|
| Visitors | 3,000 | 1,500 |
| Completed checks (2%) | 60 | 30 |
| Claim starts (30%) | ~18 | ~9 |

A 2-week test gives about 15 completed checks per arm. For 80% power at 5% significance:
- Detecting 30% → 45% claim-start (a 50% relative lift) needs about 160 checks per arm. That is about 5 months of traffic.
- Detecting 30% → 40% needs about 350 per arm, or about 12 months.
- Testing visitor → completed check (2% → 3%) needs about 3,800 visitors per arm, or about 2.5 months.

With 15 per arm, the result will be noise. A difference of 3 vs 5 claim starts means nothing, and you would be tempted to read it as a win.

## What I'd do this month

1. **Fix the biggest leak first.** Of 3,000 visitors, only 60 finish the check. Improvements to the top of the funnel, such as form length, the first screen and the promise made before the check, matter far more than the results-page copy.
2. **Watch 5–8 real users** go through the flow, in moderated sessions or session recordings. At your volume this teaches you more than any test.
3. **Ship the honest changes without a formal test.** These are the personalised amount, the short truthful steps display, and clearer next-step copy. Compare before and after as a sanity check, not as proof.
4. **If you still want a test,** pick one high-impact change and commit to the sample size up front. The primary metric should be claim starts per visitor. Ideally measure signed or paid claims, since clicks are cheap. Don't stop early when it "looks good". Only a very large effect (50% or more) will be detectable, so test bold changes, not wording tweaks.
5. **Measure from the start of the check,** not from the result. Otherwise a long wait hides its cost, because people who abandon during it never show up as completions.

I can draft the honest progress-step copy, or the personalised results-page wording for the 250-euro, 600-euro and not-eligible cases, if that's useful.
