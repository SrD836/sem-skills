#!/usr/bin/env python3
"""receipt_check.py: does this text come with proof that thinking happened?

A polished page is no longer evidence of thought, because a model can produce pages with no thinking behind them.
The thinking receipt is the evidence: what you believed before, what you believe after, what surprised you,
which gaps writing exposed and how each was closed. This script checks the receipt is complete and consistent.
It cannot tell whether the answers are honest; the reviewer subagent reads them against the drafts.

Standard library only. Reads files and never changes them.

Usage:
  python receipt_check.py <receipt.md> [--meta meta.json] [--draft final.md] [--json]

Receipt format (key: value lines; list items start with "-"):
  question, v0_author (human|agent|mixed), before, before_confidence (0-100), after, after_confidence,
  changed_my_mind (yes|no), surprises (list), gaps_found (list: "gap | closed-by: example|source|calc|dropped" or "gap | open"),
  plain_statement (at most 2 sentences and 45 words), unchecked (list; write "none" if none),
  human_inputs (list; required when v0_author is agent)

Verdicts and exit codes:
  RECEIPT-OK      0   complete and consistent
  NO-MOVEMENT     1   nothing changed: say so honestly, and ask whether writing was needed
  INCOMPLETE      2   missing or inconsistent fields
  GENERATED       2   the zeroth draft was written by an agent and no human input is recorded
"""
import argparse
import json
import re
import sys

SCALARS = ["question", "v0_author", "before", "before_confidence", "after", "after_confidence", "changed_my_mind", "plain_statement"]
LISTS = ["surprises", "gaps_found", "unchecked", "human_inputs"]
CLOSERS = {"example", "source", "calc", "dropped"}
HEDGE = re.compile(r"\b(maybe|perhaps|probably|might|seems|i think|sort of|kind of|somewhat|arguably|possibly)\b", re.I)


def parse(text):
    data = {k: "" for k in SCALARS}
    data.update({k: [] for k in LISTS})
    current = None
    for raw in text.splitlines():
        line = raw.rstrip()
        if not line.strip() or line.startswith("#"):
            continue
        m = re.match(r"^([a-z0-9_]+):\s*(.*)$", line)
        if m and m.group(1) in data:
            current = m.group(1)
            if current in SCALARS:
                data[current] = m.group(2).strip()
            elif m.group(2).strip():
                data[current].append(m.group(2).strip())
            continue
        item = re.match(r"^\s*-\s*(.*)$", line)
        if item and current in LISTS:
            if item.group(1).strip():
                data[current].append(item.group(1).strip())
        elif current in SCALARS and line.startswith((" ", "\t")):
            data[current] = (data[current] + " " + line.strip()).strip()
    return data


def sentences(s):
    return [x for x in re.split(r"(?<=[.!?])\s+", s.strip()) if re.search(r"\w", x)]


def check(d, meta=None, draft=None):
    errors, warns = [], []
    for k in SCALARS:
        if not d[k] or "|" in d[k] and k in ("changed_my_mind", "v0_author"):
            errors.append("%s is empty or still the template placeholder" % k)
    for k in ("before_confidence", "after_confidence"):
        if d[k]:
            if not re.fullmatch(r"\d{1,3}", d[k]) or int(d[k]) > 100:
                errors.append("%s must be a whole number from 0 to 100" % k)
    if d["v0_author"] and d["v0_author"] not in ("human", "agent", "mixed") and "|" not in d["v0_author"]:
        errors.append("v0_author must be human, agent or mixed")
    if d["changed_my_mind"] and d["changed_my_mind"] not in ("yes", "no") and "|" not in d["changed_my_mind"]:
        errors.append("changed_my_mind must be yes or no")
    if d["changed_my_mind"] == "yes" and d["before"] and d["before"].strip().lower() == d["after"].strip().lower():
        errors.append("changed_my_mind is yes but before and after are the same text")
    if d["changed_my_mind"] == "no" and d["before_confidence"].isdigit() and d["after_confidence"].isdigit():
        if abs(int(d["after_confidence"]) - int(d["before_confidence"])) >= 20:
            warns.append("confidence moved 20 points or more while changed_my_mind is no; say what moved it")
    gaps = [g for g in d["gaps_found"] if "example|source" not in g]
    if not gaps:
        errors.append("gaps_found is empty: a text that exposed no gap was probably never tested")
    for g in gaps:
        parts = [p.strip() for p in g.split("|")]
        tail = " ".join(parts[1:]).lower()
        m = re.search(r"closed-by:\s*(\w+)", tail)
        if not (m and m.group(1) in CLOSERS) and "open" not in tail:
            errors.append("gap without a closer or 'open': " + parts[0][:60])
    ps = d["plain_statement"]
    if ps:
        n = len(re.findall(r"[\w'’-]+", ps))
        if len(sentences(ps)) > 2:
            errors.append("plain_statement is over 2 sentences; if you cannot say it in two, you have not finished thinking")
        if n > 45:
            errors.append("plain_statement is %d words (limit 45)" % n)
        if len(HEDGE.findall(ps)) > 1:
            warns.append("plain_statement has more than one hedge")
    if not d["unchecked"]:
        warns.append("unchecked is empty; write 'none' if you checked everything you rely on")
    if draft is not None and ps:
        missing = [x for x in re.findall(r"\d[\d.,]*%?", ps) if x.rstrip(".,") not in draft]
        if missing:
            errors.append("numbers in plain_statement not found in the final draft: " + ", ".join(missing))
    if meta is not None:
        if not meta.get("v0"):
            errors.append("meta.json says v0 was never frozen")
        if d["v0_author"] and meta.get("v0_author") != d["v0_author"]:
            errors.append("v0_author in the receipt (%s) differs from the workspace (%s)" % (d["v0_author"], meta.get("v0_author")))
    verdict = "RECEIPT-OK"
    if errors:
        verdict = "INCOMPLETE"
    elif d["v0_author"] == "agent" and len(d["human_inputs"]) < 3:
        verdict = "GENERATED"
        warns.append("zeroth draft was written by an agent; list at least 3 human_inputs (claims, objections or data you supplied)")
    elif d["changed_my_mind"] == "no" and not [s for s in d["surprises"] if s.lower() != "none"]:
        verdict = "NO-MOVEMENT"
    return verdict, errors, warns


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("receipt")
    ap.add_argument("--meta")
    ap.add_argument("--draft")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    try:
        with open(a.receipt, encoding="utf-8") as f:
            d = parse(f.read())
        meta = json.load(open(a.meta, encoding="utf-8")) if a.meta else None
        draft = open(a.draft, encoding="utf-8").read() if a.draft else None
    except (OSError, ValueError) as e:
        print("cannot read input:", e, file=sys.stderr)
        sys.exit(2)
    verdict, errors, warns = check(d, meta, draft)
    if a.json:
        print(json.dumps({"verdict": verdict, "errors": errors, "warnings": warns}, indent=2))
    else:
        for e in errors:
            print("ERROR", e)
        for w in warns:
            print("WARN ", w)
        print(verdict)
    sys.exit({"RECEIPT-OK": 0, "NO-MOVEMENT": 1}.get(verdict, 2))


if __name__ == "__main__":
    main()
