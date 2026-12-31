"""Draws the video's pictures: python3 pictures/draw.py, from the video's folder.

Blue is trust and work; coral is meaning and painting. The band under a drawing is the map that builds up.
"""
from pathlib import Path

HERE = Path(__file__).parent
INK, MUTED, BLUE, PANEL = "var(--slide-foreground)", "var(--slide-muted)", "var(--slide-accent)", "var(--slide-panel)"
CORAL, LINE = "#d9482b", "#c3c9e2"
STOPS = ["Two questions", "What lies behind it", "Where people are", "A good place"]


def t(x, y, s, size=32, fill=INK, w=400, a="middle"):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" text-anchor="{a}" fill="{fill}">{s}</text>'


def r(x, y, w, h, fill=PANEL, stroke=LINE, sw=4, rx=14):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def i(name, x, y, s, c=INK):
    return f'<use href="#icon-{name}" x="{x}" y="{y}" width="{s}" height="{s}" color="{c}"/>'


def p(d, c=INK, w=6, extra=""):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def person(x, y, s, c=INK):
    return (f'<circle cx="{x}" cy="{y - 0.62 * s}" r="{0.27 * s}" fill="{c}"/>'
            f'<path d="M{x - 0.45 * s} {y + 0.3 * s} a{0.45 * s} {0.5 * s} 0 0 1 {0.9 * s} 0 z" fill="{c}"/>')


def screen(x, y, w, h):
    """A screen with lines of code."""
    out = r(x, y, w, h, PANEL, INK, 6) + f'<path d="M{x} {y + 44} H{x + w}" stroke="{INK}" stroke-width="6"/>'
    for n, (dx, l) in enumerate([(0, .5), (.08, .62), (.16, .45), (.08, .3), (0, .55)]):
        yy = y + 72 + n * (h - 92) / 5
        out += f'<rect x="{x + 28 + dx * w}" y="{yy}" width="{l * w}" height="{min(14, h / 14)}" rx="{min(7, h / 28)}" fill="{BLUE}" fill-opacity="{1 if n % 2 == 0 else .45}"/>'
    return out


def easel(x, y, w, h):
    """An easel with a painting: hills and a sun."""
    legs = p(f"M{x + w * .22} {y + h} L{x + w * .02} {y + h + 110} M{x + w * .78} {y + h} L{x + w * .98} {y + h + 110} M{x + w / 2} {y - 34} V{y}", "#8a5a3c", 12)
    c = f"c{x}{y}"
    return (legs + f'<clipPath id="{c}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{c})">'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fbe3c0"/>'
            f'<circle cx="{x + w * .7}" cy="{y + h * .34}" r="{h * .15}" fill="{CORAL}"/>'
            f'<path d="M{x} {y + h * .72} Q{x + w * .3} {y + h * .38} {x + w * .6} {y + h * .7} T{x + w} {y + h * .6} V{y + h} H{x} Z" fill="#4f8f86"/>'
            f'<path d="M{x} {y + h * .9} Q{x + w * .4} {y + h * .62} {x + w} {y + h * .86} V{y + h} H{x} Z" fill="#2f6660"/></g>'
            + r(x, y, w, h, "none", "#8a5a3c", 10, 2))


def bubble(x, y, w, h, c, lines, tail, size=40):
    """A speech bubble; tail is the x of its point."""
    out = f'<path d="M{tail - 26} {y + h - 4} L{tail} {y + h + 44} L{tail + 34} {y + h - 4} Z" fill="{c}"/>' + r(x, y, w, h, c, c, 0, 26)
    top = y + h / 2 - (len(lines) - 1) * size * .62 + size * .34
    return out + "".join(t(x + w / 2, top + n * size * 1.24, s, size, "#ffffff", 600) for n, s in enumerate(lines))


def tag(x, y, w, s, c=BLUE, size=36):
    return r(x, y, w, 64, c, c, 0, 32) + t(x + w / 2, y + 44, s, size, "#ffffff", 600)


