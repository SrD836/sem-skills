#!/usr/bin/env python3
"""claims.py: pull the claims out of a messy draft into a ledger, then check that each one was really tested.

Standard library only. `extract` is a heuristic: it finds sentences that assert something and tags them. It does not
judge truth, and it will miss claims and flag non-claims, so read the ledger before you trust it.

Usage:
  python claims.py extract <draft> [--out ledger.json] [--lang en|es]     (re-running keeps earlier test results)
  python claims.py check <ledger.json>                                    exit 2 if a claim is marked done without a real test

Ledger entry: id, line, text, type (quant|causal|normative|comparative|definitional|general), flags
(absolute, hedged, unsupported, handwave), test (one or more of example, counterexample, source, calc, reversal,
so-what, joined with +), result (what the test showed), status (open|holds|changed|dropped), source.
"""
import argparse
import json
import re
import sys

KINDS = {"example", "counterexample", "source", "calc", "reversal", "so-what"}
STATUSES = {"open", "holds", "changed", "dropped"}

CUES = {
    "en": r"\b(is|are|was|were|will|means|causes?|leads? to|because|therefore|so that|should|must|never|always|every|all|none|more|less|better|worse|than|increases?|reduces?|requires?|only|can't|cannot|won't)\b",
    "es": r"\b(es|son|era|fue|será|significa|causa|provoca|lleva a|porque|por tanto|debe|deben|nunca|siempre|todos?|ninguno|más|menos|mejor|peor|que|aumenta|reduce|requiere|solo|sólo)\b",
}
TYPE_RULES = {
    "en": [("causal", r"\b(because|therefore|so that|causes?|leads? to|results? in)\b"),
           ("normative", r"\b(should|must|ought|need to|have to)\b"),
           ("comparative", r"\b(more|less|better|worse|than|faster|slower|bigger|smaller)\b"),
           ("definitional", r"\b(means|is a|is an|is the|are the|refers to)\b")],
    "es": [("causal", r"\b(porque|por tanto|causa|provoca|lleva a|resulta en)\b"),
           ("normative", r"\b(debe|deben|hay que|tendría|tiene que)\b"),
           ("comparative", r"\b(más|menos|mejor|peor|que|más rápido|más lento)\b"),
           ("definitional", r"\b(significa|es un|es una|se refiere a)\b")],
}
ABSOLUTE = {"en": r"\b(always|never|everyone|nobody|no one|all|none|every|impossible|the only|nothing|everything)\b",
            "es": r"\b(siempre|nunca|todo el mundo|nadie|todos|ninguno|cada|imposible|el único|nada|todo)\b"}
HEDGED = {"en": r"\b(maybe|perhaps|probably|might|seems|i think|i guess|possibly|arguably)\b",
          "es": r"\b(quizá|quizás|tal vez|probablemente|parece|creo que|supongo|posiblemente)\b"}
HANDWAVE = {"en": r"\b(somehow|just works|obviously|basically|magically|clearly|everyone knows)\b",
            "es": r"\b(de alguna manera|de algún modo|obviamente|básicamente|evidentemente|todo el mundo sabe)\b"}
SUPPORT = r"(for example|for instance|e\.g\.|such as|according to|https?://|\"[^\"]{12,}\"|“[^”]{12,}”|measured|study|source:|\bper\b|=|por ejemplo|según|estudio|medido)"


ABBREV = re.compile(r"(?:\b(?:e\.g|i\.e|etc|vs|dr|mr|mrs|ms|approx|fig|no|ca)|\b[a-z])\.$", re.I)


def split_text(text):
    """Split on sentence ends, also before a lowercase word (messy drafts), without breaking common abbreviations."""
    out = []
    for piece in re.split(r"(?<=[.!?])\s+", text):
        if out and ABBREV.search(out[-1]):
            out[-1] += " " + piece
        else:
            out.append(piece)
    return [p.strip() for p in out if re.search(r"\w", p)]


def split_sentences(line):
    return split_text(line)


