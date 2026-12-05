#!/usr/bin/env python3
"""rubber_stamp.py: find runs of "yes, continue" in a session with an agent.

Standard library only (Python 3.8+). Read-only.

Usage:
    python rubber_stamp.py session.txt [--threshold 5] [--fail-on-alarm]
    python rubber_stamp.py session.jsonl

Input
    .jsonl  a Claude Code session file: every line is a JSON object; user messages are read from
            objects with "type": "user" (text only, tool results are skipped).
    other   plain text, one human message per non-empty line. Lines that start with "agent:",
            "assistant:", "claude:" or "ai:" are the agent's and are ignored. A leading "you:",
            "user:", "me:" or ">" is removed.

A message is an APPROVAL when it has at most 4 words and every word is in the approval vocabulary below
(yes, ok, continue, go, lgtm, sí, vale, adelante...). Anything else counts as ENGAGED: a question, a
correction, an instruction or a request for an explanation.

The essay "Resisting Cognitive Surrender" (Kunal, 2026) names the sign: "repeatedly tapping yes, continue
in a session". It gives no number. The default threshold of 5 in a row is the choice of this skill, not
a finding: tune it to the stakes of the work.
Exit code: 0 normally (also on alarm), 1 on alarm with --fail-on-alarm, 2 input error.
"""
import argparse
import json
import re
import sys

APPROVE = {
    "yes", "y", "yep", "yeah", "yup", "ok", "okay", "k", "sure", "fine", "good", "great", "perfect", "nice",
    "continue", "go", "on", "ahead", "proceed", "next", "approve", "approved", "accept", "accepted", "do", "it",
    "looks", "lgtm", "ship", "merge", "done", "right", "correct", "thanks", "thx", "please", "sounds", "agreed",
    "si", "sí", "vale", "dale", "adelante", "sigue", "continúa", "continua", "hazlo", "perfecto", "bien", "bueno",
    "genial", "gracias", "claro", "listo", "aprobado", "acepto", "procede", "siguiente",
}
AGENT_PREFIX = re.compile(r"^\s*(agent|assistant|claude|ai)\s*:", re.I)
HUMAN_PREFIX = re.compile(r"^\s*(you|user|me|human|tú|yo)\s*:\s*|^\s*>\s*", re.I)


def is_approval(msg):
    words = re.findall(r"[\wáéíóúüñ']+", msg.lower())
    return 0 < len(words) <= 4 and all(w in APPROVE for w in words)


def messages_from_text(text):
    out = []
    for line in text.splitlines():
        if not line.strip() or AGENT_PREFIX.match(line):
            continue
        out.append(HUMAN_PREFIX.sub("", line).strip())
    return [m for m in out if m]


def messages_from_jsonl(text):
    out = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
        except ValueError:
            continue
        if not isinstance(obj, dict) or obj.get("type") != "user":
            continue
        content = (obj.get("message") or {}).get("content")
        if isinstance(content, str):
            out.append(content.strip())
        elif isinstance(content, list):
            parts = [b.get("text", "") for b in content if isinstance(b, dict) and b.get("type") == "text"]
            if parts:
                out.append(" ".join(parts).strip())
    return [m for m in out if m]


def analyse(msgs, threshold=5):
    flags = [is_approval(m) for m in msgs]
    streaks, run, start = [], 0, 0
    for i, f in enumerate(flags + [False]):
        if f:
            if run == 0:
                start = i
            run += 1
        else:
            if run:
                streaks.append((start + 1, run))  # 1-based message number, length
            run = 0
    longest = max((n for _, n in streaks), default=0)
    approvals = sum(flags)
    return {
        "messages": len(msgs),
        "approvals": approvals,
        "engaged": len(msgs) - approvals,
        "approval_share_pct": round(100.0 * approvals / len(msgs), 1) if msgs else 0.0,
        "longest_streak": longest,
        "streaks_at_or_over_threshold": [{"from_message": s, "length": n} for s, n in streaks if n >= threshold],
        "threshold": threshold,
        "alarm": longest >= threshold,
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("session")
    ap.add_argument("--threshold", type=int, default=5, help="approvals in a row that raise the alarm (default 5, a choice of this skill)")
    ap.add_argument("--fail-on-alarm", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        with open(a.session, encoding="utf-8") as fh:
            text = fh.read()
    except OSError as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    msgs = messages_from_jsonl(text) if a.session.lower().endswith(".jsonl") else messages_from_text(text)
    if not msgs:
        print("error: no human messages found", file=sys.stderr)
        return 2
    r = analyse(msgs, a.threshold)
    if a.json:
        print(json.dumps(r, indent=2))
    else:
        print("human messages: %d (approvals %d = %.1f %%, engaged %d)" % (r["messages"], r["approvals"], r["approval_share_pct"], r["engaged"]))
        print("longest run of approvals: %d (alarm threshold %d, a choice of this skill)" % (r["longest_streak"], r["threshold"]))
        for s in r["streaks_at_or_over_threshold"]:
            print("  run of %d starting at message %d" % (s["length"], s["from_message"]))
        if r["alarm"]:
            print("ALARM: either build a check that lets you hand the task over for real, or stop and read what is being decided.")
        else:
            print("no alarm. Counting approvals says nothing about whether you read what you approved.")
    return 1 if (r["alarm"] and a.fail_on_alarm) else 0


if __name__ == "__main__":
    sys.exit(main())
