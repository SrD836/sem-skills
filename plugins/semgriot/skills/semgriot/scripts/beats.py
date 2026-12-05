#!/usr/bin/env python3
"""Check the skeleton of a short story, script or video outline, beat by beat.

Standard library only. Usage:
    python beats.py script.txt [--product "ramen,AcmeBrand"] [--max-beat 6] [--hook-seconds 2] [--json]

Input format, one beat per line (blank lines and lines starting with # are ignored):

    LOGLINE: One sentence a viewer could retell to a friend.
    PRODUCT: words that name the product or brand, comma separated
    [0:00-0:02] The first line of the beat. {S:dish}
    [0:02-0:05] BUT the second beat answers it. {P:dish}

- Time codes are optional: [0:00-0:02], [0-2] or [0:02] (end = next start).
- {S:name} marks a setup (a promise, an object, a question), {P:name} marks its payoff.
- A beat may start with a connector (But, Therefore, So, Because, Then, And then...).

What it checks (all of these are heuristics, not measurements; the reasons are in
references/evidence.md): an open question in the first seconds, the product named
in the hook, the share of beats joined by cause (but/therefore) versus "and then",
setups without payoffs, very long beats, repeated beats and the logline.
Exit code 1 when a FAIL is found.
"""
import argparse
import json
import re
import sys

CAUSAL = ("but", "therefore", "so", "because", "however", "yet", "which means", "that's why",
          "that is why", "pero", "por lo tanto", "por eso", "porque", "sin embargo", "así que", "entonces")
ADDITIVE = ("and then", "then", "next", "also", "after that", "meanwhile", "plus", "and", "later",
            "y luego", "luego", "después", "además", "mientras tanto", "y")

TIME = re.compile(r"^\[\s*([0-9:.]+)\s*(?:-\s*([0-9:.]+))?\s*\]\s*")
TAG = re.compile(r"\{\s*([SP])\s*:\s*([A-Za-z0-9_-]+)\s*\}")


def to_seconds(s):
    parts = s.split(":")
    try:
        total = 0.0
        for p in parts:
            total = total * 60 + float(p)
        return total
    except ValueError:
        return None


def parse(text):
    meta = {"logline": "", "product": []}
    beats = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        m = re.match(r"^LOGLINE\s*:\s*(.*)$", line, re.I)
        if m:
            meta["logline"] = m.group(1).strip()
            continue
        m = re.match(r"^PRODUCT\s*:\s*(.*)$", line, re.I)
        if m:
            meta["product"] = [w.strip().lower() for w in m.group(1).split(",") if w.strip()]
            continue
        start = end = None
        tm = TIME.match(line)
        if tm:
            start = to_seconds(tm.group(1))
            end = to_seconds(tm.group(2)) if tm.group(2) else None
            line = line[tm.end():]
        tags = [(k, n.lower()) for k, n in TAG.findall(line)]
        line = TAG.sub("", line).strip()
        beats.append({"start": start, "end": end, "text": line, "tags": tags})
    # an open end takes the next start
    for i, b in enumerate(beats):
        if b["start"] is not None and b["end"] is None and i + 1 < len(beats):
            b["end"] = beats[i + 1]["start"]
    return meta, beats


def connector(text):
    low = text.lower().lstrip("\"'“¿¡ ")
    for c in sorted(CAUSAL + ADDITIVE, key=len, reverse=True):
        if re.match(r"^" + re.escape(c) + r"\b", low):
            return "causal" if c in CAUSAL else "additive"
    return "none"


def tokens(text):
    return set(re.findall(r"[a-záéíóúñü0-9']+", text.lower()))


