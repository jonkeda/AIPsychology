"""Draws the video's pictures: python3 pictures/draw.py, from the video's folder."""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from drawing import *  # noqa: E402,F403

into(Path(__file__).parent)
WOOD = "#d9b48f"
# The manager is blue, the senior is coral, in every picture.
MANAGER, SENIOR = BLUE, CORAL


def dot(icon, cx, cy, rad, c):
    """An icon in a filled circle."""
    return f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="{c}"/>' + i(icon, cx - rad * .55, cy - rad * .55, rad * 1.1, "#ffffff")


def ai(cx, cy, rad):
    return f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="{INK}"/>' + t(cx, cy + rad * .32, "AI", rad * .9, "#ffffff", 700)


def lines(x, y, ss, size=36, c=INK, w=600, a="start"):
    return "".join(t(x, y + n * size * 1.3, s, size, c, w, a) for n, s in enumerate(ss))


def mistakes(x, y, w, h, n=11):
    """The senior's list: a page with a cross before every line."""
    out, step = r(x, y, w, h, PANEL, INK, 5, 8), (h - 30) / n
    for k in range(n):
        yy, s = y + 15 + step * (k + .5), min(step * .28, 11)
        out += p(f"M{x + 24 - s} {yy - s} l{2 * s} {2 * s} m0 {-2 * s} l{-2 * s} {2 * s}", CORAL, max(3, s * .5))
        out += f'<rect x="{x + 48}" y="{yy - 5}" width="{(w - 72) * (.95, .7, .85, .6)[k % 4]}" height="10" rx="5" fill="{LINE}"/>'
    return out


def struck(x, y, s, size, w):
    return t(x, y, s, size, MUTED, 600, "start") + p(f"M{x - 8} {y - size * .32} H{x + w}", CORAL, 5)


def pile(x, y):
    """Three reports on top of each other."""
    return "".join(r(x + n * 22, y + n * 16, 120, 150, PANEL, INK, 4, 6) + "".join(
        f'<rect x="{x + n * 22 + 18}" y="{y + n * 16 + 28 + k * 28}" width="{(84, 60, 76, 50)[k]}" height="9" rx="4" fill="{LINE}"/>' for k in range(4)) for n in range(3))


# What it is.
save("title", g("ai", ai(200, 210, 120)), g("manager", p("M350 210 H480", MUTED, 6, 'stroke-dasharray="2 18"'), person(640, 330, 260, MANAGER)),
     g("talk", person(1340, 330, 260, SENIOR), i("messages-square", 900, 110, 190, INK)),
     g("guesses", tag(390, 490, 820, "Well-grounded guesses, not a tested theory", INK)))

# Another look.
save("convince", person(210, 500, 240, MANAGER), g("question", bubble(30, 20, 760, 120, MANAGER, ["“How do I convince them?”"], 220, 50)),
     ai(1000, 290, 100),
     g("arguments", i("megaphone", 1160, 130, 110, MUTED), struck(1300, 202, "arguments", 46, 232)),
     g("questions", i("message-circle-question", 1160, 340, 110, BLUE), t(1300, 412, "questions", 50, BLUE, 700, "start")))
save("list", person(230, 420, 280, SENIOR), g("list", mistakes(470, 20, 370, 480), t(655, 556, "eleven mistakes", 38, CORAL, 700)),
     g("known", dot("award", 1190, 190, 120, SENIOR), lines(1190, 385, ["clients ask for", "their reports by name"], 42, INK, 700, "middle")))
save("another-look", mistakes(670, 10, 260, 340),
     g("right", dot("check", 300, 130, 90, GREEN), t(300, 285, "may be right", 42, INK, 700), p("M420 130 H640", MUTED, 5, 'stroke-dasharray="2 16"')),
     g("proud", dot("heart", 1300, 130, 90, SENIOR), t(1300, 285, "may be proud of it", 42, INK, 700), p("M1180 130 H960", MUTED, 5, 'stroke-dasharray="2 16"')),
     g("findout", struck(390, 500, "convince", 54, 232), p("M680 482 H850 M822 458 L850 482 L822 506", INK, 7), tag(900, 445, 320, "find out", GREEN, 46).replace('height="64"', 'height="76"').replace("489", "498")))

