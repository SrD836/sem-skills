#!/usr/bin/env python3
"""draftstats.py: plain numbers about a draft, so "keep it simple" can be checked instead of felt.

Standard library only. Reads one text or Markdown file and never changes it. English and Spanish word lists.
The thresholds are working defaults of this skill, not research findings.

Usage:
  python draftstats.py <file> [--lang en|es] [--json] [--max-sentence 30] [--max-hedges 3]

Reports words, sentences, paragraphs, sentence length (mean and longest), hedges per 100 words,
hand-wave phrases with line numbers, open questions and TODO markers, and flags:
  LONG-SENTENCES  more than 15% of sentences are over --max-sentence words
  HEDGY           more than --max-hedges hedges per 100 words
  HANDWAVE        phrases that skip a step ("somehow", "and then it just works")
  TOO-SHORT       under 150 words: a note, not a draft
Exit code: always 0 unless the file cannot be read (2).
"""
import argparse
import json
import re
import sys

HEDGES = {
    "en": ["maybe", "perhaps", "somewhat", "sort of", "kind of", "i think", "i guess", "probably", "might", "seems",
           "arguably", "in some ways", "to some extent", "relatively", "fairly", "quite", "a bit", "possibly"],
    "es": ["quizá", "quizás", "tal vez", "algo así", "un poco", "creo que", "supongo", "probablemente", "parece",
           "en cierto modo", "relativamente", "bastante", "posiblemente"],
}
HANDWAVE = {
    "en": ["somehow", "and then it just", "just works", "obviously", "of course", "everyone knows", "it is known",
           "basically", "magically", "and so on", "etc.", "you know", "clearly"],
    "es": ["de alguna manera", "de algún modo", "y luego simplemente", "obviamente", "evidentemente", "todo el mundo sabe",
           "básicamente", "por arte de magia", "y así sucesivamente", "etc."],
}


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


def count_words(text):
    return len(re.findall(r"[\w'’-]+", text, re.UNICODE))


def find_phrases(lines, phrases):
    hits = []
    for i, line in enumerate(lines, 1):
        low = line.lower()
        for ph in phrases:
            for m in re.finditer(r"(?<!\w)" + re.escape(ph) + r"(?!\w)", low):
                hits.append({"line": i, "phrase": ph})
    return hits


def analyse(text, lang="en", max_sentence=30, max_hedges=3.0):
    lines = text.splitlines()
    body = "\n".join(l for l in lines if not l.lstrip().startswith("#"))
    sents = sentences(body)
    lens = [count_words(s) for s in sents] or [0]
    n = count_words(body)
    hedges = find_phrases(lines, HEDGES[lang])
    waves = find_phrases(lines, HANDWAVE[lang])
    long_n = sum(1 for x in lens if x > max_sentence)
    per100 = round(100 * len(hedges) / n, 2) if n else 0.0
    flags = []
    if n and n < 150:
        flags.append("TOO-SHORT")
    if sents and long_n / len(sents) > 0.15:
        flags.append("LONG-SENTENCES")
    if per100 > max_hedges:
        flags.append("HEDGY")
    if waves:
        flags.append("HANDWAVE")
    return {
        "words": n,
        "sentences": len(sents),
        "paragraphs": len([p for p in re.split(r"\n\s*\n", body) if p.strip()]),
        "mean_sentence_words": round(sum(lens) / len(lens), 1),
        "longest_sentence_words": max(lens),
        "sentences_over_limit": long_n,
        "hedges": len(hedges),
        "hedges_per_100_words": per100,
        "handwave": waves,
        "open_questions": sum(1 for s in sents if s.endswith("?")),
        "todo_markers": len(re.findall(r"\b(TODO|FIXME|\?\?\?)", text)),
        "flags": flags,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--lang", choices=["en", "es"], default="en")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--max-sentence", type=int, default=30)
    ap.add_argument("--max-hedges", type=float, default=3.0)
    a = ap.parse_args()
    try:
        with open(a.file, encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        print("cannot read:", e, file=sys.stderr)
        sys.exit(2)
    r = analyse(text, a.lang, a.max_sentence, a.max_hedges)
    if a.json:
        print(json.dumps(r, indent=2, ensure_ascii=False))
        return
    print("words %d | sentences %d | paragraphs %d" % (r["words"], r["sentences"], r["paragraphs"]))
    print("sentence length: mean %s, longest %d, over %d words: %d" % (r["mean_sentence_words"], r["longest_sentence_words"], a.max_sentence, r["sentences_over_limit"]))
    print("hedges: %d (%s per 100 words)" % (r["hedges"], r["hedges_per_100_words"]))
    for h in r["handwave"][:12]:
        print("  hand-wave line %d: %s" % (h["line"], h["phrase"]))
    print("open questions: %d | todo markers: %d" % (r["open_questions"], r["todo_markers"]))
    print("flags:", ", ".join(r["flags"]) or "none")


if __name__ == "__main__":
    main()
