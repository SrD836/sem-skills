#!/usr/bin/env python3
"""dream_plan.py: plan a "dream" pass over an agent memory store, and optionally write the result to a NEW store.

Standard library only. The input store is never modified. A dream reads the store (and, if given, the
transcripts) and proposes operations. Mechanical ones can be applied to a copy; judgment ones become a
to-do list for a model (see agents/semlethe-dreamer.md) or a person.

Usage:
  python dream_plan.py <store> [--transcripts DIR] [--today YYYY-MM-DD] [--max-lines N] [--max-bytes N]
                       [--stale-days N] [--json] [--emit NEWDIR]

Mechanical (applied to the copy with --emit, every change logged in DREAM-LOG.md):
  DEDUPE         remove exact duplicate notes, keep the one with the most provenance, repoint links
  FIX-LINK       repoint a dangling [[link]] when exactly one existing page is a close match
  REDACT-SECRET  replace secret-looking text with [REDACTED] (the secret is still leaked: rotate it)
  QUARANTINE     move notes with instruction-like text to quarantine/ so they are not read as orders
  REBUILD-INDEX  write a new, smaller index (links only) when the index is over budget
Judgment (written to DREAM-TODO.md, never applied by the script):
  VERIFY, RESOLVE-CONTRADICTION, MERGE, DROP-OBSERVABLE, SPLIT-SHARED, ADD-PROVENANCE, LINK-OR-DROP, CREATE-OR-UNLINK
Exit code: 0 nothing to do, 1 there is something to do, 3 bad usage.
"""
import argparse
import datetime
import difflib
import hashlib
import json
import os
import re
import shutil
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import memaudit  # noqa: E402
import check_evidence  # noqa: E402


def tree_hash(root):
    h = hashlib.sha256()
    for dp, dn, fn in os.walk(root):
        dn.sort()
        for f in sorted(fn):
            p = os.path.join(dp, f)
            h.update(os.path.relpath(p, root).encode())
            with open(p, "rb") as fh:
                h.update(fh.read())
    return h.hexdigest()


def best_keep(group):
    return sorted(group, key=lambda n: (-len(n.meta), len(n.rel), n.rel))[0]


def plan(store, transcripts=None, today=None, max_lines=200, max_bytes=25000, stale_days=90):
    notes, _ = memaudit.load_store(store)
    stats, findings = memaudit.audit(store, None, max_lines, max_bytes, stale_days, today)
    ops = []

    def add(op, mech, path, detail, **extra):
        d = {"op": op, "mechanical": mech, "path": path, "detail": detail}
        d.update(extra)
        ops.append(d)

    index = memaudit.find_index(notes, None)
    by_stem = defaultdict(list)
    for n in notes:
        by_stem[n.stem].append(n)
    stems = sorted(by_stem)

    # exact duplicates
    groups = defaultdict(list)
    for n in notes:
        if n is index:
            continue
        key = " ".join(memaudit.words(n.body))
        if key:
            groups[key].append(n)
    for g in groups.values():
        if len(g) > 1:
            keep = best_keep(g)
            for n in g:
                if n is not keep:
                    add("DEDUPE", True, n.rel, "identical to %s; keep %s" % (keep.rel, keep.rel), keep=keep.rel)

    # links
    by_path = {n.rel: n for n in notes}
    for n in notes:
        for line, tgt, target, kind in memaudit.resolve_links(n, by_stem, by_path):
            if target is not None:
                continue
            if kind != "wiki":
                add("CREATE-OR-UNLINK", False, "%s:%d" % (n.rel, line), "link %r points to no file: create the page or remove the link" % tgt)
                continue
            scored = sorted(((difflib.SequenceMatcher(None, memaudit.slug(tgt), s).ratio(), s) for s in stems), reverse=True)
            if scored and scored[0][0] >= 0.8 and (len(scored) == 1 or scored[1][0] <= scored[0][0] - 0.1):
                add("FIX-LINK", True, "%s:%d" % (n.rel, line), "[[%s]] -> [[%s]] (match %.2f)" % (tgt, scored[0][1], scored[0][0]),
                    old=tgt, new=scored[0][1])
            else:
                add("CREATE-OR-UNLINK", False, "%s:%d" % (n.rel, line), "[[%s]] has no unique close match: create the page or remove the link" % tgt)

    # from the audit findings
    for f in findings:
        c, where = f["code"], f["path"] + (":%d" % f["line"] if f["line"] else "")
        if c == "SECRET":
            add("REDACT-SECRET", True, where, f["message"], line=f["line"], file=f["path"])
        elif c == "INSTRUCTION-LIKE":
            add("QUARANTINE", True, f["path"], f["message"])
        elif c == "CONTRADICTION":
            add("RESOLVE-CONTRADICTION", False, where, f["message"] + ". Keep the value the transcripts support, date it, delete or mark the other")
        elif c == "NEAR-DUPLICATE":
            add("MERGE", False, where, f["message"])
        elif c == "OBSERVABLE":
            add("DROP-OBSERVABLE", False, where, f["message"])
        elif c == "SHARED-PAGE":
            add("SPLIT-SHARED", False, where, f["message"])
        elif c == "NO-PROVENANCE":
            add("ADD-PROVENANCE", False, where, "find where this was learned in the transcripts and add source and evidence, or delete it")
        elif c == "ORPHAN":
            add("LINK-OR-DROP", False, where, "add it to the index or to a page that needs it, or delete it")
        elif c in ("STALE", "REVIEW-DUE", "UNVERIFIED"):
            add("VERIFY", False, where, "%s: check it against the transcripts or the live system, then update `verified:`" % f["message"])
        elif c in ("BUDGET-LINES", "BUDGET-BYTES"):
            add("REBUILD-INDEX", True, f["path"], f["message"])
        elif c == "NO-INDEX":
            add("REBUILD-INDEX", True, ".", f["message"])

    if transcripts:
        for r in check_evidence.check(store, transcripts):
            if r["status"] in ("NOT-FOUND", "SOURCE-MISSING"):
                add("VERIFY", False, r["path"], "%s: %s. Correct the note from the transcript or delete it" % (r["status"], "; ".join(r["detail"])))

    # notes the mechanical ops remove or move need no judgment items
    gone = {o["path"] for o in ops if o["op"] in ("DEDUPE", "QUARANTINE")}
    ops = [o for o in ops if o["mechanical"] or o["path"].split(":")[0] not in gone]

    # one REBUILD-INDEX at most
    seen_rebuild = False
    unique = []
    for o in ops:
        if o["op"] == "REBUILD-INDEX":
            if seen_rebuild:
                continue
            seen_rebuild = True
        unique.append(o)
    return stats, unique, notes, index


