**Verdict: no-go on the full 100-session build as scoped. Go on a bounded experiment (about $200 and a few days) that decides whether the wiki beats plain search.**

Your manager's point is not evidence for your case. Reports from AI labs describe their own setups, which usually differ from a 40,000-document internal corpus, and the reports don't tell you what the wiki beat or what it cost. Your pilot is the evidence you have, and it doesn't yet show a benefit.

I did this as a design review from your numbers. The semlethe modes are built for auditing an agent's memory folder, and you haven't given me one, so I didn't run its scripts.

## What your numbers say

- **70% of questions are single-document.** A good search index over the raw documents (chunked, with keyword plus embedding retrieval) should handle these well. A wiki adds a summarization step between the question and the contract clause, which is a risk, not a gain. For "what is the notice period in supplier X's contract?", the agent needs the clause text, not a paraphrase.
- **30% need several documents.** This is the only place a wiki has a clear advantage: it pre-computes cross-document links. But 15 of 50 questions gives a 95% interval of roughly 19% to 43%, so you don't yet know how big that slice is.
- **The wiki is about 2.1× the source size** (5.1 MB from 2.4 MB). At full scale that is roughly 1 GB of pages, which an answering agent can't load or index, so it still needs search. The wiki adds a navigation layer on top of the search problem.
- **The pilot covers 0.5% of the corpus** (200 of 40,000 documents). A random staff question has about a 0.5% chance of having its answer in the pilot set, so the pilot cannot tell you how well the wiki answers your questions. This is the biggest gap in the current evidence.
- **Cost:** $4,000 is about $0.10 per document. You haven't given the pilot's actual spend, so the $40-per-session figure is an estimate. Each session covers about 400 documents, around 4.8 MB, or very roughly 1.2 million tokens of source text per session before any rewriting. Check the real pilot usage before trusting the $40.
- **Risks the pilot doesn't measure:** errors written into wiki pages that no source check catches, staleness when documents change, and 100 parallel sessions writing duplicate entity pages (for example, one "Supplier X" page edited by many sessions).

## Plan

**Stage 0: baseline, about 1 to 2 days, low cost.** Build hybrid search over the raw documents (chunks, BM25 plus embeddings). Turn the 50 staff questions into a labeled set with gold answers and the source documents that contain them, and expand it to about 200 questions. Include multi-document questions deliberately, by pairing documents that share an entity (a contract and an invoice for the same supplier). Random sampling won't give you enough of them.

**Stage 1: fair wiki test, about $200.** Choose a 2,000-document slice (5% of the corpus, about 5 sessions at your rate). Build the wiki on that slice and test three arms on the labeled questions that fall in it:
- A: search over raw documents only
- B: wiki only
- C: search plus wiki

Measure accuracy separately for single-document and multi-document questions, the number of tokens read per answer, and the error rate of factual claims, checked against sources (sample about 100 claims).

**Decision rules, set before you run it:**
- Go to the full build only if arm C beats arm A by at least 10 percentage points on multi-document questions, with a confidence interval that excludes zero, and the wiki's factual error rate is under about 2%.
- If arm C is not better than arm A on multi-document questions, stop. Put the budget into better search, reranking, and document metadata instead.
- If the wiki helps only on multi-document questions, build a narrow wiki for those topics rather than all 40,000 documents.

**Stage 2 (only if Stage 1 passes):** Scale in batches of about 5,000 documents, with a dedupe step for entity pages, a source link and quoted passage on every claim, and a re-index process for changed documents. Keep a review budget for ongoing accuracy checks.

## Other notes

- Ask for the pilot's actual token counts and spend. That will fix the cost per session and the cost per answer.
- If you share the pilot wiki folder and the transcripts, I can run the semlethe audit on it: the memory-store checks on the wiki and the evidence check against the source documents. That would give a concrete read on the error-rate question.
