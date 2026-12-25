"""ep008 cast: front-facing, full-body people in the thumbnail style (face08), at every age the story needs.
Owner's rules (18 Dec 2026): hands rest at the sides unless the scene needs a gesture; objects sit properly in the
hands; a baby is held naturally (arms, carrier on the chest); nothing floats; faces must read their age.
Local units: feet centre at (0, 0), up is negative; an adult man is ~1150 units tall. Scale with s."""
import math, random
import cairo
from face08 import INK, hx, mix, fs, stroke

TAU = 2 * math.pi


# ----------------------------------------------------------------------------------------------- head
def face_shape(c, w=100, top=132, chin=134, sag=0.0, round_=0.0):
    c.new_path()
    c.move_to(0, -top)
    c.curve_to(w * 0.62, -top, w, -top * 0.7, w, -30)
    c.curve_to(w + 3 * sag, 20 + 10 * round_, w * 0.92 + 8 * sag, 60 + 6 * sag, w * 0.7 + 8 * sag + 10 * round_,
               chin * 0.7 + 6 * sag)
    c.curve_to(w * 0.48 + 8 * round_, chin * 0.93 + 4 * sag, w * 0.22, chin, 0, chin)
    c.curve_to(-w * 0.22, chin, -w * 0.48 - 8 * round_, chin * 0.93 + 4 * sag, -w * 0.7 - 8 * sag - 10 * round_,
               chin * 0.7 + 6 * sag)
    c.curve_to(-w * 0.92 - 8 * sag, 60 + 6 * sag, -w - 3 * sag, 20 + 10 * round_, -w, -30)
    c.curve_to(-w, -top * 0.7, -w * 0.62, -top, 0, -top)
    c.close_path()


def ear(c, side, skin, big=1.0, w=100):
    c.save(); c.translate(side * (w - 2), 6); c.scale(side * big, big)
    c.new_path(); c.move_to(0, -26)
    c.curve_to(26, -40, 34, -2, 22, 18); c.curve_to(14, 30, 4, 34, 0, 30); c.close_path()
    fs(c, skin, 6)
    c.new_path(); c.move_to(6, -18); c.curve_to(20, -24, 22, 0, 12, 14); stroke(c, 3.5, INK, 0.55)
    c.restore()


def eye(c, x, look, h=12.0, droop=0.0, lashes=False, iris="6B4A2E", folds=0, big=1.0):
    w = 23 * big; h = h * big
    c.save(); c.translate(x, 0)
    c.new_path()
    c.move_to(-w, 2); c.curve_to(-w * 0.5, -h - 4, w * 0.5, -h - 4 + droop, w, 2 + droop * 0.5)
    c.curve_to(w * 0.5, h + 2, -w * 0.5, h + 2, -w, 2); c.close_path()
    c.set_source_rgb(1, 1, 1); c.fill_preserve()
    c.save(); c.clip_preserve()
    ix, iy = look[0] * 7 * big, look[1] * 3 * big
    c.new_path(); c.arc(ix, iy, 10.5 * big, 0, TAU); c.set_source_rgb(*hx(iris)); c.fill()
    c.new_path(); c.arc(ix, iy, 5.2 * big, 0, TAU); c.set_source_rgb(*INK); c.fill()
    c.new_path(); c.arc(ix + 3 * big, iy - 3 * big, 2.4 * big, 0, TAU); c.set_source_rgb(1, 1, 1); c.fill()
    c.restore()
    c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    c.new_path(); c.move_to(-w - 2, 1); c.curve_to(-w * 0.5, -h - 5, w * 0.5, -h - 5 + droop, w + 2, 2 + droop * 0.5)
    stroke(c, 6)
    if lashes:
        for k in range(3):
            a = -0.3 - 0.35 * k
            px = w * (0.95 - 0.35 * k); py = -h * (0.2 + 0.35 * k) + droop * 0.3
            c.new_path(); c.move_to(px, py); c.line_to(px + 9 * math.cos(a) + 4, py - 9); stroke(c, 3.5)
    if folds >= 1:
        c.new_path(); c.move_to(-w + 2, -h - 4); c.curve_to(-6, -h - 12, 8, -h - 10 + droop, w, -h + droop)
        stroke(c, 3, INK, 0.55)
        c.new_path(); c.move_to(-w + 4, h + 6); c.curve_to(-8, h + 14, 10, h + 14, w - 2, h + 6)
        stroke(c, 3, INK, 0.3 + 0.2 * folds)
    if folds >= 2:
        c.new_path(); c.move_to(-w + 6, h + 16); c.curve_to(-6, h + 24, 10, h + 24, w - 6, h + 16)
        stroke(c, 2.5, INK, 0.35)
    c.restore()


def brow(c, x, side, col, mood, thick=9, bushy=False, y=-36):
    lift = {"grin": -4, "smile": -3, "flat": 0, "sad": 0, "talk": -2, "worried": 0, "oh": -8}.get(mood, 0)
    inner = {"grin": 0, "smile": 0, "flat": 2, "sad": -8, "talk": 0, "worried": -10, "oh": -4}.get(mood, 0)
    c.save(); c.translate(x, y + lift)
    xi, xo = -side * 22, side * 24
    for lw, col_ in ((thick + 5, INK), (thick, col)):
        c.new_path(); c.move_to(xi, inner)
        c.curve_to(xi * 0.3, -8 + inner * 0.5, xo * 0.6, -10, xo, 3 if bushy else 0)
        c.set_line_cap(1); stroke(c, lw, col_)
    if bushy:
        for k in range(4):
            c.new_path(); c.move_to(xo * (0.2 + 0.2 * k), -6); c.line_to(xo * (0.25 + 0.2 * k), -14)
            stroke(c, 3, col)
    c.restore()


def nose(c, big=1.0, small=False):
    c.save(); c.scale(big, big)
    if not small:
        c.new_path(); c.move_to(6, -6); c.curve_to(10, 12, 16, 24, 14, 32); stroke(c, 4, INK, 0.7)
    c.new_path(); c.move_to(-12, 32); c.curve_to(-6, 39, 6, 39, 12, 32); stroke(c, 5)
    if not small:
        for side in (-1, 1):
            c.new_path(); c.arc(side * 8, 33, 3, 0, TAU); c.set_source_rgba(*INK, 0.6); c.fill()
    c.restore()


