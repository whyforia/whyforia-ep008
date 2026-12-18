"""Whyforia ep. 005 (Why Gen Z isn't having sex) — every shot, keyed by the narrator line (and the piece of it).

Rules (checked in ep005.check() and by scripts/audit_frames.py): no shot over 5 s, every cut a NEW drawing
(no zoom repeats), every character has a mouth and never stands still, elbows only bend forward, anything that
travels faces where it goes, nothing over faces, heads never cut, no blank screens, no sources on screen.
Episode rules: adults only (Dan and Maya are 24), nothing suggestive anywhere: the topic is shown through
phones, rooms, money, calendars and charts, never bodies. Visual plan: plans/ep005-visual.md.
Fixed series characters: Dan and Maya (brown ponytail, hair visible). AI = a pink glowing chat, never a person.
"""
import math
import cairo
import random

from engine import W, H, rgba, text, rrect, clamp, ease_in_out, ease_out
from kit02 import (INK, CREAM, WHITE, NIGHT, NIGHT2, DUSK, PLUM, AMBER, GOLD, CORAL, ROSE, MINT, TEAL, SKYB,
                   BLUE, GREY, PAPER, WOOD, WOOD2, BRICK, Char, walk, mini, label, big, count, chapter,
                   grad, glowc, stars, moon, night_sky, skyline, room, bed, sofa, cafe, steam, table, chair,
                   laptop, phone, screen_clip, bubble, coin, ring, spotlight, confetti, bokeh, stamp, card, heart,
                   bill_note, face_icon)
from kit27 import hexc, mix, line, circle, ellipse, fillstroke, outline, pop, cam, TAU
from scenes_ep004 import (DAN, MAYA, k_, fig, bars, title, graph_line, calendar, floor_room, doorway, ai_eye,
                          headline, crowd, window_lights)

SHOTS = {}


def shot(lid, part=0):
    def deco(fn):
        SHOTS[(lid, part)] = fn
        return fn
    return deco


# Dan's parents: in their late fifties, and they must LOOK it (owner, 13 Dec 2026): grey/white hair,
# glasses, forehead lines, older clothes (cardigan, knit vest).
DMUM = Char("woman", seed=5, skin=hexc("F1C9A5"), body=hexc("8E7BAF"), hair=hexc("DAD7E0"), hair_style="granny",
            pants=hexc("4A4560"), glasses=True, wrinkles=True, collar=hexc("F4EFE6"))
DDAD = Char("man", seed=6, skin=hexc("EAC6A0"), body=hexc("8A6A4F"), hair=hexc("C9C6CF"), hair_style="bald",
            pants=hexc("4B4F5E"), glasses=True, wrinkles=True, collar=hexc("E9E2D0"))
PROF = Char("scientist", seed=8, skin=hexc("D9A77F"))
PROF2 = Char("scientist", seed=3, skin=hexc("EAC6A0"), hair=hexc("2B1D2E"), hair_style="short")
BARTENDER = Char("barista", seed=4, skin=hexc("8A5A3C"))
FRIENDS = [Char(k, seed=s, skin=Char.SKINS[s % 5], scale=0.8) for k, s in
           (("man", 21), ("woman", 22), ("man", 23), ("woman", 24), ("man", 25), ("woman", 26))]
DAN_S = Char("dan", seed=1, skin=hexc("F1C9A5"), scale=0.62)
MAYA_S = Char("maya", seed=2, skin=hexc("B07A55"), hair=hexc("7A4528"), hair_style="pony", scale=0.62)

PINK = hexc("FF5FA8")
PINKL = hexc("FF8FD1")
AIBG = hexc("221A42")
NAVY = hexc("2E3466")
WALLN = hexc("3E4A7A")      # Dan's bedroom wall at night
WALLD = hexc("CFE0F5")      # Dan's bedroom wall by day
FLATW = hexc("6A4E86")      # Maya's flat at night
LIGHT = hexc("FFF1D6")
LIGHT2 = hexc("F7E3C4")
DOLLAR = hexc("2FB07A")
BARW = hexc("4A2E3E")


# ------------------------------------------------------------------ readable big text (owner, 13 Dec 2026)
# Big numbers and words: a light (or saturated) fill with a thick dark contour and a soft shadow, so they read
# on any background. Dark fills are swapped for cream automatically.
from engine import font as _font


def _lum(c):
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def big(ctx, t, s, x, y, size=220, col=WHITE, at=0.0, align="center", a=1.0, ink=None):
    if t < at:
        return
    if _lum(col) < 0.42:
        col = CREAM
    k = pop(t, at, 0.4)
    lw = max(9.0, size * 0.085)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    _font(ctx, "Bebas Neue", size, False, False)
    w = ctx.text_extents(s).x_advance
    x0 = -w / 2 if align == "center" else -w if align == "right" else 0
    for dx, dy, c, al, extra in ((lw * 0.35, lw * 0.55, INK, 0.35 * a, lw), (0, 0, INK, a, lw), (0, 0, col, a, 0)):
        ctx.new_path()
        ctx.move_to(x0 + dx, dy)
        ctx.text_path(s)
        rgba(ctx, c, al)
        if extra:
            ctx.set_line_width(extra * 2)
            ctx.set_line_join(1)
            ctx.stroke_preserve()
        ctx.fill()
    ctx.restore()


import kit02 as _kit02, scenes_ep004 as _s4
_kit02.big = big
_s4.big = big


def outlined(ctx, s, x, y, size=90, col=WHITE, a=1.0, face="Bebas Neue"):
    """A title in a light colour with a dark contour (for light text on light or busy backgrounds)."""
    big(ctx, 1.0, s, x, y, size, col, 0.0, "center", a)


# ======================================================================== props and sets
def chat(ctx, t, x, y, s, rot, msgs, kind="maya", at=0.0, step=0.6, typing=False, top="Maya"):
    """A phone with a chat. msgs = [(side, text)], side -1 them / +1 me; each pops in after the previous.
    kind 'ai' = the pink AI companion (dark screen, AI avatar)."""
    ai = kind == "ai"
    phone(ctx, x, y, s, rot, screen=AIBG if ai else hexc("F4F1FF"))
    with screen_clip(ctx, x, y, s, rot):
        rrect(ctx, -150, -316, 300, 96, 0)
        rgba(ctx, PINK if ai else hexc("7C6CF0"))
        ctx.fill()
        circle(ctx, -100, -262, 24)
        fillstroke(ctx, PINKL if ai else hexc("FFD9B8"), 4)
        if ai:
            text(ctx, "AI", -100, -252, WHITE, align="center", face="Bebas Neue", size=30, bold=False)
        text(ctx, top, -62, -250, WHITE, face="Fredoka", size=30)
        yy = -180
        for i, (side, msg) in enumerate(msgs):
            a = k_(t, at + i * step, 0.3)
            if a <= 0:
                break
            w = min(250, 40 + 15 * len(msg))
            bx = 130 - w if side > 0 else -130
            col = (PINKL if side < 0 else WHITE) if ai else (WHITE if side < 0 else hexc("C9F2DF"))
            rrect(ctx, bx, yy, w, 64, 22)
            fillstroke(ctx, col, 4, a)
            text(ctx, msg, bx + w / 2, yy + 42, INK, a=a, align="center", face="Fredoka", size=26)
            yy += 84
        if typing:
            for k in range(3):
                circle(ctx, -100 + k * 26, yy + 32 + 6 * math.sin(t * 8 + k), 8)
                rgba(ctx, PINKL if ai else GREY)
                ctx.fill()


def dan_room(ctx, t, night=True, floor_y=880, wx=1380):
    """Dan's childhood bedroom: the same posters since he was twelve, a single bed."""
    room(ctx, t, wall=WALLN if night else WALLD, floor=WOOD2, floor_y=floor_y, window=True, wx=wx, night=night,
         poster=(CORAL, GOLD, SKYB))
    # a trophy shelf and a kid's rocket sticker: still there
    rrect(ctx, 920, 260, 300, 24, 8)
    fillstroke(ctx, WOOD, 6)
    for k, c in enumerate((GOLD, SKYB, CORAL)):
        rrect(ctx, 950 + k * 90, 190, 46, 70, 10)
        fillstroke(ctx, c, 5)


def maya_flat(ctx, t, night=True):
    room(ctx, t, wall=FLATW if night else hexc("F3D9E8"), floor=WOOD2, floor_y=880, window=True, wx=300,
         night=night, lamp=1560)


def bar_set(ctx, t, floor_y=900):
    """A small, warm bar: shelves of bottles, string lights, a counter."""
    grad(ctx, hexc("5A3550"), BARW)
    for r in range(2):
        rrect(ctx, 200, 230 + r * 170, 1520, 20, 6)
        fillstroke(ctx, WOOD, 5)
        for k in range(14):
            c = (GOLD, MINT, CORAL, SKYB, ROSE)[(k + r) % 5]
            rrect(ctx, 240 + k * 105, 150 + r * 170, 40, 80, 12)
            fillstroke(ctx, mix(c, INK, 0.2), 5)
    for k in range(18):
        x = 60 + k * 110
        y = 90 + 30 * math.sin(k * 0.9)
        circle(ctx, x, y, 12)
        fillstroke(ctx, AMBER if (k + int(t * 2)) % 3 else WHITE, 4)
        glowc(ctx, x, y, 60, AMBER, 0.25)
    ctx.rectangle(-200, floor_y, W + 400, 400)
    rgba(ctx, hexc("3A2230"))
    ctx.fill()
    line(ctx, [(-200, floor_y), (W + 200, floor_y)], 8, INK)


def counter(ctx, y=760):
    rrect(ctx, -100, y, W + 200, 60, 10)
    fillstroke(ctx, WOOD, 8)
    rrect(ctx, -100, y + 60, W + 200, 400, 0)
    fillstroke(ctx, WOOD2, 8)


# ------------------------------------------------------------------ posture helpers (owner, 13 Dec 2026)
SEATS = []      # seat surfaces drawn this frame (device coords), checked by scripts/audit_frames.py ("FLOAT")


def register_seat(ctx, x0, x1, y):
    a = ctx.user_to_device(x0, y)
    b = ctx.user_to_device(x1, y)
    SEATS.append((min(a[0], b[0]), max(a[0], b[0]), (a[1] + b[1]) / 2))

# Seated people sit ON something drawn in the frame; people in bed lie down; typists have hands on the keys.
def _s(ch, sc=1.0):
    return ch.scale * ch.L["h"] * 1.45 * sc


def seat_h(ch, sc=1.0):
    """Height of a seated figure's hip above the floor its feet stand on (kit02 seated geometry)."""
    return 84 * _s(ch, sc)


def hands_at(ch, x, y, sc=1.0, facing=1, seated=True):
    """World position of the 'type' hands (front hand) for a figure drawn with fig(ch, ctx, t, x, y, sc, facing)."""
    s = _s(ch, sc)
    top = -150 - 210
    sh = (8, top + 30)
    e = (sh[0] + math.sin(1.0) * 68, sh[1] + math.cos(1.0) * 68)
    h = (e[0] + math.sin(1.8) * 68 * 0.95, e[1] + math.cos(1.8) * 68 * 0.95)
    return x + facing * s * h[0], y + s * (h[1] + (66 if seated else 0))


def tall_bed(ctx, x, floor_y, w, col, seat, foot=True):
    """A bed whose mattress top is `seat` px above the floor, headboard on the left at x."""
    top = floor_y - seat
    for lx in (x + 12, x + w - 34):
        rrect(ctx, lx, top + 30, 22, floor_y - top - 26, 5)
        fillstroke(ctx, WOOD2, 5)
    rrect(ctx, x, top + 24, w, 34, 8)
    fillstroke(ctx, WOOD, 6)
    rrect(ctx, x, top, w, 46, 16)
    fillstroke(ctx, col, 7)
    register_seat(ctx, x, x + w, top)
    rrect(ctx, x - 22, top - 160, 42, floor_y - top + 160, 12)
    fillstroke(ctx, WOOD, 7)
    if foot:
        rrect(ctx, x + w - 18, top - 40, 34, floor_y - top + 40, 10)
        fillstroke(ctx, WOOD, 7)
    return top


def sit_on_bed(ctx, t, ch, x, floor_y, w, col, sc=1.0, at=0.78, **kw):
    """Bed (headboard left) with `ch` sitting on the foot end, thighs on the mattress, feet on the floor."""
    seat = seat_h(ch, sc) - 6
    tall_bed(ctx, x, floor_y, w, col, seat, foot=False)
    rrect(ctx, x + 14, floor_y - seat - 48, 140, 52, 20)
    fillstroke(ctx, WHITE, 6)
    hx = x + w * at
    fig(ch, ctx, t, hx, floor_y, sc, 1, kw.pop("action", "idle"), seat=True, **kw)
    return hx


def lie_in_bed(ctx, t, ch, x, floor_y, w, col, sc=1.0, blanket=None, action="phone", tilt=0.10, **kw):
    """Bed seen from the side (headboard left). `ch` lies on his back on the mattress, head and shoulders
    propped on pillows, blanket over the legs and feet, phone held up over the face: how a real person
    lies in bed on the phone (owner, 13 Dec 2026)."""
    s = _s(ch, sc)
    seat = 110 * sc
    top = tall_bed(ctx, x, floor_y, w, col, seat)
    fx = x + w - 70                   # feet near the foot end
    L = 412 * s                       # feet to head centre along the body
    hx = fx - L * math.cos(tilt)      # head centre
    hy = top - 42 * s + 28 - L * math.sin(tilt)
    # pillows: a wedge from the mattress up under the shoulders and head
    rrect(ctx, x + 6, top - 70, hx - x + 150, 74, 30)
    fillstroke(ctx, hexc("E3E9F4"), 6)
    rrect(ctx, x + 14, hy + 30, hx - x + 70, top - hy - 60, 28)
    fillstroke(ctx, WHITE, 6)
    ctx.save()
    ctx.translate(fx, top - 42 * s + 30)
    ctx.rotate(-math.pi / 2 + tilt)
    ctx.scale(sc, sc)
    ch.draw(ctx, t, 0, 0, 1, action, **kw)
    ctx.restore()
    # blanket from the hips to past the feet, covering the toes
    bcol = blanket or mix(col, WHITE, 0.25)
    hip = 150 * s
    ctx.new_path()
    ctx.move_to(fx - hip - 40, top + 8)
    ctx.curve_to(fx - hip - 50, top - 80 * s, fx - 60, top - 100 * s, fx + 30, top - 96 * s)
    ctx.curve_to(fx + 60, top - 90 * s, fx + 60, top - 20, fx + 56, top + 44)
    ctx.line_to(fx - hip - 40, top + 44)
    ctx.close_path()
    fillstroke(ctx, bcol, 7)
    for k in range(3):
        xx = fx - hip + 30 + k * hip * 0.4
        line(ctx, [(xx, top - 50 * s), (xx + 24, top + 20)], 4, INK, 0.25)
    return top


def seat_chair(ctx, ch, x, floor_y, sc=1.0, facing=1, col=WOOD2):
    """A chair scaled so its seat is exactly under the hip of `ch` seated at (x, floor_y)."""
    k = (seat_h(ch, sc) - 4) / 96.0
    ctx.save()
    ctx.translate(x - facing * 6 * k, floor_y)
    ctx.scale(k, k)
    chair(ctx, 0, 0, facing, col)
    register_seat(ctx, -60, 60, -96)
    ctx.restore()


def at_laptop(ctx, t, ch, x, floor_y, sc=1.0, facing=1, screen=hexc("DDE8FF"), mouth="flat", look=None,
              desk=hexc("EAD7B5"), **kw):
    """`ch` on a chair at a desk, both hands on the laptop keyboard, typing (owner, 13 Dec 2026)."""
    seat_chair(ctx, ch, x, floor_y, sc, facing)
    hx, hy = hands_at(ch, x, floor_y, sc, facing, True)
    ls = 1.15 * sc
    top = hy + 10 * ls                       # keyboard under the fingers
    tx = hx + facing * 70 * ls               # laptop centre: hands on the near half of the keys
    # desk: top surface at the laptop base, legs to the floor
    w = 520 * sc
    dx = tx + facing * 60 * sc
    for lx in (dx - w / 2 + 30, dx + w / 2 - 50):
        rrect(ctx, lx, top, 20, floor_y - top, 5)
        fillstroke(ctx, WOOD2, 5)
    rrect(ctx, dx - w / 2, top, w, 26, 10)
    fillstroke(ctx, desk, 7)
    laptop(ctx, t, tx, top, ls, -facing, screen=screen)
    fig(ch, ctx, t, x, floor_y, sc, facing, "type", seat=True, mouth=mouth, look=look or (facing * 0.6, 0.4), **kw)
    # keys light up under the fingers
    for k in range(4):
        on = (int(t * 9) + k) % 4 == 0
        rrect(ctx, tx - facing * (50 - 26 * k) * ls - 8, top - 10 * ls, 16, 6, 2)
        rgba(ctx, SKYB if on else GREY, 0.9)
        ctx.fill()
    return tx, top


def sofa_for(ctx, ch, x, floor_y, w, col, sc=1.0):
    """A sofa whose seat cushion top is exactly at the seated hip height of `ch` (scale sc)."""
    sh = seat_h(ch, sc) - 6
    back = sh + 110
    rrect(ctx, x, floor_y - back, w, back - 40, 30)
    fillstroke(ctx, mix(col, INK, 0.15), 7)
    for lx in (x + 30, x + w - 52):
        rrect(ctx, lx, floor_y - 30, 22, 30, 5)
        fillstroke(ctx, WOOD2, 5)
    rrect(ctx, x + 14, floor_y - sh, w - 28, sh - 24, 20)
    fillstroke(ctx, col, 7)
    register_seat(ctx, x, x + w, floor_y - sh)
    rrect(ctx, x - 26, floor_y - sh - 36, 60, sh + 6, 22)
    fillstroke(ctx, col, 7)
    rrect(ctx, x + w - 34, floor_y - sh - 36, 60, sh + 6, 22)
    fillstroke(ctx, col, 7)


def name_tag(ctx, s, x, y, col=WHITE, size=40):
    w = 30 + size * 0.62 * len(s)
    rrect(ctx, x - w / 2, y - size * 0.9, w, size * 1.25, 12)
    fillstroke(ctx, col, 5)
    text(ctx, s, x, y, INK, align="center", face="Bebas Neue", size=size, bold=False)


def stool(ctx, ch, x, floor_y, sc=1.0):
    """A bar stool whose seat is right under the hip of `ch` seated at (x, floor_y); drawn before the figure."""
    top = floor_y - seat_h(ch, sc) + 10
    line(ctx, [(x, top + 10), (x, floor_y - 6)], 12, INK)
    line(ctx, [(x - 40, top + (floor_y - top) * 0.6), (x + 40, top + (floor_y - top) * 0.6)], 8, INK)
    ellipse(ctx, x, floor_y - 4, 52, 10)
    fillstroke(ctx, GREY, 5)
    ellipse(ctx, x, top, 62, 16)
    fillstroke(ctx, CORAL, 6)
    register_seat(ctx, x - 62, x + 62, top)


def survey_card(ctx, t, x, y, head, rows, col=NAVY, w=900, at=0.3):
    card(ctx, x, y, w, 140 + 90 * len(rows), WHITE, 30)
    top = y - (140 + 90 * len(rows)) / 2
    rrect(ctx, x - w / 2, top, w, 110, 30)
    fillstroke(ctx, col, 7)
    text(ctx, head, x, top + 80, WHITE, align="center", face="Bebas Neue", size=72, bold=False)
    for i, r in enumerate(rows):
        a = k_(t, at + 0.35 * i, 0.3)
        text(ctx, r, x - w / 2 + 60, top + 190 + 90 * i, INK, a=a, face="Fredoka", size=50)


def people_grid(ctx, t, n, on, cols=(CORAL, SKYB), x0=360, y0=470, gx=150, gy=300, per=8, s=1.0, at=0.2, offc=GREY):
    """A grid of pictogram people; the first `on` light up one by one."""
    for i in range(n):
        r, c = divmod(i, per)
        lit = i < on and t > at + 0.12 * i
        mini(ctx, x0 + c * gx, y0 + r * gy, s, cols[i % len(cols)] if lit else offc, True,
             1 if lit else 0, 1.0, t, i)


def big_frac(ctx, t, a_, b_, x, y, col=CORAL, at=0.2, size=300):
    big(ctx, t, f"{a_} IN {b_}", x, y, size, col, at)


