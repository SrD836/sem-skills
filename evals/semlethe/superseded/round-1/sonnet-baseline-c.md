# Recommendation: no-go on the full build, go on a gated pilot

Build a baseline and a 5% pilot first, and commit the full budget only if the wiki beats the baseline on your own questions.

## Why not build it now

**1. Your manager's evidence doesn't transfer.** "AI labs report wikis help" comes from other corpora and tasks, and usually compares against no memory at all. Your question is whether a wiki beats good search over the original documents. Nobody has shown that for your documents.

**2. 70% of your questions are single-document lookups.** A question like "notice period in supplier X's contract" needs an exact clause. A wiki page is a lossy summary, so it can drop or distort the clause, and each summarization step adds a chance of error. Retrieval over the original document returns the exact text and can cite it. For this majority, a wiki adds risk and little benefit.

**3. The 30% multi-document questions are where a wiki could help.** Even there, an agent that runs several searches and reads the sources may do as well. You haven't tested that. With 50 questions, about 15 are multi-document. That is too few to detect a difference. A 15-question sample gives roughly ±25 points of uncertainty.

**4. The budget probably doesn't add up.** Scaling the pilot (2.4 MB in, 5.1 MB out):
- The wiki would be about 480 MB × 2.1 ≈ **1 GB**, twice the size of the source. It is too big to read in full, so the answering agent still needs search over it. You would be adding a layer, not replacing one.
- Output alone is roughly 250M tokens. Reading the corpus is roughly 120M tokens. At typical frontier-model prices the output alone could use most of the $4,000, before any reading or retries. That means about 10 MB of wiki per session at $40, which looks implausible.
- Please check what the pilot actually cost and multiply by 200. Treat the $4,000 as unverified until you have that number. Expect it to be low.

**5. Hidden ongoing costs.**
- **Staleness:** documents change, so the wiki needs re-generation or incremental updates. That is a recurring cost, not a one-off.
- **Access control:** a wiki page that merges several documents can leak content to staff who can't see the sources.
- **Verification:** you need a way to catch wrong or invented wiki claims.

## Plan

**Step 1. Build the evaluation set (about 1 week, low cost).**
- Expand to 300 or more real staff questions with verified answers and the source documents marked.
- Make at least 100 of them multi-document, so you can detect a 10-point difference.
- Score answer correctness and whether the cited source supports the answer.

**Step 2. Build the baseline (about 1–2 weeks).**
- Hybrid search (keyword plus embeddings) over the raw documents, with an agent that can search several times and read full documents.
- Consider extracting structured fields (party, dates, notice period, amounts) into a table. That is cheap and targets the 70% directly.
- Score it on the evaluation set. This is the number the wiki has to beat.

**Step 3. Run a realistic wiki pilot, not the 200-document one.**
- 200 documents is too easy for search, so it can't show whether a wiki helps at scale. Use 2,000–4,000 documents (5–10%), chosen so the evaluation questions have their answers in them.
- Expected cost is $200–$400. Record the real cost per MB.
- Compare three setups:
  - A: raw-document search only.
  - B: wiki only.
  - C: wiki plus raw documents, with a requirement to cite the original.
- Measure accuracy by question type, citation correctness, cost per answer, latency, and wiki errors (audit 100 or more claims against sources).

**Step 4. Decide against criteria set in advance.**
- **Go to the full build** if C beats A by about 10 points or more on multi-document questions, does not reduce single-document accuracy, and the extrapolated cost, including updates, is acceptable.
- **No-go** if the gain is within noise. Spend the money on better retrieval, structured extraction and the evaluation set instead.
- **Partial go:** if only some clusters benefit (for example suppliers, or policies by department), build wiki pages for those clusters only.

**Step 5. If you proceed, build the update and safety pieces first.**
- Re-generate only the pages whose sources changed.
- Make every page carry source links.
- Enforce per-document permissions.
- Re-run the evaluation set after every regeneration.

## What to tell your manager

"Agreed that wikis may help, but the published results aren't about our documents. We'll test it on our own questions for a few hundred dollars before committing thousands of dollars and a permanent maintenance cost. If it wins, we scale with evidence."
