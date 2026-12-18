"""Whyforia ep. 007 (Your Phone Is Destroying Your Life. Here's the Whole Timeline.) — every shot.

Central metaphor (plans/ep007-visual.md): THE SAME SOFA, the same fixed camera, the same screen-light on Dan's
face; everything around him changes (wallpaper, people, the phone, the light outside). A typewriter date sits in
the top-left corner of every sofa shot. Numbers leave the room into bright diagram shots, then we come back.
Rules: no shot over 5 s, every cut a new drawing, every face has a mouth, elbows forward, walking locked to the
ground, seated people sit on drawn furniture, everyone at the same scale in a shot, big text light with a thick
dark contour, text inside its boxes, no real logos, no sources on screen.
"""
import math
import random

from engine import W, H, rgba, text, rrect, clamp, ease_in_out, ease_out
from kit02 import (INK, CREAM, WHITE, NIGHT, NIGHT2, DUSK, PLUM, AMBER, GOLD, CORAL, ROSE, MINT, TEAL, SKYB,
                   BLUE, GREY, PAPER, WOOD, WOOD2, BRICK, Char, walk, mini, label, chapter, grad, glowc, stars, moon,
                   skyline, phone, screen_clip, bubble, ring, confetti, bokeh, stamp, card, heart, face_icon, table,
                   chair, steam)
from kit27 import hexc, mix, line, circle, ellipse, fillstroke, outline, pop, cam, TAU
from scenes_ep004 import (k_, fig, bars, title, calendar, graph_line, floor_room, doorway, crowd, cot, ai_eye,
                          headline)
from scenes_ep005 import (big, SEATS, register_seat, seat_h, sofa_for, seat_chair, at_laptop, lie_in_bed, clock,
                          door, thought, name_tag, people_grid, tall_bed)

SHOTS = {}


_STAMPS = []


def shot(lid, part=0):
    """Register a shot. Chapter stamps asked for with chap() are drawn last, over the finished picture."""
    def deco(fn):
        def run(ctx, t, d):
            del _STAMPS[:]
            fn(ctx, t, d)
            for args in _STAMPS:
                chapter(ctx, *args)
            del _STAMPS[:]
        run.__name__ = fn.__name__
        SHOTS[(lid, part)] = run
        return fn
    return deco


# ------------------------------------------------------------------ cast (Dan and Maya age with the film)
SK_D = hexc("F1C9A5")
SK_M = hexc("B07A55")
DAN = Char("dan", seed=1, skin=SK_D)                                                            # 24
DAN31 = Char("dan", seed=1, skin=SK_D, hood=False, body=hexc("3D7EA6"))                         # 31-36
DAN45 = Char("dan", seed=1, skin=SK_D, hood=False, body=hexc("5E6C84"), hair=hexc("6E6259"))   # 42-49
DAN58 = Char("dan", seed=1, skin=SK_D, hood=False, body=hexc("7A6E8E"), hair=hexc("A9A4A0"), glasses=True,
             wrinkles=True)                                                                        # 58
DAN_OLD = Char("dan", seed=1, skin=SK_D, hood=False, body=hexc("6C7A89"), hair=hexc("F2F2F2"),
               hair_style="old", glasses=True, wrinkles=True)                                     # 77-80
MAYA = Char("maya", seed=2, skin=SK_M, hair=hexc("7A4528"), hair_style="pony")                  # 24
MAYA31 = Char("maya", seed=2, skin=SK_M, hair=hexc("7A4528"), hair_style="pony", body=hexc("E76F9A"))
MAYA42 = Char("maya", seed=2, skin=SK_M, hair=hexc("6A3E26"), hair_style="pony", body=hexc("26233A"))
MAYA_OLD = Char("woman", seed=2, skin=SK_M, hair=hexc("EDEDED"), hair_style="granny", body=hexc("9AA7C7"),
                glasses=True, wrinkles=True)
MOM = Char("woman", seed=5, skin=SK_D, body=hexc("8E7BAF"), hair=hexc("DAD7E0"), hair_style="granny",
           glasses=True, wrinkles=True, collar=hexc("F4EFE6"))
GIRL6 = Char("maya", seed=7, skin=hexc("D9A77F"), hair=hexc("5A3422"), hair_style="pony", body=hexc("FFB23F"),
             scale=0.55)
GIRL19 = Char("maya", seed=7, skin=hexc("D9A77F"), hair=hexc("5A3422"), hair_style="pony", body=hexc("3DDC97"))
GIRL28 = Char("woman", seed=7, skin=hexc("D9A77F"), hair=hexc("5A3422"), hair_style="bob", body=hexc("4D7CFE"))
FRIEND = Char("man", seed=21, skin=Char.SKINS[2], body=hexc("F4A261"))
FRIEND2 = Char("woman", seed=22, skin=Char.SKINS[0], body=hexc("2A9D8F"))
JUDGE = Char("judge", seed=30, skin=Char.SKINS[1])
SCI = Char("scientist", seed=31, skin=Char.SKINS[3])
KIDS = [Char(k, seed=40 + i, skin=Char.SKINS[i % 5], scale=0.55) for i, k in enumerate(("man", "woman", "man"))]

# palette of the decades (wallpaper, sofa, light outside)
ERA = {
    2026: dict(wall=hexc("6C5BA8"), wall2=hexc("7C6BB8"), sofa=CORAL, floor=hexc("B98A5E")),
    2033: dict(wall=hexc("4F8F8A"), wall2=hexc("5FA39D"), sofa=CORAL, floor=hexc("B98A5E")),
    2044: dict(wall=hexc("8A6A9E"), wall2=hexc("9A7AAE"), sofa=hexc("E0795A"), floor=hexc("A9805A")),
    2060: dict(wall=hexc("7D8FA8"), wall2=hexc("8D9FB8"), sofa=hexc("C9765E"), floor=hexc("9E8466")),
    2079: dict(wall=hexc("6F6A78"), wall2=hexc("7A7584"), sofa=hexc("A8705E"), floor=hexc("8E7A62")),
}
SCREEN = hexc("9FE8FF")
NAVY = hexc("1E2140")
PINK = hexc("FF5FA8")
YEL = hexc("FFE03A")
FY = 900                       # floor line of the living room


def era_of(year):
    return ERA[max(y for y in ERA if y <= year)]


def datestamp(ctx, t, s, at=0.1):
    """Typewriter date in the top-left corner (screen space, outside any camera move)."""
    n = int(clamp((t - at) / 0.6) * len(s))
    if n <= 0:
        return
    ctx.save()
    ctx.identity_matrix()
    from kit02 import SCREEN_SCALE
    ctx.scale(SCREEN_SCALE[0], SCREEN_SCALE[0])
    if _STAMPS:                          # a chapter stamp owns the left corner: the date goes top-right
        ctx.translate(W - 120 - (40 + 38 * len(s)), 0)
    rrect(ctx, 60, 54, 40 + 38 * len(s), 92, 16)
    fillstroke(ctx, PAPER, 6)
    text(ctx, s[:n], 84, 118, INK, face="Space Mono", size=54, bold=True)
    if n < len(s) and int(t * 8) % 2:
        rrect(ctx, 84 + 33 * n, 72, 26, 54, 3)
        rgba(ctx, INK)
        ctx.fill()
    ctx.restore()


def wallpaper(ctx, era, fy=FY, kind=0):
    ctx.rectangle(-200, -200, W + 400, fy + 200)
    rgba(ctx, era["wall"])
    ctx.fill()
    for k in range(-1, 14):
        x = k * 160
        if kind == 0:
            ctx.rectangle(x, -200, 70, fy + 200)
        else:
            for j in range(0, 9):
                circle(ctx, x + (j % 2) * 80, 40 + j * 110, 16)
        rgba(ctx, era["wall2"])
        ctx.fill()
    ctx.rectangle(-200, fy, W + 400, 500)
    rgba(ctx, era["floor"])
    ctx.fill()
    line(ctx, [(-200, fy), (W + 200, fy)], 8, INK)
    rrect(ctx, -200, fy - 34, W + 400, 34, 0)
    fillstroke(ctx, mix(era["floor"], WHITE, 0.25), 6)


def window(ctx, t, x, y, w=330, h=360, night=False, snow=False, rain=False):
    rrect(ctx, x, y, w, h, 14)
    rgba(ctx, NIGHT if night else hexc("9FDCFF"))
    ctx.fill()
    ctx.save()
    rrect(ctx, x, y, w, h, 14)
    ctx.clip()
    if night:
        stars(ctx, t, 24, 8, y + h, 0.8)
        moon(ctx, t, x + w * 0.7, y + 80, 34)
    else:
        glowc(ctx, x + w * 0.7, y + 70, 120, hexc("FFF4B0"), 0.8)
    if rain or snow:
        rnd = random.Random(4)
        for k in range(40):
            px = x + rnd.uniform(0, w)
            py = y + (rnd.uniform(0, h) + t * (420 if rain else 60)) % h
            if rain:
                line(ctx, [(px, py), (px - 6, py + 26)], 3, hexc("D6ECFF"), 0.8)
            else:
                circle(ctx, px + 6 * math.sin(t + k), py, 5)
                rgba(ctx, WHITE, 0.9)
                ctx.fill()
    ctx.restore()
    rrect(ctx, x, y, w, h, 14)
    outline(ctx, 10)
    ctx.stroke()
    line(ctx, [(x + w / 2, y), (x + w / 2, y + h)], 8, INK)
    line(ctx, [(x, y + h / 2), (x + w, y + h / 2)], 8, INK)


