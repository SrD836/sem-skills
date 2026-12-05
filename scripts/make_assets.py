#!/usr/bin/env python3
"""Builds the sem-skills artwork (logo, hero, skill cards, method diagram) into assets/.
Run from anywhere: python scripts/make_assets.py. Edit the skill data below when a skill or its test results change."""
import os
from xml.sax.saxutils import escape

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")
os.makedirs(OUT + "/skills", exist_ok=True)

BG, PANEL, BAR, EDGE = "#0b0f14", "#111720", "#161e29", "#1f2a37"
TEXT, MUTED, TRACK = "#e8eef5", "#8a99ad", "#1a2330"
GREEN, AMBER, BLUE, VIOLET = "#7ee787", "#e3b341", "#79c0ff", "#d2a8ff"
GREY = "#46566a"
FONT = "IBM Plex Mono, ui-monospace, SFMono-Regular, Menlo, Consolas, 'DejaVu Sans Mono', monospace"
ADV = 0.6  # advance of one monospaced character, in em

# ---------- 5-pixel-wide pixel font (rows from the top; off = starting row) ----------
G = {
 "a": (2, [".###.", "....#", ".####", "#...#", ".####"]),
 "b": (0, ["#....", "#....", "####.", "#...#", "#...#", "#...#", "####."]),
 "c": (2, [".####", "#....", "#....", "#....", ".####"]),
 "d": (0, ["....#", "....#", ".####", "#...#", "#...#", "#...#", ".####"]),
 "e": (2, [".###.", "#...#", "#####", "#....", ".####"]),
 "f": (0, ["..##", ".#..", "###.", ".#..", ".#..", ".#..", ".#.."]),
 "g": (2, [".####", "#...#", "#...#", "#...#", ".####", "....#", ".###."]),
 "h": (0, ["#....", "#....", "####.", "#...#", "#...#", "#...#", "#...#"]),
 "i": (0, [".#.", "...", "##.", ".#.", ".#.", ".#.", "###"]),
 "j": (0, ["..#", "...", ".##", "..#", "..#", "..#", "..#", "#.#", "##."]),
 "k": (0, ["#...", "#...", "#..#", "#.#.", "##..", "#.#.", "#..#"]),
 "l": (0, ["##.", ".#.", ".#.", ".#.", ".#.", ".#.", "###"]),
 "m": (2, ["##.#.", "#.#.#", "#.#.#", "#.#.#", "#.#.#"]),
 "n": (2, ["####.", "#...#", "#...#", "#...#", "#...#"]),
 "o": (2, [".###.", "#...#", "#...#", "#...#", ".###."]),
 "p": (2, ["####.", "#...#", "#...#", "#...#", "####.", "#....", "#...."]),
 "q": (2, [".####", "#...#", "#...#", "#...#", ".####", "....#", "....#"]),
 "r": (2, ["#.##", "##..", "#...", "#...", "#..."]),
 "s": (2, [".####", "#....", ".###.", "....#", "####."]),
 "t": (1, [".#..", "###.", ".#..", ".#..", ".#.#", "..#."]),
 "u": (2, ["#...#", "#...#", "#...#", "#..##", ".##.#"]),
 "v": (2, ["#...#", "#...#", "#...#", ".#.#.", "..#.."]),
 "w": (2, ["#...#", "#...#", "#.#.#", "##.##", "#...#"]),
 "x": (2, ["#...#", ".#.#.", "..#..", ".#.#.", "#...#"]),
 "y": (2, ["#...#", "#...#", "#...#", ".####", "....#", "#...#", ".###."]),
 "z": (2, ["#####", "...#.", "..#..", ".#...", "#####"]),
 "-": (4, ["#####"]),
 ".": (6, ["#"]),
 " ": (0, ["..."]),
}


def gw(ch):
    return max(len(r) for r in G[ch][1])


def pixel_text(x, y, text, cell, fill):
    """Return a <path> with the text drawn as rectangles merged by row (proportional width)."""
    d = []
    cx = x
    for ch in text:
        off, rows = G[ch]
        w = gw(ch)
        for r, row in enumerate(rows):
            c = 0
            while c < w:
                if row[c] == "#":
                    s = c
                    while c < w and row[c] == "#":
                        c += 1
                    d.append("M%g %gh%gv%gh-%gz" % (cx + s * cell, y + (off + r) * cell, (c - s) * cell, cell, (c - s) * cell))
                else:
                    c += 1
        cx += (w + 1) * cell
    return '<path fill="%s" d="%s"/>' % (fill, "".join(d))


