## Verdict: no-go on the plan as written. Go on a small, gated experiment first.

The pilot shows the wiki is big, but it doesn't show the wiki is accurate or that it beats simpler retrieval. Those are the things that matter.

## What your numbers say

- **Full wiki size:** 5.1 MB per 200 docs means about 25 KB of wiki per 12 KB document. Across 40,000 documents that is roughly **1 GB of generated pages, about 2× the source**. Someone has to check and maintain that.
- **Build cost:** 100 sessions × $40 = **$4,000**, or about $0.10 per document. That's affordable. The cost risk is the rebuild every time documents change, which you haven't estimated.
- **Your question mix:** 70% of questions need one document. Ordinary search over the raw documents already handles that well. A wiki adds a summarization step in front of exactly the facts staff ask for (notice periods, amounts, dates, parties). Summarization is where specific details get dropped or distorted.
- **The 30% multi-document group is where a wiki could help,** but your sample has only about 15 such questions. At that size the 95% confidence interval on any win rate is about ±25 points. You cannot tell a real improvement from noise.
- **Missing evidence:** the pilot measured wiki size, not answer quality, fact accuracy, or cost per answer.

On the "AI labs report" claim: I can't verify it, and such results usually come from different settings (agentic coding, long-running memory, specific benchmarks) than internal contract and policy lookup. Your own data should decide this, not the report.

## The main risk

The plan has the answering agent use the wiki **instead of** the documents. Then a wrong or incomplete wiki page becomes a wrong answer with no source to check against. Errors would compound across linked pages, and staff would have no way to verify anything.

## Experiment before the full budget (about 3–4 weeks, roughly $500–1,000 in model spend plus staff time)

1. **Build a real gold set.** Expand to about 300 questions: at least 200 single-document and 100 multi-document, matching the 70/30 split. Have domain staff write the correct answer and the source document for each. Labeling is probably the largest cost.
2. **Fidelity audit on the existing 200-document wiki.** Sample about 200 wiki claims and check each against its source. Record the error rate, and track critical facts (amounts, dates, durations, names) separately.
3. **Compare three answering setups on the gold set:**
   - A: hybrid search (keyword + embeddings) over the raw documents, with the answer required to quote its source passage.
   - B: wiki only (your original plan).
   - C: search first, with wiki pages as navigation aids. Answers must cite source documents, not wiki pages.
   Score for correctness, citation accuracy, hallucinations, latency, and cost per answer. Grade blind where possible.
4. **Scale test.** Build the wiki on about 2,000 documents (about 5 sessions, roughly $200). Re-run the comparison. Distractors increase with corpus size, so the ranking can change.

## Go/no-go gates for the full build

- **Fidelity:** critical facts wrong in no more than 1% of sampled claims, and overall claim accuracy at or above 97%. If it fails, the wiki can't be the source of truth.
- **Quality:** wiki-based answers beat the best search setup on multi-document questions by at least 10 points, with no more than a 2-point drop on single-document questions and no higher hallucination rate.
- **Economics:** cost per answer and the cost of keeping the wiki current both fit the budget.

If the wiki fails these gates, **build option A**. It's cheaper, easier to audit, and its answers can cite the document. You can still add targeted wiki-style aids: a short metadata card per document (type, parties, dates, key terms), and entity pages only for recurring entities such as suppliers, each pointing to source text rather than paraphrasing it.

## Questions to answer before you start

- Do the documents change often? That sets the real maintenance cost.
- What does staff's current search look like? It is the baseline you have to beat.
- Who will label the gold set, and how much of their time can you get?
