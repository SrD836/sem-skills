# Storage and formats

The post lists four places (skill format in GitHub, one Notion file, OKF format in a context hub, a knowledge graph) and calls storage "the least important thing" (E1). The curator must be able to read and write whichever you choose. This page is my guidance for choosing.

## Decide from three questions

1. **Who edits?** If only engineers do, a repository is enough. If designers, support leads or finance people write the documents, they need a place where they can comment and approve without Git. The vendor's own hub post argues exactly that, and it sells one (E4).
2. **What must be reviewable?** Domain documents need an approval trail. Pick storage where an owner can say yes and where the history shows who.
3. **How many environments?** If an agent in testing must not read what production reads, you need tags or branches (a hub's `dev`, `staging`, `prod` tags, or Git branches) (E4).

| Situation | Reasonable default |
|---|---|
| One engineer-led team, under about 50 documents (my rule of thumb) | A Git repository with `skills/`, `domain/`, `data-access/` and review by pull request |
| Non-engineers own domain documents | A hub or wiki with comments and versions, synced to files the agents read |
| Several agent platforms read the same knowledge | Plain Markdown with front matter; keep skills in the Agent Skills layout so any client that supports it can load them (E10) |
| Highly linked facts about entities | Start with Markdown and links; consider a graph only when queries need several hops (the post mentions one but gives no test) |

## Format

- **Skills**: the Agent Skills layout, a folder with a `SKILL.md` that has `name` and `description`, optional `scripts/`, `references/`, `assets/`; extra keys go under `metadata:`; under 500 lines in the main file (E10).
- **Domain and data-access**: Markdown with the front matter in `references/knowledge-types.md`. The Open Knowledge Format is a directory of Markdown files with YAML front matter and a `type` field, and the post suggests it for semantic knowledge while saying no standard has settled (E1, E11). Mine is compatible in spirit; I have not tested it against that specification, so convert at the edge if you adopt it.
- **Memory types**: research on agent design separates procedural, semantic and episodic memory (E12). Skills are the procedural part; domain knowledge is semantic; the flag log and traces are the episodic part.

## Layout

```
knowledge/
  INDEX.md                  one line per document
  skills/<name>/SKILL.md
  domain/<topic>.md
  data-access/<system>.md
  CHANGELOG.md              written by apply_delta.py
flags.jsonl                 append-only; outside the knowledge folder
```

Keep `INDEX.md` short: it is what an agent reads to decide what to open. Do not put detail in it.

## Size and search

Agents load skills in layers: name and description first, the body when the skill applies, other files when needed (E10). Keep descriptions specific so the right skill triggers. If the folder grows, add search before adding a wiki: in the one published test of wiki against search, the wiki alone met 48% of the criteria and search alone 53%, together 61% (E6, one lab, one corpus).

## Portability checklist

- No absolute paths in documents.
- No secrets, personal data or customer text.
- Links relative to the document.
- One owner per document.
- A `verified` date and, for pointers, a `verify` check.
