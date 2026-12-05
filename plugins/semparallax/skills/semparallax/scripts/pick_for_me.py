#!/usr/bin/env python3
"""pick_for_me.py: ask for ten options and choose one yourself, with a number the AI does not control.

Standard library only. An AI asked for "the best" returns its favourite, the same one it gives
everyone. Asking it to be original does not help: it jumps to the same second favourite. What works
is to ask for a list and to choose the position yourself, with a number drawn at random on your
side. `make` builds that prompt and draws the number; `check` verifies the reply followed the format
and picked the number you drew, so the model could not slip its favourite back in.

Usage:
  python pick_for_me.py make --question "Recommend one book that will change my life."
  python pick_for_me.py make --question "..." --context me.txt --n 10
  python pick_for_me.py check reply.txt --n 10 --expected 7

`make` prints the prompt and, on the last line, "# my number: N" (keep it; do not paste that line).
Exit code of `check`: 0 follows the format and picks your number, 1 does not, 2 invalid input.
"""
import argparse
import re
import secrets
import sys


def make_prompt(question, n, number, context=""):
    parts = []
    if context.strip():
        parts.append(context.strip() + "\n")
    parts.append(question.strip())
    parts.append("First list %d different options, one per line, numbered 1 to %d. "
                 "Then write a final line: \"Pick: \" followed by option %d, exactly as written." % (n, n, number))
    return "\n".join(parts)


def check_reply(text, n, expected):
    """Return a list of problems (empty = the reply is fine)."""
    problems = []
    options = {}
    for line in text.splitlines():
        m = re.match(r"^\s*(\d{1,2})[.)]\s+(.+?)\s*$", line)
        if m and 1 <= int(m.group(1)) <= n and int(m.group(1)) not in options:
            options[int(m.group(1))] = m.group(2)
    missing = [i for i in range(1, n + 1) if i not in options]
    if missing:
        problems.append("options not numbered 1 to %d (missing %s)" % (n, ", ".join(map(str, missing))))
    norm = [re.sub(r"\W+", " ", o.lower()).strip() for o in options.values()]
    if len(set(norm)) < len(norm):
        problems.append("two options are the same")
    pick = None
    for line in text.splitlines():
        m = re.match(r"^\s*\**pick\**\s*:\s*(.+?)\s*$", line, re.I)
        if m:
            pick = m.group(1)
    if pick is None:
        problems.append("no final \"Pick:\" line")
    elif expected in options:
        want = re.sub(r"\W+", " ", options[expected].lower()).strip()
        got = re.sub(r"\W+", " ", re.sub(r"^\d{1,2}[.)]\s*", "", pick).lower()).strip()
        if got != want:
            problems.append("the pick is not option %d (%r): the model chose for you" % (expected, options[expected]))
    return problems


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    mk = sub.add_parser("make")
    mk.add_argument("--question", required=True)
    mk.add_argument("--n", type=int, default=10)
    mk.add_argument("--context", help="file with a context card (from context_card.py)")
    ck = sub.add_parser("check")
    ck.add_argument("path")
    ck.add_argument("--n", type=int, default=10)
    ck.add_argument("--expected", type=int, required=True)
    args = ap.parse_args(argv)
    if not 2 <= args.n <= 20:
        print("error: --n must be between 2 and 20", file=sys.stderr)
        return 2
    if args.cmd == "make":
        context = ""
        if args.context:
            try:
                context = open(args.context, encoding="utf-8").read()
            except OSError as exc:
                print("error: %s" % exc, file=sys.stderr)
                return 2
        number = secrets.randbelow(args.n) + 1
        print(make_prompt(args.question, args.n, number, context))
        print("\n# my number: %d" % number)
        return 0
    if not 1 <= args.expected <= args.n:
        print("error: --expected must be between 1 and --n", file=sys.stderr)
        return 2
    try:
        text = open(args.path, encoding="utf-8").read()
    except OSError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2
    problems = check_reply(text, args.n, args.expected)
    for p in problems:
        print("FAIL: " + p)
    if not problems:
        print("OK: %d numbered options and the pick is option %d" % (args.n, args.expected))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
