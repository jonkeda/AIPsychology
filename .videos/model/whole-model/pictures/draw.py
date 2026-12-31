"""Draws the video's pictures: python3 pictures/draw.py, from the video's folder."""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from drawing import *  # noqa: E402,F403

into(Path(__file__).parent)
PINK = "#fbe1da"


def dot(icon, cx, cy, rad, c):
    """An icon in a filled circle."""
    return f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="{c}"/>' + i(icon, cx - rad * .55, cy - rad * .55, rad * 1.1, "#ffffff")


def ai(cx, cy, rad):
    return f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="{BLUE}"/>' + t(cx, cy + rad * .32, "AI", rad * .9, "#ffffff", 700)


def lines(x, y, ss, size=36, c=INK, w=600, a="start"):
    return "".join(t(x, y + n * size * 1.3, s, size, c, w, a) for n, s in enumerate(ss))


def doc(x, y, w=110, h=130):
    return f'<use href="#kit-doc" x="{x}" y="{y}" width="{w}" height="{h}"/>'


# The start.
faces = [("smile", BLUE), ("circle-help", MUTED), ("frown", CORAL), ("heart", CORAL), ("shield", BLUE), ("eye", MUTED)]
save("title", g("ai", ai(800, 200, 104)),
     g("people", *[person(x, 340, 130) + i(n, x - 30, 120, 60, c) for x, (n, c) in zip((130, 340, 550, 1050, 1260, 1470), faces)]),
     g("guesses", tag(390, 480, 820, "Well-grounded guesses, not a tested theory", INK)))
save("programmer", person(170, 390, 210),
     g("work", t(400, 50, "At work", 44, BLUE, 700), screen(290, 90, 400, 260), tag(385, 375, 210, "with AI")),
     g("line", p("M800 40 V430", LINE, 4)),
     g("sunday", t(1300, 50, "On Sunday", 44, CORAL, 700), easel(1150, 100, 300, 210), person(990, 390, 210)),
     g("without", tag(1170, 430, 260, "without AI", CORAL)),
     g("activity", tag(500, 505, 600, "One activity at a time", INK, 42)))

# Two questions.
xs, hs = (190, 450, 710, 970), (90, 190, 290, 190)
bars = [r(x, 550 - h, 240, h, PINK if n == 3 else PANEL, CORAL if n == 3 else BLUE, 5, 8) for n, (x, h) in enumerate(zip(xs, hs))]
save("trust", g("question", bubble(20, 10, 560, 100, BLUE, ["Can I trust AI?"], 120, 46)),
     g("small", bars[0], t(310, 515, "start small", 32, INK, 600)),
     g("look", i("search-check", 250, 330, 120, BLUE), t(310, 300, "look at everything", 30, BLUE, 600)),
     g("up", bars[1], bars[2], t(570, 515, "let go a bit", 32, INK, 600), t(830, 515, "let go more", 32, INK, 600), person(830, 215, 130)),
     g("back", bars[3], t(1090, 440, "a step back", 32, CORAL, 700), t(1090, 484, "after a mistake", 30, CORAL)))
save("reason",
     g("reason", tag(40, 10, 440, "A good reason", INK, 40)),
     g("record", dot("clipboard-check", 130, 210, 80, BLUE), lines(240, 224, ["a good record"], 40)),
     g("tests", dot("list-checks", 130, 420, 80, BLUE), lines(240, 408, ["tests that", "catch mistakes"], 40)),
     p("M860 520 H1560", INK, 6),
     g("stake", "".join(r(920 + n * 90, 520 - h, 74, h, CORAL, CORAL, 0, 6) for n, h in enumerate((120, 230, 340))), t(1045, 566, "what is at stake", 32, CORAL, 700)),
     g("better", "".join(r(1260 + n * 90, 520 - h, 74, h, BLUE, BLUE, 0, 6) for n, h in enumerate((120, 230, 340))), t(1385, 566, "the reason", 32, BLUE, 700)))
