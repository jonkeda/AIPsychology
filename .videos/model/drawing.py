"""What the videos on the model are drawn with: shapes, the people, the diagram of the states, and `save`.

Blue is trust and work; coral is meaning and painting.
"""
from pathlib import Path

INK, MUTED, BLUE, PANEL = "var(--slide-foreground)", "var(--slide-muted)", "var(--slide-accent)", "var(--slide-panel)"
CORAL, LINE, GREEN = "#d9482b", "#c3c9e2", "#23795f"
_folder = None


def into(folder):
    """Where the pictures go."""
    global _folder
    _folder = Path(folder)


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


def save(name, *parts, h=580):
    _folder.joinpath(name + ".svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 {h}" font-family="Segoe UI, Helvetica Neue, Arial, sans-serif">\n'
        + "\n".join(parts) + "\n</svg>\n", encoding="utf-8")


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


def states(name, lit=(), mark="", burnout=False):
    out = [arrows]
    for k, (x, y, s) in S.items():
        c = lit[k] if k in lit else None
        out.append(g(k, r(x, y, W, H, PANEL, INK, 4, 10), t(x + W / 2, y + 49, s, 27 if len(s) > 16 else 29, INK, 600)))
        if c:
            out.append(g(k + "lit", r(x - 6, y - 6, W + 12, H + 12, c, c, 0, 14), t(x + W / 2, y + 50, s, 31, "#ffffff", 700)))
    out.append(f'<path d="M1404 430 H1594 L1570 508 H1380 Z" fill="{PANEL}" stroke="{INK}" stroke-width="4"/>' + t(1487, 479, "Burnout", 29, INK, 600))
    if burnout:
        out.append(g("burnout", f'<path d="M1398 424 H1600 L1574 514 H1372 Z" fill="{CORAL}"/>', t(1487, 480, "Burnout", 31, "#ffffff", 700)))
    save(name, *out, mark)


def three(name, items, *more):
    out = list(more)
    for n, (id_, icon, c, lines) in enumerate(items):
        x = 280 + n * 520
        out.append(g(id_, f'<circle cx="{x}" cy="190" r="130" fill="{c}"/>', i(icon, x - 70, 120, 140, "#ffffff"),
                     *[t(x, 390 + k * 50, s, 44 if k == 0 else 34, INK if k == 0 else MUTED, 700 if k == 0 else 400) for k, s in enumerate(lines)]))
    save(name, *out)
