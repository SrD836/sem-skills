# Fidelity review: `semdynamo` skill vs post 002 ("¿Puede tu agente más de lo que le pides?")

Scope: `post-es.mdx` (fact-check of Addy Osmani, "Your Ambition is your Agent's Bottleneck") against `skill/SKILL.md` and `skill/references/checks-and-signals.md`. Line numbers refer to `SKILL.md` unless marked "ref".

## 1-2. Actionable ideas and coverage

| # | Idea from the post (label) | Covered? | Where in the skill (quoted) |
|---|---|---|---|
| 1 | **Ask bigger to learn the ceiling.** "Lo que le pides a una herramienta decide lo que descubres sobre ella"; if you only ask small, you never learn whether it could do big. You and the model itself both underrate what it can do. | Partial | L8 "gives an agent the same small task it would give an intern"; L57 inherited constraint example "the agent said it would take a week"; ref L72 prompt "Goal: <the bigger goal, in one sentence>". The skill frames ambition only as a risk to gate; it never tells the agent to actually try the larger ask as a probe once a check exists. |
| 2 | **The 2x/5x/10x/100x ladder as a thought exercise.** Pick a multiplier, ask what you would do if everything cost 2, 5, 10 or 100x less; each rung changes tools, process, verification, decisions, and moves the bottleneck (writing to reviewing to coordinating to verifying to judgment and taste). | Partial | Phase 2 table L39-44 ("2x The same thing, faster", "5x Several things in parallel", "10x Different things", "100x Different questions"). The skill uses the ladder only to place the team by evidence; the "what would we do at Nx cheaper" question and the bottleneck shift per rung are missing. |
| 3 | **Every zero is a new bottleneck (Goldratt).** Fix the slowest step and the next one becomes the slowest. | Partial | L90 "add a zero only as fast as the checks keep up. If the revert rate climbs after raising the target, go back one rung". Captures the pacing, not the general rule that the constraint moves and must be re-found after each change. |
| 4 | **Divide by 30, never as a date.** A question ("what would have to be true?"), not a promise; rule of thumb with no data. | Full | L13 "Dividing an estimate by 30 is a way to ask 'what would have to be true?'. It is not a forecast."; L16 "The number 30 is a rule of thumb."; L53. |
| 5 | **Three piles.** Real constraints start today, inherited ones get questioned, verification ones get the investment. | Full | L54-57 "Real constraints ... start these today", "Inherited constraints ... question each one", "Verification constraints ... invest here. This is the real ceiling." |
| 6 | **The bottleneck becomes verify, decide, kill** (DORA 2025; 802-developer study: review load doubled). | Full | L89 "Three signals, one per constraint: revert rate (verification), time from evidence to decision (deciding), and the share of missed-threshold experiments killed on time (killing)"; L15 "with review load per reviewer doubling". |
| 7 | **Prepare the check before the ask** ("lo que casi todo el mundo se salta"). | Full | L12 "Checks before ambition. Never raise a target without naming what will verify the result."; Phase 6 L85 "Order the work so the checks come before the items that depend on them." |
| 8 | **Would you make the same plan today?** (new motor in old building; many steps exist only because doing was slow). | Full | L8 factory analogy; L52 "if we were planning this today, with building this cheap, would we make the same plan?"; L56 "Many were sized for human typing speed." |
| 9 | **Deciding what not to build; cheap to build, not to keep.** Knowing when to stop is worth more; every feature adds support, docs, one more thing customers ignore. | Full | L17 "Cheap to build is not cheap to keep. Every feature adds support, documentation..."; L105 "Stop doing (... things not worth building even if cheap)"; L81 "Killing an experiment on time counts as success."; L70 "Never plan more items per release than customers can absorb." |
| 10 | **The impossible list.** Log what the agent failed at, with the request and the failed check; re-run with each new model; many "impossibles" were badly explained. | Full | L91 "Keep an `IMPOSSIBLE.md` ... with the task, the prompt, the context and the check that failed. Re-run it when a new model arrives ... many 'impossible' things are simply underspecified."; ref L45-56 template. |
| 11 | **10x/100x is not proven.** No measured case; nearest one took 10 months to reach 2x, measured by a proxy (PRs). | Full | L15 "Do not present 10x or 100x as proven. ... one study of 802 developers found a 'double the pull requests' target reached only in month ten". (Proxy caveat not stated; minor.) |
| 12 | **Belief and measurement diverge; "most are at 2x thinking they are at 10x" has no data.** METR 2025 (19% slower, felt 20% faster) is outdated and read as a warning, not proof. | Partial, with contradiction | L15 METR sentence is faithful ("later called that result outdated"). But L14 states "Many teams at 2x believe they are at 10x." as a fact, which is exactly the claim the post says has no data. |
| 13 | **Do not repeat unsourced figures; price drops measure answers, not shippable work.** Slop 1000x and Amazon/Kohavi unsourced; Epoch AI: 9x-900x/yr per capability level (median 50x) is the cost of answering, not of something worth shipping. | Partial | L19 covers slop 1000x and the Amazon figure with the Microsoft/Bing/Google correction. The Epoch distinction (cheaper tokens are not cheaper shippable work) is missing. |
| 14 | **Mind the author's interest; ambition is not burning tokens.** Osmani works at Anthropic, says he writes "from the perspective of someone at an AI lab" and does not propose burning tokens without measure. | Missing | Nothing equivalent. L128 "No hype" is about tone, not cost or source interest. |
| 15 | **Experiment realism (Kohavi, Nielsen, Faulkner).** Most ideas do not move the metric (1 in 3 at Microsoft, 10-20% at Bing/Google); five users find ~85% only across repeated rounds, and a given five can find 55% to 99%. | Partial | L77 "a handful of real users per round for usability problems (rounds, not one big test)"; L81 metric, threshold, kill date set before launch. The base rate (expect most experiments to fail) and the variability between user groups are not used. |
| 16 | **Small teams: the next rung costs more than the agent.** Moving past "using AI" needs automated tests, staging and someone with judgment; for a five-person firm that may cost more time than the agent saves (marked as conjecture in the post). | Partial | Mode 2 L114 "How do you know a result is right before it goes out? Who checks it, and how long does that take?"; Phase 6 L85 "the smallest check that closes it". No proportionality caveat: the skill always pushes toward building checks, never says staying on the current rung can be the right call. |