def frame_pic(ctx, x, y, w, h, kind, col=GOLD, rot=0.0, a=1.0):
    """A photo frame on the wall: 'wedding', 'baby', 'grad', 'friends', 'mom'."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    rrect(ctx, -w / 2, -h / 2, w, h, 6)
    fillstroke(ctx, col, 7, a)
    rrect(ctx, -w / 2 + 14, -h / 2 + 14, w - 28, h - 28, 4)
    rgba(ctx, hexc("CFE8F5"), a)
    ctx.fill()
    heads = {"wedding": [(-0.18, SK_D, hexc("4A2E1F")), (0.18, SK_M, hexc("7A4528"))],
             "baby": [(0.0, hexc("F3D2B4"), hexc("5A3422"))],
             "grad": [(0.0, hexc("D9A77F"), hexc("5A3422"))],
             "friends": [(-0.25, Char.SKINS[2], INK), (0.0, SK_D, hexc("4A2E1F")), (0.25, Char.SKINS[0], hexc("C0392B"))],
             "mom": [(0.0, SK_D, hexc("DAD7E0"))]}[kind]
    for fx, sk, hc in heads:
        r = min(w, h) * (0.16 if len(heads) > 1 else 0.24)
        hx, hy = fx * w, h * 0.06
        circle(ctx, hx, hy - r * 0.15, r * 1.05)
        rgba(ctx, hc, a)
        ctx.fill()
        circle(ctx, hx, hy, r)
        fillstroke(ctx, sk, 4, a)
        ctx.new_path()
        ctx.arc(hx, hy + r * 0.15, r * 0.4, 0.2, math.pi - 0.2)
        outline(ctx, 3, a)
        ctx.stroke()
    if kind == "grad":
        rrect(ctx, -w * 0.2, -h * 0.28, w * 0.4, h * 0.08, 2)
        rgba(ctx, INK, a)
        ctx.fill()
    ctx.restore()


def living(ctx, t, year, night=False, pics=(), toys=False, dust=False, rain=False, snow=False, lamp=True,
           sofa_x=560, sofa_w=620, who=None, kind=0):
    """The living room of the whole film. Returns the sofa seat x for Dan."""
    era = era_of(year)
    wallpaper(ctx, era, kind=kind)
    window(ctx, t, 1440, 200, night=night, rain=rain, snow=snow)
    for k, p in enumerate(pics):
        frame_pic(ctx, 260 + k * 190, 300 + 26 * (k % 2), 150, 180, p, rot=0.04 * (-1) ** k)
    if lamp:
        glowc(ctx, 1280, 520, 360, AMBER, 0.35 if night else 0.18)
        line(ctx, [(1280, FY - 10), (1280, 560)], 10, INK)
        ctx.new_path()
        ctx.move_to(1220, 560)
        ctx.line_to(1340, 560)
        ctx.line_to(1316, 470)
        ctx.line_to(1244, 470)
        ctx.close_path()
        fillstroke(ctx, AMBER, 7)
    if toys:
        for k, (tx, c) in enumerate(((1180, SKYB), (1250, CORAL), (1120, MINT))):
            rrect(ctx, tx, FY - 46 + 6 * k, 46, 46, 8)
            fillstroke(ctx, c, 5)
    sofa_for(ctx, who or DAN, sofa_x, FY, sofa_w, era["sofa"])
    if dust:
        rnd = random.Random(9)
        for k in range(40):
            px = rnd.uniform(0, W)
            py = (rnd.uniform(0, H) - t * 12) % H
            circle(ctx, px, py, 3)
            rgba(ctx, WHITE, 0.25)
            ctx.fill()
    return sofa_x + sofa_w * 0.36


def dan_on_sofa(ctx, t, ch, x, mouth="flat", look=(0.6, 0.5), glow=SCREEN, action="phone", **kw):
    fig(ch, ctx, t, x, FY, 1.0, 1, action, prop="phone" if action == "phone" else kw.pop("prop", None),
        seat=True, look=look, mouth=mouth, glow=glow, **kw)


def years_meter(ctx, t, x, y, val, at=0.2, top=8.4, size=1.0):
    """A tall glass that fills with years (the thumbnail's number)."""
    g = ease_out(clamp((t - at) / 1.6))
    v = val * g
    hgt = 520 * size
    w = 200 * size
    rrect(ctx, x - w / 2, y - hgt, w, hgt, 30)
    fillstroke(ctx, hexc("E8F6FF"), 8)
    fh = hgt * clamp(v / top)
    if fh > 4:
        ctx.save()
        rrect(ctx, x - w / 2, y - hgt, w, hgt, 30)
        ctx.clip()
        ctx.rectangle(x - w / 2, y - fh, w, fh)
        rgba(ctx, SCREEN)
        ctx.fill()
        for k in range(5):
            yy = y - fh + 12 + 10 * math.sin(t * 3 + k)
            line(ctx, [(x - w / 2, yy), (x + w / 2, yy)], 3, WHITE, 0.4)
        ctx.restore()
    big(ctx, t, f"{v:.1f}", x, y - hgt - 40, 120 * size, YEL, at=at)


def bigphone(ctx, t, x, y, s, rot=0.0, era=2026, lines_=(), body=INK):
    """A phone close-up whose shape follows the decade."""
    if era >= 2060:
        body = hexc("9FB4C8")
    phone(ctx, x, y, s, rot, body=body, screen=hexc("10131C"))
    with screen_clip(ctx, x, y, s, rot):
        for (s_, size, col, yy) in lines_:
            text(ctx, s_, 0, yy, col, align="center", face="Bebas Neue", size=size, bold=False)


def feed(ctx, t, x, y, s, rot=0.0, speed=180, seed=3, cols=(CORAL, SKYB, GOLD, MINT, PINK)):
    """A phone showing an endless feed scrolling up."""
    phone(ctx, x, y, s, rot, screen=hexc("F4F1FF"))
    with screen_clip(ctx, x, y, s, rot):
        rnd = random.Random(seed)
        off = (t * speed) % 230
        for k in range(-1, 5):
            yy = -316 + k * 230 - off + 20
            c = cols[(k + int(t * speed / 230)) % len(cols)]
            rrect(ctx, -130, yy, 260, 190, 18)
            fillstroke(ctx, c, 4)
            circle(ctx, -100, yy + 30, 18)
            fillstroke(ctx, WHITE, 3)
            heart(ctx, 100, yy + 165, 0.35, WHITE, lw=3)


def chap(ctx, t, d, n, s, col=CORAL):
    _STAMPS.append((t, d, n, s, col))


# ======================================================================== 0  cold open — November 2026
@shot("a0")
def a0(ctx, t, d):
    # the first image of the film (= the last): Dan on the sofa, Maya in the doorway with her keys
    with cam(ctx, t, d, 1.0, 1.03, (960, 540), (940, 540)):
        x = living(ctx, t, 2026, night=True, lamp=True)
        dan_on_sofa(ctx, t, DAN, x, mouth="smile", look=(0.8, 0.6))
        door(ctx, 260, FY, 250, 560, hexc("C9965F"), open_k=0.7, light=hexc("FFE7B0"))
        fig(MAYA, ctx, t, 260, FY, 1.0, 1, "hold", prop=None, look=(1, 0.1), mouth="flat")
    datestamp(ctx, t, "NOVEMBER 2026")


@shot("a0", 1)
def a0b(ctx, t, d):
    # Maya close: coat on, keys dangling in her hand, glancing at the clock
    grad(ctx, hexc("F3B27A"), hexc("C9605A"))
    fig(MAYA, ctx, t, 760, 1650, 2.1, 1, "hold", look=(0.6, -0.3), mouth="flat", brow="up")
    for k in range(3):
        circle(ctx, 1180 + 22 * k, 900 + 12 * math.sin(t * 6 + k), 14)
        fillstroke(ctx, GOLD, 5)
    clock(ctx, t, 1500, 330, 130, 8, 55 + 5 * clamp(t / max(d, 0.1)))
    datestamp(ctx, t, "NOVEMBER 2026")


@shot("a1")
def a1(ctx, t, d):
    # "We're going to be late." — Maya from the doorway, the sofa in front of her
    with cam(ctx, t, d, 1.05, 1.01, (930, 560), (960, 560)):
        x = living(ctx, t, 2026, night=True, sofa_x=900, sofa_w=560)
        dan_on_sofa(ctx, t, DAN, x, mouth="flat")
        door(ctx, 320, FY, 250, 560, hexc("C9965F"), open_k=0.7, light=hexc("FFE7B0"))
        fig(MAYA, ctx, t, 330, FY, 1.0, 1, "talk", look=(1, 0.2), mouth="talk", talk=1.0)
    datestamp(ctx, t, "NOVEMBER 2026", at=-1)


@shot("a2")
def a2(ctx, t, d):
    # Dan lifts one finger without looking up: one more minute
    grad(ctx, hexc("5E4FA2"), hexc("2E2A5C"))
    glowc(ctx, 900, 520, 520, SCREEN, 0.35)
    fig(DAN, ctx, t, 820, 1700, 2.2, 1, "point" if t > 0.4 else "phone", prop="phone", look=(0.7, 0.7),
        mouth="flat", glow=SCREEN)
    thought(ctx, t, 1460, 300, 520, 150, "ONE MORE MINUTE", col=WHITE, a=k_(t, 0.6), size=56)


@shot("a3")
def a3(ctx, t, d):
    # the minute that never ends: a clock whose minute hand keeps spinning, pages of calendar flying
    grad(ctx, hexc("FF9E7A"), hexc("C23F6A"))
    clock(ctx, t, 960, 520, 260, 9, 0, spin=2.2)
    for k in range(6):
        ph = (t * 0.6 + k / 6) % 1
        ctx.save()
        ctx.translate(300 + 1300 * ph, 900 - 600 * ph)
        ctx.rotate(ph * 4)
        rrect(ctx, -60, -70, 120, 140, 10)
        fillstroke(ctx, PAPER, 5, 1 - ph)
        ctx.restore()
    big(ctx, t, "IT NEVER ENDS.", 960, 1000, 120, WHITE, at=1.2)


@shot("a3b")
def a3b(ctx, t, d):
    # a report lands on a desk: an app-tracking company counts the hours (no logo, invented cover)
    grad(ctx, hexc("BDE6FF"), hexc("7FB8E8"))
    s = pop(t, 0.1, 0.5)
    ctx.save()
    ctx.translate(960, 540)
    ctx.scale(s, s)
    ctx.rotate(-0.04)
    rrect(ctx, -330, -400, 660, 800, 20)
    fillstroke(ctx, WHITE, 9)
    rrect(ctx, -330, -400, 660, 170, 20)
    fillstroke(ctx, NAVY, 9)
    text(ctx, "MOBILE REPORT", 0, -290, WHITE, align="center", face="Bebas Neue", size=86)
    text(ctx, "2025 DATA", 0, -200, GOLD, align="center", face="Bebas Neue", size=56)
    for k in range(5):
        rrect(ctx, -260, -120 + k * 80, 520 * (0.4 + 0.12 * k), 40, 12)
        fillstroke(ctx, (CORAL, SKYB, GOLD, MINT, PINK)[k], 5)
    ctx.restore()
    for k in range(4):
        side = -1 if k % 2 else 1
        bigphone(ctx, t, 960 + side * (600 + 40 * (k // 2)), 300 + 380 * (k // 2) + 30 * math.sin(t * 2 + k),
                 0.25, side * 0.3 + 0.1 * math.sin(t + k))


@shot("a3b", 1)
def a3b1(ctx, t, d):
    # they count real phones: a grid of anonymous phones lighting up one by one, a counter running
    grad(ctx, hexc("1E2140"), hexc("2E2A5C"))
    n = int(clamp((t - 0.2) / 2.4) * 60)
    for k in range(60):
        x = 210 + (k % 12) * 136
        y = 330 + (k // 12) * 136
        rrect(ctx, x - 30, y - 50, 60, 100, 12)
        fillstroke(ctx, SCREEN if k < n else hexc("3A3F5C"), 4)
    label(ctx, "MILLIONS OF PHONES, COUNTED", 960, 190, 80, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.2))


@shot("a4")
def a4(ctx, t, d):
    # 3.6 hours a day: a day clock with the phone slice filling
    grad(ctx, hexc("7B3FF2"), hexc("FF5FA8"))
    g = ring(ctx, t, 760, 540, 300, 3.6 / 24, YEL, at=0.3, lw=70)
    big(ctx, t, "3.6", 760, 600, 220, WHITE, at=0.4)
    label(ctx, "HOURS A DAY", 760, 700, 56, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.6))
    feed(ctx, t, 1460, 560, 0.95, 0.06)


@shot("a4", 1)
def a4p1(ctx, t, d):
    # ...inside the apps: app icons orbiting the phone
    grad(ctx, hexc("FFB23F"), hexc("FF6B5A"))
    bigphone(ctx, t, 960, 560, 0.95, 0.0, lines_=[("APPS", 80, WHITE, 20)])
    for k in range(8):
        ang = t * 0.8 + k * TAU / 8
        x, y = 960 + 520 * math.cos(ang), 560 + 330 * math.sin(ang)
        rrect(ctx, x - 50, y - 50, 100, 100, 24)
        fillstroke(ctx, (CORAL, SKYB, GOLD, MINT, PINK, TEAL, BLUE, ROSE)[k], 6)


@shot("a4b")
def a4b(ctx, t, d):
    # 13 minutes of every waking hour: an hour glass split into a phone part
    grad(ctx, hexc("49D7FF"), hexc("4D7CFE"))
    clock(ctx, t, 640, 520, 260, 0, 0)
    g = ease_out(clamp((t - 0.3) / 1.2))
    ctx.new_path()
    ctx.move_to(640, 520)
    ctx.arc(640, 520, 240, -math.pi / 2, -math.pi / 2 + TAU * 13 / 60 * g)
    ctx.close_path()
    rgba(ctx, CORAL, 0.85)
    ctx.fill()
    big(ctx, t, "13 MIN", 1360, 430, 200, YEL, at=0.6)
    label(ctx, "OF EVERY WAKING HOUR", 1360, 560, 60, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.9))


@shot("a4b", 1)
def a4b1(ctx, t, d):
    # a fifth of every hour goes into a glass rectangle: 5 slices, one of them glowing
    grad(ctx, hexc("2E2A5C"), hexc("1E2140"))
    for k in range(5):
        x = 360 + k * 300
        on = k == 2
        rrect(ctx, x - 110, 300, 220, 420, 30)
        fillstroke(ctx, SCREEN if on else hexc("4A4870"), 8)
        if on:
            glowc(ctx, x, 510, 300, SCREEN, 0.4 * k_(t, 0.3))
    big(ctx, t, "1 IN 5", 960, 900, 150, YEL, at=0.5)


@shot("a5")
def a5(ctx, t, d):
    # 24 to 80: the glass fills with years
    grad(ctx, hexc("FF5A5F"), hexc("FFB23F"))
    years_meter(ctx, t, 1380, 930, 8.4, at=0.4)
    fig(DAN, ctx, t, 520, 980, 1.0, 1, "idle", look=(1, -0.2), mouth="oh")
    label(ctx, "24", 520, 200, 90, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.2))
    line(ctx, [(640, 170), (1180, 170)], 8, WHITE, k_(t, 0.3))
    label(ctx, "80", 1240, 200, 90, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.5))


@shot("a5", 1)
def a5b(ctx, t, d):
    # eight full years, day and night: 8 calendar years flipping, sun and moon passing
    grad(ctx, NIGHT, hexc("3A2E6E"))
    ph = (t * 0.5) % 1
    circle(ctx, 200 + 1520 * ph, 220 + 120 * math.sin(ph * math.pi * 2), 60)
    fillstroke(ctx, YEL if ph < 0.5 else hexc("E8ECFF"), 6)
    for k in range(8):
        s = pop(t, 0.2 + 0.18 * k, 0.4)
        calendar(ctx, 220 + (k % 4) * 490, 470 + (k // 4) * 300, k + 1, 0.62 * s, CORAL)
    big(ctx, t, "8 YEARS", 960, 1020, 120, YEL, at=1.6)


@shot("a5b")
def n_a5b(ctx, t, d):
    # not in one go, in minutes: four tiny moments with the phone, popping in one by one
    grad(ctx, hexc("49D7FF"), hexc("4D7CFE"))
    tiles = (("WAITING ROOM", MINT), ("BED", hexc("7B3FF2")), ("RED LIGHT", CORAL), ("DINNER", GOLD))
    for k, (nm, c) in enumerate(tiles):
        x = 300 + k * 440
        s_ = pop(t, 0.2 + 0.45 * k, 0.35)
        if s_ <= 0.01:
            continue
        ctx.save()
        ctx.translate(x, 560)
        ctx.scale(s_, s_)
        card(ctx, 0, 0, 380, 460, c, rot=0.02 * (-1) ** k)
        phone(ctx, 0, -30, 0.42, 0.08 * (-1) ** k, screen=SCREEN)
        clock(ctx, t, 120, -170, 40, 3 * k + 1, (t * 30 + k * 11) % 60)
        label(ctx, nm, 0, 190, 56, WHITE, face="Bebas Neue", bold=False)
        ctx.restore()
    big(ctx, t, "ONE MINUTE AT A TIME", 960, 170, 110, WHITE, at=0.1)


@shot("a5b", 1)
def n_a5b1(ctx, t, d):
    # at red lights and at dinner: Dan at a table, the plate going cold, steam fading
    grad(ctx, hexc("FFE9C7"), hexc("FFB23F"))
    seat_chair(ctx, DAN, 780, 920)
    fig(DAN, ctx, t, 780, 920, 1.0, 1, "phone", prop="phone", seat=True, look=(0.6, 0.6), mouth="flat",
        glow=SCREEN)
    table(ctx, 1120, 770, 560)
    ellipse(ctx, 1180, 742, 110, 26)
    fillstroke(ctx, WHITE, 6)
    if t < 2.5:
        steam(ctx, t, 1180, 710, 1.0 - 0.3 * t)
    datestamp(ctx, t, "2027")


@shot("a6")
def a6(ctx, t, d):
    # the whole timeline: a long road of years, Dan's sofa at every stop
    grad(ctx, hexc("BDE6FF"), hexc("FFE9C7"))
    off = 260 * t
    line(ctx, [(-100, 760), (W + 100, 760)], 14, INK)
    for k, y in enumerate((2026, 2035, 2045, 2055, 2065, 2075, 2082)):
        x = 220 + k * 360 - off
        circle(ctx, x, 760, 26)
        fillstroke(ctx, CORAL if k else YEL, 6)
        label(ctx, str(y), x, 700, 60, INK, face="Bebas Neue", bold=False, shadow=False)
        rrect(ctx, x - 90, 800, 180, 60, 18)
        fillstroke(ctx, ERA[2026]["sofa"], 5)
    big(ctx, t, "THE WHOLE TIMELINE", 960, 300, 130, WHITE, at=0.2)


@shot("a6", 1)
def a6b(ctx, t, d):
    # every decade and what the screen takes: four doors, each closing as a phone glows
    grad(ctx, hexc("6C5BA8"), hexc("3A2E6E"))
    for k, s in enumerate(("20s", "30s", "40s", "70s")):
        x = 330 + k * 420
        door(ctx, x, 860, 220, 440, (SKYB, GOLD, MINT, CORAL)[k], open_k=max(0.0, 0.9 - 0.9 * k_(t, 0.4 + 0.5 * k)))
        label(ctx, s, x, 340, 84, WHITE, face="Bebas Neue", bold=False)
    bigphone(ctx, t, 960, 960, 0.35, 0.0)


@shot("a7")
def a7(ctx, t, d):
    # who built this: a blueprint of an app being drawn
    grad(ctx, hexc("1E4B8F"), hexc("123068"))
    for k in range(-6, 30):
        line(ctx, [(k * 80, 0), (k * 80, H)], 2, WHITE, 0.12)
        line(ctx, [(0, k * 80), (W, k * 80)], 2, WHITE, 0.12)
    g = ease_out(clamp(t / 2.5))
    ctx.save()
    ctx.translate(960, 560)
    rrect(ctx, -200, -360 * g, 400, 720 * g, 40)
    outline(ctx, 8)
    rgba(ctx, WHITE)
    ctx.stroke()
    ctx.restore()
    big(ctx, t, "WHO BUILT THIS?", 960, 160, 120, WHITE, at=0.5)


@shot("a7", 1)
def a7b(ctx, t, d):
    # ...and the experiment: a phone with an off switch, two weeks on a calendar
    grad(ctx, hexc("3DDC97"), hexc("2A9D8F"))
    bigphone(ctx, t, 620, 560, 0.9, -0.05, lines_=[("OFF", 120, CORAL, 40)])
    calendar(ctx, 1320, 540, 14, 1.0, CORAL)
    label(ctx, "DAYS", 1320, 760, 70, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.3))
    label(ctx, "THE EXPERIMENT", 1320, 940, 70, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.4))


# ======================================================================== 1  the twenties
@shot("b0")
def b0(ctx, t, d):
    chap(ctx, t, d, 1, "THE TWENTIES", SKYB)
    # Dan is not unusual: a row of sofas, a phone glow on every one
    grad(ctx, hexc("2E2A5C"), hexc("1E2140"))
    for k in range(5):
        x = 200 + k * 380
        rrect(ctx, x - 150, 780, 300, 120, 30)
        fillstroke(ctx, (CORAL, SKYB, GOLD, MINT, PINK)[k], 6)
        glowc(ctx, x, 640, 140, SCREEN, 0.5)
        mini(ctx, x, 800, 1.6, GREY, mouth=0, t=t, seed=k)
    datestamp(ctx, t, "2026")


@shot("b1")
def b1(ctx, t, d):
    # 4 in 10 adults under 30: ten little people, four glowing
    grad(ctx, hexc("49D7FF"), hexc("7B3FF2"))
    for k in range(10):
        x = 230 + k * 160
        on = k < 4 and t > 0.4 + 0.15 * k
        if on:
            glowc(ctx, x, 700, 110, SCREEN, 0.6)
        mini(ctx, x, 860, 1.5, CORAL if on else GREY, on=True, mouth=0, t=t, seed=k)
    big(ctx, t, "4 IN 10", 960, 330, 200, YEL, at=0.3)


@shot("b1", 1)
def b1b(ctx, t, d):
    # ...almost constantly: a phone that never leaves the hand, through a day
    grad(ctx, hexc("FFB23F"), hexc("FF5A5F"))
    for k, (s, x) in enumerate((("BREAKFAST", 360), ("BUS", 760), ("WORK", 1160), ("BED", 1560))):
        fig(DAN, ctx, t, x, 900, 0.75, 1, "phone", prop="phone", look=(0.6, 0.6), mouth="flat", glow=SCREEN, phase=k)
        label(ctx, s, x, 300, 54, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.2 + 0.2 * k))
    big(ctx, t, "ALMOST CONSTANTLY", 960, 1010, 90, WHITE, at=0.8)