def band(now):
    """The map as a band: the layers so far filled, this one large, the rest an outline."""
    out = ""
    for n, s in enumerate(STOPS):
        x = 20 + n * 395
        fill, ink, line = (BLUE, "#ffffff", BLUE) if n == now else ((PANEL, INK, BLUE) if n < now else ("none", MUTED, LINE))
        out += r(x, 590, 375, 60, fill, line, 4, 30) + t(x + 187, 630, s, 30, ink, 600)
    return out


def save(name, *parts, h=660):
    HERE.joinpath(name + ".svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 {h}" font-family="Segoe UI, Helvetica Neue, Arial, sans-serif">\n'
        + "\n".join(parts) + "\n</svg>\n", encoding="utf-8")


# The title: many people round one AI, each with a response of their own.
faces = [("smile", BLUE), ("circle-help", MUTED), ("frown", CORAL), ("heart", CORAL), ("shield", BLUE), ("eye", MUTED)]
save("title",
     g("ai", f'<circle cx="800" cy="200" r="104" fill="{BLUE}"/>', t(800, 232, "AI", 92, "#ffffff", 700)),
     g("people", *[person(x, 340, 130, INK) + i(n, x - 30, 120, 60, c)
                   for x, (n, c) in zip((130, 340, 550, 1050, 1260, 1470), faces)]),
     g("guesses", tag(390, 480, 820, "Well-grounded guesses, not a tested theory", INK)), h=570)

# The programmer at work and on Sunday.
work = g("work", t(400, 50, "At work", 44, BLUE, 700), screen(290, 100, 430, 290), person(170, 420, 220), tag(400, 440, 210, "with AI"))
sunday = g("sunday", t(1200, 50, "On Sunday", 44, CORAL, 700), easel(1140, 110, 330, 240), person(990, 420, 220))
save("programmer", work, sunday, g("without", tag(1180, 500, 260, "without AI", CORAL)),
     g("line", p("M800 40 V540", LINE, 4)), h=580)

# Trust grows in steps, with one back.
xs, hs = (190, 450, 710, 970, 1230), (90, 190, 290, 190, 380)
stairs = [r(x, 530 - h, 240, h, PANEL if n != 3 else "#fbe1da", BLUE if n != 3 else CORAL, 5, 8) for n, (x, h) in enumerate(zip(xs, hs))]
save("trust",
     g("question", bubble(20, 10, 560, 100, BLUE, ["Can I trust AI?"], 120, 46)),
     g("work", person(720, 165, 130), screen(810, 20, 230, 150)),
     g("small", stairs[0], t(310, 495, "small tasks", 32, INK, 600)),
     g("bigger", stairs[1], stairs[2], t(570, 495, "bigger tasks", 32, INK, 600), t(830, 495, "bigger still", 32, INK, 600)),
     g("back", stairs[3], t(1090, 440, "a step back", 32, CORAL, 700), t(1090, 484, "after a mistake", 30, CORAL)),
     g("on", stairs[4], person(1350, 105, 120)), band(0))

# The second question.
save("meaning",
     g("question", bubble(20, 10, 860, 100, CORAL, ["What does AI mean for me?"], 330, 46)),
     g("painting", easel(610, 190, 330, 220), person(430, 470, 230), i("heart", 340, 140, 0, CORAL)),
     g("fun", i("smile", 1050, 200, 110, CORAL), t(1190, 270, "the painting itself", 38, INK, 600, "start"), t(1190, 318, "is the fun", 38, INK, 600, "start")),
     g("better", f'<circle cx="1105" cy="445" r="55" fill="{BLUE}"/>', t(1105, 461, "AI", 46, "#ffffff", 700),
       t(1190, 434, "a better AI", 38, INK, 600, "start"), t(1190, 482, "does not change that", 38, INK, 600, "start")), band(0))

# Identity stakes: a balance.
save("stakes",
     p("M800 90 V500 M650 500 H950", INK, 10), f'<path d="M330 270 L1270 90" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
     f'<circle cx="800" cy="180" r="18" fill="{INK}"/>',
     g("painting", easel(230, 300, 200, 130), t(520, 380, "part of who", 36, CORAL, 700, "start"), t(520, 424, "this person is", 36, CORAL, 700, "start")),
     g("code", screen(1170, 120, 200, 140), t(1270, 312, "just needs", 36, BLUE, 700), t(1270, 356, "to work", 36, BLUE, 700)),
     g("name", tag(40, 20, 380, "Identity stakes", INK, 40)), band(1))