def check(meta, beats, product, max_beat, hook_seconds):
    out = []

    def add(level, name, msg):
        out.append({"level": level, "check": name, "message": msg})

    if len(beats) < 3:
        add("FAIL", "beats", "Fewer than 3 beats: there is no structure to check yet.")
        return out

    # 1. hook window
    timed = beats[0]["start"] is not None
    hook = [b for b in beats if timed and b["start"] is not None and b["start"] < hook_seconds] or beats[:1]
    hook_text = " ".join(b["text"] for b in hook)
    opens = "?" in hook_text or any(k == "S" for b in hook for k, _ in b["tags"])
    if opens:
        add("OK", "hook_question", "The first %gs open a question or a setup." % hook_seconds)
    else:
        add("WARN", "hook_question", "No question mark or {S:} setup in the first %gs. Practitioner rule, not a measured effect: the hook should open a gap the end closes." % hook_seconds)

    # 2. product in the hook
    terms = [t for t in (product or meta["product"]) if t]
    hit = [t for t in terms if re.search(r"\b" + re.escape(t) + r"\b", hook_text, re.I)]
    if hit:
        add("WARN", "product_in_hook", "The hook names the product (%s). Practitioner observation, untested: viewers may file it as an ad. Say it as an ad anyway if it is one." % ", ".join(hit))
    elif terms:
        add("OK", "product_in_hook", "The product is not named in the hook.")

    # 3. connectors
    kinds = [connector(b["text"]) for b in beats[1:]]
    n = len(kinds)
    causal, additive, none = kinds.count("causal"), kinds.count("additive"), kinds.count("none")
    msg = "%d transitions: %d causal (but/therefore), %d additive (and then), %d with no connector." % (n, causal, additive, none)
    if additive / n > 1 / 3:
        add("WARN", "connectors", msg + " More than a third are 'and then'. Parker and Stone's rule: each beat should follow from the last by cause. A heuristic from two writers, not a study.")
    elif causal == 0:
        add("WARN", "connectors", msg + " No transition is marked as cause. Mark them (But, Therefore) or check each beat really follows from the last.")
    else:
        add("OK", "connectors", msg)

    # 4. ledger
    setups, payoffs = {}, {}
    for i, b in enumerate(beats):
        for k, name in b["tags"]:
            (setups if k == "S" else payoffs).setdefault(name, []).append(i + 1)
    bad = False
    for name, at in setups.items():
        if name not in payoffs:
            add("FAIL", "ledger", "Setup '%s' (beat %s) is never paid off. Pay it off or cut it." % (name, at[0]))
            bad = True
        elif min(payoffs[name]) <= min(at):
            add("FAIL", "ledger", "Payoff '%s' (beat %d) comes before or with its setup (beat %d)." % (name, min(payoffs[name]), min(at)))
            bad = True
    for name, at in payoffs.items():
        if name not in setups:
            add("WARN", "ledger", "Payoff '%s' (beat %d) has no setup. Plant it earlier or the payoff reads as luck." % (name, at[0]))
            bad = True
    if setups and not bad:
        add("OK", "ledger", "%d setup(s), all paid off in order." % len(setups))
    if not setups and not payoffs:
        add("WARN", "ledger", "No {S:}/{P:} tags. List what each beat promises and where it is paid off.")

    # 5. beat length
    if timed:
        longest = [(i + 1, b["end"] - b["start"]) for i, b in enumerate(beats)
                   if b["start"] is not None and b["end"] is not None and b["end"] - b["start"] > max_beat]
        total = max((b["end"] for b in beats if b["end"] is not None), default=None)
        if longest:
            add("WARN", "beat_length", "Beats over %gs: %s." % (max_beat, ", ".join("#%d (%gs)" % x for x in longest)))
        else:
            add("OK", "beat_length", "No beat over %gs%s." % (max_beat, "; total %gs" % total if total else ""))

    # 6. repeated beats
    rep = []
    for i in range(1, len(beats)):
        a, b = tokens(beats[i - 1]["text"]), tokens(beats[i]["text"])
        if a and b and len(a & b) / len(a | b) >= 0.7:
            rep.append(i + 1)
    if rep:
        add("WARN", "repeats", "Beat(s) %s nearly repeat the one before. Cut any beat that gives no new information." % ", ".join(map(str, rep)))
    else:
        add("OK", "repeats", "No beat repeats the one before.")

    # 7. logline
    ll = meta["logline"]
    if not ll:
        add("WARN", "logline", "No LOGLINE. If you cannot say it in one sentence, a viewer cannot retell it.")
    else:
        words = len(ll.split())
        sentences = len([s for s in re.split(r"[.!?]+\s", ll.strip()) if s.strip()])
        if words > 25 or sentences > 1:
            add("WARN", "logline", "Logline has %d words and %d sentence(s). Aim for one sentence of 25 words or fewer." % (words, sentences))
        else:
            add("OK", "logline", "Logline: %d words, one sentence." % words)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", help="beat file, or - for stdin")
    ap.add_argument("--product", default="", help="comma separated product or brand words")
    ap.add_argument("--max-beat", type=float, default=6.0)
    ap.add_argument("--hook-seconds", type=float, default=2.0)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    text = sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8").read()
    meta, beats = parse(text)
    product = [w.strip().lower() for w in a.product.split(",") if w.strip()]
    res = check(meta, beats, product, a.max_beat, a.hook_seconds)
    if a.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        for r in res:
            print("%-4s %-16s %s" % (r["level"], r["check"], r["message"]))
    return 1 if any(r["level"] == "FAIL" for r in res) else 0


if __name__ == "__main__":
    sys.exit(main())
