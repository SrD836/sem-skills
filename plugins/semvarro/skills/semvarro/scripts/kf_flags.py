#!/usr/bin/env python3
"""kf_flags.py: the flag tool. A working agent calls it when the knowledge it was given is missing, wrong,
outdated, in conflict or unclear. Flags go to an append-only JSON Lines file that only the curator reads.

Standard library only (Python 3.8+).

Usage:
  python kf_flags.py add --file flags.jsonl --agent NAME --run RUN-ID --kind missing|wrong|outdated|conflict|unclear \
        --target path/in/knowledge.md --summary "one sentence" [--evidence "what you saw"] [--did-instead "..."] \
        [--suggest "the fix you would make"] [--severity blocking|degraded|cosmetic] [--max-per-run 5]
  python kf_flags.py correction --file flags.jsonl --run RUN-ID --by finance-lead --target path --summary "..." [--evidence "..."]
  python kf_flags.py list    --file flags.jsonl [--status open|fixed|rejected|duplicate|wontfix|all] [--target path]
  python kf_flags.py close   --file flags.jsonl --id F-0001 --status fixed|rejected|duplicate|wontfix [--by P-0001] [--note "..."]
  python kf_flags.py summary --file flags.jsonl [--today YYYY-MM-DD]

Rules the tool enforces:
  * kinds `wrong`, `outdated` and `conflict` need evidence (an error message, a quote, a trace line): a hunch is not a flag.
  * a flag that contains a secret is refused (exit 3) and the secret is never echoed.
  * text that looks like orders to an agent is stored with "tainted": true; the curator treats it as data and a person reviews it.
  * a flag very similar to an earlier one on the same target gets `dup_of`, so the curator counts it as one more sighting.
  * at most --max-per-run flags per run id (default 5): an agent that flags everything is flagging nothing.
Exit codes: 0 ok, 1 usage or validation problem, 3 refused (secret or per-run limit).
"""
import argparse
import datetime
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kf_common as kc  # noqa: E402

NEED_EVIDENCE = {"wrong", "outdated", "conflict"}
SIM = 0.6


def now_iso(a):
    return a.now or datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def check_text(fields):
    kinds, tainted = [], False
    for name, val in fields.items():
        for line in (val or "").split("\n"):
            kinds += kc.secrets_in(line)
            if kc.injection_in(line):
                tainted = True
    return kinds, tainted


def cmd_add(a):
    if a.kind not in kc.KINDS:
        print("kind must be one of: " + ", ".join(sorted(kc.KINDS)), file=sys.stderr)
        return 1
    sev = a.severity or "degraded"
    if sev not in kc.SEVERITY:
        print("severity must be one of: " + ", ".join(kc.SEVERITY), file=sys.stderr)
        return 1
    summary = (a.summary or "").strip()
    if not summary or len(summary) > 300:
        print("--summary is required and must be 300 characters or fewer", file=sys.stderr)
        return 1
    if a.kind in NEED_EVIDENCE and not (a.evidence or "").strip():
        print("kind %r needs --evidence: an error message, a quote or a trace line" % a.kind, file=sys.stderr)
        return 1
    target = kc.norm_target(a.target)
    if not target:
        print("--target is required (the knowledge document the flag is about, or the one that should exist)", file=sys.stderr)
        return 1
    fields = {"summary": summary, "evidence": a.evidence, "did_instead": a.did_instead, "suggest": a.suggest}
    kinds, tainted = check_text(fields)
    if kinds:
        print("refused: the flag contains a secret (%s). Remove it and describe where it lives instead." % ", ".join(sorted(set(kinds))),
              file=sys.stderr)
        return 3
    events, _ = kc.read_events(a.file)
    per_run = sum(1 for e in events if e.get("type") == "flag" and e.get("run") == a.run)
    if per_run >= a.max_per_run:
        print("refused: run %s already raised %d flags (limit %d). Keep the most important and tell the user the rest." % (
            a.run, per_run, a.max_per_run), file=sys.stderr)
        return 3
    toks = kc.tokens(summary)
    dup = None
    for e in events:
        if e.get("type") == "flag" and kc.norm_target(e.get("target")) == target and e.get("kind") == a.kind:
            if kc.jaccard(toks, kc.tokens(e.get("summary", ""))) >= SIM:
                dup = e.get("dup_of") or e.get("id")
                break
    ev = {"type": "flag", "id": kc.next_id(events, "F"), "ts": now_iso(a), "agent": a.agent, "run": a.run, "kind": a.kind,
          "target": target, "summary": summary, "severity": sev, "tainted": tainted}
    for key, val in (("evidence", a.evidence), ("did_instead", a.did_instead), ("suggest", a.suggest)):
        if val:
            ev[key] = val.strip()
    if dup:
        ev["dup_of"] = dup
    kc.append_event(a.file, ev)
    print("%s recorded%s%s" % (ev["id"], " (same as %s)" % dup if dup else "", " [tainted: a person reviews it]" if tainted else ""))
    return 0