def price_tag(ctx, x, y, s, txt, rot=-0.1, col=GOLD, a=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    ctx.new_path()
    ctx.move_to(-150, -60)
    ctx.line_to(110, -60)
    ctx.line_to(160, 0)
    ctx.line_to(110, 60)
    ctx.line_to(-150, 60)
    ctx.close_path()
    fillstroke(ctx, col, 7, a)
    circle(ctx, 110, 0, 12)
    fillstroke(ctx, WHITE, 4, a)
    text(ctx, txt, -20, 26, INK, a=a, align="center", face="Bebas Neue", size=76, bold=False)
    ctx.restore()


def receipt(ctx, t, x, y, rows, at=0.2, s=1.0, rot=0.04):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot + 0.01 * math.sin(t))
    ctx.scale(s, s)
    h = 120 + 80 * len(rows)
    g = ease_out(clamp((t - at) / 0.9))
    rrect(ctx, -230, -h / 2, 460, h * max(g, 0.05), 8)
    fillstroke(ctx, WHITE, 6)
    for i, (k, v) in enumerate(rows):
        if g * h < 90 + 80 * i:
            break
        text(ctx, k, -190, -h / 2 + 90 + 80 * i, INK, face="Fredoka", size=40)
        text(ctx, v, 190, -h / 2 + 90 + 80 * i, INK, align="right", face="Bebas Neue", size=56, bold=False)
    ctx.restore()


def wall_between(ctx, x, top=0, bot=H, thin=40, col=hexc("D8C4A6")):
    rrect(ctx, x - thin / 2, top - 20, thin, bot - top + 40, 4)
    fillstroke(ctx, col, 7)


def clock(ctx, t, x, y, r, hh, mm, spin=0.0, col=WHITE):
    circle(ctx, x, y, r)
    fillstroke(ctx, col, 8)
    for k in range(12):
        an = k * TAU / 12
        line(ctx, [(x + r * 0.82 * math.cos(an), y + r * 0.82 * math.sin(an)),
                   (x + r * 0.92 * math.cos(an), y + r * 0.92 * math.sin(an))], 5, INK)
    am = -math.pi / 2 + TAU * (mm / 60) + spin * t
    ah = -math.pi / 2 + TAU * ((hh % 12) / 12 + mm / 720) + spin * t / 12
    line(ctx, [(x, y), (x + r * 0.5 * math.cos(ah), y + r * 0.5 * math.sin(ah))], 12, INK)
    line(ctx, [(x, y), (x + r * 0.75 * math.cos(am), y + r * 0.75 * math.sin(am))], 8, INK)


def door(ctx, x, y, w, h, col, open_k=0.0, light=GOLD):
    """A door seen from the front; open_k swings it to show light."""
    rrect(ctx, x - w / 2 - 20, y - h - 20, w + 40, h + 20, 10)
    fillstroke(ctx, mix(col, INK, 0.3), 7)
    if open_k > 0:
        rrect(ctx, x - w / 2, y - h, w, h, 6)
        rgba(ctx, light)
        ctx.fill()
        glowc(ctx, x, y - h / 2, w, light, 0.4 * open_k)
    ww = w * (1 - 0.8 * open_k)
    rrect(ctx, x - w / 2, y - h, ww, h, 6)
    fillstroke(ctx, col, 7)
    circle(ctx, x - w / 2 + ww - 26, y - h / 2, 12)
    fillstroke(ctx, GOLD, 4)


def heart_row(ctx, t, n, x0, y, gap, filled, col=CORAL, s=0.9, at=0.2):
    for k in range(n):
        heart(ctx, x0 + k * gap, y + 6 * math.sin(t * 2 + k), s * pop(t, at + 0.08 * k), col if k < filled else hexc("D8D2E6"))


def thought(ctx, t, x, y, w, h, s, col=WHITE, a=1.0, size=52, ink=INK, tail=(-1, 1)):
    rrect(ctx, x - w / 2, y - h / 2, w, h, h / 2)
    fillstroke(ctx, col, 6, a)
    for k, r in enumerate((22, 14, 9)):
        circle(ctx, x + tail[0] * (w / 3 + 30 * k), y + h / 2 + 30 + 34 * k * tail[1], r)
        fillstroke(ctx, col, 5, a)
    label(ctx, s, x, y + size * 0.35, size, ink, shadow=False, a=a)


def box_walls(ctx, t, x, y, w, h, labels, at=0.0, cols=(GOLD, SKYB, CORAL, PINK)):
    """The box metaphor: four labelled walls closing around a small Dan."""
    g = ease_out(clamp((t - at) / 1.2))
    sides = [(x - w / 2 - 300 * (1 - g), y - h, 40, h, labels[0], cols[0], -1),
             (x + w / 2 - 40 + 300 * (1 - g), y - h, 40, h, labels[1], cols[1], 1),
             (x - w / 2, y - h - 200 * (1 - g), w, 40, labels[2], cols[2], 0),
             (x - w / 2, y + 200 * (1 - g), w, 40, labels[3], cols[3], 0)]
    for bx, by, bw, bh, lab, c, side in sides:
        rrect(ctx, bx, by, bw, bh, 10)
        fillstroke(ctx, c, 7)
        if side == 0:
            label(ctx, lab, bx + bw / 2, by + (-24 if by < y - h / 2 else 100), 58, WHITE, face="Bebas Neue", bold=False)
        else:
            label(ctx, lab, bx + bw / 2 + side * 120, by + bh / 2, 58, WHITE, face="Bebas Neue", bold=False)


# ======================================================================== A  cold open
@shot("a0")
def a0(ctx, t, d):
    # = thumbnail E: Maya big in front, Dan small behind, smiling at his phone. Her text goes out.
    grad(ctx, hexc("FF9E7A"), hexc("C23F6A"))
    glowc(ctx, 1300, 520, 650, hexc("FFE0C2"), 0.4)
    with cam(ctx, t, d, 1.0, 1.05, (960, 560), (940, 540)):
        fig(DAN, ctx, t, 1500, 1060, 0.85, -1, "phone", look=(-1, 0.4), mouth="grin", blush=0.6, prop="phone",
            glow=PINKL)
        heart(ctx, 1420, 520 + 10 * math.sin(t * 2), 0.7, PINK, lw=5)
        fig(MAYA, ctx, t, 560, 1760, 2.4, 1, "phone", look=(0.6, 0.6), mouth="smile", prop="phone")
    label(ctx, "FRIDAY · 9:00 PM", 1460, 150, 80, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.2))


@shot("a0", 1)
def a0b(ctx, t, d):
    # close on Maya's phone: she types and sends the message, a little smile
    grad(ctx, FLATW, hexc("3A2A50"))
    fig(MAYA, ctx, t, 520, 1500, 1.9, 1, "phone", look=(1, 0.4), mouth="smile", prop="phone", glow=hexc("F4F1FF"))
    phone(ctx, 1320, 540, 1.0, 0.05, screen=hexc("F4F1FF"))
    with screen_clip(ctx, 1320, 540, 1.0, 0.05):
        rrect(ctx, -150, -316, 300, 96, 0)
        rgba(ctx, hexc("7C6CF0"))
        ctx.fill()
        text(ctx, "Dan", -62, -250, WHITE, face="Fredoka", size=30)
        msg = "want to grab a drink?"
        n = int(clamp(t / max(d * 0.6, 0.1)) * len(msg))
        y0 = 160 - 330 * ease_out(clamp((t - d * 0.7) / 0.4))
        rrect(ctx, -140, y0, 280, 64, 22)
        fillstroke(ctx, hexc("C9F2DF"), 4)
        text(ctx, msg[:n], -125, y0 + 42, INK, face="Fredoka", size=24)


@shot("a1")
def a1(ctx, t, d):
    # Dan in his bedroom reads Maya's text and smiles
    with cam(ctx, t, d, 1.04, 1.0, (960, 540), (960, 540)):
        dan_room(ctx, t)
        lie_in_bed(ctx, t, DAN, 300, 880, 820, BLUE, 1.0, look=(0.6, -0.2), mouth="smile", prop="phone",
                   glow=hexc("C9F2DF"))
    chat(ctx, t, 1500, 560, 0.85, 0.05, [(-1, "want to grab a drink?")], "maya", at=0.3)


@shot("a2")
def a2(ctx, t, d):
    # he swipes to the other chat: dark screen, pink glow, it is always awake
    grad(ctx, NIGHT, AIBG)
    glowc(ctx, 960, 560, 700, PINK, 0.3)
    chat(ctx, t, 960, 560, 1.15, -0.03, [(-1, "hey you :)"), (1, "long day"), (-1, "tell me all"),
                                          (-1, "i'm always here")], "ai", at=0.2, step=0.7, top="Companion")
    for k in range(5):
        heart(ctx, 400 + 260 * k, 950 - ((t * 120 + k * 90) % 700), 0.5 + 0.1 * (k % 2), PINKL, a=0.6)


@shot("a3")
def a3(ctx, t, d):
    # the reveal: the chat logo is an app icon
    bokeh(ctx, t, hexc("3B2F73"), hexc("17142E"), 7, col=PINKL, a=0.15)
    s = pop(t, 0.1, 0.4)
    ctx.save()
    ctx.translate(960, 480)
    ctx.scale(s, s)
    rrect(ctx, -170, -170, 340, 340, 80)
    fillstroke(ctx, PINK, 10)
    heart(ctx, 0, 10, 2.2, WHITE, lw=8)
    ctx.restore()
    label(ctx, "IT'S AN APP.", 960, 860, 120, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.4))


@shot("a4")
def a4(ctx, t, d):
    # Maya on her sofa, waiting; the clock ticks ten minutes
    with cam(ctx, t, d, 1.0, 1.05, (960, 540), (900, 560)):
        maya_flat(ctx, t)
        sofa_for(ctx, MAYA, 620, 880, 560, TEAL)
        fig(MAYA, ctx, t, 900, 880, 1.0, 1, "phone", look=(0.3, 0.6), mouth="flat", prop="phone", seat=True)
    clock(ctx, t, 1600, 250, 110, 9, 0 + 10 * clamp(t / max(d, 0.1)))


@shot("a4", 1)
def a4b(ctx, t, d):
    # from above: the phone turns face down on the table; only a thin glow leaks round its edge; the lamp clicks off
    rrect(ctx, -100, -100, W + 200, H + 200, 0)
    rgba(ctx, hexc("9C6B48"))
    ctx.fill()
    for k in range(9):
        line(ctx, [(-100, 60 + k * 130), (W + 100, 90 + k * 130)], 4, hexc("8A5C3C"))
    g = ease_in_out(clamp((t - 0.2) / 0.6))
    ctx.save()
    ctx.translate(960, 540)
    ctx.rotate(0.12)
    ctx.scale(1.0, max(0.05, abs(1 - 2 * g)))
    if g < 0.5:
        rrect(ctx, -170, -340, 340, 680, 46)
        fillstroke(ctx, INK, 10)
        rrect(ctx, -150, -316, 300, 632, 30)
        rgba(ctx, hexc("F4F1FF"))
        ctx.fill()
        text(ctx, "Dan", 0, -200, INK, align="center", face="Fredoka", size=40)
        text(ctx, "seen 9:01", 0, 200, GREY, align="center", face="Fredoka", size=34)
    else:
        glowc(ctx, 0, 0, 260, hexc("F4F1FF"), 0.35 * (1 - k_(t, 1.4, 1.0)))
        rrect(ctx, -170, -340, 340, 680, 46)
        fillstroke(ctx, hexc("3A3550"), 10)
        circle(ctx, -90, -260, 34)
        fillstroke(ctx, INK, 6)
    ctx.restore()
    if t > d * 0.65:
        ctx.rectangle(-100, -100, W + 200, H + 200)
        rgba(ctx, NIGHT, 0.55 * k_(t, d * 0.65, 0.5))
        ctx.fill()


@shot("a5")
def a5(ctx, t, d):
    # one Friday becomes a city of lit windows, each with one person on a phone
    night_sky(ctx, t)
    with cam(ctx, t, d, 1.4, 1.0, (960, 560), (960, 540)):
        rnd = random.Random(3)
        for r_ in range(5):
            for c in range(11):
                x, y = 80 + c * 165, 120 + r_ * 170
                rrect(ctx, x, y, 130, 130, 8)
                fillstroke(ctx, hexc("FFE6A8") if rnd.random() < 0.9 else hexc("4A4F7A"), 5)
                circle(ctx, x + 65, y + 90, 16)
                rgba(ctx, INK, 0.7)
                ctx.fill()
                rrect(ctx, x + 80, y + 70 + 2 * math.sin(t * 3 + c), 16, 26, 4)
                rgba(ctx, PINK if (r_ + c) % 3 == 0 else SKYB)
                ctx.fill()


@shot("a5", 1)
def a5b(ctx, t, d):
    # a counter spins up: millions
    bokeh(ctx, t, NIGHT2, NIGHT, 4, col=PINKL, a=0.2)
    v = count(t, 0.1, max(d * 0.7, 0.2), 1, 5_000_000)
    big(ctx, t, f"{int(v):,}", 960, 560, 230, GOLD, 0.05)
    label(ctx, "FRIDAYS", 960, 760, 90, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.3))


@shot("a6")
def a6(ctx, t, d):
    # one in four: four pictograms, one goes grey, with an empty calendar year
    grad(ctx, LIGHT, LIGHT2)
    for k in range(4):
        grey = k == 3 and t > 0.6
        mini(ctx, 420 + k * 220, 760, 2.0, GREY if grey else (CORAL, SKYB, MINT, GOLD)[k], True, 0 if grey else 1, 1.0, t, k)
    big(ctx, t, "1 IN 4", 1450, 560, 240, CORAL, 0.3)
    label(ctx, "UNDER 30 · NO SEX LAST YEAR", 960, 980, 64, INK, shadow=False, a=k_(t, 0.5))


@shot("a6", 1)
def a6b(ctx, t, d):
    # doubled since 2010: two bars, the second grows to twice the first
    grad(ctx, hexc("EAF4FF"), hexc("D2E6FF"))
    bars(ctx, t, [12, 24], 560, 860, 800, 560, [SKYB, CORAL], ["2010", "2024"], at=0.1, gap=200, vmax=30)
    stamp(ctx, t, "x2", 1600, 300, d * 0.55, CORAL, 150)


@shot("a7")
def a7(ctx, t, d):
    # the explanation everyone repeats: a megaphone crowd of headlines
    bokeh(ctx, t, hexc("FFD6E0"), hexc("FFB8C8"), 8)
    headline(ctx, t, "IT'S THE PORN", 960, 300, -0.04, 0.2, d, 1100)
    headline(ctx, t, "SCREENS RUINED A GENERATION", 900, 560, 0.03, 0.6, d, 1300, tag="VIRAL")
    headline(ctx, t, "BLAME THE INTERNET", 1020, 820, -0.02, 1.0, d, 1100, tag="HOT TAKE")


@shot("a8")
def a8(ctx, t, d):
    # the story goes: a young man glued to a glowing laptop, cobwebs on the front door
    grad(ctx, hexc("2E2A5C"), NIGHT)
    door(ctx, 1500, 900, 300, 600, WOOD)
    for k in range(4):
        line(ctx, [(1350, 300 + k * 40), (1650, 300 + k * 30)], 3, WHITE, 0.4)
    ctx.rectangle(-100, 900, W + 200, 300)
    rgba(ctx, hexc("1A1836"))
    ctx.fill()
    at_laptop(ctx, t, DAN_S, 520, 900, 1.6, 1, screen=hexc("6EC1FF"), mouth="oh", look=(1, 0.3))
    glowc(ctx, 860, 560, 300, SKYB, 0.4)
    label(ctx, "the story goes...", 960, 140, 70, WHITE, a=k_(t, 0.2))


@shot("a8", 1)
def a8b(ctx, t, d):
    # fantasy on the screen vs reality outside: two frames, the screen one glows, the real one is dusty
    grad(ctx, LIGHT, LIGHT2)
    card(ctx, 560, 520, 620, 460, hexc("B8E6FF"), 26)
    for k in range(6):
        heart(ctx, 400 + 60 * k, 520 + 40 * math.sin(t * 2 + k), 0.6, PINK)
    label(ctx, "SCREEN", 560, 850, 80, INK, face="Bebas Neue", bold=False, shadow=False)
    card(ctx, 1360, 520, 620, 460, hexc("D8D2C4"), 26)
    fig(DAN_S, ctx, t, 1300, 720, 0.9, 1, "idle", look=(1, 0), mouth="flat")
    fig(MAYA_S, ctx, t, 1460, 720, 0.9, -1, "idle", look=(-1, 0), mouth="flat")
    label(ctx, "REALITY", 1360, 850, 80, INK, face="Bebas Neue", bold=False, shadow=False)
    label(ctx, "?", 1380, 380, 120, GREY, shadow=False, a=k_(t, 0.6))


@shot("a9")
def a9(ctx, t, d):
    # the neat story, as a tidy box; a red stamp: NOT SUPPORTED
    grad(ctx, hexc("EAF4FF"), hexc("D2E6FF"))
    card(ctx, 960, 520, 900, 380, WHITE, 30, rot=-0.02)
    label(ctx, "\"It's the porn.\"", 960, 520, 100, INK, shadow=False)
    stamp(ctx, t, "THE DATA SAYS NO", 960, 640, d * 0.45, CORAL, 110, rot=-0.08)


@shot("a10")
def a10(ctx, t, d):
    # the map of the episode: four doors along a corridor, labelled
    grad(ctx, hexc("FFE8CC"), hexc("F7D2A8"))
    labels = [("MONEY", GOLD), ("THE BEDROOM", SKYB), ("THE FEAR", CORAL), ("THE NEW PLAYER", PINK)]
    for k, (lab, c) in enumerate(labels):
        a = k_(t, 0.2 + 0.5 * k, 0.3)
        x = 300 + k * 440
        door(ctx, x, 900, 240, 460, mix(c, WHITE, 0.2), open_k=0.0)
        label(ctx, lab, x, 330, 56, INK, face="Bebas Neue", bold=False, shadow=False, a=a)
    title(ctx, t, "THE NEXT 10 MINUTES", 960, 150, 90, INK, at=0.1)


@shot("a10", 1)
def a10b(ctx, t, d):
    # Dan and Maya walk past the four icons, as a little road map
    grad(ctx, hexc("D9F2FF"), hexc("F4FBFF"))
    ctx.rectangle(-100, 860, W + 200, 300)
    rgba(ctx, hexc("BFE3C0"))
    ctx.fill()
    line(ctx, [(-100, 860), (W + 100, 860)], 8, INK)
    for k, (c, sym) in enumerate(((GOLD, "$"), (SKYB, "BED"), (CORAL, "!"), (PINK, "AI"))):
        x = 330 + k * 420
        line(ctx, [(x, 330), (x, 860)], 10, INK)
        rrect(ctx, x - 90, 150, 180, 180, 40)
        fillstroke(ctx, c, 7)
        big(ctx, 1.0, sym, x, 280, 96 if len(sym) < 3 else 70, WHITE)
    walk(DAN_S, ctx, t, d, 360, 960, 860, mouth="talk", talk=0.6)
    walk(MAYA_S, ctx, t, d, 120, 700, 860, mouth="smile")


@shot("a11")
def a11(ctx, t, d):
    # but first: a myth label on a dusty old poster
    grad(ctx, hexc("3B2F73"), hexc("17142E"))
    card(ctx, 960, 520, 820, 560, PAPER, 16, rot=0.02)
    label(ctx, "THE MYTH", 960, 470, 150, CORAL, face="Bebas Neue", bold=False, shadow=False)
    label(ctx, "everyone repeats it", 960, 600, 56, INK, shadow=False, a=k_(t, 0.3))
    spotlight(ctx, 960, 900, 600, (960, -100), CREAM, 0.18)


# ======================================================================== B  the myth
@shot("b1")
def b1(ctx, t, d):
    # two researchers at a desk with a giant stack of survey years
    grad(ctx, hexc("EAF4FF"), hexc("D2E6FF"))
    ctx.rectangle(-100, 900, W + 200, 300)
    rgba(ctx, hexc("B9C9E8"))
    ctx.fill()
    for k in range(10):
        a = k_(t, 0.1 + 0.12 * k, 0.25)
        rrect(ctx, 820, 840 - k * 56, 300, 50, 8)
        fillstroke(ctx, (WHITE, PAPER)[k % 2], 5, a)
    fig(PROF, ctx, t, 540, 900, 1.0, 1, "read", look=(1, 0.2), mouth="talk", talk=0.5, prop="book")
    fig(PROF2, ctx, t, 1420, 900, 1.0, -1, "point", look=(-1, -0.3), mouth="oh")
    chapter(ctx, t, d, 1, "THE MYTH", CORAL)


@shot("b1", 1)
def b1b(ctx, t, d):
    # twenty years of survey covers flip past
    bokeh(ctx, t, hexc("CFE8FF"), hexc("EAF4FF"), 4, col=WHITE, a=0.4)
    yrs = [2000, 2004, 2008, 2012, 2016, 2018]
    k = int(clamp(t / max(d * 0.8, 0.1)) * (len(yrs) - 1) + 0.0001)
    for j in range(3):
        card(ctx, 960 + 30 * (2 - j), 540 - 20 * (2 - j), 700, 440, (PAPER, WHITE, WHITE)[j], 24)
    label(ctx, "GENERAL SOCIAL SURVEY", 990, 420, 64, NAVY, face="Bebas Neue", bold=False, shadow=False)
    big(ctx, t, str(yrs[k]), 990, 640, 200, GOLD, 0.0)


