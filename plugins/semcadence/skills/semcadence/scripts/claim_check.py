#!/usr/bin/env python3
"""Check growth claims about X against the dated evidence in references/evidence.json.

Usage:
  python claim_check.py thread.txt            # one claim per line or per sentence
  echo "One report cancels 468 likes" | python claim_check.py -
  python claim_check.py --text "Post at 8am and reply within 30 minutes"
  python claim_check.py --list                # every claim the file can judge
  python claim_check.py --facts               # the evidence lines (A1, A2 ...)

Verdicts: in the code, partly, contradicted, not found, can't check. A sentence that
matches no pattern and looks like a factual claim is reported as "no source": say so
to the user and do not guess. Standard library only.
"""
import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EVIDENCE = os.path.join(HERE, "..", "references", "evidence.json")


def load():
    with open(EVIDENCE, encoding="utf-8") as f:
        return json.load(f)


def split_claims(text):
    parts = []
    for line in text.splitlines():
        for s in re.split(r"(?<=[.!?])\s+", line.strip()):
            s = s.strip(" -*>\t\"'")
            if len(s) >= 12:
                parts.append(s)
    return parts


def check(sentence, data):
    hits = []
    for c in data["claims"]:
        if any(re.search(p, sentence, re.I) for p in c["patterns"]):
            hits.append(c)
    return hits


def looks_factual(s):
    return bool(re.search(r"\d|always|never|every|best|worst|penalt|boost|algorithm|reach", s, re.I))


def report(text, data):
    rows, unmatched = [], []
    for s in split_claims(text):
        hits = check(s, data)
        if hits:
            for c in hits:
                rows.append({"claim": s, "id": c["id"], "verdict": c["verdict"], "evidence": c["evidence"], "say": c["say"]})
        elif looks_factual(s):
            unmatched.append(s)
    return rows, unmatched


def render(rows, unmatched, data):
    out = ["Evidence as of %s. %s" % (data["asof"], data["note"]), ""]
    if rows:
        out += ["| Claim | Verdict | Evidence | What to say |", "|---|---|---|---|"]
        for r in rows:
            out.append("| %s | %s | %s | %s |" % (r["claim"].replace("|", "/"), r["verdict"], ", ".join(r["evidence"]), r["say"]))
    else:
        out.append("No claim matched the evidence file.")
    if unmatched:
        out += ["", "No source for these (say so, do not guess):"] + ["- " + s for s in unmatched]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", nargs="?", help="text file, or - for stdin")
    ap.add_argument("--text")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--facts", action="store_true")
    ap.add_argument("--format", choices=["md", "json"], default="md")
    a = ap.parse_args()
    data = load()
    if a.list:
        for c in data["claims"]:
            print("%-26s %-12s %s" % (c["id"], c["verdict"], ",".join(c["evidence"])))
        return 0
    if a.facts:
        for k, v in data["facts"].items():
            print("%s: %s" % (k, v))
        return 0
    if a.text is not None:
        text = a.text
    elif a.file == "-":
        text = sys.stdin.read()
    elif a.file:
        try:
            text = open(a.file, encoding="utf-8").read()
        except OSError as e:
            print("error: %s" % e, file=sys.stderr)
            return 2
    else:
        ap.print_usage(sys.stderr)
        return 2
    rows, unmatched = report(text, data)
    if a.format == "json":
        print(json.dumps({"asof": data["asof"], "claims": rows, "no_source": unmatched}, indent=2, ensure_ascii=False))
    else:
        print(render(rows, unmatched, data))
    return 0


if __name__ == "__main__":
    sys.exit(main())