def pixel_width(text, cell):
    return (sum(gw(ch) + 1 for ch in text) - 1) * cell


def mono(x, y, size, s, fill, bold=False, anchor="start"):
    if s != s.strip() and s.strip():
        lead = len(s) - len(s.lstrip())
        return mono(x + lead * ADV * size, y, size, s.strip(), fill, bold)
    w = len(s) * ADV * size
    if anchor == "end":
        x -= w
    elif anchor == "middle":
        x -= w / 2
    return '<text x="%g" y="%g" font-size="%g" fill="%s"%s textLength="%g" lengthAdjust="spacing">%s</text>' % (
        x, y, size, fill, ' font-weight="700"' if bold else "", w, escape(s))


def runs(x, y, size, parts, anchor="start"):
    total = sum(len(t) for t, _ in parts) * ADV * size
    if anchor == "end":
        x -= total
    out = []
    for t, f in parts:
        out.append(mono(x, y, size, t, f))
        x += len(t) * ADV * size
    return "".join(out)


S_RECTS = (
    '<rect x="15" y="11" width="4" height="4"/><rect x="19" y="11" width="4" height="4"/><rect x="23" y="11" width="4" height="4"/><rect x="27" y="11" width="4" height="4"/>'
    '<rect x="11" y="15" width="4" height="4"/><rect x="11" y="19" width="4" height="4"/><rect x="15" y="23" width="4" height="4"/><rect x="19" y="23" width="4" height="4"/>'
    '<rect x="23" y="23" width="4" height="4"/><rect x="27" y="27" width="4" height="4"/><rect x="27" y="31" width="4" height="4"/><rect x="11" y="35" width="4" height="4"/>'
    '<rect x="15" y="35" width="4" height="4"/><rect x="19" y="35" width="4" height="4"/><rect x="23" y="35" width="4" height="4"/>'
)


def logo_s(x, y, size, cursor_class=""):
    k = size / 48
    cur = '<rect%s x="34" y="31" width="5" height="8" fill="%s"/>' % (' class="%s"' % cursor_class if cursor_class else "", AMBER)
    return ('<g transform="translate(%g %g) scale(%g)"><rect x="1.5" y="1.5" width="45" height="45" rx="7" fill="%s" stroke="%s" stroke-width="2"/>'
            '<g fill="%s">%s</g>%s</g>') % (x, y, k, BG, GREEN, GREEN, S_RECTS, cur)


BLINK = ("<style>.c{animation:b 1.1s steps(1) infinite}@keyframes b{50%{opacity:0}}"
         "@media (prefers-reduced-motion:reduce){.c{animation:none}}</style>")


def head(w, h, title, desc, blink=False):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" role="img" aria-labelledby="t d" font-family="%s">'
            '<title id="t">%s</title><desc id="d">%s</desc>%s') % (w, h, w, h, FONT.replace('"', "'"), escape(title), escape(desc), BLINK if blink else "")


def titlebar(x, y, w, h, title, size=15, r=12, bar=36):
    cy = y + bar / 2
    dots = "".join('<circle cx="%g" cy="%g" r="%g" fill="%s"/>' % (x + 22 + i * 20, cy, 6, c) for i, c in enumerate((AMBER, GREEN, BLUE)))
    return (
        '<rect x="%g" y="%g" width="%g" height="%g" rx="%d" fill="%s" stroke="%s" stroke-width="2"/>' % (x, y, w, h, r, PANEL, EDGE)
        + '<path d="M%g %gv-%gq0 -%d %d -%dh%gq%d 0 %d %dv%gz" fill="%s"/>' % (x + 1, y + bar, bar - r, r, r, r, w - 2 - 2 * r, r, r, r, bar - r, BAR)
        + dots + mono(x + w / 2, cy + size * 0.35, size, title, BLUE, anchor="middle")
    )


# ====================================================================== LOGO
def make_logo():
    H, cell = 200, 8
    tw = pixel_width("semanalia", cell)
    x0 = 190
    W = x0 + tw + 18 + 24 + 48
    svg = head(W, H, "Semanalia", "Semanalia logo: a pixel S in a screen frame with an amber cursor, and the word semanalia in pixel letters.", blink=True)
    svg += '<rect x="1" y="1" width="%d" height="%d" rx="18" fill="%s" stroke="%s" stroke-width="2"/>' % (W - 2, H - 2, BG, EDGE)
    svg += logo_s(40, 40, 120)
    svg += pixel_text(x0, 72, "semanalia", cell, TEXT)
    svg += '<rect class="c" x="%d" y="80" width="24" height="48" fill="%s"/>' % (x0 + tw + 18, AMBER)
    svg += "</svg>"
    return svg