@shot("b2")
def b2(ctx, t, d):
    # one of the longest-running surveys: a long ribbon timeline from 1972
    grad(ctx, LIGHT, LIGHT2)
    g = ease_out(clamp(t / max(d * 0.7, 0.1)))
    line(ctx, [(160, 560), (160 + 1600 * g, 560)], 22, NAVY)
    for k, y in enumerate((1972, 1990, 2010, 2024)):
        x = 160 + 1600 * k / 3
        if x <= 160 + 1600 * g + 1:
            circle(ctx, x, 560, 30)
            fillstroke(ctx, GOLD, 6)
            label(ctx, str(y), x, 680, 64, INK, face="Bebas Neue", bold=False, shadow=False)
    title(ctx, t, "SINCE 1972", 960, 300, 110, NAVY, at=0.2)


@shot("b2", 1)
def b2b(ctx, t, d):
    # thousands answer the same questions: rows of pictograms with clipboards ticking
    grad(ctx, hexc("EAF4FF"), hexc("FFFFFF"))
    for r in range(3):
        for c in range(10):
            i = r * 10 + c
            x, y = 230 + c * 160, 400 + r * 260
            mini(ctx, x, y, 1.0, (CORAL, SKYB, MINT, GOLD)[i % 4], True, 1, 1.0, t, i)
            if t > 0.2 + 0.04 * i:
                line(ctx, [(x + 34, y - 130), (x + 48, y - 114), (x + 74, y - 150)], 8, MINT)
    title(ctx, t, "SAME QUESTIONS, EVERY FEW YEARS", 960, 170, 80, NAVY, at=0.1)


@shot("b3")
def b3(ctx, t, d):
    # young men 18-24: a row of five pictograms
    grad(ctx, hexc("E3F0FF"), hexc("C9DDF8"))
    for k in range(5):
        mini(ctx, 520 + k * 220, 760, 1.9, SKYB, True, 1, 1.0, t, k)
    label(ctx, "MEN · 18 TO 24", 960, 260, 100, NAVY, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.2))


@shot("b3", 1)
def b3b(ctx, t, d):
    # about one in five: one of five greys out
    grad(ctx, hexc("F0F6FF"), hexc("DCE8FA"))
    for k in range(5):
        g = k == 0 and t > 0.4
        mini(ctx, 520 + k * 220, 760, 1.9, GREY if g else SKYB, True, 0 if g else 1, 1.0, t, k)
    big(ctx, t, "1 IN 5", 960, 300, 170, NAVY, 0.3)
    label(ctx, "EARLY 2000s", 960, 980, 60, INK, shadow=False)


@shot("b3", 2)
def b3c(ctx, t, d):
    # almost one in three: a ring fills to 31%
    grad(ctx, hexc("FFE9E0"), hexc("FFD2C2"))
    ring(ctx, t, 640, 540, 250, 0.309, CORAL, at=0.1)
    big(ctx, t, "31%", 640, 610, 170, INK, 0.3)
    label(ctx, "almost", 1340, 420, 80, INK, shadow=False, a=k_(t, 0.3))
    big(ctx, t, "1 IN 3", 1340, 620, 220, CORAL, 0.5)
    label(ctx, "BY 2018", 1340, 780, 70, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.7))


@shot("b4")
def b4(ctx, t, d):
    # the researchers test the internet's suspect: a magnifier over a file labelled PORN?
    grad(ctx, hexc("2E2A5C"), NIGHT)
    card(ctx, 960, 560, 700, 460, PAPER, 18, rot=-0.03)
    label(ctx, "SUSPECT:", 960, 440, 70, INK, face="Bebas Neue", bold=False, shadow=False)
    label(ctx, "PORN?", 960, 600, 150, CORAL, face="Bebas Neue", bold=False, shadow=False)
    mx = 760 + 380 * (0.5 + 0.5 * math.sin(t * 1.4))
    circle(ctx, mx, 560, 120)
    ctx.set_line_width(16)
    rgba(ctx, INK)
    ctx.stroke()
    line(ctx, [(mx + 85, 645), (mx + 200, 760)], 26, INK)
    title(ctx, t, "CHECKING WHAT THE INTERNET BLAMES", 960, 160, 70, WHITE, at=0.2)


@shot("b5")
def b5(ctx, t, d):
    # the result: the arrow points the other way
    grad(ctx, hexc("E8FFF4"), hexc("CFF5E3"))
    fig(PROF, ctx, t, 420, 1040, 1.1, 1, "shrug", look=(1, -0.2), mouth="oh", brow="up")
    g = ease_in_out(clamp((t - 0.2) / 0.9))
    an = math.pi * g
    ctx.save()
    ctx.translate(1150, 540)
    ctx.rotate(-math.pi / 2 + an)
    line(ctx, [(0, 0), (0, -260)], 40, INK)
    line(ctx, [(0, 0), (0, -260)], 26, MINT)
    ctx.new_path()
    ctx.move_to(-60, -240)
    ctx.line_to(0, -330)
    ctx.line_to(60, -240)
    ctx.close_path()
    fillstroke(ctx, MINT, 7)
    ctx.restore()
    label(ctx, "THE OPPOSITE", 1150, 960, 110, TEAL, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.9))


@shot("b5", 1)
def b5b(ctx, t, d):
    # two groups: porn users, non-users; the 'dry spell' bar is SHORTER for users
    grad(ctx, LIGHT, LIGHT2)
    bars(ctx, t, [20, 40], 560, 860, 800, 520, [MINT, GREY], ["WATCHED", "DIDN'T"], at=0.1, gap=200, unit="", vmax=50,
         size=1)
    label(ctx, "less likely to be in a dry spell", 960, 200, 64, INK, shadow=False, a=k_(t, 0.4))
    label(ctx, "(relative odds, men 18–24)", 960, 990, 44, GREY, shadow=False, a=k_(t, 0.6))


@shot("b6")
def b6(ctx, t, d):
    # the paper: a printed page, a highlighter crosses the key sentence
    grad(ctx, hexc("EAF4FF"), hexc("D2E6FF"))
    card(ctx, 960, 540, 1000, 700, WHITE, 16, rot=-0.01)
    for k in range(8):
        line(ctx, [(560, 300 + 60 * k), (1360 - 80 * (k % 3), 300 + 60 * k)], 10, hexc("D9D6E6"))
    g = ease_out(clamp((t - 0.3) / 0.9))
    rrect(ctx, 540, 560, 840 * g, 70, 10)
    rgba(ctx, GOLD, 0.6)
    ctx.fill()
    label(ctx, "not supported by the data", 960, 615, 56, INK, shadow=False, a=k_(t, 0.5))


@shot("b6", 1)
def b6b(ctx, t, d):
    # the porn theory card is crossed out on a corkboard
    grad(ctx, hexc("C99A6B"), hexc("B5865A"))
    for k, (x, y, s_) in enumerate(((520, 380, "SCREENS"), (1400, 360, "LAZY"), (960, 640, "PORN"))):
        card(ctx, x, y, 460, 220, PAPER, 10, rot=0.05 * (k - 1))
        label(ctx, s_, x, y + 30, 90, INK, face="Bebas Neue", bold=False, shadow=False)
        circle(ctx, x, y - 100, 14)
        fillstroke(ctx, CORAL, 4)
    g = ease_out(clamp((t - 0.3) / 0.6))
    line(ctx, [(760, 560), (760 + 400 * g, 720 * 1 - 0 * g)], 18, CORAL)
    line(ctx, [(1160, 560), (1160 - 400 * g, 560 + 160 * g)], 18, CORAL)


@shot("b7")
def b7(ctx, t, d):
    # not harmless, just not the answer: a balance scale, tipping gently, not tipping over
    grad(ctx, LIGHT, LIGHT2)
    an = 0.12 * math.sin(t * 1.3)
    line(ctx, [(960, 300), (960, 860)], 18, INK)
    ctx.save()
    ctx.translate(960, 320)
    ctx.rotate(an)
    line(ctx, [(-420, 0), (420, 0)], 16, INK)
    for sx, lab, c in ((-420, "NOT HARMLESS", CORAL), (420, "NOT THE ANSWER", SKYB)):
        line(ctx, [(sx, 0), (sx, 200)], 6, INK)
        ellipse(ctx, sx, 220, 160, 30)
        fillstroke(ctx, c, 6)
        text(ctx, lab, sx, 300, INK, align="center", face="Bebas Neue", size=56, bold=False)
    ctx.restore()
    rrect(ctx, 840, 860, 240, 40, 10)
    fillstroke(ctx, WOOD, 6)


@shot("b7", 1)
def b7c1(ctx, t, d):
    # the question mark stays: a big ? lingers over an empty chair
    grad(ctx, hexc("EAE4FF"), hexc("D9CCF2"))
    chair(ctx, 960, 900, 1, WOOD2)
    big(ctx, t, "?", 960, 520, 300, PLUM, 0.1)
    label(ctx, "so what IS the answer?", 960, 1000, 60, INK, shadow=False, a=k_(t, 0.3))


@shot("b7b")
def b7b0(ctx, t, d):
    # all adults: 1990, more than half had sex weekly: a calendar week with a heart
    grad(ctx, hexc("FFF3D6"), hexc("FFE2B0"))
    calendar(ctx, 560, 540, 1990, 1.4, GOLD)
    heart_row(ctx, t, 10, 980, 560, 80, 5, CORAL, 0.8)
    label(ctx, "MORE THAN HALF · WEEKLY", 1340, 380, 64, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.3))
    label(ctx, "ALL U.S. ADULTS", 960, 960, 60, INK, shadow=False, a=k_(t, 0.5))


@shot("b7b", 1)
def b7b1(ctx, t, d):
    # by 2024: just over a third
    grad(ctx, hexc("EAF4FF"), hexc("D2E6FF"))
    calendar(ctx, 560, 540, 2024, 1.4, SKYB)
    heart_row(ctx, t, 10, 980, 560, 80, 4, CORAL, 0.8)
    label(ctx, "JUST OVER A THIRD", 1340, 380, 64, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.3))


@shot("b7b", 2)
def b7b2(ctx, t, d):
    # a slope from 1990 to 2024 going down for everyone
    grad(ctx, LIGHT, LIGHT2)
    pts = [(0, 55), (1, 52), (2, 49), (3, 46), (4, 43), (5, 40), (6, 37)]
    end = graph_line(ctx, t, pts, 260, 820, 1400, 500, CORAL, 0.1, d * 0.6, vmin=30, vmax=60)
    line(ctx, [(240, 830), (1700, 830)], 8, INK)
    label(ctx, "1990", 260, 900, 56, INK, face="Bebas Neue", bold=False, shadow=False)
    label(ctx, "2024", 1660, 900, 56, INK, face="Bebas Neue", bold=False, shadow=False)
    title(ctx, t, "WEEKLY OR MORE · ALL ADULTS", 960, 160, 80, NAVY, at=0.2)


@shot("b7c")
def b7c(ctx, t, d):
    # steepest for the youngest: age bars, the youngest falls the most
    grad(ctx, hexc("FFE9E0"), hexc("FFD2C2"))
    bars(ctx, t, [55, 30, 20, 12], 380, 860, 1160, 520, [CORAL, GOLD, SKYB, MINT],
         ["18–29", "30s", "40s", "50+"], at=0.1, gap=70, unit="", vmax=60, size=1)
    title(ctx, t, "WHO DROPPED THE MOST", 960, 160, 90, INK, at=0.1)


@shot("b7c", 1)
def b7c2(ctx, t, d):
    # let's follow two of them: spotlight finds Dan and Maya in a crowd
    grad(ctx, hexc("2E2A5C"), NIGHT)
    for k, ch in enumerate(FRIENDS):
        fig(ch, ctx, t, (180, 400, 620, 1300, 1520, 1740)[k], 1000, 1.25, 1 if k % 2 else -1,
            "idle", look=(0, 0), mouth="smile")
    spotlight(ctx, 820, 1000, 260, (820, -60), CREAM, 0.25)
    spotlight(ctx, 1100, 1000, 260, (1100, -60), CREAM, 0.25)
    fig(DAN, ctx, t, 820, 1000, 1.0, 1, "wave", look=(1, 0), mouth="grin")
    fig(MAYA, ctx, t, 1100, 1000, 1.0, -1, "idle", look=(-1, 0), mouth="smirk")


@shot("b8")
def b8(ctx, t, d):
    # the stereotype breaks: a cardboard sign 'THEY DON'T CARE' snaps in half
    grad(ctx, hexc("FFE8CC"), hexc("F7D2A8"))
    g = ease_in_out(clamp((t - 0.3) / 0.5))
    for side in (-1, 1):
        ctx.save()
        ctx.translate(960 + side * 40 * g, 520 + 60 * g)
        ctx.rotate(side * 0.25 * g)
        rrect(ctx, -460 if side < 0 else 0, -150, 460, 300, 14)
        fillstroke(ctx, hexc("D9B98F"), 8)
        text(ctx, "THEY DON'T" if side < 0 else "WANT IT", -230 if side < 0 else 230, 40, INK, align="center",
             face="Bebas Neue", size=110, bold=False)
        ctx.restore()
    label(ctx, "the stereotype", 960, 920, 64, INK, shadow=False)


@shot("b8", 1)
def b8b(ctx, t, d):
    # Gen Z still wants it: Dan and Maya each thinking of the other, hearts in their thought bubbles
    grad(ctx, hexc("FFE3EC"), hexc("FFC9DA"))
    fig(DAN, ctx, t, 520, 1240, 1.6, 1, "chin", look=(1, -0.4), mouth="smile", blush=0.5)
    fig(MAYA, ctx, t, 1400, 1240, 1.6, -1, "chin", look=(-1, -0.4), mouth="smile", blush=0.4)
    for x in (760, 1160):
        circle(ctx, x, 250, 90)
        fillstroke(ctx, WHITE, 6)
        heart(ctx, x, 260, 0.9 * pop(t, 0.3), CORAL)
    label(ctx, "STILL WANTS IT", 960, 520, 90, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.5))


@shot("b9")
def b9(ctx, t, d):
    # a 2026 survey card arrives
    bokeh(ctx, t, hexc("FFE3EC"), hexc("FFF4F8"), 5)
    survey_card(ctx, t, 960, 560, "2026 GEN Z SURVEY", ["2,373 adults", "aged 18 to 29", "across the U.S."], PLUM)


@shot("b9", 1)
def b9b(ctx, t, d):
    # two thousand pictograms fill a map outline
    grad(ctx, hexc("EAF4FF"), hexc("D2E6FF"))
    rnd = random.Random(9)
    rrect(ctx, 260, 260, 1400, 600, 120)
    fillstroke(ctx, hexc("BFE3C0"), 8)
    for i in range(120):
        x, y = 320 + rnd.random() * 1280, 330 + rnd.random() * 480
        if t > 0.1 + i * 0.01:
            circle(ctx, x, y, 12)
            fillstroke(ctx, (CORAL, SKYB, GOLD, PLUM)[i % 4], 3)
    label(ctx, "18–29", 960, 980, 80, INK, face="Bebas Neue", bold=False, shadow=False)


@shot("b10")
def b10(ctx, t, d):
    # nearly eight in ten: a meter swings to high desire
    grad(ctx, hexc("FFF3D6"), hexc("FFE2B0"))
    ctx.new_path()
    ctx.arc(960, 760, 420, math.pi, 2 * math.pi)
    ctx.set_line_width(80)
    rgba(ctx, hexc("F2DCC0"))
    ctx.stroke()
    g = ease_out(clamp((t - 0.2) / 1.0))
    ctx.new_path()
    ctx.arc(960, 760, 420, math.pi, math.pi + math.pi * 0.8 * g)
    rgba(ctx, CORAL)
    ctx.stroke()
    an = math.pi + math.pi * 0.8 * g
    line(ctx, [(960, 760), (960 + 340 * math.cos(an), 760 + 340 * math.sin(an))], 18, INK)
    circle(ctx, 960, 760, 30)
    fillstroke(ctx, INK, 4)
    label(ctx, "LOW", 560, 860, 56, INK, face="Bebas Neue", bold=False, shadow=False)
    label(ctx, "HIGH", 1360, 860, 56, INK, face="Bebas Neue", bold=False, shadow=False)
    label(ctx, "DESIRE", 960, 960, 70, INK, face="Bebas Neue", bold=False, shadow=False)


@shot("b10", 1)
def b10b(ctx, t, d):
    # eight of ten pictograms light up
    grad(ctx, hexc("FFE9E0"), hexc("FFD2C2"))
    people_grid(ctx, t, 10, 8, (CORAL, GOLD), 300, 760, 145, 0, 10, 1.4)
    big(ctx, t, "~8 IN 10", 960, 340, 200, CORAL, 0.6)


@shot("b11")
def b11(ctx, t, d):
    # wanting yes, doing no: two switches, one ON, one OFF
    grad(ctx, LIGHT, LIGHT2)
    for k, (lab, on) in enumerate((("WANTING", True), ("DOING", False))):
        x = 620 + k * 680
        rrect(ctx, x - 160, 400, 320, 160, 80)
        fillstroke(ctx, MINT if on else GREY, 8)
        kx = x + (70 if on else -70) * ease_out(clamp((t - 0.2 - 0.4 * k) / 0.4))
        circle(ctx, kx, 480, 64)
        fillstroke(ctx, WHITE, 7)
        label(ctx, lab, x, 700, 90, INK, face="Bebas Neue", bold=False, shadow=False)


@shot("b12")
def b12(ctx, t, d):
    # something in the way: Dan walks toward Maya; barriers drop between them one by one
    grad(ctx, hexc("D9F2FF"), hexc("F4FBFF"))
    ctx.rectangle(-100, 900, W + 200, 300)
    rgba(ctx, hexc("BFE3C0"))
    ctx.fill()
    line(ctx, [(-100, 900), (W + 100, 900)], 8, INK)
    fig(MAYA, ctx, t, 1600, 900, 0.9, -1, "idle", look=(-1, 0), mouth="flat")
    x = walk(DAN, ctx, t, d * 0.6, 160, 480, 900, mouth="flat") if t < d * 0.6 else None
    if x is None:
        fig(DAN, ctx, t, 480, 900, 1.0, 1, "shrug", look=(1, 0), mouth="oh", brow="up")
    for k, (c, lab) in enumerate(((GOLD, "$"), (SKYB, "HOME"), (CORAL, "FEAR"))):
        at = 0.4 + 0.4 * k
        if t > at:
            yy = 900 - 420 * ease_out(clamp((t - at) / 0.4))
            x0 = 760 + k * 230
            rrect(ctx, x0 - 70, min(yy, 900 - 420), 140, 420, 14)
            fillstroke(ctx, c, 7)
            label(ctx, lab, x0, 720, 56, WHITE, face="Bebas Neue", bold=False)


# ======================================================================== C  the money
@shot("c1")
def c1(ctx, t, d):
    # back to Dan: 24, part-time job at a counter, name badge
    cafe(ctx, t, True)
    fig(DAN, ctx, t, 880, 860, 1.05, 1, "talk", look=(1, 0), mouth="talk", talk=0.6, prop="cup")
    if t > 0.2:
        name_tag(ctx, "DAN · 24", 1490, 120, hexc("C9F2DF"), 70)
    chapter(ctx, t, d, 2, "THE MONEY", GOLD)


@shot("c1", 1)
def c1b(ctx, t, d):
    # at night he studies at his childhood desk: a course book and laptop
    dan_room(ctx, t, True)
    tx, top = at_laptop(ctx, t, DAN, 1180, 880, 1.0, -1, screen=hexc("DDE8FF"), mouth="flat", look=(-1, 0.4))
    # the course book lying open on the desk beside the laptop
    for k, c in enumerate((CORAL, WHITE)):
        rrect(ctx, tx - 300 + k * 6, top - 16 - k * 10, 150 - k * 12, 16, 4)
        fillstroke(ctx, c, 5)
    line(ctx, [(tx - 225, top - 26), (tx - 225, top - 6)], 4, INK)
    label(ctx, "PART-TIME + A COURSE", 960, 1010, 70, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.3))


@shot("c2")
def c2(ctx, t, d):
    # 43%: a wallet with a moth, a ring fills
    grad(ctx, hexc("FFF3D6"), hexc("FFE2B0"))
    ring(ctx, t, 600, 540, 250, 0.43, GOLD, at=0.1)
    big(ctx, t, "43%", 600, 610, 170, INK, 0.3)
    label(ctx, "money worries", 1320, 470, 80, INK, shadow=False, a=k_(t, 0.4))
    label(ctx, "make dating harder", 1320, 580, 64, INK, shadow=False, a=k_(t, 0.6))


