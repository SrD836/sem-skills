**Verdict: no-go on the $4,000 full build as proposed. Go on a cheaper, controlled test first.**

I didn't run the skill's audit or dream tools. Your request isn't a memory folder to audit, and there's no store to dream over, so I worked from your numbers.

**What your numbers show**

- **The scale is large.** 200 docs produced 5.1 MB of wiki, about 2.1× the source. Scaled to 40,000 docs (480 MB), that is roughly 1 GB of wiki. The answering agent can't read that, so it still has to search. You would be building a second, LLM-written search index on top of the documents, with its own errors.
- **Cost per document is high.** $40 per session over about 400 docs is roughly $0.10 per document. Embedding-based search over the same corpus is typically far cheaper. Check current prices, but the gap is likely one to two orders of magnitude.
- **The upside is capped.** 70% of questions are single-document lookups, like a notice period in one contract. Good search usually handles those, so the wiki adds little there. The 30% multi-document questions are where a wiki could help. Illustration: if search already answers half of those, the most a wiki can add is 0.3 × 0.5 = 15 points, and only if the wiki introduces no errors. Your real baseline decides whether that is worth $4,000.
- **Lossy summaries are a risk.** A wiki page can drop or paraphrase the exact clause a staff member needs ("30 days" becoming "about a month"). Single-document questions are exactly where that hurts.
- **The "AI labs say wikis help" claim doesn't transfer.** Those results are from their own setups and corpora. The only evidence that matters is your 50 questions against your documents.
- **Upkeep is unpriced.** Documents change. Re-dreaming changed docs and checking the wiki for staleness is a recurring cost you haven't included.

**Test plan before full spend**

1. **Build the baseline first.** Chunk the 40k documents with metadata (title, supplier, date, type), then build keyword plus embedding search. Measure its cost.
2. **Label your 50 questions.** For each, record the gold document(s) that answer it. Measure whether search returns them in the top 5. Split results by single and multi-document questions. If single-document recall is already high, the wiki's case weakens immediately.
3. **Build a fair test set.** Your 200-doc pilot probably doesn't contain the gold documents for your 50 questions, so it can't score them. Build a test corpus of the gold documents for those 50 questions plus about 1,000 distractors. Dream a wiki over that set, at a small fraction of the full cost.
4. **Compare three arms** on the same questions:
   - A: search only
   - B: wiki only
   - C: search plus wiki
   
   Score answers blind against the source. Record correctness, whether citations point to the right document, cost per answer, and latency.
5. **Check the wiki itself.** Sample 50 wiki facts and verify each against its source document. Count dropped, changed, or invented facts. Any error pattern on single-document facts is disqualifying until fixed.
6. **Set decision thresholds before you run.** For example: proceed only if C beats A by a clear margin on multi-document questions, with no regression on single-document questions and a fact-error rate you can accept. Write these down now so the result can't be rationalized afterwards.
7. **Stage the spend.** The test in steps 3–5 should cost a small fraction of $4,000. Full dreaming is justified only if it passes. Otherwise, put the money into better search: chunking, metadata filters, reranking, and multi-document answer synthesis over retrieved chunks.

**What to send me next:** the actual per-document cost of your pilot, how often documents change, and your expected question volume. With those I can turn the thresholds into a concrete budget and a break-even figure.
