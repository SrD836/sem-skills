I couldn't create the files: writes to `<scratchpad>/friday-email\` were denied, and I didn't run the checker, so nothing below has been tested. The contents are ready to paste.

## Should you keep the change?

**Keep it as a candidate, not as settled.** Don't decide on the score alone:

- **10/12 vs 8/12 is two cases.** That's within noise for a set this small.
- **The same 12 cases drove the edit.** You were looking at those failures when you wrote the new prompt, so the score is optimistic.
- **Same total, different stories.** Check the cases one by one. "Fixed 2, broke 0" is a good change. "Fixed 4, broke 2" is not, even though it scores the same.

Before you adopt it, answer three questions:
1. Do any of the 8 old passes now fail?
2. Did it fix the specific failures (invented date, last week's invoice total, "Excited to share")?
3. Save the old prompt as `prompt.v1.md` so you can roll back.

Then use the new prompt live for one or two Fridays and score the new emails as a holdout. Those cases weren't used to tune it.

## Folder layout

```
friday-email/
  README.md          process (weekly loop)
  DECISION.md        keep/reject rule
  brief.md           standing facts and rules (your "memory")
  prompt.md          the drafting prompt (current version)
  prompt.v1.md       the old prompt, kept for rollback
  check_email.py     deterministic checks
  cases/*.json       one file per past week/client
  drafts/*.txt       model output per case
  results.log        history of runs
```

Use a durable location, not the Temp folder, which can be cleared.

## `brief.md`

```markdown
# Brief

## Clients (6)
- Client A: first name, what they care about, past complaints
- ... (one line each)

## Tone
- Plain, direct, no hype.
- Never open with "Excited to share", "Excited", "Thrilled", "Delighted to share", or "Pleased to announce". Open with the status or the one fact the client needs.
- Short paragraphs. Sign off: [your sign-off]

## Data rules
- Use only the figures, dates and names in this week's facts. Never reuse last week's figures.
- Never state a delivery date unless it is in this week's facts. If one is needed and missing, write [DATE NEEDED].
- Missing facts: write [MISSING: what], don't guess.

## Known failures
1. Invented a delivery date.
2. Quoted last week's invoice total.
3. Opened with "Excited to share" (x2).
```

## `cases/<date>-<client>.json`

```json
{
  "id": "2026-11-27-clientA",
  "facts": "Exact facts given to the model: status, this week's invoice total with currency, dates, milestones.",
  "must_include": ["this week's invoice total as written"],
  "must_not_include": ["last week's invoice total"]
}
```

Save the facts you fed in each week. Without them, you can't check numbers later.

## `check_email.py` (standard library, no judgment, runs in seconds)

```python
import json, re, sys
from pathlib import Path

HERE = Path(__file__).parent
BANNED = ["excited to share", "excited to", "thrilled to", "delighted to share", "pleased to announce"]
MONEY = re.compile(r"\$\s?\d[\d,]*(?:\.\d{1,2})?")
MON = r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)[a-z]*\.?"
DATE = re.compile(rf"\b{MON}\s+\d{{1,2}}(?:st|nd|rd|th)?(?:,?\s+\d{{4}})?\b|\b\d{{1,2}}/\d{{1,2}}(?:/\d{{2,4}})?\b", re.I)
PLACEHOLDER = re.compile(r"\[(?:DATE NEEDED|MISSING:[^\]]*)\]")

def norm(s): return re.sub(r"\s+", " ", s).strip().lower()

def check(case, draft):
    fails, notes = [], []
    facts, d = norm(case["facts"]), norm(draft)
    first = norm(draft.strip().splitlines()[0]) if draft.strip() else ""
    if first.startswith("excited"): fails.append("opens with 'Excited'")
    fails += [f"banned phrase: '{p}'" for p in BANNED if p in d]
    fails += [f"amount not in facts: {m}" for m in set(MONEY.findall(draft)) if norm(m).replace(" ", "") not in facts.replace(" ", "")]
    fails += [f"date not in facts: {m}" for m in set(DATE.findall(draft)) if norm(m) not in facts]
    fails += [f"missing: '{s}'" for s in case.get("must_include", []) if norm(s) not in d]
    fails += [f"forbidden text present: '{s}'" for s in case.get("must_not_include", []) if norm(s) in d]
    notes += [f"{p}: needs your input" for p in PLACEHOLDER.findall(draft)]
    return fails, notes

if __name__ == "__main__":
    paths = [Path(a) for a in sys.argv[1:]] or sorted((HERE / "cases").glob("*.json"))
    ok_count = 0
    for p in paths:
        case = json.loads(p.read_text(encoding="utf-8"))
        dp = HERE / "drafts" / f"{case.get('id', p.stem)}.txt"
        if not dp.exists():
            print(f"[SKIP] {p.stem}: no draft"); continue
        fails, notes = check(case, dp.read_text(encoding="utf-8"))
        ok_count += not fails
        print(f"[{'PASS' if not fails else 'FAIL'}] {p.stem}")
        for f in fails: print("    -", f)
        for n in notes: print("    *", n)
    print(f"\n{ok_count}/{len(paths)} passed mechanical checks. Human review still required.")
```

The checker catches the failure types you already saw. An invented date fails "date not in facts". Last week's invoice total fails "amount not in facts", or the `must_not_include` rule if it's in your facts. "Excited to share" fails the banned-phrase check. It won't judge tone or whether the email is good. You still read every draft.

## `DECISION.md` (the rule for next time)

- **Dev set:** the 12 old cases plus anything you looked at while tuning.
- **Holdout set:** the next 4–6 Fridays, never looked at while tuning.
- **Keep a prompt change only if:**
  1. No case that passed before now fails (check case by case).
  2. The checker passes on every case.
  3. It fixes the failure it was written for.
  4. It scores at least as well on the holdout set.
- **Ignore** one-case swings on a 12-case set.
- **Roll back** by restoring `prompt.vN.md` if the holdout is worse.

## Your weekly loop

1. Draft with the current prompt and `brief.md`.
2. Save the facts as `cases/<date>-<client>.json`.
3. Edit the draft and note the minutes it took.
4. Run `python check_email.py` and fix anything it flags.
5. Add any new failure type to `brief.md` under Known failures.

If you want, paste your new prompt here and I'll check it against the four rules, or tell me whether you'll let me write these files (approve the write permission) and I'll create them in place.
