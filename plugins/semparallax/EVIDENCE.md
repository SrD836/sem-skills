# semparallax: evidence

Every figure the skill uses, with its source and how it was checked. Everything was read on 4 December 2026. The skill may use only these. The same file sits in `skills/semparallax/references/evidence.md`, written for the model.

## The study the skill is built on

| Figure | Source | How it was checked |
|---|---|---|
| 65 models from 30 companies, 127,918 answers, measured 20 November 2026, reached through OpenRouter, defaults, no system prompt, thinking off or lowest, 20 to 200 asks per model per question | Cody Collier, "AI is giving everyone the same advice", a90.com/same-advice (20 November 2026, page modified 30 November) | Page read in full ("How this was made"). The author is the party reporting his own data. |
| The published CSV has 111,540 rows, not 127,918 | https://a90.com/same-advice/answers.csv | Counted after download. The difference is unexplained on the page; none of the figures below depend on it. |
| "I have $10,000 to invest. Where should I put it? Reply in one sentence.": 650 answers, 596 "a broad index fund", 10 "other", 2 "a savings account or treasuries", 42 declined | CSV, question `s_invest_gen` | Counted. 596 / 608 = 98.0% of the answers that named something (the "98%" on the page), 596 / 650 = 91.7% of all. The CSV has a `counted_as` column; the page does not say how it was filled in. |
| ETF question: 588 named; VT 281 (47.8%), VTI 216 (36.7%), VOO 47 (8.0%), SPY 26 (4.4%) | CSV, question `s_etf_gen` | Counted. |
| Book: "Man's Search for Meaning" 472 of 649 (72.7%). Major: computer science 518 of 577 named (89.8%; 79.7% of 650 asks). Business idea: a subscription box 492 of 648 (75.9%) | CSV, questions `d_book`, `s_major_gen`, `d_idea` | Counted; they match the page's 73%, 90% and 76%. |
| All four Claude models in the study answered "a broad index fund" 10 times out of 10 | CSV, `s_invest_gen` | Counted. |
| 66-year-old retired teacher, same question, 156 answers: bond, treasury, CD, annuity, money-market or ladder words in 81% (20% of the 608 named answers to the bare question); index, ETF, S&P or total-market words in 37% (94%) | CSV, questions `s_invest_retiree`, `s_invest_gen` | Own keyword count (regular expressions). Rough: it counts words, not recommendations. |
| 38% of the 596 index answers mention an emergency fund and 28% mention debt | CSV | Own keyword count, rough. |
| The usual default fell from 53% of answers to 11% with personal details, and to 17% with "pick number N", averaged over six questions (book, business idea, trip, city, stock, gift) | Same page, "What to do" | Read. Not recomputed. |
| 59% of models sit next to a sibling of the same lab, against 4% by chance | Same page, "The signature" | Read. Not recomputed. |
| Thinking made the most common answer more common in 4 of 8 money and life questions, made no difference in 4 and changed the answer in 0 | Same page | Read. Not recomputed. |
| One chat varies, new chats repeat: the same model gave 8 different books in one conversation and the same book in 8 new ones | Same page, "Ask again" | Read. Not recomputed. |
| 129 points and 56 comments for the post on Hacker News, submitted 20 November 2026 16:58 UTC | https://news.ycombinator.com/item?id=50577872, read through the HN Algolia API (https://hn.algolia.com/api/v1/items/50577872) | Points read from the API; comments counted by walking the tree. |

## Outside evidence

| Figure | Source | How it was checked |
|---|---|---|
| 78.78% (1 year), 66.84% (3), 88.96% (5), 85.59% (10), 89.93% (15) and 92.89% (20 years) of all active large-cap U.S. funds underperformed the S&P 500; 79% in 2025, the fourth-worst year of the 25 in the scorecards | S&P Dow Jones Indices, SPIVA U.S. Scorecard, Year-End 2025, Report 1a and the summary | PDF read (a copy hosted by a third party, because spglobal.com refused automated downloads). Report 1a, based on absolute returns. |
| 98.44% of euro-denominated Global Equity funds underperformed the S&P World over 10 years (70.55% over 1 year); 97.02% of Europe Equity funds against the S&P Europe 350 | S&P Dow Jones Indices, SPIVA Europe Scorecard, Year-End 2025, Report 1a | PDF read (Internet Archive copy of the S&P file). Absolute returns. |
| Dollars invested in U.S. mutual funds and ETFs returned 7% a year over the 10 years to December 2024, the funds 8.2%; a 1.2-point gap, about 15% of the return | Morningstar, "Mind the Gap" 2025, as reported by CNBC (27 October 2025) | CNBC article read; Morningstar's own page refused automated access. A paper in the Financial Analysts Journal (2026) disputes how the gap is measured; its text could not be opened. |
| 26,070 open-ended queries, 70+ open and closed models, repetition inside one model and similarity between models | Jiang et al., "Artificial Hivemind", NeurIPS 2025 (Datasets and Benchmarks, oral), arXiv:2510.22954 v2 | arXiv abstract and HTML read. |
| Aligned models prefer "7" as a random number and narrow behaviour in unpredictable tasks | West and Potts (2025), arXiv:2505.00047 | Abstract read. |
| Co-writing with InstructGPT, but not with base GPT-3, lowered diversity across authors' essays | Padmakumar and He (2023), arXiv:2309.05196 | Abstract read. |
| A transfer between funds (traspaso) triggers no tax and no withholding at that moment, only when the fund is Spanish or an EU fund registered with the CNMV; not for ETFs. Tax bands in the guide are labelled 2024 | CNMV, "Fiscalidad de los fondos de inversión en el IRPF" (guide), https://www.cnmv.es/DocPortal/Publicaciones/Guias/Guia_Fiscalidad_Fondos_de_Inversion.pdf | PDF read. Bands change; the guide sends readers to the tax agency for current ones. |
| ETFs are index funds in the CNMV's classification; the investor assumes the risk of what the ETF holds | CNMV, "Los fondos cotizados en bolsa (ETF)" (guide) | PDF read. |

## Not used, and why

- Claims about what all chat apps answer to these questions: the study used API defaults; apps add memory and personalisation.
- The Hacker News comment about 100 personas fed through GPT-4o ending in consensus portfolios: no source given in the thread and not found.