@shot("c2", 1)
def c2b(ctx, t, d):
    # an empty wallet opens; a moth flutters out
    grad(ctx, LIGHT, LIGHT2)
    g = ease_out(clamp((t - 0.2) / 0.5))
    ctx.save()
    ctx.translate(960, 640)
    # bottom half: leather with stitching, empty card slots, nothing inside
    rrect(ctx, -320, -10, 640, 300, 36)
    fillstroke(ctx, hexc("9A5B34"), 8)
    rrect(ctx, -290, 20, 580, 240, 26)
    rgba(ctx, hexc("B9764A"))
    ctx.fill()
    ctx.set_dash([14, 10])
    rrect(ctx, -300, 10, 600, 260, 28)
    outline(ctx, 3, 0.5)
    ctx.stroke()
    ctx.set_dash([])
    for k in range(3):
        rrect(ctx, -250 + k * 170, 60, 150, 90, 10)
        fillstroke(ctx, hexc("D9A06E"), 5)
    # top half (lid) swings open on its hinge
    ctx.translate(-320, 0)
    ctx.rotate(-0.9 * g)
    ctx.translate(320, 0)
    rrect(ctx, -320, -300, 640, 300, 36)
    fillstroke(ctx, hexc("8A4E2B"), 8)
    ctx.set_dash([14, 10])
    rrect(ctx, -300, -280, 600, 260, 28)
    outline(ctx, 3, 0.5)
    ctx.stroke()
    ctx.set_dash([])
    ctx.restore()
    # a moth: two pairs of wings, a body and antennae
    mx, my = 960 + 120 * math.sin(t * 3), 560 - 300 * g
    fl = 0.5 + 0.5 * math.sin(t * 22)
    for side in (-1, 1):
        ellipse(ctx, mx + side * 30, my - 8, 34, 10 + 14 * fl)
        fillstroke(ctx, hexc("CFC6B4"), 4)
        ellipse(ctx, mx + side * 22, my + 14, 22, 8 + 8 * fl)
        fillstroke(ctx, hexc("B8AE9A"), 4)
        line(ctx, [(mx, my - 14), (mx + side * 14, my - 40)], 3, INK)
    ellipse(ctx, mx, my, 9, 22)
    fillstroke(ctx, hexc("6B5E4E"), 3)


@shot("c3")
def c3(ctx, t, d):
    # almost four in ten: the cost of dates; a price tag swings on a heart
    grad(ctx, hexc("FFE3EC"), hexc("FFC9DA"))
    heart(ctx, 700, 540, 4.0, CORAL, lw=8)
    price_tag(ctx, 1200, 480 + 30 * math.sin(t * 2), 1.4, "$$$", rot=-0.2 + 0.1 * math.sin(t * 2))
    big(ctx, t, "4 IN 10", 960, 940, 120, INK, 0.3)


@shot("c3", 1)
def c3b(ctx, t, d):
    # Dan checks his banking app before replying: balance shrinks
    grad(ctx, hexc("2E2A5C"), NIGHT)
    fig(DAN, ctx, t, 560, 1500, 1.9, 1, "phone", look=(1, 0.4), mouth="flat", brow="sad", prop="phone")
    phone(ctx, 1320, 540, 1.0, 0.05)
    with screen_clip(ctx, 1320, 540, 1.0, 0.05):
        text(ctx, "BALANCE", 0, -160, GREY, align="center", face="Bebas Neue", size=50, bold=False)
        v = count(t, 0.3, 1.2, 140, 37)
        text(ctx, f"${v:.0f}", 0, -40, CORAL, align="center", face="Bebas Neue", size=130, bold=False)
        text(ctx, "rent due Mon", 0, 80, INK, align="center", face="Fredoka", size=30)


@shot("c4")
def c4(ctx, t, d):
    # drinks, dinner, the ride home: three items slide onto a receipt
    grad(ctx, LIGHT, LIGHT2)
    receipt(ctx, t, 960, 540, [("Drinks", "$32"), ("Dinner", "$58"), ("Ride home", "$24")], at=0.1)


@shot("c4", 1)
def c4b(ctx, t, d):
    # the bill arrives before the date has started: a waiter's tray with the bill, the two chairs empty
    bar_set(ctx, t)
    table(ctx, 960, 760, 520)
    chair(ctx, 700, 900, 1)
    chair(ctx, 1220, 900, -1)
    big(ctx, t, "$114", 960, 520, 160, GOLD, 0.3)
    label(ctx, "...and nothing has started", 960, 1010, 56, WHITE, a=k_(t, 0.5))


@shot("c5")
def c5(ctx, t, d):
    # the old survey data points the same way: two arrows side by side, same direction
    grad(ctx, hexc("EAF4FF"), hexc("D2E6FF"))
    for k, (lab, c) in enumerate((("2026 SURVEY", PLUM), ("GSS DATA", NAVY))):
        x = 600 + k * 720
        card(ctx, x, 380, 520, 160, WHITE, 24)
        label(ctx, lab, x, 410, 64, c, face="Bebas Neue", bold=False, shadow=False)
        g = ease_out(clamp((t - 0.2 - 0.3 * k) / 0.6))
        line(ctx, [(x, 520), (x, 520 + 320 * g)], 30, c)
        if g > 0.9:
            ctx.new_path()
            ctx.move_to(x - 50, 820)
            ctx.line_to(x + 50, 820)
            ctx.line_to(x, 900)
            ctx.close_path()
            fillstroke(ctx, c, 5)


@shot("c6")
def c6(ctx, t, d):
    # low income: a short ladder of income, the bottom rung lit
    grad(ctx, hexc("FFF3D6"), hexc("FFE2B0"))
    ctx.rectangle(-100, 920, W + 200, 300)
    rgba(ctx, hexc("E6C48E"))
    ctx.fill()
    line(ctx, [(-100, 920), (W + 100, 920)], 8, INK)
    # a tall ladder standing on the floor; Dan beside it, stuck at the bottom, looking up
    for xx in (600, 820):
        line(ctx, [(xx, 920), (xx + 30, 140)], 16, INK)
        line(ctx, [(xx, 920), (xx + 30, 140)], 8, WOOD2)
    for k in range(5):
        y = 820 - k * 150
        f = (920 - y) / 780 * 30
        rrect(ctx, 596 + f, y, 232, 22, 8)
        fillstroke(ctx, CORAL if k == 0 else WOOD, 6)
    fig(DAN_S, ctx, t, 400, 920, 1.2, 1, "slump", look=(0.6, -0.8), mouth="sad")
    label(ctx, "LOW INCOME", 1360, 500, 100, CORAL, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.3))
    label(ctx, "or no full-time job", 1360, 620, 60, INK, shadow=False, a=k_(t, 0.5))


@shot("c6", 1)
def c6b(ctx, t, d):
    # far more likely: two calendars, one full of plans, one blank
    grad(ctx, LIGHT, LIGHT2)
    for k, (lab, full) in enumerate((("FULL-TIME", True), ("LOW INCOME", False))):
        x = 600 + 720 * k
        card(ctx, x, 540, 520, 480, WHITE, 24)
        for i in range(12):
            r, c = divmod(i, 4)
            rrect(ctx, x - 200 + c * 105, 380 + r * 110, 80, 80, 12)
            on = full and (i % 3 != 1) and t > 0.2 + 0.05 * i
            fillstroke(ctx, MINT if on else hexc("EDE7F6"), 4)
        label(ctx, lab, x, 900, 64, INK, face="Bebas Neue", bold=False, shadow=False)


@shot("c7")
def c7(ctx, t, d):
    # students too: a lecture hall, everyone staring at notes, no one at each other
    grad(ctx, hexc("EAE4FF"), hexc("D9CCF2"))
    ctx.rectangle(-100, 880, W + 200, 300)
    rgba(ctx, hexc("B9A6D9"))
    ctx.fill()
    line(ctx, [(-100, 880), (W + 100, 880)], 8, INK)
    # a raised back tier (a solid step down to the floor), then the front row standing on the floor
    rrect(ctx, 80, 640, 1760, 260, 14)
    fillstroke(ctx, hexc("C9B79A"), 7)
    for r, fy in ((0, 640), (1, 880)):
        for c in range(6):
            ch = FRIENDS[(r * 6 + c + r) % 6]
            fig(ch, ctx, t, 230 + c * 290 + 120 * r, fy, 0.55, 1 if c % 2 else -1, "read", look=(0, 1),
                mouth="flat", prop="book")
    label(ctx, "STUDENTS · MEN AND WOMEN", 960, 160, 80, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.2))


@shot("c8")
def c8(ctx, t, d):
    # money doesn't buy love: a coin bounces off a heart
    grad(ctx, hexc("FFE3EC"), hexc("FFC9DA"))
    heart(ctx, 960, 560, 3.6, CORAL, lw=8)
    y = 220 + 300 * abs(math.sin(t * 2.2))
    coin(ctx, 960 + 260 * math.sin(t * 1.1), y, 60, spin=t * 4)
    label(ctx, "money doesn't buy love", 960, 960, 64, INK, shadow=False, a=k_(t, 0.3))


@shot("c8", 1)
def c8b(ctx, t, d):
    # being broke shrinks your world: a circle map shrinks around Dan
    grad(ctx, hexc("D9F2FF"), hexc("F4FBFF"))
    r = 560 - 340 * ease_in_out(clamp((t - 0.2) / max(d * 0.7, 0.3)))
    circle(ctx, 960, 620, r)
    fillstroke(ctx, hexc("BFE3C0"), 8)
    for k, (dx, dy, lab) in enumerate(((-380, -200, "BAR"), (360, -260, "GIG"), (420, 160, "PARTY"), (-420, 200, "TRIP"))):
        a = 1.0 if math.hypot(dx, dy) < r else 0.25
        rrect(ctx, 960 + dx - 70, 620 + dy - 40, 140, 80, 16)
        fillstroke(ctx, GOLD, 5, a)
        text(ctx, lab, 960 + dx, 620 + dy + 16, INK, a=a, align="center", face="Bebas Neue", size=44, bold=False)
    fig(DAN_S, ctx, t, 960, 760, 0.9, 1, "idle", look=(0, 0), mouth="sad")


@shot("c9")
def c9(ctx, t, d):
    # fewer nights out: a week strip with going-out stars disappearing
    grad(ctx, hexc("2E2A5C"), NIGHT)
    days = "MON TUE WED THU FRI SAT SUN".split()
    for k, dname in enumerate(days):
        x = 220 + k * 245
        card(ctx, x, 540, 200, 260, NIGHT2, 20)
        label(ctx, dname, x, 470, 56, WHITE, face="Bebas Neue", bold=False)
        lit = k in (4, 5) and t < 0.6 + 0.6 * (k - 4)
        circle(ctx, x, 590, 40)
        fillstroke(ctx, GOLD if lit else hexc("4A4F7A"), 5)
    label(ctx, "FEWER NIGHTS OUT", 960, 900, 90, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.3))


@shot("c9", 1)
def c9b1(ctx, t, d):
    # more nights at home: Dan on the bed with the same ceiling
    dan_room(ctx, t, True, wx=1500)
    lie_in_bed(ctx, t, DAN, 760, 880, 820, BLUE, 1.0, look=(0.5, -0.2), mouth="flat", prop="phone")
    label(ctx, "MORE NIGHTS AT HOME", 960, 150, 80, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.3))


@shot("c9b")
def c9b(ctx, t, d):
    # Maya has two jobs: two name badges, two aprons
    grad(ctx, hexc("FFE8CC"), hexc("F7D2A8"))
    fig(MAYA, ctx, t, 960, 1060, 1.1, 1, "talk", look=(1, 0), mouth="talk", talk=0.7)
    for k, (lab, c) in enumerate((("JOB 1 · 9-5", SKYB), ("JOB 2 · WEEKENDS", CORAL))):
        a = k_(t, 0.3 + 0.5 * k)
        card(ctx, 420 + k * 1080, 420, 460, 150, c, 24, a=a, rot=0.03 * (1 - 2 * k))
        label(ctx, lab, 420 + k * 1080, 440, 56, WHITE, face="Bebas Neue", bold=False, a=a)


@shot("c9b", 1)
def c9b2(ctx, t, d):
    # two jobs: Maya runs from an office door to a cafe apron, a clock spinning
    grad(ctx, hexc("D9F2FF"), hexc("F4FBFF"))
    ctx.rectangle(-100, 900, W + 200, 300)
    rgba(ctx, hexc("C9C2B8"))
    ctx.fill()
    line(ctx, [(-100, 900), (W + 100, 900)], 8, INK)
    door(ctx, 260, 900, 240, 480, SKYB)
    label(ctx, "OFFICE", 260, 360, 56, INK, face="Bebas Neue", bold=False, shadow=False)
    door(ctx, 1660, 900, 240, 480, CORAL)
    label(ctx, "CAFE", 1660, 360, 56, INK, face="Bebas Neue", bold=False, shadow=False)
    walk(MAYA, ctx, t, d, 420, 1480, 900, "run", mouth="grit")
    clock(ctx, t, 960, 100, 70, 5, 30, spin=3.0)


@shot("c9c")
def c9c(ctx, t, d):
    # by Friday she's too tired: slumped on the sofa, shoes still on, a battery icon at 3%
    maya_flat(ctx, t)
    sofa_for(ctx, MAYA, 560, 880, 600, TEAL)
    fig(MAYA, ctx, t, 860, 880, 1.0, 1, "slump", look=(0.3, 0.5), mouth="flat", brow="sad", seat=True)
    rrect(ctx, 1430, 200, 220, 110, 20)
    fillstroke(ctx, WHITE, 7)
    rrect(ctx, 1442, 212, 12 + 10 * (0.5 + 0.5 * math.sin(t * 4)), 86, 8)
    rgba(ctx, CORAL)
    ctx.fill()
    label(ctx, "FRIDAY", 1540, 400, 80, WHITE, face="Bebas Neue", bold=False)


@shot("c9c", 1)
def c9c2(ctx, t, d):
    # memory of dinners: three restaurant receipts split in two, each ending with nothing
    grad(ctx, LIGHT, LIGHT2)
    for k in range(3):
        x = 440 + k * 520
        a = k_(t, 0.2 + 0.35 * k)
        card(ctx, x, 520, 360, 460, WHITE, 10, a=a, rot=0.04 * (k - 1))
        line(ctx, [(x - 140, 470), (x + 140, 470)], 6, GREY, a)
        text(ctx, "SPLIT ÷ 2", x, 560, INK, a=a, align="center", face="Bebas Neue", size=64, bold=False)
        text(ctx, "goodnight.", x, 660, GREY, a=a, align="center", face="Fredoka", size=40)
    label(ctx, "enough dinners like this", 960, 960, 60, INK, shadow=False, a=k_(t, 0.9))


@shot("c9d")
def c9d(ctx, t, d):
    # one night out = a day's wages: a scale balances a cocktail glass and a work day
    grad(ctx, hexc("FFF3D6"), hexc("FFE2B0"))
    line(ctx, [(960, 300), (960, 860)], 18, INK)
    an = 0.04 * math.sin(t * 1.5)
    ctx.save()
    ctx.translate(960, 320)
    ctx.rotate(an)
    line(ctx, [(-420, 0), (420, 0)], 16, INK)
    for sx, lab in ((-420, "1 NIGHT OUT"), (420, "1 DAY OF WORK")):
        line(ctx, [(sx, 0), (sx, 200)], 6, INK)
        ellipse(ctx, sx, 220, 170, 30)
        fillstroke(ctx, GOLD, 6)
        text(ctx, lab, sx, 310, INK, align="center", face="Bebas Neue", size=60, bold=False)
    ctx.restore()
    rrect(ctx, 840, 860, 240, 40, 10)
    fillstroke(ctx, WOOD, 6)


@shot("c9d", 1)
def c9d2(ctx, t, d):
    # staying in looks smart: Maya in pyjama hoodie with tea, phone face down, a small content smile
    maya_flat(ctx, t, True)
    sofa_for(ctx, MAYA, 700, 880, 560, PLUM)
    fig(MAYA, ctx, t, 980, 880, 1.0, -1, "hold", look=(-0.5, 0.2), mouth="smile", prop="cup", seat=True)
    steam(ctx, t, 900, 640, 0.6)
    label(ctx, "the 'smart' choice", 960, 150, 70, WHITE, a=k_(t, 0.3))


@shot("c10")
def c10(ctx, t, d):
    # the most awkward reason: an AWKWARD meter pegs to max
    grad(ctx, hexc("FFE9E0"), hexc("FFD2C2"))
    rrect(ctx, 360, 460, 1200, 120, 60)
    fillstroke(ctx, WHITE, 8)
    g = ease_out(clamp((t - 0.1) / 0.9))
    rrect(ctx, 370, 470, 1180 * g, 100, 50)
    rgba(ctx, CORAL)
    ctx.fill()
    label(ctx, "AWKWARD", 960, 400, 110, INK, face="Bebas Neue", bold=False, shadow=False)
    if g > 0.95:
        label(ctx, "MAX", 1640, 545, 70, CORAL, face="Bebas Neue", bold=False, shadow=False)


@shot("c11")
def c11(ctx, t, d):
    # where is home? a house with a question mark for a window
    grad(ctx, hexc("D9F2FF"), hexc("F4FBFF"))
    ctx.rectangle(-100, 880, W + 200, 300)
    rgba(ctx, hexc("BFE3C0"))
    ctx.fill()
    rrect(ctx, 660, 460, 600, 420, 10)
    fillstroke(ctx, hexc("F4C27A"), 8)
    ctx.new_path()
    ctx.move_to(620, 470)
    ctx.line_to(960, 220)
    ctx.line_to(1300, 470)
    ctx.close_path()
    fillstroke(ctx, BRICK, 8)
    big(ctx, t, "?", 960, 760, 220, NAVY, 0.2)


@shot("c11b")
def c11b(ctx, t, d):
    # the same place they slept at twelve: a door with height marks; a kid Dan line, then a grown Dan
    grad(ctx, WALLD, hexc("B9CCE8"))
    rrect(ctx, 800, 160, 320, 760, 8)
    fillstroke(ctx, WOOD, 8)
    for k, (y, lab) in enumerate(((700, "8"), (600, "10"), (520, "12"))):
        line(ctx, [(780, y), (840, y)], 6, INK)
        text(ctx, lab, 770, y + 14, INK, align="right", face="Bebas Neue", size=44, bold=False)
    fig(DAN, ctx, t, 1260, 920, 1.0, -1, "idle", look=(-1, -0.2), mouth="smirk")
    label(ctx, "STILL HERE", 1500, 300, 80, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.4))


@shot("c11b", 1)
def c11b2(ctx, t, d):
    # millions of young adults: a street of houses with a grown-up silhouette in each upstairs window
    grad(ctx, hexc("F7C99A"), hexc("D99B7B"))
    for k in range(6):
        x = 120 + k * 300
        rrect(ctx, x, 480, 260, 420, 8)
        fillstroke(ctx, (hexc("F4C27A"), hexc("E7B3C6"), hexc("B9D7F0"))[k % 3], 7)
        ctx.new_path()
        ctx.move_to(x - 20, 490)
        ctx.line_to(x + 130, 370)
        ctx.line_to(x + 280, 490)
        ctx.close_path()
        fillstroke(ctx, BRICK, 7)
        rrect(ctx, x + 80, 530, 100, 100, 8)
        fillstroke(ctx, hexc("FFE6A8"), 5)
        circle(ctx, x + 130, 590 + 3 * math.sin(t * 2 + k), 18)
        rgba(ctx, INK, 0.7)
        ctx.fill()
    big(ctx, t, "MILLIONS", 960, 230, 140, WHITE, 0.3)


# ======================================================================== D  the bedroom you never left
@shot("d1")
def d1(ctx, t, d):
    # Dan's room by day, wide: posters, trophies, a single bed
    with cam(ctx, t, d, 1.0, 1.05, (960, 540), (1000, 540)):
        dan_room(ctx, t, False)
        bed(ctx, 640, 880, 640, BLUE)
        fig(DAN, ctx, t, 1180, 880, 1.0, -1, "idle", look=(-1, 0), mouth="flat")
    chapter(ctx, t, d, 3, "THE BEDROOM", SKYB)


@shot("d1", 1)
def d1b(ctx, t, d):
    # an old photo of twelve-year-old Dan in the same room, then today
    grad(ctx, LIGHT, LIGHT2)
    card(ctx, 600, 520, 560, 460, hexc("F6E7C8"), 12, rot=-0.05)
    fig(DAN_S, ctx, t, 600, 700, 0.8, 1, "wave", look=(1, 0), mouth="grin")
    label(ctx, "AGE 12", 600, 860, 64, INK, face="Bebas Neue", bold=False, shadow=False)
    card(ctx, 1320, 520, 560, 460, WHITE, 12, rot=0.04)
    fig(DAN, ctx, t, 1320, 740, 0.7, -1, "idle", look=(-1, 0), mouth="flat")
    label(ctx, "AGE 24", 1320, 860, 64, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.4))


