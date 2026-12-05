# Evidence the skill may use

Only the figures below may appear in an answer, each with its source. A number that is not here is "unknown" or "my estimate". Every line was read in the source on 4 December 2026 unless it says otherwise. Do not add a study from memory.

## Studies

| # | Finding | Source |
|---|---|---|
| 1 | Negativity: 22,743 randomized headline tests at Upworthy, about 105,000 headline variants, about 5.7 million clicks on more than 370 million impressions. For a headline of average length (14.965 words), each negative word raised the click-through rate by 2.3% and each positive word lowered it by about 1.0%. The test compares different wordings of the same story. Upworthy is a click-bait outlet (the authors say so), and the result is about stories, not individuals. | Robertson, Pröllochs, Schwarzenegger, Pärnamets, Van Bavel and Feuerriegel (2023), Nature Human Behaviour 7, 812-822. |
| 2 | Framing: the same program for 600 expected deaths, described as "200 will be saved" (72% chose it, N = 152) or as "400 will die" (22%, N = 155). Students at Stanford and the University of British Columbia, in class. | Tversky and Kahneman (1981), Science 211, 453-458. |
| 3 | Framing, large replication of another problem from the same paper (buying two items): effect size d = 1.08 in the original, d = 0.40 in the replication. The effect holds and is smaller. The Asian disease problem itself was not part of that replication. | Klein and others (2018), Many Labs 2, Advances in Methods and Practices in Psychological Science 1(4). |
| 4 | Halo: ratings of 137 aviation cadets by officers were "too high and too even" across supposedly independent traits. Thorndike named the effect. Sample and quote as reported by a 2024 paper; the 1920 text was not opened. | Thorndike (1920), Journal of Applied Psychology 4(1), 25-29; cited by Westbury and King (2024), Cognitive Science 48(12). |
| 5 | Von Restorff: if all but one item of a list are similar, memory for the different item is better. Hunt (1995), who translated the 1933 paper from German, reports that the effect depends on how similar the other items are, not on distinctiveness alone. | Von Restorff (1933), Psychologische Forschung 18, 299-342 (not opened); Hunt (1995), Psychonomic Bulletin & Review 2, 105-112 (abstract read). |
| 6 | Labor illusion: simulated travel-search sites. With the work shown, 62% (30 s wait) and 63% (60 s) preferred the waiting service to an instant one. With the same wait and nothing shown, 42% and 23%. In experiment 1 the wait times were 10 to 60 seconds. | Buell and Norton (2011), Management Science 57(9), 1564-1579. |
| 7 | Pratfall: a superior person became more attractive after a clumsy blunder; the same blunder tended to lower the attractiveness of a mediocre person. Abstract only. | Aronson, Willerman and Floyd (1966), Psychonomic Science 4(6), 227-228. |
| 8 | In-group bias: random groups assigned on a trivial basis (a painting preference) were enough for boys aged 14 to 15 to favor their own group when giving points. Reference checked; the text was not opened, details come from secondary summaries. | Tajfel, Billig, Bundy and Flament (1971), European Journal of Social Psychology 1(2), 149-178. |
| 9 | IKEA effect: builders of an IKEA box bid 0.78 dollars against 0.48 for non-builders (a 63% premium, about 50 participants). Builders who completed the box bid 1.46 dollars, builders stopped before the end 0.59. The effect disappeared when people built and then took apart their creation or could not finish it. | Norton, Mochon and Ariely (2012), Journal of Consumer Psychology 22(3), 453-460. |

## Context figures

- TikTok says it has labeled more than 3 billion videos as AI-generated content (a running total of labels, not the videos online now). TikTok newsroom.
- The Betty Crocker "add an egg" story is rated false by Snopes, which cites Laura Shapiro (Something from the Oven, 2004, pp. 74-80); Pillsbury sold complete mixes.
- KFC's 2018 "FCK" apology ad (letters of the brand rearranged after a UK chicken shortage) won a gold Cannes Lion in Print & Publishing (PRWeek, Campaign).
- Shortscut, the agency of the author of the post this skill comes from, says on its site that it has generated "over 4 billion organic views since 2023" and 900 million or more for Buldak. These are the company's own figures, with no outside measurement.

## What the evidence does not cover

- No study here measures loyalty, "fans" or lifetime value. They measure a click, a choice in a classroom, a bid in a lab or a rating of a person on tape.
- The sample sizes and settings are small or artificial (students, simulated websites, one outlet). Treat every effect as "can happen, size unknown for you".
- No evidence here on harm: the red lines in the method come from the method's own logic (truth, benefit, disclosure, consent), not from a measured result.

## Own calculations (label them "my estimate")

- Baseline click rate in the Upworthy data: 5.7 / 370 = 1.54%. A 2.3% relative lift is 0.0154 x 0.023 = 0.035 points, or about 3.5 extra clicks per 10,000 impressions.
- To detect that lift in an A/B test (two-sided, alpha 0.05, power 0.8) you need about 1.9 million impressions per version (`scripts/lift_calc.py --baseline 0.0154 --lift 0.023`).