def cmd_correction(a):
    summary = (a.summary or "").strip()
    if not summary or not a.by or not kc.norm_target(a.target):
        print("--by, --target and --summary are required", file=sys.stderr)
        return 1
    kinds, tainted = check_text({"summary": summary, "evidence": a.evidence})
    if kinds:
        print("refused: the correction contains a secret (%s)" % ", ".join(sorted(set(kinds))), file=sys.stderr)
        return 3
    events, _ = kc.read_events(a.file)
    ev = {"type": "correction", "id": kc.next_id(events, "C"), "ts": now_iso(a), "run": a.run, "by": a.by,
          "target": kc.norm_target(a.target), "summary": summary, "tainted": tainted}
    if a.evidence:
        ev["evidence"] = a.evidence.strip()
    kc.append_event(a.file, ev)
    print("%s recorded" % ev["id"])
    return 0


def cmd_list(a):
    events, bad = kc.read_events(a.file)
    flags, corrections, _ = kc.fold(events)
    rows = sorted(flags.values(), key=lambda f: f["id"])
    if a.status != "all":
        rows = [f for f in rows if f["status"] == a.status]
    if a.target:
        rows = [f for f in rows if f["target"] == kc.norm_target(a.target)]
    for f in rows:
        print("%s  %-8s %-9s %-8s %s  %s%s" % (f["id"], f["status"], f.get("kind", "?"), f.get("severity", "?"), f["target"],
                                                f.get("summary", ""), "  [tainted]" if f.get("tainted") else ""))
    if not rows:
        print("no flags")
    if bad:
        print("(%d unreadable line(s) skipped)" % bad, file=sys.stderr)
    return 0


def cmd_close(a):
    events, _ = kc.read_events(a.file)
    flags, _, _ = kc.fold(events)
    if a.id not in flags:
        print("no flag %s" % a.id, file=sys.stderr)
        return 1
    if a.status not in kc.CLOSED:
        print("status must be one of: " + ", ".join(sorted(kc.CLOSED)), file=sys.stderr)
        return 1
    ev = {"type": "resolution", "id": a.id, "ts": now_iso(a), "status": a.status}
    if a.by:
        ev["by"] = a.by
    if a.note:
        ev["note"] = a.note
    kc.append_event(a.file, ev)
    print("%s -> %s" % (a.id, a.status))
    return 0


def cmd_summary(a):
    events, bad = kc.read_events(a.file)
    flags, corrections, _ = kc.fold(events)
    today = kc.today_arg(a.today)
    open_f = [f for f in flags.values() if f["status"] == "open"]
    print("flags: %d total, %d open, %d human corrections" % (len(flags), len(open_f), len(corrections)))
    by_t = {}
    for f in open_f:
        by_t.setdefault(f["target"], []).append(f)
    for t, fs in sorted(by_t.items(), key=lambda kv: -len(kv[1])):
        runs = {f.get("run") for f in fs}
        oldest = min((kc.parse_ts(f.get("ts")) for f in fs if kc.parse_ts(f.get("ts"))), default=None)
        age = (today - oldest.date()).days if oldest else "?"
        print("  %-42s %d open, %d run(s), oldest %s day(s)" % (t, len(fs), len(runs), age))
    if bad:
        print("(%d unreadable line(s) skipped)" % bad, file=sys.stderr)
    return 0


def main():
    ap = argparse.ArgumentParser(description="The flag tool for agents that use a knowledge folder.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("add", "correction", "list", "close", "summary"):
        p = sub.add_parser(name)
        p.add_argument("--file", required=True)
        p.add_argument("--now", help=argparse.SUPPRESS)
        if name == "add":
            p.add_argument("--agent", default="agent")
            p.add_argument("--run", default="run")
            p.add_argument("--kind", required=True)
            p.add_argument("--target", required=True)
            p.add_argument("--summary", required=True)
            p.add_argument("--evidence")
            p.add_argument("--did-instead", dest="did_instead")
            p.add_argument("--suggest")
            p.add_argument("--severity")
            p.add_argument("--max-per-run", type=int, default=5)
        elif name == "correction":
            p.add_argument("--run", default="run")
            p.add_argument("--by", required=True)
            p.add_argument("--target", required=True)
            p.add_argument("--summary", required=True)
            p.add_argument("--evidence")
        elif name == "list":
            p.add_argument("--status", default="open")
            p.add_argument("--target")
        elif name == "close":
            p.add_argument("--id", required=True)
            p.add_argument("--status", required=True)
            p.add_argument("--by")
            p.add_argument("--note")
        else:
            p.add_argument("--today")
    a = ap.parse_args()
    return {"add": cmd_add, "correction": cmd_correction, "list": cmd_list, "close": cmd_close, "summary": cmd_summary}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