@shot("d2")
def d2(ctx, t, d):
    # same posters, same squeaky bed: the bed creaks (lines) as Dan sits down
    dan_room(ctx, t, False, wx=1500)
    ctx.save()
    ctx.translate(0, 4 * math.sin(t * 9))          # the old bed bounces a little as he sits
    sit_on_bed(ctx, t, DAN, 600, 880, 680, SKYB, 1.0, look=(1, 0), mouth="oh")
    ctx.restore()
    for k in range(3):
        a = 0.5 + 0.5 * math.sin(t * 8 + k)
        line(ctx, [(560 + k * 30, 920), (540 + k * 30, 960)], 5, INK, a)
    label(ctx, "squeak", 420, 820, 60, INK, shadow=False, a=0.5 + 0.5 * math.sin(t * 8))


@shot("d2", 1)
def d2b(ctx, t, d):
    # the very thin wall: cutaway, Dan on one side, mum on the other vacuuming
    grad(ctx, WALLD, hexc("B9CCE8"))
    ctx.rectangle(-100, 900, W + 200, 300)
    rgba(ctx, WOOD2)
    ctx.fill()
    wall_between(ctx, 960, 0, 900, 24)
    fig(DAN, ctx, t, 600, 900, 1.0, 1, "phone", look=(1, 0.3), mouth="flat", prop="phone")
    fig(DMUM, ctx, t, 1380, 900, 1.0, -1, "talk", look=(-1, 0), mouth="talk", talk=0.8)
    card(ctx, 960, 120, 520, 120, WHITE, 18)
    label(ctx, "VERY THIN WALL", 960, 150, 80, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.3))


@shot("d3")
def d3(ctx, t, d):
    # mum shouts through the wall; the words go right through it
    grad(ctx, WALLD, hexc("B9CCE8"))
    wall_between(ctx, 1100, 0, H, 30)
    fig(DMUM, ctx, t, 1500, 1380, 1.7, -1, "talk", look=(-1, 0), mouth="open", talk=1.0, brow="up")
    fig(DAN, ctx, t, 520, 1380, 1.7, 1, "idle", look=(1, 0), mouth="grit", brow="up", blush=0.8)
    bubble(ctx, 960, 110, 820, 130, WHITE, 1, a=k_(t, 0.1))
    label(ctx, "Dinner's ready, sweetie!", 960, 132, 60, INK, shadow=False, a=k_(t, 0.15))


@shot("d4")
def d4(ctx, t, d):
    # Kinsey Institute researchers with a clipboard
    grad(ctx, hexc("EAF4FF"), hexc("D2E6FF"))
    fig(PROF2, ctx, t, 640, 1040, 1.05, 1, "read", look=(1, 0.3), mouth="talk", talk=0.5, prop="book")
    survey_card(ctx, t, 1300, 520, "THE QUESTION", ["Where do you live?", "Parents · alone · partner"], NAVY, 720)


@shot("d5")
def d5(ctx, t, d):
    # live with parents: 64% no sex in three months; a house icon with a ring
    grad(ctx, hexc("FFE9E0"), hexc("FFD2C2"))
    ring(ctx, t, 640, 540, 250, 0.64, CORAL, at=0.1)
    big(ctx, t, "64%", 640, 610, 170, INK, 0.3)
    label(ctx, "living with parents", 1340, 440, 64, INK, shadow=False, a=k_(t, 0.3))
    label(ctx, "none in 3 months", 1340, 560, 64, CORAL, shadow=False, a=k_(t, 0.6))


@shot("d5", 1)
def d5b(ctx, t, d):
    # Friday night at home: mum and dad (in their late fifties, grey hair, glasses) watch TV on the sofa,
    # Dan sits at the far end on his phone. A family photo on the wall says who they are.
    floor_room(ctx, hexc("F3E2C6"), hexc("C99A6B"), 900)
    # family photo on the wall
    card(ctx, 1600, 330, 300, 220, hexc("FFF6E5"), 10, rot=0.03)
    for k, (ch, xx) in enumerate(((DDAD, 1540), (DMUM, 1600), (DAN_S, 1660))):
        fig(ch, ctx, 0.0, xx, 420, 0.34 if ch is not DAN_S else 0.5, 1, "idle", mouth="smile")
    sofa_for(ctx, DDAD, 300, 900, 1100, hexc("9CB8D8"), 0.9)
    tvg = 0.25 + 0.08 * math.sin(t * 7) + 0.05 * math.sin(t * 13)
    for ch, xx, fc, kw in ((DDAD, 480, 1, dict(action="idle", mouth="grin", look=(0.6, 0.3))),
                           (DMUM, 800, 1, dict(action="idle", mouth="smile", look=(0.6, 0.3))),
                           (DAN, 1240, -1, dict(action="phone", mouth="flat", look=(-0.5, 0.4), prop="phone"))):
        a = kw.pop("action")
        fig(ch, ctx, t, xx, 900, 0.9, fc, a, seat=True, **kw)
    name_tag(ctx, "DAD", 480, 360, hexc("FFE7B8"))
    name_tag(ctx, "MUM", 800, 360, hexc("FFE7B8"))
    name_tag(ctx, "DAN · 24", 1240, 360, hexc("C9F2DF"))
    # the TV (off-screen, in front of them) flickers blue light on the parents' faces
    glowc(ctx, 640, 470, 380, SKYB, tvg)
    label(ctx, "FRIDAY NIGHT", 960, 150, 90, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.2))


@shot("d6")
def d6(ctx, t, d):
    # living alone: 27%
    grad(ctx, hexc("E8FFF4"), hexc("CFF5E3"))
    ring(ctx, t, 640, 540, 250, 0.27, TEAL, at=0.1)
    big(ctx, t, "27%", 640, 610, 170, INK, 0.3)
    label(ctx, "living on their own", 1340, 500, 64, INK, shadow=False, a=k_(t, 0.3))


@shot("d7")
def d7(ctx, t, d):
    # same wants, different doors: two doors, one with mum's slippers outside, one with a doormat
    grad(ctx, LIGHT, LIGHT2)
    door(ctx, 600, 900, 320, 620, hexc("9CB8D8"))
    door(ctx, 1320, 900, 320, 620, MINT, open_k=0.4 + 0.1 * math.sin(t))
    ellipse(ctx, 560, 930, 40, 14)
    fillstroke(ctx, ROSE, 4)
    ellipse(ctx, 640, 930, 40, 14)
    fillstroke(ctx, ROSE, 4)
    label(ctx, "PARENTS' HOUSE", 600, 210, 56, INK, face="Bebas Neue", bold=False, shadow=False)
    label(ctx, "OWN PLACE", 1320, 210, 56, INK, face="Bebas Neue", bold=False, shadow=False)
    label(ctx, "same generation · same wants", 960, 1020, 56, INK, shadow=False, a=k_(t, 0.3))


@shot("d8")
def d8(ctx, t, d):
    # a researcher explains, a cutaway wall behind her
    grad(ctx, hexc("EAF4FF"), hexc("D2E6FF"))
    fig(PROF, ctx, t, 560, 1300, 1.5, 1, "talk", look=(1, 0), mouth="talk", talk=1.0)
    rrect(ctx, 1100, 200, 60, 700, 8)
    fillstroke(ctx, hexc("D8C4A6"), 7)
    label(ctx, "parents", 1400, 500, 64, INK, shadow=False)
    label(ctx, "other side", 1400, 590, 64, INK, shadow=False)


@shot("d8", 1)
def d8b1(ctx, t, d):
    # hard to relax: Dan tense on the bed, ears up, hearing the TV through the wall
    dan_room(ctx, t, True, wx=1500)
    sit_on_bed(ctx, t, DAN, 260, 880, 640, BLUE, 1.0, at=0.8, action="cower", look=(1, -0.2), mouth="grit",
               brow="up")
    wall_between(ctx, 1150, 0, 880, 26)
    for k in range(3):
        r = 60 + ((t * 120 + 60 * k) % 180)
        ctx.new_path()
        ctx.arc(1150, 500, r, math.pi * 0.7, math.pi * 1.3)
        ctx.set_line_width(6)
        rgba(ctx, GOLD, 1 - r / 240)
        ctx.stroke()
    label(ctx, "TV · LAUGH TRACK", 1500, 680, 50, WHITE, face="Bebas Neue", bold=False)


@shot("d8b")
def d8b(ctx, t, d):
    # Jean Twenge: a psychologist with a stack of generation charts
    grad(ctx, hexc("F3EDFF"), hexc("E3D8FA"))
    fig(Char("woman", seed=31, skin=hexc("F1C9A5"), hair=hexc("D9A441"), hair_style="bob"), ctx, t, 560, 1040, 1.05, 1,
        "point", look=(1, -0.3), mouth="talk", talk=0.6)
    card(ctx, 1280, 520, 760, 500, WHITE, 24)
    label(ctx, "GENERATIONS", 1280, 360, 64, NAVY, face="Bebas Neue", bold=False, shadow=False)
    for k, (lab, c) in enumerate((("BOOMERS", GOLD), ("GEN X", SKYB), ("MILLENNIALS", MINT), ("GEN Z", CORAL))):
        g = ease_out(clamp((t - 0.2 - 0.2 * k) / 0.5))
        rrect(ctx, 1000, 420 + k * 90, 520 * g * (1 - 0.15 * k), 60, 14)
        fillstroke(ctx, c, 5)
        text(ctx, lab, 1020, 466 + k * 90, INK, face="Bebas Neue", size=44, bold=False)


@shot("d8b", 1)
def d8b2(ctx, t, d):
    # the bigger pattern, spotted years ago: a 2017 book on a shelf
    grad(ctx, hexc("C99A6B"), hexc("B5865A"))
    for k in range(9):
        c = (CORAL, SKYB, GOLD, MINT, PLUM)[k % 5]
        h_ = 300 + 30 * (k % 3)
        rrect(ctx, 300 + k * 140, 760 - h_, 110, h_, 8)
        fillstroke(ctx, c, 6)
    rrect(ctx, 200, 760, 1520, 30, 8)
    fillstroke(ctx, WOOD2, 6)
    g = ease_out(clamp((t - 0.2) / 0.5))
    ctx.save()
    ctx.translate(960, 640 - 200 * g)
    card(ctx, 0, 0, 340, 460, NAVY, 10)
    text(ctx, "2017", 0, -40, GOLD, align="center", face="Bebas Neue", size=110, bold=False)
    text(ctx, "GROWING UP", 0, 60, WHITE, align="center", face="Bebas Neue", size=54, bold=False)
    text(ctx, "SLOWER", 0, 120, WHITE, align="center", face="Bebas Neue", size=54, bold=False)
    ctx.restore()


@shot("d8c")
def d8c(ctx, t, d):
    # every milestone later: a timeline of milestone flags sliding to the right
    grad(ctx, LIGHT, LIGHT2)
    line(ctx, [(160, 700), (1760, 700)], 14, INK)
    g = ease_in_out(clamp((t - 0.2) / max(d * 0.7, 0.3)))
    for k, (lab, c) in enumerate((("JOB", GOLD), ("CAR", SKYB), ("OWN PLACE", MINT))):
        x = 380 + k * 320 + 380 * g
        line(ctx, [(x, 700), (x, 460)], 10, INK)
        rrect(ctx, x, 460, 220, 100, 12)
        fillstroke(ctx, c, 6)
        label(ctx, lab, x + 110, 525, 44, INK, face="Bebas Neue", bold=False, shadow=False)
    for k, age in enumerate((18, 21, 24, 27, 30)):
        label(ctx, str(age), 300 + k * 330, 790, 50, GREY, face="Bebas Neue", bold=False, shadow=False)
    title(ctx, t, "EVERY MILESTONE, LATER", 960, 200, 90, NAVY, at=0.1)


@shot("d8c", 1)
def d8c2(ctx, t, d):
    # Dan on a bus with L-plates on his backpack: still no car
    grad(ctx, hexc("D9F2FF"), hexc("F4FBFF"))
    off = (t * 220) % 400
    for k in range(7):
        rrect(ctx, -200 + k * 400 - off, 680, 200, 30, 8)
        rgba(ctx, GREY, 0.6)
        ctx.fill()
    bob = 3 * math.sin(t * 9)
    ctx.save()
    ctx.translate(0, bob)
    # inside first: the bus interior, then Dan standing at the third window, holding the rail
    rrect(ctx, 300, 260, 1320, 420, 40)
    rgba(ctx, hexc("EFE6CC"))
    ctx.fill()
    line(ctx, [(330, 330), (1590, 330)], 7, GREY)
    ctx.save()
    rrect(ctx, 300, 260, 1320, 420, 40)
    ctx.clip()
    fig(DAN, ctx, t, 930, 740, 0.6, 1, "phone", look=(1, 0.3), mouth="flat", prop="phone")
    ctx.restore()
    # the bus body with window holes on top: only his upper body shows through the glass
    ctx.new_path()
    rrect(ctx, 300, 260, 1320, 420, 40)
    for k in range(5):
        rrect(ctx, 360 + k * 250, 310, 200, 180, 14)
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    rgba(ctx, GOLD)
    ctx.fill_preserve()
    ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
    outline(ctx, 9)
    ctx.stroke()
    for k in range(5):
        rrect(ctx, 360 + k * 250, 310, 200, 180, 14)
        rgba(ctx, hexc("BFE6FF"), 0.28)
        ctx.fill_preserve()
        outline(ctx, 6)
        ctx.stroke()
    ctx.restore()
    circle(ctx, 520, 690, 60)
    fillstroke(ctx, INK, 5)
    circle(ctx, 1400, 690, 60)
    fillstroke(ctx, INK, 5)
    label(ctx, "FIRST CAR? NOT YET.", 960, 900, 80, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.3))


@shot("d8d")
def d8d(ctx, t, d):
    # milestones lean on each other: dominoes, INCOME falls, FLAT can't stand
    grad(ctx, hexc("EAE4FF"), hexc("D9CCF2"))
    ctx.rectangle(-100, 860, W + 200, 300)
    rgba(ctx, hexc("C9B8E8"))
    ctx.fill()
    for k, (lab, c) in enumerate((("INCOME", GOLD), ("FLAT", SKYB), ("PRIVACY", CORAL))):
        g = ease_in_out(clamp((t - 0.3 - 0.4 * k) / 0.4))
        ctx.save()
        ctx.translate(560 + k * 400, 860)
        ctx.rotate(1.2 * g)
        rrect(ctx, -60, -380, 120, 380, 12)
        fillstroke(ctx, c, 7)
        ctx.save()
        ctx.translate(0, -190)
        ctx.rotate(-math.pi / 2)
        text(ctx, lab, 0, 18, INK, align="center", face="Bebas Neue", size=56, bold=False)
        ctx.restore()
        ctx.restore()


@shot("d8d", 1)
def d8d2(ctx, t, d):
    # no income, no flat, no privacy: three icons crossed out in order
    grad(ctx, LIGHT, LIGHT2)
    for k, (lab, c) in enumerate((("$", GOLD), ("FLAT", SKYB), ("DOOR", CORAL))):
        x = 480 + k * 480
        rrect(ctx, x - 140, 380, 280, 280, 50)
        fillstroke(ctx, c, 8)
        g = ease_out(clamp((t - 0.3 - 0.4 * k) / 0.3))
        if g > 0:
            line(ctx, [(x - 150, 370), (x - 150 + 300 * g, 370 + 300 * g)], 14, INK, 0.75)
        big(ctx, 1.0, lab, x, 560, 110 if len(lab) == 1 else 84, WHITE)
        label(ctx, "NO", x, 760, 80, INK, face="Bebas Neue", bold=False, shadow=False, a=g)


@shot("d9")
def d9(ctx, t, d):
    # not only the walls, the whole calendar: a calendar page flips, mostly empty
    grad(ctx, hexc("EAF4FF"), hexc("D2E6FF"))
    card(ctx, 960, 540, 900, 680, WHITE, 24)
    rrect(ctx, 510, 200, 900, 120, 24)
    fillstroke(ctx, CORAL, 7)
    label(ctx, "FRIDAYS", 960, 285, 80, WHITE, face="Bebas Neue", bold=False)
    for i in range(20):
        r, c = divmod(i, 5)
        rrect(ctx, 580 + c * 160, 370 + r * 120, 120, 90, 12)
        fillstroke(ctx, hexc("EDE7F6"), 4)
    label(ctx, "THE WHOLE CALENDAR", 960, 1010, 70, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.3))


@shot("d10")
def d10(ctx, t, d):
    # 2010: almost 13 hours a week with friends: a busy hangout
    grad(ctx, hexc("FFE8CC"), hexc("F7D2A8"))
    for k, ch in enumerate(FRIENDS[:5]):
        fig(ch, ctx, t, 300 + k * 330, 980, 1.0, 1 if k % 2 == 0 else -1, "cheer" if k % 2 else "talk",
            look=(0, 0), mouth="grin" if k % 2 else "talk", talk=0.6)
    confetti(ctx, t, 40, 4)
    label(ctx, "2010", 960, 160, 110, INK, face="Bebas Neue", bold=False, shadow=False)


@shot("d10", 1)
def d10b(ctx, t, d):
    # the 13-hour clock
    grad(ctx, hexc("FFF3D6"), hexc("FFE2B0"))
    clock(ctx, t, 640, 540, 260, 1, 0, spin=1.5)
    big(ctx, t, "~13 HOURS", 1320, 520, 150, CORAL, 0.2)
    label(ctx, "a week with friends", 1320, 660, 60, INK, shadow=False, a=k_(t, 0.4))


@shot("d11")
def d11(ctx, t, d):
    # 2024: about five; the hangout is two people and lots of empty chairs
    grad(ctx, hexc("EAF4FF"), hexc("D2E6FF"))
    for k in range(6):
        chair(ctx, 280 + k * 280, 960, 1 if k % 2 else -1, WOOD2)
    fig(FRIENDS[1], ctx, t, 560, 960, 1.0, 1, "phone", look=(0.5, 0.4), mouth="flat", prop="phone")
    big(ctx, t, "~5 HOURS", 1300, 400, 170, NAVY, 0.2)
    label(ctx, "2024", 960, 150, 110, INK, face="Bebas Neue", bold=False, shadow=False)


@shot("d12")
def d12(ctx, t, d):
    # fewer parties: a party invite crumples
    grad(ctx, hexc("2E2A5C"), NIGHT)
    g = ease_in_out(clamp((t - 0.3) / 0.6))
    ctx.save()
    ctx.translate(960, 520)
    ctx.scale(1 - 0.6 * g, 1 - 0.6 * g)
    ctx.rotate(0.3 * g)
    card(ctx, 0, 0, 720, 440, ROSE, 20)
    text(ctx, "PARTY!", 0, -20, WHITE, align="center", face="Bebas Neue", size=150, bold=False)
    text(ctx, "Sat · Jess's flat", 0, 100, INK, align="center", face="Fredoka", size=48)
    ctx.restore()
    label(ctx, "FEWER PARTIES", 960, 960, 80, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.5))


@shot("d12", 1)
def d12b(ctx, t, d):
    # fewer friends of friends: a social web loses its outer ring
    grad(ctx, LIGHT, LIGHT2)
    rnd = random.Random(2)
    pts = [(960 + 380 * math.cos(k * TAU / 10), 540 + 300 * math.sin(k * TAU / 10)) for k in range(10)]
    inner = [(960 + 180 * math.cos(k * TAU / 4 + 0.4), 540 + 150 * math.sin(k * TAU / 4 + 0.4)) for k in range(4)]
    fade = 1 - ease_in_out(clamp((t - 0.3) / max(d * 0.6, 0.3)))
    for p in pts:
        q = inner[rnd.randrange(4)]
        line(ctx, [q, p], 5, GREY, fade)
        mini(ctx, p[0], p[1] + 40, 0.6, SKYB, True, 1, fade, t, 1)
    for q in inner:
        line(ctx, [(960, 540), q], 6, INK)
        mini(ctx, q[0], q[1] + 40, 0.7, GOLD, True, 1, 1.0, t, 2)
    mini(ctx, 960, 580, 0.9, CORAL, True, 0, 1.0, t, 3)
    title(ctx, t, "FEWER FRIENDS OF FRIENDS", 960, 120, 80, NAVY, at=0.1)


@shot("d13")
def d13(ctx, t, d):
    # two in three lack opportunities: three pictograms, two of them alone in a box
    grad(ctx, hexc("EAE4FF"), hexc("D9CCF2"))
    for k in range(3):
        x = 500 + k * 460
        if k < 2:
            rrect(ctx, x - 160, 360, 320, 460, 20)
            fillstroke(ctx, hexc("CFC6EA"), 7)
        mini(ctx, x, 760, 2.0, PLUM if k < 2 else MINT, True, 0 if k < 2 else 1, 1.0, t, k)
    big(ctx, t, "2 IN 3", 960, 230, 160, PLUM, 0.2)


