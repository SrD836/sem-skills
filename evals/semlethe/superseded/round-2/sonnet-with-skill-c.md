# Verdict: no-go on the full build as planned. Go on a gated test.

## Why not build it now

**1. The wiki is bigger than the source.**
- The pilot turned 2.4 MB into 5.1 MB, a 2.1x expansion.
- At full scale that is roughly 1 GB of wiki over 480 MB of documents.
- The answering agent can't read a wiki that size, so it would need its own search index. You would be searching a paraphrase of the documents instead of the documents.

**2. About 70% of questions don't need it.**
- A question like "notice period in supplier X's contract" is answered by finding the right document and reading one clause.
- A wiki adds a failure mode here. Paraphrasing can drop or alter a figure, and the page can go stale when the contract changes.
- Plain retrieval over the originals is cheaper, can be cited verbatim, and can't drift.

**3. The wiki only has a chance on the 30% multi-document questions, and the plan is weak there.**
- With 100 sessions of about 400 documents each, the sessions run separately. The cross-document links the wiki depends on would have to cross session boundaries.
- The plan doesn't say how those links get made. Without that, the main benefit is the part most likely to be missing.

**4. The budget is probably underestimated.**
- $4,000 is $40 × 100 sessions.
- Each session would read about 4.8 MB and write about 10 MB of pages, which is around 2.5 million output tokens.
- That is unlikely to fit in $40. Measure the real cost per MB from the pilot before trusting the figure.
- Keeping the wiki current as documents change is a recurring cost the plan doesn't include.

**5. The manager's evidence doesn't match your case.**
- Lab reports about wikis mostly describe agents keeping notes on their own work.
- That is not the same as a static company archive being queried by staff.
- Treat the claim as a hypothesis to test.

**6. Access control.**
- A wiki that merges content from many documents can expose HR, legal or finance material to people who can't open the originals.
- Settle this before building anything.

## What to do next

**Step 1: Build a stronger baseline (days, small cost).**
- Chunked hybrid search (keyword plus embeddings) over the raw documents.
- A cheap metadata pass per document: entity (supplier, team), document type, dates, key fields. This costs far less than a wiki and supports multi-document questions through entity lookup.

**Step 2: Build a bigger question set.**
- 50 questions is too few. Only about 15 are multi-document, so any difference is noise.
- Aim for at least 150 questions, with 80 or more multi-document.
- Label each question as single-document or multi-document, and record the source documents for the right answer.
- Hold out a third of them and don't use them while building anything.

**Step 3: Run the comparison on a 2,000-document slice.**
- The slice should contain the source documents for your test questions.
- Keep the same answering agent and the same instructions in every arm. Only the knowledge source changes.

| Arm | Knowledge source |
|---|---|
| A | Raw search only |
| B | Raw search plus the metadata and entity index |
| C | Wiki only |
| D | Wiki plus raw search |

- Build the wiki with one session design, with explicit cross-document linking by entity.
- Record the actual cost per MB.

**Step 4: Score each arm.**
- Accuracy, split by single-document and multi-document.
- Whether the answer cites the correct source document.
- Confident-wrong rate. This matters more than plain accuracy for a staff-facing agent.
- Cost per question and latency.
- A staleness check: change 20 documents and see which arms notice.

**Step 5: Decision gates.**
- Build the wiki at full scale only if D beats B by a clear margin on multi-document questions. As a starting threshold, use 10 points or more, a gap larger than the confidence interval.
- The wiki must also not raise the confident-wrong rate on single-document questions.
- The projected full cost, including refresh, must be acceptable.
- If B is close to D, ship B. It costs a fraction as much and is easier to maintain.
- If the wiki wins only some question types, build it only for those, such as supplier and contract families.

**Step 6: Settle access control and refresh before scaling.**
- Decide how page permissions follow the source documents.
- Decide how pages are rebuilt when documents change.

I didn't run any audit or dream tooling, because you gave no memory-store folder or transcripts. If you later build the wiki and want it checked for lost facts or unverified claims, send me the folder and I'll audit it.
