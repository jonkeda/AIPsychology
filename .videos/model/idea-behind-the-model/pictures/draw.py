"""Draws the video's pictures: python3 pictures/draw.py, from the video's folder."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from drawing import *  # noqa: E402,F403

into(Path(__file__).parent)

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
     g("on", stairs[4], person(1350, 105, 120)))

# The second question.
save("meaning",
     g("question", bubble(20, 10, 860, 100, CORAL, ["What does AI mean for me?"], 330, 46)),
     g("painting", easel(610, 190, 330, 220), person(430, 470, 230), i("heart", 340, 140, 0, CORAL)),
     g("fun", i("smile", 1050, 200, 110, CORAL), t(1190, 270, "the painting itself", 38, INK, 600, "start"), t(1190, 318, "is the fun", 38, INK, 600, "start")),
     g("better", f'<circle cx="1105" cy="445" r="55" fill="{BLUE}"/>', t(1105, 461, "AI", 46, "#ffffff", 700),
       t(1190, 434, "a better AI", 38, INK, 600, "start"), t(1190, 482, "does not change that", 38, INK, 600, "start")))

# Identity stakes: a balance.
save("stakes",
     p("M800 90 V500 M650 500 H950", INK, 10), f'<path d="M330 270 L1270 90" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
     f'<circle cx="800" cy="180" r="18" fill="{INK}"/>',
     g("painting", easel(230, 300, 200, 130), t(520, 380, "part of who", 36, CORAL, 700, "start"), t(520, 424, "this person is", 36, CORAL, 700, "start")),
     g("code", screen(1170, 120, 200, 140), t(1270, 312, "just needs", 36, BLUE, 700), t(1270, 356, "to work", 36, BLUE, 700)),
     g("name", tag(40, 20, 380, "Identity stakes", INK, 40)))

# Delegation level: from a summary to a whole job.
blocks = "".join(r(690 + n * 100, 400 - n * 50, 84, 60 + n * 50, BLUE, BLUE, 0, 8).replace("/>", f' fill-opacity="{.3 + n * .17:.2f}"/>') for n in range(5))
save("delegation",
     g("name", tag(40, 20, 400, "Delegation level", INK, 40)),
     person(300, 420, 230), t(300, 548, "the person", 32, MUTED, 600),
     f'<circle cx="1420" cy="350" r="100" fill="{BLUE}"/>', t(1420, 380, "AI", 86, "#ffffff", 700),
     g("over", p("M450 505 H1240 M1210 480 L1242 505 L1210 530", INK, 8), t(850, 558, "hand over", 34, INK, 600)),
     g("summary", r(690, 400, 84, 60, BLUE, BLUE, 0, 8), t(672, 442, "a summary", 32, INK, 600, "end")),
     g("whole", blocks, t(1130, 170, "a whole job", 34, INK, 700)),
     g("unseen", i("eye-off", 265, 110, 80, CORAL), t(380, 145, "did not see", 32, CORAL, 700, "start"), t(380, 185, "it being made", 32, CORAL, 700, "start")))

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
     g("barriers", tag(860, 20, 260, "Barriers", INK, 40)))

# The states.


states("states", mark=g("work", i("code", 948, 372, 54, BLUE), f'<circle cx="975" cy="399" r="44" fill="none" stroke="{BLUE}" stroke-width="6"/>')
       + g("painting", i("palette", 23, 192, 54, CORAL), f'<circle cx="50" cy="219" r="44" fill="none" stroke="{CORAL}" stroke-width="6"/>'))
states("examples", {"shock": CORAL, "calibrated": BLUE, "overuse": INK})
states("toomuch", {"overuse": INK}, burnout=True,
       mark=g("doctor", i("stethoscope", 1430, 290, 96, CORAL), t(1478, 276, "a doctor", 34, CORAL, 700)))


# The end: the eight states, some marked as a good place. The model says any state can be one.
GOOD = GREEN
states("end", mark=g("good", *[f'<circle cx="{S[k][0] + W - 8}" cy="{S[k][1]}" r="30" fill="{GOOD}"/>' + i("heart", S[k][0] + W - 26, S[k][1] - 18, 36, "#ffffff")
                                     for k in ("notusing", "refusal", "scope", "calibrated")],
                         f'<circle cx="1080" cy="70" r="30" fill="{GOOD}"/>', i("heart", 1062, 52, 36, "#ffffff"), t(1125, 81, "can be a good place", 34, GOOD, 700, "start")))




three("goodplace", [("sustainable", "repeat", BLUE, ["Sustainable", "they can keep it up"]),
                       ("chosen", "signpost", BLUE, ["Freely chosen", "it was their own choice"]),
                       ("worthwhile", "heart", CORAL, ["Worthwhile", "it gives them something"])],
      g("more", tag(480, 490, 640, "More AI is not always better", INK)))
three("uses", [("self", "user", BLUE, ["For people themselves", "one activity, one state"]),
                  ("helpers", "users", BLUE, ["Coaches, managers", "ask, and offer help"]),
                  ("courses", "graduation-cap", CORAL, ["Courses, AI help", "built on the model"])])

# The two questions, side by side.
save("questions",
     g("trust", bubble(40, 10, 640, 130, BLUE, ["Can I trust AI?"], 330, 52), screen(230, 220, 250, 180), person(560, 420, 150)),
     g("mean", bubble(840, 10, 740, 130, CORAL, ["What does AI mean for me?"], 1210, 52), easel(1080, 230, 230, 150), person(1420, 420, 150)))
