**Don't ship this as written.** Two of the three changes would show customers things that aren't true, and the test as designed can't tell you anything in two weeks.

**1. The fake 20-second analysis.** Your check takes under a second, so a screen saying "Analyzing 14 airline databases..." misrepresents what your product does. The labor-illusion research is about effort that actually happens. Making up work to look thorough is a different thing, and it's the kind of claim that gets noticed. A delay also adds drop-off, so it may lose you visitors even if it converts.

**2. "You are losing up to 600 euros."** Most of your users get 250 or nothing. For them, "you are losing" is false, and for the people owed nothing it tells them they're missing money they aren't owed. Those people will start claims that fail, which means refund requests, complaints, bad reviews, and possibly chargebacks. Misleading urgency claims like this are a real legal risk under EU consumer protection rules (the Unfair Commercial Practices Directive), so check with a lawyer before using loss framing at all.

**3. The "72% vs 22%" figure.** I can't verify it from the post. Loss-framing effects come from lab choice studies and don't transfer reliably to a high-stakes claim decision. Don't build on that number.

**The test can't produce a usable answer.** Your numbers:
- 2 weeks ≈ 1,400 visitors → about 28 completed checks → about 8 claim starts total, or about 4 per variant.
- Detecting a completion-rate change from 2.0% to 2.5% at 80% power needs roughly 14,000 visitors per variant, about 9 months of traffic.

Any result from 2 weeks would be noise. Whatever you pick, you'd be guessing.

**What I'd run instead:**
- **Keep the instant result.** Speed is an advantage. Don't add a fake wait.
- **Test honest framings of the real result.** Since your check is instant, you can show each user their actual amount for their flight, which beats any generic headline:
  - Control: current copy.
  - Variant A (specific, true): "Your flight may qualify for €250" (or the exact amount the check computed), with a note that some flights qualify for up to €600.
  - Variant B (true loss framing, only where the amount is real): "You may have €250 unclaimed on this flight." Use this only for cases where the check actually finds money owed.
- **Measure claim starts per visitor, plus downstream quality:** claims submitted, claims that succeed, refund and complaint rates. A variant that wins on clicks but loses on refunds is a loss.
- **Size the test honestly.** Pick a bigger outcome (such as result-page-to-claim-start rate), decide the sample size and run time before launch, and expect a month or more to get a readable result. If traffic can't support a real test, roll out the most honest version and watch the downstream numbers.

If you want, I can draft the variant copy or a sample-size calculation for your actual numbers.