@shot("b2")
def b2(ctx, t, d):
    # 7 in 10 say too much: a speech-bubble poll
    grad(ctx, hexc("7B3FF2"), hexc("4D7CFE"))
    bars(ctx, t, [70, 20], 560, 880, 800, 520, [CORAL, MINT], ["TOO MUCH", "ABOUT RIGHT"], at=0.3, ink=WHITE,
         gap=120)
    title(ctx, t, "MY PHONE TIME IS...", 960, 200, 100, WHITE)


@shot("b3")
def b3(ctx, t, d):
    # most tried to cut back, one in four says it really worked: a ladder, only some climb out
    grad(ctx, hexc("3DDC97"), hexc("2A9D8F"))
    for k in range(4):
        x = 360 + k * 400
        y = 900 - (300 if k == 0 else 80 + 30 * math.sin(t * 3 + k))
        mini(ctx, x, y, 1.6, GOLD if k == 0 else GREY, mouth=1 if k == 0 else -1, t=t, seed=k)
        rrect(ctx, x - 90, 920, 180, 30, 10)
        fillstroke(ctx, WOOD, 5)
    big(ctx, t, "1 IN 4", 360, 330, 150, YEL, at=0.6)
    label(ctx, "REALLY CUT BACK", 1160, 330, 70, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.9))


@shot("b3", 1)
def b3p1(ctx, t, d):
    # trying to cut back: the time-limit pop-up, and the thumb choosing IGNORE
    grad(ctx, hexc("FFB23F"), hexc("FF6B5A"))
    phone(ctx, 960, 560, 1.2, 0.0, screen=hexc("F4F1FF"))
    with screen_clip(ctx, 960, 560, 1.2, 0.0):
        rrect(ctx, -140, -120, 280, 240, 24)
        fillstroke(ctx, WHITE, 5)
        text(ctx, "TIME LIMIT", 0, -60, INK, align="center", face="Bebas Neue", size=46, bold=False)
        text(ctx, "REACHED", 0, -14, INK, align="center", face="Bebas Neue", size=46, bold=False)
        hit = t > 1.4
        rrect(ctx, -120, 30, 110, 60, 14)
        fillstroke(ctx, MINT, 4)
        text(ctx, "OK", -65, 74, INK, align="center", face="Bebas Neue", size=38, bold=False)
        rrect(ctx, 10, 30, 110, 60, 14)
        fillstroke(ctx, CORAL if hit else hexc("FFD0C8"), 4)
        text(ctx, "IGNORE", 65, 74, WHITE if hit else INK, align="center", face="Bebas Neue", size=34, bold=False)
    big(ctx, t, "ONE MORE MINUTE", 960, 160, 100, WHITE, at=1.6)


@shot("b3b")
def b3b(ctx, t, d):
    # Dan doesn't love the phone: bored face, thumb on autopilot
    with cam(ctx, t, d, 1.0, 1.04, (960, 540), (980, 540)):
        x = living(ctx, t, 2027, night=True, pics=("friends",))
        dan_on_sofa(ctx, t, DAN, x, mouth="sad", look=(0.6, 0.6), brow="sad")
    thought(ctx, t, 1120, 170, 420, 140, "...BORED", a=k_(t, 0.5), size=50)
    datestamp(ctx, t, "MARCH 2027")


@shot("b3b", 1)
def b3c(ctx, t, d):
    # he can't find the moment to stop: a feed with no bottom, a thumb that keeps going
    grad(ctx, hexc("1E2140"), hexc("3A2E6E"))
    feed(ctx, t, 960, 540, 1.25, 0.0, speed=320)
    for k in range(3):
        circle(ctx, 1260, 860 - ((t * 400 + k * 140) % 420), 16)
        fillstroke(ctx, SK_D, 5)
    label(ctx, "NO BOTTOM", 1500, 560, 90, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.4))


@shot("b4")
def b4(ctx, t, d):
    # Maya's birthday: she holds a cake with one candle; he is on the phone
    with cam(ctx, t, d, 1.0, 1.03, (960, 540), (960, 520)):
        x = living(ctx, t, 2026, night=True, sofa_x=700, sofa_w=560)
        dan_on_sofa(ctx, t, DAN, x, mouth="flat")
        fig(MAYA, ctx, t, 1350, FY, 1.0, -1, "hold", look=(-1, 0.1), mouth="talk", talk=1.0)
        rrect(ctx, 1150, 600, 120, 70, 14)
        fillstroke(ctx, ROSE, 6)
        line(ctx, [(1210, 600), (1210, 560)], 6, PAPER)
        glowc(ctx, 1210, 545, 40, AMBER, 0.9)
    datestamp(ctx, t, "DECEMBER 2026")


@shot("b5")
def b5(ctx, t, d):
    # it isn't big. It's sleep: bedroom, the phone lighting the ceiling
    grad(ctx, NIGHT, NIGHT2)
    with cam(ctx, t, d, 1.0, 1.04, (960, 600), (960, 600)):
        lie_in_bed(ctx, t, DAN, 360, 920, 900, BLUE, 1.0, look=(0.6, -0.4), mouth="flat", prop="phone",
                   glow=SCREEN)
        glowc(ctx, 800, 450, 300, SCREEN, 0.4)
    clock(ctx, t, 1600, 220, 100, 2, 10 + 6 * t)
    datestamp(ctx, t, "1:47 AM")


@shot("b6")
def b6(ctx, t, d):
    # 6 in 10 under 30: their phone hurts their sleep
    grad(ctx, hexc("2E2A5C"), hexc("7B3FF2"))
    for k in range(10):
        x = 230 + k * 160
        hurt = k < 6
        rrect(ctx, x - 60, 760, 120, 60, 14)
        fillstroke(ctx, BLUE, 4)
        circle(ctx, x - 20, 750, 26)
        fillstroke(ctx, SK_D, 4)
        if hurt:
            glowc(ctx, x + 10, 720, 60, SCREEN, 0.7 * k_(t, 0.2 + 0.1 * k))
        else:
            text(ctx, "Z", x + 30, 700 - 10 * math.sin(t * 2 + k), WHITE, face="Bebas Neue", size=40)
    big(ctx, t, "6 IN 10", 960, 380, 200, YEL, at=0.4)


@shot("b6b")
def n_b6b(ctx, t, d):
    # sleep is where everything else starts: a battery draining in a tired head
    grad(ctx, hexc("2E2A5C"), hexc("4D7CFE"))
    g = 1 - 0.8 * ease_out(clamp((t - 0.3) / 2.2))
    rrect(ctx, 660, 330, 600, 300, 40)
    fillstroke(ctx, WHITE, 9)
    rrect(ctx, 1260, 420, 50, 120, 12)
    fillstroke(ctx, WHITE, 7)
    col = MINT if g > 0.5 else (GOLD if g > 0.3 else CORAL)
    rrect(ctx, 690, 360, 540 * g, 240, 24)
    rgba(ctx, col)
    ctx.fill()
    big(ctx, t, f"{int(g * 100)}%", 960, 820, 130, WHITE, at=0.0)
    label(ctx, "SLEEP FIRST. EVERYTHING ELSE AFTER.", 960, 960, 64, WHITE, face="Bebas Neue", bold=False,
          a=k_(t, 0.8))


@shot("b6b", 1)
def n_b6b1(ctx, t, d):
    # a tired brain reaches for the easiest thing: Dan at breakfast, a book and a phone, the hand goes to the phone
    grad(ctx, hexc("BDE6FF"), hexc("8FC3F0"))
    seat_chair(ctx, DAN, 800, 920)
    reach = clamp((t - 0.6) / 1.0)
    fig(DAN, ctx, t, 800, 920, 1.0, 1, "phone" if reach >= 1 else "idle",
        prop="phone" if reach >= 1 else None, seat=True, look=(0.6, 0.5), mouth="sad", brow="sad",
        glow=SCREEN if reach >= 1 else None)
    table(ctx, 1140, 770, 600)
    rrect(ctx, 1200, 700, 180, 50, 8)
    fillstroke(ctx, CORAL, 6)
    label(ctx, "BOOK", 1290, 738, 34, WHITE, face="Bebas Neue", bold=False, shadow=False)
    if reach < 1:
        phone(ctx, 1000, 735, 0.22, -1.5, screen=SCREEN)
    datestamp(ctx, t, "2029")


@shot("b7")
def b7(ctx, t, d):
    # late nights, tired mornings: Dan at work with the alarm; dark circles
    grad(ctx, hexc("BDE6FF"), hexc("8FC3F0"))
    at_laptop(ctx, t, DAN, 640, 900, 1.0, 1, mouth="sad", brow="sad")
    clock(ctx, t, 1500, 300, 120, 9, 5)
    for k in range(3):
        text(ctx, "Z", 560 + 40 * k, 330 - 30 * k - 10 * math.sin(t * 2 + k), INK, face="Bebas Neue", size=50 + 10 * k)
    datestamp(ctx, t, "2028")


@shot("b7", 1)
def b7p1(ctx, t, d):
    # a feed always one swipe longer than planned: a ruler with "planned" and "actual"
    grad(ctx, hexc("FFB23F"), hexc("FF6B5A"))
    g = ease_out(clamp((t - 0.3) / 1.6))
    rrect(ctx, 260, 380, 1400 * 0.25, 120, 30)
    fillstroke(ctx, MINT, 7)
    label(ctx, "PLANNED", 260 + 175, 460, 56, INK, face="Bebas Neue", bold=False, shadow=False)
    rrect(ctx, 260, 600, 1400 * (0.25 + 0.75 * g), 120, 30)
    fillstroke(ctx, CORAL, 7)
    label(ctx, "ACTUAL", 260 + 175, 680, 56, WHITE, face="Bebas Neue", bold=False)


@shot("b7b")
def b7b_(ctx, t, d):
    # a friend's wedding: people dancing, Maya pulls his arm, his face lit by the phone
    grad(ctx, hexc("7B3FF2"), hexc("FF5FA8"))
    confetti(ctx, t, 50, 3)
    for k, (ch, x) in enumerate(((FRIEND, 1380), (FRIEND2, 1600))):
        fig(ch, ctx, t, x, 920, 0.9, -1, "cheer", look=(-0.5, -0.2), mouth="grin", phase=k)
    fig(MAYA, ctx, t, 900, 920, 1.0, -1, "talk", look=(-1, 0.1), mouth="talk", talk=1.0)
    seat_chair(ctx, DAN, 520, 920)
    fig(DAN, ctx, t, 520, 920, 1.0, 1, "phone", prop="phone", seat=True, look=(0.6, 0.6), mouth="flat",
        glow=SCREEN)
    datestamp(ctx, t, "JUNE 2029")


@shot("b7c")
def b7c(ctx, t, d):
    # he does, for about half of one song: a song progress bar, the phone comes back up at 50%
    grad(ctx, hexc("FF5FA8"), hexc("7B3FF2"))
    g = clamp(t / max(d * 0.9, 0.1))
    rrect(ctx, 360, 860, 1200, 40, 20)
    fillstroke(ctx, hexc("4A3A7A"), 6)
    rrect(ctx, 360, 860, 1200 * g, 40, 20)
    fillstroke(ctx, MINT, 6)
    label(ctx, "SONG", 300, 892, 50, WHITE, face="Bebas Neue", bold=False, align="right")
    up = g > 0.5
    fig(DAN, ctx, t, 760, 760, 1.0, 1, "phone" if up else "cheer", prop="phone" if up else None,
        look=(0.6, 0.5) if up else (0.5, -0.2), mouth="flat" if up else "grin", glow=SCREEN if up else None)
    fig(MAYA, ctx, t, 1120, 760, 1.0, -1, "cheer" if not up else "idle", look=(-1, 0), mouth="grin" if not up else "sad")


@shot("b8")
def b8(ctx, t, d):
    # Mom's voicemail: his phone buzzes on the sofa arm, "MOM" — he swipes it away
    with cam(ctx, t, d, 1.0, 1.03, (960, 540), (960, 540)):
        x = living(ctx, t, 2029, night=False, pics=("wedding",))
        dan_on_sofa(ctx, t, DAN, x, mouth="flat")
    bigphone(ctx, t, 1500, 560, 0.7, 0.08, lines_=[("MOM", 90, WHITE, -60), ("VOICEMAIL", 46, SCREEN, 40)])
    for k in range(3):
        ctx.new_path()
        ctx.arc(1500, 560, 270 + 30 * k + 20 * ((t * 2) % 1), -0.5, 0.5)
        outline(ctx, 5, 0.5)
        ctx.stroke()
    datestamp(ctx, t, "MAY 2029")


@shot("b9")
def b9(ctx, t, d):
    # he means to call back: a sticky note "CALL MOM" fading on the fridge door
    grad(ctx, hexc("F3E3C8"), hexc("E0C9A6"))
    rrect(ctx, 600, 120, 720, 900, 30)
    fillstroke(ctx, hexc("EDEFF2"), 8)
    line(ctx, [(1240, 380), (1240, 560)], 12, INK)
    s = 1 - 0.6 * clamp((t - 0.6) / 1.4)
    ctx.save()
    ctx.translate(960, 460)
    ctx.rotate(-0.05)
    rrect(ctx, -170, -150, 340, 300, 10)
    fillstroke(ctx, YEL, 6, s)
    label(ctx, "CALL MOM", 0, 20, 70, INK, face="Bebas Neue", bold=False, shadow=False, a=s)
    ctx.restore()