save("meaning", g("question", bubble(20, 10, 860, 100, CORAL, ["What does AI mean for me?"], 330, 46)),
     person(330, 480, 230),
     g("trust", dot("shield-check", 620, 330, 80, BLUE), lines(560, 470, ["trusts AI", "completely"], 38)),
     g("paint", easel(1000, 150, 380, 260), t(1190, 566, "and still paints without it", 38, CORAL, 700)))

# What lies behind it.
four = [("identity", "fingerprint", CORAL, "Identity stakes"), ("delegation", "hand-helping", BLUE, "Delegation level"),
        ("burden", "search-check", BLUE, "Verification burden"), ("barriers", "construction", CORAL, "Barriers")]
save("four", g("four", *[dot(n, 200 + k * 400, 220, 110, c) + t(200 + k * 400, 400, s, 38, INK, 700) for k, (_, n, c, s) in enumerate(four)]))
save("stakes", g("name", tag(20, 10, 380, "Identity stakes", INK, 40)),
     *[g(id_, dot(n, 80, 190 + k * 145, 56, CORAL), lines(165, 203 + k * 145, [s], 36))
       for k, (id_, n, s) in enumerate([("years", "hourglass", "it took years to learn"), ("respect", "award", "others respect them for it"), ("love", "heart", "they love doing it")])],
     p("M1130 90 V500 M990 500 H1270", INK, 10) + p("M790 250 L1470 90", INK, 10) + f'<circle cx="1130" cy="170" r="18" fill="{INK}"/>',
     g("painting", easel(690, 280, 200, 130), t(960, 440, "high", 40, CORAL, 700)),
     g("code", screen(1370, 116, 200, 140), t(1470, 310, "low", 40, BLUE, 700)),
     g("other", i("arrow-left-right", 1330, 385, 80, MUTED), lines(1300, 500, ["or the other way", "round"], 32, MUTED)))
steps = ["Information", "Execution", "Creation", "Partnership", "Objective"]
sx, sh = [30 + n * 312 for n in range(5)], [90, 150, 210, 270, 330]
save("delegation", g("name", tag(20, 10, 400, "Delegation level", INK, 40)),
     *[r(x, 570 - h, 296, h, PANEL, BLUE, 5, 8) + t(x + 148, 545, s, 34, INK, 700) for x, h, s in zip(sx, sh, steps)],
     *[g(id_, r(sx[k], 570 - sh[k], 296, sh[k], BLUE, BLUE, 5, 8) + t(sx[k] + 148, 545, steps[k], 34, "#ffffff", 700)
         + lines(sx[k] + 148, 570 - sh[k] - 22 - 40 * (len(q) - 1), q, 31, BLUE, 700, "middle"))
       for id_, k, q in [("info", 0, ["“Look this up.”"]), ("draft", 2, ["“Make a draft.”"]), ("done", 4, ["“Get this done,", "and report back.”"])]],
     g("unseen", i("eye-off", 1130, 20, 84, CORAL), lines(900, 50, ["did not see", "it being made"], 32, CORAL, 700)))
pile = [(560, 440), (680, 440), (800, 440), (620, 350), (740, 350), (560, 260), (680, 260), (800, 260), (620, 170), (740, 170)]
save("burden", g("name", tag(20, 10, 480, "Verification burden", INK, 40)),
     person(200, 490, 230), g("check", i("search-check", 320, 330, 110, BLUE), *[doc(*q) for q in pile[:3]]),
     g("more", *[doc(*q) for q in pile[3:]]),
     g("approved", *[doc(1080 + n * 60, 240 + n * 16) for n in range(3)], f'<circle cx="1330" cy="380" r="44" fill="{GREEN}"/>', i("check", 1302, 352, 56, "#ffffff"),
       lines(1400, 300, ["approved"], 38), i("circle-help", 1420, 330, 90, CORAL)),
     g("tired", i("battery-low", 1070, 460, 100, CORAL), lines(1190, 524, ["wears people down"], 38, CORAL, 700)))