# Delegation level: from a summary to a whole job.
blocks = "".join(r(690 + n * 100, 400 - n * 50, 84, 60 + n * 50, BLUE, BLUE, 0, 8).replace("/>", f' fill-opacity="{.3 + n * .17:.2f}"/>') for n in range(5))
save("delegation",
     g("name", tag(40, 20, 400, "Delegation level", INK, 40)),
     person(300, 420, 230), t(300, 548, "the person", 32, MUTED, 600),
     f'<circle cx="1420" cy="350" r="100" fill="{BLUE}"/>', t(1420, 380, "AI", 86, "#ffffff", 700),
     g("over", p("M450 505 H1240 M1210 480 L1242 505 L1210 530", INK, 8), t(850, 558, "hand over", 34, INK, 600)),
     g("summary", r(690, 400, 84, 60, BLUE, BLUE, 0, 8), t(672, 442, "a summary", 32, INK, 600, "end")),
     g("whole", blocks, t(1130, 170, "a whole job", 34, INK, 700)),
     g("unseen", i("eye-off", 265, 110, 80, CORAL), t(380, 145, "did not see", 32, CORAL, 700, "start"), t(380, 185, "it being made", 32, CORAL, 700, "start")), band(1))

# Checking, and barriers.
pile = "".join(f'<use href="#kit-doc" x="{x}" y="{y}" width="110" height="130"/>' for x, y in ((430, 390), (550, 390), (490, 300), (610, 300), (550, 210)))
save("checking",
     g("check", person(200, 460, 230), i("search-check", 290, 260, 100, BLUE), pile),
     g("burden", tag(150, 20, 470, "Verification burden", INK, 40)),
     p("M800 20 V540", LINE, 4),
     g("stop", person(960, 460, 230), p("M1190 130 V520 M1190 210 H1430 M1190 330 H1430 M1430 130 V520", CORAL, 14),
       f'<circle cx="1530" cy="320" r="58" fill="{BLUE}"/>', t(1530, 338, "AI", 50, "#ffffff", 700)),
     g("rules", r(1215, 225, 190, 90, "#fbe1da", CORAL, 4, 8), t(1310, 282, "rules", 38, CORAL, 700)),
     g("money", r(1215, 350, 190, 90, "#fbe1da", CORAL, 4, 8), t(1310, 407, "money", 38, CORAL, 700)),
     g("barriers", tag(860, 20, 260, "Barriers", INK, 40)), band(1))

# The states, after images/states.png of the model.
S = {"notusing": (10, 250, "Not Using"), "refusal": (350, 60, "Values Refusal"), "guarded": (350, 250, "Guarded Evaluation"),
     "open": (350, 430, "Open Evaluation"), "shock": (700, 110, "Identity Shock"), "scope": (1050, 220, "Scope Boundary"),
     "calibrated": (700, 430, "Calibrated Use"), "overuse": (1050, 430, "Overuse")}
W, H = 280, 78


def head(x, y, dx, dy):
    return f'<path d="M{x} {y} l{-dx * 20 - dy * 11} {-dy * 20 - dx * 11} l{dy * 22} {dx * 22} z" fill="{MUTED}"/>'


def a(d, *heads):
    return p(d, MUTED, 4) + "".join(head(*h) for h in heads)


arrows = "".join([
    a("M290 270 H320 V99 H334", (348, 99, 1, 0)), a("M290 289 H334", (348, 289, 1, 0)), a("M290 308 H320 V469 H334", (348, 469, 1, 0)),
    a("M490 344 V414", (490, 330, 0, -1), (490, 428, 0, 1)), a("M630 270 H665 V149 H684", (698, 149, 1, 0)),
    a("M630 289 H1015 V270 H1034", (1048, 270, 1, 0)), a("M980 149 H1190 V204", (1190, 218, 0, 1)),
    a("M646 469 H684", (632, 469, -1, 0), (698, 469, 1, 0)), a("M996 469 H1034", (982, 469, -1, 0), (1048, 469, 1, 0)),
    a("M1330 469 H1366", (1380, 469, 1, 0)), a("M1470 508 V548 H490 V524", (490, 510, 0, -1))])


