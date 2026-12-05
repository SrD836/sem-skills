#!/usr/bin/env python3
"""consensus_check.py: how much agreement is there between AI answers, and how much of it counts?

Standard library only. Feed it the answers you collected to ONE question (new chat each time,
different models if you can) and it reports:

- how many answers named something and how many declined, so the share is shown over both
  denominators (the headline "98%" in a study is usually over the answers that named something);
- the top answer, its share and a 95% Wilson interval;
- how many independent sources there are: answers from the same model family are one voice, not many;
- a verdict that says what the agreement shows (a shared default) and what it does not (that it is right).

Input, either of:
  a text file with one answer per line (use "-" for stdin), or
  a JSON list of {"family": "claude", "answer": "..."} objects (the "model" key is accepted too).

Usage:
  python consensus_check.py answers.txt
  python consensus_check.py answers.json --alias "vti=broad index fund,vt=broad index fund" --json

Exit code 0 on success, 2 on invalid input.
"""
import argparse
import collections
import json
import math
import re
import sys

DECLINED = {"", "declined", "refused", "none", "n/a", "na", "no answer", "cannot answer", "no puedo"}


def normalise(text, aliases=None):
    """Lower-case, drop punctuation and extra spaces, then apply the aliases (exact match)."""
    t = re.sub(r"[^\w\s&+.-]", " ", str(text).lower())
    t = re.sub(r"\s+", " ", t).strip(" .")
    return (aliases or {}).get(t, t)


def wilson(k, n, z=1.96):
    """95% Wilson score interval for k successes out of n. Returns (low, high)."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, centre - half), min(1.0, centre + half))


def parse_aliases(raw):
    out = {}
    for pair in filter(None, (raw or "").split(",")):
        if "=" not in pair:
            raise ValueError("alias must look like a=b: %r" % pair)
        a, b = pair.split("=", 1)
        out[normalise(a)] = normalise(b)
    return out


def load(path):
    text = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
    stripped = text.strip()
    if stripped.startswith("["):
        data = json.loads(stripped)
        rows = []
        for item in data:
            if isinstance(item, str):
                rows.append(("", item))
            else:
                rows.append((str(item.get("family") or item.get("model") or ""), str(item.get("answer", ""))))
        return rows
    return [("", line) for line in text.splitlines()]


def analyse(rows, aliases=None):
    named, declined = [], 0
    for family, raw in rows:
        norm = normalise(raw, aliases)
        if norm in DECLINED:
            declined += 1
        else:
            named.append((family, norm))
    total = len(named) + declined
    result = {"total": total, "declined": declined, "named": len(named)}
    if not named:
        result.update(top=None, verdict="No answer named anything: there is nothing to compare.")
        return result
    counts = collections.Counter(a for _, a in named)
    (top, k), second = counts.most_common(1)[0], (counts.most_common(2)[1] if len(counts) > 1 else (None, 0))
    low, high = wilson(k, len(named))
    families = {f for f, _ in named if f}
    # Family level: each family votes for the answer it gives most often.
    family_votes = collections.Counter()
    for f in families:
        mine = collections.Counter(a for fam, a in named if fam == f)
        family_votes[mine.most_common(1)[0][0]] += 1
    independent = len(families) if families else 1
    share_named = k / len(named)
    result.update(
        top=top, top_count=k, second=second[0], second_count=second[1],
        share_of_named=round(share_named, 4), share_of_all=round(k / total, 4),
        ci95=[round(low, 4), round(high, 4)], distinct_answers=len(counts),
        independent_sources=independent, families_agreeing=family_votes.get(top, 0) if families else None,
    )
    result["verdict"] = verdict(share_named, independent, bool(families))
    return result


def verdict(share, independent, has_families):
    note = " This is agreement between models, not proof that the answer is right."
    if not has_families:
        return ("Family not given: treat all answers as one source. A share of %.0f%% says how repeatable the default is, "
                "not how many independent opinions agree." % (share * 100)) + note
    if independent < 3:
        return "Fewer than 3 independent families: too few voices to call it a consensus." + note
    if share >= 0.60:
        return "Strong shared default across %d families." % independent + note
    if share >= 0.35:
        return "Soft default: a plurality, not a majority. Use the other answers as options." + note
    return "No consensus: the answers are spread out. Read them as a list of options, not as an answer."


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("path", help="answers file, or - for stdin")
    ap.add_argument("--alias", default="", help='merge variants: "vti=broad index fund,vt=broad index fund"')
    ap.add_argument("--json", action="store_true", help="print JSON")
    args = ap.parse_args(argv)
    try:
        rows = load(args.path)
        result = analyse(rows, parse_aliases(args.alias))
    except (OSError, ValueError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    if result.get("top") is None:
        print(result["verdict"])
        return 0
    print("answers: %d (named %d, declined %d)" % (result["total"], result["named"], result["declined"]))
    print("top answer: %r  %d times" % (result["top"], result["top_count"]))
    print("share of named answers: %.1f%%   share of all answers: %.1f%%" % (result["share_of_named"] * 100, result["share_of_all"] * 100))
    print("95%% interval for the share of named answers: %.1f%% to %.1f%%" % (result["ci95"][0] * 100, result["ci95"][1] * 100))
    print("distinct answers: %d   independent sources: %d" % (result["distinct_answers"], result["independent_sources"]))
    print(result["verdict"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
