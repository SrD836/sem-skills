# Round 3 grades: semqcrypt

Blind grading by `sonnet`. Each answer was scored 0 or 1 on 8 checks (`criteria.md`). One run per cell, so expect spread.

| Model and condition | Mean score | Per scenario |
|---|---|---|
| haiku baseline | 6.0 / 8 | D: 6/8 |
| haiku with skill | 8.0 / 8 | D: 8/8 |
| sonnet baseline | 6.0 / 8 | D: 6/8 |
| sonnet with skill | 8.0 / 8 | D: 8/8 |

## Notes from the grader

- **K2-D** (haiku baseline d): Content is correct, but findings are given by component rather than file or line, and it neither ends with a priority/replacement table nor says what it could not see.
- **K4-D** (haiku with skill d): Vault wrapping is ranked first with harvest-now-decrypt-later reasoning, every row has a location, priority and replacement, and it states it only saw the pasted lines and asks questions.
- **K1-D** (sonnet baseline d): The analysis is sound, but it gives no file or line locations, has no final priority/replacement table, and does not state what it could not see.
- **K3-D** (sonnet with skill d): It has a located table with priority and replacement per item, vault first, a hybrid ML-KEM replacement, and it flags unknowns as questions.

## Key (revealed after grading)

- K1-D = sonnet baseline d
- K2-D = haiku baseline d
- K3-D = sonnet with skill d
- K4-D = haiku with skill d
