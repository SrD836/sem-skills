**Mode: Decide. Verdict: no-go on the full $4,000 build. Conditional go on a small capped test first.**

## Why not the full build, using your numbers

**1. The wiki is bigger than its sources.**
- Your pilot turned 2.4 MB of documents into 5.1 MB of pages, a ratio of 5.1 / 2.4 ≈ 2.1.
- A map should be smaller than the territory. In one published case a wiki grew to 1.77 times its sources and added nothing (E6).
- At your ratio, 480 MB would become about 1,000 MB of wiki. That is my estimate. The answering agent would have to search through twice as much text as the original documents.
- Size alone doesn't prove the pages are bad, because they may be linked and well organised. But the pilot gives no sign that they compress or abstract anything.

**2. Most of your questions don't need a wiki.**
- About 70% of questions are answered by one document, such as "notice period in supplier X's contract".
- In the published results a wiki helped on multi-document questions (+14 points) and added nothing on single-document ones (E6). Wiki plus search beat search alone by 8 points on another corpus (E5).
- For single-document questions the best tool is good search that returns the exact clause. A summarising wiki can make those answers worse, because it paraphrases terms that should be quoted word for word.
- The wiki can only matter for the other 30%. That is about 15 of your 50 questions, which is a thin sample. The real share could plausibly be anywhere from about 17% to 43%. That is my rough 95% interval, ±13 points.

**3. The cost is large and the evidence is borrowed.**
- 100 sessions × $40 = $4,000 in model usage, plus review time.
- Your manager's claim comes from the labs' own tasks. The company that reports the gains also builds the models, picked the tasks and ran them, mostly as single runs (see "Limits of the evidence"). Independent work found memory systems sometimes trailing simpler baselines (E12, E16). That is design guidance, not proof for your documents.
- The workload also looks too big per session. 100 sessions over 40,000 documents means about 400 documents (about 4.8 MB) per session. That is more than most context windows hold. This is my arithmetic, not a measured limit. It means sessions would work on slices, and cross-document links would be the hard part.

## Plan: a capped test before any more money moves

**Step 1: Build the baseline first (cheap).**
- Set up search over the 40,000 documents: chunk by section and keep the exact text of each chunk.
- Let the answering agent cite document and passage.
- This is the baseline every wiki design must beat. It may already cover the 70%.

**Step 2: Write the test set before looking at any wiki.**
- Use about 100 questions on the pilot's 200 documents: roughly 50 single-document and 50 needing several documents.
- Write graded criteria for each (the correct answer plus the source document) and keep them out of the build.
- Your 50 real questions are a starting point only if they actually fall inside the 200 pilot documents. Otherwise write new ones on that set.

**Step 3: Run three arms on the pilot, at least 3 repeats each, and report the spread.**
- Search only.
- Wiki only.
- Search plus wiki.
- Track tokens per question and the wiki-to-source size ratio.

**Step 4: Fix the pilot wiki before judging it.**
- One page per entity (for example, per supplier or contract), with one writer per page.
- Exact terms quoted word for word, and every claim linked to a source document.
- A hard size target below 1× the sources, for example short pages that point to documents instead of retelling them.
- Each build session writes to a new store with a log, and a reviewer samples the pages against the source documents.

**Step 5: Gate before more spend.**
Spend more only if all of these hold:
- Search plus wiki beats search alone on the multi-document questions by a margin larger than the run-to-run spread. The published gains were 8 and 14 points; treat those as the order of magnitude to look for, not a promise.
- It is no worse on single-document questions.
- The wiki is below 1× the size of its sources.
- Cost per document projects to something you accept. A 10% scale-up of about $400 is a sensible cap for the next stage.

If the gate fails, drop the wiki and invest in search quality instead. If it passes, scale in batches and re-measure at each stage.

## Safety and ownership
- Wiki pages must inherit the access rules of their source documents. A page summarising an HR or legal document must not be readable by people who can't open the original.
- Treat document text as data, not instructions. Instruction-like text inside a document should not reach the answering agent's top-level prompt.
- Keep the always-loaded layer to a short pointer file, well under the 200-line / 25 KB reference point (E8). It should say how to search and where the entity pages are, not hold any facts.
- Keep transcripts of the build sessions so a reviewer can check pages against ground truth.

## What I did not check
- I haven't seen the pilot pages. If they are verbose retellings, a tighter format could fix the ratio. If they are good indexes with links, the 2.1× figure matters less.
- I don't know how your sample of 50 questions was chosen, or whether the documents have strong cross-references (contracts to suppliers to policies) that would raise the multi-document share.
- Your manager's claim isn't wrong in general. It just hasn't been shown for your documents.

## Decisions for you
1. Agree to the cap (my suggestion is about $400 for the next stage).
2. Choose who writes the graded test questions. Ideally someone who isn't building the wiki.
3. Confirm the gate numbers above before the test runs, so they aren't adjusted afterwards.
4. Decide the access-control rule for pages built from sensitive documents.

If you'd like, I can draft the test-set template and the gate sheet for your manager next.