# Half a page.
page = r(330, 10, 940, 560, PANEL, INK, 6, 12)
opening = dot("door-open", 420, 110, 52, BLUE) + lines(510, 96, ["“I read your list, and", "I'd like to use it.”"], 42)
save("plan", page, g("opening", opening))
save("plan-questions", page, opening,
     g("first", dot("message-circle-question", 420, 285, 52, BLUE), lines(510, 300, ["“Which mistakes worry you most?”"], 42)),
     g("second", dot("message-circle-question", 420, 450, 52, BLUE), lines(510, 436, ["“Which part do you want", "to keep hold of?”"], 42)))
save("avoid-offer", g("avoid", screen(200, 60, 420, 290), i("sparkles", 360, 150, 110, CORAL), p("M170 380 L650 30", CORAL, 16), t(410, 470, "avoid: a demonstration", 42, CORAL, 700)),
     p("M800 30 V540", LINE, 4),
     g("offer", person(1200, 330, 230, SENIOR), t(1200, 530, "offer: help decide", 42, GREEN, 700),
       pile(880, 195), pile(1390, 195),
       t(967, 440, "with AI", 34, INK, 600), t(1477, 440, "without AI", 34, INK, 600)))
save("practice", person(300, 440, 270, MANAGER), g("ask", bubble(420, 30, 300, 110, MANAGER, ["…?"], 470, 56)),
     g("role", f'<path d="M{1300 - 122} {440 + 81} a122 135 0 0 1 244 0 z" fill="none" stroke="{SENIOR}" stroke-width="8" stroke-dasharray="18 14"/>', ai(1300, 272, 92),
       f'<circle cx="1300" cy="272" r="106" fill="none" stroke="{SENIOR}" stroke-width="8" stroke-dasharray="18 14"/>', bubble(860, 30, 300, 110, SENIOR, ["Hm."], 1120, 50)),
     g("character", tag(480, 480, 640, "A character, not a prediction", INK, 40)))

# What it does not do.
three("limits", [("state", "eye-off", CORAL, ["No state", "for a team member"]), ("no", "hand", CORAL, ["No pressure", "on a “no”"]),
                 ("pay", "briefcase-business", CORAL, ["No decisions", "on pay, reviews, dismissal"])],
      *[f'<circle cx="{280 + n * 520}" cy="190" r="127" fill="none" stroke="{LINE}" stroke-width="6"/>' for n in range(3)])
save("nothing", person(480, 390, 250, MANAGER), person(1120, 390, 250, SENIOR),
     g("changes", tag(560, 500, 480, "Nothing changes", INK, 42)), g("fine", dot("check", 800, 300, 84, GREEN)),
     g("understands", i("lightbulb", 420, 0, 110, MANAGER), lines(550, 72, ["understands more"], 40, MANAGER, 700)))


# The next morning.
def table(on_table=True):
    flat = f'<path d="M700 440 H880 L920 530 H680 Z" fill="#ffffff" stroke="{INK}" stroke-width="5"/>' + "".join(
        f'<path d="M{712 - n * 4} {458 + n * 17} H{860 + n * 5}" stroke="{LINE if n % 2 else CORAL}" stroke-width="6"/>' for n in range(4))
    return i("sun", 740, 20, 120, "#e0a030") + person(400, 400, 280, MANAGER) + person(1200, 400, 280, SENIOR) + r(140, 410, 1320, 170, WOOD, WOOD, 0, 16) + (flat if on_table else "")


save("morning", table(False), g("list", table().replace(table(False), "")),
     g("question", bubble(10, 20, 720, 110, MANAGER, ["“Which mistakes worry you most?”"], 480, 38)))
save("silence", table())
save("talk", table(),
     g("picks", f'<rect x="660" y="425" width="280" height="120" fill="{WOOD}"/>', mistakes(930, 250, 170, 220, 7)),
     g("talk", bubble(1290, 20, 290, 120, SENIOR, ["“Well …”"], 1330, 48)))
