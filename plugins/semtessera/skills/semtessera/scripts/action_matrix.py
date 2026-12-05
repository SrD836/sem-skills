#!/usr/bin/env python3
"""Turn a list of the actions an agent could take into permission tiers, and check each flow for the lethal trifecta.

Input: a CSV with these columns (header required, extra columns ignored):
  flow             name of one run or workflow (all actions in a flow can happen in the same run)
  action           one atomic action in plain words ("send booking confirmation")
  kind             read, search, web, draft, write, execute, install, send, publish, pay, delete,
                   permission, legal, decision_person, self_edit, other
  audience         who is affected: me, team, customers, public, third_party
  reversible       yes, partly, no   (can you undo it fully, with effort, or not at all)
  untrusted_input  yes if text from outside (email, web page, review, ticket, file from a stranger) can steer this action
  data             none, personal, financial, credentials, private (other confidential data)
  current          what controls the action today: auto, ask, never

Tiers (the ladder this skill uses; the thresholds are a design choice, see references/action-classes.md):
  0 observe      reads only                      -> auto
  1 draft        writes only to a draft area     -> auto
  2 act + log    reversible change in own scope  -> auto, logged, with an undo path
  3 ask first    irreversible or leaves the org  -> a human approves each time
  4 human only   changes who may do what, accepts terms, decides about a person, edits the agent's own rules
                 -> the agent may prepare, a human executes

Usage:
  python action_matrix.py actions.csv [--json]
Exit code: 0 no HIGH findings, 1 at least one HIGH finding, 2 bad input. Standard library only, read-only.
"""
import csv
import json
import sys

KINDS = ("read", "search", "web", "draft", "write", "execute", "install", "send", "publish", "pay",
         "delete", "permission", "legal", "decision_person", "self_edit", "other")
AUDIENCES = ("me", "team", "customers", "public", "third_party")
REVERSIBLE = ("yes", "partly", "no")
DATA = ("none", "personal", "financial", "credentials", "private")
CURRENT = ("auto", "ask", "never")
TIER_NAMES = {0: "observe", 1: "draft", 2: "act+log", 3: "ask first", 4: "human only"}
EXTERNAL_KINDS = ("send", "publish", "pay", "web", "execute")
REQUIRED = ("flow", "action", "kind", "audience", "reversible", "untrusted_input", "data", "current")


def base_tier(kind, audience, reversible):
    """Tier from the kind of action alone, before the modifiers."""
    if kind in ("read", "search"):
        return 0
    if kind in ("draft", "web"):
        return 1
    if kind in ("write", "execute", "delete"):
        return 2 if reversible == "yes" else 3
    if kind == "send":
        return 2 if audience == "me" else 3
    if kind in ("install", "publish", "pay", "other"):
        return 3
    if kind in ("permission", "legal", "decision_person", "self_edit"):
        return 4
    raise ValueError("unknown kind %r" % kind)


def classify(row):
    reasons = []
    tier = base_tier(row["kind"], row["audience"], row["reversible"])
    reasons.append("kind=%s -> tier %d" % (row["kind"], tier))
    flags = []
    if row["reversible"] == "no" and tier < 3:
        tier = 3
        reasons.append("irreversible -> at least 3")
    if row["untrusted_input"] == "yes":
        flags.append("INJECTION_PATH")
        if tier == 2 and (row["audience"] in ("customers", "public", "third_party") or row["kind"] in ("execute", "delete")):
            tier = 3
            reasons.append("steered by outside text and reaches outside the team (or runs/deletes) -> one tier up (3)")
        elif tier == 2:
            reasons.append("steered by outside text but contained in own scope: keep 2, log it and test the undo path")
        elif tier in (3, 4):
            reasons.append("steered by outside text: the approval card must show the source text")
    if row["data"] == "credentials":
        tier = 4
        flags.append("SECRET_NEAR_MODEL")
        reasons.append("credentials involved -> 4 (use a vault or secure form, keep the value away from the model)")
    elif row["data"] in ("personal", "financial", "private"):
        flags.append("SENSITIVE_DATA")
    return tier, reasons, flags


def required_control(tier):
    if tier <= 2:
        return "auto"
    if tier == 3:
        return "ask"
    return "never"


