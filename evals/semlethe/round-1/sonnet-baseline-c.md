# Recommendation: no-go on the full build, go on a gated experiment

Don't commit the $4,000 yet. Spend about 5% of it to find out whether the wiki beats plain search over the documents. Your pilot shows the wiki is feasible. It doesn't show the wiki is useful.

## Reasoning with your numbers

1. **The wiki doesn't compress anything.** The pilot turned 2.4 MB of documents into 5.1 MB of pages, about 2.1x. Scaled to 480 MB, that is roughly 1 GB of wiki, twice the size of the source. The answering agent still can't read it all, so it would need search over the wiki. You would be building a second corpus that needs its own retrieval, and it may be harder to search than the originals.

2. **70% of your questions don't need a wiki.** A question like "what is the notice period in supplier X's contract?" is solved by finding the right document and reading it. Hybrid retrieval (keyword plus embeddings) does this well and is cheap. A wiki page adds a summarization step, and a summary can drop or distort an exact clause. For contract terms, a wrong answer that sounds confident is worse than a slow one.

3. **The wiki could only help the other 30%.** That is about 15 of your 50 sampled questions. Even a large gain there, such as 20 points, moves overall accuracy by only about 6 points. That has to justify the cost and the risks below.

4. **The budget looks tight.** $4,000 over 40,000 documents is $0.10 per document. Each session covers about 400 documents, roughly 4.8 MB of input, and at your pilot's ratio would write about 10 MB of pages. That is a lot of output tokens for $40, and linking pages across sessions needs extra reading. Tell me what the pilot actually cost. If scaling it 200x exceeds $4,000, the plan fails before quality matters.

5. **There are costs the plan doesn't mention.**
   - **Staleness:** documents change, and the wiki then silently lies. Someone has to pay to re-run it.
   - **Access control:** a page that merges several documents can leak content to staff who can't see some of the sources.
   - **Verification:** you need to check answers against the originals, so the wiki must cite them.

6. **Your manager's evidence doesn't transfer.** Lab reports about wikis mostly describe an agent building notes for its own working context, often over code or a narrow domain. They aren't evidence for exact-fact questions over 40,000 heterogeneous company documents. Treat the claim as a hypothesis to test on your own questions.

## Plan

**Step 1: Build a proper test set (about 1 week).**
- Expand from 50 to 150–200 real questions. With 15 multi-document questions, any difference you measure is noise.
- For each question, record a gold answer and the exact source documents. Keep the 70/30 split.
- Keep at least 50 multi-document questions, since that is where the wiki could win.

**Step 2: Build the baseline first (a few days, low cost).**
- Build an agent with search over the raw documents, using keyword plus embedding retrieval, and ask it to cite sources.
- Score it on the test set. If it already gets 90% or more on single-document questions, that confirms the wiki isn't needed for them.

**Step 3: Run a representative pilot, not another random 200 documents.**
- 200 random documents out of 40,000 almost never contain the document sets your multi-document questions need, and a corpus that small is too easy to search.
- Pick about 2,000–4,000 documents. Include every document your test questions depend on, and fill the rest with realistic distractors, such as other contracts from the same suppliers.
- Build the wiki on that slice with the same process you would use at full scale. Record the cost, the time, and the size.

**Step 4: Compare three setups on the same questions.**
- A: raw search only.
- B: wiki only.
- C: wiki plus raw search, with the agent required to confirm answers against the source document.
- Measure these per setup: answer correctness (graded against the gold answers, with a human checking the disagreements), whether the citation is right, cost per query, and latency. Report the single-document and multi-document results separately.

**Step 5: Decide with thresholds agreed in advance.**
- **Go on the full build** if C or B beats A by at least 10 points on multi-document questions, doesn't lose on single-document questions, and the extrapolated full cost fits the budget. Go in stages: 10 sessions, re-measure, then continue.
- **Go on a cheaper variant** if A is already close. Two options:
  - Extract structured fields at ingest, such as party, notice period, term and renewal date, into a table or per-document summary. This directly serves the "notice period in supplier X's contract" kind of question.
  - Build wiki pages only for the entities that multi-document questions revolve around, such as one hub page per supplier or project, linking to the sources.
- **No-go** if the wiki doesn't clearly beat search.

**Step 6: Before any full run, settle the operating questions.**
- Decide how documents get re-processed when they change.
- Decide how permissions carry into wiki pages.
- Require every wiki claim to link back to its source document.

## What I need from you
- The actual pilot cost and time.
- Which of the 50 questions the pilot wiki answered correctly. This is the quickest evidence you have today, and you can get it in an afternoon.
