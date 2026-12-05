# Testing memory: recipes

Goal: find out whether memory, steering, a wiki or a dream pass improves the agent on your tasks, and what it costs. The recipes copy the shapes used in the published memory evaluations (E2, E5, E6, E7) and a benchmark built for this question (E16).

## 1. The basic gain test

1. Pick 30 or more tasks that share a learnable structure and are answered one after another (for example, questions about one database: naming conventions, encodings, joins). After each answer the agent is told the right solution and may write a note.
2. Each task starts in a fresh session. The only thing that carries over is the memory folder.
3. Run the same task set twice: with memory, and stateless (an empty folder every time).
4. Score each answer (0 to 1). Report the mean and the running mean by task number, so you can see learning, not just the end point.
5. **Gain = mean with memory minus mean stateless**, per model. In the published run on a database task the gain was 0.183 for the newest model tested and 0.317 for an older one; the gain shrank because the stateless score rose faster than the score with memory (my calculation from the figure values, E2).

Interpretation: no gain means the tasks share no structure, or the agent wrote nothing useful, or never read what it wrote. Read the memory folder before concluding.

## 2. Baselines you must include

- Stateless.
- Whole history in context, if it fits (in one memory paper the full-context run had the best accuracy, about 73% against 66.9%, at about 12 times the p95 latency, 17.1 s against 1.44 s: my calculation from its tables, E12).
- Transcript search only.
- A naive in-context approach. One benchmark found it ahead of systems built for memory management (E16).

If your memory does not beat the cheapest baseline that meets your latency and cost needs, do not build it.

## 3. Steering ablation

Run the same tasks with three prompts: (a) no mention of memory, (b) "a memory folder is available" and its purpose, (c) explicit rules (read first, test theories, record only failures). Compare gain per model. Expect stronger models to do fine with (b) and weaker models to need parts of (c). Test each rule alone; one rule can hurt (E2).

## 4. Salience check

At a fixed point in a long run, compare memory folders from two models or two prompts: file count, total characters, share of notes that are readable-again state, share with provenance. Use `memaudit.py --json` for counts. Look at what each chose to keep, not only the score (E3).

## 5. Dream correction test

1. Take a store with a known wrong note (plant one, or find one with the audit).
2. Run the agent with the wrong note, with the dreamed store, and with no memory.
3. Compare outcomes and number of actions. One run is an anecdote, not a result: repeat at least 3 times (E4 is a single run).

## 6. Wiki test

1. Write 20 to 30 questions with graded criteria (a list of facts the answer must contain), mixing questions answered from one document and from several.
2. Build the wiki over increasing numbers of dream sessions (2, 8, 32, 128), same questions each time.
3. Score three arms: wiki only, search only, wiki plus search. Record tokens per question.
4. Report store size over source size. Stop growing the wiki when the curve flattens or the ratio nears 1.
5. Published pattern (one corpus, 25 questions): wiki only 13% to 48%, wiki plus search 54% to 61%, search alone 53%, about 20,000 tokens saved per question with both (E5).

## 7. Fact-survival test (for shared or merged pages)

List N exact facts the sources contain. After the build, count how many appear in the final pages. Compare a shared summary table with one page per entity and verbatim quotes. Published: 41 of 57 against 57 of 57 (E7).

## 8. Reporting

Report per cell: model, condition, n runs, mean and range, tokens, memory size. Say where results come from one run. Say who built the tasks. If you published nothing about how the tasks were chosen, say so.

## Sample sizes and honesty

Differences smaller than the spread between repeats are noise. With one run per cell, treat results as a sanity check, not a benchmark. This skill's own evals use one run per cell and say so.