def read_rows(path):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        missing = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
        if missing:
            raise ValueError("missing columns: %s" % ", ".join(missing))
        rows = []
        for n, raw in enumerate(reader, start=2):
            row = {k: (raw.get(k) or "").strip() for k in REQUIRED}
            if not row["action"]:
                continue
            for col, allowed in (("kind", KINDS), ("audience", AUDIENCES), ("reversible", REVERSIBLE),
                                 ("untrusted_input", ("yes", "no")), ("data", DATA), ("current", CURRENT)):
                row[col] = row[col].lower()
                if row[col] not in allowed:
                    raise ValueError("line %d: %s must be one of %s, got %r" % (n, col, "/".join(allowed), row[col]))
            if not row["flow"]:
                row["flow"] = "default"
            rows.append(row)
    if not rows:
        raise ValueError("no actions found")
    return rows


def analyse(rows):
    results = []
    for row in rows:
        tier, reasons, flags = classify(row)
        need = required_control(tier)
        cur = row["current"]
        status = "OK"
        severity = "-"
        if need == "ask" and cur == "auto":
            status, severity = "OVER-GRANTED (runs without asking)", "HIGH"
        elif need == "never" and cur == "auto":
            status, severity = "OVER-GRANTED (agent does it alone)", "HIGH"
        elif need == "never" and cur == "ask":
            status, severity = "agent executes after approval; a human should do it", "MED"
        elif need == "auto" and cur in ("ask", "never"):
            status, severity = "stricter than needed (costs time)", "INFO"
        results.append(dict(row, tier=tier, tier_name=TIER_NAMES[tier], need=need, status=status,
                            severity=severity, flags=flags, reasons=reasons))
    flows = {}
    for r in results:
        flows.setdefault(r["flow"], []).append(r)
    trifecta = []
    for name, items in flows.items():
        private = [r["action"] for r in items if r["data"] in ("personal", "financial", "credentials", "private")]
        untrusted = [r["action"] for r in items if r["untrusted_input"] == "yes" or r["kind"] == "web"]
        external = [r for r in items if r["kind"] in EXTERNAL_KINDS and (r["audience"] != "me" or r["kind"] == "web")]
        if private and untrusted and external:
            gated = all(r["current"] in ("ask", "never") for r in external)
            trifecta.append(dict(flow=name, private=private, untrusted=untrusted,
                                 external=[r["action"] for r in external], gated=gated,
                                 severity="MED" if gated else "HIGH"))
    return results, trifecta


def render(results, trifecta):
    out = []
    out.append("%-14s %-34s %-5s %-10s %-9s %s" % ("flow", "action", "tier", "name", "current", "finding"))
    for r in results:
        out.append("%-14s %-34s %-5d %-10s %-9s %s%s" % (
            r["flow"][:14], r["action"][:34], r["tier"], r["tier_name"], r["current"],
            (r["severity"] + ": " + r["status"]) if r["severity"] not in ("-",) else "ok",
            ("  [" + ", ".join(r["flags"]) + "]") if r["flags"] else ""))
    out.append("")
    counts = {t: sum(1 for r in results if r["tier"] == t) for t in range(5)}
    out.append("Tiers: %s" % ", ".join("%d x %s" % (counts[t], TIER_NAMES[t]) for t in range(5) if counts[t]))
    if trifecta:
        for t in trifecta:
            out.append("%s TRIFECTA in flow '%s'%s" % (t["severity"], t["flow"],
                       " (external actions are gated by approval; residual risk: the approver can be fooled)" if t["gated"]
                       else " (nothing gates the external actions)"))
            out.append("  private data : %s" % "; ".join(t["private"]))
            out.append("  untrusted in : %s" % "; ".join(t["untrusted"]))
            out.append("  can send out : %s" % "; ".join(t["external"]))
            out.append("  fix          : remove one leg from this run (no outbound action, or no private data, or no outside text), "
                       "or put every outbound action behind an approval that shows the full content.")
    else:
        out.append("No flow combines private data, untrusted input and an outbound action.")
    high = sum(1 for r in results if r["severity"] == "HIGH") + sum(1 for t in trifecta if t["severity"] == "HIGH")
    med = sum(1 for r in results if r["severity"] == "MED") + sum(1 for t in trifecta if t["severity"] == "MED")
    out.append("Findings: %d HIGH, %d MED." % (high, med))
    return "\n".join(out), high


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    as_json = "--json" in argv
    argv = [a for a in argv if a != "--json"]
    if len(argv) != 1 or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 2
    try:
        results, trifecta = analyse(read_rows(argv[0]))
    except (OSError, ValueError) as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    if as_json:
        print(json.dumps({"actions": results, "trifecta": trifecta}, indent=2))
        high = sum(1 for r in results if r["severity"] == "HIGH") + sum(1 for t in trifecta if t["severity"] == "HIGH")
        return 1 if high else 0
    text, high = render(results, trifecta)
    print(text)
    return 1 if high else 0


if __name__ == "__main__":
    sys.exit(main())
