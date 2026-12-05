#!/usr/bin/env python3
"""Screen a market with the four tests: should you sell the tool, or run the service? Standard library only.

Usage:
  python screen.py answers.json [--json]

answers.json (see examples/screen-office-cleaning.json):
{
  "name": "...",
  "tests": {
    "labor_constraint": {"score": 0-2, "evidence": "..."},
    "fragmentation":    {"score": 0-2, "evidence": "..."},
    "slow_incumbents":  {"score": 0-2, "evidence": "..."},
    "throughput":       {"score": 0-2, "evidence": "..."}
  },
  "external_cost_share": 0.0-1.0,          # optional: share of the operator's economics set by things the robot cannot touch
  "capabilities": {"win_customers": true, "price_jobs": true, "finance_insure_fleet": false, "field_operations": true}
}

Score 0 = evidence against, or none. 1 = plausible but not measured. 2 = measured, with a source.
A score of 1 or 2 with no evidence text counts as 0 and is reported as unsupported.
The four tests come from the Semanalia post that this skill belongs to. The thresholds below are this
skill's own rule of thumb, not something the post states: they exist so that the verdict is repeatable.
"""
import argparse
import json
import sys

TESTS = [
    ("labor_constraint", "Labor is the binding constraint (work is turned down for lack of people; wages are a large share of cost)"),
    ("fragmentation", "The market is fragmented (thousands of small operators, no dominant incumbent)"),
    ("slow_incumbents", "Incumbents adopt technology slowly (capital, integration and skills are barriers for them, not for you)"),
    ("throughput", "Throughput is the constraint (extra output finds a buyer, so cheaper becomes more revenue)"),
]
CAPS = [
    ("win_customers", "win customers"),
    ("price_jobs", "price jobs"),
    ("finance_insure_fleet", "finance and insure a fleet"),
    ("field_operations", "keep the fleet running in the field"),
]
EXTERNAL_LIMIT = 0.5  # rule of thumb: above this, most of the operator's economics are outside the robot's control


def evaluate(spec):
    tests = spec.get("tests", {})
    rows, flags = [], []
    total = 0
    for key, label in TESTS:
        t = tests.get(key)
        if t is None:
            raise ValueError("missing test: %s" % key)
        s = t.get("score")
        if s not in (0, 1, 2):
            raise ValueError("score for %s must be 0, 1 or 2" % key)
        ev = (t.get("evidence") or "").strip()
        eff = s
        if s > 0 and not ev:
            eff = 0
            flags.append("%s: score %d has no evidence, counted as 0" % (key, s))
        rows.append({"test": key, "label": label, "score": s, "counted": eff, "evidence": ev})
        total += eff
    by = {r["test"]: r["counted"] for r in rows}
    ext = spec.get("external_cost_share")
    if ext is not None and not 0 <= ext <= 1:
        raise ValueError("external_cost_share must be between 0 and 1")
    caps = spec.get("capabilities", {})
    gaps = [label for key, label in CAPS if not caps.get(key, False)]

    if by["throughput"] == 0:
        verdict, why = "SELL THE TOOL", "The throughput test fails or is unsupported: a cheaper job does not become more revenue, so running the service captures cost savings only. Price the tool, or lease it, and let the operator keep the customer."
    elif total >= 7 and min(by.values()) >= 1:
        verdict, why = "OPERATE (PILOT ONE NARROW TASK)", "All four tests pass with evidence. Start with one narrow, repeatable task and expand only through the scale gate."
    elif total >= 4:
        verdict, why = "HYBRID", "Mixed result. Consider an outcome fee per job or a lease with a usage price, or a small operated pilot, and work on the weakest test first."
    else:
        verdict, why = "SELL THE TOOL", "Too few tests pass. Operating the service would carry capital and operating risk without the market conditions that pay for it."
    if ext is not None and ext > EXTERNAL_LIMIT:
        flags.append("external_cost_share is %.0f%%: land, weather, commodity prices or similar decide most of the operator's economics, so supplying the technology is usually safer than operating (the post's own agriculture example)" % (100 * ext))
        if verdict.startswith("OPERATE"):
            verdict, why = "HYBRID", why + " Downgraded because most of the operator's economics are outside the robot's control."
    if gaps and verdict != "SELL THE TOOL":
        flags.append("capability gaps to close or partner for before operating: " + ", ".join(gaps))
    weakest = sorted(rows, key=lambda r: r["counted"])[0]["test"]
    return {"name": spec.get("name", ""), "total": total, "max": 8, "rows": rows, "verdict": verdict, "why": why, "flags": flags, "weakest": weakest}


def report(o):
    L = ["Screen: %s" % (o["name"] or "(unnamed)")]
    for r in o["rows"]:
        L.append("  [%d/2] %s" % (r["counted"], r["label"]))
        L.append("        evidence: %s" % (r["evidence"] or "(none)"))
    L.append("  Total %d of %d. Weakest test: %s." % (o["total"], o["max"], o["weakest"]))
    L.append("  Verdict: %s" % o["verdict"])
    L.append("  Why: %s" % o["why"])
    for f in o["flags"]:
        L.append("  Flag: %s" % f)
    L.append("  This is a rule-of-thumb screen over your own evidence, not a forecast and not advice.")
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("answers")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        spec = json.loads(sys.stdin.read() if a.answers == "-" else open(a.answers, encoding="utf-8").read())
        o = evaluate(spec)
    except (OSError, ValueError) as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    print(json.dumps(o, indent=2) if a.json else report(o))
    return 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    sys.exit(main())