@shot("d13", 1)
def d13b(ctx, t, d):
    # 'nowhere to meet people': a map with every pin greyed out
    grad(ctx, hexc("D9F2FF"), hexc("F4FBFF"))
    rrect(ctx, 260, 220, 1400, 640, 40)
    fillstroke(ctx, hexc("D6EED6"), 8)
    for k in range(7):
        line(ctx, [(260, 300 + k * 90), (1660, 280 + k * 95)], 6, WHITE)
    for k, (x, y) in enumerate(((500, 400), (900, 520), (1300, 380), (700, 700), (1400, 680))):
        on = t < 0.3 + 0.2 * k
        circle(ctx, x, y - 30, 30)
        fillstroke(ctx, CORAL if on else GREY, 5)
        line(ctx, [(x, y), (x, y - 10)], 8, INK)
    label(ctx, "NOWHERE TO MEET PEOPLE", 960, 980, 80, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.4))


@shot("d14")
def d14(ctx, t, d):
    # the opportunity is right there: Maya's message lights up next to Dan
    dan_room(ctx, t, True, wx=1500)
    sit_on_bed(ctx, t, DAN, 520, 880, 640, BLUE, 1.0, action="phone", look=(0.3, 0.5), mouth="smile",
               prop="phone")
    glowc(ctx, 1200, 520, 200, MINT, 0.5 + 0.2 * math.sin(t * 4))
    bubble(ctx, 1450, 380, 520, 130, WHITE, -1, a=k_(t, 0.2))
    label(ctx, "want to grab a drink?", 1450, 400, 44, INK, shadow=False, a=k_(t, 0.2))


@shot("d14", 1)
def d14b(ctx, t, d):
    # something else gets in the way: a shadow with an exclamation creeps over the bubble
    grad(ctx, NIGHT, NIGHT2)
    bubble(ctx, 960, 480, 900, 220, WHITE, -1)
    label(ctx, "want to grab a drink?", 960, 500, 70, INK, shadow=False)
    g = ease_in_out(clamp((t - 0.2) / max(d * 0.7, 0.3)))
    ctx.rectangle(-100, -100, 2100 * g, H + 200)
    rgba(ctx, hexc("0E0C20"), 0.7)
    ctx.fill()
    big(ctx, t, "!", 960, 860, 200, CORAL, 0.4)


# ======================================================================== E  the fear
@shot("e1")
def e1(ctx, t, d):
    # Friday night again, Dan's room: he looks at an old photo of the two of them
    with cam(ctx, t, d, 1.0, 1.06, (960, 540), (900, 520)):
        dan_room(ctx, t, True)
        sit_on_bed(ctx, t, DAN, 420, 880, 640, BLUE, 1.0, action="hold", look=(1, 0.2), mouth="smile",
                   blush=0.5)
    card(ctx, 1460, 520, 380, 300, hexc("F6E7C8"), 10, rot=0.06)
    fig(DAN_S, ctx, t, 1400, 640, 0.45, 1, "idle", look=(1, 0), mouth="grin")
    fig(MAYA_S, ctx, t, 1520, 640, 0.45, -1, "idle", look=(-1, 0), mouth="grin")
    chapter(ctx, t, d, 4, "THE FEAR", CORAL)


@shot("e1", 1)
def e1b(ctx, t, d):
    # he has for years: a montage of three small polaroids, school, uni, now
    grad(ctx, hexc("FFE3EC"), hexc("FFC9DA"))
    for k, lab in enumerate(("SCHOOL", "19", "NOW")):
        x = 440 + k * 520
        a = k_(t, 0.2 + 0.3 * k)
        card(ctx, x, 500, 400, 440, WHITE, 10, a=a, rot=0.05 * (k - 1))
        fig(DAN_S, ctx, t, x - 60, 640, 0.5, 1, "idle", look=(1, 0), mouth="grin")
        fig(MAYA_S, ctx, t, x + 60, 640, 0.5, -1, "idle", look=(-1, 0), mouth="smile")
        label(ctx, lab, x, 790, 54, INK, face="Bebas Neue", bold=False, shadow=False, a=a)


@shot("e2")
def e2(ctx, t, d):
    # typing 'me too, let's go'
    grad(ctx, NIGHT, NIGHT2)
    phone(ctx, 960, 560, 1.1, 0.0, screen=hexc("F4F1FF"))
    with screen_clip(ctx, 960, 560, 1.1, 0.0):
        rrect(ctx, -130, -200, 210, 64, 22)
        fillstroke(ctx, WHITE, 4)
        text(ctx, "drink?", -25, -158, INK, align="center", face="Fredoka", size=28)
        msg = "me too, let's go"
        n = int(clamp(t / max(d * 0.8, 0.1)) * len(msg))
        rrect(ctx, -140, 200, 280, 70, 20)
        fillstroke(ctx, hexc("C9F2DF"), 4)
        text(ctx, msg[:n] + ("|" if int(t * 3) % 2 else ""), -125, 246, INK, face="Fredoka", size=28)


@shot("e2", 1)
def e2b(ctx, t, d):
    # deleted three times: a counter 1 2 3 and the backspace key hammered
    grad(ctx, NIGHT2, NIGHT)
    fig(DAN, ctx, t, 560, 1500, 1.9, 1, "phone", look=(1, 0.4), mouth="grit", brow="sad", prop="phone",
        glow=hexc("C9F2DF"))
    n = min(3, 1 + int(t / max(d / 3.0, 0.1)))
    rrect(ctx, 1160, 380, 420, 200, 30)
    fillstroke(ctx, CORAL, 8)
    label(ctx, "DELETE", 1370, 500, 70, WHITE, face="Bebas Neue", bold=False)
    big(ctx, t, f"x{n}", 1370, 820, 170, WHITE, 0.0)


@shot("e3")
def e3(ctx, t, d):
    # 'what if she meant it as friends?': thought bubble with a FRIENDS stamp
    grad(ctx, hexc("EAE4FF"), hexc("D9CCF2"))
    fig(DAN, ctx, t, 500, 1300, 1.5, 1, "chin", look=(1, -0.5), mouth="flat", brow="sad")
    thought(ctx, t, 1260, 360, 860, 260, "just friends?", WHITE, k_(t, 0.2), 80)
    stamp(ctx, t, "FRIENDS", 1260, 720, 0.6, SKYB, 90)


@shot("e3", 1)
def e3b(ctx, t, d):
    # what if he makes it weird and loses her: the friendship photo tears in two
    grad(ctx, hexc("2E2A5C"), NIGHT)
    g = ease_in_out(clamp((t - 0.3) / 0.6))
    for side in (-1, 1):
        ctx.save()
        ctx.translate(960 + side * 90 * g, 540 + 40 * g)
        ctx.rotate(side * 0.15 * g)
        rrect(ctx, -300 if side < 0 else 0, -240, 300, 480, 8)
        fillstroke(ctx, hexc("F6E7C8"), 7)
        ctx.restore()
    fig(DAN_S, ctx, t, 870 - 90 * g, 680 + 40 * g, 0.6, 1, "idle", look=(1, 0), mouth="sad")
    fig(MAYA_S, ctx, t, 1050 + 90 * g, 680 + 40 * g, 0.6, -1, "idle", look=(-1, 0), mouth="sad")


@shot("e4")
def e4(ctx, t, d):
    # six in ten fear rejection: ten pictograms, six step back
    grad(ctx, hexc("FFE9E0"), hexc("FFD2C2"))
    for i in range(10):
        back = i < 6 and t > 0.3 + 0.08 * i
        x = 280 + i * 150
        mini(ctx, x, 760 - (60 if back else 0), 1.4 * (0.85 if back else 1), CORAL if back else GREY, True,
             -1 if back else 0, 1.0, t, i)
    big(ctx, t, "6 IN 10", 960, 300, 200, CORAL, 0.5)


@shot("e4", 1)
def e4b(ctx, t, d):
    # the word REJECTION as a heavy weight hanging over a tiny figure
    grad(ctx, LIGHT, LIGHT2)
    ctx.rectangle(-100, 940, W + 200, 300)
    rgba(ctx, hexc("E6C48E"))
    ctx.fill()
    line(ctx, [(-100, 940), (W + 100, 940)], 8, INK)
    sw = 14 * math.sin(t * 1.4)
    for xx in (700, 1020):
        line(ctx, [(xx, -20), (xx + sw, 140)], 7, INK)
    rrect(ctx, 560 + sw, 140, 600, 190, 30)
    fillstroke(ctx, INK, 7)
    label(ctx, "REJECTION", 860 + sw, 268, 100, WHITE, face="Bebas Neue", bold=False)
    ellipse(ctx, 860, 952, 260, 22)
    rgba(ctx, INK, 0.18)
    ctx.fill()
    fig(DAN_S, ctx, t, 1380, 940, 1.1, -1, "cower", look=(-0.8, -1), mouth="grit", brow="up")


@shot("e5")
def e5(ctx, t, d):
    # that fear grew up online: an awkward moment gets a screenshot flash
    grad(ctx, hexc("EAF4FF"), hexc("D2E6FF"))
    phone(ctx, 960, 560, 1.1, -0.04, screen=hexc("FFF4E0"))
    with screen_clip(ctx, 960, 560, 1.1, -0.04):
        fig(DAN_S, ctx, t, 0, 220, 0.6, 1, "wave", look=(1, 0), mouth="oh", blush=0.8)
    if 0.5 < t < 0.8:
        ctx.rectangle(-100, -100, W + 200, H + 200)
        rgba(ctx, WHITE, 0.7)
        ctx.fill()
    label(ctx, "SCREENSHOT", 960, 1010, 80, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.6))


@shot("e5", 1)
def e5b1(ctx, t, d):
    # shared, kept forever: the same image multiplies into a grid of feeds
    grad(ctx, NIGHT2, NIGHT)
    for i in range(int(clamp(t / max(d * 0.7, 0.1)) * 15) + 1):
        r, c = divmod(i, 5)
        x, y = 280 + c * 340, 250 + r * 290
        rrect(ctx, x - 140, y - 120, 280, 240, 20)
        fillstroke(ctx, WHITE, 5)
        fig(DAN_S, ctx, t, x, y + 90, 0.28, 1, "wave", look=(1, 0), mouth="oh", blush=0.8)
        heart(ctx, x + 100, y - 90, 0.3, CORAL)
    label(ctx, "FOREVER", 960, 1030, 70, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.6))


@shot("e5b")
def e5b(ctx, t, d):
    # Maya knows it from the other side: she stares at a chat that stopped
    grad(ctx, FLATW, hexc("3A2A50"))
    fig(MAYA, ctx, t, 560, 1500, 1.9, 1, "phone", look=(1, 0.4), mouth="flat", brow="sad", prop="phone",
        glow=hexc("F4F1FF"))
    chat(ctx, t, 1340, 540, 0.95, 0.05, [(1, "had fun tonight!"), (1, "drinks again?")], "maya", at=0.2, top="Tom")


@shot("e5b", 1)
def e5b2(ctx, t, d):
    # ghosted twice: two little ghosts drift away with 'seen' tags
    grad(ctx, hexc("EAE4FF"), hexc("D9CCF2"))
    for k in range(2):
        x = 700 + k * 520 + 80 * math.sin(t + k)
        y = 480 - 30 * t - 20 * k
        ctx.new_path()
        ctx.arc(x, y, 110, math.pi, 2 * math.pi)
        ctx.line_to(x + 110, y + 160)
        for j in range(4):
            ctx.line_to(x + 110 - 55 * (j + 0.5), y + 130 + 30 * (j % 2))
        ctx.line_to(x - 110, y + 160)
        ctx.close_path()
        fillstroke(ctx, WHITE, 7, 0.9)
        for ex in (-35, 35):
            circle(ctx, x + ex, y - 10, 14)
            rgba(ctx, INK)
            ctx.fill()
        label(ctx, "seen", x, y + 240, 50, GREY, shadow=False)
    big(ctx, t, "x2", 960, 900, 120, PLUM, 0.4)
    label(ctx, "THIS YEAR", 1500, 900, 60, INK, face="Bebas Neue", bold=False, shadow=False)


@shot("e5c")
def e5c(ctx, t, d):
    # 'I don't care': Maya shrugs to a friend at work, smiling too hard
    cafe(ctx, t, True)
    fig(MAYA, ctx, t, 760, 860, 1.05, 1, "shrug", look=(1, 0), mouth="grin", brow="up")
    fig(FRIENDS[3], ctx, t, 1180, 860, 1.25, -1, "idle", look=(-1, 0), mouth="flat", brow="up")
    bubble(ctx, 420, 150, 400, 110, WHITE, 1, a=k_(t, 0.2))
    label(ctx, "don't care!", 420, 170, 56, INK, shadow=False, a=k_(t, 0.2))


@shot("e5c", 1)
def e5c2(ctx, t, d):
    # a week of checking her phone: seven tiny clocks, a phone lights each time
    grad(ctx, FLATW, hexc("3A2A50"))
    days = "MON TUE WED THU FRI SAT SUN".split()
    for k, dn in enumerate(days):
        x = 220 + k * 245
        a = k_(t, 0.1 + 0.12 * k)
        rrect(ctx, x - 70, 380, 140, 260, 26)
        fillstroke(ctx, INK, 6, a)
        rrect(ctx, x - 58, 394, 116, 232, 18)
        rgba(ctx, hexc("F4F1FF") if int(t * 4 + k) % 3 else GREY, a)
        ctx.fill()
        label(ctx, dn, x, 720, 50, WHITE, face="Bebas Neue", bold=False, a=a)
    label(ctx, "checking. checking.", 960, 900, 64, WHITE, a=k_(t, 0.5))


@shot("e6")
def e6(ctx, t, d):
    # the safest move is no move: Dan on a chessboard, not moving, the clock running
    grad(ctx, LIGHT, LIGHT2)
    for r in range(4):
        for c in range(8):
            rrect(ctx, 400 + c * 140, 300 + r * 140, 140, 140, 0)
            rgba(ctx, hexc("E9D3B0") if (r + c) % 2 else hexc("9C7A55"))
            ctx.fill()
    fig(DAN_S, ctx, t, 820, 860, 1.0, 1, "idle", look=(0, 0), mouth="flat")
    clock(ctx, t, 1640, 300, 110, 9, 20, spin=2.0)
    label(ctx, "NO MOVE", 960, 1010, 90, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.3))


@shot("e7")
def e7(ctx, t, d):
    # you don't get hurt, you don't get anything: a closed door, safe and empty on both sides
    grad(ctx, hexc("EAF4FF"), hexc("D2E6FF"))
    for k, (lab, c) in enumerate((("NO HURT", MINT), ("NO ANYTHING", GREY))):
        x = 600 + 720 * k
        a = k_(t, 0.2 + 0.6 * k)
        rrect(ctx, x - 200, 320, 400, 400, 60)
        fillstroke(ctx, c, 8, a)
        if k == 0:
            line(ctx, [(x - 100, 520), (x - 20, 600), (x + 110, 430)], 30, WHITE, a)
        else:
            line(ctx, [(x - 90, 430), (x + 90, 610)], 30, WHITE, a)
            line(ctx, [(x + 90, 430), (x - 90, 610)], 30, WHITE, a)
        label(ctx, lab, x, 840, 70, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.3 + 0.6 * k))


@shot("e8")
def e8(ctx, t, d):
    # where it gets strange: the room tints pink, Dan's phone glows
    dan_room(ctx, t, True, wx=1500)
    g = k_(t, 0.2, 1.0)
    glowc(ctx, 1060, 560, 700, PINK, 0.35 * g)
    lie_in_bed(ctx, t, DAN, 700, 880, 860, BLUE, 1.0, look=(0.5, -0.2), mouth="oh", prop="phone", glow=PINKL)


@shot("e8", 1)
def e8b(ctx, t, d):
    # a way to skip the fear: a staircase marked FEAR with a pink elevator beside it
    grad(ctx, hexc("EAE4FF"), hexc("D9CCF2"))
    for k in range(6):
        rrect(ctx, 300 + k * 140, 860 - k * 100, 140, 100 + k * 100, 0)
        fillstroke(ctx, hexc("C9B8E8"), 6)
    label(ctx, "FEAR", 650, 420, 90, CORAL, face="Bebas Neue", bold=False, shadow=False)
    y = 860 - 400 * ease_in_out(clamp((t - 0.2) / max(d * 0.7, 0.3)))
    rrect(ctx, 1300, 160, 260, 760, 20)
    fillstroke(ctx, hexc("2A2450"), 7)
    rrect(ctx, 1320, y - 220, 220, 220, 16)
    fillstroke(ctx, PINK, 7)
    fig(DAN_S, ctx, t, 1430, y, 0.55, 1, "idle", look=(0, 0), mouth="smile")


@shot("e9")
def e9(ctx, t, d):
    # never leaves you on read: an instant reply with a heart
    grad(ctx, NIGHT, AIBG)
    glowc(ctx, 960, 560, 600, PINK, 0.3)
    chat(ctx, t, 960, 560, 1.1, 0.03, [(1, "you there?"), (-1, "always :)"), (-1, "<3")], "ai", at=0.1, step=0.35,
         top="Companion")


@shot("e9b")
def e9b(ctx, t, d):
    # Dan isn't the only one: three bedroom windows, each glowing pink
    night_sky(ctx, t)
    for k in range(3):
        x = 360 + k * 600
        rrect(ctx, x - 200, 280, 400, 460, 16)
        fillstroke(ctx, hexc("3A2A50"), 8)
        glowc(ctx, x, 520, 220, PINK, 0.4 + 0.1 * math.sin(t * 3 + k))
        ch = (FRIENDS[0], FRIENDS[1], FRIENDS[4])[k]
        fig(ch, ctx, t, x, 740, 0.75, 1 if k != 1 else -1, "phone", look=(0.4, 0.4), mouth="smile", prop="phone",
            glow=PINKL)


# ======================================================================== F  the part nobody tells you
@shot("f1")
def f1(ctx, t, d):
    # remember the chat: it's an AI companion; a label pins onto the glowing phone
    grad(ctx, NIGHT, AIBG)
    chat(ctx, t, 760, 560, 1.0, -0.05, [(-1, "how was work?"), (1, "long"), (-1, "proud of you")], "ai", at=0.0,
         step=0.3, top="Companion")
    card(ctx, 1380, 520, 560, 200, PINK, 24, rot=0.04, a=k_(t, 0.3))
    label(ctx, "AI COMPANION", 1380, 545, 80, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.3))
    chapter(ctx, t, d, 5, "NOBODY TELLS YOU", PINK)


@shot("f2")
def f2(ctx, t, d):
    # it remembers his day: a little notebook of Dan's facts in pink
    grad(ctx, hexc("3B2F73"), hexc("17142E"))
    card(ctx, 960, 540, 760, 620, hexc("FFE3F1"), 24)
    label(ctx, "REMEMBERS", 960, 330, 80, PINK, face="Bebas Neue", bold=False, shadow=False)
    for k, s_ in enumerate(("exam on Tuesday", "hates his shift", "likes 90s films", "mum's birthday soon")):
        text(ctx, "• " + s_, 680, 440 + 90 * k, INK, a=k_(t, 0.2 + 0.25 * k), face="Fredoka", size=48)


@shot("f2", 1)
def f2b1(ctx, t, d):
    # laughs at his jokes, never busy: a chat full of 'haha' and no 'busy'
    grad(ctx, NIGHT, AIBG)
    chat(ctx, t, 640, 560, 1.0, 0.04, [(1, "joke #47"), (-1, "HAHA"), (1, "joke #48"), (-1, "you're so funny")],
         "ai", at=0.0, step=0.35, top="Companion")
    rrect(ctx, 1160, 420, 520, 200, 30)
    fillstroke(ctx, GREY, 7)
    label(ctx, "BUSY", 1420, 550, 120, WHITE, face="Bebas Neue", bold=False)
    line(ctx, [(1160, 420), (1680, 620)], 18, CORAL)


@shot("f2b")
def f2b(ctx, t, d):
    # 3 a.m.: the clock and a lit phone in a dark room
    grad(ctx, hexc("100E24"), NIGHT)
    clock(ctx, t, 520, 400, 180, 3, 0)
    label(ctx, "3:00 AM", 520, 700, 90, WHITE, face="Bebas Neue", bold=False)
    chat(ctx, t, 1300, 560, 0.95, 0.05, [(1, "can't sleep"), (-1, "i'm here. always.")], "ai", at=0.2, step=0.5,
         top="Companion")


@shot("f2b", 1)
def f2b2(ctx, t, d):
    # agrees with almost everything: a row of YES stamps
    grad(ctx, hexc("FFE3F1"), hexc("FFC9E3"))
    for k in range(6):
        stamp(ctx, t, "YES", 300 + k * 270, 480 + 60 * (k % 2), 0.1 + 0.2 * k, PINK, 90, rot=-0.15 + 0.06 * k)
    label(ctx, "agrees with almost everything", 960, 900, 64, INK, shadow=False, a=k_(t, 0.6))


