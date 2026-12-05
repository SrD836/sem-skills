#!/usr/bin/env python3
"""apply_delta.py: apply a curator's reviewed changes to a NEW copy of the knowledge folder.

The input folder is never modified (its hash is checked before and after). Each change is small and
must say which signals it answers and quote the evidence. Standard library only (Python 3.8+).

Usage:
  python apply_delta.py <knowledge-dir> --deltas deltas.json --out <new-dir> [--events flags.jsonl]
                        [--today YYYY-MM-DD] [--max-share 0.5] [--proposal P-0001]

deltas.json is a list of operations:
  {"op": "replace",   "file": "data-access/x.md", "find": "exact old text", "replace": "new text",
   "signals": ["F-0001"], "evidence": "quote or trace line", "verified_by": "dry run OK", "approved_by": "Name"}
  {"op": "append",    "file": "...", "text": "text to add at the end", ...}
  {"op": "create",    "file": "domain/new.md", "text": "---\\ntype: domain\\nowner: Name\\n---\\nBody", ...}
  {"op": "deprecate", "file": "...", "replaced_by": "path or empty", "reason": "...", ...}
  {"op": "set",       "file": "...", "key": "verified", "value": "2026-12-04", ...}
Instead of "signals", a maintenance change may give "audit": "STALE" (the finding code it answers).

Rules (each refusal is listed, nothing is applied halfway for that operation):
  * `replace` needs the old text exactly once and may not touch more than --max-share of the file (default 0.5):
    that is the difference between a delta and a rewrite;
  * changes to a domain document need "approved_by" (its owner); to a data-access document, "verified_by"
    (what check passed); a change that answers a tainted signal needs "approved_by" from a person;
  * new text containing a secret or instruction-like text is refused;
  * nothing is ever deleted: `deprecate` marks a document and leaves it in place.
Operations that wait for an approval or a check go to PENDING-APPROVAL.md in the new folder.

Outputs in <new-dir>: the updated knowledge, CHANGELOG.md, PENDING-APPROVAL.md (if any) and
resolutions-to-append.jsonl (events to append to the log once a person attaches this folder as the live one).
Exit code: 0 all applied, 1 some refused or pending, 2 a problem with the inputs or a new high-severity finding.
"""
import argparse
import datetime
import json
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kf_common as kc  # noqa: E402
import kf_audit  # noqa: E402

OPS = {"replace", "append", "create", "deprecate", "set"}


class Refused(Exception):
    pass


class Pending(Exception):
    pass


def safe_path(root, rel):
    rel = kc.norm_target(rel)
    if not rel or ".." in rel.split("/") or os.path.isabs(rel):
        raise Refused("unsafe path %r" % rel)
    ab = os.path.abspath(os.path.join(root, rel))
    if not ab.startswith(os.path.abspath(root) + os.sep):
        raise Refused("path %r leaves the knowledge folder" % rel)
    return rel, ab


def scan_new_text(text):
    for line in text.split("\n"):
        k = kc.secrets_in(line)
        if k:
            raise Refused("new text contains a secret (%s)" % ", ".join(sorted(set(k))))
        if kc.injection_in(line):
            raise Refused("new text contains instruction-like text")


def set_front(text, key, value):
    lines = text.split("\n")
    if lines and lines[0].strip() == "---":
        end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
        if end is not None:
            for i in range(1, end):
                if re.match(r"^\s*%s:" % re.escape(key), lines[i], re.I):
                    indent = re.match(r"^(\s*)", lines[i]).group(1)
                    lines[i] = "%s%s: %s" % (indent, key, value)
                    return "\n".join(lines)
            lines.insert(end, "%s: %s" % (key, value))
            return "\n".join(lines)
    return "---\n%s: %s\n---\n%s" % (key, value, text)


def check_gates(op, dtype, events_by_id):
    sigs = op.get("signals") or []
    if dtype == "domain" and not op.get("approved_by"):
        raise Pending("domain document: needs `approved_by` (its owner)")
    if dtype == "data-access" and not (op.get("verified_by") or op["op"] == "set" and op.get("key") in ("review_after",)):
        raise Pending("data-access document: needs `verified_by` (the check that passed)")
    tainted = [s for s in sigs if events_by_id.get(s, {}).get("tainted")]
    if tainted and not op.get("approved_by"):
        raise Pending("answers a tainted signal (%s): a person must approve it (`approved_by`)" % ", ".join(tainted))