def mouth(c, mood, lips=None, y=72, t=0.0, talk=False):
    c.save(); c.translate(0, y)
    if talk:
        mood = "talk"
    if mood == "grin":
        def p():
            c.new_path(); c.move_to(-34, -6); c.curve_to(-18, 30, 18, 30, 34, -6); c.curve_to(10, 2, -10, 2, -34, -6)
            c.close_path()
        p(); fs(c, hx("7A2230"), 5)
        c.save(); p(); c.clip(); c.rectangle(-40, -10, 80, 14); c.set_source_rgb(1, 1, 1); c.fill(); c.restore()
        p(); stroke(c, 5)
    elif mood == "smile":
        c.new_path(); c.move_to(-28, -2); c.curve_to(-12, 14, 12, 14, 28, -2); stroke(c, 6)
    elif mood == "talk":
        o = 6 + 8 * abs(math.sin(t * 9))
        c.new_path(); c.move_to(-20, 0); c.curve_to(-10, -4, 10, -4, 20, 0)
        c.curve_to(12, o + 4, -12, o + 4, -20, 0); c.close_path(); fs(c, hx("7A2230"), 5)
    elif mood == "oh":
        c.new_path(); c.save(); c.scale(1, 1.3); c.arc(0, 4, 11, 0, TAU); c.restore(); fs(c, hx("7A2230"), 5)
    elif mood == "flat":
        c.new_path(); c.move_to(-26, 4); c.curve_to(-10, 0, 10, 0, 26, 4); stroke(c, 6)
    elif mood in ("sad", "worried"):
        c.new_path(); c.move_to(-28, 12); c.curve_to(-14, -4, 14, -4, 28, 12); stroke(c, 6)
    if lips and mood in ("flat", "sad", "worried", "smile"):
        c.new_path(); c.move_to(-14, 10 if mood != "smile" else 12); c.curve_to(-4, 16, 4, 16, 14, 10 if mood != "smile" else 12)
        stroke(c, 5, hx(lips), 0.9)
    c.restore()


def hair(c, style, col, back=False, t=0.0):
    """Hair drawn behind the face (back=True) or over it (back=False)."""
    c.save()
    if style == "pony":            # Maya: brown hair, side fringe, ponytail behind
        if back:
            c.new_path(); c.move_to(70, -60)
            c.curve_to(150, -40 + 4 * math.sin(t * 2), 150, 80, 116, 160)
            c.curve_to(110, 90, 96, 10, 60, -20); c.close_path(); fs(c, col, 6)
            c.new_path(); c.move_to(-104, -10); c.curve_to(-118, 40, -108, 90, -96, 110)
            c.line_to(-86, 40); c.close_path(); fs(c, col, 6)
        else:
            c.new_path(); c.move_to(-104, 20)
            c.curve_to(-120, -90, -60, -150, 8, -146); c.curve_to(80, -146, 118, -100, 104, 0)
            c.curve_to(94, -60, 74, -88, 40, -96); c.curve_to(10, -70, -40, -58, -80, -40)
            c.curve_to(-92, -20, -96, 0, -104, 20); c.close_path(); fs(c, col, 7)
            c.new_path(); c.move_to(-60, -118); c.curve_to(-20, -138, 30, -132, 70, -104); stroke(c, 4, INK, 0.3)
            c.new_path(); c.arc(96, -64, 10, 0, TAU); fs(c, hx("FF4F7A"), 4)   # hair tie peeking out
    elif style == "mom":           # short grey bob with soft waves
        if back:
            c.new_path(); c.move_to(-112, 40); c.curve_to(-140, -60, -80, -160, 0, -158)
            c.curve_to(80, -160, 140, -60, 112, 40); c.close_path(); fs(c, col, 6)
        else:
            c.new_path(); c.move_to(-106, 30)
            c.curve_to(-120, -100, -40, -160, 20, -150); c.curve_to(90, -140, 122, -80, 106, 30)
            c.curve_to(96, -40, 80, -76, 50, -88); c.curve_to(20, -70, -30, -76, -64, -92)
            c.curve_to(-90, -60, -98, -20, -106, 30); c.close_path(); fs(c, col, 7)
            for k in range(3):
                c.new_path(); c.arc(-40 + 40 * k, -122, 22, math.pi * 1.1, math.pi * 1.9); stroke(c, 3, INK, 0.3)
    elif style in ("young", "teen", "kid"):
        lift = {"young": 0, "teen": 6, "kid": 12}[style]
        c.new_path()
        c.move_to(-102, -20)
        c.curve_to(-118, -96, -70, -168 + lift, 2, -166 + lift)
        c.curve_to(66, -176 + lift, 120, -132, 104, -26)
        c.curve_to(96, -58, 86, -80, 70, -86)
        c.curve_to(40, -64, 0, -74, -30, -86)
        c.curve_to(-48, -80, -62, -96, -66, -92)
        c.curve_to(-80, -74, -92, -46, -102, -20)
        c.close_path(); fs(c, col, 7)
        c.new_path()
        for (a, b, c1, d1, c2, d2, e, f) in ((-60, -130, -20, -158, 30, -150, 70, -110),
                                             (-80, -100, -40, -140, 10, -140, 50, -96)):
            c.move_to(a, b + lift); c.curve_to(c1, d1 + lift, c2, d2 + lift, e, f)
        stroke(c, 4, INK, 0.35)
    elif style == "mid":
        c.new_path()
        c.move_to(-100, -30)
        c.curve_to(-112, -92, -70, -150, 0, -150); c.curve_to(64, -156, 112, -120, 100, -34)
        c.curve_to(92, -70, 74, -96, 50, -100); c.curve_to(26, -86, -6, -88, -28, -100)
        c.curve_to(-52, -108, -70, -92, -76, -76); c.curve_to(-86, -60, -94, -44, -100, -30)
        c.close_path(); fs(c, col, 7)
        for side in (-1, 1):
            c.new_path(); c.move_to(side * 98, -40); c.curve_to(side * 106, -70, side * 92, -96, side * 74, -106)
            stroke(c, 10, hx("D9D9D9"), 0.8)
    elif style == "thin":           # 40: still brown but thinning at the front
        c.new_path()
        c.move_to(-100, -30)
        c.curve_to(-112, -96, -70, -156, 0, -156); c.curve_to(64, -160, 112, -122, 100, -34)
        c.curve_to(92, -70, 80, -100, 56, -108); c.curve_to(30, -100, -10, -100, -34, -108)
        c.curve_to(-58, -110, -74, -96, -80, -80); c.curve_to(-88, -62, -94, -46, -100, -30)
        c.close_path(); fs(c, col, 7)
    elif style == "old":
        c.new_path(); c.move_to(-40, -128); c.curve_to(-20, -138, 20, -138, 30, -126); stroke(c, 7, (1, 1, 1), 0.55)
        for side in (-1, 1):
            c.new_path()
            c.move_to(side * 96, 20)
            c.curve_to(side * 130, 10, side * 132, -30, side * 118, -50)
            c.curve_to(side * 124, -76, side * 100, -96, side * 78, -94)
            c.curve_to(side * 96, -76, side * 98, -52, side * 94, -36)
            c.curve_to(side * 104, -20, side * 104, 0, side * 96, 20)
            c.close_path(); fs(c, col, 6)
    elif style == "baby":
        # a newborn with a lot of soft hair: a full cap of tufts over the top of the head
        c.new_path(); c.move_to(-98, -40)
        c.curve_to(-104, -110, -60, -146, 0, -146); c.curve_to(60, -146, 104, -110, 98, -40)
        c.curve_to(80, -70, 60, -84, 40, -80); c.curve_to(30, -96, 10, -100, 0, -86)
        c.curve_to(-14, -100, -36, -96, -44, -80); c.curve_to(-64, -84, -84, -70, -98, -40)
        c.close_path(); fs(c, col, 6)
        for x, a in ((-20, -1), (6, 0), (30, 1)):
            c.new_path(); c.move_to(x, -140); c.curve_to(x + 6 * a, -170, x + 20 + 6 * a, -168, x + 14 + 8 * a, -150)
            stroke(c, 6, col)
    c.restore()


