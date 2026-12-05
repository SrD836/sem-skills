#!/usr/bin/env python3
"""tidy_diff.py: what did an editing pass actually do? Compares two drafts sentence by sentence.

Standard library only. Reads files and never changes them. The verdict thresholds are working defaults.

Usage:
  python tidy_diff.py <old> <new> [--junk junk.md] [--ledger ledger.json] [--json]

Reports words before and after, sentences kept word for word, reworded (similar, not identical), cut and new.
With --junk it counts how many parked sentences came back into the text. With --ledger it lists claims marked
`holds` that no longer appear in the new text (similarity below 0.5), which usually means a good point was cut
by accident.
Verdicts:
  NO-REAL-EDIT       over 90% kept word for word and under 5% of the words cut: you only looked at it
  REWROTE-EVERYTHING under 30% of the old sentences survive even reworded: check nothing true was lost
  JUNK-RETURNED      parked sentences came back; say why or park them again
Exit code: 0 normally, 2 when a verified claim was lost.
"""
import argparse
import difflib
import json
import re
import sys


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


def sentences(text):
    flat = re.sub(r"\s+", " ", re.sub(r"^#+\s.*$", "", text, flags=re.M))
    return split_text(flat)


def norm(s):
    return re.sub(r"[^\w ]", "", s.lower()).strip()


def nwords(text):
    return len(re.findall(r"[\w'’-]+", text, re.UNICODE))


def best(s, pool):
    top = 0.0
    for p in pool:
        r = difflib.SequenceMatcher(None, norm(s), norm(p)).ratio()
        if r > top:
            top = r
            if top == 1.0:
                break
    return top


def compare(old, new, junk="", ledger=None):
    so, sn = sentences(old), sentences(new)
    kept = reworded = cut = 0
    for s in so:
        r = best(s, sn)
        if r >= 0.98:
            kept += 1
        elif r >= 0.6:
            reworded += 1
        else:
            cut += 1
    added = sum(1 for s in sn if best(s, so) < 0.6)
    wo, wn = nwords(old), nwords(new)
    out = {"words_old": wo, "words_new": wn,
           "words_cut_pct": round(100 * (wo - wn) / wo, 1) if wo else 0.0,
           "sentences_old": len(so), "sentences_new": len(sn),
           "kept_verbatim": kept, "reworded": reworded, "cut": cut, "new": added}
    verdicts = []
    if so and kept / len(so) > 0.9 and out["words_cut_pct"] < 5:
        verdicts.append("NO-REAL-EDIT")
    if so and (kept + reworded) / len(so) < 0.3:
        verdicts.append("REWROTE-EVERYTHING")
    back = []
    for s in sentences(junk):
        if best(s, sn) >= 0.8:
            back.append(s)
    out["junk_returned"] = back
    if back:
        verdicts.append("JUNK-RETURNED")
    lost = []
    for c in (ledger or []):
        if c.get("status") == "holds" and best(c.get("text", ""), sn) < 0.5:
            lost.append({"id": c.get("id"), "text": c.get("text")})
    out["verified_claims_missing"] = lost
    out["verdicts"] = verdicts
    return out


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("old")
    ap.add_argument("new")
    ap.add_argument("--junk")
    ap.add_argument("--ledger")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    try:
        old, new = read(a.old), read(a.new)
        junk = read(a.junk) if a.junk else ""
        led = json.loads(read(a.ledger)).get("claims", []) if a.ledger else None
    except (OSError, ValueError) as e:
        print("cannot read input:", e, file=sys.stderr)
        sys.exit(2)
    r = compare(old, new, junk, led)
    if a.json:
        print(json.dumps(r, indent=2, ensure_ascii=False))
    else:
        print("words %d -> %d (%s%% cut)" % (r["words_old"], r["words_new"], r["words_cut_pct"]))
        print("old sentences %d: kept %d, reworded %d, cut %d | new sentences %d (%d not in old)" % (
            r["sentences_old"], r["kept_verbatim"], r["reworded"], r["cut"], r["sentences_new"], r["new"]))
        for s in r["junk_returned"]:
            print("  junk came back:", s[:90])
        for c in r["verified_claims_missing"]:
            print("  verified claim missing %s: %s" % (c["id"], (c["text"] or "")[:90]))
        print("verdict:", ", ".join(r["verdicts"]) or "ok")
    sys.exit(2 if r["verified_claims_missing"] else 0)


if __name__ == "__main__":
    main()
