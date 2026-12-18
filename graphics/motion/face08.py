"""ep008: detailed front-facing bust (head + shoulders + hands with a game pad) at three ages.
Owner, 18 Dec 2026: the faces must really read as young / middle-aged / old - work the details.
All drawing in a local unit system: head centre (0, 0), face ~200 units wide; scale with s."""
import math
import cairo

INK = (0.105, 0.106, 0.18)


def hx(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def mix(a, b, k):
    return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))


def fs(c, fill, lw=7.0, alpha=1.0):
    c.set_source_rgba(*fill, alpha)
    c.fill_preserve()
    c.set_source_rgba(*INK, alpha)
    c.set_line_width(lw)
    c.stroke()


def stroke(c, lw, col=INK, a=1.0):
    c.set_source_rgba(*col, a)
    c.set_line_width(lw)
    c.stroke()


AGES = {
    # skin, hair, brows, iris
    24: dict(skin="F2C6A0", hair="5A3220", brow="3E2416", shirt="2A9D8F", hood="1F7A70"),
    50: dict(skin="E8B994", hair="7C7670", brow="5B5149", shirt="3E6E8E", hood="2F566F"),
    80: dict(skin="ECC4A8", hair="F1F1F1", brow="E4E4E4", shirt="6C7A89", hood="56616E"),
}


def face_path(c, age):
    # skull + cheeks + jaw; older faces sag: wider lower face, softer chin
    sag = {24: 0.0, 50: 0.5, 80: 1.0}[age]
    c.new_path()
    c.move_to(0, -132)
    c.curve_to(62, -132, 100, -92, 100, -30)                       # temple
    c.curve_to(100 + 3 * sag, 20, 92 + 8 * sag, 60 + 6 * sag, 70 + 8 * sag, 94 + 6 * sag)   # cheek -> jowl
    c.curve_to(48, 124 + 4 * sag, 22, 134, 0, 134)                # chin
    c.curve_to(-22, 134, -48, 124 + 4 * sag, -70 - 8 * sag, 94 + 6 * sag)
    c.curve_to(-92 - 8 * sag, 60 + 6 * sag, -100 - 3 * sag, 20, -100, -30)
    c.curve_to(-100, -92, -62, -132, 0, -132)
    c.close_path()


def ear(c, side, skin, age):
    big = {24: 1.0, 50: 1.06, 80: 1.16}[age]
    c.save(); c.translate(side * 98, 6); c.scale(side * big, big)
    c.new_path(); c.move_to(0, -26)
    c.curve_to(26, -40, 34, -2, 22, 18); c.curve_to(14, 30, 4, 34, 0, 30); c.close_path()
    fs(c, skin, 6)
    c.new_path(); c.move_to(6, -18); c.curve_to(20, -24, 22, 0, 12, 14); stroke(c, 3.5, INK, 0.55)
    c.restore()


def hair_back(c, age, col):
    if age == 80:
        # thin white hair at the sides and back only
        for side in (-1, 1):
            c.new_path(); c.move_to(side * 96, -54)
            c.curve_to(side * 116, -40, side * 118, 0, side * 104, 30)
            c.curve_to(side * 100, 6, side * 98, -20, side * 92, -40)
            c.close_path(); fs(c, col, 5)