def extract(text, lang="en"):
    items = []
    lines = text.splitlines()
    flat = []
    for i, line in enumerate(lines, 1):
        if line.lstrip().startswith("#"):
            continue
        for s in split_sentences(line):
            flat.append((i, s))
    for k, (ln, s) in enumerate(flat):
        low = s.lower()
        if s.endswith("?") or len(s.split()) < 4:
            continue
        has_num = bool(re.search(r"\d", s))
        if not (re.search(CUES[lang], low) or re.search(ABSOLUTE[lang], low) or has_num):
            continue
        ctype = "quant" if has_num else "general"
        for name, pat in TYPE_RULES[lang]:
            if re.search(pat, low):
                ctype = "quant" if has_num else name
                break
        window = s + " " + (flat[k + 1][1] if k + 1 < len(flat) else "")
        flags = []
        if re.search(ABSOLUTE[lang], low):
            flags.append("absolute")
        if re.search(HEDGED[lang], low):
            flags.append("hedged")
        if re.search(HANDWAVE[lang], low):
            flags.append("handwave")
        if not re.search(SUPPORT, window.lower()):
            flags.append("unsupported")
        items.append({"line": ln, "text": s, "type": ctype, "flags": flags})
    return items


def cmd_extract(a):
    with open(a.draft, encoding="utf-8") as f:
        found = extract(f.read(), a.lang)
    old = {}
    if a.out:
        try:
            with open(a.out, encoding="utf-8") as f:
                old = {c["text"]: c for c in json.load(f).get("claims", [])}
        except (OSError, ValueError):
            pass
    claims = []
    for n, it in enumerate(found, 1):
        prev = old.get(it["text"], {})
        claims.append({"id": "C%d" % n, "line": it["line"], "text": it["text"], "type": it["type"], "flags": it["flags"],
                       "test": prev.get("test", ""), "result": prev.get("result", ""),
                       "status": prev.get("status", "open"), "source": prev.get("source", "")})
    data = {"claims": claims}
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
            f.write("\n")
    print("%d candidate claims (%d unsupported, %d absolute, %d numeric)" % (
        len(claims), sum("unsupported" in c["flags"] for c in claims),
        sum("absolute" in c["flags"] for c in claims), sum(c["type"] == "quant" for c in claims)))
    if len(claims) > 60:
        print("note: more than 60 claims. Test the ones the conclusion rests on first.")
    if not a.out:
        print(json.dumps(data, indent=2, ensure_ascii=False))


def check(claims):
    errors, warns = [], []
    for c in claims:
        cid, st = c.get("id", "?"), c.get("status", "open")
        tests = {t for t in re.split(r"\s*\+\s*", c.get("test", "")) if t}
        bad = tests - KINDS
        if st not in STATUSES:
            errors.append("%s: unknown status '%s'" % (cid, st))
            continue
        if bad:
            errors.append("%s: unknown test kind %s" % (cid, ", ".join(sorted(bad))))
        if st in ("holds", "changed"):
            if not tests:
                errors.append("%s: marked %s but no test recorded" % (cid, st))
            if not c.get("result", "").strip():
                errors.append("%s: marked %s but no result written" % (cid, st))
            if c.get("type") == "quant" and not tests & {"calc", "source"}:
                errors.append("%s: numeric claim needs a calc or a source, not only %s" % (cid, "+".join(sorted(tests)) or "nothing"))
            if "absolute" in c.get("flags", []) and "counterexample" not in tests:
                errors.append("%s: absolute claim (always/never/all) needs a counterexample attempt" % cid)
            if "unsupported" in c.get("flags", []) and tests == {"example"}:
                warns.append("%s: one example is an illustration, not support" % cid)
        if st == "dropped" and not c.get("result", "").strip():
            errors.append("%s: dropped without saying why" % cid)
        if "handwave" in c.get("flags", []) and st == "holds" and "example" not in tests and "calc" not in tests:
            warns.append("%s: a hand-wave phrase survived; name the missing step" % cid)
    return errors, warns


def cmd_check(a):
    try:
        with open(a.ledger, encoding="utf-8") as f:
            claims = json.load(f).get("claims", [])
    except (OSError, ValueError) as e:
        print("cannot read ledger:", e, file=sys.stderr)
        sys.exit(2)
    errors, warns = check(claims)
    cnt = {s: sum(1 for c in claims if c.get("status", "open") == s) for s in sorted(STATUSES)}
    print("claims %d | %s" % (len(claims), " | ".join("%s %d" % kv for kv in cnt.items())))
    for w in warns:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    if cnt["open"]:
        print("OPEN: %d claims still untested" % cnt["open"])
    print("LEDGER-OK" if not errors and not cnt["open"] else "LEDGER-INCOMPLETE")
    sys.exit(2 if errors else 0)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("extract")
    p.add_argument("draft")
    p.add_argument("--out")
    p.add_argument("--lang", choices=["en", "es"], default="en")
    p.set_defaults(f=cmd_extract)
    p = sub.add_parser("check")
    p.add_argument("ledger")
    p.set_defaults(f=cmd_check)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
