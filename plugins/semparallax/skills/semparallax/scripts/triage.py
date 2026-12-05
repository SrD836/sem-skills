#!/usr/bin/env python3
"""triage.py: is this AI advice a consensus, a default for a stranger, a risk, or all three?

Standard library only. The rules are written down in SKILL.md (phase 4) and are deliberately simple,
so a person can check the verdict by hand. The script never says whether the advice is right. It
says what must happen before you act on it.

Input (JSON file or "-" for stdin), every field optional except "domain":
{
  "domain": "money",            // money, health, legal, safety, study, career, place, purchase, general
  "amount": 10000,              // money at stake, same currency as you think in
  "reversible": "partly",       // yes, partly, no
  "consensus_share": 0.98,      // top answer / answers that named something (consensus_check.py)
  "independent_sources": 4,     // distinct model families (or other independent sources)
  "context_missing": 4,         // high-impact context fields the AI did not have (context_card.py)
  "seller_involved": false,     // does the advice or the person relaying it profit if you follow it?
  "claims_total": 3,            // factual claims the decision rests on
  "claims_checked_at_source": 0 // how many you opened in the primary source
}

Usage:
  python triage.py case.json
  python triage.py case.json --json

Exit code: 0 no hold, 3 HOLD (high stakes and claims not yet checked at source), 2 invalid input.
"""
import argparse
import json
import sys

DOMAINS = {"money", "health", "legal", "safety", "study", "career", "place", "purchase", "general"}
ALWAYS_HIGH = {"health", "legal", "safety"}
MONEY_HIGH = 1000          # amount at which a money decision is "high stakes"
STRONG, SOFT = 0.60, 0.35  # shares of named answers
MIN_SOURCES = 3            # independent sources needed to call agreement a consensus
MIN_CONTEXT_GAP = 2        # missing high-impact fields that make an answer "for a stranger"


def stake_level(case):
    domain, rev, amount = case["domain"], case.get("reversible", "partly"), case.get("amount")
    if domain in ALWAYS_HIGH:
        return "high"
    if domain == "money" and ((amount is not None and amount >= MONEY_HIGH) or rev == "no"):
        return "high"
    if rev == "no":
        return "high"
    return "medium" if rev == "partly" else "low"


def agreement(case):
    share, sources = case.get("consensus_share"), case.get("independent_sources", 1)
    if share is None:
        return "unknown"
    if sources < MIN_SOURCES:
        return "unproven"
    return "strong" if share >= STRONG else "soft" if share >= SOFT else "none"


def triage(case):
    if case.get("domain") not in DOMAINS:
        raise ValueError("domain must be one of: " + ", ".join(sorted(DOMAINS)))
    for key in ("consensus_share",):
        v = case.get(key)
        if v is not None and not 0 <= v <= 1:
            raise ValueError("%s must be between 0 and 1" % key)
    stakes, agree = stake_level(case), agreement(case)
    gap = case.get("context_missing", 0)
    total, checked = case.get("claims_total", 0), case.get("claims_checked_at_source", 0)
    if checked > total:
        raise ValueError("claims_checked_at_source cannot exceed claims_total")
    classes, actions = [], []

    if agree in ("strong", "soft") and gap >= MIN_CONTEXT_GAP:
        classes.append("DEFAULT_FOR_A_STRANGER")
        actions.append("Re-ask with your context card, and again with the ten-options-pick-a-number prompt. Compare with the first answer.")
    elif agree == "strong":
        classes.append("CONSENSUS")
        actions.append("Treat it as a shared default. It says what the models share, not that it is right: check the key claim at source.")
    elif agree == "unproven":
        classes.append("TOO_FEW_VOICES")
        actions.append("Fewer than %d independent sources. Ask another model family or go to a non-AI source before calling it consensus." % MIN_SOURCES)
    elif agree == "none":
        classes.append("NO_CONSENSUS")
        actions.append("The answers are spread out. Use them as a list of options and decide with your own criteria.")
    elif agree == "unknown":
        classes.append("NOT_MEASURED")
        actions.append("Collect at least 10 answers in new chats (consensus_check.py) before saying anything about agreement.")

    if stakes == "high":
        classes.append("HIGH_STAKES")
        actions.append("Do not act on an AI answer alone. Open the primary source for every claim the decision rests on (regulator, tax authority, official guidance, the product's own legal document).")
        actions.append("Write down what you would lose if the answer is wrong and whether you can undo it. Decide with a person who is licensed to advise on this and has no stake in the product.")
    if case.get("seller_involved"):
        classes.append("CONFLICT_OF_INTEREST")
        actions.append("Someone profits if you follow it. Separate the advice from the pitch and say which figures are their own.")

    hold = stakes == "high" and (total == 0 or checked < total)
    if hold:
        actions.insert(0, "HOLD: %d of %d claims checked at source. Nothing irreversible until that is %d of %d." % (checked, total, total, total) if total
                       else "HOLD: no claims listed. List the claims the decision rests on, then check each at source.")
    return {"stakes": stakes, "agreement": agree, "classes": classes, "hold": hold, "actions": actions}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("path", help="case JSON file, or - for stdin")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    try:
        text = sys.stdin.read() if args.path == "-" else open(args.path, encoding="utf-8").read()
        result = triage(json.loads(text))
    except (OSError, ValueError, KeyError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("stakes: %s   agreement: %s" % (result["stakes"], result["agreement"]))
        print("classes: " + ", ".join(result["classes"]))
        for i, a in enumerate(result["actions"], 1):
            print("%d. %s" % (i, a))
    return 3 if result["hold"] else 0


if __name__ == "__main__":
    sys.exit(main())
