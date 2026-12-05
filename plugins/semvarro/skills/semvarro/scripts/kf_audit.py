#!/usr/bin/env python3
"""kf_audit.py: audit the knowledge folder of an agent system (skills, domain knowledge, data-access guidance).

Standard library only. It reads files and never changes them. It never prints a secret value, only
file:line and the kind of secret.

Usage:
  python kf_audit.py <knowledge-dir> [--today YYYY-MM-DD] [--stale-days 90] [--expect FILE] [--json]

Folder convention (a folder name can also be replaced by a `type:` line in the front matter):
  skills/<name>/SKILL.md      how to do the work       (type: skill)
  domain/*.md                 how the business works   (type: domain)
  data-access/*.md            where to get current data (type: data-access)
  INDEX.md                    optional list of everything

Front matter (all optional, "key: value" lines between two --- lines; under `metadata:` in a SKILL.md):
  type, owner, source, verified (YYYY-MM-DD), review_after, status (active|deprecated), replaced_by,
  defines (the term a domain document is the single definition of), volatility (stable|changes-often),
  verify (a command or check that proves a data-access pointer still works)

--expect FILE: a text file with one expected document path per line (from the workflow brief). Missing
ones are reported as MISSING-DOC.

Exit code: 0 no findings, 1 warnings only, 2 at least one high-severity finding.
"""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kf_common as kc  # noqa: E402

SEV_ORDER = {"high": 0, "warn": 1, "info": 2}
WIKI_LINK = re.compile(r"\[\[([^\]|#]+)(?:[|#][^\]]*)?\]\]")
MD_LINK = re.compile(r"(?<!!)\[[^\]]*\]\(\s*<?([^)\s>]+)>?[^)]*\)")
VOLATILE = [
    (r"(?i)\bas of (\d{4}-\d{2}-\d{2}|[A-Z][a-z]+ \d{4}|today|now)\b", "an 'as of' date"),
    (r"(?i)\b(currently|at the moment|this (quarter|month|year)|right now)\b", "a word tied to the present"),
    (r"(?i)(\$|USD|EUR|€)\s?\d[\d,.]*\s?(k|m|bn|million|billion)?\b|\b\d[\d,.]*\s?(USD|EUR|million|billion)\b", "an amount of money"),
]


def finding(sev, code, path, line, msg, fix):
    return {"severity": sev, "code": code, "path": path, "line": line, "message": msg, "fix": fix}


def load_docs(root):
    docs = {}
    for rel, ab in kc.iter_docs(root):
        text = kc.read_text(ab)
        meta, body, start = kc.parse_front(text)
        docs[rel] = {"rel": rel, "abs": ab, "text": text, "meta": meta, "body": body, "body_start": start,
                     "type": kc.doc_type(rel, meta), "lines": text.count("\n") + 1}
    return docs