# ====================================================================== HERO
def make_hero():
    W, H = 1280, 640
    svg = head(W, H, "Semanalia skills", "A dark terminal window with the Semanalia pixel S logo, the title sem-skills, the line Read it. Check it. Install it., the five skill names and the command /plugin install semqcrypt@sem-skills.", blink=True)
    svg += '<defs><radialGradient id="g" cx="50%%" cy="50%%" r="50%%"><stop offset="0" stop-color="%s" stop-opacity=".16"/><stop offset="1" stop-color="%s" stop-opacity="0"/></radialGradient></defs>' % (GREEN, GREEN)
    svg += '<rect width="%d" height="%d" fill="%s"/>' % (W, H, BG)
    svg += titlebar(40, 40, 1200, 560, "~/sem-skills", size=18, r=14, bar=48)
    svg += '<circle cx="210" cy="360" r="230" fill="url(#g)"/>'
    svg += logo_s(100, 250, 220)
    X = 390
    svg += runs(X, 170, 24, [("~/sem-skills", BLUE), (" $ ", MUTED), ("ls plugins", GREEN)])
    svg += pixel_text(X, 196, "sem-skills", 12, TEXT)
    svg += '<rect x="%d" y="318" width="228" height="8" fill="%s"/>' % (X, AMBER)
    svg += mono(X, 382, 34, "Read it. Check it. Install it.", GREEN, bold=True)
    # skill names by category
    cw = 22 * ADV
    names = [("semdynamo", BLUE), ("semqcrypt", BLUE), ("semjanus", VIOLET), ("semwalden", VIOLET), ("semtiller", VIOLET)]
    x = X
    pos = []
    for i, (n, col) in enumerate(names):
        svg += mono(x, 438, 22, n, col)
        pos.append((x, x + len(n) * cw))
        x += len(n) * cw + (3 * cw if i not in (1,) else 6 * cw)
    svg += '<rect x="%g" y="452" width="%g" height="3" fill="%s"/>' % (pos[0][0], pos[1][1] - pos[0][0], BLUE)
    svg += '<rect x="%g" y="452" width="%g" height="3" fill="%s"/>' % (pos[2][0], pos[4][1] - pos[2][0], VIOLET)
    svg += mono(pos[0][0], 478, 16, "technical", MUTED)
    svg += mono(pos[2][0], 478, 16, "thinking", MUTED)
    # install line
    svg += '<rect x="%d" y="506" width="790" height="64" rx="8" fill="%s" stroke="%s" stroke-width="2"/>' % (X, BG, EDGE)
    svg += runs(X + 28, 547, 28, [("$ ", GREEN), ("/plugin install ", TEXT), ("semqcrypt@sem-skills", BLUE)])
    cx = X + 28 + len("$ /plugin install semqcrypt@sem-skills") * 28 * ADV + 10
    svg += '<rect class="c" x="%g" y="522" width="16" height="32" fill="%s"/>' % (cx, AMBER)
    svg += "</svg>"
    return svg


# ====================================================================== CARDS
SKILLS = {
    "semdynamo": dict(kind="Technical", col=BLUE, post="002", slug="002-osmani", ptitle="Can Your Agent Do More Than You Ask?",
                      desc="Re-plans a roadmap for AI agents: measures the checks you really have, places the team on the 2x to 100x ladder.",
                      steps="inventory › place › re-plan › triage › experiment › build checks",
                      max=48, rows=[("Haiku", 16, 41), ("Sonnet", 20, 46)], note="1 run per case, 3 cases, graded blind"),
    "semqcrypt": dict(kind="Technical", col=BLUE, post="003", slug="003-post-quantum-encryption", ptitle="Eight tech companies want encryption changed now",
                      desc="Finds quantum-vulnerable crypto with file:line and plans the move to ML-KEM and ML-DSA, most urgent first.",
                      steps="inventory › classify › prioritise › plan › report",
                      max=16, rows=[("Haiku", 12, 16), ("Sonnet", None, 16)], note="1 run per case, 3 cases, graded blind"),
    "semjanus": dict(kind="Thinking", col=VIOLET, post="004", slug="004-dan-koe", ptitle="Can One Day Fix Your Life?",
                     desc="Compares what you say with what you did, tests explanations before blaming fear, then sets if-then plans.",
                     steps="frame › ledger › explanations › one goal › if-then › reviews",
                     max=48, rows=[("Haiku", 28, 35), ("Sonnet", 28, 47)], note="1 run per case, 3 cases, graded blind"),
    "semwalden": dict(kind="Thinking", col=VIOLET, post="005", slug="005-dan-koe-deep-work", ptitle="Can One Hour Every Morning Change Your Life?",
                      desc="Counts the hours you really have, picks one project, chooses the slot from your data and sets a four-week test.",
                      steps="claim › price the hour › one project › the slot › four-week test",
                      max=48, rows=[("Haiku", 25, 36), ("Sonnet", 28, 45)], note="Round 1, graded blind. After fixes (same cases): 45 and 48"),
    "semtiller": dict(kind="Thinking", col=VIOLET, post="006", slug="006-hussain-ibarra", ptitle='Does Becoming "Unemployable" Save You From AI?',
                      desc="Checks a career move made out of fear of AI: quotes, numbers, base rates and who sells what, then a cheap test.",
                      steps="intake › claims › base rates › follow the money › cheap test",
                      max=48, rows=[("Haiku", 22, 38), ("Sonnet", 26, 45)], note="1 run per case, 3 cases, graded blind"),
}


