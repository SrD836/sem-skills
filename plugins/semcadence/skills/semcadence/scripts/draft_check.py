#!/usr/bin/env python3
"""Pre-publish check for a title, a quote post or a short post. Rules only, no model.

Usage:
  python draft_check.py --kind quote --text "True"
  python draft_check.py --kind quote --text "Only 3 of 10 got a reply within a day (my numbers, 40 posts)"
  python draft_check.py --kind title --text "How to double your bookmarks in 4 weeks"
  python draft_check.py --kind post  --text "..." [--title "..."]

Prints PASS, WARN or FAIL lines and exits 1 if there is a FAIL. It does not judge
whether the idea is good. It catches the things that are mechanical: an empty quote, a
promise nobody can keep, a title that is too long to read at a glance, a first line that
repeats the title, an all-caps shout. Standard library only.
"""
import argparse
import re
import sys

EMPTY = {"true", "this", "so true", "facts", "agreed", "agree", "exactly", "100%", "this.", "so this", "yes", "same", "wow", "big", "real", "based"}
PROMISES = [r"guarantee", r"will (make you|go) viral", r"\bgo viral\b", r"\b\d+x (your )?(followers|reach|views)", r"overnight", r"never fail", r"secret (hack|trick)", r"get rich"]
TEMPLATES = [
    (r"^how to .+ in .+", "How to [result] in [short time]"),
    (r"^if you.?re .+", "If you're [this person], [warning]"),
    (r"^full guide: how to .+", "Full guide: how to [result] on command"),
    (r"^the most important .+ in the next .+", "The most important [thing] in the next [time]"),
    (r"^how to become so .+ it feels .+", "How to become so [good] it feels illegal"),
    (r"^the psychology behind .+", "The psychology behind [a thing people want]"),
]


def check_quote(t):
    res = []
    words = re.findall(r"[\w'%-]+", t)
    plain = " ".join(words).lower()
    if plain in EMPTY or len(words) < 5:
        res.append(("FAIL", "Adds nothing: %d words. Add a number, your own example, a breakdown or where you disagree." % len(words)))
    else:
        adds = []
        if re.search(r"\d", t):
            adds.append("a number")
        if re.search(r"\b(for example|for instance|e\.g\.|my |i tried|i ran|we ran)\b", t, re.I):
            adds.append("an example of your own")
        if re.search(r"\b(but|however|i disagree|except|unless|not always)\b", t, re.I):
            adds.append("a limit or disagreement")
        if adds:
            res.append(("PASS", "Adds " + ", ".join(adds) + "."))
        else:
            res.append(("WARN", "No number, example or disagreement found. State what you add that the original does not have."))
    if len(words) < 12:
        res.append(("WARN", "Short: make sure it still makes sense to someone who never opens the original."))
    return res


def check_title(t):
    res = []
    n = len(t)
    if n > 100:
        res.append(("FAIL", "%d characters: too long to take in at a glance (aim for 70 or fewer)." % n))
    elif n > 70:
        res.append(("WARN", "%d characters: try to get to 70 or fewer." % n))
    else:
        res.append(("PASS", "%d characters." % n))
    hit = next((name for pat, name in TEMPLATES if re.search(pat, t.strip(), re.I)), None)
    res.append(("PASS", "Follows the template: " + hit + ".") if hit else ("WARN", "Matches none of the 6 templates; fine if the promise is clear."))
    if t.isupper() and len(t) > 12:
        res.append(("FAIL", "All caps."))
    res += promise_hits(t)
    if re.search(r"\b(you won't believe|shocking|insane)\b", t, re.I):
        res.append(("WARN", "Clickbait wording: the first line has to keep what the title promises."))
    return res


def promise_hits(t):
    out = []
    for p in PROMISES:
        m = re.search(p, t, re.I)
        if m:
            out.append(("FAIL", "Promises a result nobody can guarantee: %r." % m.group(0)))
    return out


def check_post(t, title=None):
    res = []
    first = t.strip().splitlines()[0] if t.strip() else ""
    words = len(re.findall(r"\S+", t))
    res.append(("PASS" if first else "FAIL", "First line: %r" % first[:80]))
    if title and first.strip().lower().rstrip(".:") == title.strip().lower().rstrip(".:"):
        res.append(("WARN", "The first line repeats the title. Use it to keep the promise with a concrete line."))
    if words > 280 and "\n" not in t.strip():
        res.append(("WARN", "%d words in one block." % words))
    res += promise_hits(t)
    if re.search(r"\b(retweet|repost|like) (if|this)\b", t, re.I):
        res.append(("WARN", "Engagement bait. Mute and not-interested are weighted heavily against."))
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--kind", choices=["quote", "title", "post"], required=True)
    ap.add_argument("--text", required=True)
    ap.add_argument("--title")
    a = ap.parse_args()
    res = {"quote": check_quote, "title": check_title}.get(a.kind, lambda t: check_post(t, a.title))(a.text)
    for level, msg in res:
        print("%s  %s" % (level, msg))
    return 1 if any(l == "FAIL" for l, _ in res) else 0


if __name__ == "__main__":
    sys.exit(main())
