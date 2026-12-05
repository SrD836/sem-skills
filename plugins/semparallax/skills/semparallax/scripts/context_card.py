#!/usr/bin/env python3
"""context_card.py: the personal context an AI did not have, as a block you can paste into a prompt.

Standard library only. A model that answers a bare question gives the default answer for a stranger.
The fastest fix is to say who you are. This script takes a JSON file with what you know, lists the
fields that most change the answer for that kind of question and are still missing, and prints an
"About me" paragraph.

It refuses to print anything that looks like a bank account, an ID number, an e-mail or a phone
number: a context card describes your situation, it never identifies you.

Usage:
  python context_card.py --example money > me.json
  python context_card.py me.json
  python context_card.py me.json --json

Domains: money, study, place, health, purchase, general. Exit code 0 ok, 2 invalid input or
sensitive data found, 3 when high-impact fields are still missing (the card is printed anyway).
"""
import argparse
import json
import re
import sys

# (field, what it changes) in order of impact. The first four are "high impact" for each domain.
FIELDS = {
    "money": [
        ("country_of_tax_residence", "which products and taxes apply to you"),
        ("age_and_horizon_years", "how long the money can stay put"),
        ("emergency_fund_months", "whether you can leave the money alone in a bad month"),
        ("high_interest_debt", "whether paying it off beats any return"),
        ("income_stability", "how likely you are to need the money early"),
        ("goal", "what the money is for"),
        ("risk_tolerance", "how big a fall you can sit through without selling"),
        ("already_holds", "what you already own, so the answer is not a duplicate"),
    ],
    "study": [
        ("country_and_age", "which systems, grades and deadlines apply"),
        ("strengths_and_marks", "what you can realistically get into and finish"),
        ("interests", "what you will still want to do in year three"),
        ("budget_and_location", "whether you can move or pay"),
        ("alternatives_considered", "what the answer has to beat"),
        ("who_else_advises", "family, teachers or sellers who push one option"),
    ],
    "place": [
        ("country_and_work", "visas, taxes and whether your job travels"),
        ("monthly_budget", "what is affordable"),
        ("languages", "where you can live a normal life"),
        ("household", "partner, children, pets, health needs"),
        ("must_have_and_dealbreakers", "what the answer must respect"),
    ],
    "health": [
        ("age_and_sex", "doses, risks and which guidelines apply"),
        ("conditions_and_medication", "interactions and contraindications"),
        ("symptoms_and_duration", "how urgent it is"),
        ("country", "which services and rules apply"),
    ],
    "purchase": [
        ("budget", "the ceiling"),
        ("use_case_and_frequency", "what you will really do with it"),
        ("what_you_have_now", "whether it is an upgrade or a duplicate"),
        ("country", "price, warranty and availability"),
    ],
    "general": [
        ("who_i_am", "age, country and role"),
        ("goal", "what you are trying to get"),
        ("constraints", "money, time, rules, people"),
        ("already_tried", "so it does not repeat what failed"),
    ],
}
HIGH_IMPACT = 4

SENSITIVE = [
    (re.compile(r"\b[A-Z]{2}\d{2}[ ]?(?:[A-Z0-9]{4}[ ]?){2,7}[A-Z0-9]{1,4}\b"), "looks like an IBAN"),
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"), "looks like an e-mail address"),
    (re.compile(r"(?<!\d)(?:\+?\d[\d \-]{8,}\d)(?!\d)"), "looks like a phone or account number"),
    (re.compile(r"\b\d{8}[- ]?[A-Za-z]\b|\b[XYZxyz]\d{7}[- ]?[A-Za-z]\b"), "looks like a Spanish DNI or NIE"),
]


def find_sensitive(answers):
    hits = []
    for key, value in answers.items():
        for pattern, why in SENSITIVE:
            if pattern.search(str(value)):
                hits.append("%s: %s" % (key, why))
    return hits


def build(card):
    domain = card.get("domain", "general")
    if domain not in FIELDS:
        raise ValueError("unknown domain %r (use one of: %s)" % (domain, ", ".join(sorted(FIELDS))))
    answers = {k: v for k, v in (card.get("answers") or {}).items() if str(v).strip()}
    bad = find_sensitive(answers)
    if bad:
        raise ValueError("remove personal identifiers before pasting this anywhere: " + "; ".join(bad))
    fields = FIELDS[domain]
    missing = [(f, why) for f, why in fields if f not in answers]
    missing_high = [(f, why) for f, why in fields[:HIGH_IMPACT] if f not in answers]
    known = [(f, answers[f]) for f, _ in fields if f in answers]
    extra = [(k, v) for k, v in answers.items() if k not in dict(fields)]
    lines = ["About me (context for this question):"]
    for key, value in known + extra:
        lines.append("- %s: %s" % (key.replace("_", " "), str(value).strip()))
    return {"domain": domain, "block": "\n".join(lines), "known": len(known) + len(extra),
            "missing": missing, "missing_high_impact": missing_high}


def example(domain):
    return {"domain": domain, "answers": {f: "" for f, _ in FIELDS[domain]}}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("path", nargs="?", help="JSON file: {\"domain\": ..., \"answers\": {...}}")
    ap.add_argument("--example", metavar="DOMAIN", help="print an empty card for a domain and exit")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    if args.example:
        if args.example not in FIELDS:
            print("error: unknown domain", file=sys.stderr)
            return 2
        print(json.dumps(example(args.example), indent=2))
        return 0
    if not args.path:
        ap.error("give a JSON file or --example DOMAIN")
    try:
        with open(args.path, encoding="utf-8") as fh:
            out = build(json.load(fh))
    except (OSError, ValueError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(out, indent=2))
    else:
        print(out["block"])
        if out["missing"]:
            print("\nStill missing (most impact first):")
            for f, why in out["missing"]:
                print("- %s: changes %s" % (f.replace("_", " "), why))
    return 3 if out["missing_high_impact"] else 0


if __name__ == "__main__":
    sys.exit(main())
