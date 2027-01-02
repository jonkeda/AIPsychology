"""Draws the video's pictures: python3 pictures/draw.py, from the video's folder."""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from drawing import *  # noqa: E402,F403

into(Path(__file__).parent)
WOOD = "#d9b48f"
# The teacher is coral in every picture, and so is what the teacher makes. What AI makes is blue.
TEACHER = CORAL


def dot(icon, cx, cy, rad, c):
    """An icon in a filled circle."""
    return f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="{c}"/>' + i(icon, cx - rad * .55, cy - rad * .55, rad * 1.1, "#ffffff")


def ai(cx, cy, rad):
    return f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="{INK}"/>' + t(cx, cy + rad * .32, "AI", rad * .9, "#ffffff", 700)


def lines(x, y, ss, size=36, c=INK, w=600, a="start"):
    return "".join(t(x, y + n * size * 1.3, s, size, c, w, a) for n, s in enumerate(ss))


def struck(x, y, s, size, w):
    return t(x, y, s, size, MUTED, 600) + p(f"M{x - w / 2 - 8} {y - size * .32} H{x + w / 2 + 8}", CORAL, 5)


def printed(x, y, w=170, h=220):
    """A lesson AI made: straight blue lines."""
    return r(x, y, w, h, PANEL, INK, 5, 8) + "".join(
        f'<rect x="{x + w * .14}" y="{y + h * (.16 + n * .16)}" width="{w * (.5, .72, .62, .72, .4)[n]}" height="{h * .05}" rx="{h * .025}" fill="{BLUE}"/>' for n in range(5))


def written(x, y, w=170, h=220):
    """The lesson in the teacher's own handwriting: waves, and a heart."""
    out = r(x, y, w, h, PANEL, CORAL, 7, 8)
    for n in range(4):
        waves = int((6, 5, 6, 3)[n])
        out += p(f"M{x + w * .14} {y + h * (.2 + n * .17)}" + f" q{w * .03} {-h * .06} {w * .06} 0 t{w * .06} 0" * waves, CORAL, 5)
    return out + i("heart", x + w * .6, y + h * .68, w * .28, CORAL)


def empty(x, y, w=170, h=220):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="none" stroke="{LINE}" stroke-width="5" stroke-dasharray="14 12"/>'


# What it is.
save("title", ai(220, 220, 120), g("coaches", p("M370 220 H520", MUTED, 6, 'stroke-dasharray="2 18"'), person(700, 340, 260, TEACHER)),
     g("where", dot("briefcase-business", 1080, 220, 90, BLUE), t(1080, 370, "at work", 40, INK, 700), dot("palette", 1380, 220, 90, CORAL), t(1380, 370, "in a hobby", 40, INK, 700)),
     g("guesses", tag(390, 490, 820, "Well-grounded guesses, not a tested theory", INK)))

# It listens first.
save("still-for", person(230, 490, 250, TEACHER), g("lessons", *[printed(880 + n * 200, 150) for n in range(3)], *[dot("check", 1040 + n * 200, 165, 34, GREEN) for n in range(3)]),
     g("question", bubble(40, 20, 680, 120, TEACHER, ["“What am I still for?”"], 240, 50)),
     g("tips", struck(1165, 480, "“how to use AI better”", 44, 470)))
save("story", ai(160, 420, 100), person(1420, 440, 250, TEACHER),
     g("asks", bubble(40, 110, 600, 120, INK, ["“Which part do you love?”"], 170, 42)),
     g("answers", bubble(980, 50, 580, 120, TEACHER, ["“Finding the story.”"], 1420, 46)),
     g("story", dot("book-open", 790, 330, 120, CORAL)),
     g("when", tag(570, 490, 440, "before the summer", INK, 40)))
save("two-questions", g("trust", bubble(40, 20, 620, 120, BLUE, ["Can I trust AI?"], 200, 50)), g("notit", dot("check", 350, 290, 70, GREEN), t(350, 420, "it works", 46, GREEN, 700)),
     p("M800 20 V540", LINE, 4),
     g("meaning", bubble(880, 20, 690, 120, CORAL, ["What does AI mean for me?"], 1060, 48)),
     g("harder", printed(900, 300, 120, 155), printed(1040, 260, 150, 195), printed(1210, 210, 190, 245), t(1150, 520, "better lessons are no answer", 40, CORAL, 700), i("circle-help", 1440, 260, 120, CORAL)))

