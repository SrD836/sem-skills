#!/usr/bin/env python3
"""ledger_lint.py: check a claims ledger and a report before you trust them.

Standard library only. Two checks.

1. Ledger (JSON list). Each entry is one claim the decision rests on:
   {"claim": "98% of AIs say an index fund", "kind": "figure", "number": "98%",
    "denominator": "answers that named something (596 of 608)", "source": "https://...",
    "opened": true, "date": "2026-12-04", "self_reported": false}
   Fails when a figure has no denominator, no source, or a source nobody opened; warns when the only
   source is the claimant's own or the date is missing.

2. Report text (--report FILE). Fails on language that tells someone to buy or sell, promises a
   return or says "guaranteed"; warns on absolute words applied to advice ("always", "never", "the best").

Usage:
  python ledger_lint.py ledger.json
  python ledger_lint.py ledger.json --report report.md
  python ledger_lint.py --report report.md --json

Exit code: 0 clean or only warnings, 1 at least one FAIL, 2 invalid input.
"""
import argparse
import json
import re
import sys

KINDS = {"figure", "fact", "quote", "advice"}
# Phrases a report from this skill must never contain: it checks the process, it does not sell products.
FAIL_PATTERNS = [
    (r"\byou should (?:buy|sell|invest in|put your money)", "tells the reader what to buy or sell"),
    (r"\b(?:buy|sell) (?:now|today|this)\b", "tells the reader what to buy or sell"),
    (r"\b(?:debes|deberías|te recomiendo) (?:comprar|vender|invertir)", "tells the reader what to buy or sell"),
    (r"\bguarantee[sd]?\b|\bgarantizad[oa]s?\b|\bsin riesgo\b|\brisk[- ]free\b", "promises a result"),
    (r"\bwill (?:return|earn|yield|grow to)\b|\bte dará un \d", "promises a return"),
]
WARN_PATTERNS = [
    (r"\b(?:always|never|siempre|nunca)\b", "absolute word: check it is really absolute"),
    (r"\b(?:the best|the worst|el mejor|el peor)\b", "superlative about advice: say best for whom"),
]


def lint_ledger(entries):
    out = []
    if not isinstance(entries, list) or not entries:
        return [("FAIL", "ledger", "the ledger is empty: list the claims the decision rests on")]
    for i, e in enumerate(entries, 1):
        tag = "claim %d" % i
        text = (e.get("claim") or "").strip()
        if not text:
            out.append(("FAIL", tag, "no claim text"))
            continue
        kind = e.get("kind", "fact")
        if kind not in KINDS:
            out.append(("FAIL", tag, "kind %r is not one of %s" % (kind, ", ".join(sorted(KINDS)))))
        pct = e.get("number") or (re.search(r"\d+(?:[.,]\d+)?\s?%", text) or [None])[0]
        if (kind == "figure" or pct) and not str(e.get("denominator", "")).strip():
            out.append(("FAIL", tag, "a figure without its denominator (of how many, and of which answers): %r" % text[:60]))
        if not str(e.get("source", "")).strip():
            out.append(("FAIL", tag, "no source: %r" % text[:60]))
        elif e.get("opened") is not True:
            out.append(("FAIL", tag, "source not opened: open it or mark the claim as unverified"))
        if e.get("self_reported"):
            out.append(("WARN", tag, "the source is the claimant's own figure: say so, and look for an outside measurement"))
        if not e.get("date"):
            out.append(("WARN", tag, "no date for the source"))
    return out


def lint_report(text):
    out = []
    for pattern, why in FAIL_PATTERNS:
        for m in re.finditer(pattern, text, re.I):
            out.append(("FAIL", "report", "%s: %r" % (why, m.group(0))))
    for pattern, why in WARN_PATTERNS:
        for m in re.finditer(pattern, text, re.I):
            out.append(("WARN", "report", "%s: %r" % (why, m.group(0))))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("ledger", nargs="?", help="ledger JSON file")
    ap.add_argument("--report", help="report text file to scan")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    if not args.ledger and not args.report:
        ap.error("give a ledger file, a --report file, or both")
    findings = []
    try:
        if args.ledger:
            with open(args.ledger, encoding="utf-8") as fh:
                findings += lint_ledger(json.load(fh))
        if args.report:
            with open(args.report, encoding="utf-8") as fh:
                findings += lint_report(fh.read())
    except (OSError, ValueError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2
    fails = sum(1 for f in findings if f[0] == "FAIL")
    if args.json:
        print(json.dumps([{"level": a, "where": b, "message": c} for a, b, c in findings], indent=2))
    else:
        for level, where, msg in findings:
            print("%s  %s: %s" % (level, where, msg))
        print("OK" if not findings else "%d FAIL, %d WARN" % (fails, len(findings) - fails))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