def head(c, P, mood="flat", look=(0.0, 0.1), glow=None, t=0.0, talk=False):
    skin = hx(P["skin"])
    age = P["age"]
    w = P.get("face_w", 100)
    sag = 0.0 if age < 45 else (0.5 if age < 70 else 1.0)
    rnd = 1.0 if age < 12 else 0.0
    if P.get("hair_back"):
        hair(c, P["hair_style"], hx(P["hair"]), back=True, t=t)
    for side in (-1, 1):
        ear(c, side, skin, 1.0 + 0.12 * sag, w)
    face_shape(c, w=w, sag=sag, round_=rnd); fs(c, skin, 8)
    if glow is not None:
        c.save(); face_shape(c, w=w, sag=sag, round_=rnd); c.clip()
        g = cairo.RadialGradient(0, 40, 10, 0, 40, 220)
        g.add_color_stop_rgba(0, *glow, 0.4); g.add_color_stop_rgba(1, *glow, 0.08)
        c.set_source(g); c.paint(); c.restore()
        face_shape(c, w=w, sag=sag, round_=rnd); stroke(c, 8)
    # age marks
    if age < 30 or P.get("female"):
        for side in (-1, 1):
            c.new_path(); c.arc(side * 58, 46, 18, 0, TAU); c.set_source_rgba(*hx("FF8A7A"), 0.14 if age >= 12 else 0.24)
            c.fill()
    if age >= 38:
        k = 0.35 if age < 55 else (0.45 if age < 70 else 0.6)
        for side in (-1, 1):
            c.new_path(); c.move_to(side * 22, 34); c.curve_to(side * 40, 52, side * 44, 70, side * 42, 82)
            stroke(c, 3.5, INK, k)
        n = 1 if age < 50 else (2 if age < 70 else 3)
        for i in range(n):
            y = -62 - i * 12 + (8 if age >= 70 else 0)
            c.new_path(); c.move_to(-40 + i * 4, y); c.curve_to(-14, y - 6, 14, y - 6, 40 - i * 4, y)
            stroke(c, 3, INK, k * 0.8)
    if P.get("stubble"):
        c.save(); face_shape(c, w=w, sag=sag); c.clip()
        c.new_path(); c.move_to(-90, 60); c.curve_to(-60, 150, 60, 150, 90, 60); c.curve_to(50, 110, -50, 110, -90, 60)
        c.set_source_rgba(*hx("6E5A4A"), 0.16); c.fill()
        r = random.Random(5)
        for _ in range(80):
            a = r.uniform(0.15, math.pi - 0.15); rad = r.uniform(78, 112)
            c.new_path(); c.arc(rad * math.cos(a) * 0.85, 40 + rad * math.sin(a) * 0.75, 1.6, 0, TAU)
            c.set_source_rgba(*INK, 0.32); c.fill()
        c.restore()
    if age >= 70:
        for side in (-1, 1):
            for a in (-0.4, 0, 0.4):
                c.new_path(); c.move_to(side * 70, 2); c.line_to(side * (82 + 2 * abs(a)), 2 + a * 22)
                stroke(c, 2.5, INK, 0.45)
            c.new_path(); c.move_to(side * 56, 96); c.curve_to(side * 60, 108, side * 52, 120, side * 40, 124)
            stroke(c, 3, INK, 0.45)
        for (x, y, r) in ((-50, -96, 6), (40, -104, 4.5), (62, -70, 4)):
            c.new_path(); c.arc(x, y, r, 0, TAU); c.set_source_rgba(*hx("B98563"), 0.5); c.fill()
    # features
    big = 1.25 if age < 3 else (1.12 if age < 12 else 1.0)
    eh = 12 if age < 45 else (10 if age < 70 else 8.5)
    droop = 0 if age < 45 else (2 if age < 70 else 5)
    folds = 0 if age < 38 else (1 if age < 70 else 2)
    for side in (-1, 1):
        if mood == "sleep":
            c.new_path(); c.move_to(side * 41 - 22 * big, 2); c.curve_to(side * 41 - 8, 14 * big, side * 41 + 8, 14 * big,
                                                                     side * 41 + 22 * big, 2)
            stroke(c, 6)
            continue
        eye(c, side * 41, look, h=eh, droop=droop, lashes=P.get("female", False), iris=P.get("iris", "6B4A2E"),
            folds=folds, big=big)
        if age >= 1:
            brow(c, side * 41, side, hx(P.get("brow", P["hair"])), mood, thick=7 if P.get("female") else 9,
                 bushy=age >= 70)
    nose(c, big=1.0 + 0.1 * sag, small=age < 12)
    mouth(c, "flat" if mood == "sleep" else mood, lips=P.get("lips"), y=72 if age >= 12 else 66, t=t, talk=talk)
    hair(c, P["hair_style"], hx(P["hair"]), back=False, t=t)
    if P.get("glasses"):
        for side in (-1, 1):
            c.new_path(); c.rectangle(side * 41 - 27, -18, 54, 38)
            c.set_source_rgba(1, 1, 1, 0.12); c.fill_preserve(); stroke(c, 5)
        c.new_path(); c.move_to(-14, -4); c.curve_to(-6, -10, 6, -10, 14, -4); stroke(c, 5)
        for side in (-1, 1):
            c.new_path(); c.move_to(side * 68, -8); c.line_to(side * 98, -6); stroke(c, 5)