def wrap(s, n):
    words, lines, cur = s.split(), [], ""
    for w in words:
        if len(cur) + len(w) + (1 if cur else 0) > n:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    return lines


def make_card(name, c):
    W, H = 720, 440
    col = c["col"]
    svg = head(W, H, "%s skill card" % name,
               "%s, a %s skill from Semanalia post %s. %s Without the skill vs with it, checks passed out of %d: %s." % (
                   name, c["kind"].lower(), c["post"], c["desc"], c["max"],
                   "; ".join("%s %s to %d" % (m, "no baseline" if a is None else a, b) for m, a, b in c["rows"])))
    svg += '<rect width="%d" height="%d" fill="%s"/>' % (W, H, BG)
    svg += titlebar(12, 12, 696, 416, "~/sem-skills/plugins/" + name, size=15, bar=36)
    # header: name in pixels + type label
    svg += pixel_text(40, 70, name, 6, col)
    tw = len(c["kind"]) * ADV * 18 + 28
    svg += '<rect x="%g" y="80" width="%g" height="30" rx="5" fill="none" stroke="%s" stroke-width="2"/>' % (680 - tw, tw, col)
    svg += mono(680 - tw / 2, 101, 18, c["kind"], col, anchor="middle")
    svg += '<rect x="40" y="134" width="100" height="4" fill="%s"/>' % AMBER
    assert len(wrap(c["desc"], 58)) <= 2, name
    for i, line in enumerate(wrap(c["desc"], 58)):
        svg += mono(40, 170 + i * 25, 18, line, TEXT)
    assert len(c["steps"]) <= 64, name
    # steps
    parts = []
    for i, s in enumerate(c["steps"].split(" › ")):
        if i:
            parts.append((" › ", AMBER))
        parts.append((s, MUTED))
    svg += runs(40, 226, 16, parts)
    # chart panel
    svg += '<rect x="32" y="244" width="656" height="140" rx="8" fill="%s" stroke="%s" stroke-width="2"/>' % (BG, EDGE)
    svg += runs(52, 270, 16, [("$ ", GREEN), ("evals --checks-passed", BLUE)])
    lx = 668
    svg += mono(lx, 270, 15, "with skill", TEXT, anchor="end")
    svg += '<rect x="%g" y="258" width="12" height="12" fill="%s"/>' % (lx - 10 * 15 * ADV - 20, col)
    svg += mono(lx - 10 * 15 * ADV - 32, 270, 15, "without", TEXT, anchor="end")
    svg += '<rect x="%g" y="258" width="12" height="12" fill="%s"/>' % (lx - 10 * 15 * ADV - 32 - 7 * 15 * ADV - 20, GREY)
    TX, TW, BH = 130, 390, 22
    mx = c["max"]
    unit = TW / mx
    # cell-shaped slots (one per check)
    gaps = "".join("M%g 0v%d" % (i * unit, BH) for i in range(1, mx))
    svg += '<defs><path id="s%s" d="%s" stroke="%s" stroke-width="1.6" fill="none"/></defs>' % (name[3:], gaps, BG)
    for i, (m, a, b) in enumerate(c["rows"]):
        y = 292 + i * 40
        svg += mono(52, y + 17, 18, m, TEXT)
        svg += '<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (TX, y, TW, BH, TRACK)
        wa = 0 if a is None else a * unit
        if a is not None:
            svg += '<rect x="%d" y="%d" width="%g" height="%d" fill="%s"/>' % (TX, y, wa, BH, GREY)
        svg += '<rect x="%g" y="%d" width="%g" height="%d" fill="%s"/>' % (TX + wa, y, b * unit - wa, BH, col)
        svg += '<use href="#s%s" x="%d" y="%d"/>' % (name[3:], TX, y)
        if a is None:
            svg += mono(534, y + 17, 18, str(b), TEXT, bold=True)
            svg += mono(534 + 3 * 18 * ADV, y + 17, 14, "no baseline", MUTED)
        else:
            val = "%d → %d" % (a, b)
            svg += mono(534, y + 17, 18, val, TEXT)
            svg += mono(534 + (len(val) + 1) * 18 * ADV, y + 17, 18, "+%d" % (b - a), AMBER, bold=True)
    svg += mono(52, 374, 14, c["note"], MUTED)
    svg += mono(668, 374, 14, "max %d" % mx, MUTED, anchor="end")
    # footer: post
    svg += runs(40, 412, 16, [("└ ", AMBER), ("post %s" % c["post"], BLUE), (" · " + c["ptitle"], TEXT)])
    svg += "</svg>"
    return svg