tiles = [("access", "lock", "no access"), ("money", "coins", "no money"), ("time", "clock", "no time"),
         ("rules", "gavel", "rules"), ("disapproval", "thumbs-down", "disapproval"), ("quality", "circle-x", "not good enough")]
save("barriers", g("name", tag(20, 10, 260, "Barriers", INK, 40)),
     *[g(id_, r(20 + (k % 3) * 290, 110 + (k // 3) * 225, 270, 200, PINK, CORAL, 4, 14), i(n, 110 + (k % 3) * 290, 130 + (k // 3) * 225, 90, CORAL),
         t(155 + (k % 3) * 290, 280 + (k // 3) * 225, s, 30 if len(s) < 14 else 28, INK, 700)) for k, (id_, n, s) in enumerate(tiles)],
     g("blocked", person(1080, 400, 200), t(1080, 510, "blocked", 34, CORAL, 700)),
     g("notinterested", person(1400, 400, 200), t(1400, 510, "not interested", 34, MUTED, 700)),
     g("ask", i("message-circle-question", 1190, 30, 100, BLUE), t(1240, 175, "so ask", 38, BLUE, 700)))

# The eight states.
states("states", mark="".join(g(id_, i("check", 1225, y - 32, 40, GREEN), t(1275, y, s, 32, INK, 600, "start"))
                              for id_, y, s in [("one", 50, "one activity"), ("patterns", 105, "patterns, not boxes"), ("ladder", 160, "not a ladder")]))


def state(file, name, c, quote, rows):
    """A person says it, then the name, then what is going on."""
    save(file, person(190, 540, 220), g("quote", bubble(20, 20, 700, 90 + 56 * (len(quote) - 1) + 30, c, quote, 200, 42 if max(map(len, quote)) < 32 else 38)),
         g("name", r(800, 30, 780, 96, INK, INK, 0, 20), t(1190, 97, name, 54, "#ffffff", 700)),
         *[g(id_, dot(n, 880, 240 + k * 190, 74, cc), lines(990, 254 + k * 190 - 24 * (len(ss) - 1), ss, 40)) for k, (id_, n, cc, ss) in enumerate(rows)])


state("s1-not-using", "Not Using", MUTED.replace("var(--slide-muted)", "#596080"), ["“I haven't really tried it.”"],
      [("other", "list-todo", BLUE, ["other priorities"]), ("barrier", "construction", CORAL, ["or a barrier in the way"])])
state("s2-open", "Open Evaluation", BLUE, ["“Let me see what it can do.”"],
      [("test", "flask-conical", BLUE, ["they test AI"]), ("either", "thumbs-up", BLUE, ["either answer is fine"])])
state("s3-guarded", "Guarded Evaluation", BLUE, ["“It looks impressive until", "you check the details.”"],
      [("protect", "shield", CORAL, ["they protect something,", "such as their skill"]), ("right", "check", BLUE, ["their criticism is", "often correct"])])
state("s4-refusal", "Values Refusal", CORAL, ["“I know what it can do.", "That isn't the point.”"],
      [("no", "hand", CORAL, ["no, on principle"]), ("better", "circle-plus", BLUE, ["a better tool", "changes nothing"])])
state("s5-shock", "Identity Shock", CORAL, ["“I spent fifteen years", "learning to do that.”"],
      [("close", "trophy", CORAL, ["AI comes close to what", "they are proud of"]), ("pain", "heart", CORAL, ["painful, and", "not a weakness"])])
state("s6-scope", "Scope Boundary", BLUE, ["“Fine for the first draft. Not", "for the parts that matter.”"],
      [("line", "pen-tool", BLUE, ["a line: AI here,", "and not there"]), ("last", "infinity", BLUE, ["it can last a lifetime"])])
state("s7-calibrated", "Calibrated Use", BLUE, ["“It's good for this and useless for", "that, and I know which is which.”"],
      [("car", "car", BLUE, ["like driving a car"]), ("watch", "eye", BLUE, ["at ease, and still", "watching the road"])])
state("s8-overuse", "Overuse", "#1c2340", ["“I just run everything", "through it now.”"],
      [("lot", "layers", BLUE, ["a lot of AI is", "not the problem"]), ("why", "circle-help", CORAL, ["“Why can I trust this?”", "No answer any more"])])
states("moves", {"open": BLUE, "calibrated": BLUE, "shock": CORAL, "scope": BLUE, "overuse": INK},
       mark=g("good", *[f'<circle cx="{S[k][0] + W - 8}" cy="{S[k][1]}" r="30" fill="{GREEN}"/>' + i("heart", S[k][0] + W - 26, S[k][1] - 18, 36, "#ffffff")
                        for k in ("notusing", "refusal", "scope", "calibrated")], t(1590, 81, "can be just as good", 34, GREEN, 700, "end"),
              f'<circle cx="1235" cy="70" r="30" fill="{GREEN}"/>', i("heart", 1217, 52, 36, "#ffffff")))

# When it gets too much.
save("overload", person(520, 520, 260),
     g("work", *[screen(x, y, 200, 140) for x, y in ((20, 60), (20, 260), (260, 10), (590, 10), (740, 190), (740, 390), (20, 440))]),
     g("name", r(1010, 30, 570, 96, INK, INK, 0, 20), t(1295, 97, "Overload", 54, "#ffffff", 700)),
     g("warning", dot("triangle-alert", 1080, 240, 74, CORAL), lines(1180, 254, ["a warning sign"], 40)),
     g("rest", dot("coffee", 1080, 430, 74, BLUE), lines(1180, 420, ["rest, and", "a smaller load"], 40)))
save("burnout", person(300, 520, 270), g("battery", i("battery-low", 480, 210, 200, CORAL)),
     g("name", r(800, 30, 780, 96, CORAL, CORAL, 0, 20), t(1190, 97, "Burnout", 54, "#ffffff", 700)),
     g("doctor", dot("stethoscope", 900, 330, 100, CORAL), lines(1040, 320, ["talk to a doctor, and", "not only to a manager"], 44)))
save("waysout",
     g("displacement", dot("briefcase-business", 400, 170, 120, CORAL), t(400, 355, "Displacement", 48, INK, 700), t(400, 410, "their paid work has no place left", 34, MUTED)),
     g("disengagement", dot("power-off", 1200, 170, 120, BLUE), t(1200, 355, "Disengagement", 48, INK, 700), t(1200, 410, "they stop using AI", 34, MUTED)),
     g("nofailure", tag(400, 490, 800, "No failure, and not always final", INK, 40)))

# A good place.
three("goodplace", [("sustainable", "repeat", BLUE, ["Sustainable", "a year, without harm"]),
                    ("chosen", "signpost", BLUE, ["Freely chosen", "they could do it differently"]),
                    ("worthwhile", "heart", CORAL, ["Worthwhile", "it gives them something"])],
      *[f'<circle cx="{280 + n * 520}" cy="190" r="127" fill="none" stroke="{LINE}" stroke-width="6"/>' for n in range(3)],
      g("most", tag(430, 490, 740, "Not simply the most AI", INK, 40)))
three("gains", [("relief", "feather", BLUE, ["Relief", "from dull work"]), ("reach", "telescope", BLUE, ["New things", "become possible"]),
                ("company", "messages-square", CORAL, ["Company", "in thinking"])])

# Using the model.
save("use", t(400, 50, "For people themselves", 44, BLUE, 700),
     g("activity", *[dot(n, 160 + k * 240, 190, 84, c) for k, (n, c) in enumerate([("code", BLUE), ("palette", CORAL), ("mail", BLUE)])],
       f'<circle cx="400" cy="190" r="102" fill="none" stroke="{INK}" stroke-width="8"/>', t(400, 350, "one activity", 38, INK, 700)),
     g("state", tag(130, 390, 540, "Which state is familiar?", INK, 38)),
     g("nothing", i("check", 130, 490, 56, GREEN), t(200, 533, "a good place? Nothing to change", 34, GREEN, 700, "start")),
     p("M800 40 V540", LINE, 4),
     g("notfor", t(1200, 50, "Not for decisions about", 44, CORAL, 700)),
     *[g(id_, dot(n, 1000, 170 + k * 160, 64, CORAL), lines(1100, 184 + k * 160, [s], 44)) for k, (id_, n, s) in
       enumerate([("job", "briefcase-business", "a job"), ("pay", "coins", "pay"), ("reputation", "star", "a reputation")])])


save("skills", g("basis", t(400, 50, "For people themselves", 44, BLUE, 700), t(1200, 50, "For managers", 44, CORAL, 700), p("M800 20 V440", LINE, 4)),
     *[g(id_, dot(n, x, y, 70, c), lines(x + 105, y + 14 - 24 * (len(ss) - 1), ss, 38)) for id_, n, x, y, c, ss in
       [("interview", "message-circle-question", 110, 170, BLUE, ["an interview: which", "states may fit?"]), ("step", "footprints", 110, 350, BLUE, ["a small next step"]),
        ("team", "users", 930, 170, CORAL, ["what makes AI work,", "or not, in a team?"]), ("talk", "messages-square", 930, 350, CORAL, ["prepare an open", "conversation"])]],
     g("never", i("eye-off", 850, 480, 60, CORAL), t(930, 522, "never: a team member's state", 38, CORAL, 700, "start")),
     g("ideas", tag(60, 478, 660, "First ideas, not finished tools", INK, 38)))


def pill(x, y, w, s, c, size=30, h=58, ink="#ffffff", line=None):
    return r(x, y, w, h, c, line or c, 4, h / 2) + t(x + w / 2, y + h / 2 + size * .35, s, size, ink, 600)


save("whole",
     g("activity", r(20, 0, 1560, 108, PANEL, BLUE, 4, 20), t(50, 65, "One activity", 34, BLUE, 700, "start"),
       pill(370, 24, 400, "Can I trust AI?", BLUE), pill(800, 24, 560, "What does AI mean for me?", CORAL)),
     g("behind", r(20, 128, 1560, 108, PANEL, BLUE, 4, 20), t(50, 193, "Behind it", 34, BLUE, 700, "start"),
       *[pill(x, 152, w, s, INK, 28) for x, w, s in ((370, 260, "Identity stakes"), (645, 270, "Delegation level"), (930, 320, "Verification burden"), (1265, 180, "Barriers"))]),
     g("states", r(20, 256, 1560, 186, PANEL, BLUE, 4, 20), t(50, 360, "Eight states", 34, BLUE, 700, "start"),
       *[pill(370 + (k % 4) * 298, 276 + (k // 4) * 76, 284, s, PANEL, 27, 62, INK, INK) for k, s in
         enumerate(["Not Using", "Open Evaluation", "Guarded Evaluation", "Values Refusal", "Identity Shock", "Scope Boundary", "Calibrated Use", "Overuse"])]),
     g("place", r(20, 462, 1560, 108, PANEL, GREEN, 4, 20), t(50, 527, "A good place?", 34, GREEN, 700, "start"),
       *[pill(370 + k * 330, 486, 310, s, GREEN) for k, s in enumerate(["Sustainable", "Freely chosen", "Worthwhile"])]))
names = [s for _, _, s in S.values()]
save("pages", g("pages", *[r(60 + (k % 4) * 380, 10 + (k // 4) * 285, 340, 260, PANEL, INK, 5, 10) + t(230 + (k % 4) * 380, 70 + (k // 4) * 285, s, 32, INK, 700)
                           + "".join(f'<rect x="{95 + (k % 4) * 380}" y="{110 + n * 36 + (k // 4) * 285}" width="{(270, 240, 255, 180)[n]}" height="12" rx="6" fill="{LINE}"/>' for n in range(4))
                           for k, s in enumerate(names)]),
     g("one", r(60 + 380, 10, 340, 260, "none", CORAL, 12, 10), i("book-open", 700, 180, 76, CORAL)), h=580)