# ----------------------------------------------------------------------------------------------- cast
CAST = {
    "dan24": dict(age=24, skin="F2C6A0", hair="5A3220", brow="3E2416", hair_style="young", shirt="2A9D8F",
                  hood="1F7A70", pants="34405A", shoes="ECECEC", h=1150),
    "dan30": dict(age=30, skin="F0C29C", hair="553020", brow="3E2416", hair_style="young", shirt="2A9D8F",
                  hood="1F7A70", pants="34405A", shoes="ECECEC", h=1150, stubble=True),
    "dan40": dict(age=40, skin="EBBE98", hair="5A3A28", brow="3E2416", hair_style="thin", shirt="3E6E8E",
                  hood="2F566F", pants="3A3F4C", shoes="8A8F98", h=1150, stubble=True),
    "dan50": dict(age=50, skin="E8B994", hair="7C7670", brow="5B5149", hair_style="mid", shirt="3E6E8E",
                  hood="2F566F", pants="3A3F4C", shoes="8A8F98", h=1150, stubble=True),
    "dan60": dict(age=60, skin="E8BC9C", hair="A8A6A2", brow="8A8580", hair_style="mid", shirt="6C7A89",
                  hood="56616E", pants="3A3F4C", shoes="6B5A4A", h=1140, stubble=True),
    "dan80": dict(age=80, skin="ECC4A8", hair="F1F1F1", brow="E4E4E4", hair_style="old", shirt="6C7A89",
                  hood="56616E", pants="4A4F5C", shoes="6B5A4A", h=1110, glasses=True),
    "maya24": dict(age=24, female=True, skin="C68E62", hair="5A2E1A", brow="3B1E12", hair_style="pony",
                   hair_back=True, shirt="F2A33A", coat="E86A4A", pants="2E3A55", shoes="2B2F3A", lips="B5485A",
                   h=1080, face_w=94),
    "maya40": dict(age=40, female=True, skin="C28A60", hair="4E2818", brow="3B1E12", hair_style="pony",
                   hair_back=True, shirt="8E6BBF", coat="6A4E99", pants="2E3A55", shoes="2B2F3A", lips="A84458",
                   h=1080, face_w=94),
    "mom": dict(age=72, female=True, skin="EEC6A8", hair="CFCFD4", brow="BDBDC4", hair_style="mom", hair_back=True,
                shirt="C96E8E", pants="5A4E6E", shoes="4A3F3A", lips="B86478", glasses=True, h=1020, face_w=96),
    "dad": dict(age=74, skin="E9C0A2", hair="E6E6E6", brow="D8D8D8", hair_style="old", shirt="6E8F5A",
                hood=None, pants="5A5040", shoes="4A3F3A", h=1110, glasses=False),
    "sam24": dict(age=24, skin="8D5A3B", hair="1E1410", brow="1E1410", hair_style="young", shirt="FFB23F",
                  hood="E08E1E", pants="2E3A55", shoes="ECECEC", h=1170, iris="3B2A20"),
    "leo1": dict(age=0, skin="F4CBA8", hair="6B3E26", hair_style="baby", shirt="9FD8FF", pants="9FD8FF",
                 shoes="9FD8FF", h=420),
    "leo5": dict(age=5, skin="F4CBA8", hair="6B3E26", brow="5A3220", hair_style="kid", shirt="FF5A5F",
                 pants="3A86FF", shoes="ECECEC", h=700),
    "leo7": dict(age=7, skin="F4CBA8", hair="6B3E26", brow="5A3220", hair_style="kid", shirt="3DDC97",
                 pants="3A86FF", shoes="ECECEC", h=760),
    "leo14": dict(age=14, skin="F3C8A4", hair="5E3522", brow="4A2A1A", hair_style="teen", shirt="2E2A44",
                  hood="1F1C30", pants="34405A", shoes="ECECEC", h=1080),
    "leo18": dict(age=18, skin="F2C6A0", hair="5E3522", brow="4A2A1A", hair_style="young", shirt="5B6CFF",
                  hood="3D4ACC", pants="34405A", shoes="ECECEC", h=1150),
    "leo34": dict(age=34, skin="F0C29C", hair="5A3220", brow="3E2416", hair_style="young", shirt="FFFFFF",
                  pants="2E3A55", shoes="2B2F3A", h=1150, stubble=True),
}


# ----------------------------------------------------------------------------------------------- body
def _tube(c, x0, y0, x1, y1, w0, w1):
    """A tapered limb piece from (x0, y0) width w0 to (x1, y1) width w1, as a closed path."""
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy) or 1.0
    nx, ny = -dy / L, dx / L
    c.new_path()
    c.move_to(x0 + nx * w0 / 2, y0 + ny * w0 / 2)
    c.line_to(x1 + nx * w1 / 2, y1 + ny * w1 / 2)
    c.line_to(x1 - nx * w1 / 2, y1 - ny * w1 / 2)
    c.line_to(x0 - nx * w0 / 2, y0 - ny * w0 / 2)
    c.close_path()


def arm(c, sx, sy, hx_, hy_, col, lw, side, skin, hand=True, elbow_out=1.0, elbow=None, ol=6.0):
    """A real arm: upper arm and forearm as two tapered pieces with a visible elbow (it bends outward,
    never backwards), a cuff at the wrist and a hand with a thumb and fingers. elbow= forces the joint."""
    dx, dy = hx_ - sx, hy_ - sy
    L = math.hypot(dx, dy) or 1.0
    if elbow is None:
        seg = max(L / 2 / 0.985, 225)                                     # always a slight bend
        off = math.sqrt(max(seg * seg - (L / 2) ** 2, 0)) * 0.75 * max(elbow_out, 0.35)
        off = max(off, 34)
        nx, ny = -dy / L, dx / L
        if nx * side < 0:
            nx, ny = -nx, -ny
        ex, ey = sx + dx * 0.48 + nx * off, sy + dy * 0.48 + ny * off
    else:
        ex, ey = elbow
    w_sh, w_el, w_wr = lw * 1.02, lw * 0.86, lw * 0.74
    fdx, fdy = hx_ - ex, hy_ - ey
    fl = math.hypot(fdx, fdy) or 1.0
    ux, uy = fdx / fl, fdy / fl                                              # forearm direction
    wx, wy = hx_ - ux * lw * 0.42, hy_ - uy * lw * 0.42                     # the wrist
    # ink pass (outline of the whole sleeve, no seams), then the colour pass
    for extra, colr in ((ol * 2, INK), (0, col)):
        c.set_source_rgb(*colr)
        _tube(c, sx, sy, ex, ey, w_sh + extra, w_el + extra); c.fill()
        _tube(c, ex, ey, wx, wy, w_el + extra, w_wr + extra); c.fill()
        c.new_path(); c.arc(sx, sy, (w_sh + extra) / 2, 0, TAU); c.fill()
        c.new_path(); c.arc(ex, ey, (w_el + extra) / 2, 0, TAU); c.fill()
    # the elbow: a short fold line on the inside of the bend
    bx, by = (sx + wx) / 2 - ex, (sy + wy) / 2 - ey
    bl = math.hypot(bx, by) or 1.0
    bx, by = bx / bl, by / bl
    c.new_path()
    c.move_to(ex + bx * w_el * 0.12 - by * w_el * 0.16, ey + by * w_el * 0.12 + bx * w_el * 0.16)
    c.line_to(ex + bx * w_el * 0.12 + by * w_el * 0.16, ey + by * w_el * 0.12 - bx * w_el * 0.16)
    stroke(c, 3, INK, 0.45)
    # cuff
    nx2, ny2 = -uy, ux
    c.new_path()
    c.move_to(wx - ux * 10 + nx2 * w_wr / 2, wy - uy * 10 + ny2 * w_wr / 2)
    c.line_to(wx - ux * 10 - nx2 * w_wr / 2, wy - uy * 10 - ny2 * w_wr / 2)
    stroke(c, 3.5, INK, 0.7)
    if hand:
        hand_shape(c, hx_, hy_, ux, uy, lw, skin, side)