# ====================================================================== DIAGRAM
def make_flow():
    W, H = 1200, 590
    nodes = [
        ("01", "read", BLUE, "Read the post", ["A viral post or a news", "story, read in full."]),
        ("02", "check", BLUE, "Contrast it", ["Quotes and numbers checked", "against sources; what holds", "up is kept."]),
        ("03", "write", GREEN, "Write the skill", ["A SKILL.md for coding agents", "and a chat version to paste."]),
        ("04", "run", AMBER, "Test with and without", ["3 requests on Haiku and", "Sonnet, same files, once", "with the skill, once without."]),
        ("05", "grade", AMBER, "Grade blind", ["A separate grader scores", "the answers without knowing", "which one used the skill."]),
        ("06", "publish", GREEN, "Publish the evidence", ["Raw answers, scores and an", "EVIDENCE.md with sources."]),
    ]
    svg = head(W, H, "How a Semanalia skill is made and tested",
               "Six steps: read the post, contrast it, write the skill, test with and without the skill, grade blind, publish the evidence.")
    svg += '<rect width="%d" height="%d" fill="%s"/>' % (W, H, BG)
    svg += titlebar(20, 20, 1160, 550, "~/sem-skills/how-we-test", size=17, r=14, bar=44)
    NW, NH, GAP = 340, 170, 30
    X0, Y = 70, 100
    ys = [Y, Y + NH + 60]
    cent = []
    for i, (num, verb, col, title, cap) in enumerate(nodes):
        r, k = divmod(i, 3)
        x, y = X0 + k * (NW + GAP), ys[r]
        cent.append((x, y))
        svg += '<rect x="%d" y="%d" width="%d" height="%d" rx="8" fill="%s" stroke="%s" stroke-width="2"/>' % (x, y, NW, NH, BG, col)
        svg += mono(x + 22, y + 36, 20, num, col, bold=True)
        svg += mono(x + NW - 22, y + 36, 16, "$ " + verb, MUTED, anchor="end")
        svg += mono(x + 22, y + 78, 22, title, TEXT, bold=True)
        for j, line in enumerate(cap):
            svg += mono(x + 22, y + 110 + j * 24, 17, line, MUTED)
        if k < 2:
            ax = x + NW + 5
            svg += '<path d="M%d %dh%d m-8 -8 l8 8 l-8 8" fill="none" stroke="%s" stroke-width="2.5" stroke-linecap="square"/>' % (ax, y + NH // 2, GAP - 12, GREEN)
    # connector 03 -> 04
    x3, y3 = cent[2][0] + NW // 2, ys[0] + NH
    x4, y4 = cent[3][0] + NW // 2, ys[1]
    mid = (y3 + y4) / 2
    svg += '<path d="M%d %dv%g h%d v%g m-8 -8 l8 8 l8 -8" fill="none" stroke="%s" stroke-width="2.5" stroke-linecap="square" stroke-linejoin="miter"/>' % (
        x3, y3, mid - y3, x4 - x3, y4 - mid, GREEN)
    svg += runs(70, 548, 16, [("$ ", GREEN), ("1 run per case, 3 cases per skill: a sanity check, not a benchmark.", MUTED)])
    svg += "</svg>"
    return svg


def write(path, s):
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(s + "\n")


write(OUT + "/logo.svg", make_logo())
write(OUT + "/hero.svg", make_hero())
for n, c in SKILLS.items():
    write(OUT + "/skills/%s.svg" % n, make_card(n, c))
write(OUT + "/how-it-works.svg", make_flow())
print("ok")
