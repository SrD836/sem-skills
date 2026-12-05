## Recommendation: no-go on the full 100-session build now. Go on a capped experiment first.

The plan may still work, but your pilot numbers don't show that it does, and the full build commits about $4,000 in model spend plus engineering time before you know. Test it on a small scale first.

## What your numbers say

- **The wiki is bigger than the source.** The pilot turned 2.4 MB into 5.1 MB of pages, about 2.1x. Scaled to 480 MB, the full wiki would be roughly 1 GB, or about 250 million tokens. No agent can read that per question, so it still needs search over the pages. The wiki adds a second retrieval problem rather than replacing the first.
- **The wiki doesn't help most of your questions.** About 70% of staff questions are single-document lookups, like a notice period in one contract. For those, direct search over the original document is more precise. A wiki page paraphrases and summarizes, so exact figures, dates and clause wording are the most likely things to get lost or garbled.
- **The wiki's best case is the smaller slice.** The roughly 30% of questions that span several documents are where a pre-built wiki could help, because the synthesis is already done. But that's about 15 of your 50 sampled questions. That is too few to tell a real gain from noise.
- **The cost per document is about $0.10.** $4,000 across 40,000 documents is about $0.10 each, and each session covers about 400 documents. You don't have the pilot's cost, so you can't check whether the $40 estimate holds. Get that number.
- **Maintenance cost is missing from the plan.** When documents change, pages need regenerating. Pages also merge facts from several sources, so they have to be dated and traced back to their documents.
- **Access control is a real risk.** A wiki page that combines a restricted document with an open one can show restricted content to people who lack access to the source. Each page would need permissions inherited from all its sources.
- **The "AI labs report" claim doesn't settle it.** I can't verify which reports your manager means, and the reported gains are usually for smaller, self-maintained corpora or for agents that write their own notes. Your situation is 40,000 documents with exact-match questions, which is a different case. Treat the claim as a hypothesis to test.

## Plan

**Phase 0: Build an eval set (about 1–2 weeks, minimal model cost).**
- Turn your 50 questions into gold-labelled items: the correct answer, the source document(s), and whether it's single- or multi-document.
- Expand to about 200 questions, with roughly 100 multi-document ones, so differences you measure are meaningful.
- Check whether the source documents for these questions are in your 200-document pilot subset. If they aren't, the pilot can't evaluate them, so pick questions that the pilot covers.

**Phase 1: Strong baseline without a wiki (about 2 weeks).**
- Chunk the documents and index them with hybrid search (keyword plus embeddings), metadata filters (supplier, date, type, access group), and a reranker.
- Measure whether the correct document appears in the top 5 results, and answer accuracy as graded by a person.
- This baseline is the bar the wiki has to beat. Many teams find that a good search setup closes most of the gap.

**Phase 2: Controlled wiki ablation on the pilot (low cost, since the wiki already exists).**
- Compare three setups on the same questions: (a) search over raw documents, (b) wiki only, (c) wiki plus search.
- Score correctness, wrong figures or clauses, and citation accuracy, not just whether the answer sounds good.

**Phase 3: Decide with explicit thresholds, set before you run the test.** Suggested criteria:
- The wiki improves multi-document accuracy by at least 10 points over the baseline.
- It doesn't reduce single-document accuracy.
- It introduces no wrong figures or dates in a manual audit of at least 50 answers.
- Access controls are verified, with no restricted content leaking through pages.

**Phase 4: If it passes, scale in steps.** Run 10 sessions (about $400) on a 4,000-document slice, then repeat the evaluation. Only commit the remaining sessions if the gain holds on the new slice.

## Budget

The experiment should cost roughly $400–800 in model spend, plus a few weeks of engineering time. Engineering time will probably cost more than the model spend in either case, so count it in the decision.

## What to ask your manager

Ask for the pilot's actual cost and for a specific number that would make the project a failure. If nobody can name a result that would count as a no, the experiment isn't set up to answer the question.
