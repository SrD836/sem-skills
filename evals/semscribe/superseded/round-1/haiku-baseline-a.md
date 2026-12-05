No, don't adopt the rewrite yet. I could not create the files: the write permission was declined, so the folder is not on disk. Below is the full setup as text. You can save it under `friday-status\` or grant write access and I'll create it.

## Why not yet

- **You tuned on the test set.** You wrote the rewrite after reading the 4 failures, then scored it on those same 12 cases. Part of the 10/12 is memorized.
- **The margin is noise.** Two cases out of 12, one run each, is within normal variation for a model.
- **Two of your failures are checkable by machine.** An invented date and a wrong invoice total can be caught by a script that checks every number and date in a draft against the facts you gave it. "Excited to share" is a simple phrase match. Do that rather than judging by eye.

The rewrite is cheap to test and cheap to undo, so keep it as a candidate, not the default, until it passes the test below.

## What to write

**`SKILL.md`** (drafting instructions):

```markdown
---
name: friday-client-status
description: Draft the Friday status email to one of my 6 clients from that week's facts.
---
Inputs: client name, this week's FACTS block, the client's entry in memory/clients.md.

Hard rules (a draft that breaks one fails):
1. Use only what is in FACTS. Do not state any date, deadline, number, invoice amount, or status not written there.
2. If something needed is missing, write [MISSING: what]. Never guess.
3. Quote only this week's invoice number and amount from FACTS. Never reuse an earlier week's figure.
4. Give a delivery date only if FACTS marks it confirmed. Otherwise write "date to be confirmed".
5. Never use: excited, thrilled, delighted, "pleased to share", "happy to share".

Style: first sentence states the status. 120-180 words. Greeting, 2-4 short points, next steps, sign-off. Follow the client's tone in memory.
Output: the email only (subject, then body).
```

**`memory/clients.md`**: one entry per client with greeting, tone, dislikes, and who to contact for invoices. Fill it in once and update it only when preferences change.

**`evals/cases.jsonl`**: one line per email:

```json
{"id":"dev01","split":"dev","facts":"status, confirmed dates, this week's invoice no. and amount","must_include":["INV-2026-0412"],"must_not_include":["last week's amount"]}
```

Mark your 12 old cases `"split":"dev"`. Mark new ones `"split":"holdout"`.

**`checks/check.py`** (compact version of the core logic):

```python
import json, re, sys, pathlib
BANNED = ["excited", "thrilled", "delighted", "pleased to share", "happy to share"]
TOKEN = re.compile(r"(?:(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+\d{1,2})|\d{1,2}/\d{1,2}(?:/\d{2,4})?|\d{4}-\d{2}-\d{2}|\$?\d[\d,]*(?:\.\d+)?%?", re.I)
norm = lambda s: re.sub(r"[,$]", "", s.lower())

def check(case, draft):
    fails, low, facts = [], draft.lower(), norm(case["facts"])
    fails += [f"banned: {w}" for w in BANNED if w in low]
    for tok in {m.group(0) for m in TOKEN.finditer(draft)}:
        if not re.search(r"(?<![\w.])" + re.escape(norm(tok).strip()) + r"(?!\w)", facts):
            fails.append(f"not in facts: {tok}")
    fails += [f"missing: {s}" for s in case.get("must_include", []) if s.lower() not in low]
    fails += [f"forbidden: {s}" for s in case.get("must_not_include", []) if s.lower() in low]
    return fails

if __name__ == "__main__":
    version = sys.argv[1]
    root = pathlib.Path(__file__).resolve().parent.parent
    cases = [json.loads(l) for l in (root/"evals/cases.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    for c in cases:
        for f in sorted((root/"runs"/version).glob(f"{c['id']}_r*.txt")):
            fails = check(c, f.read_text(encoding="utf-8"))
            print(("FAIL " if fails else "pass ") + f.name + (": " + "; ".join(fails) if fails else ""))
```

Run it as `python checks/check.py v1-old` after saving each draft to `runs/v1-old/dev01_r1.txt`. Some numbers in a draft may be harmless (like "6 clients"); a flagged item is a prompt to review, not proof of an error.

## What to test

1. **Calibrate first.** Save your 12 old drafts under `runs/v1-old/` and run the checker. Its pass/fail should roughly match your 8 pass / 4 fail labels. Where they differ, fix the checker or the case lists before trusting it.
2. **Freeze both prompts.** Don't edit v1 or v2 while collecting new cases.
3. **Holdout set.** Your next two Fridays give 12 real emails (6 clients × 2). Add them as `holdout` cases before you draft.
4. **Run both versions.** Draft each holdout case twice with v1 and twice with v2.

## How you decide next time

Adopt v2 only if **both** hold on the holdout set:
- **Zero hard failures**: no unsourced number or date, no wrong or old invoice figure, no banned phrase.
- **Pass rate at least v1's.**

If it fails either, keep v1, make **one** change to `SKILL.md` tied to a specific failing check, and test that change on new holdout cases, not the ones that inspired it.

Also track minutes of editing per email. You're at about 15; aim for under 5 within four weeks. That number, not the eval score alone, tells you whether the setup is worth keeping.

If you grant write access, I'll create the folder with these files and run the calibration step on your old drafts.