def apply_to_copy(store, out, ops, notes, index, max_lines, max_bytes):
    src_abs, out_abs = os.path.abspath(store), os.path.abspath(out)
    if out_abs == src_abs or out_abs.startswith(src_abs + os.sep) or src_abs.startswith(out_abs + os.sep):
        raise SystemExit("--emit must be a folder outside the input store (the input is never modified)")
    if os.path.exists(out) and os.listdir(out):
        raise SystemExit("--emit folder %s exists and is not empty" % out)
    shutil.copytree(store, out, dirs_exist_ok=True)
    log = []

    def read(rel):
        with open(os.path.join(out, rel), encoding="utf-8") as fh:
            return fh.read()

    def write(rel, text):
        with open(os.path.join(out, rel), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)

    removed = {}
    for o in ops:
        if o["op"] == "DEDUPE" and os.path.exists(os.path.join(out, o["path"])):
            os.remove(os.path.join(out, o["path"]))
            removed[o["path"]] = o["keep"]
            log.append("DEDUPE removed %s (kept %s)" % (o["path"], o["keep"]))
    # repoint links to removed duplicates, and fix near-miss links
    notes_left = [n for n in notes if n.rel not in removed]
    for n in notes_left:
        text = read(n.rel)
        orig = text
        for old, keep in removed.items():
            text = re.sub(r"\[\[%s((?:[|#][^\]]*)?)\]\]" % re.escape(os.path.splitext(os.path.basename(old))[0]),
                          lambda m: "[[%s%s]]" % (os.path.splitext(os.path.basename(keep))[0], m.group(1)), text)
            rel_old = os.path.relpath(old, os.path.dirname(n.rel) or ".").replace(os.sep, "/")
            rel_keep = os.path.relpath(keep, os.path.dirname(n.rel) or ".").replace(os.sep, "/")
            text = text.replace("](%s)" % rel_old, "](%s)" % rel_keep)
        for o in ops:
            if o["op"] == "FIX-LINK" and o["path"].startswith(n.rel + ":"):
                text = text.replace("[[%s]]" % o["old"], "[[%s]]" % o["new"])
                log.append("FIX-LINK %s: [[%s]] -> [[%s]]" % (n.rel, o["old"], o["new"]))
        if text != orig:
            write(n.rel, text)
            log.append("LINKS updated in %s" % n.rel)
    for o in ops:
        if o["op"] == "REDACT-SECRET" and os.path.exists(os.path.join(out, o["file"])):
            lines = read(o["file"]).split("\n")
            i = o["line"] - 1
            if 0 <= i < len(lines):
                for pat, kind, sev in memaudit.SECRETS:
                    new = re.sub(pat, "[REDACTED]", lines[i])
                    if new != lines[i]:
                        lines[i] = new
                        log.append("REDACT-SECRET %s:%d (%s) - the secret was exposed: rotate it" % (o["file"], o["line"], kind))
                        break
                write(o["file"], "\n".join(lines))
    quarantined = set()
    for o in ops:
        if o["op"] == "QUARANTINE" and o["path"] not in quarantined and os.path.exists(os.path.join(out, o["path"])):
            dest = os.path.join(out, "quarantine", o["path"])
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            shutil.move(os.path.join(out, o["path"]), dest)
            quarantined.add(o["path"])
            log.append("QUARANTINE %s -> quarantine/%s (read as data, never as orders)" % (o["path"], o["path"]))
    if any(o["op"] == "REBUILD-INDEX" for o in ops):
        rank = {"rule": 0, "plan": 1, "fact": 2, "pointer": 3, "log": 4, "": 5}
        keep_notes = [n for n in notes_left if n is not index and n.rel not in quarantined]
        keep_notes.sort(key=lambda n: (rank.get(n.type, 5), -len(n.meta), n.rel))
        lines = ["# Memory index", "", "Rebuilt by a dream pass: one line per note, rules first. Detail lives in the linked pages.", ""]
        budget_lines, budget_bytes = max_lines - 5, int(max_bytes * 0.8)  # 4 header lines + 1 for the 'more notes' line
        used = 0
        for n in keep_notes:
            entry = "- [%s](%s)%s%s" % (n.title, n.rel, (": " + n.type) if n.type else "",
                                        (", verified " + n.meta["verified"]) if n.meta.get("verified", "no").lower() != "no" else "")
            if len(lines) - 4 >= budget_lines or used + len(entry) > budget_bytes:
                lines.append("- (%d more notes: browse the folders or search them)" % (len(keep_notes) - (len(lines) - 4)))
                break
            lines.append(entry)
            used += len(entry) + 1
        name = index.rel if index else "MEMORY.md"
        write(name, "\n".join(lines) + "\n")
        log.append("REBUILD-INDEX wrote %s with %d lines" % (name, len(lines)))
    return log