## 2b. What the skill adds beyond the post or contradicts it

| Skill text | Issue | Severity |
|---|---|---|
| L14 "Many teams at 2x believe they are at 10x." | **Contradicts the post**, which says this claim has no data ("No hay datos"). | High: it breaks the skill's own L19 rule against unverified numbers. |
| L12 "You can skip rungs on the ladder" | Not in the post, and in tension with L46 (highest rung whose needs are **all** present) and L90 ("add a zero only as fast as the checks keep up ... go back one rung"). | Medium |
| L39-44 "Needs" column (CI on every agent branch, a preview per change, evals and guardrails, staged rollouts, thresholds and kill dates, weekly decisions) | Not in the post. May come from Osmani's article, but the post does not support it. Reasonable as practice. | Low (beyond, unsupported by post) |
| Phase 4 risk x verifiability matrix (L65-68) | Not in the post. | Low (beyond) |
| Phase 5 tactics: "real prototypes rather than wireframes", "fake door", "A/B test only for the last finalist" | Not in the post (it only cites Kohavi and Nielsen). | Low (beyond) |
| L89 metrics "time from evidence to decision", "share of ... experiments killed on time"; revert rate as the verification signal | Operationalization not in the post. | Low (beyond) |
| L17 "edge cases and security surface"; "Anything built to learn gets a metric, a kill date and a label" | Extends the post's "soporte, documentación". | Low (beyond, consistent) |
| L15 "review load per reviewer doubling" | Post says "carga de revisión por persona". Slight wording drift; also omits that the 2x was measured through a proxy (PRs). | Nit |
| ref L40 DORA "change failure rate" and "rework rate" | Post cites DORA 2025 only for verification time and instability; these metric names are not in the post. | Low (beyond) |
| ref L75 "Do not script the steps." | Not in the post. | Low (beyond) |

No added claim about Pangram, the Grove/Burgelman story or Spain's INE figures; the skill correctly leaves the post's anecdotes out.

## 3. Coverage

Full = 1, partial = 0.5, missing = 0.

- Full: 8 (items 4, 5, 6, 7, 8, 9, 10, 11) = 8
- Partial: 7 (items 1, 2, 3, 12, 13, 15, 16) = 3.5
- Missing: 1 (item 14) = 0

**Coverage = 11.5 / 16 = 71.9 %** (about 72 %).

## 4. Suggested wording to close each gap

- **Item 1 (ask bigger):** add to Phase 6, after L85: "Once a check exists, give the agent the larger version of the task as a probe. You only learn its ceiling from what you ask, and neither you nor the model is a good judge of that until it has tried against a check."
- **Item 2 (ladder exercise):** add a column "Where the bottleneck moves" to the Phase 2 table: 2x "writing to reviewing", 5x "reviewing to coordinating", 10x "coordinating to verifying", 100x "verifying to judgment and taste". Add as Phase 3 step 0: "Pick a multiplier and ask: what would we do if this cost 2, 5, 10 or 100 times less?"
- **Item 3 (Goldratt):** add to Phase 7: "Fixing the slowest step makes the next one the limit (theory of constraints). After each change, find the new slowest step before raising the target again."
- **Item 12 (belief vs measurement, contradiction):** replace L14's last sentence with: "What a team believes about its speed and what it measures can diverge (METR, 2025), so do not take the sense of speed as evidence. There is no data on how many teams overrate their rung."
- **Item 13 (Epoch):** append to L19: "Falling model prices measure the cost of an answer, not of a result worth shipping (Epoch AI, 2025: 9x to 900x cheaper per year for the same benchmark level, median 50x). Do not use cheaper tokens as proof that the work got cheaper."
- **Item 14 (interest and spend):** new ground rule: "Ambition is not spend. Do not propose burning tokens without a measure: every bigger ask carries a rough cost and the check that will justify it. Advice to ask agents for more often comes from people who build or sell them; weigh it on the evidence."
- **Item 15 (experiment realism):** add to Phase 5: "Expect most experiments to fail: published rates are about one idea in three improving the metric at Microsoft and 10-20% at Bing and Google. Five users per round finds many usability problems, but results vary a lot between groups (55% to 99%, Faulkner 2003), so plan several rounds."
- **Item 16 (small teams):** add to Mode 2, before the table: "For very small teams, building the checks for the next rung (automated tests, a staging environment, someone with judgment to decide) can cost more time than the agent saves. Say so, label it as an estimate, and recommend either the smallest check worth its cost or staying on the current rung."
- **Item 11 (minor):** in L15, after "month ten", add "measured through an indirect proxy (pull requests)", and change "per reviewer" to "per person".
- **L12 tension:** change "You can skip rungs on the ladder; you cannot skip the checks." to "You may aim past the next rung, but you cannot skip the checks each rung needs."
