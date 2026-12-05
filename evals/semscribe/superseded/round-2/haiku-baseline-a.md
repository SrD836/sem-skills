**Short answer: don't adopt it yet. Keep the new prompt as a candidate and test it on new cases first.**

I tried to create the project folder and files, but the permission prompt was declined, so nothing is on disk. The full contents are below so you can save them. If you grant write access, I'll create them directly.

## Why not adopt yet

- **You tuned the prompt on those 12 cases.** The 10/12 score is optimistic. The cases you used to write the fix can't also be the test.
- **8 to 10 is two cases out of twelve.** That is within the noise of a sample this small. The guide's "keep it if the score went up" rule doesn't hold at this size.
- **The score hides which failures were fixed.** The invented delivery date and the stale invoice total are the costly errors, because clients see them. Check whether the new prompt fixed those specifically, not just the tone.

Using the candidate on live Fridays is low risk, because you review every draft anyway. Just don't call it the default until it has passed on cases it wasn't built from.

## What I'd set up (one job, no memory folder)

Skip the memory folder. The facts that go stale (invoice totals, delivery dates) must come from this week's source data, not from stored memory. Storing them is how last week's total got into an email. The "skill" is one rules file.

**Folder layout:**
```
friday-status/
  rules.md          the rules, pasted into both prompts
  check_draft.py    mechanical checks, no model needed
  facts/            one JSON per client, filled each Friday from source
  drafts/           generated emails
  cases/            failed cases, kept as regression tests
```

**`rules.md`**
```markdown
# Friday status email: the rules

## Hard rules (a draft that breaks one must not be sent)
1. Every money amount, date, and percentage comes from this week's facts file. Nothing from memory, last week, or a guess.
2. If a fact is missing from the facts file, write `[MISSING: what it is]` and stop there.
3. Never write "excited to share", "excited to", "thrilled to", "pleased to share", or "happy to share".
4. No `[MISSING` text may remain when the draft is sent.

## Style (human check)
5. Open with the most important fact of the week.
6. Body is 150 words or fewer.
7. Plain sentences, no marketing language.
8. One line per deliverable: name, status, date (only if in facts).
9. End with open items and anything the client must do.
```

**`check_draft.py`** (Python 3, no packages)
```python
#!/usr/bin/env python3
"""Usage: python check_draft.py facts/<client>.json drafts/<client>.txt
Exit 0 = no hard failures. Exit 1 = do not send. REVIEW lines: read them yourself."""
import json, re, sys

BANNED = ["excited to share", "excited to", "thrilled to", "pleased to share", "happy to share"]
PLACEHOLDER = "[MISSING"
MONEY_RE = re.compile(r"\$\s?\d[\d,]*(?:\.\d+)?")
DATE_RE = re.compile(
    r"\b(?:jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\.?\s+\d{1,2}(?:st|nd|rd|th)?(?:,?\s+\d{4})?"
    r"|\b\d{1,2}/\d{1,2}(?:/\d{2,4})?\b|\b\d{4}-\d{2}-\d{2}\b", re.IGNORECASE)
NUM_RE = re.compile(r"\d[\d,]*(?:\.\d+)?")

def norm(n): return n.replace(",", "").rstrip(".")

def main():
    facts_path, draft_path = sys.argv[1], sys.argv[2]
    with open(facts_path, encoding="utf-8") as f:
        facts_text = json.dumps(json.load(f), ensure_ascii=False)
    with open(draft_path, encoding="utf-8") as f:
        draft = f.read()
    known = {norm(n) for n in NUM_RE.findall(facts_text)}
    hard, review = [], []
    low = draft.lower()
    for p in BANNED:
        if p in low: hard.append(f"banned phrase: '{p}'")
    if PLACEHOLDER in draft: hard.append("placeholder left: [MISSING ...]")
    for m in MONEY_RE.findall(draft):
        if norm(m.replace("$", "").strip()) not in known:
            hard.append(f"money not in facts: {m}")
    for m in DATE_RE.findall(draft):
        if any(norm(n) not in known for n in NUM_RE.findall(m)):
            hard.append(f"date not in facts: '{m}'")
    rest = DATE_RE.sub(" ", MONEY_RE.sub(" ", draft))
    for n in NUM_RE.findall(rest):
        if norm(n) not in known: review.append(f"number not in facts: {n}")
    for l in hard: print("HARD   " + l)
    for l in review: print("REVIEW " + l)
    if not hard and not review: print("PASS   checker found nothing (still read tone and content)")
    elif not hard: print("PASS*  no hard failures; check REVIEW lines")
    return 1 if hard else 0

if __name__ == "__main__":
    sys.exit(main())
```

**`facts/TEMPLATE.json`** (one per client, filled from the invoice system and delivery tracker each Friday)
```json
{
  "client": "Client name",
  "week_ending": "2026-12-04",
  "invoice": { "number": "INV-0000", "total": "$0.00", "status": "paid | open | overdue" },
  "deliveries": [ { "item": "Deliverable", "date": "2026-12-03", "status": "delivered | on track | delayed" } ],
  "work_done_this_week": ["One factual line per item"],
  "open_items": ["Write 'no date set' rather than guessing"],
  "notes_from_source": "Anything else, verbatim"
}
```

## Weekly routine

1. Fill the six facts files from source. Don't copy from last week.
2. Generate each draft with the prompt (rules pasted at the top).
3. Run `python check_draft.py facts/<client>.json drafts/<client>.txt`. Any HARD line means fix it or rewrite before sending.
4. Read each draft for tone and content. Log pass or fail with a reason.
5. Every failure becomes a case file in `cases/`, so the same mistake is tested every time after.

## How to decide next time

- **Hard rules are a gate.** A candidate with any hard failure on new cases loses, whatever its score.
- **Test on cases the prompt wasn't built from.** Use the next 10 or so Fridays' drafts. Keep the original 12 as a regression set.
- **Adopt only if** the candidate has zero hard failures on new cases and passes at least as many as the baseline, ideally by two or more out of ten. With fewer than about ten new cases, decide on hard failures alone.
- **Don't re-tune on the test set.** If a new failure appears, add it to `cases/` and fix the prompt. Then wait for fresh cases before judging the fix.

If you grant write access, I'll create these files and check the checker against a sample facts file and draft.
