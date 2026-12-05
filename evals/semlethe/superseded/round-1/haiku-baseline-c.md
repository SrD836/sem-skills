# Recommendation: no-go on the full wiki build as planned

Don't spend the $4,000 yet. Build a retrieval baseline first, then run a cheap, pre-registered test that can show whether the wiki helps. The pilot you ran doesn't show that it does.

## What your numbers say

- **The pilot doesn't measure the outcome.** You have wiki size and question types, but no answer accuracy for the pilot wiki versus a plain search-and-read agent on the same questions. Without that, nothing supports the decision.
- **70% of questions are single-document lookups.** Facts like "notice period in supplier X's contract" are usually found by search plus reading the one document. A wiki adds a summarization step between the question and the source, and summaries drop exactly the specific clause or number staff ask for. That's a risk for this 70%, not a benefit.
- **30% need several documents.** This is where a wiki could help, but the plan works against it. Each of the 100 sessions sees only its 400 documents, so 100 writers will each write their own "Supplier X" page with no shared view. You'll get duplicate and conflicting entity pages, and fixing that needs a consolidation pass that isn't in the $4,000.
- **The wiki is bigger than the source.** The pilot expanded 2.4 MB to 5.1 MB (about 2.1×). Scaled up, that's roughly 1 GB of wiki from 480 MB of documents, around 250M tokens. No agent reads that per question, so answering still depends on search over the wiki. You'd be building two retrieval layers instead of one.
- **$4,000 is not the full cost.** It excludes the test labeling, the consolidation pass, rebuilds whenever documents change (which is ongoing, not one-off), engineering time, and storage. Also check the pilot's actual spend: if it cost about $20 for 200 documents, the rate is about $0.10 per document, which matches the plan.
- **Access control.** A shared wiki can leak content across permission boundaries if a page summarizes a restricted document and is visible to everyone. Your retrieval design has to respect document permissions, and the wiki has to inherit them.
- **The "AI labs" claim doesn't transfer by default.** Vendor results usually come from their own benchmarks and tasks. Ask your manager for the specific report and whether its baseline was a strong retrieval system. If the baseline was weak, the comparison doesn't apply to you.

## Plan

**Step 1: Build the strongest cheap baseline (about 2 weeks).**
- Chunk documents, then use hybrid search (keyword plus embeddings) with metadata filters such as supplier, document type, and date.
- Have the answering agent cite the exact passage it used and say when the answer is not in the documents.
- Enforce document permissions at query time.
- This baseline is what the wiki has to beat. Most of the 70% should be solved here.

**Step 2: Build a gold test set (about 1 week).**
- Expand your 50 sampled questions to about 200. Label each with the correct answer and the source passage or passages.
- Keep the mix at roughly 70% single-document and 30% multi-document.
- Include questions where the correct answer is "not in the documents."

**Step 3: Run a head-to-head test on the 200-document pilot corpus (about $50–100 in model usage).**
- Arm A: baseline retrieval only.
- Arm B: the pilot wiki alone.
- Arm C: the baseline plus the wiki as an extra source.
- Measure: answer correctness, unsupported-claim rate, citation accuracy, and cost and latency per question. Grade with human reviewers on a sample, and use an LLM judge only for the bulk and check it against the humans.

**Step 4: Decide with thresholds you write down before running it.** Example rule:
- Go if the wiki improves multi-document accuracy by at least 10 points, does not reduce single-document accuracy, and does not increase unsupported claims.
- If the wiki doesn't clear that bar, drop the wiki and keep the baseline, possibly adding simple per-document summary cards and entity pages only for suppliers that appear in many documents.

**Step 5: If it passes, scale in stages before committing the full budget.**
- Build the wiki for about 2,000 documents (5% of the corpus, around $200). Check whether the gain holds at that size and whether entity-page conflicts appear.
- Only then fund the full 40,000 with a consolidation step and a rebuild plan for document changes.

## Summary for your manager

The pilot shows the wiki is large, not that it is accurate or useful. Build the search baseline now. Run a $100 test on the 200-document corpus against a pre-set bar. Scale only if the wiki beats the baseline on the multi-document questions without hurting the single-document ones.
