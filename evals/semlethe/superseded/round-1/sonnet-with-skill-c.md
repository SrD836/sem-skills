# Go or no-go: wiki built from the 40,000 documents

**No-go on the full build as planned. Go on a small gated experiment** that costs a small fraction of the $4,000 and decides the rest with data.

## Reasoning with your numbers

1. **The wiki is bigger than the source.** Your pilot turned 2.4 MB into 5.1 MB, a ratio of about 2.1x. At full scale that is roughly 480 MB of documents becoming about 1 GB of wiki, or around 250M tokens of output. It is not a compact index. The answering agent still has to search a corpus twice the size of the original, so you gain no simplicity, and you take on the lossy rewriting.

2. **The budget probably doesn't fit.** The full run is 200x the pilot (40,000 / 200). The key unknown is what the pilot cost. Multiply that by 200. If the pilot cost more than about $20, the plan is over $4,000 before any retries. Writing about 1 GB of output in 100 sessions also means about 10 MB per session. I would not assume one $40 session can do that, so check it.

3. **70% of your questions don't need a wiki.** "What is the notice period in supplier X's contract?" is a lookup. Good search over the original documents answers it exactly. A wiki page can only match that, or get it wrong through paraphrase, a merged entity, or a stale value. For this class the wiki adds risk and no benefit.

4. **Only the 30% multi-document questions could benefit.** That is about 15 of your 50 questions. Whether synthesis pages help on those is an open question. 15 questions is too few to measure it: a 70% vs 85% difference there is well within noise.

5. **"AI labs report wikis help" is not evidence about your corpus.** Those results come from other tasks and other document types, and they usually compare against weak baselines. Nobody has compared wiki against *good retrieval over your documents* on *your questions*. Your manager's claim is a reason to test, not a reason to commit $4,000.

6. **Three costs the plan doesn't mention:**
   - **Freshness.** When a contract changes, which wiki pages are rewritten, and who catches the ones that aren't?
   - **Access control.** A page that blends several documents can leak restricted content to staff who couldn't open the sources.
   - **Provenance.** If staff can't trace an answer back to the source document, they won't trust it for contracts.

7. **One check on the pilot.** Were the documents needed by your 50 questions inside the 200 pilot documents? If not, the pilot can't tell you anything about answer quality, and the experiment below must fix that first.

## Plan: test before spending the budget

**Step 1: Build the evaluation set (about 1 week, near-zero model cost)**
- Collect 150–200 real staff questions, each with a gold answer and the source document(s).
- Include four kinds: exact lookups, multi-document questions, questions with no answer in the documents, and questions whose source document changed recently.
- Hold out a third of them. Do not use them while building anything.

**Step 2: Build the baseline first**
- Arm A: an agent with good retrieval over the raw documents (keyword + embedding search, document-level citations). This is cheap and is what the wiki must beat.

**Step 3: Build the wiki arms on a pilot corpus that actually contains the answers**
- Pilot corpus: all documents needed by the evaluation set plus distractors, about 1,000–2,000 documents. This is 2.5–5% of the full corpus.
- Arm B: wiki only, as your manager proposes.
- Arm C: wiki plus raw documents, where pages link to sources and the agent must cite the source before answering.
- Record the real cost per MB of documents here. Multiply by the corpus size to get the true full-run cost, and stop if it exceeds budget.

**Step 4: Score blind**
- Score correctness separately for single-document and multi-document questions, and report both.
- Also record these:
  - wrong-value errors that appear in the wiki but not in the source
  - citation accuracy
  - correct "not found" answers
  - cost and latency per question
- Use two human graders on a sample, or an LLM judge you have validated against humans.

**Step 5: Decision rules, written down before you run anything**
- Build the full wiki only if Arm C beats Arm A by at least about 10 points on multi-document questions. It must also lose no more than about 2 points on single-document questions, and the projected full cost must fit the budget.
- If Arm B is worse than Arm A on single-document questions, drop wiki-only whatever else happens.
- If the gain is small, do not build the full wiki. Add targeted structured pages instead: per-entity summary tables for suppliers and contracts, or extracted fields such as parties, dates, and notice periods. These cost far less and address the multi-document cases directly.

**Step 6: If it passes, stage the spend**
- Run 10 sessions (about $400) on a representative slice, re-test, then scale.
- Design the refresh process: pages derived from changed documents are regenerated, and every page lists its source documents. Add the access-control check before launch.

## What to tell your manager

You are not saying the idea is wrong. You are saying the claim hasn't been tested against a strong retrieval baseline on your questions. A test of 2–5% of the budget gives a defensible answer in about 2–3 weeks. Skipping it risks $4,000 and a wiki that matches search on 70% of questions and introduces errors on some of them.

I used the skill's design and test modes together, since your question needed both. I didn't run an audit, because there is no memory folder to audit yet. Once you have a pilot wiki folder, I can audit it for lost facts, duplicates, and untraceable claims.
