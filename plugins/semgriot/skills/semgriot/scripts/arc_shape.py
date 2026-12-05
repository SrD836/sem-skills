#!/usr/bin/env python3
"""Name the shape of an emotional arc that YOU scored, beat by beat.

Standard library only. Usage:
    python arc_shape.py 0,-0.4,-0.8,-0.2,0.5,0.9 [--min-move 0.25]

Give one number per beat, from -1 (worst moment) to +1 (best moment). The script finds the
turning points and names the shape with the six labels from Reagan and others (2016):
rags to riches (rise), tragedy (fall), man in a hole (fall-rise), Icarus (rise-fall),
Cinderella (rise-fall-rise), Oedipus (fall-rise-fall). Moves smaller than --min-move
(in scoring points, default 0.25 on the -1 to +1 scale) are ignored.

This is a descriptive label for your own scoring. It does not measure emotion in a text
and it does not predict views: the 2016 study scored the words of 1,327 books and
measured success as downloads. See references/evidence.md.
"""
import argparse
import sys

NAMES = {
    "u": "rags to riches (rise)",
    "d": "tragedy (fall)",
    "du": "man in a hole (fall, then rise)",
    "ud": "Icarus (rise, then fall)",
    "udu": "Cinderella (rise, fall, rise)",
    "dud": "Oedipus (fall, rise, fall)",
}


def segments(values, min_move):
    """Turn a list of numbers into a string of directions ('u' or 'd'), ignoring small moves."""
    pts = [values[0]]
    dirs = []
    anchor = values[0]
    direction = None
    extreme = values[0]
    for v in values[1:]:
        if direction is None:
            if abs(v - anchor) >= min_move:
                direction = "u" if v > anchor else "d"
                extreme = v
            continue
        if direction == "u":
            if v > extreme:
                extreme = v
            elif extreme - v >= min_move:
                dirs.append("u")
                pts.append(extreme)
                direction, anchor, extreme = "d", extreme, v
        else:
            if v < extreme:
                extreme = v
            elif v - extreme >= min_move:
                dirs.append("d")
                pts.append(extreme)
                direction, anchor, extreme = "u", extreme, v
    if direction:
        dirs.append(direction)
        pts.append(extreme)
    return "".join(dirs), pts


def classify(values, min_move=0.25):
    if len(values) < 3:
        raise ValueError("Give at least 3 numbers (one per beat).")
    code, pts = segments(values, min_move)
    if not code:
        return "flat", "No move of %g or more: the arc is flat. Nothing changes for the viewer." % min_move, pts
    if code in NAMES:
        return code, NAMES[code], pts
    return code, "complex (%d turns). More than three changes of direction in one short story usually reads as noise; cut or merge beats." % (len(code) - 1), pts


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("values", help="comma separated scores, one per beat, from -1 to 1")
    ap.add_argument("--min-move", type=float, default=0.25, help="smallest change that counts as a turn (default 0.25)")
    a = ap.parse_args(argv)
    try:
        vals = [float(x) for x in a.values.split(",") if x.strip()]
        code, name, pts = classify(vals, a.min_move)
    except ValueError as e:
        print("error:", e, file=sys.stderr)
        return 2
    print("shape: %s" % name)
    print("turning points: %s" % ", ".join("%g" % p for p in pts))
    print("start %g, end %g, lowest %g, highest %g" % (vals[0], vals[-1], min(vals), max(vals)))
    print("Descriptive only: this labels your own scores. It does not predict views.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
