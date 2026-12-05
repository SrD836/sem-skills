#!/usr/bin/env python3
"""curator_plan.py: turn flags, human corrections and audit findings into a ranked queue for the curator.

It reads the knowledge folder and the event log and changes nothing in them. With --out it writes
CURATOR-QUEUE.md and queue.json to a NEW folder (never inside the knowledge folder).

Standard library only (Python 3.8+).

Usage:
  python curator_plan.py <knowledge-dir> --events flags.jsonl [--out DIR] [--today YYYY-MM-DD] [--stale-days 90]

How the queue is built (our rules of thumb, not measured thresholds):
  * signals are grouped by target document; a duplicate flag counts as one more sighting;
  * priority = sum of severity weights (blocking 3, degraded 2, cosmetic 1) + 2 per human correction
    + 1 per extra distinct run;
  * "act now" = seen in 2 or more runs, or corrected by a person, or blocking; everything else is "watch";
  * a tainted signal (text that gives orders) goes to "a person first" and is never acted on by the curator;
  * domain documents need their owner's approval, data-access documents need a verification, skills need a review.
"""
import argparse
import datetime
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kf_common as kc  # noqa: E402
import kf_audit  # noqa: E402

ROUTES = {
    "skill": "Small delta to the skill, then a reviewer reads it. The owner is told, not asked.",
    "domain": "Owner approval is required (`approved_by` in the delta): this defines how the business works.",
    "data-access": "Verify before applying: run the document's `verify:` check, or write one, and record it in `verified_by`.",
    "missing": "No document exists. Propose a new one from the evidence, with an owner, then a reviewer reads it.",
}


def build(root, events_path, today, stale_days):
    events, bad = kc.read_events(events_path)
    flags, corrections, resolutions = kc.fold(events)
    closed = {r.get("id") for r in resolutions if r.get("status") in kc.CLOSED}
    docs = kf_audit.load_docs(root)
    findings, counts = kf_audit.audit(root, today, stale_days)
    by_doc_findings = {}
    for f in findings:
        by_doc_findings.setdefault(f["path"], []).append(f)

    signals = {}
    for f in flags.values():
        if f["status"] != "open":
            continue
        signals.setdefault(f["target"], []).append(dict(f, sig="flag"))
    for c in corrections:
        if c.get("id") in closed:
            continue
        signals.setdefault(c["target"], []).append(dict(c, sig="correction"))

    groups = []
    for target, sigs in signals.items():
        doc = docs.get(target)
        dtype = doc["type"] if doc else ""
        fl = [s for s in sigs if s["sig"] == "flag"]
        co = [s for s in sigs if s["sig"] == "correction"]
        runs = {s.get("run") for s in sigs if s.get("run")}
        score = sum(kc.SEVERITY.get(s.get("severity", "degraded"), 2) for s in fl) + 2 * len(co) + max(0, len(runs) - 1)
        tainted = [s["id"] for s in sigs if s.get("tainted")]
        kinds = sorted({s.get("kind") for s in fl if s.get("kind")})
        blocking = any(s.get("severity") == "blocking" for s in fl)
        corroborated = any(a["severity"] == "high" for a in by_doc_findings.get(target, []))
        strong = len(runs) >= 2 or len(co) >= 1 or blocking or corroborated
        if tainted:
            lane = "person"
        elif strong:
            lane = "act"
        else:
            lane = "watch"
        if doc is None:
            route = ROUTES["missing"]
            dtype = dtype or "missing"
        else:
            route = ROUTES.get(dtype, "Type unknown: ask the owner what this document is before changing it.")
        if "conflict" in kinds:
            route += " Two sources disagree: settle it with the source of truth, not with whichever is newer."
        groups.append({
            "target": target, "exists": doc is not None, "type": dtype, "owner": (doc["meta"].get("owner") if doc else None),
            "verify": (doc["meta"].get("verify") if doc else None), "lane": lane, "score": score,
            "runs": sorted(runs), "kinds": kinds, "tainted": tainted,
            "signals": [{"id": s["id"], "sig": s["sig"], "kind": s.get("kind"), "severity": s.get("severity"), "run": s.get("run"),
                         "by": s.get("by"), "summary": s.get("summary"), "evidence": s.get("evidence"), "suggest": s.get("suggest"),
                         "did_instead": s.get("did_instead"), "dup_of": s.get("dup_of"), "tainted": bool(s.get("tainted")),
                         "came_back_after": (flags[s["dup_of"]].get("closed_ts") if s.get("dup_of") in flags and flags[s["dup_of"]]["status"] == "fixed" else None)}
                        for s in sorted(sigs, key=lambda s: s["id"])],
            "route": route, "audit": [{"code": f["code"], "severity": f["severity"], "message": f["message"]}
                                      for f in by_doc_findings.get(target, [])],
        })
    groups.sort(key=lambda g: (-g["score"], g["target"]))

    touched = {g["target"] for g in groups}
    maintenance = [f for f in findings if f["severity"] in ("high", "warn") and f["path"] not in touched]
    return {"date": today.isoformat(), "documents": counts, "unreadable_event_lines": bad,
            "open_flags": sum(1 for f in flags.values() if f["status"] == "open"),
            "open_corrections": sum(1 for c in corrections if c.get("id") not in closed),
            "groups": groups, "maintenance": maintenance}