def hand_shape(c, x, y, ux, uy, lw, skin, side):
    """A hand along the forearm direction (ux, uy): the thumb tucked against the side facing the body
    (drawn first, the palm overlaps its root), a palm with closed fingers and finger lines."""
    nx, ny = -uy, ux
    if nx * (-side) < 0:
        nx, ny = -nx, -ny
    ang = math.atan2(uy, ux)
    tx, ty = x + ux * lw * 0.05 + nx * lw * 0.30, y + uy * lw * 0.05 + ny * lw * 0.30
    c.save(); c.translate(tx, ty); c.rotate(ang)
    c.new_path(); c.scale(1.0, 0.62); c.arc(0, 0, lw * 0.27, 0, TAU); c.restore()
    fs(c, skin, 5)                                                     # thumb
    c.save(); c.translate(x, y); c.rotate(ang)
    c.new_path(); c.scale(1.0, 0.84); c.arc(lw * 0.02, 0, lw * 0.48, 0, TAU); c.restore()
    fs(c, skin, 6)                                                     # palm + closed fingers
    for k in (-1, 0, 1):
        fx, fy = x + ux * lw * 0.28 - nx * lw * (0.06 + k * 0.14), y + uy * lw * 0.28 - ny * lw * (0.06 + k * 0.14)
        c.new_path(); c.move_to(fx, fy); c.line_to(fx + ux * lw * 0.2, fy + uy * lw * 0.2)
        stroke(c, 3, INK, 0.5)


def stroke_path_again(c, sx, sy, ex, ey, hx_, hy_, lw, col):
    c.new_path(); c.move_to(sx, sy); c.curve_to(ex, ey, ex, ey, hx_, hy_)
    c.set_source_rgb(*col); c.set_line_width(lw); c.stroke()


def legs_stand(c, P, hip_y, wid, step=0.0):
    pants, shoes = hx(P["pants"]), hx(P["shoes"])
    for side in (-1, 1):
        sw = step * side
        c.new_path()
        c.move_to(side * 4, hip_y)
        c.line_to(side * wid, hip_y)
        c.line_to(side * (wid * 0.86) + sw * 20, -40 - max(0, sw) * 30)
        c.line_to(side * 10 + sw * 20, -40 - max(0, sw) * 30)
        c.close_path(); fs(c, pants, 7)
        c.new_path()
        c.move_to(side * 6 + sw * 20, -44 - max(0, sw) * 30)
        c.curve_to(side * (wid + 30) + sw * 20, -50 - max(0, sw) * 30, side * (wid + 40) + sw * 20,
                   0 - max(0, sw) * 30, side * (wid * 0.4) + sw * 20, 0 - max(0, sw) * 30)
        c.line_to(side * 6 + sw * 20, 0 - max(0, sw) * 30); c.close_path(); fs(c, shoes, 6)


def legs_sit(c, P, hip_y, wid, seat_y):
    """Seated, seen from the front: short foreshortened thighs, shins down to the floor."""
    pants, shoes = hx(P["pants"]), hx(P["shoes"])
    knee_y = seat_y
    for side in (-1, 1):
        c.new_path()                                                  # shin (behind the knee)
        c.move_to(side * 18, knee_y - 10); c.line_to(side * (wid + 10), knee_y - 10)
        c.line_to(side * (wid + 2), -40); c.line_to(side * 22, -40); c.close_path(); fs(c, pants, 7)
        c.new_path()                                                  # thigh + knee, coming towards us
        c.move_to(side * 4, hip_y); c.line_to(side * (wid + 16), hip_y)
        c.curve_to(side * (wid + 30), hip_y + 20, side * (wid + 30), knee_y + 10, side * (wid + 8), knee_y + 16)
        c.curve_to(side * (wid * 0.6), knee_y + 26, side * 20, knee_y + 22, side * 6, knee_y + 10)
        c.close_path(); fs(c, pants, 7)
        c.new_path(); c.move_to(side * 16, -44)
        c.curve_to(side * (wid + 40), -50, side * (wid + 50), 0, side * (wid * 0.5), 0); c.line_to(side * 16, 0)
        c.close_path(); fs(c, shoes, 6)


def torso(c, P, top, hip, sh, hipw, female=False):
    col = hx(P.get("coat") or P["shirt"])
    c.new_path()
    c.move_to(-sh * 0.35, top - 8)
    c.curve_to(-sh * 0.8, top - 4, -sh, top + 20, -sh, top + 70)
    c.line_to(-hipw, hip); c.line_to(hipw, hip)
    c.line_to(sh, top + 70); c.curve_to(sh, top + 20, sh * 0.8, top - 4, sh * 0.35, top - 8)
    c.curve_to(sh * 0.2, top + 22, -sh * 0.2, top + 22, -sh * 0.35, top - 8)
    c.close_path(); fs(c, col, 7)
    if P.get("hood"):
        c.new_path(); c.move_to(-sh * 0.6, top + 4); c.curve_to(-sh * 0.45, top + 56, sh * 0.45, top + 56, sh * 0.6, top + 4)
        c.curve_to(sh * 0.4, top + 30, -sh * 0.4, top + 30, -sh * 0.6, top + 4); c.close_path(); fs(c, hx(P["hood"]), 6)
        for side in (-1, 1):
            c.new_path(); c.move_to(side * 20, top + 40); c.line_to(side * 22, top + 100); stroke(c, 5)
            c.new_path(); c.arc(side * 22, top + 104, 6, 0, TAU); fs(c, (1, 1, 1), 3)
        c.new_path(); c.rectangle(-sh * 0.5, hip - 120, sh, 70); stroke(c, 4, INK, 0.35)   # front pocket
    if P.get("coat"):
        c.new_path(); c.move_to(0, top + 20); c.line_to(0, hip); stroke(c, 4, INK, 0.5)
        c.new_path(); c.move_to(-sh * 0.35, top - 6); c.line_to(-10, top + 90); c.line_to(-sh * 0.1, top - 4)
        c.close_path(); fs(c, hx(P["shirt"]), 4)
        c.new_path(); c.move_to(sh * 0.35, top - 6); c.line_to(10, top + 90); c.line_to(sh * 0.1, top - 4)
        c.close_path(); fs(c, hx(P["shirt"]), 4)


