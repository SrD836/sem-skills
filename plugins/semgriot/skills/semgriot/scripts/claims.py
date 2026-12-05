#!/usr/bin/env python3
"""Build a claim ledger from a draft and run the honesty checks that a script can run.

Standard library only. Usage:
    python claims.py draft.txt [--commercial] [--json]
    cat draft.txt | python claims.py - --commercial

It splits the draft into sentences and flags the ones that need a human decision:
numbers with no source, absolute words, "studies show" with no citation, credentials,
first-person results, urgency and scarcity, and promises in health or money. With
--commercial (paid, affiliate, gifted, or your own product) it also fails when no
disclosure marker is present. It cannot tell you whether a claim is TRUE: it lists
what must be checked, with the status "not checked". Exit code 1 when a FAIL is found.
"""
import argparse
import json
import re
import sys

SOURCE = re.compile(r"(https?://|\bsource\b|\bfuente\b|according to|según|\(\s*[A-Z][A-Za-z]+(?: et al\.?| y otros| and [A-Z][a-z]+)?,? \d{4}\s*\)|\(\s*(?:19|20)\d{2}\s*\)|\[\d+\]|\bdoi:)", re.I)
NUMBER = re.compile(r"(\d[\d.,]*\s?(%|x|×|k\b|m\b|million|millones|billion|mil\b)?|\b\d+(?:\.\d+)?\s?(?:times|veces)\b)", re.I)
ABSOLUTE = re.compile(r"\b(always|never|everyone|everybody|nobody|no one|everything|guaranteed|proven|100%|all of them|siempre|nunca|todos|nadie|garantizado|comprobado|sin falta)\b", re.I)
AUTH = re.compile(r"\b(studies show|research shows|science says|scientists|experts?|doctors|dicen los estudios|según los estudios|la ciencia dice|los expertos|los científicos)\b", re.I)
CRED = re.compile(r"\b(Dr\.?|PhD|Prof\.?|Harvard|Stanford|MIT|Oxford|certified|award-winning|best-selling|chef|expert|doctor|experto|certificado|premiado)\b")
RESULT = re.compile(r"\b(I (?:made|earned|lost|gained|grew|got|went from)|my (?:client|customer|student)s?|we (?:grew|made|hit|reached|went from)|mi cliente|conseguí|gané|perdí|crecimos)\b", re.I)
URGENCY = re.compile(r"\b(today only|last chance|only \d+ left|limited (?:time|stock|offer)|hurry|ends (?:tonight|today|soon)|while supplies last|solo hoy|últimas unidades|oferta limitada|se acaba|quedan \d+)\b", re.I)
RED = re.compile(r"\b(cures?|miracle|get rich|guaranteed returns?|passive income|lose \d+ ?(?:kg|lbs|pounds)|curar|cura\b|milagro|hacerte rico|ingresos pasivos|adelgaza)\b", re.I)
DISCLOSURE = re.compile(r"(#ad\b|#sponsored|#publi\b|#patrocinado|\bsponsored\b|paid partnership|\baffiliate\b|\bgifted\b|\bad:|\bpublicidad\b|\bpatrocinad[oa]\b|\bcolaboración (?:de pago|remunerada)\b|\banuncio\b|\bpublicidad\b|\bI work (?:for|at)\b|\bI (?:own|run|founded)\b|\bmy (?:own )?(?:company|brand|shop|store)\b|\bmi (?:empresa|marca|tienda)\b)", re.I)


def sentences(text):
    text = re.sub(r"\s+", " ", text.strip())
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z¿¡\"“'0-9])", text) if s.strip()]


def build(text, commercial):
    rows, n = [], 0
    for s in sentences(text):
        found = []
        has_source = bool(SOURCE.search(s))
        if NUMBER.search(s) and re.search(r"\d", s) and not has_source:
            found.append(("NUMBER", "WARN", "Figure with no source in the sentence. Add the source or cut the figure."))
        if ABSOLUTE.search(s):
            found.append(("ABSOLUTE", "WARN", "Absolute word (%s). Say how many, or soften it." % ABSOLUTE.search(s).group(0)))
        if AUTH.search(s) and not has_source:
            found.append(("AUTHORITY", "WARN", "Appeal to studies or experts with no citation. Name the study or drop the appeal."))
        if CRED.search(s):
            found.append(("CREDENTIAL", "WARN", "Credential on screen or in text (%s). Check it is real and relevant: it works as a shortcut for the viewer." % CRED.search(s).group(0)))
        if RESULT.search(s) and re.search(r"\d", s):
            found.append(("RESULT", "WARN", "First-person or client result with a figure. It must be real, documented and typical, or say how typical it is."))
        if URGENCY.search(s):
            found.append(("URGENCY", "WARN", "Urgency or scarcity wording (%s). Keep only if literally true and checkable; fake scarcity is a red line." % URGENCY.search(s).group(0)))
        if RED.search(s):
            found.append(("RED", "FAIL", "Promise about health or money (%s). Out of scope for this method; remove it." % RED.search(s).group(0)))
        for cat, level, msg in found:
            n += 1
            rows.append({"id": "C%d" % n, "category": cat, "level": level, "status": "not checked", "sentence": s, "note": msg})
    disclosed = bool(DISCLOSURE.search(text))
    summary = []
    if commercial and not disclosed:
        summary.append({"level": "FAIL", "check": "disclosure", "message": "Commercial content with no disclosure marker (#ad, sponsored, paid partnership, affiliate, publicidad, or a clear statement that it is your own product). Platform rules and advertising law decide the exact wording; this is not legal advice."})
    elif commercial:
        summary.append({"level": "OK", "check": "disclosure", "message": "A disclosure marker is present. Check that it is visible at the start and not only in a caption or a link."})
    else:
        summary.append({"level": "INFO", "check": "disclosure", "message": "--commercial not set: disclosure not required by this run. Set it if anything is paid, gifted, affiliate or your own product."})
    return rows, summary


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", help="draft file, or - for stdin")
    ap.add_argument("--commercial", action="store_true", help="paid, affiliate, gifted or your own product")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    text = sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8").read()
    rows, summary = build(text, a.commercial)
    if a.json:
        print(json.dumps({"claims": rows, "summary": summary}, indent=2, ensure_ascii=False))
    else:
        print("| id | type | level | status | sentence |")
        print("|---|---|---|---|---|")
        for r in rows:
            print("| %s | %s | %s | %s | %s |" % (r["id"], r["category"], r["level"], r["status"], r["sentence"][:110].replace("|", "/")))
        print()
        for r in rows:
            print("%s %s: %s" % (r["id"], r["category"], r["note"]))
        for s in summary:
            print("%-4s %-12s %s" % (s["level"], s["check"], s["message"]))
        print("%d flagged sentence(s). Every one needs a source, a fix or a cut before publishing." % len(rows))
    fails = [r for r in rows if r["level"] == "FAIL"] + [s for s in summary if s["level"] == "FAIL"]
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