# ======================================================================== 2  the thirties
def baby(ctx, t, x, y, s=1.0, stand=0.0, mouth=1):
    """A toddler pulling herself up (stand 0 = sitting, 1 = standing)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    hy = -70 - 60 * stand
    rrect(ctx, -34, hy + 20, 68, 80 + 50 * stand, 28)
    fillstroke(ctx, hexc("FFD6E8"), 6)
    circle(ctx, 0, hy, 42)
    fillstroke(ctx, hexc("F3D2B4"), 6)
    circle(ctx, -12, hy - 30, 10)
    rgba(ctx, hexc("5A3422"))
    ctx.fill()
    for ex in (-14, 14):
        circle(ctx, ex, hy - 4, 5)
        rgba(ctx, INK)
        ctx.fill()
    ctx.new_path()
    ctx.arc(0, hy + 12, 12, 0.2, math.pi - 0.2) if mouth > 0 else ctx.arc(0, hy + 24, 10, math.pi + 0.3, -0.3)
    outline(ctx, 4)
    ctx.stroke()
    ctx.restore()


@shot("c0")
def c0(ctx, t, d):
    chap(ctx, t, d, 2, "THE THIRTIES", GOLD)
    with cam(ctx, t, d, 1.0, 1.03, (960, 540), (960, 540)):
        x = living(ctx, t, 2033, night=False, pics=("wedding", "baby"), toys=True, who=DAN31)
        dan_on_sofa(ctx, t, DAN31, x, mouth="flat")
        baby(ctx, t, x + 330, FY, 1.0, stand=0.5 + 0.5 * math.sin(clamp(t / 2) * math.pi / 2))
    datestamp(ctx, t, "AUGUST 2033")


@shot("c0", 1)
def c0b(ctx, t, d):
    # close on the little hands gripping the sofa edge
    grad(ctx, hexc("5FA39D"), hexc("4F8F8A"))
    st = ease_in_out(clamp(t / 2.5))
    baby(ctx, t, 960, 900, 2.6, stand=st, mouth=1)
    rrect(ctx, 200, 700, 1520, 520, 50)
    fillstroke(ctx, CORAL, 9)
    sy = 900 + (-70 - 60 * st + 30) * 2.6          # shoulders, behind the cushion
    for side in (-1, 1):
        hx = 960 + side * 150
        line(ctx, [(960 + side * 70, sy), (hx, 712)], 30, INK)
        line(ctx, [(960 + side * 70, sy), (hx, 712)], 20, hexc("F3D2B4"))
        circle(ctx, hx, 706, 26)
        fillstroke(ctx, hexc("F3D2B4"), 6)


@shot("c1")
def c1(ctx, t, d):
    # "Dan! Look, she's walking!" — Maya bursts in, pointing
    with cam(ctx, t, d, 1.05, 1.0, (960, 540), (960, 540)):
        x = living(ctx, t, 2033, night=False, pics=("wedding", "baby"), toys=True, who=DAN31)
        dan_on_sofa(ctx, t, DAN31, x, mouth="flat")
        baby(ctx, t, 1180, FY, 1.0, stand=1.0, mouth=1)
        fig(MAYA31, ctx, t, 1600, FY, 1.0, -1, "point", look=(-1, 0.2), mouth="open", brow="up")


@shot("c2")
def c2(ctx, t, d):
    # he looks up a second too late: the baby already sat down; his face lifts from the screen
    with cam(ctx, t, d, 1.0, 1.06, (760, 600), (760, 560)):
        x = living(ctx, t, 2033, night=False, pics=("wedding", "baby"), toys=True, who=DAN31)
        up = t > 1.0
        dan_on_sofa(ctx, t, DAN31, x, mouth="oh" if up else "flat", look=(0.9, -0.1) if up else (0.6, 0.6))
        baby(ctx, t, 1180, FY, 1.0, stand=0.0, mouth=1)
    big(ctx, t, "1 SECOND TOO LATE", 960, 1000, 90, WHITE, at=1.2)


@shot("c3")
def c3(ctx, t, d):
    # technoference: a word on a card, little lightning bolts cutting a line between parent and child
    grad(ctx, hexc("FFB23F"), hexc("FF6B5A"))
    big(ctx, t, "TECHNOFERENCE", 960, 260, 150, WHITE, at=0.2)
    fig(DAN31, ctx, t, 560, 940, 0.95, 1, "phone", prop="phone", look=(0.6, 0.6), mouth="flat", glow=SCREEN)
    baby(ctx, t, 1380, 940, 1.4, stand=1.0, mouth=-1)
    for k in range(4):
        if t > 0.6 + 0.4 * k:
            x = 820 + 120 * k
            line(ctx, [(x, 620), (x + 30, 680), (x - 10, 700), (x + 20, 770)], 10, YEL)


@shot("c3", 1)
def c3b(ctx, t, d):
    # many times a day: a day strip with little interruption marks
    grad(ctx, hexc("2A9D8F"), hexc("1E6F66"))
    rrect(ctx, 160, 480, 1600, 140, 30)
    fillstroke(ctx, PAPER, 8)
    rnd = random.Random(3)
    for k in range(14):
        if t > 0.2 + 0.15 * k:
            x = 200 + rnd.uniform(0, 1520)
            rrect(ctx, x, 490, 24, 120, 8)
            fillstroke(ctx, CORAL, 4)
    for k, s in enumerate(("7AM", "NOON", "6PM", "BED")):
        label(ctx, s, 200 + k * 500, 700, 52, WHITE, face="Bebas Neue", bold=False)
    title(ctx, t, "MANY TIMES A DAY", 960, 300, 110, WHITE)


@shot("c4")
def c4(ctx, t, d):
    # one study: families with three-year-olds, a folder of surveys
    grad(ctx, hexc("BDE6FF"), hexc("8FC3F0"))
    for k in range(6):
        cx = 360 + (k % 3) * 600
        cy = 420 + (k // 3) * 360
        rrect(ctx, cx - 220, cy - 140, 440, 280, 30)
        fillstroke(ctx, WHITE, 6, k_(t, 0.1 + 0.12 * k))
        mini(ctx, cx - 80, cy + 90, 1.2, CORAL, t=t, seed=k)
        mini(ctx, cx + 80, cy + 90, 0.7, GOLD, t=t, seed=k + 3)
    big(ctx, t, "AGE 3", 960, 140, 110, YEL, at=0.3)


@shot("c4", 1)
def c4b(ctx, t, d):
    # parents whose phone use felt out of control -> more interruptions (a rising line)
    grad(ctx, hexc("7B3FF2"), hexc("4D7CFE"))
    graph_line(ctx, t, [(0, 1), (1, 2), (2, 3), (3, 5), (4, 7)], 360, 860, 1200, 520, YEL, at=0.3)
    label(ctx, "PHONE OUT OF CONTROL", 960, 960, 60, WHITE, face="Bebas Neue", bold=False)
    label(ctx, "INTERRUPTIONS", 260, 300, 60, WHITE, face="Bebas Neue", bold=False, align="left")


@shot("c5")
def c5(ctx, t, d):
    # linked to more tantrums: the toddler stomping, a storm cloud
    grad(ctx, hexc("8A6A9E"), hexc("5B4B8A"))
    baby(ctx, t, 760, 1000, 2.4, stand=1.0, mouth=-1)
    circle(ctx, 1100 + 20 * math.sin(t * 6), 200, 110)
    fillstroke(ctx, hexc("C9C6D6"), 7)
    line(ctx, [(1100, 310), (1140, 380), (1100, 400), (1140, 470)], 12, YEL, k_(t, 0.5))
    label(ctx, "LINKED TO", 1500, 640, 70, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.3))
    label(ctx, "NOT PROVEN TO CAUSE", 1500, 740, 48, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.6))


@shot("c6")
def c6(ctx, t, d):
    # both directions: a loop of two arrows between parent and child
    grad(ctx, hexc("FF6B5A"), hexc("FFB23F"))
    fig(DAN31, ctx, t, 520, 900, 0.9, 1, "head_hands", look=(0.4, 0.4), mouth="sad")
    baby(ctx, t, 1420, 900, 1.4, stand=1.0, mouth=-1)
    a = t * 1.4
    for k, (c, r) in enumerate(((CORAL, 0), (SKYB, math.pi))):
        ctx.new_path()
        ctx.arc(960, 560, 300, a + r, a + r + 2.4)
        ctx.set_line_width(26)
        rgba(ctx, INK)
        ctx.stroke()
        ctx.new_path()
        ctx.arc(960, 560, 300, a + r, a + r + 2.4)
        ctx.set_line_width(14)
        rgba(ctx, WHITE)
        ctx.stroke()


@shot("c6", 1)
def c6p1(ctx, t, d):
    # the phone makes the next hour harder: Dan scrolling, the child pulling at his sleeve
    with cam(ctx, t, d, 1.0, 1.04, (960, 560), (980, 560)):
        x = living(ctx, t, 2035, night=True, pics=("wedding", "baby"), toys=True, who=DAN31)
        dan_on_sofa(ctx, t, DAN31, x, mouth="flat")
        fig(GIRL6, ctx, t, x + 260, FY, 0.8, -1, "reach", look=(-0.8, -0.4), mouth="sad")
    datestamp(ctx, t, "2035")


@shot("c6b")
def c6b_(ctx, t, d):
    # nobody is a bad parent: Dan hugs his daughter, one hand still holding the phone behind her back
    grad(ctx, hexc("FFD6E8"), hexc("FF8FA3"))
    heart(ctx, 1500, 360, 2.4, WHITE, lw=10)
    fig(DAN31, ctx, t, 860, 980, 1.2, 1, "hold", look=(0.3, 0.2), mouth="smile")
    fig(GIRL6, ctx, t, 1080, 980, 1.2, -1, "arms_up", look=(-0.3, -0.4), mouth="grin")
    bigphone(ctx, t, 700, 760, 0.18, -0.3)


@shot("c6b", 1)
def c6b1(ctx, t, d):
    # ...he's just never fully there: a translucent Dan, half faded into the screen glow
    grad(ctx, hexc("2E2A5C"), hexc("1E2140"))
    glowc(ctx, 960, 560, 600, SCREEN, 0.3)
    fig(DAN31, ctx, t, 960, 1010, 1.1, 1, "phone", prop="phone", look=(0.6, 0.6), mouth="flat", glow=SCREEN,
        alpha=0.4 + 0.3 * math.sin(t * 1.5) ** 2)
    label(ctx, "IN THE ROOM. NOT THERE.", 960, 130, 90, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.4))


@shot("c6c")
def c6c(ctx, t, d):
    # kids notice: split — a parent present (eyes on the child) vs a parent in the room (eyes on a phone)
    ctx.save()
    ctx.rectangle(0, 0, 960, H)
    ctx.clip()
    grad(ctx, hexc("3DDC97"), hexc("2A9D8F"))
    fig(MAYA31, ctx, t, 360, 960, 1.0, 1, "talk", look=(0.6, 0.3), mouth="smile", talk=0.6)
    fig(GIRL6, ctx, t, 680, 960, 1.0, -1, "cheer", look=(-0.6, -0.3), mouth="grin")
    label(ctx, "PRESENT", 480, 200, 80, WHITE, face="Bebas Neue", bold=False)
    ctx.restore()
    ctx.save()
    ctx.rectangle(960, 0, 960, H)
    ctx.clip()
    grad(ctx, hexc("5B4B8A"), hexc("2E2A5C"))
    fig(DAN31, ctx, t, 1280, 960, 1.0, 1, "phone", prop="phone", look=(0.6, 0.6), mouth="flat", glow=SCREEN)
    fig(GIRL6, ctx, t, 1640, 960, 1.0, -1, "idle", look=(-0.6, -0.3), mouth="sad")
    label(ctx, "IN THE ROOM", 1440, 200, 80, WHITE, face="Bebas Neue", bold=False)
    ctx.restore()
    line(ctx, [(960, 0), (960, H)], 14, INK)


@shot("c6c", 1)
def c6c1(ctx, t, d):
    # a child's crayon drawing on the fridge: mum, me, and dad with a glowing rectangle for a face
    grad(ctx, hexc("EAF4FF"), hexc("D2E6FF"))
    rrect(ctx, 460, 80, 1000, 1100, 40)
    fillstroke(ctx, hexc("F4F7FA"), 9)
    card(ctx, 960, 560, 780, 560, PAPER, rot=0.03)
    circle(ctx, 1290, 300, 26)
    fillstroke(ctx, CORAL, 5)
    for k, (x, c, ph) in enumerate(((760, PINK, False), (960, GOLD, False), (1160, BLUE, True))):
        hy = 470 if k != 1 else 560
        line(ctx, [(x, hy + 60), (x, hy + 200)], 9, c)
        line(ctx, [(x - 60, hy + 110), (x + 60, hy + 110)], 9, c)
        line(ctx, [(x, hy + 200), (x - 40, hy + 280)], 9, c)
        line(ctx, [(x, hy + 200), (x + 40, hy + 280)], 9, c)
        circle(ctx, x, hy, 52)
        fillstroke(ctx, WHITE, 6)
        if ph:
            rrect(ctx, x - 40, hy - 50, 80, 110, 12)
            fillstroke(ctx, SCREEN, 6)
            glowc(ctx, x, hy, 90, SCREEN, 0.4 + 0.2 * math.sin(t * 4))
        else:
            for ex in (-16, 16):
                circle(ctx, x + ex, hy - 8, 6)
                rgba(ctx, INK)
                ctx.fill()
            ctx.new_path()
            ctx.arc(x, hy + 10, 18, 0.2, math.pi - 0.2)
            outline(ctx, 5)
            ctx.stroke()
    label(ctx, "MY FAMILY", 960, 380, 60, CORAL, face="Fredoka", shadow=False, a=k_(t, 0.2))


@shot("c7")
def c7(ctx, t, d):
    # "Daddy, will you walk me to school?" — she stands by the door with her school bag
    with cam(ctx, t, d, 1.0, 1.03, (960, 540), (960, 540)):
        x = living(ctx, t, 2038, night=False, pics=("wedding", "baby"), who=DAN31)
        dan_on_sofa(ctx, t, DAN31, x, mouth="flat")
        door(ctx, 1640, FY, 250, 560, hexc("C9965F"), open_k=0.6, light=hexc("FFF1C2"))
        fig(GIRL6, ctx, t, 1440, FY, 1.0, -1, "talk", look=(-1, -0.2), mouth="talk", talk=1.0)
        rrect(ctx, 1460, FY - 260, 70, 90, 14)
        fillstroke(ctx, CORAL, 5)
    datestamp(ctx, t, "SEPTEMBER 2038")


@shot("c8")
def c8(ctx, t, d):
    # "Next time, sweetie." — she walks out alone; the door closes
    with cam(ctx, t, d, 1.0, 1.02, (960, 540), (960, 540)):
        x = living(ctx, t, 2038, night=False, pics=("wedding", "baby"), who=DAN31)
        fig(DAN31, ctx, t, x, FY, 1.0, 1, "phone", prop="phone", seat=True, look=(0.6, 0.6), mouth="talk",
            talk=1.0 if t < 1.2 else 0.0, glow=SCREEN)
        door(ctx, 1640, FY, 250, 560, hexc("C9965F"), open_k=max(0.0, 0.6 - 0.6 * clamp((t - 1.2) / 0.8)),
             light=hexc("FFF1C2"))
        if t < 1.6:
            walk(GIRL6, ctx, t, 1.6, 1440, 1660, FY, look=(1, 0), mouth="sad")


# ======================================================================== 3  the forties and fifties
def friend_wall(ctx, t, fade, x0=380, y=360):
    for k in range(5):
        a = clamp(1 - fade * (0.6 + 0.2 * k))
        frame_pic(ctx, x0 + k * 290, y + 30 * (k % 2), 220, 260, "friends", col=GOLD, a=max(0.12, a))


@shot("d0")
def d0(ctx, t, d):
    chap(ctx, t, d, 3, "THE MIDDLE", MINT)
    # friends don't leave, they fade: photos on a wall losing their colour
    grad(ctx, hexc("8A6A9E"), hexc("6A4E86"))
    friend_wall(ctx, t, clamp((t - 0.5) / 3.0))
    big(ctx, t, "THEY JUST FADE.", 960, 900, 130, WHITE, at=1.6)
    datestamp(ctx, t, "2044")


@shot("d0", 1)
def d0p1(ctx, t, d):
    # nights out with friends, year by year: the bars get shorter, nobody storms off
    grad(ctx, hexc("6A4E86"), hexc("8A6A9E"))
    yrs = (2036, 2038, 2040, 2042, 2044)
    for k, y in enumerate(yrs):
        g = ease_out(clamp((t - 0.2 - 0.25 * k) / 0.6))
        hgt = (520 - 95 * k) * g
        x = 420 + k * 270
        rrect(ctx, x - 80, 900 - hgt, 160, max(hgt, 1), 18)
        fillstroke(ctx, (GOLD, CORAL, PINK, SKYB, MINT)[k], 6)
        label(ctx, str(y), x, 980, 60, WHITE, face="Bebas Neue", bold=False)
    label(ctx, "NIGHTS OUT WITH FRIENDS", 960, 170, 80, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.1))


@shot("d1")
def d1(ctx, t, d):
    # 45 -> 35 minutes a day with other people (all ages): two clocks
    grad(ctx, hexc("49D7FF"), hexc("4D7CFE"))
    for k, (v, x) in enumerate(((45, 560), (35, 1360))):
        circle(ctx, x, 520, 240)
        fillstroke(ctx, WHITE, 8)
        g = ease_out(clamp((t - 0.3 - 0.6 * k) / 1.0))
        ctx.new_path()
        ctx.move_to(x, 520)
        ctx.arc(x, 520, 220, -math.pi / 2, -math.pi / 2 + TAU * v / 60 * g)
        ctx.close_path()
        rgba(ctx, CORAL if k else MINT, 0.9)
        ctx.fill()
        big(ctx, t, f"{v} MIN", x, 880, 110, YEL, at=0.4 + 0.6 * k)
    label(ctx, "20 YEARS AGO", 560, 200, 60, WHITE, face="Bebas Neue", bold=False)
    label(ctx, "NOW", 1360, 200, 60, WHITE, face="Bebas Neue", bold=False)


@shot("d1", 1)
def d1b(ctx, t, d):
    # time with other people: a table with chairs emptying one by one
    grad(ctx, hexc("FFB23F"), hexc("FF6B5A"))
    rrect(ctx, 460, 700, 1000, 40, 14)
    fillstroke(ctx, WOOD, 7)
    for lx in (520, 1380):
        rrect(ctx, lx, 740, 24, 180, 6)
        fillstroke(ctx, WOOD2, 5)
    for k, (ch, x, f) in enumerate(((FRIEND, 560, 1), (FRIEND2, 760, 1), (DAN45, 1160, -1), (MAYA42, 1360, -1))):
        if t < 1.0 + 0.9 * k:
            seat_chair(ctx, ch, x, 920, facing=f)
            fig(ch, ctx, t, x, 920, 1.0, f, "talk", seat=True, look=(f * 0.6, 0.2), mouth="smile", talk=0.5)
        else:
            seat_chair(ctx, ch, x, 920, facing=f)


@shot("d2")
def d2(ctx, t, d):
    # 15-24: an hour a day -> 35 minutes
    grad(ctx, hexc("7B3FF2"), hexc("FF5FA8"))
    bars(ctx, t, [60, 35], 560, 860, 800, 520, [MINT, CORAL], ["20 YEARS AGO", "NOW"], at=0.3, ink=WHITE,
         unit=" MIN", vmax=70, gap=160)
    title(ctx, t, "AGES 15 TO 24", 960, 200, 110, WHITE)


@shot("d3")
def d3(ctx, t, d):
    # to be fair, not only the phone: long work hours (an office clock at 9 PM)
    grad(ctx, hexc("2E2A5C"), hexc("1E2140"))
    at_laptop(ctx, t, DAN45, 760, 920, 1.0, 1, mouth="flat")
    clock(ctx, t, 1500, 300, 120, 9, 10)
    label(ctx, "LONGER WORK HOURS", 960, 160, 80, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.3))


@shot("d3", 1)
def d3b(ctx, t, d):
    # empty town squares, comfortable homes
    grad(ctx, hexc("BDE6FF"), hexc("FFE9C7"))
    rrect(ctx, -100, 820, W + 200, 300, 0)
    fillstroke(ctx, hexc("D9C2A0"), 6)
    for k in range(3):
        x = 300 + k * 420
        rrect(ctx, x, 520, 260, 300, 10)
        fillstroke(ctx, (CORAL, SKYB, GOLD)[k], 7)
        for wx in range(2):
            rrect(ctx, x + 40 + wx * 120, 580, 70, 80, 6)
            fillstroke(ctx, hexc("FFE7B0"), 5)
    circle(ctx, 1600, 700, 120)
    fillstroke(ctx, hexc("8FB98A"), 7)
    label(ctx, "EMPTY SQUARES", 960, 200, 90, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.3))


@shot("d4")
def d4(ctx, t, d):
    # every hour comes from somewhere: an hourglass, the sand runs into the phone
    grad(ctx, hexc("3DDC97"), hexc("2A9D8F"))
    for sy in (-1, 1):
        rrect(ctx, 760, 540 + sy * 330 - 30, 400, 60, 20)
        fillstroke(ctx, WOOD, 8)
    ctx.new_path()
    ctx.move_to(800, 240)
    ctx.line_to(1120, 240)
    ctx.line_to(985, 540)
    ctx.line_to(1120, 840)
    ctx.line_to(800, 840)
    ctx.line_to(935, 540)
    ctx.close_path()
    rgba(ctx, WHITE, 0.35)
    ctx.fill_preserve()
    outline(ctx, 10)
    ctx.stroke()
    for k in range(10):
        yy = 540 + ((t * 200 + k * 30) % 300)
        circle(ctx, 960, yy, 6)
        rgba(ctx, GOLD)
        ctx.fill()
    bigphone(ctx, t, 1500, 760, 0.35, 0.1)


@shot("d4", 1)
def d4p1(ctx, t, d):
    # a day is 24 hours: the phone slice of the clock grows, the friends slice shrinks
    grad(ctx, hexc("2A9D8F"), hexc("1E6F68"))
    g = ease_in_out(clamp((t - 0.3) / 2.0))
    cx, cy, r = 960, 560, 330
    parts = (("SLEEP", 8, hexc("7B3FF2")), ("WORK", 9, GOLD), ("PHONE", 3.6 + 1.0 * g, SKYB),
             ("FRIENDS", 1.0 - 0.8 * g, PINK))
    rest = 24 - sum(p[1] for p in parts)
    a0 = -math.pi / 2
    for nm, h, c in parts + (("", rest, hexc("CFE8E4")),):
        a1 = a0 + TAU * h / 24
        ctx.new_path()
        ctx.move_to(cx, cy)
        ctx.arc(cx, cy, r, a0, a1)
        ctx.close_path()
        fillstroke(ctx, c, 6)
        if nm and h > 1.5:
            am = (a0 + a1) / 2
            label(ctx, nm, cx + 0.62 * r * math.cos(am), cy + 0.62 * r * math.sin(am) + 20, 50, WHITE,
                  face="Bebas Neue", bold=False)
        a0 = a1
    big(ctx, t, "24 HOURS", 960, 130, 100, WHITE, at=0.1)


@shot("d4b")
def d4b(ctx, t, d):
    # the best friend's texts thin out: a chat log with dates getting further apart, last one 2047
    grad(ctx, hexc("FFB23F"), hexc("FF6B5A"))
    phone(ctx, 960, 560, 1.1, 0.0, screen=hexc("F4F1FF"))
    with screen_clip(ctx, 960, 560, 1.1, 0.0):
        rrect(ctx, -150, -316, 300, 90, 0)
        rgba(ctx, TEAL)
        ctx.fill()
        text(ctx, "Sam", 0, -255, WHITE, align="center", face="Fredoka", size=32)
        for k, (yr, msg) in enumerate((("2041", "beers friday?"), ("2043", "u around?"), ("2045", "happy bday man"),
                                       ("2047", "hey..."))):
            if t > 0.3 + 0.5 * k:
                yy = -180 + k * 120
                text(ctx, yr, 0, yy, GREY, align="center", face="Fredoka", size=20)
                rrect(ctx, -130, yy + 12, 220, 56, 20)
                fillstroke(ctx, hexc("DDF3EA"), 3)
                text(ctx, msg, -115, yy + 50, INK, face="Fredoka", size=24)
    datestamp(ctx, t, "2047")


@shot("d4b", 1)
def d4b1(ctx, t, d):
    # not after a fight: two friends walking apart on a long path, no argument, just distance
    grad(ctx, hexc("BDE6FF"), hexc("8FC3F0"))
    rrect(ctx, -100, 860, W + 200, 260, 0)
    fillstroke(ctx, hexc("A9D18E"), 6)
    walk(DAN45, ctx, t, d, 860, 420, 880, look=(-1, 0), mouth="flat")
    walk(FRIEND, ctx, t, d, 1060, 1500, 880, look=(1, 0), mouth="flat")
    label(ctx, "NO NEXT TIME", 960, 140, 90, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.8))


@shot("d4c")
def d4c(ctx, t, d):
    # an invitation to a birthday, 2053: a card with a balloon, RSVP unticked
    grad(ctx, hexc("FF8FA3"), hexc("FF5FA8"))
    card(ctx, 960, 540, 760, 520, WHITE, rot=-0.03)
    label(ctx, "YOU'RE INVITED!", 960, 420, 80, CORAL, face="Bebas Neue", bold=False, shadow=False)
    label(ctx, "MARK TURNS 51", 960, 520, 60, INK, face="Bebas Neue", bold=False, shadow=False)
    rrect(ctx, 760, 600, 60, 60, 10)
    fillstroke(ctx, WHITE, 5)
    label(ctx, "COMING", 920, 648, 50, INK, face="Bebas Neue", bold=False, shadow=False)
    for k, c in enumerate((CORAL, SKYB, GOLD)):
        ex = 420 + 1100 * k / 2
        ey = 260 + 20 * math.sin(t * 2 + k)
        ellipse(ctx, ex, ey, 60, 74)
        fillstroke(ctx, c, 6)
        line(ctx, [(ex, ey + 74), (ex + 10, ey + 220)], 3, INK)
    datestamp(ctx, t, "2053")


@shot("d4c", 1)
def d4c1(ctx, t, d):
    # the next morning he watches the party photos instead, on the sofa
    with cam(ctx, t, d, 1.0, 1.03, (960, 540), (960, 540)):
        x = living(ctx, t, 2053, night=False, pics=("wedding", "grad", "mom"), who=DAN58)
        dan_on_sofa(ctx, t, DAN58, x, mouth="sad", brow="sad")
    phone(ctx, 1500, 560, 0.8, 0.05, screen=hexc("F4F1FF"))
    with screen_clip(ctx, 1500, 560, 0.8, 0.05):
        confetti(ctx, t, 20, 8)
        for k in range(3):
            mini(ctx, -80 + 80 * k, 120, 1.4, (CORAL, SKYB, GOLD)[k], t=t, seed=k)
    datestamp(ctx, t, "2053")


@shot("d4d")
def n_d4d(ctx, t, d):
    # nobody stops being his friend, they just stop expecting him: a group chat where his name greys out
    grad(ctx, hexc("3DDC97"), hexc("2A9D8F"))
    phone(ctx, 960, 560, 1.15, 0.0, screen=hexc("F4F1FF"))
    with screen_clip(ctx, 960, 560, 1.15, 0.0):
        for k, (nm, c) in enumerate((("SAM", CORAL), ("LEO", SKYB), ("DAN", GOLD), ("ANA", PINK))):
            y = -230 + k * 130
            fade = 1 - 0.75 * clamp((t - 0.8) / 1.2) if nm == "DAN" else 1.0
            circle(ctx, -110, y, 40)
            fillstroke(ctx, mix(c, GREY, 1 - fade), 4)
            text(ctx, nm, -50, y + 14, mix(INK, GREY, 1 - fade), face="Bebas Neue", size=48, bold=False)
    big(ctx, t, "STILL IN THE CHAT", 960, 120, 90, WHITE, at=0.3)


@shot("d5")
def d5(ctx, t, d):
    # "It's your mother's funeral, Dan. Get up." — Maya in black by the door, rain at the window
    with cam(ctx, t, d, 1.0, 1.02, (960, 540), (960, 540)):
        x = living(ctx, t, 2044, night=False, pics=("wedding", "baby", "mom"), rain=True, who=DAN45)
        dan_on_sofa(ctx, t, DAN45, x, mouth="flat")
        fig(MAYA42, ctx, t, 1640, FY, 1.0, -1, "talk", look=(-1, 0.1), mouth="talk", talk=1.0, brow="sad")
    datestamp(ctx, t, "MARCH 2044")


@shot("d6")
def d6(ctx, t, d):
    # "I'm leaving for college tomorrow. You'll call, right?" — a suitcase by the sofa
    with cam(ctx, t, d, 1.0, 1.03, (960, 540), (960, 540)):
        x = living(ctx, t, 2051, night=True, pics=("wedding", "grad", "mom"), who=DAN45)
        dan_on_sofa(ctx, t, DAN45, x, mouth="flat")
        rrect(ctx, 1240, FY - 200, 160, 200, 16)
        fillstroke(ctx, SKYB, 6)
        fig(GIRL19, ctx, t, 1560, FY, 1.0, -1, "talk", look=(-1, 0.1), mouth="talk", talk=1.0)
    datestamp(ctx, t, "JUNE 2051")


@shot("d7")
def d7(ctx, t, d):
    # he nods without looking up: close on his face, eyes down, the glow
    grad(ctx, hexc("1E2140"), hexc("2E2A5C"))
    glowc(ctx, 960, 620, 500, SCREEN, 0.4)
    ctx.save()
    ctx.translate(0, 18 * math.sin(t * 5) * clamp(1 - t))
    fig(DAN45, ctx, t, 960, 1650, 2.3, 1, "phone", prop="phone", look=(0.3, 0.8), mouth="flat", glow=SCREEN)
    ctx.restore()


@shot("d7b")
def n_d7b(ctx, t, d):
    # the front door closes behind her, he doesn't hear it: hallway, door swinging shut, Dan's glow on the wall
    era = era_of(2051)
    wallpaper(ctx, era, kind=1)
    rrect(ctx, -50, FY, W + 100, 300, 0)
    fillstroke(ctx, era["floor"], 6)
    door(ctx, 1300, FY, 260, 580, hexc("C9965F"), open_k=max(0.0, 0.6 - 0.6 * clamp((t - 0.3) / 1.0)),
         light=hexc("FFF1C2"))
    glowc(ctx, 420, 600, 360, SCREEN, 0.35 + 0.1 * math.sin(t * 3))
    x = 380
    sofa_for(ctx, DAN45, 200, FY, 520, era["sofa"])
    fig(DAN45, ctx, t, x, FY, 1.0, 1, "phone", prop="phone", seat=True, look=(0.6, 0.6), mouth="flat",
        glow=SCREEN)
    if t > 1.3:
        label(ctx, "CLICK.", 1300, 220, 80, WHITE, face="Bebas Neue", bold=False, a=k_(t, 1.3))
    datestamp(ctx, t, "JUNE 2051")


@shot("d8")
def d8(ctx, t, d):
    # this is where most videos would blame Dan: a finger pointing at him, then turning around
    grad(ctx, hexc("FF5A5F"), hexc("B8123C"))
    fig(DAN45, ctx, t, 600, 960, 1.1, 1, "phone", prop="phone", look=(0.6, 0.6), mouth="flat", glow=SCREEN)
    ang = math.pi * ease_in_out(clamp((t - 1.0) / 1.0))
    ctx.save()
    ctx.translate(1300, 560)
    ctx.rotate(ang)
    ctx.new_path()
    ctx.move_to(-300, -40)
    ctx.line_to(-80, -40)
    ctx.line_to(-80, -110)
    ctx.line_to(60, 0)
    ctx.line_to(-80, 110)
    ctx.line_to(-80, 40)
    ctx.line_to(-300, 40)
    ctx.close_path()
    ctx.restore()
    ctx.save()
    ctx.translate(1300, 560)
    ctx.rotate(ang + math.pi)
    ctx.new_path()
    ctx.move_to(-60, -40)
    ctx.line_to(160, -40)
    ctx.line_to(160, -110)
    ctx.line_to(300, 0)
    ctx.line_to(160, 110)
    ctx.line_to(160, 40)
    ctx.line_to(-60, 40)
    ctx.close_path()
    fillstroke(ctx, YEL, 8)
    ctx.restore()
    big(ctx, t, "BLAME DAN?", 1300, 220, 120, WHITE, at=0.2)


@shot("d8", 1)
def d8b(ctx, t, d):
    # someone designed it that way: a drafting table with the phone blueprint
    grad(ctx, hexc("1E4B8F"), hexc("123068"))
    for k in range(-6, 30):
        line(ctx, [(k * 80, 0), (k * 80, H)], 2, WHITE, 0.10)
    rrect(ctx, 560, 160, 800, 640, 20)
    fillstroke(ctx, hexc("D6ECFF"), 8)
    g = ease_out(clamp(t / 2.0))
    rrect(ctx, 820, 220, 280 * g, 520 * g, 30)
    outline(ctx, 6)
    ctx.stroke()
    for k in range(4):
        line(ctx, [(840, 300 + 100 * k), (840 + 240 * g, 300 + 100 * k)], 6, CORAL)
    big(ctx, t, "DESIGNED THAT WAY", 960, 960, 110, YEL, at=0.8)


# ======================================================================== 4  who built the sofa
def courtroom(ctx, t):
    grad(ctx, hexc("C9965F"), hexc("8A5632"))
    for k in range(6):
        rrect(ctx, 80 + k * 320, 120, 220, 560, 20)
        fillstroke(ctx, hexc("B77B4B"), 6)
    rrect(ctx, 560, 560, 800, 360, 20)
    fillstroke(ctx, hexc("6E4428"), 8)


@shot("e0")
def e0(ctx, t, d):
    chap(ctx, t, d, 4, "WHO BUILT THIS", CORAL)
    # halfway through Dan's life: the timeline road again, a pin at the middle
    grad(ctx, hexc("FFE9C7"), hexc("FFB23F"))
    line(ctx, [(160, 640), (1760, 640)], 14, INK)
    for k, y in enumerate((2026, 2040, 2054, 2068, 2082)):
        x = 160 + k * 400
        circle(ctx, x, 640, 22)
        fillstroke(ctx, CORAL, 6)
        label(ctx, str(y), x, 720, 54, INK, face="Bebas Neue", bold=False, shadow=False)
    g = ease_out(clamp((t - 0.2) / 1.2))
    circle(ctx, 160 + 800 * g, 560, 40)
    fillstroke(ctx, YEL, 7)
    label(ctx, "HALFWAY", 960, 400, 90, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 1.2))


@shot("e0", 1)
def e0b(ctx, t, d):
    # whose fault? a scale: Dan on one side, a huge app logo on the other
    grad(ctx, hexc("7B3FF2"), hexc("4D7CFE"))
    tilt = 0.15 * math.sin(t * 1.2)
    ctx.save()
    ctx.translate(960, 400)
    ctx.rotate(tilt)
    line(ctx, [(-520, 0), (520, 0)], 16, INK)
    for sx in (-1, 1):
        line(ctx, [(sx * 480, 0), (sx * 480, 200)], 6, INK)
        ellipse(ctx, sx * 480, 220, 160, 30)
        fillstroke(ctx, GOLD, 6)
    ctx.restore()
    line(ctx, [(960, 400), (960, 900)], 16, INK)
    fig(DAN45, ctx, t, 960 - 480 * math.cos(tilt), 610 - 480 * math.sin(tilt) + 0, 0.45, 1, "shrug", mouth="flat")
    rrect(ctx, 960 + 480 * math.cos(tilt) - 80, 470 + 480 * math.sin(tilt), 160, 160, 40)
    fillstroke(ctx, PINK, 7)
    big(ctx, t, "WHOSE FAULT?", 960, 1010, 110, WHITE, at=0.4)


@shot("e1")
def e1(ctx, t, d):
    # 2006: a young designer at an old computer, a web page with a NEXT PAGE button
    grad(ctx, hexc("BDE6FF"), hexc("8FC3F0"))
    at_laptop(ctx, t, FRIEND, 560, 920, 1.0, 1, mouth="smile", screen=hexc("F4F1FF"))
    card(ctx, 1380, 480, 620, 600, WHITE)
    for k in range(4):
        rrect(ctx, 1110, 230 + k * 100, 540, 60, 10)
        fillstroke(ctx, hexc("D6ECFF"), 4)
    rrect(ctx, 1260, 680, 240, 70, 20)
    fillstroke(ctx, SKYB, 6)
    label(ctx, "NEXT PAGE", 1380, 730, 44, INK, face="Bebas Neue", bold=False, shadow=False)
    datestamp(ctx, t, "2006")


@shot("e1", 1)
def e1b(ctx, t, d):
    # infinite scroll: the button dissolves, the page keeps unrolling downward forever
    grad(ctx, hexc("FFB23F"), hexc("FF6B5A"))
    off = (t * 260) % 140
    for k in range(-1, 9):
        if -60 + k * 140 - off < 260:
            continue
        rrect(ctx, 660, -60 + k * 140 - off, 600, 100, 16)
        fillstroke(ctx, (WHITE, PAPER)[k % 2], 5)
    a = 1 - clamp(t / 1.0)
    if a > 0:
        rrect(ctx, 840, 900, 240, 70, 20)
        fillstroke(ctx, SKYB, 6, a)
    big(ctx, t, "INFINITE SCROLL", 960, 160, 120, WHITE, at=0.5)


@shot("e2")
def e2(ctx, t, d):
    # he meant it to be helpful, today he regrets it: the designer older, head in his hand
    grad(ctx, hexc("5B4B8A"), hexc("2E2A5C"))
    seat_chair(ctx, FRIEND, 820, 920)
    fig(FRIEND, ctx, t, 820, 920, 1.0, 1, "chin", seat=True, look=(0.4, 0.4), mouth="sad", brow="sad")
    thought(ctx, t, 1380, 340, 460, 140, "I REGRET IT", a=k_(t, 0.6), size=60)


@shot("e3")
def e3(ctx, t, d):
    # the bottom of the page was a tiny moment to decide: a little fork in the road at the page's end
    grad(ctx, hexc("3DDC97"), hexc("2A9D8F"))
    card(ctx, 760, 520, 600, 700, WHITE)
    rrect(ctx, 560, 780, 400, 70, 20)
    fillstroke(ctx, SKYB, 6)
    label(ctx, "KEEP GOING?", 760, 830, 48, INK, face="Bebas Neue", bold=False, shadow=False)
    fig(DAN, ctx, t, 1360, 940, 1.0, -1, "think", look=(-0.8, -0.2), mouth="flat")
    label(ctx, "A MOMENT TO DECIDE", 960, 140, 90, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.3))


@shot("e3", 1)
def e3b(ctx, t, d):
    # take away the bottom, take away the moment: the fork vanishes, a slide carries Dan down
    grad(ctx, hexc("FF5FA8"), hexc("7B3FF2"))
    ctx.new_path()
    ctx.move_to(200, 200)
    ctx.curve_to(700, 260, 900, 700, 1720, 980)
    ctx.set_line_width(60)
    rgba(ctx, INK)
    ctx.stroke()
    ctx.new_path()
    ctx.move_to(200, 200)
    ctx.curve_to(700, 260, 900, 700, 1720, 980)
    ctx.set_line_width(44)
    rgba(ctx, SKYB)
    ctx.stroke()
    u = (t * 0.35) % 1
    px = (1 - u) ** 3 * 200 + 3 * (1 - u) ** 2 * u * 700 + 3 * (1 - u) * u * u * 900 + u ** 3 * 1720
    py = (1 - u) ** 3 * 200 + 3 * (1 - u) ** 2 * u * 260 + 3 * (1 - u) * u * u * 700 + u ** 3 * 980
    mini(ctx, px, py - 20, 1.3, TEAL, t=t)


@shot("e3b")
def e3b_(ctx, t, d):
    # every app you scroll today: a wall of phones, every feed without a bottom
    grad(ctx, hexc("1E2140"), hexc("2E2A5C"))
    for k in range(5):
        feed(ctx, t, 240 + k * 360, 540, 0.62, 0.04 * (-1) ** k, speed=140 + 40 * k, seed=k)
    label(ctx, "EVERY FEED. NO BOTTOM.", 960, 1010, 80, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.4))


@shot("e3b", 1)
def e3b1(ctx, t, d):
    # the decision is yours alone, at the worst moment: Dan in bed, 2 AM, alone with the scroll
    grad(ctx, NIGHT, NIGHT2)
    with cam(ctx, t, d, 1.0, 1.04, (960, 600), (980, 600)):
        lie_in_bed(ctx, t, DAN, 360, 920, 900, BLUE, 1.0, look=(0.6, -0.4), mouth="flat", prop="phone", glow=SCREEN)
        glowc(ctx, 800, 450, 300, SCREEN, 0.4)
    clock(ctx, t, 1600, 220, 100, 2, 0 + 8 * t)
    datestamp(ctx, t, "2:00 AM")


@shot("e4")
def e4(ctx, t, d):
    # March 2026, Los Angeles: the courthouse steps
    grad(ctx, hexc("BDE6FF"), hexc("FFE9C7"))
    rrect(ctx, 460, 300, 1000, 520, 10)
    fillstroke(ctx, PAPER, 8)
    for k in range(6):
        rrect(ctx, 520 + k * 160, 380, 60, 440, 10)
        fillstroke(ctx, WHITE, 6)
    ctx.new_path()
    ctx.move_to(420, 300)
    ctx.line_to(960, 140)
    ctx.line_to(1500, 300)
    ctx.close_path()
    fillstroke(ctx, PAPER, 8)
    for k in range(3):
        rrect(ctx, 400 - 30 * k, 820 + 40 * k, 1120 + 60 * k, 40, 6)
        fillstroke(ctx, hexc("E3D6BE"), 5)
    datestamp(ctx, t, "MARCH 2026")


@shot("e4", 1)
def e4b(ctx, t, d):
    # a jury did something no jury had done before: twelve jurors
    courtroom(ctx, t)
    for k in range(12):
        x = 300 + (k % 6) * 260
        y = 560 + (k // 6) * 200
        mini(ctx, x, y, 1.3, (CORAL, SKYB, GOLD, MINT, PINK, TEAL)[k % 6], t=t, seed=k)
    big(ctx, t, "A FIRST", 960, 200, 140, YEL, at=0.6)


@shot("e5")
def e5(ctx, t, d):
    # negligent in how they designed their apps: the judge, the gavel
    courtroom(ctx, t)
    fig(JUDGE, ctx, t, 960, 820, 1.1, 1, "idle", look=(0, 0.2), mouth="flat", prop="gavel")
    stamp(ctx, t, "NEGLIGENT", 1480, 260, at=1.0, col=CORAL, size=120)


@shot("e5", 1)
def e5b(ctx, t, d):
    # a young woman who started on video apps at six and a photo app at eleven: a child grows up, phone in hand
    grad(ctx, hexc("FFD6E8"), hexc("FF8FA3"))
    for k, (s, age) in enumerate(((0.55, "6"), (0.75, "11"), (1.0, "20"))):
        x = 420 + k * 540
        fig(GIRL19, ctx, t, x, 940, s, 1, "phone", prop="phone", look=(0.6, 0.6), mouth="flat", glow=SCREEN)
        big(ctx, t, age, x, 300, 120, WHITE, at=0.3 + 0.5 * k)


@shot("e6")
def e6(ctx, t, d):
    # the internal words: a memo on the screen, the line highlighted
    grad(ctx, hexc("2E2A5C"), hexc("1E2140"))
    card(ctx, 960, 540, 1300, 640, WHITE)
    label(ctx, "INTERNAL MEMO", 960, 300, 60, GREY, face="Bebas Neue", bold=False, shadow=False)
    g = ease_out(clamp((t - 0.5) / 1.5))
    rrect(ctx, 380, 430, 1160 * g, 120, 10)
    rgba(ctx, YEL, 0.85)
    ctx.fill()
    label(ctx, "\u201cIF WE WANNA WIN BIG WITH TEENS,", 960, 510, 66, INK, face="Bebas Neue", bold=False, shadow=False)
    label(ctx, "WE MUST BRING THEM IN AS TWEENS.\u201d", 960, 640, 66, INK, face="Bebas Neue", bold=False, shadow=False)


@shot("e6", 1)
def e6b1(ctx, t, d):
    # tweens: a 10-year-old on a phone, a big hook coming down from above
    grad(ctx, hexc("FFB23F"), hexc("FF6B5A"))
    fig(GIRL6, ctx, t, 960, 960, 1.5, 1, "phone", prop="phone", look=(0.5, 0.6), mouth="flat", glow=SCREEN)
    y = -200 + 360 * ease_out(clamp((t - 0.2) / 1.2))
    line(ctx, [(1300, -100), (1300, y)], 10, INK)
    ctx.new_path()
    ctx.arc(1300, y + 60, 60, 0, math.pi)
    ctx.set_line_width(14)
    rgba(ctx, GREY)
    ctx.stroke()


@shot("e6b")
def e6b_(ctx, t, d):
    # New Mexico: a second court, $375 million in a stack of bills
    grad(ctx, hexc("FFE9C7"), hexc("F2C98A"))
    for k in range(int(clamp(t / 1.5) * 12)):
        rrect(ctx, 760 + 20 * math.sin(k), 900 - k * 40, 400, 36, 8)
        fillstroke(ctx, MINT, 5)
    big(ctx, t, "$375 MILLION", 960, 240, 150, YEL, at=0.8)
    datestamp(ctx, t, "MARCH 2026")


@shot("e6b", 1)
def e6b2(ctx, t, d):
    # for misleading people about how safe its apps were: a SAFE label peeling off a phone
    grad(ctx, hexc("7B3FF2"), hexc("4D7CFE"))
    bigphone(ctx, t, 960, 580, 0.9, 0.0)
    ang = -0.4 * ease_in_out(clamp((t - 0.6) / 1.2))
    ctx.save()
    ctx.translate(960, 480)
    ctx.rotate(ang)
    rrect(ctx, -200, -60, 400, 120, 20)
    fillstroke(ctx, MINT, 7)
    label(ctx, "SAFE", 0, 30, 90, INK, face="Bebas Neue", bold=False, shadow=False)
    ctx.restore()


@shot("e7")
def e7(ctx, t, d):
    # as of the date this video was made, both companies are appealing: two folders marked APPEAL
    courtroom(ctx, t)
    for k, x in enumerate((700, 1220)):
        ctx.save()
        ctx.translate(x, 700 - 20 * pop(t, 0.2 + 0.3 * k))
        rrect(ctx, -200, -140, 400, 280, 16)
        fillstroke(ctx, PAPER, 7)
        label(ctx, "APPEAL", 0, 20, 80, CORAL, face="Bebas Neue", bold=False, shadow=False)
        ctx.restore()
    label(ctx, "AS OF DECEMBER 2026", 960, 220, 80, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.3))


@shot("e8")
def e8(ctx, t, d):
    # you're not weak: tiny Dan vs a giant engineering machine of gears
    grad(ctx, hexc("2E2A5C"), hexc("1E2140"))
    for k, (gx, gy, r) in enumerate(((1250, 420, 220), (1560, 650, 150), (1100, 760, 120))):
        ctx.save()
        ctx.translate(gx, gy)
        ctx.rotate(t * (0.6 if k % 2 else -0.6))
        for j in range(10):
            ctx.save()
            ctx.rotate(j * TAU / 10)
            rrect(ctx, r - 10, -24, 46, 48, 8)
            fillstroke(ctx, GREY, 5)
            ctx.restore()
        circle(ctx, 0, 0, r)
        fillstroke(ctx, hexc("8E8AA3"), 7)
        ctx.restore()
    fig(DAN, ctx, t, 420, 960, 0.9, 1, "phone", prop="phone", look=(0.8, -0.3), mouth="oh", glow=SCREEN)
    big(ctx, t, "YOU'RE NOT WEAK.", 560, 260, 110, WHITE, at=0.4)


@shot("e8", 1)
def e8b(ctx, t, d):
    # its job is to make "one more" feel free: a price tag FREE on a phone, a tiny print below
    grad(ctx, hexc("3DDC97"), hexc("2A9D8F"))
    bigphone(ctx, t, 760, 560, 0.9, -0.04, lines_=[("ONE MORE", 70, WHITE, 0)])
    ctx.save()
    ctx.translate(1320, 460)
    ctx.rotate(-0.12)
    rrect(ctx, -200, -90, 400, 180, 26)
    fillstroke(ctx, GOLD, 8)
    label(ctx, "FREE", 0, 40, 110, INK, face="Bebas Neue", bold=False, shadow=False)
    ctx.restore()
    label(ctx, "PAID IN TIME", 1320, 700, 60, WHITE, face="Bebas Neue", bold=False, a=k_(t, 1.0))


# ======================================================================== 5  the part nobody tells you
@shot("e8b")
def n_e8b(ctx, t, d):
    # knowing that doesn't fix anything: a big question mark over "WHAT'S WRONG WITH ME?" crossed out
    grad(ctx, hexc("FF5A5F"), hexc("FF8FA3"))
    card(ctx, 960, 270, 1200, 220, WHITE, rot=-0.02)
    label(ctx, "WHAT'S WRONG WITH ME?", 960, 300, 96, INK, face="Bebas Neue", bold=False, shadow=False)
    g = ease_out(clamp((t - 1.2) / 0.6))
    if g > 0:
        line(ctx, [(420, 270), (420 + 1080 * g, 270)], 14, CORAL)
    fig(DAN, ctx, t, 960, 1060, 0.8, 1, "idle", look=(0, -1), mouth="oh", brow="sad")


@shot("e8b", 1)
def n_e8b1(ctx, t, d):
    # the new question: "WHAT WAS THIS BUILT TO DO?" over a blueprint of a phone
    grad(ctx, hexc("1E5AA8"), hexc("2E7BD0"))
    for k in range(18):
        line(ctx, [(k * 110, 0), (k * 110, H)], 2, WHITE, 0.15)
        line(ctx, [(0, k * 64), (W, k * 64)], 2, WHITE, 0.15)
    ctx.save()
    rrect(ctx, 760, 300, 400, 700, 50)
    ctx.set_dash([24, 16])
    ctx.set_line_width(7)
    rgba(ctx, WHITE)
    ctx.stroke()
    ctx.restore()
    for k in range(4):
        yy = 420 + k * 140 - (t * 60) % 140
        if 330 < yy < 960:
            rrect(ctx, 800, yy, 320, 100, 14)
            fillstroke(ctx, SKYB, 4, 0.7)
    big(ctx, t, "WHAT WAS THIS BUILT TO DO?", 960, 180, 100, YEL, at=0.2)


@shot("f0")
def f0(ctx, t, d):
    chap(ctx, t, d, 5, "THE OTHER SIDE", PINK)
    grad(ctx, hexc("49D7FF"), hexc("7B3FF2"))
    ph = ease_in_out(clamp((t - 0.6) / 1.0))
    sx = max(0.02, abs(math.cos(math.pi * ph)))
    back = ph > 0.5
    ctx.save()
    ctx.translate(960, 540)
    ctx.scale(sx, 1.0)
    rrect(ctx, -300, -200, 600, 400, 40)
    fillstroke(ctx, MINT if back else PAPER, 9)
    label(ctx, "DATA." if back else "PANIC!", 0, 40, 130, INK if back else CORAL, face="Bebas Neue", bold=False,
          shadow=False)
    ctx.restore()
    big(ctx, t, "NO PANIC.", 960, 980, 120, WHITE, at=1.4)


@shot("f1")
def f1(ctx, t, d):
    # the biggest study: 350,000 teenagers as a sea of dots
    grad(ctx, hexc("BDE6FF"), hexc("8FC3F0"))
    rnd = random.Random(2)
    n = int(clamp(t / 2.0) * 420)
    for k in range(n):
        circle(ctx, rnd.uniform(120, 1800), rnd.uniform(300, 1000), 9)
        rgba(ctx, (CORAL, SKYB, GOLD, MINT, PINK)[k % 5])
        ctx.fill()
    big(ctx, t, "350,000 TEENS", 960, 200, 130, WHITE, at=0.3)


@shot("f1", 1)
def f1b(ctx, t, d):
    # real, but small: a magnifying glass needed to see the effect
    grad(ctx, hexc("FFE9C7"), hexc("FFB23F"))
    circle(ctx, 960, 520, 260)
    fillstroke(ctx, hexc("E6F7FF"), 12)
    line(ctx, [(1140, 700), (1380, 940)], 34, INK)
    circle(ctx, 960, 520, 18 + 6 * math.sin(t * 3))
    fillstroke(ctx, CORAL, 6)
    label(ctx, "REAL. BUT SMALL.", 960, 180, 100, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.4))


@shot("f2")
def f2(ctx, t, d):
    # at most 0.4%: a big pie with a hair-thin slice
    grad(ctx, hexc("7B3FF2"), hexc("FF5FA8"))
    circle(ctx, 700, 540, 300)
    fillstroke(ctx, WHITE, 9)
    ctx.new_path()
    ctx.move_to(700, 540)
    ctx.arc(700, 540, 300, -math.pi / 2, -math.pi / 2 + TAU * 0.004 * 3)
    ctx.close_path()
    rgba(ctx, CORAL)
    ctx.fill()
    big(ctx, t, "0.4%", 1380, 560, 240, YEL, at=0.4)


@shot("f2", 1)
def f2b(ctx, t, d):
    # about the same as eating potatoes: a balance, a phone and a potato level
    grad(ctx, hexc("3DDC97"), hexc("2A9D8F"))
    line(ctx, [(460, 520), (1460, 520)], 16, INK)
    line(ctx, [(960, 520), (960, 940)], 16, INK)
    bigphone(ctx, t, 560, 380, 0.3, 0.0)
    ellipse(ctx, 1360, 440, 110, 70)
    fillstroke(ctx, hexc("C9965F"), 8)
    for k in range(3):
        circle(ctx, 1320 + 40 * k, 430 + 10 * (k % 2), 6)
        rgba(ctx, WOOD2)
        ctx.fill()
    big(ctx, t, "= POTATOES", 960, 1010, 110, WHITE, at=0.6)


@shot("f3")
def f3(ctx, t, d):
    # not poison: a poison bottle crossed out next to the phone
    grad(ctx, hexc("FFB23F"), hexc("FF6B5A"))
    rrect(ctx, 520, 360, 220, 420, 40)
    fillstroke(ctx, hexc("7FE08A"), 8)
    label(ctx, "X", 630, 600, 160, INK, face="Bebas Neue", bold=False, shadow=False)
    g = k_(t, 0.6)
    line(ctx, [(440, 300), (820, 840)], 22, CORAL, g)
    bigphone(ctx, t, 1320, 560, 0.7, 0.06)
    label(ctx, "NOT POISON", 960, 980, 90, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.8))


@shot("f4")
def f4(ctx, t, d):
    # the damage is quieter, it's what the hours replace: three things fading behind a phone
    grad(ctx, hexc("BDE6FF"), hexc("8FC3F0"))
    for k, s in enumerate(("THE WALK", "THE CALL", "THE FACE")):
        x = 380 + k * 580
        a = clamp(1 - (t - 0.8 - 0.6 * k) / 1.2) if t > 0.8 + 0.6 * k else 1.0
        card(ctx, x, 480, 460, 380, WHITE, a=max(0.15, a))
        label(ctx, s, x, 500, 70, INK, face="Bebas Neue", bold=False, shadow=False, a=max(0.15, a))
    bigphone(ctx, t, 960, 900, 0.3, 0.0)


@shot("f4", 1)
def f4b(ctx, t, d):
    # the face across the table: Maya at dinner looking at Dan, Dan looking at the phone
    grad(ctx, hexc("FFD6E8"), hexc("FF8FA3"))
    table(ctx, 960, 760, 700)
    seat_chair(ctx, MAYA42, 620, 920, facing=1)
    fig(MAYA42, ctx, t, 620, 920, 1.0, 1, "idle", seat=True, look=(1, 0), mouth="sad")
    seat_chair(ctx, DAN45, 1300, 920, facing=-1)
    fig(DAN45, ctx, t, 1300, 920, 1.0, -1, "phone", seat=True, prop="phone", look=(-0.6, 0.6), mouth="flat",
        glow=SCREEN)


@shot("f5")
def f5(ctx, t, d):
    # time is the one part you can take back: a clock hand turning backwards
    grad(ctx, hexc("3DDC97"), hexc("2A9D8F"))
    clock(ctx, t, 960, 520, 280, 3, 0, spin=-1.8)
    big(ctx, t, "TAKE IT BACK", 960, 980, 120, WHITE, at=0.6)


@shot("f6")
def f6(ctx, t, d):
    # 2025: 467 people, an app that blocks mobile internet
    grad(ctx, hexc("49D7FF"), hexc("4D7CFE"))
    for k in range(int(clamp(t / 1.6) * 60)):
        mini(ctx, 180 + (k % 15) * 110, 420 + (k // 15) * 160, 0.9, (CORAL, SKYB, GOLD, MINT)[k % 4], t=t, seed=k)
    big(ctx, t, "467 PEOPLE", 960, 220, 140, YEL, at=0.2)
    datestamp(ctx, t, "2025")


@shot("f6", 1)
def f6b(ctx, t, d):
    # two weeks, calls and texts still worked: a smartphone turning into a flip phone
    grad(ctx, hexc("FFB23F"), hexc("FF6B5A"))
    k = ease_in_out(clamp((t - 0.4) / 1.4))
    hgt = 680 * (1 - 0.4 * k)
    rrect(ctx, 960 - 170, 560 - hgt / 2, 340, hgt, 46)
    fillstroke(ctx, INK, 10)
    rrect(ctx, 960 - 140, 560 - hgt / 2 + 30, 280, hgt * 0.45, 20)
    rgba(ctx, SCREEN)
    ctx.fill()
    for j in range(9):
        rrect(ctx, 960 - 120 + (j % 3) * 90, 560 + 40 + (j // 3) * 60 * (1 - 0.3 * k), 60, 40, 10)
        fillstroke(ctx, GREY, 4, k)
    label(ctx, "CALLS + TEXTS ONLY", 960, 1000, 80, WHITE, face="Bebas Neue", bold=False, a=k_(t, 1.0))
    calendar(ctx, 1560, 300, 14, 0.7, CORAL)


@shot("f7")
def f7(ctx, t, d):
    # 314 -> 161 minutes a day
    grad(ctx, hexc("7B3FF2"), hexc("4D7CFE"))
    bars(ctx, t, [314, 161], 560, 880, 800, 560, [CORAL, MINT], ["BEFORE", "BLOCKED"], at=0.3, ink=WHITE,
         unit="", vmax=340, gap=160)
    title(ctx, t, "MINUTES A DAY ON THE PHONE", 960, 180, 90, WHITE)


@shot("f8")
def f8(ctx, t, d):
    # 91% got better at something
    grad(ctx, hexc("3DDC97"), hexc("2A9D8F"))
    ring(ctx, t, 640, 540, 280, 0.91, YEL, at=0.3, lw=70)
    big(ctx, t, "91%", 640, 610, 200, WHITE, at=0.4)
    for k, s in enumerate(("MOOD", "MENTAL HEALTH", "FOCUS")):
        rrect(ctx, 1140, 340 + k * 170, 560, 120, 30)
        fillstroke(ctx, WHITE, 6, k_(t, 0.8 + 0.4 * k))
        label(ctx, s, 1420, 420 + k * 170, 66, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.8 + 0.4 * k))


@shot("f8", 1)
def f8b(ctx, t, d):
    # their mood: a person whose face lifts from flat to smile
    grad(ctx, hexc("FFE9C7"), hexc("FFB23F"))
    fig(FRIEND2, ctx, t, 960, 1640, 2.2, 1, "idle", look=(0, -0.3), mouth="smile" if t > 0.8 else "flat",
        brow=None if t > 0.8 else "sad")
    for k in range(6):
        ang = k * TAU / 6 + t
        circle(ctx, 960 + 520 * math.cos(ang), 460 + 300 * math.sin(ang), 18)
        rgba(ctx, WHITE, 0.8 * k_(t, 0.8))
        ctx.fill()


@shot("f9")
def f9(ctx, t, d):
    # the focus test: like being ten years younger (an age counter rolling back)
    grad(ctx, hexc("49D7FF"), hexc("7B3FF2"))
    v = 45 - 10 * ease_out(clamp((t - 0.3) / 1.4))
    big(ctx, t, f"{v:.0f}", 960, 560, 360, YEL, at=0.0)
    label(ctx, "FOCUS LIKE YOU'RE 10 YEARS YOUNGER", 960, 900, 70, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.6))


@shot("f10")
def f10(ctx, t, d):
    # they didn't watch more TV: a TV crossed out
    grad(ctx, hexc("2E2A5C"), hexc("1E2140"))
    rrect(ctx, 660, 300, 600, 380, 30)
    fillstroke(ctx, hexc("4A4870"), 9)
    line(ctx, [(620, 260), (1300, 720)], 22, CORAL, k_(t, 0.4))
    label(ctx, "NOT MORE TV", 960, 900, 100, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.6))


@shot("f10", 1)
def f10b(ctx, t, d):
    # they saw people, went outside, moved: a park, friends walking and talking
    grad(ctx, hexc("BDE6FF"), hexc("FFE9C7"))
    rrect(ctx, -100, 860, W + 200, 260, 0)
    fillstroke(ctx, hexc("A9D18E"), 6)
    for k, (tx, r) in enumerate(((300, 140), (1650, 170))):
        line(ctx, [(tx, 860), (tx, 600)], 22, WOOD2)
        circle(ctx, tx, 520, r)
        fillstroke(ctx, hexc("6CC070"), 7)
    walk(FRIEND, ctx, t, d, 500, 860, 880, look=(1, -0.1), mouth="talk", talk=0.8)
    walk(FRIEND2, ctx, t, d, 640, 1000, 880, look=(-0.6, -0.1), mouth="grin")


@shot("f11")
def f11(ctx, t, d):
    # two weeks: a 14-day calendar ticking green
    grad(ctx, hexc("3DDC97"), hexc("2A9D8F"))
    for k in range(14):
        x = 320 + (k % 7) * 210
        y = 400 + (k // 7) * 230
        rrect(ctx, x - 80, y - 80, 160, 160, 20)
        on = t > 0.2 + 0.12 * k
        fillstroke(ctx, MINT if on else WHITE, 6)
        if on:
            line(ctx, [(x - 40, y), (x - 10, y + 34), (x + 46, y - 34)], 12, INK)
    big(ctx, t, "2 WEEKS", 960, 220, 140, WHITE, at=0.2)


@shot("f12")
def f12(ctx, t, d):
    # imagine a different habit over fifty years: the years glass emptying instead of filling
    grad(ctx, hexc("FFB23F"), hexc("FF5A5F"))
    v = 8.4 * (1 - ease_out(clamp((t - 0.3) / 1.8)))
    years_meter(ctx, t, 960, 930, v, at=0.0)


@shot("f12", 1)
def f12b(ctx, t, d):
    # the timeline Dan never got to see: the road of years in a gold light, a door at the end
    grad(ctx, hexc("FFE9C7"), hexc("FFD166"))
    line(ctx, [(-100, 760), (W + 100, 760)], 14, INK)
    for k in range(7):
        x = 160 + k * 280
        circle(ctx, x, 760, 22)
        fillstroke(ctx, MINT, 6)
    door(ctx, 1700, 740, 200, 420, hexc("C9965F"), open_k=0.8, light=hexc("FFF4B0"))


# ======================================================================== 6  the last years
@shot("g0")
def g0(ctx, t, d):
    chap(ctx, t, d, 6, "THE LAST YEARS", GREY)
    x = living(ctx, t, 2060, night=True, pics=("wedding", "grad", "mom"), who=DAN58)
    dan_on_sofa(ctx, t, DAN58, x, mouth="flat")


@shot("g1")
def g1(ctx, t, d):
    # "You were invited, Dad." — the daughter's wedding on a tablet video call
    grad(ctx, hexc("FFD6E8"), hexc("FFB3C7"))
    rrect(ctx, 460, 160, 1000, 680, 40)
    fillstroke(ctx, INK, 12)
    rrect(ctx, 490, 190, 940, 620, 26)
    rgba(ctx, hexc("F4F1FF"))
    ctx.fill()
    ctx.save()
    rrect(ctx, 490, 190, 940, 620, 26)
    ctx.clip()
    confetti(ctx, t, 30, 6)
    fig(GIRL28, ctx, t, 960, 1260, 1.6, 1, "talk", look=(0, -0.1), mouth="talk", talk=1.0)
    ctx.restore()
    datestamp(ctx, t, "OCTOBER 2060")


@shot("g2")
def g2(ctx, t, d):
    # January 2079, a hospital room: Maya in bed, white hair; Dan in a chair beside her
    grad(ctx, hexc("DDEBF2"), hexc("C4D8E4"))
    rrect(ctx, -100, 900, W + 200, 300, 0)
    fillstroke(ctx, hexc("B9C8D2"), 6)
    lie_in_bed(ctx, t, MAYA_OLD, 760, 900, 820, hexc("E9F0F5"), 0.95, action="idle", look=(1, 0.2),
               mouth="flat", tilt=0.25)
    seat_chair(ctx, DAN_OLD, 1720, 900, facing=-1)
    fig(DAN_OLD, ctx, t, 1720, 900, 1.0, -1, "phone", seat=True, prop="phone", look=(-0.5, 0.6), mouth="flat",
        glow=SCREEN)
    datestamp(ctx, t, "JANUARY 2079")


@shot("g2", 1)
def g2p1(ctx, t, d):
    # close on the blanket: her hand open, waiting; on the right, the glow of his screen
    grad(ctx, hexc("DDEBF2"), hexc("C4D8E4"))
    rrect(ctx, -100, 560, W + 200, 700, 60)
    fillstroke(ctx, hexc("E9F0F5"), 8)
    for k in range(5):
        line(ctx, [(0, 640 + k * 90), (W, 610 + k * 90)], 3, hexc("C4D8E4"))
    ellipse(ctx, 700, 620, 120, 70)
    fillstroke(ctx, SK_M, 7)
    for k in range(4):
        ellipse(ctx, 610 + k * 55, 560 - 10 * (k == 1), 22, 44)
        fillstroke(ctx, SK_M, 6)
    glowc(ctx, 1600, 400, 420, SCREEN, 0.45 + 0.1 * math.sin(t * 3))
    bigphone(ctx, t, 1600, 420, 0.7, 0.2, era=2079)


@shot("g3")
def g3(ctx, t, d):
    # "I used to wait for you to look up." — close on Maya, quiet, not angry
    grad(ctx, hexc("C4D8E4"), hexc("9DB8CB"))
    fig(MAYA_OLD, ctx, t, 820, 1700, 2.2, 1, "talk", look=(1, 0.1), mouth="talk", talk=0.8, brow="sad")


@shot("g3b")
def g3b_(ctx, t, d):
    # she isn't angry, she stopped years ago: a stack of old calendars, a chair by the window
    grad(ctx, hexc("9DB8CB"), hexc("7D97AB"))
    for k in range(6):
        calendar(ctx, 220 + (k % 3) * 200, 380 + (k // 3) * 230, 2040 + 6 * k, 0.55, CORAL, a=max(0.25, 1 - 0.12 * k))
    seat_chair(ctx, MAYA_OLD, 1300, 920, facing=1)
    fig(MAYA_OLD, ctx, t, 1300, 920, 1.0, 1, "idle", seat=True, look=(1, -0.2), mouth="flat")
    window(ctx, t, 1500, 200, w=300, h=340, night=False)


@shot("g3b", 1)
def g3b1(ctx, t, d):
    # on the nightstand, an old photo: the two of them at twenty-four, by the door
    grad(ctx, hexc("7D97AB"), hexc("5D7790"))
    rrect(ctx, 360, 760, 1200, 60, 14)
    fillstroke(ctx, WOOD, 8)
    card(ctx, 960, 470, 520, 600, GOLD, rot=-0.03)
    rrect(ctx, 740, 220, 440, 480, 10)
    fillstroke(ctx, hexc("C7B7E6"), 6)
    ctx.save()
    rrect(ctx, 740, 220, 440, 480, 10)
    ctx.clip()
    fig(MAYA, ctx, t, 880, 700, 0.62, 1, "idle", look=(0.6, 0), mouth="smile")
    fig(DAN, ctx, t, 1040, 700, 0.62, -1, "idle", look=(-0.6, 0), mouth="grin")
    ctx.restore()
    for k in range(18):
        x = 700 + (k * 97) % 520
        y = 200 + (k * 53) % 520
        circle(ctx, x, y + 4 * math.sin(t + k), 3)
        rgba(ctx, WHITE, 0.35)
        ctx.fill()


@shot("g4")
def g4(ctx, t, d):
    # February 2082, the house is quiet, the sofa is the same: Dan alone, dust in the light
    x = living(ctx, t, 2079, night=False, pics=("wedding", "grad", "mom"), dust=True, who=DAN_OLD, lamp=False)
    dan_on_sofa(ctx, t, DAN_OLD, x, mouth="flat")
    datestamp(ctx, t, "FEBRUARY 2082")


@shot("g4", 1)
def g4b(ctx, t, d):
    # the same sofa: the 2026 room and the 2082 room overlapping, then the young one fades
    a = 1 - clamp((t - 0.4) / 1.6)
    x = living(ctx, t, 2079, night=False, pics=("wedding", "grad", "mom"), dust=True, who=DAN_OLD, lamp=False)
    dan_on_sofa(ctx, t, DAN_OLD, x, mouth="sad", brow="sad")
    fig(DAN, ctx, t, x + 180, FY, 1.0, 1, "phone", prop="phone", seat=True, look=(0.6, 0.6), mouth="smile",
        alpha=0.5 * a)


@shot("g4b")
def n_g4b(ctx, t, d):
    # he picks up the phone out of habit, nothing new: close-up, an empty feed, "YOU'RE ALL CAUGHT UP"
    grad(ctx, hexc("6F6A78"), hexc("4A4656"))
    lift = ease_out(clamp(t / 1.0))
    bigphone(ctx, t, 960, 1000 - 440 * lift, 1.25, -0.05 * (1 - lift), era=2079,
             lines_=(("NOTHING NEW", 64, hexc("9FB4C8"), -20), ("YOU'RE ALL CAUGHT UP", 34, GREY, 40)))
    label(ctx, "OUT OF HABIT", 960, 140, 90, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.8))


@shot("g4b", 1)
def g4b1(ctx, t, d):
    # he puts it down on the cushion; the screen fades to black; outside, the light keeps going
    x = living(ctx, t, 2079, night=False, pics=("wedding", "grad", "mom"), dust=True, who=DAN_OLD, lamp=False)
    fig(DAN_OLD, ctx, t, x, FY, 1.0, 1, "idle", seat=True, look=(1, -0.3), mouth="flat", brow="sad")
    off = clamp((t - 0.5) / 1.5)
    rrect(ctx, x + 130, FY - 150, 110, 24, 8)
    fillstroke(ctx, mix(SCREEN, INK, off), 5)
    datestamp(ctx, t, "FEBRUARY 2082")


@shot("g5")
def g5(ctx, t, d):
    # the screen: "You've reached the end of your feed."
    grad(ctx, hexc("10131C"), hexc("1E2140"))
    phone(ctx, 960, 560, 1.25, 0.0, screen=hexc("F4F1FF"))
    with screen_clip(ctx, 960, 560, 1.25, 0.0):
        line(ctx, [(-60, -40), (-10, 20), (80, -90)], 16, MINT, k_(t, 0.2))
        text(ctx, "You've reached the", 0, 110, INK, align="center", face="Fredoka", size=32)
        text(ctx, "end of your feed.", 0, 160, INK, align="center", face="Fredoka", size=32)


@shot("g6")
def g6(ctx, t, d):
    # eight years, taken one minute at a time: the years glass full, minutes dropping in like drops
    grad(ctx, hexc("2E2A5C"), hexc("1E2140"))
    years_meter(ctx, t, 960, 930, 8.4, at=0.0)
    for k in range(6):
        ph = ((t * 1.1 + k / 6) % 1)
        circle(ctx, 1380 - 330 * ph, 120 + 300 * ph * ph, 12)
        rgba(ctx, SCREEN)
        ctx.fill()


@shot("g6", 1)
def g6p1(ctx, t, d):
    # the road from 24 to 80, minute by minute the blue patches spread across it
    grad(ctx, hexc("FFB23F"), hexc("FF6B5A"))
    rrect(ctx, 160, 500, 1600, 140, 70)
    fillstroke(ctx, hexc("3A3F5C"), 8)
    rnd = random.Random(4)
    n = int(clamp(t / 3.0) * 160)
    for k in range(n):
        px = rnd.uniform(220, 1700)
        py = rnd.uniform(530, 610)
        rrect(ctx, px - 9, py - 9, 18, 18, 4)
        rgba(ctx, SCREEN)
        ctx.fill()
    label(ctx, "24", 160, 450, 90, WHITE, face="Bebas Neue", bold=False)
    label(ctx, "80", 1760, 450, 90, WHITE, face="Bebas Neue", bold=False)
    fig(DAN_OLD, ctx, t, 1640, 1060, 0.6, -1, "idle", look=(-1, -0.4), mouth="sad", brow="sad")


# ======================================================================== 7  back to the doorway
@shot("h0")
def h0(ctx, t, d):
    chap(ctx, t, d, 7, "BACK TO THE DOOR", MINT)
    with cam(ctx, t, d, 1.03, 1.0, (940, 540), (960, 540)):
        x = living(ctx, t, 2026, night=True, lamp=True)
        dan_on_sofa(ctx, t, DAN, x, mouth="smile", look=(0.8, 0.6))
        door(ctx, 260, FY, 250, 560, hexc("C9965F"), open_k=0.7, light=hexc("FFE7B0"))
        fig(MAYA, ctx, t, 260, FY, 1.0, 1, "hold", look=(1, 0.1), mouth="flat")
    datestamp(ctx, t, "NOVEMBER 2026")


@shot("h0", 1)
def h0b(ctx, t, d):
    # Maya's keys, the clock again at 8:55 (the first image, from her side)
    grad(ctx, hexc("C9605A"), hexc("F3B27A"))
    fig(MAYA, ctx, t, 1160, 1650, 2.1, -1, "hold", look=(-0.6, 0.0), mouth="flat")
    clock(ctx, t, 420, 330, 130, 8, 55)
    datestamp(ctx, t, "NOVEMBER 2026", at=-1)


@shot("h1")
def h1(ctx, t, d):
    # "We're going to be late." — the same words as the start
    with cam(ctx, t, d, 1.01, 1.05, (960, 560), (930, 560)):
        x = living(ctx, t, 2026, night=True, sofa_x=900, sofa_w=560)
        dan_on_sofa(ctx, t, DAN, x, mouth="flat")
        door(ctx, 320, FY, 250, 560, hexc("C9965F"), open_k=0.7, light=hexc("FFE7B0"))
        fig(MAYA, ctx, t, 330, FY, 1.0, 1, "talk", look=(1, 0.2), mouth="talk", talk=1.0)


@shot("h2")
def h2(ctx, t, d):
    # this time Dan puts the phone face down on the sofa arm
    grad(ctx, hexc("5E4FA2"), hexc("2E2A5C"))
    rrect(ctx, 200, 700, 1520, 300, 50)
    fillstroke(ctx, CORAL, 9)
    k = ease_in_out(clamp((t - 0.3) / 1.0))
    ctx.save()
    ctx.translate(960, 640 + 120 * k)
    ctx.scale(1, 1 - 1.6 * k if k < 0.5 else -(1 - 1.6 * (1 - k)) if k < 1 else -1)
    rrect(ctx, -170, -90, 340, 180, 30)
    fillstroke(ctx, INK if k > 0.5 else SCREEN, 8)
    ctx.restore()
    big(ctx, t, "FACE DOWN.", 960, 280, 140, WHITE, at=1.0)


@shot("h3")
def h3(ctx, t, d):
    # "Coming." — he stands and walks to the door, to Maya
    with cam(ctx, t, d, 1.0, 1.03, (960, 540), (900, 540)):
        living(ctx, t, 2026, night=True, lamp=True)
        door(ctx, 260, FY, 250, 560, hexc("C9965F"), open_k=0.7, light=hexc("FFE7B0"))
        fig(MAYA, ctx, t, 260, FY, 1.0, 1, "idle", look=(1, 0.1), mouth="grin")
        walk(DAN, ctx, t, max(d, 2.0), 820, 480, FY, look=(-1, 0), mouth="talk" if t < 0.8 else "smile",
             talk=1.0 if t < 0.8 else 0.0)


@shot("h4")
def h4(ctx, t, d):
    # you don't have to throw your phone away: a phone resting on a shelf, not in a bin
    grad(ctx, hexc("3DDC97"), hexc("2A9D8F"))
    rrect(ctx, 460, 640, 1000, 40, 12)
    fillstroke(ctx, WOOD, 7)
    bigphone(ctx, t, 960, 560, 0.25, -1.5)
    big(ctx, t, "NOTICE THE MINUTE.", 960, 300, 120, WHITE, at=0.6)


@shot("h4", 1)
def h4b(ctx, t, d):
    # the whole timeline is made of minutes: a timeline built of tiny clock faces
    grad(ctx, hexc("FFE9C7"), hexc("FFB23F"))
    for k in range(int(clamp(t / 1.8) * 40)):
        x = 140 + (k % 20) * 84
        y = 460 + (k // 20) * 140
        clock(ctx, t, x, y, 34, k % 12, (k * 7) % 60)
    big(ctx, t, "MADE OF MINUTES", 960, 240, 120, WHITE, at=0.2)


@shot("h4b")
def n_h4b(ctx, t, d):
    # tonight, try one small thing: two people talking at a table, a phone turned face down between them
    grad(ctx, hexc("FFE9C7"), hexc("FFC56B"))
    seat_chair(ctx, FRIEND2, 660, 920)
    seat_chair(ctx, FRIEND, 1260, 920, facing=-1)
    fig(FRIEND2, ctx, t, 660, 920, 1.0, 1, "talk", seat=True, look=(1, 0), mouth="talk")
    fig(FRIEND, ctx, t, 1260, 920, 1.0, -1, "idle", seat=True, look=(-1, 0), mouth="smile")
    table(ctx, 960, 770, 520)
    flip = clamp((t - 0.8) / 0.5)
    rrect(ctx, 900, 724 - 30 * math.sin(flip * math.pi), 120, 22, 8)
    fillstroke(ctx, SCREEN if flip < 0.5 else INK, 5)
    big(ctx, t, "FACE DOWN.", 960, 210, 130, WHITE, at=1.0)


@shot("h4b", 1)
def n_h4b1(ctx, t, d):
    # just once: a single tally mark, big, being drawn
    grad(ctx, hexc("3DDC97"), hexc("49D7FF"))
    g = ease_out(clamp((t - 0.2) / 0.8))
    line(ctx, [(960, 220), (960, 220 + 440 * g)], 40, WHITE)
    big(ctx, t, "JUST ONCE.", 960, 900, 140, YEL, at=0.8)


@shot("h5")
def h5(ctx, t, d):
    # end card 1: Dan and Maya walking out together into the night street
    grad(ctx, NIGHT, NIGHT2)
    stars(ctx, t, 50, 3, 520)
    skyline(ctx, t, 800, 3)
    rrect(ctx, -100, 900, W + 200, 300, 0)
    fillstroke(ctx, hexc("3A3F5C"), 6)
    walk(DAN, ctx, t, d, 600, 1100, 920, look=(0.6, -0.2), mouth="smile")
    walk(MAYA, ctx, t, d, 760, 1260, 920, look=(-0.6, -0.2), mouth="grin")


@shot("h5", 1)
def h5b(ctx, t, d):
    # end card 2: "watch it next" with the arrow pointing at the end-screen video (bottom centre)
    grad(ctx, hexc("49D7FF"), hexc("4D7CFE"))
    rays = 18
    for k in range(rays):
        a0 = k * TAU / rays + t * 0.05
        ctx.new_path()
        ctx.move_to(960, 540)
        ctx.line_to(960 + 3000 * math.cos(a0), 540 + 3000 * math.sin(a0))
        ctx.line_to(960 + 3000 * math.cos(a0 + math.pi / rays), 540 + 3000 * math.sin(a0 + math.pi / rays))
        ctx.close_path()
        rgba(ctx, WHITE, 0.08)
        ctx.fill()
    big(ctx, t, "WATCH IT NEXT", 960, 300, 150, WHITE, at=0.2)
    y = 560 + 20 * math.sin(t * 4)
    ctx.new_path()
    ctx.move_to(900, y)
    ctx.line_to(1020, y)
    ctx.line_to(1020, y + 120)
    ctx.line_to(1100, y + 120)
    ctx.line_to(960, y + 240)
    ctx.line_to(820, y + 120)
    ctx.line_to(900, y + 120)
    ctx.close_path()
    fillstroke(ctx, YEL, 9)


@shot("h5", 2)
def h5c(ctx, t, d):
    # end card 3: subscribe, the bell
    grad(ctx, hexc("FF5FA8"), hexc("7B3FF2"))
    big(ctx, t, "SUBSCRIBE", 960, 420, 180, WHITE, at=0.2)
    label(ctx, "THE REAL WHY BEHIND YOUR GENERATION", 960, 560, 60, WHITE, face="Bebas Neue", bold=False,
          a=k_(t, 0.6))


@shot("end", 0)
def end_0(ctx, t, d):
    # the last seconds under the end screen: the street at night, the doorway light behind them, centre left free
    grad(ctx, NIGHT, NIGHT2)
    stars(ctx, t, 60, 3, 600)
    skyline(ctx, t, 820, 3)
    rrect(ctx, -100, 960, W + 200, 300, 0)
    fillstroke(ctx, hexc("3A3F5C"), 6)
    big(ctx, t, "THANKS FOR WATCHING", 960, 150, 90, WHITE, at=0.2)