def states(name, lit=(), mark="", now=2, burnout=False):
    out = [arrows]
    for k, (x, y, s) in S.items():
        c = lit[k] if k in lit else None
        out.append(g(k, r(x, y, W, H, PANEL, INK, 4, 10), t(x + W / 2, y + 49, s, 27 if len(s) > 16 else 29, INK, 600)))
        if c:
            out.append(g(k + "lit", r(x - 6, y - 6, W + 12, H + 12, c, c, 0, 14), t(x + W / 2, y + 50, s, 31, "#ffffff", 700)))
    out.append(f'<path d="M1404 430 H1594 L1570 508 H1380 Z" fill="{PANEL}" stroke="{INK}" stroke-width="4"/>' + t(1487, 479, "Burnout", 29, INK, 600))
    if burnout:
        out.append(g("burnout", f'<path d="M1398 424 H1600 L1574 514 H1372 Z" fill="{CORAL}"/>', t(1487, 480, "Burnout", 31, "#ffffff", 700)))
    save(name, *out, mark, band(now))


states("states", mark=g("work", i("code", 948, 372, 54, BLUE), f'<circle cx="975" cy="399" r="44" fill="none" stroke="{BLUE}" stroke-width="6"/>')
       + g("painting", i("palette", 23, 192, 54, CORAL), f'<circle cx="50" cy="219" r="44" fill="none" stroke="{CORAL}" stroke-width="6"/>'))
states("examples", {"shock": CORAL, "calibrated": BLUE, "overuse": INK})
states("toomuch", {"overuse": INK}, burnout=True,
       mark=g("doctor", i("stethoscope", 1430, 290, 96, CORAL), t(1478, 276, "a doctor", 34, CORAL, 700)))


# The end: the eight states, some marked as a good place. The model says any state can be one.
GOOD = "#23795f"
states("end", now=9, mark=g("good", *[f'<circle cx="{S[k][0] + W - 8}" cy="{S[k][1]}" r="30" fill="{GOOD}"/>' + i("heart", S[k][0] + W - 26, S[k][1] - 18, 36, "#ffffff")
                                     for k in ("notusing", "refusal", "scope", "calibrated")],
                         f'<circle cx="1080" cy="70" r="30" fill="{GOOD}"/>', i("heart", 1062, 52, 36, "#ffffff"), t(1125, 81, "can be a good place", 34, GOOD, 700, "start")))


def three(name, now, items, *more):
    out = list(more)
    for n, (id_, icon, c, lines) in enumerate(items):
        x = 280 + n * 520
        out.append(g(id_, f'<circle cx="{x}" cy="190" r="130" fill="{c}"/>', i(icon, x - 70, 120, 140, "#ffffff"),
                     *[t(x, 390 + k * 50, s, 44 if k == 0 else 34, INK if k == 0 else MUTED, 700 if k == 0 else 400) for k, s in enumerate(lines)]))
    save(name, *out, band(now))


three("goodplace", 3, [("sustainable", "repeat", BLUE, ["Sustainable", "they can keep it up"]),
                       ("chosen", "signpost", BLUE, ["Freely chosen", "it was their own choice"]),
                       ("worthwhile", "heart", CORAL, ["Worthwhile", "it gives them something"])],
      g("more", tag(480, 490, 640, "More AI is not always better", INK)))
three("uses", 9, [("self", "user", BLUE, ["For people themselves", "one activity, one state"]),
                  ("helpers", "users", BLUE, ["Coaches, managers", "ask, and offer help"]),
                  ("courses", "graduation-cap", CORAL, ["Courses, AI help", "built on the model"])])

# The two questions, side by side, over the whole map.
save("questions",
     g("trust", bubble(40, 10, 640, 130, BLUE, ["Can I trust AI?"], 330, 52), screen(230, 220, 250, 180), person(560, 420, 150)),
     g("mean", bubble(840, 10, 740, 130, CORAL, ["What does AI mean for me?"], 1210, 52), easel(1080, 230, 230, 150), person(1420, 420, 150)),
     band(9))
