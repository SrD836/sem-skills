#!/usr/bin/env python3
"""workspace.py: the folder that holds one thinking session (brief, frozen zeroth draft, versions, receipt).

Standard library only. Never touches anything outside the folder you name.

Usage:
  python workspace.py init <dir> --question "..." [--author human|agent|mixed] [--minutes 25]
  python workspace.py freeze <dir> <file>      copy <file> to v0-mess.md, record its hash, make it read-only
  python workspace.py status <dir>             stage reached, next step, and whether v0 was altered

Exit code: 0 fine, 2 the frozen v0 changed (or the folder is not a workspace).
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import stat
import sys

BRIEF = """# Brief

question: {question}
what I think I think (one or two sentences, written before drafting):
confidence now (0-100):
audience: me
time box (minutes): {minutes}
form of the final text:
"""

RECEIPT = """# Thinking receipt

question: {question}
v0_author: {author}
before:
before_confidence:
after:
after_confidence:
changed_my_mind: yes|no
surprises:
-
gaps_found:
- gap | closed-by: example|source|calc|dropped | open
plain_statement:
unchecked:
-
"""


def words(text):
    return len(re.findall(r"[\w'’-]+", text, re.UNICODE))


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def load_meta(d):
    p = os.path.join(d, "meta.json")
    if not os.path.isfile(p):
        sys.exit("not a workspace (no meta.json): " + d)
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def save_meta(d, meta):
    with open(os.path.join(d, "meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=2, ensure_ascii=False)


def cmd_init(a):
    os.makedirs(a.dir, exist_ok=True)
    if os.path.exists(os.path.join(a.dir, "meta.json")):
        sys.exit("workspace already exists: " + a.dir)
    meta = {"question": a.question, "v0_author": a.author, "minutes": a.minutes,
            "created": datetime.datetime.now().isoformat(timespec="seconds"), "v0": None}
    save_meta(a.dir, meta)
    files = {"brief.md": BRIEF.format(question=a.question, minutes=a.minutes),
             "receipt.md": RECEIPT.format(question=a.question, author=a.author),
             "junk.md": "# Junk buffer\n\nSentences you cannot bear to delete go here, not back into the text.\n",
             "ledger.json": json.dumps({"claims": []}, indent=2) + "\n"}
    for name, text in files.items():
        with open(os.path.join(a.dir, name), "w", encoding="utf-8") as f:
            f.write(text)
    print("workspace ready:", a.dir)
    print("next: fill brief.md, then write the mess (no deleting), then: workspace.py freeze", a.dir, "<draft>")


def cmd_freeze(a):
    meta = load_meta(a.dir)
    dest = os.path.join(a.dir, "v0-mess.md")
    if meta.get("v0"):
        sys.exit("v0 is already frozen; start a new workspace to start over")
    with open(a.file, encoding="utf-8") as f:
        text = f.read()
    n = words(text)
    with open(dest, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(dest, stat.S_IREAD)
    meta["v0"] = {"sha256": sha(dest), "words": n, "frozen": datetime.datetime.now().isoformat(timespec="seconds")}
    save_meta(a.dir, meta)
    print("v0 frozen: %d words, sha256 %s..." % (n, meta["v0"]["sha256"][:12]))
    if n < 150:
        print("note: under 150 words is a note, not a mess. Keep writing before you start sorting.")


def versions(d):
    out = []
    for name in os.listdir(d):
        m = re.fullmatch(r"v(\d+)-.*\.md", name)
        if m and int(m.group(1)) > 0:
            out.append((int(m.group(1)), name))
    return sorted(out)


def cmd_status(a):
    meta = load_meta(a.dir)
    d = a.dir
    ok = True
    have = lambda n: os.path.isfile(os.path.join(d, n))
    v0 = meta.get("v0")
    print("question:", meta["question"])
    print("v0 author:", meta["v0_author"])
    if v0 and have("v0-mess.md"):
        same = sha(os.path.join(d, "v0-mess.md")) == v0["sha256"]
        print("v0: frozen, %d words, %s" % (v0["words"], "intact" if same else "ALTERED AFTER FREEZE"))
        ok = same
    else:
        print("v0: not frozen")
    vs = versions(d)
    print("versions:", ", ".join(n for _, n in vs) or "none")
    claims = []
    try:
        with open(os.path.join(d, "ledger.json"), encoding="utf-8") as f:
            claims = json.load(f).get("claims", [])
    except (OSError, ValueError):
        pass
    openc = sum(1 for c in claims if c.get("status", "open") == "open")
    print("ledger: %d claims, %d open" % (len(claims), openc))
    receipt = open(os.path.join(d, "receipt.md"), encoding="utf-8").read() if have("receipt.md") else ""
    filled = bool(re.search(r"^plain_statement:\s*\S", receipt, re.M))
    print("receipt:", "filled" if filled else "empty")
    if not v0:
        nxt = "write the mess without deleting anything, then freeze it"
    elif not claims:
        nxt = "extract the claim ledger: python claims.py extract v0-mess.md --out ledger.json"
    elif openc:
        nxt = "test the %d open claims (example, counterexample, source, calc, reversal)" % openc
    elif len(vs) < 2:
        nxt = "tidy as a stranger: write v1, cut, move leftovers to junk.md; aim for 3 or 4 passes"
    elif not filled:
        nxt = "run the plain test and fill the thinking receipt"
    else:
        nxt = "run receipt_check.py, then ask the reviewer subagent for a cold read"
    print("next:", nxt)
    sys.exit(0 if ok else 2)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("init")
    p.add_argument("dir")
    p.add_argument("--question", required=True)
    p.add_argument("--author", choices=["human", "agent", "mixed"], default="human")
    p.add_argument("--minutes", type=int, default=25)
    p.set_defaults(f=cmd_init)
    p = sub.add_parser("freeze")
    p.add_argument("dir")
    p.add_argument("file")
    p.set_defaults(f=cmd_freeze)
    p = sub.add_parser("status")
    p.add_argument("dir")
    p.set_defaults(f=cmd_status)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