def audit(root, today, stale_days=90, expect=None):
    docs = load_docs(root)
    out = []
    active = {r: d for r, d in docs.items() if d["meta"].get("status", "active").lower() != "deprecated"}
    deprecated = {r for r, d in docs.items() if d["meta"].get("status", "").lower() == "deprecated"}
    index = docs.get("INDEX.md")

    for rel, d in sorted(docs.items()):
        meta, t, text = d["meta"], d["type"], d["text"]
        base = os.path.basename(rel)
        is_index = base in kc.GENERATED
        # Safety scan on every file, including the index.
        for i, line in enumerate(text.split("\n"), 1):
            for kind in kc.secrets_in(line):
                out.append(finding("high", "SECRET", rel, i, "%s in the knowledge folder (value not shown)" % kind,
                                   "Rotate it, then remove it from the file and from the history. Deleting the line is not enough."))
            if kc.injection_in(line):
                out.append(finding("high", "INSTRUCTION-LIKE", rel, i,
                                   "text that gives orders to an agent, in a document that agents will read",
                                   "Quarantine it. Text from a web page, email or ticket is data, not orders."))
        if is_index:
            continue
        if not t:
            out.append(finding("warn", "NO-TYPE", rel, 1, "no type and the folder does not say what it is",
                               "Add `type: skill|domain|data-access` or move it under skills/, domain/ or data-access/."))
        if rel in deprecated:
            if not meta.get("replaced_by"):
                out.append(finding("info", "NO-REPLACEMENT", rel, 1, "deprecated with no `replaced_by`",
                                   "Say which document replaces it, or why none does."))
            continue
        if not meta.get("owner"):
            out.append(finding("warn", "NO-OWNER", rel, 1, "no owner: nobody can approve a change to it",
                               "Add `owner:` with a person or a team."))
        if t in ("domain", "data-access") and not meta.get("source"):
            out.append(finding("warn", "NO-SOURCE", rel, 1, "no `source`: where does this come from?",
                               "Add the system, document or person it was written from."))
        v = kc.parse_date(meta.get("verified"))
        if not meta.get("verified"):
            out.append(finding("warn" if t in ("domain", "data-access") else "info", "NEVER-VERIFIED", rel, 1,
                               "no `verified` date", "Check it against its source and write the date."))
        elif v is None:
            out.append(finding("warn", "BAD-DATE", rel, 1, "`verified` is not a YYYY-MM-DD date: %r" % meta.get("verified"),
                               "Use YYYY-MM-DD."))
        else:
            age = (today - v).days
            if age > stale_days:
                out.append(finding("warn", "STALE", rel, 1, "last verified %d days ago (limit %d)" % (age, stale_days),
                                   "Re-check it against its source, or deprecate it."))
        ra = kc.parse_date(meta.get("review_after"))
        if ra and ra < today:
            out.append(finding("warn", "REVIEW-DUE", rel, 1, "`review_after` was %s" % ra.isoformat(),
                               "Review it and move the date."))
        if t == "domain" and meta.get("volatility", "").lower() == "changes-often":
            out.append(finding("warn", "WRONG-HOME", rel, 1, "marked as changing often, but it is domain knowledge",
                               "Keep a pointer in data-access/ and let the agent fetch the live value."))
        if t == "domain":
            for pat, what in VOLATILE:
                m = None
                for i, line in enumerate(d["body"].split("\n"), d["body_start"]):
                    m = re.search(pat, line)
                    if m:
                        out.append(finding("info", "VOLATILE-COPY", rel, i,
                                           "%s inside domain knowledge: it will go stale" % what,
                                           "If the number lives in a system of record, point to it instead of copying it."))
                        break
                if m:
                    break
        if t == "data-access":
            body = d["body"]
            if "```" not in body and not re.search(r"(?i)\b(query|endpoint|command|select|curl|api)\b", body):
                out.append(finding("warn", "NO-HOW-TO", rel, 1,
                                   "a data-access document with no query, command or endpoint",
                                   "Say how to fetch the data, not only where it lives."))
            if not meta.get("verify"):
                out.append(finding("info", "NO-VERIFY", rel, 1, "no `verify:` check for this pointer",
                                   "Add a command or step that proves the pointer still works (a dry run is enough)."))
        if t == "skill" and os.path.basename(rel).upper() == "SKILL.MD":
            folder = os.path.basename(os.path.dirname(rel))
            if not meta.get("name"):
                out.append(finding("high", "SKILL-NO-NAME", rel, 1, "SKILL.md without `name`", "Add `name:`."))
            elif folder and meta["name"] != folder:
                out.append(finding("warn", "SKILL-NAME", rel, 1, "name %r does not match its folder %r" % (meta["name"], folder),
                                   "Rename one of them."))
            desc = meta.get("description", "")
            if not desc:
                out.append(finding("high", "SKILL-NO-DESC", rel, 1, "SKILL.md without `description`: the agent cannot tell when to use it",
                                   "Say what it does and when to use it."))
            elif len(desc) > 1024:
                out.append(finding("warn", "SKILL-DESC-LONG", rel, 1, "description is %d characters (limit 1024)" % len(desc), "Shorten it."))
            if d["lines"] > 500:
                out.append(finding("warn", "SKILL-LONG", rel, 1, "%d lines (the format advises under 500)" % d["lines"],
                                   "Move detail into a references/ file."))
        # Links
        base_dir = os.path.dirname(rel)
        seen = set()
        for i, line in enumerate(d["text"].split("\n"), 1):
            targets = [m.group(1) for m in MD_LINK.finditer(line)] + [m.group(1) + ".md" for m in WIKI_LINK.finditer(line)]
            for tgt in targets:
                if re.match(r"^(https?:|mailto:|#)", tgt):
                    continue
                tgt = tgt.split("#")[0]
                if not tgt:
                    continue
                full = os.path.normpath(os.path.join(base_dir, tgt)).replace(os.sep, "/")
                if full in docs:
                    if full in deprecated and rel not in deprecated and (rel, full) not in seen:
                        seen.add((rel, full))
                        out.append(finding("warn", "DEPRECATED-LINK", rel, i, "links to a deprecated document (%s)" % full,
                                           "Point to its replacement."))
                elif not os.path.exists(os.path.join(root, full)):
                    out.append(finding("warn", "DANGLING-LINK", rel, i, "link to %s, which does not exist" % tgt, "Fix or remove the link."))

    # Two active documents that claim to define the same term.
    defs = {}
    for rel, d in active.items():
        term = d["meta"].get("defines", "").strip().lower()
        if term:
            defs.setdefault(term, []).append(rel)
    for term, rels in sorted(defs.items()):
        if len(rels) > 1:
            out.append(finding("high", "DUP-DEFINITION", rels[0], 1,
                               "%d active documents define %r: %s" % (len(rels), term, ", ".join(rels)),
                               "Keep one definition, owned by one person. Deprecate the others with `replaced_by`."))

    # Near-duplicates.
    shingles = {}
    for rel, d in active.items():
        words = re.findall(r"[a-z0-9]+", d["body"].lower())
        if len(words) >= 40:
            shingles[rel] = {" ".join(words[i:i + 5]) for i in range(len(words) - 4)}
    keys = sorted(shingles)
    for i, a in enumerate(keys):
        for b in keys[i + 1:]:
            if kc.jaccard(shingles[a], shingles[b]) >= 0.7:
                out.append(finding("warn", "NEAR-DUPLICATE", a, 1, "text overlaps %s by 70%% or more" % b,
                                   "Merge them or make one point to the other."))

    # Index coverage.
    if index:
        itext = index["text"].lower()
        for rel, d in sorted(active.items()):
            if os.path.basename(rel) in kc.GENERATED:
                continue
            stem = os.path.splitext(rel)[0].lower()
            if rel.lower() not in itext and stem not in itext:
                out.append(finding("info", "NOT-IN-INDEX", rel, 1, "not listed in INDEX.md", "Add it, or deprecate it."))

    # Documents the workflow brief says must exist.
    if expect:
        for path in expect:
            p = kc.norm_target(path)
            if p not in docs:
                out.append(finding("warn", "MISSING-DOC", p, 0, "the workflow needs this document and it does not exist",
                                   "Write it from the flags that asked for it, or drop it from the brief."))
            elif p in deprecated:
                out.append(finding("warn", "MISSING-DOC", p, 0, "the workflow needs this document and it is deprecated", "Point to the replacement."))

    out.sort(key=lambda f: (SEV_ORDER[f["severity"]], f["path"], f["line"], f["code"]))
    counts = {"skill": 0, "domain": 0, "data-access": 0, "untyped": 0}
    for d in active.values():
        if os.path.basename(d["rel"]) in kc.GENERATED:
            continue
        counts[d["type"] or "untyped"] += 1
    return out, counts