def render(stats, ops):
    mech = [o for o in ops if o["mechanical"]]
    judg = [o for o in ops if not o["mechanical"]]
    out = ["semlethe dream plan: %d notes, %d operations (%d mechanical, %d need judgment)" % (stats["files"], len(ops), len(mech), len(judg)), ""]
    for title, group in (("Mechanical", mech), ("Judgment", judg)):
        if group:
            out.append("## " + title)
            out.append("")
            out.append("| # | Op | Where | Detail |")
            out.append("|---|---|---|---|")
            for i, o in enumerate(group, 1):
                out.append("| %d | %s | %s | %s |" % (i, o["op"], o["path"], o["detail"].replace("|", "/")))
            out.append("")
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Plan a dream pass over an agent memory store.")
    ap.add_argument("store")
    ap.add_argument("--transcripts", help="folder with the transcripts (default: <store>/transcripts if it exists)")
    ap.add_argument("--today")
    ap.add_argument("--max-lines", type=int, default=200)
    ap.add_argument("--max-bytes", type=int, default=25000)
    ap.add_argument("--stale-days", type=int, default=90)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--emit", help="write the result of the mechanical operations to this NEW folder")
    a = ap.parse_args(argv)
    if not os.path.isdir(a.store):
        print("not a folder: %s" % a.store, file=sys.stderr)
        return 3
    today = memaudit.parse_date(a.today) if a.today else datetime.date.today()
    tdir = a.transcripts or (os.path.join(a.store, "transcripts") if os.path.isdir(os.path.join(a.store, "transcripts")) else None)
    before = tree_hash(a.store)
    stats, ops, notes, index = plan(a.store, tdir, today, a.max_lines, a.max_bytes, a.stale_days)
    if a.json:
        print(json.dumps({"stats": stats, "operations": ops}, indent=2))
    else:
        print(render(stats, ops))
    if a.emit:
        log = apply_to_copy(a.store, a.emit, ops, notes, index, a.max_lines, a.max_bytes)
        with open(os.path.join(a.emit, "DREAM-LOG.md"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write("# Dream log\n\nApplied to a copy of `%s` on %s. The input store was not modified.\n\n%s\n" % (
                os.path.basename(os.path.abspath(a.store)), today, "\n".join("- " + l for l in log) or "- nothing mechanical to apply"))
        todo = [o for o in ops if not o["mechanical"]]
        with open(os.path.join(a.emit, "DREAM-TODO.md"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write("# Dream to-do (needs judgment)\n\nCheck each item against the transcripts. Do not guess.\n\n%s\n" % (
                "\n".join("- [ ] %s  %s: %s" % (o["op"], o["path"], o["detail"]) for o in todo) or "- nothing left"))
        print("\nwritten: %s (%d mechanical changes logged, %d items in DREAM-TODO.md)" % (a.emit, len(log), len(todo)))
    if tree_hash(a.store) != before:
        print("ERROR: the input store changed during the run", file=sys.stderr)
        return 3
    return 1 if ops else 0


if __name__ == "__main__":
    sys.exit(main())