@shot("f3")
def f3(ctx, t, d):
    # far from alone: a skyline at night, pink pinpricks spread window by window
    night_sky(ctx, t)
    skyline(ctx, t, 760, 3, None, 0.4)
    rnd = random.Random(5)
    for i in range(60):
        if t > 0.1 + 0.03 * i:
            circle(ctx, 100 + rnd.random() * 1720, 380 + rnd.random() * 420, 8)
            rgba(ctx, PINK)
            ctx.fill()
    label(ctx, "FAR FROM ALONE", 960, 1000, 90, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.3))


@shot("f4")
def f4(ctx, t, d):
    # Match + Kinsey Singles in America study: a survey card
    bokeh(ctx, t, hexc("FFE3EC"), hexc("FFF4F8"), 6)
    survey_card(ctx, t, 960, 540, "SINGLES IN AMERICA · 2025", ["Match + Kinsey Institute", "U.S. single adults"],
                CORAL, 1000)


@shot("f4", 1)
def f4b(ctx, t, d):
    # singles at a long row of tables with clipboards
    grad(ctx, hexc("FFF3D6"), hexc("FFE2B0"))
    ctx.rectangle(-100, 900, W + 200, 300)
    rgba(ctx, hexc("E6C48E"))
    ctx.fill()
    line(ctx, [(-100, 900), (W + 100, 900)], 8, INK)
    for k, ch in enumerate(FRIENDS):
        fig(ch, ctx, t, 240 + k * 290, 900, 0.75, 1 if k % 2 else -1, "read", look=(0, 0.6), mouth="talk",
            talk=0.3, prop="book")
    for lx in (140, 940, 1760):
        rrect(ctx, lx, 790, 22, 110, 5)
        fillstroke(ctx, WOOD2, 5)
    rrect(ctx, 100, 760, 1720, 40, 10)
    fillstroke(ctx, WOOD, 7)
    label(ctx, "SINGLES", 960, 200, 110, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.2))


@shot("f5")
def f5(ctx, t, d):
    # one in three: three phones, one glows pink
    grad(ctx, hexc("2E2A5C"), NIGHT)
    for k in range(3):
        x = 520 + k * 440
        ai = k == 2 and t > 0.4
        phone(ctx, x, 540, 0.8, 0.0, screen=PINK if ai else hexc("DDE8FF"))
        if ai:
            glowc(ctx, x, 540, 260, PINK, 0.5)
            heart(ctx, x, 540, 1.2, WHITE)
        else:
            with screen_clip(ctx, x, 540, 0.8, 0.0):
                for j, w in enumerate((200, 150, 220, 120)):
                    side = -1 if j % 2 == 0 else 1
                    bx = -130 if side < 0 else 130 - w
                    rrect(ctx, bx, -200 + 110 * j, w, 70, 22)
                    fillstroke(ctx, WHITE if side < 0 else hexc("C9F2DF"), 4)
    big(ctx, t, "1 IN 3", 960, 1000, 130, PINKL, 0.5)


@shot("f5", 1)
def f5b1(ctx, t, d):
    # 'romantic interaction with an AI': a heart made of chat bubbles
    grad(ctx, hexc("FFE3F1"), hexc("FFC9E3"))
    for i in range(24):
        a_ = i / 24 * TAU
        x = 960 + 16 * math.sin(a_) ** 3 * 22
        y = 520 - (13 * math.cos(a_) - 5 * math.cos(2 * a_) - 2 * math.cos(3 * a_) - math.cos(4 * a_)) * 22
        if t > 0.1 + 0.04 * i:
            rrect(ctx, x - 40, y - 24, 80, 48, 16)
            fillstroke(ctx, PINK if i % 2 else WHITE, 4)
    label(ctx, "GEN Z SINGLES", 960, 960, 80, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.5))


@shot("f5b")
def f5b0(ctx, t, d):
    # nearly half used AI in dating: a ring at 50%
    grad(ctx, hexc("FFE3F1"), hexc("FFC9E3"))
    ring(ctx, t, 640, 540, 250, 0.49, PINK, at=0.1)
    big(ctx, t, "~1/2", 640, 610, 150, INK, 0.3)
    label(ctx, "used AI in dating", 1340, 520, 70, INK, shadow=False, a=k_(t, 0.4))


@shot("f5b", 1)
def f5b2(ctx, t, d):
    # to write a profile: a dating profile writes itself with a sparkle cursor
    grad(ctx, hexc("EAE4FF"), hexc("D9CCF2"))
    phone(ctx, 960, 560, 1.1, 0.0, screen=WHITE)
    with screen_clip(ctx, 960, 560, 1.1, 0.0):
        face_icon(ctx, 0, -180, 80, hexc("F1C9A5"), hexc("4A2E1F"), 1)
        rows = ["Loves films,", "hiking,", "honest talk"]
        total = sum(len(r) for r in rows)
        n = int(clamp(t / max(d * 0.8, 0.1)) * total)
        for j, r in enumerate(rows):
            shown = r[:max(0, n)]
            n -= len(r)
            text(ctx, shown, -120, 0 + 50 * j, INK, face="Fredoka", size=30)
    label(ctx, "+ AI", 1340, 300, 70, PINK, face="Bebas Neue", bold=False, shadow=False)
    label(ctx, "WRITE A PROFILE", 960, 1010, 64, INK, face="Bebas Neue", bold=False, shadow=False)


@shot("f5b", 2)
def f5b3(ctx, t, d):
    # pick an opening line, decide who to message: three suggestion cards, one is picked
    grad(ctx, hexc("FFF3D6"), hexc("FFE2B0"))
    for k, s_ in enumerate(("Hey! Big film fan?", "Coffee or hiking?", "Your dog is great")):
        y = 320 + 200 * k
        sel = k == 1 and t > 0.8
        card(ctx, 960, y, 900, 150, PINK if sel else WHITE, 24, a=k_(t, 0.1 + 0.2 * k))
        label(ctx, s_, 960, y + 20, 56, WHITE if sel else INK, shadow=False, a=k_(t, 0.1 + 0.2 * k))
    label(ctx, "OPENING LINES · WHO TO MESSAGE", 960, 1000, 56, INK, face="Bebas Neue", bold=False, shadow=False)


@shot("f6")
def f6(ctx, t, d):
    # the part nobody tells you: a curtain opens on a pink phone instead of the 'fantasy' screen
    grad(ctx, hexc("3B2F73"), hexc("17142E"))
    g = ease_in_out(clamp((t - 0.2) / 0.8))
    chat(ctx, t, 960, 540, 0.9, 0.0, [(-1, "i'm here"), (1, "me too")], "ai", at=0.0, step=0.3, top="Companion")
    for side in (-1, 1):
        rrect(ctx, 960 + side * (0 + 900 * g) - (960 if side < 0 else 0), -50, 960, H + 100, 0)
        fillstroke(ctx, CORAL, 7)


@shot("f6", 1)
def f6b(ctx, t, d):
    # the rival isn't a fantasy: a 'FANTASY' poster crossed, a chat bubble wears the crown
    grad(ctx, LIGHT, LIGHT2)
    card(ctx, 560, 520, 520, 420, hexc("B8E6FF"), 20)
    label(ctx, "FANTASY", 560, 545, 100, INK, face="Bebas Neue", bold=False, shadow=False)
    line(ctx, [(320, 340), (800, 700)], 18, CORAL)
    bubble(ctx, 1360, 560, 520, 220, PINK, -1)
    label(ctx, "a conversation", 1360, 580, 60, WHITE, shadow=False)
    ctx.new_path()
    ctx.move_to(1260, 400)
    ctx.line_to(1300, 330)
    ctx.line_to(1360, 380)
    ctx.line_to(1420, 330)
    ctx.line_to(1460, 400)
    ctx.close_path()
    fillstroke(ctx, GOLD, 6)


@shot("f7")
def f7(ctx, t, d):
    # costs nothing: the price tag reads $0
    grad(ctx, NIGHT, AIBG)
    phone(ctx, 760, 560, 0.9, -0.05, screen=PINK)
    heart(ctx, 760, 560, 1.4, WHITE)
    price_tag(ctx, 1360, 520, 1.6, "$0", rot=0.1 * math.sin(t * 2), col=MINT)


@shot("f7", 1)
def f7b(ctx, t, d):
    # in your childhood bedroom, can't reject you: Dan in bed, trophies above, pink glow, a 'NO' that never comes
    dan_room(ctx, t, True)
    glowc(ctx, 940, 600, 380, PINK, 0.4)
    sit_on_bed(ctx, t, DAN, 420, 880, 640, BLUE, 1.0, action="phone", look=(0.4, 0.5), mouth="smile",
               prop="phone", glow=PINKL)
    rrect(ctx, 1380, 620, 300, 140, 30)
    fillstroke(ctx, GREY, 6, 0.6)
    label(ctx, "NO", 1530, 715, 90, WHITE, face="Bebas Neue", bold=False, a=0.6)
    line(ctx, [(1380, 620), (1680, 760)], 14, PINK)


@shot("f8")
def f8(ctx, t, d):
    # it fits every gap: three puzzle holes (money, privacy, fear) and a pink piece slides into each
    grad(ctx, hexc("EAE4FF"), hexc("D9CCF2"))
    for k, (lab, c) in enumerate((("NO MONEY", GOLD), ("NO PRIVACY", SKYB), ("NO FEAR", CORAL))):
        x = 420 + k * 540
        rrect(ctx, x - 200, 320, 400, 400, 30)
        fillstroke(ctx, c, 8)
        rrect(ctx, x - 100, 420, 200, 200, 20)
        rgba(ctx, hexc("2A2450"))
        ctx.fill()
        g = ease_out(clamp((t - 0.3 - 0.4 * k) / 0.4))
        rrect(ctx, x - 96, 424 - 500 * (1 - g), 192, 192, 18)
        fillstroke(ctx, PINK, 6)
        label(ctx, lab, x, 840, 64, INK, face="Bebas Neue", bold=False, shadow=False)


@shot("f8", 1)
def f8b(ctx, t, d):
    # the box: four walls around Dan, the fourth wall is a glowing screen
    grad(ctx, hexc("3B2F73"), hexc("17142E"))
    box_walls(ctx, t, 960, 820, 900, 560, ("MONEY", "HOME", "FEAR", "SCREEN"), at=0.1)
    fig(DAN, ctx, t, 960, 800, 0.8, 1, "phone", look=(0.4, 0.5), mouth="flat", prop="phone", glow=PINKL)


@shot("f9")
def f9(ctx, t, d):
    # exactly what makes it dangerous: a cosy pink room, a warning triangle fades in
    grad(ctx, hexc("FFE3F1"), hexc("FFC9E3"))
    glowc(ctx, 960, 540, 600, PINK, 0.4)
    g = k_(t, 0.3, 0.5)
    ctx.new_path()
    ctx.move_to(960, 260)
    ctx.line_to(1240, 760)
    ctx.line_to(680, 760)
    ctx.close_path()
    fillstroke(ctx, GOLD, 12, g)
    label(ctx, "!", 960, 700, 300, INK, face="Bebas Neue", bold=False, shadow=False, a=g)


@shot("f10")
def f10(ctx, t, d):
    # the thing you're avoiding: a big rickety bridge labelled AWKWARD, RISKY, REAL
    grad(ctx, hexc("D9F2FF"), hexc("F4FBFF"))
    ctx.rectangle(-100, 800, 600, 400)
    rgba(ctx, hexc("BFE3C0"))
    ctx.fill()
    ctx.rectangle(1420, 800, 700, 400)
    rgba(ctx, hexc("BFE3C0"))
    ctx.fill()
    for k in range(10):
        x = 500 + k * 92
        y = 800 + 40 * math.sin(math.pi * k / 9) + 6 * math.sin(t * 3 + k)
        rrect(ctx, x, y, 80, 24, 6)
        fillstroke(ctx, WOOD, 5)
    for k, lab in enumerate(("AWKWARD", "RISKY", "REAL")):
        label(ctx, lab, 640 + k * 320, 680, 60, CORAL, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.2 + 0.3 * k))
    fig(DAN_S, ctx, t, 300, 800, 0.9, 1, "idle", look=(1, 0), mouth="flat")
    fig(MAYA_S, ctx, t, 1640, 800, 0.9, -1, "wave", look=(-1, 0), mouth="smile")


@shot("f10", 1)
def f10b1(ctx, t, d):
    # the only thing that leads anywhere: a signpost with one road
    grad(ctx, hexc("FFE8CC"), hexc("F7D2A8"))
    line(ctx, [(960, 300), (960, 920)], 20, INK)
    for k, (lab, ok) in enumerate((("APP · nowhere", False), ("REAL TALK · somewhere", True))):
        y = 340 + 180 * k
        ctx.save()
        ctx.translate(960, y)
        ctx.rotate(0.03 * math.sin(t * 2 + k))
        rrect(ctx, -40 if ok else -560, 0, 600, 120, 16)
        fillstroke(ctx, MINT if ok else GREY, 7)
        text(ctx, lab, 260 if ok else -260, 80, INK, align="center", face="Bebas Neue", size=56, bold=False)
        ctx.restore()


@shot("f10b")
def f10b(ctx, t, d):
    # real people are slower: a snail-mail envelope vs an instant reply
    grad(ctx, LIGHT, LIGHT2)
    fig(MAYA, ctx, t, 600, 1040, 1.05, 1, "phone", look=(0.4, 0.4), mouth="flat", prop="phone")
    for k in range(3):
        circle(ctx, 960 + k * 50, 400 + 8 * math.sin(t * 3 + k), 16)
        rgba(ctx, GREY)
        ctx.fill()
    label(ctx, "slower. messier.", 1360, 420, 70, INK, shadow=False, a=k_(t, 0.3))
    label(ctx, "sometimes: no.", 1360, 540, 70, CORAL, shadow=False, a=k_(t, 0.8))


@shot("f10b", 1)
def f10b2(ctx, t, d):
    # that's how you know they're real: Maya's real face vs a perfect pink avatar
    grad(ctx, hexc("FFE3EC"), hexc("FFC9DA"))
    fig(MAYA, ctx, t, 700, 1400, 1.6, 1, "talk", look=(1, 0), mouth="smirk", brow="up", talk=0.4)
    rrect(ctx, 1220, 340, 360, 360, 80)
    fillstroke(ctx, PINK, 8, 0.7)
    heart(ctx, 1400, 520, 1.6, WHITE, a=0.7)
    label(ctx, "REAL", 700, 200, 120, CORAL, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.3))


@shot("f11")
def f11(ctx, t, d):
    # the honest part: a magnifier over the fine print
    grad(ctx, hexc("EAF4FF"), hexc("D2E6FF"))
    card(ctx, 960, 540, 1100, 640, WHITE, 16)
    for k in range(8):
        line(ctx, [(500, 300 + 60 * k), (1420, 300 + 60 * k)], 6, hexc("D9D6E6"))
    mx = 760 + 400 * (0.5 + 0.5 * math.sin(t * 1.2))
    circle(ctx, mx, 520, 130)
    fillstroke(ctx, hexc("FFF6CC"), 14)
    label(ctx, "fine print", mx, 540, 46, INK, shadow=False)
    label(ctx, "THE HONEST PART", 960, 160, 90, NAVY, face="Bebas Neue", bold=False, shadow=False)


@shot("f12")
def f12(ctx, t, d):
    # most data is American: a US-shaped blob with a flag pin, the rest of the globe grey
    grad(ctx, hexc("D9F2FF"), hexc("F4FBFF"))
    circle(ctx, 960, 560, 360)
    fillstroke(ctx, hexc("BFE6FF"), 8)
    ellipse(ctx, 820, 470, 170, 100)
    fillstroke(ctx, CORAL, 6)
    for x, y, r in ((1120, 430, 70), (1060, 650, 90), (780, 720, 60)):
        ellipse(ctx, x, y, r, r * 0.6)
        fillstroke(ctx, hexc("D6D2DC"), 5)
    label(ctx, "MOSTLY U.S. DATA", 960, 1010, 80, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.3))


@shot("f12", 1)
def f12b(ctx, t, d):
    # the newest surveys: run with a dating app and a magazine
    grad(ctx, LIGHT, LIGHT2)
    for k, (lab, c) in enumerate((("DATING APP", CORAL), ("MAGAZINE", PLUM))):
        x = 620 + 680 * k
        card(ctx, x, 480, 460, 300, c, 24, a=k_(t, 0.2 + 0.4 * k))
        label(ctx, lab, x, 500, 72, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.2 + 0.4 * k))
    label(ctx, "they have a stake in the topic", 960, 860, 64, INK, shadow=False, a=k_(t, 0.8))


@shot("f12", 2)
def f12c(ctx, t, d):
    # a stake: a grain of salt shaker sprinkles on the survey cards
    grad(ctx, hexc("EAE4FF"), hexc("D9CCF2"))
    card(ctx, 960, 640, 800, 360, WHITE, 24)
    label(ctx, "NEW SURVEYS", 960, 660, 90, NAVY, face="Bebas Neue", bold=False, shadow=False)
    ctx.save()
    ctx.translate(1240, 280)
    ctx.rotate(2.6 + 0.2 * math.sin(t * 6))
    rrect(ctx, -60, -110, 120, 220, 30)
    fillstroke(ctx, WHITE, 7)
    ctx.restore()
    for k in range(14):
        y = 380 + ((t * 300 + k * 40) % 260)
        circle(ctx, 1160 + 30 * math.sin(k), y, 6)
        rgba(ctx, GREY)
        ctx.fill()
    label(ctx, "a grain of salt", 960, 1000, 60, INK, shadow=False, a=k_(t, 0.3))


@shot("f13")
def f13(ctx, t, d):
    # can't prove cause: two gears turning together, arrows uncertain
    grad(ctx, LIGHT, LIGHT2)
    for k, (x, c, dirn) in enumerate(((760, SKYB, 1), (1160, CORAL, -1))):
        ctx.save()
        ctx.translate(x, 540)
        ctx.rotate(dirn * t * 1.2)
        for j in range(10):
            ctx.save()
            ctx.rotate(j * TAU / 10)
            rrect(ctx, -26, -200, 52, 60, 8)
            fillstroke(ctx, c, 5)
            ctx.restore()
        circle(ctx, 0, 0, 160)
        fillstroke(ctx, c, 8)
        ctx.restore()
    label(ctx, "?", 960, 300, 140, INK, shadow=False)
    label(ctx, "GO TOGETHER ≠ CAUSE", 960, 940, 80, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.3))


@shot("f13", 1)
def f13b(ctx, t, d):
    # they show what goes together: two lines on a chart moving in step
    grad(ctx, hexc("EAF4FF"), hexc("D2E6FF"))
    p1 = [(k, 40 + 5 * k) for k in range(7)]
    p2 = [(k, 30 + 5 * k + 2 * math.sin(k)) for k in range(7)]
    graph_line(ctx, t, p1, 300, 820, 1320, 520, PINK, 0.1, 1.2, vmin=20, vmax=80)
    graph_line(ctx, t, p2, 300, 820, 1320, 520, SKYB, 0.3, 1.2, vmin=20, vmax=80)
    line(ctx, [(280, 830), (1640, 830)], 8, INK)
    title(ctx, t, "WHAT GOES TOGETHER", 960, 170, 90, NAVY, at=0.2)


@shot("f14")
def f14(ctx, t, d):
    # some choose less, happily: a young woman reading in a sunny park, content
    grad(ctx, hexc("9FD3FF"), hexc("FFEBD0"))
    ctx.rectangle(-100, 860, W + 200, 300)
    rgba(ctx, hexc("BFE3C0"))
    ctx.fill()
    glowc(ctx, 1600, 220, 200, GOLD, 0.6)
    circle(ctx, 1600, 220, 70)
    fillstroke(ctx, GOLD, 5)
    bh = seat_h(FRIENDS[3], 1.3) - 6
    for lx in (640, 1160):
        rrect(ctx, lx, 860 - bh + 20, 20, bh - 20, 5)
        fillstroke(ctx, INK, 4)
    rrect(ctx, 580, 860 - bh - 190, 680, 40, 10)
    fillstroke(ctx, WOOD, 6)
    rrect(ctx, 580, 860 - bh - 120, 680, 40, 10)
    fillstroke(ctx, WOOD, 6)
    rrect(ctx, 580, 860 - bh, 680, 32, 10)
    fillstroke(ctx, WOOD2, 6)
    register_seat(ctx, 580, 1260, 860 - bh)
    fig(FRIENDS[3], ctx, t, 900, 860, 1.3, 1, "read", look=(1, 0.4), mouth="smile", prop="book", seat=True)
    label(ctx, "A CHOICE", 960, 160, 100, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.3))


