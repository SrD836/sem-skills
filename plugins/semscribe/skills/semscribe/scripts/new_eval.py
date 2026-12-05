#!/usr/bin/env python3
"""Create the folder for a first eval of one job, with held-out cases set apart.

  python new_eval.py weekly-update --cases 16 --heldout 4 --out evals
  python new_eval.py weekly-update --cases 16 --heldout 4 --out evals --seed 5

Creates  <out>/<name>/  with:
  cases/case-01/ ... each with input.md, great.md and notes.md to fill in from real past work
  heldout/case-xx/ ... same files; open them only for the final check, never while tuning
  grader.md       a pass/fail judge prompt with placeholders for the checks you take from real failures
  runs-read.md    a table to fill in while reading the last 30 runs (pass or fail and one line each)
  results.csv     header for score.py (case,version,run,pass,heldout,cost,seconds)
  log.md          what you tried and what the counts were

The held-out cases are chosen by shuffling the case numbers with the seed, so the split is repeatable and
not picked by hand. It refuses to overwrite an existing folder. Standard library only.
"""
import argparse
import os
import random
import sys

CASE_FILES = {
    "input.md": "# Input\n\nWhat I asked for, plus the files or facts it needed. Paste real material.\n",
    "great.md": "# A great result\n\nThe version I actually sent or kept. If none exists, write what a great one contains.\n",
    "notes.md": "# Notes\n\nWhy this case matters. Mark HARD if the agent got it wrong before. Date: \n",
}

GRADER = """You are grading [type of work].
Here are the input, the output and an example of a great answer.

Answer each question with PASS or FAIL and one sentence of reasoning:
1. [check taken from a failure seen in the runs]
2. [check taken from a failure seen in the runs]
3. [check taken from a failure seen in the runs]

Be strict. If you are unsure, it is a FAIL.
Use a different model from the one that did the work.
"""

RUNS_READ = """# Reading the last 30 runs

Open each run in full, including the steps it took. Mark pass or fail and write one line on why.
After 30 runs, count the failures that repeat: the three to six most common become the checks in grader.md.

| # | date | pass or fail | what went wrong (one line) |
|---|------|--------------|----------------------------|
"""


def write(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("name")
    ap.add_argument("--cases", type=int, default=16, help="total cases, held-out ones included (default 16)")
    ap.add_argument("--heldout", type=int, default=4, help="cases to set apart (default 4, at least a quarter is advised)")
    ap.add_argument("--out", default=".")
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    if a.cases < 6 or a.heldout < 1 or a.heldout >= a.cases:
        print("new_eval.py: use at least 6 cases and between 1 and cases-1 held out", file=sys.stderr)
        sys.exit(2)
    if not all(c.isalnum() or c in "-_" for c in a.name):
        print("new_eval.py: the name may only use letters, digits, - and _", file=sys.stderr)
        sys.exit(2)
    root = os.path.join(a.out, a.name)
    if os.path.exists(root):
        print("new_eval.py: %s already exists; not overwriting" % root, file=sys.stderr)
        sys.exit(2)
    ids = list(range(1, a.cases + 1))
    random.Random(a.seed).shuffle(ids)
    held = set(ids[:a.heldout])
    for i in range(1, a.cases + 1):
        folder = os.path.join(root, "heldout" if i in held else "cases", "case-%02d" % i)
        os.makedirs(folder)
        for fname, body in CASE_FILES.items():
            write(os.path.join(folder, fname), body)
    write(os.path.join(root, "grader.md"), GRADER)
    write(os.path.join(root, "runs-read.md"), RUNS_READ)
    write(os.path.join(root, "results.csv"), "case,version,run,pass,heldout,cost,seconds\n")
    write(os.path.join(root, "log.md"), "# Log\n\n| date | version | change tried | improved | worse | decision |\n|---|---|---|---|---|---|\n")
    print("Created %s with %d tuning cases and %d held-out cases (%d points each)." % (
        root, a.cases - a.heldout, a.heldout, round(100 / a.heldout)))
    print("Held-out case numbers: %s. Do not open them while tuning." % ", ".join("%02d" % i for i in sorted(held)))
    print("Hard cases: aim for at least a third of the tuning cases marked HARD in notes.md.")


if __name__ == "__main__":
    main()
