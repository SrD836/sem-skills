#!/usr/bin/env python3
"""check_evidence.py: check that the evidence quotes in memory notes really appear in the transcripts.

Standard library only. It reads files and never changes them.

Usage:
  python check_evidence.py <store-dir> [--transcripts DIR] [--json] [--strict]

For every note with `evidence: "quote"` (several quotes separated by " || ") it looks for the quote in the
transcript files, ignoring case, punctuation and line breaks. Results per note:
  VERIFIED        every quote found (file:line shown)
  NOT-FOUND       a quote is in no transcript: the note may be wrong, paraphrased or invented
  SOURCE-MISSING  `source:` names a file that does not exist
  NO-EVIDENCE     a rule or fact with no evidence field (only an error with --strict)
A quote found does not prove the note's conclusion. It proves the note did not invent its ground truth.
Exit code: 0 all good, 1 at least one NOT-FOUND or SOURCE-MISSING (or NO-EVIDENCE with --strict), 3 bad usage.
"""
import argparse
import bisect
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import memaudit  # noqa: E402


def norm(text):
    return " ".join(re.findall(r"[a-z0-9]+", text.lower()))


class Transcript:
    def __init__(self, rel, text):
        self.rel = rel
        norm_lines = [norm(l) for l in text.split("\n")]
        self.joined = ""
        self.starts = []  # offset in joined where each original line begins
        for l in norm_lines:
            self.starts.append(len(self.joined))
            self.joined += l + " "

    def find(self, quote):
        pos = self.joined.find(quote)
        if pos < 0:
            return None
        return bisect.bisect_right(self.starts, pos)  # 1-based line number


def load_transcripts(folder):
    out = []
    for dp, dn, fn in os.walk(folder):
        dn[:] = sorted(d for d in dn if not d.startswith("."))
        for f in sorted(fn):
            if os.path.splitext(f)[1].lower() in (".md", ".txt", ".log", ".jsonl", ".json"):
                full = os.path.join(dp, f)
                try:
                    with open(full, encoding="utf-8", errors="replace") as fh:
                        out.append(Transcript(os.path.relpath(full, folder).replace(os.sep, "/"), fh.read()))
                except OSError:
                    pass
    return out


def looks_like_path(source):
    s = source.strip()
    return bool(s) and not re.match(r"^(https?:|user\b|operator\b)", s, re.I) and (
        "/" in s or re.search(r"\.(md|txt|log|json|jsonl)(#.*)?$", s))


def check(store, transcripts_dir):
    notes, _ = memaudit.load_store(store)
    transcripts = load_transcripts(transcripts_dir)
    results = []
    for n in notes:
        if n.rel in memaudit.INDEX_NAMES:
            continue
        ev = n.meta.get("evidence", "")
        res = {"path": n.rel, "type": n.type, "status": None, "detail": []}
        src = n.meta.get("source", "")
        if src and looks_like_path(src):
            ref = src.split("#")[0]
            cands = [os.path.join(store, ref), os.path.join(transcripts_dir, ref),
                     os.path.join(transcripts_dir, os.path.basename(ref)), ref]
            if not any(os.path.isfile(c) for c in cands):
                res["status"] = "SOURCE-MISSING"
                res["detail"].append("source %s does not exist" % src)
        if ev:
            quotes = [q.strip().strip("\"'") for q in ev.split("||") if q.strip()]
            missing = []
            for q in quotes:
                nq = norm(q)
                hit = None
                for t in transcripts:
                    line = t.find(nq) if nq else None
                    if line:
                        hit = "%s:%d" % (t.rel, line)
                        break
                if hit:
                    res["detail"].append("found %r at %s" % (q[:60], hit))
                else:
                    missing.append(q)
                    res["detail"].append("NOT FOUND %r" % q[:80])
            if missing and res["status"] is None:
                res["status"] = "NOT-FOUND"
            elif res["status"] is None:
                res["status"] = "VERIFIED"
        elif res["status"] is None:
            if n.type in ("rule", "fact"):
                res["status"] = "NO-EVIDENCE"
            else:
                continue
        results.append(res)
    return results


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check evidence quotes of memory notes against transcripts.")
    ap.add_argument("store")
    ap.add_argument("--transcripts", help="folder with the transcripts (default: <store>/transcripts)")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--strict", action="store_true", help="count NO-EVIDENCE as a failure")
    a = ap.parse_args(argv)
    tdir = a.transcripts or os.path.join(a.store, "transcripts")
    if not os.path.isdir(a.store) or not os.path.isdir(tdir):
        print("need a store folder and a transcripts folder (looked for %s)" % tdir, file=sys.stderr)
        return 3
    results = check(a.store, tdir)
    if a.json:
        print(json.dumps(results, indent=2))
    else:
        counts = {}
        for r in results:
            counts[r["status"]] = counts.get(r["status"], 0) + 1
        print("semlethe check_evidence  store=%s  transcripts=%s" % (a.store, tdir))
        print("  ".join("%s %d" % (k, v) for k, v in sorted(counts.items())) or "no notes with evidence or rules/facts")
        for r in results:
            print("%-15s %s" % (r["status"], r["path"]))
            if r["status"] != "VERIFIED":
                for d in r["detail"]:
                    print("                  " + d)
    bad = {"NOT-FOUND", "SOURCE-MISSING"} | ({"NO-EVIDENCE"} if a.strict else set())
    return 1 if any(r["status"] in bad for r in results) else 0


if __name__ == "__main__":
    sys.exit(main())