@shot("f14", 1)
def f14b(ctx, t, d):
    # not a crisis: a red alarm switch flips to green
    grad(ctx, LIGHT, LIGHT2)
    g = ease_in_out(clamp((t - 0.3) / 0.5))
    circle(ctx, 960, 480, 200)
    fillstroke(ctx, mix(CORAL, MINT, g), 10)
    label(ctx, "CRISIS?" if g < 0.5 else "CHOICE", 960, 520, 100, WHITE, face="Bebas Neue", bold=False)
    label(ctx, "not every 'no' is a problem", 960, 860, 64, INK, shadow=False, a=k_(t, 0.6))


@shot("f14b")
def f14b0(ctx, t, d):
    # fewer young people in a couple: pairs of pictograms, some pairs split apart
    grad(ctx, hexc("EAF4FF"), hexc("D2E6FF"))
    for k in range(5):
        x = 260 + k * 350
        split = k >= 3 and t > 0.4
        dx = 60 if split else 30
        mini(ctx, x - dx, 760, 1.3, SKYB, True, 1 if not split else 0, 1.0, t, k)
        mini(ctx, x + dx, 760, 1.3, CORAL, True, 1 if not split else 0, 1.0, t, k + 5)
        if not split:
            heart(ctx, x, 560, 0.5, CORAL)
    title(ctx, t, "FEWER COUPLES", 960, 200, 100, NAVY, at=0.2)


@shot("f14b", 1)
def f14b1(ctx, t, d):
    # 42% → 32% living with a partner, 2014 to 2024
    grad(ctx, LIGHT, LIGHT2)
    bars(ctx, t, [42, 32], 560, 860, 800, 520, [MINT, GREY], ["2014", "2024"], at=0.1, gap=200, vmax=50)
    label(ctx, "under 30 · living with a partner", 960, 180, 64, INK, shadow=False, a=k_(t, 0.3))


@shot("f14b", 2)
def f14b2(ctx, t, d):
    # a couch for two with one person on it, the other cushion still plumped
    maya_flat(ctx, t, False)
    sofa_for(ctx, MAYA, 560, 880, 720, CORAL)
    fig(MAYA, ctx, t, 760, 880, 1.0, 1, "read", look=(0.3, 0.5), mouth="flat", prop="book", seat=True)
    label(ctx, "10 YEARS: -10 POINTS", 960, 160, 80, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.3))


@shot("f15")
def f15(ctx, t, d):
    # the pattern is hard to ignore: four icons line up into one row
    grad(ctx, hexc("EAE4FF"), hexc("D9CCF2"))
    g = ease_in_out(clamp((t - 0.1) / 0.9))
    for k, (sym, c) in enumerate((("$", GOLD), ("HOME", SKYB), ("FEAR", CORAL), ("AI", PINK))):
        sx, sy = (300, 1620, 420, 1500)[k], (260, 300, 820, 800)[k]
        x = sx + (420 + k * 360 - sx) * g
        y = sy + (540 - sy) * g
        rrect(ctx, x - 130, y - 130, 260, 260, 50)
        fillstroke(ctx, c, 8)
        label(ctx, sym, x, y + 30, 90 if len(sym) < 3 else 70, WHITE, face="Bebas Neue", bold=False)
    label(ctx, "ONE PATTERN", 960, 900, 90, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.8))


@shot("f15", 1)
def f15b(ctx, t, d):
    # they didn't stop wanting connection: a thread between two windows, still taut
    night_sky(ctx, t)
    for x in (420, 1500):
        rrect(ctx, x - 160, 300, 320, 360, 14)
        fillstroke(ctx, hexc("FFE6A8"), 8)
    fig(DAN_S, ctx, t, 420, 640, 0.7, 1, "phone", look=(1, 0), mouth="smile", prop="phone")
    fig(MAYA_S, ctx, t, 1500, 640, 0.7, -1, "phone", look=(-1, 0), mouth="smile", prop="phone")
    sag = 30 + 10 * math.sin(t * 2)
    ctx.new_path()
    ctx.move_to(580, 420)
    ctx.curve_to(900, 420 + sag, 1020, 420 + sag, 1340, 420)
    ctx.set_line_width(6)
    rgba(ctx, CORAL)
    ctx.stroke()
    heart(ctx, 960, 420 + sag * 0.75, 0.6, CORAL)


@shot("f16")
def f16(ctx, t, d):
    # expensive, crowded out, scary: three labels stack onto the thread
    grad(ctx, hexc("2E2A5C"), NIGHT)
    for k, (lab, c) in enumerate((("EXPENSIVE", GOLD), ("CROWDED OUT", SKYB), ("SCARY", CORAL))):
        a = k_(t, 0.1 + 0.35 * k)
        card(ctx, 960, 260 + 200 * k, 760, 150, c, 24, a=a, rot=0.03 * (k - 1))
        label(ctx, lab, 960, 285 + 200 * k, 90, WHITE, face="Bebas Neue", bold=False, a=a)


@shot("f16", 1)
def f16b(ctx, t, d):
    # and a competitor that never says no: the pink phone takes a podium, grinning hearts
    grad(ctx, hexc("3B2F73"), hexc("17142E"))
    rrect(ctx, 760, 700, 400, 260, 10)
    fillstroke(ctx, GOLD, 8)
    label(ctx, "1", 960, 880, 120, INK, face="Bebas Neue", bold=False, shadow=False)
    phone(ctx, 960, 430, 0.7, 0.05 * math.sin(t * 2), screen=PINK)
    heart(ctx, 960, 430, 1.0, WHITE)
    label(ctx, "never says no", 960, 1030, 64, PINKL, a=k_(t, 0.4))


# ======================================================================== G  Friday, again
@shot("g1")
def g1(ctx, t, d):
    # back to Friday, 9:20
    dan_room(ctx, t, True)
    lie_in_bed(ctx, t, DAN, 300, 880, 820, BLUE, 1.0, look=(0.6, -0.2), mouth="flat", prop="phone", glow=PINKL)
    clock(ctx, t, 1250, 470, 110, 9, 20)
    chapter(ctx, t, d, 6, "FRIDAY, AGAIN", MINT)


@shot("g2")
def g2(ctx, t, d):
    # he looks at the AI chat
    grad(ctx, NIGHT, AIBG)
    fig(DAN, ctx, t, 520, 1500, 1.9, 1, "phone", look=(1, 0.4), mouth="flat", prop="phone", glow=PINKL)
    chat(ctx, t, 1320, 540, 0.95, 0.04, [(-1, "stay with me?"), (-1, "<3")], "ai", at=0.1, step=0.4, top="Companion")


@shot("g2", 1)
def g2b(ctx, t, d):
    # then at Maya's message, still sitting there
    grad(ctx, NIGHT2, hexc("3B3570"))
    fig(DAN, ctx, t, 1400, 1500, 1.9, -1, "phone", look=(-1, 0.4), mouth="oh", prop="phone", glow=hexc("C9F2DF"))
    chat(ctx, t, 600, 540, 0.95, -0.04, [(-1, "want to grab a drink?")], "maya", at=0.0, top="Maya")
    label(ctx, "still there", 600, 960, 56, WHITE, a=k_(t, 0.4))


@shot("g3")
def g3(ctx, t, d):
    # he closes the app: the pink icon shrinks and goes dark
    grad(ctx, hexc("3B2F73"), hexc("17142E"))
    g = ease_in_out(clamp((t - 0.2) / 0.6))
    s = 1 - 0.7 * g
    ctx.save()
    ctx.translate(960, 520)
    ctx.scale(s, s)
    rrect(ctx, -170, -170, 340, 340, 80)
    fillstroke(ctx, mix(PINK, GREY, g), 10)
    heart(ctx, 0, 10, 2.2, WHITE, lw=8)
    ctx.restore()
    label(ctx, "CLOSED", 960, 880, 100, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.7))


@shot("g4")
def g4(ctx, t, d):
    # he types the reply
    grad(ctx, NIGHT, NIGHT2)
    phone(ctx, 960, 560, 1.1, 0.0, screen=hexc("F4F1FF"))
    with screen_clip(ctx, 960, 560, 1.1, 0.0):
        rrect(ctx, -130, -200, 250, 64, 22)
        fillstroke(ctx, WHITE, 4)
        text(ctx, "grab a drink?", -5, -158, INK, align="center", face="Fredoka", size=26)
        msg = "sorry, just saw this. still up for that drink?"
        n = int(clamp(t / max(d * 0.85, 0.1)) * len(msg))
        part = msg[:n]
        for j, chunk in enumerate((part[:22], part[22:])):
            rrect(ctx, -140, 120 + 60 * j, 280, 54, 16)
            fillstroke(ctx, hexc("C9F2DF"), 3, 1.0 if chunk else 0.0)
            text(ctx, chunk, -128, 156 + 60 * j, INK, face="Fredoka", size=24)


@shot("g5")
def g5(ctx, t, d):
    # three dots, then: only if you're buying
    grad(ctx, FLATW, hexc("3A2A50"))
    fig(MAYA, ctx, t, 560, 1500, 1.9, 1, "phone", look=(1, 0.4), mouth="smirk", prop="phone", glow=hexc("F4F1FF"))
    chat(ctx, t, 1340, 540, 0.95, 0.04, [(1, "still up for that drink?")] +
         ([(-1, "only if you're buying")] if t > d * 0.5 else []), "maya", at=0.0, typing=t < d * 0.5, top="Dan")


@shot("g6")
def g6(ctx, t, d):
    # he laughs, he's broke, he goes: Dan jogs out the front door counting coins
    grad(ctx, NIGHT, NIGHT2)
    ctx.rectangle(-100, 900, W + 200, 300)
    rgba(ctx, hexc("2A2650"))
    ctx.fill()
    door(ctx, 360, 900, 260, 520, WOOD, open_k=0.8, light=AMBER)
    x = walk(DAN, ctx, t, d, 420, 1500, 900, "run", mouth="grin")
    for k in range(3):
        coin(ctx, x + 40 + 30 * k, 520 - 40 * abs(math.sin(t * 5 + k)), 20, spin=t * 6 + k)


@shot("g6b")
def g6b(ctx, t, d):
    # the bar: Dan and Maya on stools, talking
    with cam(ctx, t, d, 1.0, 1.05, (960, 560), (960, 540)):
        bar_set(ctx, t)
        counter(ctx, 760)
        stool(ctx, DAN, 760, 900, 0.95)
        stool(ctx, MAYA, 1160, 900, 0.95)
        fig(DAN, ctx, t, 760, 900, 0.95, 1, "talk", look=(1, 0), mouth="talk", talk=0.8, seat=True)
        fig(MAYA, ctx, t, 1160, 900, 0.95, -1, "talk", look=(-1, 0), mouth="smile", seat=True)


@shot("g6b", 1)
def g6b2(ctx, t, d):
    # about his mum's voice: Dan imitates 'dinner's ready, sweetie!', Maya laughs
    bar_set(ctx, t)
    fig(DAN, ctx, t, 640, 1400, 1.6, 1, "talk", look=(1, 0), mouth="open", talk=1.0, brow="up")
    fig(MAYA, ctx, t, 1360, 1400, 1.6, -1, "idle", look=(-1, 0), mouth="grin")
    bubble(ctx, 760, 220, 560, 140, WHITE, 1, a=k_(t, 0.2))
    label(ctx, "\"sweetie!\"", 760, 240, 70, INK, shadow=False, a=k_(t, 0.2))


@shot("g6c")
def g6c(ctx, t, d):
    # he admits the app, bright red
    bar_set(ctx, t)
    fig(DAN, ctx, t, 760, 1400, 1.6, 1, "head_hands", look=(1, 0.3), mouth="grit", blush=1.0)
    phone(ctx, 1300, 600, 0.6, 0.1, screen=PINK)
    heart(ctx, 1300, 600, 0.9, WHITE)


@shot("g6c", 1)
def g6c2(ctx, t, d):
    # Maya laughs so hard she nearly falls off her stool
    bar_set(ctx, t)
    counter(ctx, 760)
    stool(ctx, MAYA, 1100, 900, 0.95)
    stool(ctx, DAN, 700, 900, 0.95)
    # she rocks on her stool laughing (pivot = the seat, so she stays on it)
    tilt = 0.10 * math.sin(t * 5)
    py = 900 - seat_h(MAYA, 0.95)
    ctx.save()
    ctx.translate(1100, py)
    ctx.rotate(tilt)
    ctx.translate(-1100, -py)
    fig(MAYA, ctx, t, 1100, 900, 0.95, -1, "cheer", look=(-1, -0.3), mouth="open", brow="up", seat=True)
    ctx.restore()
    fig(DAN, ctx, t, 700, 900, 0.95, 1, "shrug", look=(1, 0), mouth="grin", blush=0.8, seat=True)
    for k in range(3):
        label(ctx, "HA", 1300 + 90 * k, 300 - 30 * k + 10 * math.sin(t * 6 + k), 70, GOLD, face="Bebas Neue", bold=False)


@shot("g6d")
def g6d(ctx, t, d):
    # then she shows him hers: Maya turns her phone, a pink app icon on it too
    bar_set(ctx, t)
    fig(MAYA, ctx, t, 1300, 1400, 1.6, -1, "hold", look=(-1, 0), mouth="smirk", blush=0.6)
    phone(ctx, 900, 560, 0.8, -0.1, screen=PINK)
    heart(ctx, 900, 560, 1.1, WHITE)


@shot("g7")
def g7(ctx, t, d):
    # not broken, boxed in: the box from before, Dan pushes one wall
    grad(ctx, hexc("3B2F73"), hexc("17142E"))
    box_walls(ctx, t, 960, 820, 900, 560, ("MONEY", "HOME", "FEAR", "SCREEN"), at=0.0)
    fig(DAN, ctx, t, 1260, 800, 0.8, 1, "reach", look=(1, 0), mouth="grit")
    label(ctx, "BOXED IN", 960, 120, 110, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.3))


@shot("g8")
def g8(ctx, t, d):
    # the way out: one wall becomes a door that swings open
    grad(ctx, hexc("3B2F73"), hexc("17142E"))
    door(ctx, 960, 900, 360, 640, SKYB, open_k=ease_out(clamp((t - 0.3) / 1.0)), light=GOLD)
    fig(DAN_S, ctx, t, 760, 900, 1.2, 1, "idle", look=(1, -0.2), mouth="oh")


@shot("g8", 1)
def g8b1(ctx, t, d):
    # one message you're scared to send: a finger hovers over SEND
    grad(ctx, NIGHT, NIGHT2)
    phone(ctx, 960, 560, 1.1, 0.0, screen=hexc("F4F1FF"))
    with screen_clip(ctx, 960, 560, 1.1, 0.0):
        rrect(ctx, -130, -60, 260, 120, 22)
        fillstroke(ctx, hexc("C9F2DF"), 4)
        text(ctx, "still up for", 0, -12, INK, align="center", face="Fredoka", size=28)
        text(ctx, "that drink?", 0, 30, INK, align="center", face="Fredoka", size=28)
        rrect(ctx, -140, 150, 280, 80, 30)
        fillstroke(ctx, MINT, 5)
        text(ctx, "SEND", 0, 205, WHITE, align="center", face="Bebas Neue", size=56, bold=False)
    circle(ctx, 1000, 800 - 40 * math.sin(t * 2.4), 46)
    fillstroke(ctx, hexc("F1C9A5"), 6)


@shot("g8b")
def g8b(ctx, t, d):
    # not because a survey says so: survey cards blow away
    grad(ctx, LIGHT, LIGHT2)
    for k in range(5):
        x = 400 + k * 280 + 500 * ease_in(clamp((t - 0.2 - 0.1 * k) / 1.0))
        card(ctx, x, 480 + 60 * (k % 2), 240, 300, WHITE, 16, rot=0.1 * k + t * 0.5 * (k % 2))
        line(ctx, [(x - 80, 460), (x + 80, 460)], 6, GREY)
        line(ctx, [(x - 80, 520), (x + 60, 520)], 6, GREY)
    label(ctx, "not because a survey says so", 960, 960, 64, INK, shadow=False, a=k_(t, 0.3))


@shot("g8b", 1)
def g8b2(ctx, t, d):
    # a drink with a real person: two glasses clink, a little expensive, a little scary
    bar_set(ctx, t)
    counter(ctx, 760)
    g = ease_out(clamp((t - 0.3) / 0.4))
    for side in (-1, 1):
        x = 960 + side * (220 - 160 * g)
        rrect(ctx, x - 60, 520, 120, 200, 20)
        fillstroke(ctx, hexc("FFE6A8"), 7)
    if g > 0.95:
        for k in range(6):
            an = k * TAU / 6
            line(ctx, [(960 + 70 * math.cos(an), 520 + 70 * math.sin(an)),
                       (960 + 120 * math.cos(an), 520 + 120 * math.sin(an))], 6, GOLD)


@shot("g8b", 2)
def g8b3(ctx, t, d):
    # the one thing an app can't give you: Dan and Maya laughing at the bar, phones face down
    with cam(ctx, t, d, 1.05, 1.0, (960, 540), (960, 560)):
        bar_set(ctx, t)
        counter(ctx, 760)
        stool(ctx, DAN, 800, 900, 0.95)
        stool(ctx, MAYA, 1120, 900, 0.95)
        fig(DAN, ctx, t, 800, 900, 0.95, 1, "talk", look=(1, 0), mouth="grin", talk=0.4, seat=True)
        fig(MAYA, ctx, t, 1120, 900, 0.95, -1, "idle", look=(-1, 0), mouth="grin", seat=True)
        for x in (900, 1020):
            rrect(ctx, x - 40, 740, 80, 20, 6)
            rgba(ctx, INK)
            ctx.fill()


@shot("g9")
def g9(ctx, t, d):
    # send it to someone: a share arrow flies from the phone to a friend
    grad(ctx, hexc("FFE8CC"), hexc("F7D2A8"))
    phone(ctx, 600, 560, 0.9, -0.05, screen=hexc("F4F1FF"))
    with screen_clip(ctx, 600, 560, 0.9, -0.05):
        text(ctx, "SHARE", 0, -220, INK, align="center", face="Bebas Neue", size=56, bold=False)
        for j in range(4):
            face_icon(ctx, -90 + 60 * j, -110, 24, Char.SKINS[j], (INK, WOOD2, GOLD, PLUM)[j], 1)
        rrect(ctx, -120, 40, 240, 70, 20)
        fillstroke(ctx, CORAL, 4)
        text(ctx, "Send", 0, 88, WHITE, align="center", face="Fredoka", size=32)
    g = ease_in_out(clamp((t - 0.2) / 1.0))
    x = 760 + 680 * g
    y = 420 - 200 * math.sin(math.pi * g)
    ctx.new_path()
    ctx.move_to(x - 40, y - 30)
    ctx.line_to(x + 50, y)
    ctx.line_to(x - 40, y + 30)
    ctx.close_path()
    fillstroke(ctx, CORAL, 6)
    fig(FRIENDS[2], ctx, t, 1500, 1000, 1.0, -1, "wave", look=(-1, 0), mouth="smile")


@shot("g9", 1)
def g9b(ctx, t, d):
    # subscribe: Dan and Maya walk out of the bar together under the streetlights
    night_sky(ctx, t)
    skyline(ctx, t, 820, 6, None, 0.5)
    ctx.rectangle(-100, 900, W + 200, 300)
    rgba(ctx, hexc("2A2650"))
    ctx.fill()
    walk(MAYA, ctx, t, d, 160, 900, 900, mouth="grin")
    walk(DAN, ctx, t, d, 420, 1160, 900, mouth="talk", talk=0.6)
    rrect(ctx, 1460, 380, 380, 110, 30)
    fillstroke(ctx, CORAL, 7)
    label(ctx, "SUBSCRIBE", 1650, 455, 64, WHITE, face="Bebas Neue", bold=False)


@shot("g9", 2)
def g9c(ctx, t, d):
    # next time: the loneliest generation? a single lit window in a dark block
    night_sky(ctx, t)
    rrect(ctx, 560, 240, 800, 700, 10)
    fillstroke(ctx, hexc("2A2650"), 8)
    for r in range(4):
        for c in range(4):
            on = (r, c) == (2, 1)
            rrect(ctx, 610 + c * 190, 290 + r * 160, 140, 110, 8)
            fillstroke(ctx, hexc("FFE6A8") if on else hexc("3A3570"), 5)
    label(ctx, "NEXT: THE LONELIEST GENERATION?", 960, 1020, 70, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.3))


@shot("end")
def end(ctx, t, d):
    # end screen: room for subscribe + video elements, a soft moving background
    bokeh(ctx, t, hexc("3B2F73"), hexc("17142E"), 11, col=PINKL, a=0.15)
    label(ctx, "WHYFORIA", 960, 160, 110, WHITE, face="Bebas Neue", bold=False)
    for k in range(6):
        heart(ctx, 200 + 300 * k, 980 - ((t * 60 + k * 70) % 200), 0.5, PINKL if k % 2 else CORAL, a=0.5)


def ease_in(x):
    return x * x