# ----------------------------------------------------------------------------------------------- props
def pad(c, x, y, s=1.0, skin=None, mirror=True, rot=0.0, hands=True, flip=False):
    """Game pad. Seen from the front (the viewer faces the player), so it is mirrored: the D-pad sits on the
    player's LEFT hand, which is on the viewer's right (owner, 18 Dec 2026: it was the wrong way round)."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(-s if mirror else s, -s if flip else s)
    c.new_path()
    c.move_to(-130, -40); c.curve_to(-60, -66, 60, -66, 130, -40)
    c.curve_to(190, -16, 214, 84, 170, 98); c.curve_to(130, 110, 104, 46, 64, 34); c.line_to(-64, 34)
    c.curve_to(-104, 46, -130, 110, -170, 98); c.curve_to(-214, 84, -190, -16, -130, -40)
    c.close_path(); fs(c, hx("2B2F3A"), 8)
    c.new_path(); c.rectangle(-112, -18, 56, 18); fs(c, hx("8A92A6"), 2)
    c.new_path(); c.rectangle(-93, -37, 18, 56); fs(c, hx("8A92A6"), 2)
    for (bx, by, col) in ((86, -32, "FF2E4D"), (114, -8, "3A86FF"), (86, 16, "3DDC97"), (58, -8, "FFD23F")):
        c.new_path(); c.arc(bx, by, 12, 0, TAU); fs(c, hx(col), 3)
    if skin is not None and hands is not False:       # thumbs on the sticks, fingers round the grips
        for side in ((-1, 1) if hands is True else (hands,)):
            c.new_path(); c.move_to(side * 150, 40); c.curve_to(side * 200, 50, side * 210, 110, side * 168, 124)
            c.curve_to(side * 132, 132, side * 116, 96, side * 122, 64); c.close_path(); fs(c, skin, 6)
            c.new_path(); c.move_to(side * 128, 4); c.curve_to(side * 100, -8, side * 66, 0, side * 56, 18)
            c.curve_to(side * 70, 32, side * 110, 36, side * 140, 28); c.close_path(); fs(c, skin, 5)
    c.restore()


def pad_back(c, x, y, s=1.0, skin=(0.95, 0.78, 0.63), glow=(0.37, 0.75, 1.0), t=0.0):
    """The pad as the TV sees it (owner, 18 Dec 2026: "be creative"): we look at its BACK. Shoulder buttons and
    triggers on the top edge, a light bar in the middle, the two grips going down towards his belly, and his
    fingers curled round the grips with the index fingers on the triggers. Thumbs are on the other side, hidden.
    That is exactly what a person holding a pad looks like from the front."""
    c.save(); c.translate(x, y); c.scale(s, s)
    # triggers (behind the shell)
    for side in (-1, 1):
        c.new_path(); c.move_to(side * 70, -40); c.curve_to(side * 76, -86, side * 150, -92, side * 158, -46)
        c.close_path(); fs(c, hx("3A3F4C"), 6)
    # shell
    c.new_path()
    c.move_to(-150, -44); c.curve_to(-60, -60, 60, -60, 150, -44)
    c.curve_to(196, -30, 212, 40, 196, 108); c.curve_to(184, 150, 130, 150, 116, 104)
    c.curve_to(104, 64, 80, 40, 40, 38); c.line_to(-40, 38)
    c.curve_to(-80, 40, -104, 64, -116, 104); c.curve_to(-130, 150, -184, 150, -196, 108)
    c.curve_to(-212, 40, -196, -30, -150, -44); c.close_path(); fs(c, hx("2B2F3A"), 8)
    # shoulder buttons
    for side in (-1, 1):
        c.new_path(); c.move_to(side * 82, -48); c.curve_to(side * 100, -62, side * 140, -60, side * 156, -44)
        stroke(c, 12, hx("4A5060"))
    # light bar (in the game's colour)
    c.new_path(); c.rectangle(-46, -34, 92, 14); c.set_source_rgba(*glow, 0.6 + 0.3 * math.sin(t * 3)); c.fill()
    c.new_path(); c.rectangle(-46, -34, 92, 14); stroke(c, 3)
    # hands: index fingers on the triggers, three fingers curled round each grip
    for side in (-1, 1):
        c.new_path(); c.move_to(side * 96, -60); c.curve_to(side * 106, -86, side * 150, -86, side * 150, -60)
        c.curve_to(side * 150, -44, side * 106, -44, side * 96, -60); c.close_path(); fs(c, skin, 5)   # index
        for k in range(3):
            yy = 18 + k * 30
            c.new_path(); c.move_to(side * 132, yy); c.curve_to(side * 132, yy - 16, side * 214, yy - 16, side * 214, yy)
            c.curve_to(side * 214, yy + 16, side * 132, yy + 16, side * 132, yy); c.close_path(); fs(c, skin, 5)
        c.new_path(); c.move_to(side * 200, -34); c.curve_to(side * 232, -20, side * 236, 90, side * 210, 120)
        stroke(c, 6)                                                                                  # palm edge
    c.restore()


def pov_pad(c, x, y, s=1.0, skin=(0.95, 0.78, 0.63), sleeve=(0.16, 0.62, 0.56), t=0.0, press=0):
    """Close-up from his own eyes: the pad's face, his thumbs on the stick and the buttons, sleeves coming in
    from the bottom corners. For the cut-ins between the wide shots."""
    c.save(); c.translate(x, y); c.scale(s, s)
    for side in (-1, 1):   # forearms
        c.new_path(); c.move_to(side * 420, 520); c.line_to(side * 190, 120); c.set_line_cap(1)
        stroke(c, 190); c.new_path(); c.move_to(side * 420, 520); c.line_to(side * 190, 120); stroke(c, 176, sleeve)
    pad(c, 0, 0, 1.6, skin=None, mirror=False)
    for side in (-1, 1):   # palms under the grips, fingers round the outside
        c.new_path(); c.move_to(side * 200, 40); c.curve_to(side * 330, 70, side * 340, 220, side * 250, 250)
        c.curve_to(side * 180, 270, side * 150, 180, side * 170, 100); c.close_path(); fs(c, skin, 8)
    # thumbs: left on the stick area, right on the buttons, pressing in turn
    lp = 6 * math.sin(t * 14) if press else 0
    c.new_path(); c.move_to(-290, 140); c.curve_to(-250, 40, -170, -10, -120, -8 + lp)
    c.curve_to(-96, -6, -92, 24, -118, 34); c.curve_to(-170, 60, -230, 140, -250, 180); c.close_path()
    fs(c, skin, 8)
    c.new_path(); c.move_to(290, 140); c.curve_to(250, 40, 180, -14, 140, -30 - lp)
    c.curve_to(114, -34, 108, 0, 132, 10); c.curve_to(180, 40, 230, 140, 250, 180); c.close_path(); fs(c, skin, 8)
    for side in (-1, 1):   # thumbnails
        c.new_path(); c.arc(side * 128 if side > 0 else -112, (-22 if side > 0 else 4) + (-lp if side > 0 else lp), 14, 0, TAU)
        c.set_source_rgba(1, 1, 1, 0.55); c.fill()
    c.restore()


def bag(c, x, y, s=1.0, col="F4E3C1", items=True):
    """A shopping bag hanging from a hand at (x, y): handles up to the hand, body below."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(-34, 70); c.curve_to(-30, 0, 30, 0, 34, 70); stroke(c, 7)
    if items:
        c.new_path(); c.rectangle(-30, 40, 22, 60); fs(c, hx("3DDC97"), 4)    # leek / bottle tops
        c.new_path(); c.arc(16, 60, 22, 0, TAU); fs(c, hx("FF8A3D"), 4)
    c.new_path(); c.move_to(-60, 66); c.line_to(60, 66); c.line_to(52, 230); c.line_to(-52, 230); c.close_path()
    fs(c, hx(col), 7)
    c.restore()