def hair_front(c, age, col):
    c.save()
    if age == 24:
        # thick, swept-up hair with volume and a side fringe
        c.new_path()
        c.move_to(-102, -20)
        c.curve_to(-118, -96, -70, -168, 2, -166)
        c.curve_to(66, -176, 120, -132, 104, -26)
        c.curve_to(96, -58, 86, -80, 70, -86)                      # right temple hairline
        c.curve_to(40, -64, 0, -74, -30, -86)                      # fringe sweep
        c.curve_to(-48, -80, -62, -96, -66, -92)
        c.curve_to(-80, -74, -92, -46, -102, -20)
        c.close_path(); fs(c, col, 7)
        c.new_path()
        for (a, b, c1, d1, c2, d2, e, f) in ((-60, -130, -20, -158, 30, -150, 70, -110),
                                             (-80, -100, -40, -140, 10, -140, 50, -96),
                                             (-20, -150, 20, -160, 60, -150, 90, -120)):
            c.move_to(a, b); c.curve_to(c1, d1, c2, d2, e, f)
        stroke(c, 4, INK, 0.35)
    elif age == 50:
        # same cut, thinner and greying, receding temples
        c.new_path()
        c.move_to(-100, -30)
        c.curve_to(-112, -92, -70, -150, 0, -150)
        c.curve_to(64, -156, 112, -120, 100, -34)
        c.curve_to(92, -70, 74, -96, 50, -100)                     # deep right temple
        c.curve_to(26, -86, -6, -88, -28, -100)
        c.curve_to(-52, -108, -70, -92, -76, -76)                  # deep left temple
        c.curve_to(-86, -60, -94, -44, -100, -30)
        c.close_path(); fs(c, col, 7)
        c.new_path()
        for (a, b, e, f) in ((-50, -126, 50, -120), (-30, -140, 70, -126)):
            c.move_to(a, b); c.curve_to(a + 30, b - 14, e - 30, f - 16, e, f)
        stroke(c, 4, INK, 0.3)
        # grey temples
        for side in (-1, 1):
            c.new_path(); c.move_to(side * 98, -40); c.curve_to(side * 106, -70, side * 92, -96, side * 74, -106)
            stroke(c, 10, hx("D9D9D9"), 0.8)
    else:
        # bald crown with a shine; wispy strands across; tufts above the ears
        c.new_path(); c.move_to(-40, -128); c.curve_to(-20, -138, 20, -138, 30, -126)
        stroke(c, 7, (1, 1, 1), 0.55)
        c.new_path(); c.move_to(-30, -112); c.curve_to(-6, -134, 28, -132, 48, -112)
        c.move_to(-46, -100); c.curve_to(-20, -124, 20, -126, 54, -104)
        stroke(c, 3, hx("BDBDBD"), 0.9)
        for side in (-1, 1):   # fluffy white hair over the ears, clearly visible
            c.new_path()
            c.move_to(side * 96, 20)
            c.curve_to(side * 130, 10, side * 132, -30, side * 118, -50)
            c.curve_to(side * 124, -76, side * 100, -96, side * 78, -94)
            c.curve_to(side * 96, -76, side * 98, -52, side * 94, -36)
            c.curve_to(side * 104, -20, side * 104, 0, side * 96, 20)
            c.close_path(); fs(c, col, 6)
            c.new_path(); c.move_to(side * 112, -40); c.curve_to(side * 118, -20, side * 114, -4, side * 106, 8)
            stroke(c, 2.5, INK, 0.4)
    c.restore()


