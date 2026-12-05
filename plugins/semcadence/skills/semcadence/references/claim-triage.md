# Claim triage: ready wording
The same 18 claims that `scripts/claim_check.py` knows, with a sentence you can adapt. Facts are in `evidence.md` (A1 to D1). Dates matter: every weight below is a snapshot from 3 Dec 2026.

| Claim you will meet | Verdict | Say |
|---|---|---|
| One report cancels 468 (or N) likes | contradicted | X's own code comment calls this reading incorrect. The weights multiply each viewer's predicted probability of an action. The chance of a report is more than 1000 times lower than the chance of a like, which is why its weight is large. The direction holds: negative feedback costs reach. (A4) |
| Posts last 48 hours | in the code | A filter removes posts older than 48 hours from the For You candidates before scoring. The filter is about the For You feed; profile and search pages were not examined. (A2) |
| A reach penalty after 4 posts a day | not found | I did not find a per-day limit in the published code (keyword search, not a full audit). What exists is a decaying multiplier on later posts by the same author inside one feed response. (A7, A11) |
| The best time to post is 8am | not found | No clock time in the code. The 48-hour window is the real constraint, so post when your readers are online. Check your own analytics. (A2, A11) |
| Reply within 30 minutes | not found | No bonus for a reply delay found. Replying while a post is still being shared is a sensible habit. (A11) |
| Videos of 30 to 90 seconds get a bonus | not found | No bonus for a given length found. The model predicts time spent and video continuation, so videos people keep watching are favored in general. (A9, A11) |
| Shares by copy link are worth 20 | in the code | Weight 20.0 on 3 Dec 2026, the highest listed. It was 20.0 from 13 Aug, 0.0 from 13 to 18 Nov, then 20.0 again. It multiplies a predicted probability. (A5, A6) |
| Weights are fixed, memorize them | contradicted | They change every few weeks: like 0.5 on 13 Aug and 0.708 on 5 Nov; not interested -43.2 on 13 Aug and -55.72 on 2 Dec. Learn the direction. (A6) |
| Posts live forever in the feed | contradicted | In For You a post stops being a candidate after about 48 hours. (A2) |
| Mutual follows get a boost | in the code | A boost on the predicted chance that you reply to an original post by someone you follow and who follows you back. Tested from 10 Jul 2026, rolled out at 20 on 13 Jul, lowered to 15 on 24 Jul. (A8) |
| Quote posts are the most boosted format | partly | A quote has weight 5.0. The model also predicts a click on the quoted post (0.05) and a view of its video (0.0), so the borrowed attention is small in the code. "Most boosted" cannot be checked. (A5, A10) |
| X rewards time spent and reading to the end | in the code | Time spent is a predicted quantity. On 8 Oct 2026 X said its estimate improved, and on 13 Oct that retrieval was also trained on posts read to the end. Dwell time was already predicted in August. (A9) |
| Replies and shares beat likes | in the code | On 3 Dec 2026: reply 5.0, share by DM 5.0, like 0.708. That describes how the score is built, not how many replies you need. (A6) |
| Negative feedback hurts | in the code | Not interested, mute, block and report have large negative weights (-55.72, -58.8, -31.2, -234.0 on 3 Dec 2026). Direction yes, counts no. (A3, A6) |
| Mass reporting or blocking kills a post | contradicted | X's code comment says the model predicts each viewer's own likelihood and that only actions on posts served in the Home timeline count. (A4) |
| X only pays for original content | can't check | Third-party sites report it for the program that started in early September 2026. X's own help page was not read. (C1) |
| Post 12 to 24 times a day (or 3 to 5, 4 to 8 hours apart) | can't check | Creator rules of thumb. The code has no daily limit or bonus, and later posts by the same author in one feed are discounted. (D1, A7, A11) |
| Hashtags, links or a paid check mark change reach | can't check | I did not search the code for this. Do not state it as fact. |

## How to say a verdict
- Start with the verdict word, then the evidence in one sentence, then the date. Do not soften a contradiction and do not inflate a match.
- If the claim is half right, give both halves in one sentence: "The direction holds, the arithmetic does not."
- If the user's source later turns out to be right about something this file marks as not found, thank them and say what changed. The code moves fast.