def main():
    ap = argparse.ArgumentParser(description="Apply reviewed deltas to a new copy of the knowledge folder.")
    ap.add_argument("root")
    ap.add_argument("--deltas", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--events")
    ap.add_argument("--today")
    ap.add_argument("--max-share", type=float, default=0.5)
    ap.add_argument("--proposal")
    a = ap.parse_args()

    root, out = os.path.abspath(a.root), os.path.abspath(a.out)
    if not os.path.isdir(root):
        print("not a folder: " + a.root, file=sys.stderr)
        return 2
    if out == root or out.startswith(root + os.sep) or root.startswith(out + os.sep):
        print("--out must be a separate folder, not inside or around the knowledge folder", file=sys.stderr)
        return 2
    if os.path.exists(out) and os.listdir(out):
        print("--out already has files: use a new folder (the old one stays until the new one is accepted)", file=sys.stderr)
        return 2
    try:
        ops = json.loads(kc.read_text(a.deltas))
    except (OSError, ValueError) as e:
        print("cannot read deltas: %s" % e, file=sys.stderr)
        return 2
    if not isinstance(ops, list):
        print("deltas.json must be a list of operations", file=sys.stderr)
        return 2
    today = kc.today_arg(a.today)
    events, _ = kc.read_events(a.events) if a.events else ([], 0)
    events_by_id = {e.get("id"): e for e in events if e.get("id") and e.get("type") in ("flag", "correction")}
    proposal = a.proposal or "P-" + today.strftime("%Y%m%d")

    before_hash = kc.sha256_tree(root)
    before_findings, _ = kf_audit.audit(root, today)
    if os.path.exists(out):
        os.rmdir(out)
    shutil.copytree(root, out)

    applied, refused, pending = [], [], []
    for n, op in enumerate(ops, 1):
        label = "#%d %s %s" % (n, op.get("op"), op.get("file"))
        try:
            if not isinstance(op, dict) or op.get("op") not in OPS:
                raise Refused("`op` must be one of: " + ", ".join(sorted(OPS)))
            if not (op.get("evidence") or "").strip():
                raise Refused("no `evidence`: quote the trace line, error or source that justifies it")
            sigs = op.get("signals") or []
            if not sigs and not op.get("audit"):
                raise Refused("name the `signals` it answers, or the `audit` finding code")
            if events:
                missing = [s for s in sigs if s not in events_by_id]
                if missing:
                    raise Refused("unknown signal id(s): " + ", ".join(missing))
            rel, ab = safe_path(out, op.get("file"))
            exists = os.path.isfile(ab)
            if op["op"] == "create":
                if exists:
                    raise Refused("file already exists")
                text = op.get("text") or ""
                meta, _, _ = kc.parse_front(text)
                if not meta.get("type") or not meta.get("owner"):
                    raise Refused("a new document needs front matter with `type` and `owner`")
                scan_new_text(text)
                dtype = kc.doc_type(rel, meta)
                check_gates(op, dtype, events_by_id)
                os.makedirs(os.path.dirname(ab), exist_ok=True)
                with open(ab, "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(text if text.endswith("\n") else text + "\n")
            else:
                if not exists:
                    raise Refused("file does not exist (use `create`)")
                text = kc.read_text(ab)
                meta, _, _ = kc.parse_front(text)
                dtype = kc.doc_type(rel, meta)
                check_gates(op, dtype, events_by_id)
                if op["op"] == "replace":
                    find, rep = op.get("find"), op.get("replace")
                    if not find or rep is None or find == rep:
                        raise Refused("`find` and `replace` must be given and different")
                    scan_new_text(rep)
                    cnt = text.count(find)
                    if cnt != 1:
                        raise Refused("`find` appears %d times; it must appear exactly once" % cnt)
                    if len(text) >= 300 and len(find) / float(len(text)) > a.max_share:
                        raise Refused("that touches %d%% of the file: a delta, not a rewrite. Split it." % round(100 * len(find) / len(text)))
                    text = text.replace(find, rep, 1)
                elif op["op"] == "append":
                    add = op.get("text") or ""
                    if not add.strip():
                        raise Refused("`text` is empty")
                    scan_new_text(add)
                    text = text.rstrip("\n") + "\n\n" + add.strip() + "\n"
                elif op["op"] == "deprecate":
                    reason = (op.get("reason") or "").strip()
                    if not reason:
                        raise Refused("`reason` is required")
                    scan_new_text(reason)
                    rep_by = (op.get("replaced_by") or "").strip()
                    text = set_front(text, "status", "deprecated")
                    if rep_by:
                        text = set_front(text, "replaced_by", rep_by)
                    meta2, body2, _ = kc.parse_front(text)
                    banner = "> Deprecated on %s: %s%s\n\n" % (today.isoformat(), reason, " Use `%s`." % rep_by if rep_by else "")
                    head_end = text.index(body2) if body2 and body2 in text else len(text)
                    text = text[:head_end] + banner + text[head_end:]
                elif op["op"] == "set":
                    key, val = op.get("key"), op.get("value")
                    if not key or not re.match(r"^[a-z][\w-]*$", key) or val is None or "\n" in str(val):
                        raise Refused("`key` and a one-line `value` are required")
                    scan_new_text(str(val))
                    text = set_front(text, key, str(val))
                with open(ab, "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(text)
            applied.append((n, op, rel))
        except Refused as e:
            refused.append((label, str(e)))
        except Pending as e:
            pending.append((label, str(e), op))

    # Change log, pending list, resolutions to append.
    log_path = os.path.join(out, "CHANGELOG.md")
    log = kc.read_text(log_path).rstrip("\n") + "\n\n" if os.path.exists(log_path) else "# Knowledge changelog\n\n"
    log += "## %s (%s)\n\n" % (today.isoformat(), proposal)
    for n, op, rel in applied:
        who = ("approved by %s" % op["approved_by"]) if op.get("approved_by") else (("checked: %s" % op["verified_by"]) if op.get("verified_by") else "no approver or check recorded: needs a reviewer")
        log += "- %s `%s` [%s]: %s (%s)\n" % (op["op"], rel, ", ".join(op.get("signals") or [op.get("audit", "")]),
                                              " ".join(op["evidence"].split())[:200], who)
    if not applied:
        log += "- nothing applied\n"
    with open(log_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(log)
    if pending:
        with open(os.path.join(out, "PENDING-APPROVAL.md"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write("# Waiting for approval or a check\n\n")
            for label, why, op in pending:
                fh.write("- %s: %s\n  - signals: %s\n  - evidence: %s\n" % (label, why, ", ".join(op.get("signals") or []),
                                                                         " ".join((op.get("evidence") or "").split())[:200]))
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    sig_done = []
    for _, op, _ in applied:
        for s in op.get("signals") or []:
            if s not in sig_done:
                sig_done.append(s)
    with open(os.path.join(out, "resolutions-to-append.jsonl"), "w", encoding="utf-8", newline="\n") as fh:
        for s in sig_done:
            fh.write(json.dumps({"type": "resolution", "id": s, "ts": stamp, "status": "fixed", "by": proposal}, sort_keys=True) + "\n")

    if kc.sha256_tree(root) != before_hash:
        print("ERROR: the input folder changed while applying. This must never happen.", file=sys.stderr)
        return 2
    after_findings, _ = kf_audit.audit(out, today)
    seen = {(f["code"], f["path"]) for f in before_findings}
    new_high = [f for f in after_findings if f["severity"] == "high" and (f["code"], f["path"]) not in seen]

    print("applied %d, refused %d, waiting %d (input folder untouched)" % (len(applied), len(refused), len(pending)))
    for label, why in refused:
        print("  refused  %s: %s" % (label, why))
    for label, why, _ in pending:
        print("  waiting  %s: %s" % (label, why))
    print("high-severity audit findings: %d before, %d after, %d new" % (
        sum(1 for f in before_findings if f["severity"] == "high"), sum(1 for f in after_findings if f["severity"] == "high"), len(new_high)))
    for f in new_high:
        print("  NEW %s %s:%s %s" % (f["code"], f["path"], f["line"], f["message"]))
    print("new folder: " + out)
    if new_high:
        return 2
    return 1 if (refused or pending) else 0


if __name__ == "__main__":
    sys.exit(main())