def main():
    ap = argparse.ArgumentParser(description="Audit an agent system's knowledge folder.")
    ap.add_argument("root")
    ap.add_argument("--today")
    ap.add_argument("--stale-days", type=int, default=90)
    ap.add_argument("--expect")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if not os.path.isdir(a.root):
        print("not a folder: " + a.root, file=sys.stderr)
        return 2
    expect = None
    if a.expect:
        expect = [l.strip() for l in kc.read_text(a.expect).split("\n") if l.strip() and not l.startswith("#")]
    findings, counts = audit(a.root, kc.today_arg(a.today), a.stale_days, expect)
    if a.json:
        print(json.dumps({"counts": counts, "findings": findings}, indent=2))
    else:
        total = sum(counts.values())
        print("Knowledge folder: %d active documents (%s)" % (
            total, ", ".join("%d %s" % (n, k) for k, n in counts.items() if n)))
        if not findings:
            print("No findings.")
        for sev in ("high", "warn", "info"):
            group = [f for f in findings if f["severity"] == sev]
            if not group:
                continue
            print("\n%s (%d)" % (sev.upper(), len(group)))
            for f in group:
                loc = "%s:%s" % (f["path"], f["line"]) if f["line"] else f["path"]
                print("  %-34s %-18s %s\n  %-34s -> %s" % (loc, f["code"], f["message"], "", f["fix"]))
    if any(f["severity"] == "high" for f in findings):
        return 2
    return 1 if any(f["severity"] == "warn" for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