def tray(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.rectangle(-150, -10, 300, 24); fs(c, hx("C9965F"), 6)
    c.new_path(); c.save(); c.scale(1, 0.35); c.arc(-40, -40, 70, 0, TAU); c.restore(); fs(c, (1, 1, 1), 5)
    c.new_path(); c.save(); c.scale(1, 0.35); c.arc(-40, -46, 44, 0, TAU); c.restore(); fs(c, hx("E8743B"), 3)
    c.new_path(); c.rectangle(60, -70, 44, 60); fs(c, hx("BFE6FF"), 5)
    c.restore()


def ball(c, x, y, r=60):
    c.new_path(); c.arc(x, y, r, 0, TAU); fs(c, hx("FF5A5F"), 7)
    c.new_path(); c.arc(x, y, r, -0.6, 0.6); stroke(c, 5, (1, 1, 1))
    c.new_path(); c.arc(x, y, r, math.pi - 0.6, math.pi + 0.6); stroke(c, 5, (1, 1, 1))


def phone(c, x, y, s=1.0, screen="9FE8FF", text=None):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.rectangle(-40, -70, 80, 140); fs(c, INK, 4)
    c.new_path(); c.rectangle(-32, -60, 64, 120); c.set_source_rgb(*hx(screen)); c.fill()
    for k in range(3):
        c.new_path(); c.rectangle(-24, -48 + k * 34, 48, 22); c.set_source_rgba(1, 1, 1, 0.75); c.fill()
    c.restore()


def swaddled_face(c, x, y, r, asleep=False):
    """A newborn's round face peeking out of the blanket."""
    skin = hx("F3C9A5")
    c.new_path(); c.arc(x, y, r, 0, TAU); fs(c, skin, max(3, r * 0.08))
    for sx in (-1, 1):
        c.new_path(); c.arc(x + sx * r * 0.55, y + r * 0.3, r * 0.17, 0, TAU); c.set_source_rgb(*hx("F7A8A0")); c.fill()
        ex, ey = x + sx * r * 0.36, y - r * 0.05
        if asleep:
            c.new_path(); c.arc(ex, ey - r * 0.05, r * 0.14, 0.2, math.pi - 0.2); stroke(c, max(2, r * 0.07))
        else:
            c.new_path(); c.arc(ex, ey, r * 0.12, 0, TAU); c.set_source_rgb(*INK); c.fill()
    c.new_path(); c.arc(x, y + r * 0.4, r * 0.15, 0.3, math.pi - 0.3); stroke(c, max(2, r * 0.07))
    c.new_path(); c.arc(x, y - r * 0.95, r * 0.16, math.pi * 0.9, math.pi * 2.3); stroke(c, max(2, r * 0.06), hx("7A4A2A"))


def baby_head_and_body(c, P, x, y, s, mood="smile", look=(0, 0.2), t=0.0, asleep=False):
    """The baby itself (head + little body), local origin at the head centre."""
    c.save(); c.translate(x, y); c.scale(s, s)
    if asleep:
        P = dict(P)
    head(c, P, mood=mood, look=look, t=t)
    if asleep:   # closed eyes drawn over
        for side in (-1, 1):
            c.new_path(); c.arc(side * 41, -2, 22, 0.2, math.pi - 0.2); c.set_source_rgb(*hx(P["skin"]))
            c.set_line_width(28); c.stroke()
            c.new_path(); c.arc(side * 41, -6, 18, 0.4, math.pi - 0.4); stroke(c, 5)
    c.restore()


# ----------------------------------------------------------------------------------------------- person
def person(c, key, x, y, s, pose="stand", mood="flat", look=(0.0, 0.1), glow=None, t=0.0, talk=False,
           carry=None, seat_y=None, P=None, face_only=False, arms=(True, True)):
    """Draw a person, feet at (x, y). pose: stand | sit | pad | sit_pad | tray | bags | carrier_bags | ball |
    phone | sit_phone | wave | hold_baby | hand_up_small | point. Hands rest at the sides unless the pose
    needs them (owner's rule)."""
    P = P or CAST[key]
    skin = hx(P["skin"])
    H = P["h"]
    kid = P["age"] < 12
    hs = 0.82 if kid else 1.0                        # children: bigger head relative to the body
    hs = 0.6 if P["age"] < 3 else hs
    head_r = 135 * hs
    head_y = -H + head_r
    top = head_y + 150 * hs                          # shoulders
    hip = -H * 0.44 if not kid else -H * 0.40
    sh = (150 if not P.get("female") else 126) * (0.72 if kid else 1.0)
    hipw = (112 if not P.get("female") else 118) * (0.75 if kid else 1.0)
    sleeve = hx(P.get("coat") or P["shirt"])
    lw = 46 * (0.8 if kid else 1.0)
    seated = pose.startswith("sit")
    sink = 0
    c.save(); c.translate(x, y); c.scale(s, s)
    if seated:
        # seat_y = cushion top in local units (negative, above the floor). The legs fold at the seat: the
        # thighs come towards us (short, foreshortened), the shins go down to the floor; the whole upper
        # body drops so the hips rest on the cushion.
        sy = seat_y if seat_y is not None else -H * 0.28
        legs_sit(c, P, sy - 10, hipw * 0.85, sy + 64)
        sink = sy - hip
        c.translate(0, sink)
    else:
        step = math.sin(t * 6) if pose.endswith("_walk") else 0.0
        legs_stand(c, P, hip, hipw * 0.88, step)
    torso(c, P, top, hip, sh, hipw, P.get("female", False))
    # neck + head
    c.new_path(); c.rectangle(-30 * hs, top - 34 * hs, 60 * hs, 40 * hs); fs(c, skin, 6)
    # arms by pose
    L = (-sh + 14, top + 34); R = (sh - 14, top + 34)
    rest_y = hip + 40
    hands = {"stand": ((-sh - 10, rest_y), (sh + 10, rest_y))}
    base = pose.replace("sit_", "").replace("_walk", "")
    if base in ("pad",):
        # seen from the TV we look at the BACK of the pad; the hands sit on its outer edges
        hands[pose] = ((-150, top + 250), (150, top + 250))
    elif base == "pad_one":
        hands[pose] = ((-sh - 10, rest_y), (sh + 14, rest_y - 10))
    elif base == "pad_one_up":
        hands[pose] = ((-sh - 10, rest_y), (110, top + 210))
    elif base == "tray":
        hands[pose] = ((-150, top + 200), (150, top + 200))
    elif base in ("bags",):
        hands[pose] = ((-sh - 40, rest_y + 30), (sh + 40, rest_y + 30))
    elif base == "carrier_bags":
        hands[pose] = ((-sh - 40, rest_y + 30), (sh + 40, rest_y + 30))
    elif base == "carrier":
        hands[pose] = ((-90, top + 290), (90, top + 290))          # both hands under the carrier
    elif base == "test":                                         # holding something small in both hands
        hands[pose] = ((-60, top + 200), (60, top + 200))
    elif base == "clap":
        hands[pose] = ((-22 * (0.8 if kid else 1), top + 150 * (0.75 if kid else 1)),
                       (22 * (0.8 if kid else 1), top + 150 * (0.75 if kid else 1)))
    elif base == "ball":
        hands[pose] = ((-80 * (0.8 if kid else 1), top + 210 * (0.75 if kid else 1)),
                       (80 * (0.8 if kid else 1), top + 210 * (0.75 if kid else 1)))
    elif base == "phone":
        hands[pose] = ((-sh - 10, rest_y), (40, top + 150))
    elif base == "call":
        hands[pose] = ((-sh - 10, rest_y), (118 * hs, head_y + 30 * hs))
    elif base == "wave":
        hands[pose] = ((-sh - 10, rest_y), (sh + 120, top - 150 + 20 * math.sin(t * 8)))
    elif base == "hold_baby":
        # cradle hold: the far hand under the baby's bottom, the near forearm under its head and back
        hands[pose] = ((-140, top + 248), (10, top + 262))
    elif base == "point":
        hands[pose] = ((-sh - 24, rest_y), (sh + 210, top + 40))
    elif base == "point_down":                                   # pointing at something low (a toddler, the floor)
        hands[pose] = ((-sh - 24, rest_y), (sh + 190, top + 260))
    elif base == "hand_up_small":
        hands[pose] = ((-sh - 24, rest_y), (sh + 60, top - 40))
    (lx, ly), (rx, ry) = hands.get(pose, hands["stand"])
    if seated and base == "stand":
        (lx, ly), (rx, ry) = (-sh + 10, hip - 20), (sh - 10, hip - 20)   # hands resting on the thighs
    # things carried in front of the chest go first (behind the hands)
    if base in ("carrier_bags", "carrier"):
        # carrier straps + baby on the chest
        bp = CAST["leo1"]
        c.new_path(); c.move_to(-sh * 0.7, top + 6); c.line_to(-60, top + 190); stroke(c, 16, hx("5A4E6E"))
        c.new_path(); c.move_to(sh * 0.7, top + 6); c.line_to(60, top + 190); stroke(c, 16, hx("5A4E6E"))
        swaddled_face(c, 0, top + 128, 56, asleep=(carry == "asleep"))
        c.new_path(); c.move_to(-100, top + 160); c.curve_to(-110, top + 330, 110, top + 330, 100, top + 160)
        c.curve_to(60, top + 190, -60, top + 190, -100, top + 160); c.close_path(); fs(c, hx("6E5E8E"), 7)
    if base == "tray":
        tray(c, 0, top + 196, 1.0)
    if base == "ball":
        ball(c, 0, top + 200 * (0.75 if kid else 1), 70 * (0.8 if kid else 1))
    eo_l = 0.12 if (base in ("stand", "bags", "carrier_bags", "phone", "wave", "point", "hand_up_small")) else 0.6
    eo_r = 0.12 if base in ("stand", "bags", "carrier_bags", "pad_one") else (0.9 if base == "call" else 0.6)
    if base in ("pad_one", "pad_one_up"):
        eo_l = 0.12
    if seated and base == "stand":
        eo_l = eo_r = 0.5
    if arms[0]:
        arm(c, L[0], L[1], lx, ly, sleeve, lw, -1, skin, hand=base not in ("pad",), elbow_out=eo_l)
    if arms[1]:
        arm(c, R[0], R[1], rx, ry, sleeve, lw, 1, skin, hand=base not in ("pad",), elbow_out=eo_r)
    if base in ("bags", "carrier_bags"):
        for (hxx, hyy) in ((lx, ly), (rx, ry)):
            bag(c, hxx, hyy - 20, 1.0)
            c.new_path(); c.arc(hxx, hyy, lw * 0.52, 0, TAU); fs(c, skin, 6)
    if base == "pad":
        pad_back(c, 0, top + 250, 0.82, skin=skin, glow=glow if glow is not None else (0.37, 0.75, 1.0), t=t)
    if base in ("pad_one", "pad_one_up"):
        # one hand closes round ONE grip of the pad; the pad hangs (or is held up) from that grip
        sc = 0.62
        rot = 1.45 if base == "pad_one" else -0.22
        # held up: his left hand (viewer's right) holds the D-pad grip, the pad lies across his chest
        gx, gy = (-165 * sc, 88 * sc) if base == "pad_one" else (165 * sc, 88 * sc)
        cr, sr = math.cos(rot), math.sin(rot)
        px = rx - (gx * cr - gy * sr); py = ry - (gx * sr + gy * cr)
        pad(c, px, py, sc, skin=None, rot=rot)
        c.new_path(); c.arc(rx, ry, lw * 0.56, 0, TAU); fs(c, skin, 6)          # the fist over the grip
        c.new_path(); c.move_to(rx - lw * 0.4, ry - 6); c.line_to(rx + lw * 0.4, ry - 6); stroke(c, 3, INK, 0.5)
    if base == "test":
        c.new_path(); c.rectangle(-95, top + 180, 190, 36); fs(c, (1, 1, 1), 5)
        c.new_path(); c.rectangle(15, top + 187, 50, 22); fs(c, hx("EEF2F8"), 3)
        for xx in (-60, 60):
            c.new_path(); c.arc(xx, top + 200, lw * 0.5, 0, TAU); fs(c, skin, 6)
    if base == "phone":
        phone(c, 40, top + 110, 0.7)
        c.new_path(); c.arc(40, top + 150, lw * 0.52, 0, TAU); fs(c, skin, 6)
    if base == "hold_baby":
        # the swaddled baby lies ACROSS both forearms (drawn after the arms, so it rests on them),
        # head in the crook of the arm on the viewer's right; the hands close over the blanket's edge
        c.new_path(); c.save(); c.translate(-15, top + 212); c.rotate(-0.10); c.scale(1.0, 0.44)
        c.arc(0, 0, 150, 0, TAU); c.restore(); fs(c, hx("BFE6FF"), 7)          # blanket bundle
        c.new_path(); c.arc(98, top + 182, 64, 0, TAU); fs(c, hx("BFE6FF"), 7)   # the blanket round its head
        swaddled_face(c, 98, top + 182, 45, asleep=(carry == "asleep"))
        for (hxx, hyy) in ((lx, ly), (rx, ry)):                                  # fingers over the edge
            c.new_path(); c.arc(hxx, hyy - 10, lw * 0.5, math.pi, TAU); fs(c, skin, 6)
    # head
    c.save(); c.translate(0, head_y); c.scale(hs, hs)
    if not face_only or True:
        head(c, P, mood=mood, look=look, glow=glow, t=t, talk=talk)
    c.restore()
    if base == "call":                                # the phone pressed to his ear, the fist round it
        c.save(); c.translate(rx - 10, ry - 8); c.rotate(0.12)
        c.new_path(); c.rectangle(-20, -62, 40, 110); fs(c, INK, 4); c.restore()
        c.new_path(); c.arc(rx, ry + 6, lw * 0.55, 0, TAU); fs(c, skin, 6)
    c.restore()
