**Verdict: no-go on the full build as proposed. Conditional go on a capped pilot that tests whether the wiki beats plain search on your own questions.**

*Mode: Decide (a plan for building a map over documents).*

## Your numbers

| Quantity | Value | Source |
|---|---|---|
| Corpus | 480 MB (40,000 × 12 KB) | Your figures |
| Pilot sources | 2.4 MB (200 docs) | Your figures |
| Pilot wiki | 5.1 MB | Your figures |
| Wiki-to-source ratio | **2.1×** (5.1 ÷ 2.4) | My arithmetic |
| Projected full wiki | **~1,020 MB (~1 GB)** | My estimate: linear scaling from the pilot |
| Budget | 100 sessions × $40 = **$4,000** (~$0.10 per document) | Your figures, my arithmetic |
| Questions needing one document | ~70% | Your sample of 50 |
| Questions needing several documents | ~30% | Your sample of 50 |

## Reasoning

1. **The map is bigger than the territory.** A wiki at 2.1× its sources abstracts nothing. It duplicates the documents and adds a second copy you must keep current. In a published case, a wiki that grew to 1.77× its sources added nothing (E6). Yours is worse, and it will grow to about 1 GB.

2. **The wiki helps where you need it least.** Published results show a wiki beat search on questions that needed several documents (about 14 points in one test, E6), but added nothing on single-document questions (E6). Your 70% are single-document questions, such as "what is the notice period in supplier X's contract?". Search answers those directly from the source. A wiki page is a summary, and a summary can drop the exact number or clause you need. For facts like that, the source text is safer.

3. **The 30% is where the wiki could pay off.** Only about 30% of questions may justify a map. That is the subset to test, not the whole corpus.

4. **Your evidence does not yet show the wiki works.** Your 70/30 split shows what questions look like. It does not show any answer quality. You have not measured whether agents answer better with the wiki than with search over the raw documents. That is the number that decides this.

5. **The $40-per-session figure needs checking.** Each session would read about 400 documents, roughly 4.8 MB, which is about 1.2M input tokens (my estimate, at about 4 characters per token). It would also write about 10 MB of wiki, which is about 2.5M output tokens (my estimate). I cannot confirm that $40 covers that. Check it against your provider's price sheet before you rely on the $4,000 total.

6. **Documents change, and the wiki does not update itself.** Notice periods and supplier terms get revised. Every change means a re-dream of the affected pages, which costs more money. Nothing in your plan covers this.

7. **"AI labs report wikis help" does not transfer to your case.** Those results come from the labs' own tasks, corpora and runs, usually one run each. They are a reason to test, not a reason to spend.

## Plan

**Step 0 (this week, near-zero cost): build the baseline.** Set up search over the raw documents: keyword search (BM25) plus embeddings, returning passages with document IDs. This is probably the strongest cheap option. Measure it.

**Step 1: write a graded test set before any build.** Take 150 real questions, with about 100 single-document and 50 multi-document. For each, write the gold answer, the source document IDs and the exact terms that must appear. Keep these out of the build. Include some questions whose answers changed recently, so you can measure stale answers.

**Step 2: run four arms, three times each.**
- A: search only
- B: wiki only
- C: wiki plus search
- D: whole-document reading for the multi-document questions, if it fits in context, as a ceiling reference

Report the spread across the three runs. Report accuracy separately for single- and multi-document questions, plus stale-answer errors and cost per answer.

**Step 3: build a capped wiki pilot on the multi-document subset, not the corpus.** Pick the 2,000 documents (5% of the corpus) that the 30% questions touch most. Rules for the build:
- One page per entity (one contract or supplier per page), with one writer per page.
- Exact terms quoted word for word, each linked to its source document ID.
- Search kept beside the wiki, never replacing it.
- Every page records its source, a verbatim quote and the date it was last checked.
- Each build writes to a new store and is reviewed before answering agents use it.

**Step 4: set the gate and the cap before you start.** My suggested gate: the wiki-plus-search arm (C) beats search alone (A) on multi-document questions by at least 10 points, with no drop on single-document questions and no stale-answer increase. My suggested cap: 5–10% of the $4,000, roughly $200–400. The cap is my suggestion, not a measured figure. Tell me what the pilot's 200 documents actually cost, and I can turn that into a per-document price for the full estimate.

**Step 5: decide.** If the gate passes, scale the wiki to the multi-document subset, with a cost ceiling and a re-dream rule for changed documents. If it fails, ship search alone.

**What would make me drop the wiki altogether:** search alone matches arm C on your graded set, or the wiki's stale-answer rate is higher than search's.

## Not checked

- I did not measure anything. All figures come from your message, plus my arithmetic and estimates marked above.
- I did not reopen the evidence file this skill cites. Where I quote published results, I take them from the skill's text as written.
- I do not know your document update rate, your pilot's cost, or the sensitivity of the documents (access rules and personal data affect whether a wiki page can exist at all).

## Decisions that are yours

1. Approve the test set and the gate before any build money is spent.
2. Confirm the cap for the pilot.
3. Tell me the pilot's actual cost, and how often documents change.
4. Say who reviews the wiki pages, and whether any documents are restricted and must not get a summary page.

Next step I can take: draft the graded question template and the search baseline setup, so the test runs before any wiki is built.
