# Recommendation: no-go on the full build, go on a gated test

I wouldn't spend the $4,000 yet. The money isn't the main risk. Your pilot doesn't show that the wiki helps, and one of its numbers points the wrong way.

## Reasoning with your numbers

1. **The wiki is bigger than the source.** The pilot turned 2.4 MB into 5.1 MB, about 2.1x. Scaled up, 480 MB of documents would become roughly 1 GB of wiki. That is about 250M tokens, assuming roughly 4 characters per token. A wiki is supposed to condense a corpus into something easier to use. This one would be twice the size of what it summarizes. It would still need search to navigate, so you would have swapped one search problem for a larger one.

2. **70% of your questions don't need a wiki.** A question like "what is the notice period in supplier X's contract?" is answered by finding the right 12 KB document (about 3,000 tokens) and reading it. That fits easily in an agent's context. A wiki adds a paraphrase between the agent and the source. For exact facts like clauses, dates and amounts, a paraphrase can only introduce errors. Search over the raw documents is the strong baseline here.

3. **The 30% multi-document questions are the only real case for a wiki, and the pilot can't test them.** 200 documents is 0.5% of the corpus. Documents that need combining, like a supplier's contract, amendments and invoices, are mostly missing from a random 200. Only about 15 of your 50 sample questions are multi-document. At that size the uncertainty is wide (70% is roughly ±13 points). The pilot also reports no accuracy number for the wiki, only its size.

4. **"AI labs report that wikis make agents much better" isn't evidence about your corpus.** Those results come from different setups, such as agent memory or code, and different questions. Your manager hasn't said which reports they mean, so ask for them. Even if the reports are accurate, the question is whether a wiki beats good retrieval on your documents.

5. **Risks the plan doesn't mention:**
   - **Staleness.** Staff will keep updating the documents, and a generated wiki goes out of date silently.
   - **Hallucinated synthesis.** Errors in pages the agent trusts are hard to spot.
   - **Access control.** If a page merges documents with different permissions, it can leak restricted content.
   - **Provenance.** Without citations back to document IDs, nobody can verify an answer.
   - **Budget.** $40 per session to write about 10 MB of wiki looks optimistic. Check what the pilot actually cost per MB and extrapolate before approving anything.

## Plan

**Step 1: Build the baseline (about 1–2 weeks, minimal cost).**
Set up an agent that uses hybrid search (keyword plus embeddings) over the raw documents, reads whole documents, and cites document IDs. This is the thing the wiki has to beat. It may already handle 70% or more of your questions.

**Step 2: Build a proper test set.**
Aim for 150–200 questions with verified answers and source documents. Draw them from real staff questions. Include at least 60 multi-document questions, since that's where the wiki could win. Have domain staff write the ground truth.

**Step 3: Run a scaled-down wiki test (about $150–$300).**
- Choose a subset of about 2,000 documents (5%) that is closed under your questions. For example, take all documents for a set of suppliers or departments, so the multi-document questions have their sources present.
- Build the wiki on that subset under tighter rules: pages must be compact (target well under 25% of source size), every claim cites document IDs, and pages are organized around entities and topics instead of one page per document.
- Compare three arms on the same questions:
  - **A:** raw search only.
  - **B:** wiki only.
  - **C:** wiki as a navigation aid, with the agent verifying against the raw documents.
- Measure answer accuracy, citation correctness, cost and latency per question, and the rate of wiki pages with factual errors (spot-check about 100 claims).

**Step 4: Decide with thresholds set beforehand.**
- **Go** if arm B or C beats A by at least 10 points on multi-document questions, doesn't lose on single-document ones, and the wiki error rate is low (say under 2% of checked claims). Then fund the full build in stages. Run 10 sessions first, re-measure, and continue only if the gain holds.
- **No-go** if A is within a few points of B or C. Put the money into retrieval quality instead.

**Step 5: Try the cheaper option for multi-document questions in parallel.**
Many "combine several documents" questions are really queries over structured fields, such as "which suppliers have a notice period over 90 days?" Having a model extract fields (party, dates, terms, amounts) into a table, with each row linked to its source document, is far cheaper than a prose wiki. It is also easier to verify and refresh. If it handles most of your 30%, you may not need the wiki at all.

## What to tell your manager

The idea might work, but the pilot didn't test it. The wiki doubled the corpus instead of condensing it, and 70% of the questions are served well by plain search. A test costing about 5% of the budget will say within a few weeks whether the other $4,000 is worth spending.