def render(q):
    L = []
    L.append("# Curator queue, %s" % q["date"])
    L.append("")
    L.append("Knowledge: %s. Open signals: %d flags, %d human corrections." % (
        ", ".join("%d %s" % (n, k) for k, n in q["documents"].items() if n) or "no documents",
        q["open_flags"], q["open_corrections"]))
    L.append("")
    L.append("Work top to bottom. Open the evidence before writing a delta. One small delta per document; never rewrite a whole file.")
    for lane, title in (("act", "Act now"), ("person", "A person reads these first"), ("watch", "Watch (one weak sighting; do not change anything yet)")):
        items = [g for g in q["groups"] if g["lane"] == lane]
        if not items:
            continue
        L.append("")
        L.append("## %s" % title)
        for n, g in enumerate(items, 1):
            L.append("")
            L.append("### %d. `%s`  (priority %d, %s%s)" % (n, g["target"], g["score"], g["type"] or "untyped",
                                                       ", owner " + g["owner"] if g["owner"] else ", no owner"))
            L.append("")
            L.append("- Seen in %d run(s): %s. Kinds: %s." % (len(g["runs"]), ", ".join(g["runs"]) or "unknown", ", ".join(g["kinds"]) or "human correction only"))
            if not g["exists"]:
                L.append("- The document does not exist.")
            for s in g["signals"]:
                head = "%s %s" % (s["id"], s["sig"] if s["sig"] == "correction" else "%s/%s" % (s["kind"], s["severity"]))
                tag = " [tainted]" if s["tainted"] else ""
                dup = " (same as %s)" % s["dup_of"] if s["dup_of"] else ""
                if s.get("came_back_after"):
                    dup += " (CAME BACK after %s was fixed on %s: read that fix before writing another)" % (s["dup_of"], s["came_back_after"][:10])
                L.append("- %s%s%s: %s" % (head, dup, tag, s["summary"]))
                if s.get("evidence"):
                    L.append("  - evidence: %s" % s["evidence"].replace("\n", " ")[:300])
                if s.get("suggest"):
                    L.append("  - suggested: %s" % s["suggest"].replace("\n", " ")[:300])
                if s.get("by"):
                    L.append("  - corrected by: %s" % s["by"])
            L.append("- Route: %s" % g["route"])
            if g["verify"]:
                L.append("- Verify with: `%s`" % g["verify"])
            elif g["type"] == "data-access":
                L.append("- This pointer has no `verify:` line. Add one in the same delta.")
            if g["audit"]:
                L.append("- Audit findings on this document: " + "; ".join("%s (%s)" % (a["code"], a["severity"]) for a in g["audit"]))
    if q["maintenance"]:
        L.append("")
        L.append("## Maintenance (no flag, found by the audit)")
        L.append("")
        for f in q["maintenance"]:
            L.append("- %s `%s:%s` %s: %s" % (f["severity"], f["path"], f["line"], f["code"], f["message"]))
    L.append("")
    L.append("## How to answer")
    L.append("")
    L.append("Write `deltas.json` (a list of operations, format in `references/curator-playbook.md`) and run "
             "`apply_delta.py <knowledge> --deltas deltas.json --events <events> --out <new-folder>`. Every operation names the signals "
             "it answers and quotes the evidence.")
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser(description="Rank flags and corrections into a queue for the curator.")
    ap.add_argument("root")
    ap.add_argument("--events", required=True)
    ap.add_argument("--out")
    ap.add_argument("--today")
    ap.add_argument("--stale-days", type=int, default=90)
    a = ap.parse_args()
    if not os.path.isdir(a.root):
        print("not a folder: " + a.root, file=sys.stderr)
        return 2
    q = build(a.root, a.events, kc.today_arg(a.today), a.stale_days)
    text = render(q)
    if a.out:
        out, root = os.path.abspath(a.out), os.path.abspath(a.root)
        if out == root or out.startswith(root + os.sep):
            print("--out must be outside the knowledge folder", file=sys.stderr)
            return 2
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "CURATOR-QUEUE.md"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        with open(os.path.join(out, "queue.json"), "w", encoding="utf-8", newline="\n") as fh:
            json.dump(q, fh, indent=2)
        acts = sum(1 for g in q["groups"] if g["lane"] == "act")
        print("wrote %s: %d to act on, %d for a person, %d to watch, %d maintenance" % (
            os.path.join(out, "CURATOR-QUEUE.md"), acts, sum(1 for g in q["groups"] if g["lane"] == "person"),
            sum(1 for g in q["groups"] if g["lane"] == "watch"), len(q["maintenance"])))
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
