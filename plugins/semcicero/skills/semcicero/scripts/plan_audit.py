#!/usr/bin/env python3
"""plan_audit.py: mechanical check of a bias-based audience plan before anything is published.

Standard library only. It does not judge taste or truth; it catches the gaps that a plan written in
a hurry usually has. The reviewer (human or agent) still has to read the material and decide.

Usage:
  python plan_audit.py plan.json            # text report, exit 1 if any FAIL
  python plan_audit.py plan.json --json     # machine-readable
  python plan_audit.py --example            # print an example plan you can edit

Plan format (JSON):
{
  "goal": "one sentence: what the audience gets",
  "audience": {"description": "...", "includes_minors": false, "vulnerable": false},
  "pieces": [
    {"name": "Post 1",
     "biases": ["negativity", "pratfall"],
     "material": {"negativity": "what really went wrong or was at risk",
                  "pratfall": "a real mistake, already public to people close to the project"},
     "versions_written": 3,
     "monetized": false,
     "gates": {"true": true, "benefit": true, "reveal": true, "consent": true, "exit": true}}
  ],
  "measures": [{"name": "replies per post", "kind": "input"}],
  "review_days": 14,
  "stop_rule": "fewer than 3 of 10 posts get a reply: change the angle, do not add more tricks"
}
"""
import argparse
import json
import re
import sys

BIASES = {
    "negativity": "Negativity bias",
    "framing": "Framing effect",
    "halo": "Halo effect",
    "labor": "Labor illusion",
    "pratfall": "Pratfall effect",
    "restorff": "Von Restorff effect",
    "ingroup": "In-group bias",
    "ikea": "IKEA effect",
}
GATES = {
    "true": "Is everything the piece shows or implies true, and can you show the source?",
    "benefit": "Does the audience get something real from it (information, a result, enjoyment), not only attention?",
    "reveal": "Would it still work if you explained the technique to the audience out loud?",
    "consent": "Is the audience free to ignore it, leave it or say no without a penalty or pressure?",
    "exit": "Does it leave people better able to decide for themselves (no dependence, no fake urgency)?",
}
FABRICATION = re.compile(
    r"\b(fabricat\w*|staged?|invent\w*|fake\w*|made[- ]up|pretend\w*|simulat\w*|fictional|scripted|"
    r"falso\w*|inventad\w*|simulad\w*|ficticio\w*|fingid\w*)\b", re.I)
VANITY = re.compile(r"^(views?|impressions?|followers?|likes?|reach|visualizaciones|seguidores|me gusta)\b", re.I)

EXAMPLE = {
    "goal": "Readers of my newsletter learn how to read a utility bill and come back each week",
    "audience": {"description": "about 400 subscribers, adults", "includes_minors": False, "vulnerable": False},
    "pieces": [
        {
            "name": "Issue 12: the bill that was wrong",
            "biases": ["negativity", "labor"],
            "material": {
                "negativity": "Our own bill was 212 euros too high for two months and we only caught it in month three",
                "labor": "Screenshots of the three spreadsheets I really used to find the error, with the dead ends",
            },
            "versions_written": 3,
            "monetized": False,
            "gates": {"true": True, "benefit": True, "reveal": True, "consent": True, "exit": True},
        }
    ],
    "measures": [
        {"name": "replies per issue", "kind": "input"},
        {"name": "share of readers who open 3 of the next 4 issues", "kind": "outcome"},
    ],
    "review_days": 28,
    "stop_rule": "if fewer than 5 replies in 4 issues, change the topic or the format, not the tricks",
}


