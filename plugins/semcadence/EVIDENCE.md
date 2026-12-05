# Evidence behind semcadence
Every figure the skill may use, with its source and the date it was read. Read on 4 December 2026. X changes this code every few days, so any weight is a dated snapshot.

## A. What X's published code says
Source: the public repository `xai-org/x-algorithm` (Apache-2.0), file `README.md`, `home-mixer/params/param.rs` and its commit history, `docs/BIDIRECTIONAL_BOOST_CHANGE.md`.

| # | Fact | Where |
|---|---|---|
| A1 | The repository holds the code behind the For You feed. It was updated almost every day between September and December 2026. Some files are not published (the Grox prompts and some botmaker rules), to limit gaming. | README, "What's not in this repo?" |
| A2 | A filter named `AgeFilter` removes posts older than 48 hours before scoring. It applies to the For You feed; profile and search pages were not examined. | README, pre-scoring filters |
| A3 | The score is the sum of (weight x predicted probability of each action). Predicted actions include like, reply, repost, quote, share, share by DM, share by copy link, dwell time, follow author, and the negative ones (not interested, mute, block, report). | README, "Scoring and Ranking" |
| A4 | The weights multiply predicted probabilities, not raw counts. X's own comment calls "one report cancels 468 likes" incorrect, and says the baseline chance of a report is more than 1000 times lower than that of a like, which is why its weight is large. Recommendations are personalized. | README and comments in `param.rs` |
| A5 | Weights first published on 13 Aug 2026: like 0.5, repost 1.0, reply 5.0, quote 5.0, share by DM 5.0, share by copy link 20.0, not interested -43.2, block -31.2, mute -58.8, report -234.0. | `param.rs`, commit of 13 Aug 2026 |
| A6 | Weights on 3 Dec 2026: like 0.708 (0.5 until 29 Sep, 0.6 on 13 Oct, 0.66 on 14 Oct, 0.708 on 5 Nov); not interested -55.72 (-43.2, -47.52, -52.272, -53.07 along the way); reply 5.0; quote 5.0; share by DM 5.0; share by copy link 20.0 (set to 0.0 from 13 to 18 Nov, then back to 20.0); block -31.2, mute -58.8, report -234.0 unchanged since August. | `param.rs`, commit history |
| A7 | Ranking adjustments: Author Diversity (each later post by the same author in one feed response is multiplied by a decaying factor, down to a floor), an out-of-network discount, and a boost for authors with few impressions. | README |
| A8 | Mutual-follow reply boost: tested from 10 Jul 2026, rolled out at a value of 20 on 13 Jul, lowered to 15 on 24 Jul. It raises the weight on the predicted chance that you reply to an original post by someone you follow and who follows you back. | `docs/BIDIRECTIONAL_BOOST_CHANGE.md` |
| A9 | 8 Oct 2026: the ranking model estimates time spent per post better. 13 Oct 2026: retrieval is also trained to surface posts people read all the way through. Dwell time was already a predicted quantity in August. | README, "Notable Updates", `param.rs` |
| A10 | Quote posts: the model predicts whether people click the quoted post (weight 0.05) and watch its video (weight 0.0), against a weight of 5.0 for the quote itself. | `param.rs`, 3 Dec 2026 |
| A11 | I searched the published code for a limit on posts per day, a bonus for replying within 30 minutes and a bonus for video length, and found none. This was a keyword search, not a full audit. | own search, 4 Dec 2026 |

## B. Studies (existence and main result read in the abstract)
- Wu and Huberman, "Novelty and collective attention", PNAS 2007 (arXiv 0704.1158): attention to news stories on digg.com, about one million users, fades with a natural time scale.
- Barasch and Berger, "Broadcasting and Narrowcasting: How Audience Size Affects What People Share", Journal of Marketing Research 2014 (doi 10.1509/jmr.13.0238).
- Baumeister, Bratslavsky, Finkenauer and Vohs, "Bad Is Stronger Than Good", Review of General Psychology 2001 (doi 10.1037/1089-2680.5.4.323).
- Salganik, Dodds and Watts, Science 2006 (doi 10.1126/science.1121066): 14,341 participants in an artificial music market; the best songs rarely did poorly and the worst rarely did well, but any other result was possible.
- Lindgaard and others, Behaviour & Information Technology 2006 (doi 10.1080/01449290500330448): people form a first judgment of a page in about 50 milliseconds.

## C. Reported by third parties, not read in the original
- X's Original Content Rewards replaced Creator Revenue Sharing in early September 2026 and pay for original content, not for reposts or aggregated posts. Sources are blogs and payout sites; X's own help page was not read.

## D. Cannot be checked
- Any creator's rule of thumb (for example "3 to 5 posts a day, 4 to 8 hours apart", "video is 40% of impressions"). Treat as someone's rule of thumb.
- Any view count or "times my usual" multiple on a single account, because X was not opened.
- Any follower, view or income forecast. There is no source for one.