def eye(c, x, age, look, mood):
    w = 23; h = {24: 12, 50: 10, 80: 8.5}[age]
    droop = {24: 0, 50: 2, 80: 5}[age]
    c.save(); c.translate(x, 0)
    c.new_path()
    c.move_to(-w, 2)
    c.curve_to(-w * 0.5, -h - 4, w * 0.5, -h - 4 + droop, w, 2 + droop * 0.5)
    c.curve_to(w * 0.5, h + 2, -w * 0.5, h + 2, -w, 2)
    c.close_path()
    c.set_source_rgb(1, 1, 1); c.fill_preserve()
    c.save(); c.clip_preserve()
    ix, iy = look[0] * 7, look[1] * 3
    c.new_path(); c.arc(ix, iy, 10.5, 0, 2 * math.pi); c.set_source_rgb(*hx("6B4A2E")); c.fill()
    c.new_path(); c.arc(ix, iy, 5.2, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    c.new_path(); c.arc(ix + 3, iy - 3, 2.4, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
    c.restore()
    c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    # heavy upper lid line
    c.new_path(); c.move_to(-w - 2, 1); c.curve_to(-w * 0.5, -h - 5, w * 0.5, -h - 5 + droop, w + 2, 2 + droop * 0.5)
    stroke(c, 6)
    if age >= 50:   # lid fold above the eye
        c.new_path(); c.move_to(-w + 2, -h - 4); c.curve_to(-6, -h - 12, 8, -h - 10 + droop, w, -h + droop)
        stroke(c, 3, INK, 0.55)
    if age >= 50:   # bags under the eye
        k = 0.5 if age == 50 else 0.8
        c.new_path(); c.move_to(-w + 4, h + 6); c.curve_to(-8, h + 14, 10, h + 14, w - 2, h + 6)
        stroke(c, 3, INK, 0.4 * k + 0.1)
    if age == 80:
        c.new_path(); c.move_to(-w + 6, h + 16); c.curve_to(-6, h + 24, 10, h + 24, w - 6, h + 16)
        stroke(c, 2.5, INK, 0.35)
    c.restore()


def brow(c, x, side, age, col, mood):
    thick = {24: 9, 50: 9, 80: 11}[age]
    lift = {"grin": -4, "flat": 0, "sad": 0}[mood]
    inner = {"grin": 0, "flat": 2, "sad": -8}[mood]      # sad: inner ends go UP
    c.save(); c.translate(x, -36 + lift)
    c.new_path()
    xi, xo = -side * 22, side * 24
    c.move_to(xi, inner); c.curve_to(xi * 0.3, -8 + inner * 0.5, xo * 0.6, -10, xo, 0 + (3 if age == 80 else 0))
    c.set_line_cap(1)
    stroke(c, thick + 5)
    c.new_path()
    c.move_to(xi, inner); c.curve_to(xi * 0.3, -8 + inner * 0.5, xo * 0.6, -10, xo, 0 + (3 if age == 80 else 0))
    stroke(c, thick, col)
    if age == 80:   # bushy stray hairs
        for k in range(4):
            c.new_path(); c.move_to(xo * (0.2 + 0.2 * k), -6); c.line_to(xo * (0.25 + 0.2 * k), -14)
            stroke(c, 3, col)
    c.restore()


def nose(c, age):
    big = {24: 1.0, 50: 1.06, 80: 1.14}[age]
    c.save(); c.scale(big, big)
    c.new_path(); c.move_to(6, -6); c.curve_to(10, 12, 16, 24, 14, 32)
    stroke(c, 4, INK, 0.7)
    c.new_path(); c.move_to(-14, 32); c.curve_to(-8, 40, 8, 40, 14, 32)
    stroke(c, 5)
    for side in (-1, 1):
        c.new_path(); c.arc(side * 9, 33, 3.2, 0, 2 * math.pi); c.set_source_rgba(*INK, 0.6); c.fill()
    c.restore()


def mouth(c, age, mood):
    c.save(); c.translate(0, 72)
    if mood == "grin":
        c.new_path(); c.move_to(-34, -6); c.curve_to(-18, 30, 18, 30, 34, -6); c.curve_to(10, 2, -10, 2, -34, -6)
        c.close_path(); fs(c, hx("7A2230"), 5)
        c.save(); c.new_path(); c.move_to(-34, -6); c.curve_to(-18, 30, 18, 30, 34, -6); c.curve_to(10, 2, -10, 2, -34, -6)
        c.clip(); c.rectangle(-40, -10, 80, 14); c.set_source_rgb(1, 1, 1); c.fill(); c.restore()
        c.new_path(); c.move_to(-34, -6); c.curve_to(-18, 30, 18, 30, 34, -6); c.curve_to(10, 2, -10, 2, -34, -6)
        c.close_path(); stroke(c, 5)
        for side in (-1, 1):   # dimples
            c.new_path(); c.move_to(side * 40, -12); c.curve_to(side * 44, -6, side * 44, 0, side * 40, 4)
            stroke(c, 3, INK, 0.5)
    elif mood == "flat":
        c.new_path(); c.move_to(-26, 4); c.curve_to(-10, 0, 10, 0, 26, 4)
        stroke(c, 6)
        c.new_path(); c.move_to(-14, 14); c.curve_to(-4, 18, 4, 18, 14, 14)
        stroke(c, 3, INK, 0.4)
    else:  # sad: corners down, lower lip
        c.new_path(); c.move_to(-28, 12); c.curve_to(-14, -4, 14, -4, 28, 12)
        stroke(c, 6)
        c.new_path(); c.move_to(-12, 20); c.curve_to(-4, 24, 4, 24, 12, 20)
        stroke(c, 3, INK, 0.4)
    c.restore()


def age_lines(c, age, skin):
    if age == 24:
        # healthy cheeks
        for side in (-1, 1):
            c.new_path(); c.arc(side * 58, 46, 18, 0, 2 * math.pi); c.set_source_rgba(*hx("FF8A7A"), 0.13); c.fill()
        return
    k = 0.45 if age == 50 else 0.6
    # nasolabial folds
    for side in (-1, 1):
        c.new_path(); c.move_to(side * 22, 34); c.curve_to(side * 40, 52, side * 44, 70, side * 42, 86 if age == 80 else 78)
        stroke(c, 3.5, INK, k)
    # forehead lines
    n = 2 if age == 50 else 3
    for i in range(n):
        y = -62 - i * 12 + (8 if age == 80 else 0)
        c.new_path(); c.move_to(-40 + i * 4, y); c.curve_to(-14, y - 6, 14, y - 6, 40 - i * 4, y)
        stroke(c, 3, INK, k * 0.8)
    if age == 50:
        # stubble shadow on the jaw
        c.save(); face_path(c, age); c.clip()
        c.new_path(); c.move_to(-90, 60); c.curve_to(-60, 150, 60, 150, 90, 60); c.curve_to(50, 110, -50, 110, -90, 60)
        c.set_source_rgba(*hx("6E5A4A"), 0.18); c.fill()
        import random
        r = random.Random(5)
        for _ in range(90):
            a = r.uniform(0.15, math.pi - 0.15); rad = r.uniform(78, 112)
            x, y = rad * math.cos(a) * 0.85, 40 + rad * math.sin(a) * 0.75
            c.new_path(); c.arc(x, y, 1.6, 0, 2 * math.pi); c.set_source_rgba(*INK, 0.35); c.fill()
        c.restore()
    if age == 80:
        # crow's feet, jowls, age spots, cheek lines
        for side in (-1, 1):
            for a in (-0.4, 0, 0.4):
                c.new_path(); c.move_to(side * 70, 2); c.line_to(side * (82 + 2 * abs(a)), 2 + a * 22)
                stroke(c, 2.5, INK, 0.45)
            c.new_path(); c.move_to(side * 56, 96); c.curve_to(side * 60, 108, side * 52, 120, side * 40, 124)
            stroke(c, 3, INK, 0.45)
            c.new_path(); c.move_to(side * 66, 30); c.curve_to(side * 72, 44, side * 72, 56, side * 66, 66)
            stroke(c, 2.5, INK, 0.35)
        for (x, y, r) in ((-50, -96, 6), (40, -104, 4.5), (62, -70, 4), (-70, 70, 3.5)):
            c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*hx("B98563"), 0.55); c.fill()


def glasses(c):
    for side in (-1, 1):
        c.new_path(); c.rectangle(side * 41 - 27, -18, 54, 38)
        c.set_source_rgba(1, 1, 1, 0.12); c.fill_preserve(); stroke(c, 5)
    c.new_path(); c.move_to(-14, -4); c.curve_to(-6, -10, 6, -10, 14, -4); stroke(c, 5)
    for side in (-1, 1):
        c.new_path(); c.move_to(side * 68, -8); c.line_to(side * 98, -6); stroke(c, 5)


def body(c, age, P, slump):
    shirt, hood = hx(P["shirt"]), hx(P["hood"])
    sl = slump
    # neck
    c.new_path(); c.move_to(-36, 110); c.line_to(-38, 176); c.line_to(38, 176); c.line_to(36, 110); c.close_path()
    fs(c, hx(P["skin"]), 6)
    if age == 80:
        for i in range(2):
            c.new_path(); c.move_to(-26, 140 + i * 14); c.curve_to(-8, 146 + i * 14, 8, 146 + i * 14, 26, 140 + i * 14)
            stroke(c, 2.5, INK, 0.4)
    # shoulders / hoodie
    c.new_path()
    c.move_to(-48, 168)
    c.curve_to(-150, 176 + sl, -232, 210 + sl, -250, 330)
    c.line_to(-260, 560); c.line_to(260, 560); c.line_to(250, 330)
    c.curve_to(232, 210 + sl, 150, 176 + sl, 48, 168)
    c.curve_to(30, 196, -30, 196, -48, 168)
    c.close_path(); fs(c, shirt, 7)
    # hood around the neck
    c.new_path(); c.move_to(-90, 176); c.curve_to(-70, 236, 70, 236, 90, 176)
    c.curve_to(60, 206, -60, 206, -90, 176); c.close_path(); fs(c, hood, 6)
    for side in (-1, 1):   # drawstrings
        c.new_path(); c.move_to(side * 30, 214); c.line_to(side * 34, 286); stroke(c, 5)
        c.new_path(); c.arc(side * 34, 290, 6, 0, 2 * math.pi); fs(c, (1, 1, 1), 3)


def pad_and_hands(c, skin, age):
    # game pad held in front of the chest, thumbs on top
    c.save(); c.translate(0, 300); c.scale(0.72, 0.72)
    c.new_path()
    c.move_to(-130, -40); c.curve_to(-60, -66, 60, -66, 130, -40)
    c.curve_to(190, -16, 214, 84, 170, 98); c.curve_to(130, 110, 104, 46, 64, 34); c.line_to(-64, 34)
    c.curve_to(-104, 46, -130, 110, -170, 98); c.curve_to(-214, 84, -190, -16, -130, -40)
    c.close_path(); fs(c, (1, 1, 1), 9)
    c.new_path(); c.rectangle(-112, -18, 56, 18); fs(c, INK, 2)
    c.new_path(); c.rectangle(-93, -37, 18, 56); fs(c, INK, 2)
    for (x, y, col) in ((86, -32, "FF2E4D"), (114, -8, "3A86FF"), (86, 16, "3DDC97"), (58, -8, "FFD23F")):
        c.new_path(); c.arc(x, y, 13, 0, 2 * math.pi); fs(c, hx(col), 4)
    for x in (-36, 36):
        c.new_path(); c.arc(x, 18, 15, 0, 2 * math.pi); fs(c, hx("C9CED8"), 4)
    # hands: fingers wrapped under, thumbs on the sticks
    for side in (-1, 1):
        c.new_path()
        c.move_to(side * 150, 30); c.curve_to(side * 210, 40, side * 220, 120, side * 170, 140)
        c.curve_to(side * 130, 150, side * 112, 100, side * 120, 60); c.close_path()
        fs(c, skin, 6)
        c.new_path(); c.move_to(side * 128, 8); c.curve_to(side * 100, -4, side * 66, 4, side * 56, 22)
        c.curve_to(side * 70, 36, side * 110, 40, side * 140, 32); c.close_path(); fs(c, skin, 5)
        if age == 80:   # knuckles + veins
            c.new_path(); c.move_to(side * 160, 70); c.curve_to(side * 170, 90, side * 168, 110, side * 160, 124)
            stroke(c, 2.5, INK, 0.4)
    c.restore()


def bust(c, x, y, s, age, mood="flat", look=(0.6, 0.1), glow=None, pad=True):
    P = AGES[age]
    skin, hair, brw = hx(P["skin"]), hx(P["hair"]), hx(P["brow"])
    c.save(); c.translate(x, y); c.scale(s, s)
    body(c, age, P, {24: 0, 50: 10, 80: 24}[age])
    c.save(); c.translate(0, {24: 0, 50: 6, 80: 18}[age])     # the head sinks a little with age
    hair_back(c, age, hair)
    for side in (-1, 1):
        ear(c, side, skin, age)
    face_path(c, age); fs(c, skin, 8)
    if glow is not None:   # screen light on one side of the face
        c.save(); face_path(c, age); c.clip()
        g = cairo.RadialGradient(160, 20, 10, 160, 20, 240)
        g.add_color_stop_rgba(0, *glow, 0.45); g.add_color_stop_rgba(1, *glow, 0.0)
        c.set_source(g); c.paint(); c.restore()
        face_path(c, age); stroke(c, 8)
    age_lines(c, age, skin)
    for side in (-1, 1):
        eye(c, side * 41, age, look, mood)
        brow(c, side * 41, side, age, brw, mood)
    nose(c, age)
    mouth(c, age, mood)
    hair_front(c, age, hair)
    if age == 80:
        glasses(c)
    c.restore()
    if pad:
        pad_and_hands(c, skin, age)
    c.restore()