def audit(plan):
    results = []  # (level, where, message)

    def fail(where, msg):
        results.append(("FAIL", where, msg))

    def warn(where, msg):
        results.append(("WARN", where, msg))

    def ok(where, msg):
        results.append(("OK", where, msg))

    if not isinstance(plan, dict):
        return [("FAIL", "plan", "the plan must be a JSON object")]

    goal = (plan.get("goal") or "").strip()
    if len(goal) < 15:
        fail("goal", "write one sentence that says what the audience gets (at least 15 characters)")
    else:
        ok("goal", "stated")

    aud = plan.get("audience") or {}
    minors = bool(aud.get("includes_minors"))
    vulnerable = bool(aud.get("vulnerable"))
    if not aud.get("description"):
        warn("audience", "describe who they are and how many; the sample-size check depends on it")
    if minors or vulnerable:
        warn("audience", "minors or vulnerable people: no scarcity, no pay-gated belonging, no streaks; ask a person who knows them to review")

    pieces = plan.get("pieces")
    if not isinstance(pieces, list) or not pieces:
        fail("pieces", "list at least one piece")
        pieces = []
    for i, p in enumerate(pieces, 1):
        where = "piece %d (%s)" % (i, p.get("name", "unnamed"))
        biases = p.get("biases") or []
        unknown = [b for b in biases if b not in BIASES]
        if unknown:
            fail(where, "unknown bias keys: %s (use %s)" % (", ".join(unknown), ", ".join(BIASES)))
        if not biases:
            fail(where, "choose one or two biases, chosen from the material you really have")
        elif len(biases) > 2:
            fail(where, "%d biases in one piece: keep one or two, the effects are small and cannot be told apart" % len(biases))
        else:
            ok(where, "uses %s" % " + ".join(BIASES.get(b, b) for b in biases))
        material = p.get("material") or {}
        for b in biases:
            text = (material.get(b) or "").strip()
            if len(text) < 15:
                fail(where, "no true material written for '%s' (at least 15 characters about what really exists)" % b)
            elif FABRICATION.search(text):
                fail(where, "material for '%s' reads as made up or staged: use only something that really happened" % b)
        gates = p.get("gates") or {}
        for key, question in GATES.items():
            if key not in gates:
                fail(where, "gate '%s' not answered: %s" % (key, question))
            elif gates[key] is not True:
                fail(where, "gate '%s' answered no: %s" % (key, question))
        if p.get("versions_written", 0) < 2:
            warn(where, "write at least 2 true versions of the idea (win, loss, lesson) and choose by test, not by taste")
        if p.get("monetized") and (minors or vulnerable):
            fail(where, "monetized piece for an audience with minors or vulnerable people")
        if p.get("monetized") and ("ingroup" in biases or "ikea" in biases):
            warn(where, "belonging or effort used next to a payment: check the 'consent' gate again")

    measures = plan.get("measures") or []
    kinds = [m.get("kind") for m in measures if isinstance(m, dict)]
    if not measures:
        fail("measures", "list what you will measure each week")
    else:
        if "input" not in kinds and "outcome" not in kinds:
            fail("measures", "each measure needs a kind: input (what you do) or outcome (what the audience does)")
        names = [m.get("name", "") for m in measures if isinstance(m, dict)]
        if names and all(VANITY.match(n.strip()) for n in names):
            fail("measures", "only views, followers or likes: add something that needs the audience to act (replies, returns, saves)")
        elif "outcome" not in kinds:
            warn("measures", "no outcome measure: add one about what the audience does (replies, returns, saves)")
        else:
            ok("measures", "%d listed" % len(measures))

    days = plan.get("review_days")
    if not isinstance(days, int) or days < 7:
        fail("review", "set a review date in days (at least 7)")
    stop = plan.get("stop_rule") or ""
    if not re.search(r"\d", stop):
        fail("stop rule", "write the stop rule with a number (for example: fewer than 5 replies in 4 issues)")
    else:
        ok("stop rule", "has a number")
    return results


def render(results):
    width = max(len(w) for _, w, _ in results)
    lines = ["%-4s  %-*s  %s" % (lv, width, w, m) for lv, w, m in results]
    f = sum(1 for lv, _, _ in results if lv == "FAIL")
    w = sum(1 for lv, _, _ in results if lv == "WARN")
    lines.append("")
    lines.append("%d FAIL, %d WARN. %s" % (f, w, "Fix every FAIL before publishing." if f else "No blocking gaps. A person still has to read the material."))
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan", nargs="?", help="path to the plan JSON")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--example", action="store_true", help="print an example plan")
    args = ap.parse_args(argv)
    if args.example:
        print(json.dumps(EXAMPLE, indent=2))
        return 0
    if not args.plan:
        ap.print_usage(sys.stderr)
        return 2
    try:
        with open(args.plan, encoding="utf-8") as fh:
            plan = json.load(fh)
    except (OSError, ValueError) as e:
        print("error: cannot read plan: %s" % e, file=sys.stderr)
        return 2
    results = audit(plan)
    if args.json:
        print(json.dumps([{"level": a, "where": b, "message": c} for a, b, c in results], indent=2))
    else:
        print(render(results))
    return 1 if any(lv == "FAIL" for lv, _, _ in results) else 0


if __name__ == "__main__":
    sys.exit(main())
