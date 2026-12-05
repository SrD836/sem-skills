# semcicero: evidence

Every figure the skill uses, with its source and the date it was read (4 December 2026). The skill may use only these. The same list, written for the model, is in `skills/semcicero/references/evidence.md`.

| Figure | Source | How it was checked |
|---|---|---|
| 22,743 randomized headline tests, about 105,000 variants, about 5.7 million clicks, more than 370 million impressions; average headline 14.965 words; +2.3% clicks per negative word, about -1.0% per positive word | Robertson, Pröllochs, Schwarzenegger, Pärnamets, Van Bavel and Feuerriegel (2023), Nature Human Behaviour 7, 812-822, doi:10.1038/s41562-023-01538-4 | Full text read on nature.com. |
| 1.54% average click rate; about 3.5 extra clicks per 10,000 impressions; about 1.9 million impressions per version to detect the lift | Own calculation: 5.7 / 370; 0.0154 x 0.023 x 10,000; `scripts/lift_calc.py` | Reproduced by the script and its tests. Alpha 0.05, power 0.8, two-sided, normal approximation. |
| 72% (N = 152) against 22% (N = 155) | Tversky and Kahneman (1981), Science 211, 453-458, doi:10.1126/science.7455683 | Full text read. Students at Stanford and the University of British Columbia, in class. |
| Framing effect d = 1.08 (original) and d = 0.40 (replication) on the problem of buying two items | Klein and others (2018), Many Labs 2, Advances in Methods and Practices in Psychological Science 1(4), 443-490, doi:10.1177/2515245918810225 | Table read in the full text. The replication did not use the disease problem. |
| 137 aviation cadets rated by officers, correlations "too high and too even" | Thorndike (1920), J. Applied Psychology 4(1), 25-29, doi:10.1037/h0071663 | Reference checked on Crossref. Sample and quote as cited by Westbury and King (2024), Cognitive Science 48(12), doi:10.1111/cogs.70022 (full text read). The 1920 text was not opened. |
| Isolation effect depends on the similarity of the other items | Hunt (1995), Psychonomic Bulletin & Review 2, 105-112, doi:10.3758/BF03214414; von Restorff (1933), Psychologische Forschung 18, 299-342 | Hunt's abstract read. Von Restorff's paper is in German and was not opened. |
| 62% (30 s) and 63% (60 s) preferred waiting with work in view; 42% and 23% without | Buell and Norton (2011), Management Science 57(9), 1564-1579, doi:10.1287/mnsc.1110.1376 | Full text read (experiment 2). Simulated services in an online study. |
| A superior person became more attractive after a clumsy blunder, a mediocre one less | Aronson, Willerman and Floyd (1966), Psychonomic Science 4(6), 227-228, doi:10.3758/BF03342263 | Abstract read. |
| Random groups on a trivial criterion produced in-group favoritism in boys aged 14 to 15 | Tajfel, Billig, Bundy and Flament (1971), Eur. J. Social Psychology 1(2), 149-178, doi:10.1002/ejsp.2420010202 | Reference checked on Crossref. The text could not be opened; the design comes from secondary summaries. |
| Builders bid 0.78 dollars against 0.48 (a 63% premium); completers 1.46 against 0.59 for incomplete builders; no effect when unfinished | Norton, Mochon and Ariely (2012), J. Consumer Psychology 22(3), 453-460, doi:10.1016/j.jcps.2011.08.002 | Author version read in full. |
| The "add an egg" cake mix story is rated false | Snopes, citing Laura Shapiro, Something from the Oven (2004), pp. 74-80 | Snopes page read. The book was not opened. |
| Gold Cannes Lion, Print & Publishing, for KFC's 2018 "FCK" ad | PRWeek / Campaign | Headline and summary read. |
| More than 3 billion videos labeled as AI-generated | TikTok newsroom, "Helping people spot and understand AI-generated content on TikTok" | Page read. A running total of labels. |
| "Over 4 billion organic views since 2023"; 900 million or more for Buldak | shortscut.com | Page read. The company's own figures, no outside measurement. |

## Not checked

- Von Restorff (1933), Thorndike (1920) and Tajfel (1971) in their original text.
- The effect of these biases on loyalty, retention or income: none of the sources measures it.
- Any effect size for an audience of a few hundred people. The skill says the effect cannot be measured there and does not estimate one.
- Replications of the pratfall, in-group and IKEA findings beyond the sources above.
- Legal rules on advertising, disclosure or consumer protection. The skill flags the issue and does not give legal advice.
