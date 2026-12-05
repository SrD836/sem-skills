# The three kinds of knowledge, and what is not knowledge

Use this to sort what an agent needed on a task. The three kinds come from the post that named the idea (E1); the tests and the templates are mine.

## The sorting test (ask in this order)

1. **Is it a number or a fact that is read from a system and changes?** It is context. Fetch it at run time. If the agent needs to know where it lives and how to read it, that is a *data-access pointer* (kind 3), not a copy of the value.
2. **Does it say how to do a task the company's way** (steps, a template, a style, a checklist, a script)? It is a **skill** (kind 1).
3. **Does it say what something means or what the rule is** (a definition, a policy, a fact about a product, a customer, a competitor), and is it stable for months? It is **domain knowledge** (kind 2).
4. **Is it an opinion, a one-off decision or a story about what happened?** It is not knowledge. Leave it in a log or drop it.

If an item fits two kinds, split it. "Revenue is recognised monthly and the number lives in table X" is a definition (domain) plus a pointer (data-access).

| Kind | Answers | Changes | Typical owner | Check that it still holds |
|---|---|---|---|---|
| Skill | How do we do this here? | When the way of working changes | The person who does the job | Run the task and compare with a past good result |
| Domain | What does this mean here? | Rarely; when policy changes | The policy owner (finance, legal, product) | Compare with the policy or contract it was written from |
| Data-access | Where is the current data and how do I read it? | When systems, tables or columns change | The team that runs the system | A `verify:` step: a dry-run query, an API call that returns one row |
| Context (not stored as knowledge) | What is true right now? | Every run | The system of record | Not needed: it is fetched live |

## Signs a document is in the wrong kind

- A domain document with "currently", "as of", "this quarter" or an amount of money: it will go stale. Move the number to a pointer.
- A skill that defines a business term: put the definition in domain and link to it, so there is one definition.
- A data-access document that holds the data itself: keep the pointer and the query, drop the data.
- Two documents with the same `defines:` value: one definition must win; the other is deprecated with `replaced_by`.

## Templates

Front matter in a domain or data-access document (plain "key: value" lines between two `---` lines):

```
---
type: domain
owner: finance-lead
source: Finance policy FP-12, section 3
verified: 2026-12-04
review_after: 2027-03-04
defines: ARR
---
```

For a data-access document, add `verify:` (the check) and keep the query in a code block:

```
---
type: data-access
owner: data-platform
source: BigQuery project acme-finance, dataset finance
verified: 2026-12-04
verify: dry run of the query below returns rows
---
```

In a skill the same facts go under `metadata:` so the file stays valid in the Agent Skills format (E10):

```
---
name: revenue-report
description: Build the monthly revenue report in Acme style. Use when asked for the revenue report.
metadata:
  owner: finance-ops
  verified: 2026-12-04
---
```

## What to write down first (extraction from people)

Much of this is not written anywhere; the post says procedures were often "passed coworker to coworker" (E1), and the old observation that people know more than they can tell (E14) explains why a first draft is always incomplete. A working order:

1. Ask the person who does the job to run one real task aloud. Record every place they look and every rule they apply.
2. Turn what they did into a skill with numbered steps, and each rule they used into one domain sentence with its source.
3. List every system they touched and write one pointer per system.
4. Give the draft to the agent on a past task (the drill). What it flags is the next thing to write.

Stop when the drill raises no blocking flags. Do not try to document everything first: the loop exists to find the rest (E1).