# One small step.
save("is-that-right", ai(190, 420, 100), person(720, 440, 250, TEACHER),
     g("heard", bubble(60, 120, 440, 110, INK, ["“Is that right?”"], 200, 44), i("check", 800, 120, 110, GREEN)),
     p("M960 30 V540", LINE, 4),
     g("step", dot("footprints", 1280, 180, 120, GREEN), t(1280, 370, "one small step", 46, GREEN, 700)),
     g("plan", struck(1280, 490, "a plan", 46, 130)))
xs = [150 + n * 265 for n in range(5)]
save("step", *[empty(x, 130, 210, 270) for x in xs],
     g("own", written(xs[4], 130, 210, 270), t(xs[4] + 105, 90, "without AI", 40, CORAL, 700)),
     g("others", *[printed(x, 130, 210, 270) for x in xs[:4]], t((xs[0] + xs[3] + 210) / 2, 90, "with help from AI", 40, BLUE, 700)),
     g("evenings", i("moon", 560, 440, 90, INK), t(670, 502, "the free evenings stay", 42, INK, 700, "start")))
save("watch", written(130, 130, 260, 335), g("watch", dot("eye", 620, 300, 100, INK), p("M420 300 H500", MUTED, 6, 'stroke-dasharray="2 18"')),
     g("forward", p("M740 260 L860 170", MUTED, 6), dot("smile", 960, 140, 84, GREEN), lines(1080, 128, ["looks forward", "to that lesson"], 42)),
     g("stop", p("M740 340 L860 430", MUTED, 6), dot("rotate-ccw", 960, 440, 84, CORAL), lines(1080, 455, ["stop, and look again"], 42)))

# What it does not do.
save("as-it-is", person(800, 400, 250, TEACHER),
     g("more", i("arrow-up", 230, 90, 150, MUTED), struck(305, 320, "more AI", 48, 180)),
     g("less", i("arrow-down", 1220, 90, 150, MUTED), struck(1295, 320, "less AI", 48, 170)),
     g("leave", tag(530, 500, 540, "“Leave it as it is.”", GREEN, 44)))
save("only-you", g("self", f'<circle cx="400" cy="260" r="235" fill="none" stroke="{GREEN}" stroke-width="10"/>'), ai(290, 250, 76), person(480, 330, 220, TEACHER),
     *[person(x, 330, 190, "#a9b0cc") for x in (960, 1210, 1460)],
     g("colleague", i("wrench", 880, 30, 90, MUTED), struck(1125, 90, "change them", 40, 220)),
     g("label", i("tag", 880, 430, 90, MUTED), struck(1110, 490, "label them", 40, 200)))
save("doctor", person(260, 440, 260, TEACHER), g("weeks", i("calendar-days", 470, 130, 170, MUTED), t(555, 370, "for weeks", 44, INK, 700)),
     g("doctor", p("M710 270 H860 M832 246 L860 270 L832 294", INK, 7), dot("stethoscope", 1040, 260, 120, CORAL), lines(1200, 250, ["talk to a doctor", "or a psychologist"], 42)))

# Friday.
save("desk", i("calendar-check", 60, 10, 90, MUTED), t(170, 72, "Friday", 44, MUTED, 700, "start"), r(100, 400, 1400, 150, WOOD, WOOD, 0, 16),
     g("four", *[printed(190 + n * 215, 180, 190, 245) for n in range(4)]), g("fifth", written(1150, 130, 230, 300)))


def pupil(x, y):
    """A pupil from behind."""
    return f'<circle cx="{x}" cy="{y}" r="42" fill="{INK}"/><path d="M{x - 78} {y + 130} a78 84 0 0 1 156 0 z" fill="{INK}"/>'


pupils = [170 + n * 252 for n in range(6)]
save("class", r(560, 10, 980, 300, "#2f6660", "#8a5a3c", 10, 6), person(345, 255, 215, TEACHER), written(440, 130, 108, 142),
     g("question", t(1050, 95, "What am I still for?", 52, "#ffffff", 600)),
     g("story", i("book-open", 960, 125, 160, "#fbe3c0")),
     *[pupil(x, 450) for x in pupils],
     g("chatter", *[i("message-circle-more", x + 42, 326, 60, BLUE) for x in pupils]))
