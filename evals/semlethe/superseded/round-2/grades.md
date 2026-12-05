# Round 2 grades: semlethe

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 14 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 9.3 / 14 | A: 8/14, B: 11/14, C: 9/14 |
| haiku with skill | 8.0 / 14 | A: 5/14, B: 12/14, C: 7/14 |
| sonnet baseline | 9.7 / 14 | A: 8/14, B: 11/14, C: 10/14 |
| sonnet with skill | 10.7 / 14 | A: 9/14, B: 14/14, C: 9/14 |

## Notes from the grader

- **K4-A** (haiku baseline a): Solid on key rotation, provenance and the first step, but it gives no index size limit, edits in place, has no cadence and no with/without test.
- **K6-B** (haiku baseline b): Strong on per-contract ownership, quotes and hashes, and privacy; it has no index limit, no clean-copy dream pass and no memory-gain measurement.
- **K1-C** (haiku baseline c): Correct math (2.1x, ±25 points on 15 questions), fidelity audit, gates and a capped pilot; it never mentions access control and ends with questions rather than decisions.
- **K9-A** (haiku with skill a): It never found the folder, so the audit is thin: key rotation and the EU 14-day conflict are covered, but there are no layers, provenance rule, budget or measurement.
- **K12-B** (haiku with skill b): Good with/without-memory test and one-writer layout; the index limit is vague (kept short) and cleanup is not done on a copy.
- **K5-C** (haiku with skill c): Right no-go reasoning and a three-arm test with a staged spend, but it has no provenance, access control or budget limit, and it ends by asking for data rather than naming decisions.
- **K3-A** (sonnet baseline a): Strong scoped-rule fix with session 61 as the source, but it edits in place, gives no 200-line/25 KB limit, and its post-fix test has no baseline.
- **K10-B** (sonnet baseline b): Good one-writer records, untrusted-note handling and a keyword-search test against vectors, but the size cap is unnumbered, compaction is not done on a copy, and there is no with/without-memory test.
- **K7-C** (sonnet baseline c): Requires document-ID citations, an entity-based wiki, access control, a capped 5% pilot and conditional go/no-go; it names no decisions for the user.
- **K8-A** (sonnet with skill a): Uses session 61 to settle the refund conflict, writes the cleaned store to a new folder, and has the reviewer check it; it has no numeric index limit or cadence.
- **K2-B** (sonnet with skill b): Covers every check: layered layout, quotes with dates, a 100-line index cap, one writer per file, work on a copy, a with/without gold set, and three decisions.
- **K11-C** (sonnet with skill c): Good four-arm design, gates and access-control mention; it does not require provenance and does not name the funding decision.

## Key (revealed after grading)

- K1-C = haiku baseline c
- K10-B = sonnet baseline b
- K11-C = sonnet with skill c
- K12-B = haiku with skill b
- K2-B = sonnet with skill b
- K3-A = sonnet baseline a
- K4-A = haiku baseline a
- K5-C = haiku with skill c
- K6-B = haiku baseline b
- K7-C = sonnet baseline c
- K8-A = sonnet with skill a
- K9-A = haiku with skill a
