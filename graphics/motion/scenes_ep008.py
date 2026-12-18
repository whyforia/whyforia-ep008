"""Whyforia ep. 008 (GTA 6 Ruined His Life) — every shot.

Story only, no statistics (owner, 18 Dec 2026). Cast: people08 (front-facing, the thumbnail faces). The camera
sits where the TV is: Dan faces us, the screen light on his face, the BACK of the pad in his hands (pad_back).
The game itself is never shown as real art: only a generic glowing city (POV shots with pov_pad) — no logos.
Owner's rules (13:05 / 13:27): hands at the sides unless the scene needs them; objects held properly; every
screen shows something; the baby sits naturally in arms or in the carrier; nothing floats; heads never cut at
the top; every cut a new drawing; no shot over 5 s; everyone at the same scale in a shot.
"""
import math
import random
import cairo
TAU = 2 * math.pi

import people08 as P
from engine import W, H, rgba, text, rrect, clamp, ease_in_out, ease_out
from face08 import hx
from kit02 import (INK, CREAM, WHITE, NIGHT, NIGHT2, DUSK, AMBER, GOLD, CORAL, ROSE, MINT, TEAL, SKYB, BLUE,
                   GREY, PAPER, WOOD, WOOD2, BRICK, label, chapter, grad, glowc, stars, moon, skyline, bubble,
                   heart, big, confetti, card)
from kit27 import hexc, mix, fillstroke, pop, TAU
import kit27 as K


def outline(ctx, lw=6, a=1.0, col=INK):
    """Stroke the current path (kit27.outline only sets the pen: alone it drew nothing and left the path
    behind, which the next fill then painted dark)."""
    K.outline(ctx, lw, a, col)
    ctx.stroke()



def line(ctx, x0, y0, x1, y1, col=INK, lw=6, a=1.0):
    K.line(ctx, [(x0, y0), (x1, y1)], lw, col, a)


def circle(ctx, x, y, r, fill, edge=None, lw=5, a=1.0):
    K.circle(ctx, x, y, r)
    if edge is None:
        rgba(ctx, fill, a)
        ctx.fill()
    else:
        fillstroke(ctx, fill, lw, a, edge)


def ellipse(ctx, x, y, rx, ry, fill, edge=None, lw=5, a=1.0):
    K.ellipse(ctx, x, y, rx, ry)
    if edge is None:
        rgba(ctx, fill, a)
        ctx.fill()
    else:
        fillstroke(ctx, fill, lw, a, edge)


SHOTS = {}
_STAMPS = []


def shot(lid, part=0):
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


def chap(t, d, n, title, col=CORAL):
    _STAMPS.append((t, d, n, title, col))


def k_(t, at, dur=0.5):
    return ease_out(clamp((t - at) / dur))


# ------------------------------------------------------------------------------------------- extra cast
P.CAST.update({
    "sam30": dict(P.CAST["sam24"], age=30, stubble=True, shirt="E08E1E", hood="B8701A"),
    "sam60": dict(P.CAST["sam24"], age=60, hair="9A9A9A", brow="8A8A8A", hair_style="mid", shirt="8E6BBF",
                  hood="6A4E99", stubble=True),
    "maya50": dict(P.CAST["maya40"], age=50, hair="7A5A48", brow="5A3E2E", shirt="3DDC97", coat="2A9D8F"),
    "mom60": dict(P.CAST["mom"], age=62, hair="9C8E86", brow="7C6E66", shirt="E07A5F"),
    "dad70": dict(P.CAST["dad"], age=70),
    "anna": dict(P.CAST["maya24"], age=32, skin="F3D2B8", hair="D9A94A", brow="A87A30", shirt="FFFFFF", coat="FFFFFF",
                 pants="FFFFFF", shoes="F4F1E6", lips="C8576A", iris="3E7BC1"),
})

NAVY = hexc("1E2140")
GLOW = (0.37, 0.75, 1.0)
SKIN = {k: hx(v["skin"]) for k, v in P.CAST.items()}


def person(ctx, key, x, y, s, **kw):
    """people08.person with a guard: the head must stay inside the frame (owner, 13:27)."""
    top = y - (P.CAST[key]["h"] + 20) * s
    assert top >= 0 or kw.pop("allow_cut", False), f"{key}: head cut at the top ({top:.0f})"
    kw.pop("allow_cut", None)
    kw.pop("glow", None)                      # the blue face tint read as a sick grey face: never used
    P.person(ctx, key, x, y, s, **kw)


def walker(ctx, key, t, d, x0, x1, y, s, **kw):
    """A person crossing the frame; the step is driven by the distance walked (feet never slide)."""
    k = ease_in_out(clamp(t / max(d, 0.1)))
    x = x0 + (x1 - x0) * k
    dist = abs(x1 - x0) * k
    pose = kw.pop("pose", "stand")
    person(ctx, key, x, y, s, pose=pose + "_walk", t=dist / (s * 260), **kw)
    return x


# ------------------------------------------------------------------------------------------- rooms
def wall(ctx, col, col2=None, fy=860, stripes=True):
    ctx.rectangle(0, 0, W, fy)
    rgba(ctx, col)
    ctx.fill()
    if stripes and col2 is not None:
        for k in range(0, 14):
            ctx.rectangle(k * 150, 0, 60, fy)
            rgba(ctx, col2)
            ctx.fill()


def floor(ctx, col, fy=860):
    ctx.rectangle(0, fy, W, H - fy)
    rgba(ctx, col)
    ctx.fill()
    for k in range(1, 5):
        line(ctx, 0, fy + k * 52, W, fy + k * 52, mix(col, INK, 0.25), 3)
    line(ctx, 0, fy, W, fy, INK, 7)


def window(ctx, t, x, y, w, h, sky="night", curtains=0.0, rain=False, light=0.0):
    """A window in the back wall. sky: night | dawn | day | grey. curtains 0 = open, 1 = closed."""
    rrect(ctx, x - 14, y - 14, w + 28, h + 28, 10)
    fillstroke(ctx, WOOD, 7)
    ctx.save()
    ctx.rectangle(x, y, w, h)
    ctx.clip()
    top, bot = {"night": (NIGHT, DUSK), "dawn": (hexc("F7A65A"), hexc("FFE3A8")), "day": (hexc("8FD3FF"), hexc("E8F7FF")),
                "grey": (hexc("8E9AAE"), hexc("C9D1DC"))}[sky]
    grad(ctx, top, bot, y, y + h)
    if sky == "night":
        stars(ctx, t, 18, 4, y + h)
    if sky in ("night", "dawn", "grey"):
        skyline(ctx, t, y + h + 10, seed=6, col=mix(top, INK, 0.45), lit=0.5 if sky == "night" else 0.1)
    if rain:
        rnd = random.Random(3)
        for k in range(40):
            rx = x + rnd.random() * w
            ry = y + ((rnd.random() * h + t * 900) % h)
            line(ctx, rx, ry, rx - 8, ry + 30, WHITE, 2, a=0.5)
    ctx.restore()
    line(ctx, x + w / 2, y, x + w / 2, y + h, WOOD, 8)
    line(ctx, x, y + h / 2, x + w, y + h / 2, WOOD, 8)
    if curtains > 0:
        cw = w / 2 * curtains + 20
        for side in (0, 1):
            cx = x - 30 if side == 0 else x + w + 30 - cw
            rrect(ctx, cx, y - 30, cw, h + 70, 8)
            fillstroke(ctx, hexc("7A3B5E"), 6)
            for j in range(1, 4):
                line(ctx, cx + cw * j / 4, y - 20, cx + cw * j / 4, y + h + 30, INK, 2, a=0.3)
    if light > 0:          # a thin strip of real daylight under the closed curtains
        ctx.rectangle(x - 10, y + h + 30, w + 20, 8)
        rgba(ctx, hexc("FFE9A8"), light)
        ctx.fill()


def sofa(ctx, x, y, w=620, col=hexc("4E5A9E")):
    """Sofa facing us; y = seat height line. People sit with seat_y = y."""
    rrect(ctx, x - w / 2, y - 230, w, 250, 40)
    fillstroke(ctx, mix(col, INK, 0.15), 8)
    rrect(ctx, x - w / 2 - 50, y - 120, 90, 200, 30)
    fillstroke(ctx, col, 8)
    rrect(ctx, x + w / 2 - 40, y - 120, 90, 200, 30)
    fillstroke(ctx, col, 8)
    rrect(ctx, x - w / 2 + 30, y - 20, w - 60, 100, 24)
    fillstroke(ctx, mix(col, WHITE, 0.12), 8)
    for side in (-1, 1):
        rrect(ctx, x + side * (w / 2 - 20) - 14, y + 80, 28, 50, 6)
        fillstroke(ctx, WOOD2, 5)


def hug(ctx, ka, kb, xa, xb, y, s, t=0.0, mood_a="grin", mood_b="grin"):
    """a (left) and b (right) side by side: a's right arm goes behind b's back (hidden); b's left arm rests on
    a's shoulders, passing BEHIND her neck and head, the hand on her far shoulder. Nobody has a third arm."""
    person(ctx, ka, xa, y, s, mood=mood_a, look=(0.5, 0.0), t=t, arms=(True, False))
    person(ctx, kb, xb, y, s, mood=mood_b, look=(-0.5, 0.0), t=t, arms=(False, True))
    Pa, Pb = P.CAST[ka], P.CAST[kb]
    head_r = 135
    top_a = -Pa["h"] + head_r + 150                     # her shoulder line (local units)
    top_b = -Pb["h"] + head_r + 150
    head_a = -Pa["h"] + head_r
    ctx.save()
    ctx.translate(xa, y)
    ctx.scale(s, s)
    dx = (xb - xa) / s
    ctx.push_group()
    col = hx(Pb.get("coat") or Pb["shirt"])
    P.arm(ctx, dx - 128, top_b + 12, -88, top_a + 4, col, 46, -1, SKIN[kb], hand=False,
          elbow=(118, top_a - 16))
    # erase what lies behind her head, neck and collar: the arm passes behind them
    ctx.set_operator(cairo.OPERATOR_CLEAR)
    ctx.new_path(); ctx.arc(0, head_a, head_r * 1.04, 0, TAU); ctx.fill()
    ctx.new_path(); ctx.rectangle(-104, head_a + head_r * 0.7, 208, top_a - head_a - head_r * 0.7 + 60); ctx.fill()
    ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.pop_group_to_source()
    ctx.paint()
    ctx.restore()
    # the hand rests on her far shoulder, fingers curling over it (drawn unclipped, in front)
    ctx.save()
    ctx.translate(xa, y)
    ctx.scale(s, s)
    P.hand_shape(ctx, -92, top_a + 6, -0.55, 0.83, 46, SKIN[kb], 1)
    ctx.restore()


def seated(ctx, key, x, seat_y, s, **kw):
    """A person sitting on a seat whose cushion top is at seat_y (people08 sit poses)."""
    Hh = P.CAST[key]["h"]
    sh = 0.30 if Hh > 900 else 0.36
    feet = seat_y + Hh * sh * s
    pose = kw.pop("pose", "sit")
    if not pose.startswith("sit"):
        pose = "sit_" + pose
    person(ctx, key, x, feet, s, pose=pose, seat_y=-Hh * sh, **kw)


def tv_glow(ctx, t, x, y, r=520, a=0.28, col=GLOW):
    flick = 0.85 + 0.15 * math.sin(t * 7.3) * math.sin(t * 2.1)
    glowc(ctx, x, y, r, col, a * flick)


def pizza_box(ctx, x, y, s=1.0, open_=True):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -110, -24, 220, 34, 4)
    fillstroke(ctx, hexc("E9D3A8"), 5)
    if open_:
        ellipse(ctx, 0, -28, 90, 16, hexc("E9A13B"), INK, 5)
        for k in range(4):
            circle(ctx, -50 + k * 32, -30, 8, hexc("C8432F"))
    ctx.restore()


def can(ctx, x, y, col=hexc("3DDC97"), down=False):
    ctx.save()
    ctx.translate(x, y)
    if down:
        ctx.rotate(1.57)
    rrect(ctx, -14, -46, 28, 46, 6)
    fillstroke(ctx, col, 4)
    ctx.restore()


def poster(ctx, x, y, w, h, col, kind=0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(0.03 * (1 if kind % 2 else -1))
    rrect(ctx, -w / 2, -h / 2, w, h, 6)
    fillstroke(ctx, col, 6)
    if kind == 0:        # a car under a sunset
        circle(ctx, 0, -h * 0.1, w * 0.22, hexc("FFE03A"))
        rrect(ctx, -w * 0.32, h * 0.12, w * 0.64, h * 0.14, 10)
        fillstroke(ctx, hexc("FF5FA8"), 4)
    elif kind == 1:      # palm trees
        for px in (-w * 0.2, w * 0.2):
            line(ctx, px, h * 0.35, px + 8, -h * 0.05, INK, 6)
            for a in range(5):
                an = -2.6 + a * 0.5
                line(ctx, px + 8, -h * 0.05, px + 8 + 50 * math.cos(an), -h * 0.05 + 40 * math.sin(an), hexc("2A9D8F"), 8)
    else:                # a star
        ctx.new_path()
        for j in range(10):
            r = w * (0.3 if j % 2 == 0 else 0.13)
            an = -math.pi / 2 + j * math.pi / 5
            (ctx.move_to if j == 0 else ctx.line_to)(r * math.cos(an), r * math.sin(an))
        ctx.close_path()
        fillstroke(ctx, hexc("FFE03A"), 4)
    ctx.restore()


def game_room(ctx, t, era="2026", sky="night", curtains=0.9, light=0.0, fy=860, mess=1, posters=True):
    """Dan's room, seen from the TV: back wall, window, posters, the sofa comes from the caller."""
    pal = {"2026": (hexc("5B4B8A"), hexc("67579A"), hexc("A97C52")),
           "2032": (hexc("4F6F8A"), hexc("5A7C98"), hexc("9E7650")),
           "2042": (hexc("5A5A78"), hexc("646484"), hexc("8E6E4E")),
           "mom": (hexc("7A8A5E"), hexc("85966A"), hexc("9A7A56")),       # his old room at his mom's house
           "2062": (hexc("6A6E78"), hexc("737782"), hexc("847058")),
           "2082": (hexc("55575F"), hexc("5D6068"), hexc("74644F"))}[era]
    wall(ctx, pal[0], pal[1], fy)
    floor(ctx, pal[2], fy)
    window(ctx, t, 1380, 170, 360, 300, sky=sky, curtains=curtains, light=light)
    if posters == "door":                  # the doorway sits at x=420: one poster, clear of the door frame
        poster(ctx, 760, 300, 200, 270, hexc("2E2A5C"), 0)
    elif posters:
        poster(ctx, 330, 300, 220, 300, hexc("2E2A5C"), 0)
        poster(ctx, 620, 250, 180, 240, hexc("1B5E5A"), 1)
    if mess >= 1:
        pizza_box(ctx, 1250, fy + 120, 1.0)
        can(ctx, 1450, fy + 150, hexc("3DDC97"))
        can(ctx, 1510, fy + 140, hexc("FF5A5F"), down=True)
    if mess >= 2:
        pizza_box(ctx, 400, fy + 150, 0.9, open_=False)
        pizza_box(ctx, 420, fy + 118, 0.9, open_=False)
        can(ctx, 600, fy + 160, hexc("FFB23F"), down=True)
        can(ctx, 1700, fy + 160, hexc("3A86FF"))


def doorway(ctx, x, y_floor, w=300, h=720, col=hexc("C9B48A"), lit=True):
    """A door frame in the back wall, the hall light behind it."""
    rrect(ctx, x - w / 2 - 22, y_floor - h - 22, w + 44, h + 22, 8)
    fillstroke(ctx, col, 7)
    ctx.rectangle(x - w / 2, y_floor - h, w, h)
    rgba(ctx, hexc("FFE6B0") if lit else hexc("3A3350"))
    ctx.fill()
    line(ctx, x - w / 2, y_floor - h, x - w / 2, y_floor, INK, 6)
    line(ctx, x + w / 2, y_floor - h, x + w / 2, y_floor, INK, 6)


def dan_on_sofa(ctx, t, key="dan24", x=960, sy=700, s=0.62, mood="flat", look=(0, 0.1), sofa_col=None, talk=False,
                pose="pad", w=620, glow=True):
    sofa(ctx, x, sy, w, sofa_col or hexc("4E5A9E"))
    if glow:
        tv_glow(ctx, t, x, sy - 200, 560, 0.22)
    seated(ctx, key, x, sy, s, pose=pose, mood=mood, look=look, t=t, talk=talk)


# ------------------------------------------------------------------------------------------- the game (POV)
def game_city(ctx, t, x, y, w, h, kind="sunrise"):
    """A generic open-world city on the TV: sunrise skyline, palms, a road (never real game art)."""
    ctx.save()
    ctx.rectangle(x, y, w, h)
    ctx.clip()
    if kind in ("sunrise", "drive"):
        grad(ctx, hexc("FF6B8B"), hexc("FFC36B"), y, y + h)
        circle(ctx, x + w * 0.5, y + h * 0.62 - 30 * clamp(t / 4), w * 0.12, hexc("FFE89A"))
    elif kind == "night":
        grad(ctx, hexc("2A1E5C"), hexc("D9467A"), y, y + h)
    elif kind == "chase":
        grad(ctx, hexc("1B1440"), hexc("5B2A86"), y, y + h)
    else:
        grad(ctx, hexc("3A6EA5"), hexc("A6D8FF"), y, y + h)
    rnd = random.Random(8)
    bx = x - (t * 40 if kind in ("drive", "chase") else 0) % 120
    while bx < x + w:
        bw = 60 + rnd.random() * 70
        bh = h * (0.18 + rnd.random() * 0.35)
        ctx.rectangle(bx, y + h * 0.75 - bh, bw, bh)
        rgba(ctx, hexc("2B1E4A") if kind != "day" else hexc("4A5A7A"))
        ctx.fill()
        for wy in range(int(bh // 26)):
            for wx in range(int(bw // 22)):
                if rnd.random() < 0.35:
                    ctx.rectangle(bx + 6 + wx * 22, y + h * 0.75 - bh + 8 + wy * 26, 9, 12)
                    rgba(ctx, hexc("FFE08A"), 0.9)
                    ctx.fill()
        bx += bw + 8
    for k in range(3):                                         # palms
        px = x + w * (0.15 + 0.35 * k)
        line(ctx, px, y + h * 0.78, px + 10, y + h * 0.5, INK, 7)
        for a in range(6):
            an = -2.9 + a * 0.55
            line(ctx, px + 10, y + h * 0.5, px + 10 + 70 * math.cos(an), y + h * 0.5 + 45 * math.sin(an), hexc("1F2F3A"), 10)
    ctx.rectangle(x, y + h * 0.75, w, h * 0.25)                 # road
    rgba(ctx, hexc("2A2A38"))
    ctx.fill()
    for k in range(8):
        lx = x + ((k * 220 - t * (600 if kind in ("drive", "chase") else 0)) % (w + 220)) - 110
        ctx.rectangle(lx, y + h * 0.86, 110, 12)
        rgba(ctx, hexc("FFE03A"))
        ctx.fill()
    if kind in ("drive", "chase"):                              # a car from behind
        cx = x + w * 0.5 + 30 * math.sin(t * 1.7)
        cy = y + h * 0.84
        rrect(ctx, cx - 130, cy - 70, 260, 80, 22)
        fillstroke(ctx, hexc("FF3B6B") if kind == "drive" else hexc("2EC4FF"), 6)
        rrect(ctx, cx - 90, cy - 120, 180, 60, 18)
        fillstroke(ctx, hexc("1B1B2A"), 6)
        for side in (-1, 1):
            rrect(ctx, cx + side * 90 - 22, cy - 50, 44, 18, 6)
            rgba(ctx, hexc("FF3030"))
            ctx.fill()
    if kind == "chase":
        for side in (-1, 1):
            a = 0.5 + 0.5 * math.sin(t * 12 + side)
            glowc(ctx, x + w * (0.5 + 0.35 * side), y + h * 0.2, 160, hexc("FF2E4D") if side < 0 else hexc("2E7BFF"), 0.5 * a)
    ctx.restore()


def hud(ctx, x, y, w, h, msg=None, sub=None):
    """Generic game HUD: minimap, a mission line (our own words, no logos)."""
    circle(ctx, x + 90, y + h - 90, 60, hexc("1B2A3A"), INK, 5)
    circle(ctx, x + 90, y + h - 90, 9, hexc("FFE03A"))
    if msg:
        rrect(ctx, x + w - 520, y + 30, 490, 70, 14)
        fillstroke(ctx, hexc("10131C"), 5, 0.85)
        text(ctx, msg, x + w - 500, y + 80, WHITE, face="Bebas Neue", size=48, bold=False)
    if sub:
        text(ctx, sub, x + w / 2, y + h - 40, WHITE, align="center", face="Bebas Neue", size=44, bold=False)


def tv(ctx, t, x, y, w, h, kind="sunrise", msg=None, sub=None, black=False, reflection=None):
    """A TV in the room or filling the frame; the picture is never empty."""
    rrect(ctx, x - 22, y - 22, w + 44, h + 44, 18)
    fillstroke(ctx, hexc("15161F"), 8)
    if black:
        ctx.rectangle(x, y, w, h)
        rgba(ctx, hexc("0C0D12"))
        ctx.fill()
        if reflection:
            ctx.save()
            ctx.rectangle(x, y, w, h)
            ctx.clip()
            reflection()
            ctx.restore()
            ctx.rectangle(x, y, w, h)
            rgba(ctx, hexc("0C0D12"), 0.55)
            ctx.fill()
        return
    game_city(ctx, t, x, y, w, h, kind)
    hud(ctx, x, y, w, h, msg, sub)


def pov(ctx, t, kind="sunrise", msg=None, sub=None, key="dan24", press=0):
    """From Dan's eyes: the TV filling the frame, his thumbs on the pad at the bottom."""
    ctx.rectangle(0, 0, W, H)
    rgba(ctx, hexc("14121E"))
    ctx.fill()
    tv(ctx, t, 120, 70, W - 240, 760, kind, msg, sub)
    sleeve = hx(P.CAST[key]["shirt"])
    P.pov_pad(ctx, 960, 1010, 1.15, skin=SKIN[key], sleeve=sleeve, t=t, press=press)


# ------------------------------------------------------------------------------------------- outside
def street(ctx, t, sky="day", fy=860, rain=False, houses=True):
    top, bot = {"day": (hexc("8FD3FF"), hexc("E8F7FF")), "grey": (hexc("7E8798"), hexc("B9C0CC")),
                "dusk": (hexc("F48C6B"), hexc("FFD49A")), "night": (NIGHT, DUSK)}[sky]
    grad(ctx, top, bot, 0, fy)
    if sky == "night":
        stars(ctx, t, 40, 7, 500)
    if houses:
        rnd = random.Random(11)
        x = -40
        while x < W:
            hw = 240 + rnd.random() * 120
            hh = 300 + rnd.random() * 160
            col = [hexc("E9C46A"), hexc("F4A261"), hexc("8AB17D"), hexc("C9ADA7"), hexc("9DB4C0")][int(rnd.random() * 5)]
            rrect(ctx, x, fy - hh, hw, hh, 6)
            fillstroke(ctx, mix(col, hexc("7E8798"), 0.35) if sky == "grey" else col, 6)
            ctx.new_path()
            ctx.move_to(x - 16, fy - hh)
            ctx.line_to(x + hw / 2, fy - hh - 90)
            ctx.line_to(x + hw + 16, fy - hh)
            ctx.close_path()
            fillstroke(ctx, hexc("8C4A3A"), 6)
            for j in range(2):
                rrect(ctx, x + 30 + j * (hw - 120), fy - hh + 60, 60, 70, 6)
                fillstroke(ctx, hexc("FFE9A8") if sky in ("night", "grey") else hexc("CFEFFF"), 5)
            x += hw + 30
    ctx.rectangle(0, fy, W, H - fy)
    rgba(ctx, hexc("8C8C98"))
    ctx.fill()
    line(ctx, 0, fy, W, fy, INK, 7)
    ctx.rectangle(0, fy + 120, W, H - fy - 120)
    rgba(ctx, hexc("4A4A58"))
    ctx.fill()
    if rain:
        rnd = random.Random(5)
        for k in range(160):
            rx = rnd.random() * (W + 200)
            ry = (rnd.random() * H + t * 1400) % H
            line(ctx, rx, ry, rx - 14, ry + 44, WHITE, 2.5, a=0.55)


def umbrella_less_rain_drops(ctx, t, x, y, n=8):
    rnd = random.Random(int(x))
    for k in range(n):
        ox = (rnd.random() - 0.5) * 260
        oy = ((rnd.random() * 200 + t * 300) % 200) - 100
        circle(ctx, x + ox, y + oy, 4, WHITE, a=0.6)


def date_card(ctx, t, s, x=None, y=None, at=0.1):
    """Typewriter date, top-right, in screen space (outside any camera move)."""
    n = int(clamp((t - at) / 0.6) * len(s))
    if n <= 0:
        return
    from kit02 import SCREEN_SCALE
    ctx.save()
    ctx.identity_matrix()
    ctx.scale(SCREEN_SCALE[0], SCREEN_SCALE[0])
    wd = 40 + 38 * len(s)
    x0 = W - 80 - wd if x is None else x
    y0 = 60 if y is None else y
    ctx.new_path()
    rrect(ctx, x0, y0, wd, 92, 16)
    fillstroke(ctx, PAPER, 6)
    text(ctx, s[:n], x0 + 24, y0 + 64, INK, face="Space Mono", size=54, bold=True)
    ctx.restore()


def caption(ctx, s, y=990, size=58, col=WHITE):
    """A short caption on a dark band at the bottom (screen space)."""
    from kit02 import SCREEN_SCALE
    from engine import text_width
    ctx.save()
    ctx.identity_matrix()
    ctx.scale(SCREEN_SCALE[0], SCREEN_SCALE[0])
    wd = text_width(ctx, s, face="Bebas Neue", size=size, bold=False) + 70
    ctx.new_path()
    rrect(ctx, W / 2 - wd / 2, y - size - 6, wd, size + 40, 18)
    fillstroke(ctx, INK, 6, 0.92)
    text(ctx, s, W / 2, y + 4, col, align="center", face="Bebas Neue", size=size, bold=False)
    ctx.restore()


def phone_screen(ctx, t, x, y, w, h, msgs, title=None, typing=None, hand_key=None):
    """A big phone held in a hand (the hand comes from the bottom edge), chat bubbles on it."""
    if hand_key:
        sk = SKIN[hand_key]
        rrect(ctx, x + w * 0.25, y + h + 60, w * 0.5, 400, 60)              # sleeve from the bottom edge
        fillstroke(ctx, hx(P.CAST[hand_key]["shirt"]), 7)
        ellipse(ctx, x + w / 2, y + h + 40, w * 0.36, 110, sk, INK, 7)       # palm behind the phone
    rrect(ctx, x - 20, y - 20, w + 40, h + 40, 50)
    fillstroke(ctx, INK, 8)
    rrect(ctx, x, y, w, h, 34)
    fillstroke(ctx, hexc("F4F6FB"), 0)
    if title:
        ctx.rectangle(x, y, w, 110)
        rgba(ctx, hexc("DDE3F0"))
        ctx.fill()
        text(ctx, title, x + w / 2, y + 74, INK, align="center", face="Fredoka", size=40, bold=True)
    yy = y + (140 if title else 40)
    for i, (who, s, at) in enumerate(msgs):
        if t < at:
            break
        k = pop(t, at, 0.3)
        mine = who == "me"
        from engine import text_width
        lines = wrap_words(ctx, s, w - 170, 36)
        bh = 30 + 44 * len(lines)
        bw = min(w - 80, max(text_width(ctx, l, face="Fredoka", size=36, bold=False) for l in lines) + 50)
        bx = x + w - 30 - bw if mine else x + 30
        ctx.save()
        ctx.translate(bx + bw / 2, yy + bh / 2)
        ctx.scale(k, k)
        rrect(ctx, -bw / 2, -bh / 2, bw, bh, 24)
        fillstroke(ctx, hexc("4C8DFF") if mine else WHITE, 5)
        for j, l in enumerate(lines):
            text(ctx, l, -bw / 2 + 25, -bh / 2 + 50 + j * 44, WHITE if mine else INK, face="Fredoka", size=36, bold=False)
        ctx.restore()
        yy += bh + 26
    if hand_key:                                                            # fingers + thumb over the edges
        sk = SKIN[hand_key]
        for k in range(3):
            rrect(ctx, x - 44, y + h * 0.55 + k * 70, 60, 58, 26)
            fillstroke(ctx, sk, 6)
        rrect(ctx, x + w - 14, y + h * 0.62, 58, 120, 28)
        fillstroke(ctx, sk, 6)
    if typing is not None:
        s, at, kind = typing
        n = int(clamp((t - at) / 1.2) * len(s))
        if kind == "delete" and t > at + 1.6:
            n = max(0, len(s) - int((t - at - 1.6) / 0.6 * len(s)))
        rrect(ctx, x + 20, y + h - 110, w - 40, 80, 30)
        fillstroke(ctx, WHITE, 5)
        text(ctx, s[:n] + ("|" if int(t * 3) % 2 else ""), x + 50, y + h - 56, INK, face="Fredoka", size=36, bold=False)


def wrap_words(ctx, s, maxw, size):
    from engine import text_width
    out, cur = [], ""
    for wd in s.split():
        nxt = (cur + " " + wd).strip()
        if text_width(ctx, nxt, face="Fredoka", size=size, bold=False) > maxw and cur:
            out.append(cur)
            cur = wd
        else:
            cur = nxt
    if cur:
        out.append(cur)
    return out


# =========================================================================================== 0. LAUNCH NIGHT
@shot("a0", 0)
def a0_0(ctx, t, d):
    game_room(ctx, t, "2026", sky="night", curtains=0.9)
    dan_on_sofa(ctx, t, "dan24", mood="grin", look=(0, 0.1))
    date_card(ctx, t, "NOV 2026")


@shot("a0", 1)
def a0_1(ctx, t, d):
    pov(ctx, t, "night", msg="LAUNCH NIGHT", sub="PRESS START")
    big(ctx, t, "GTA 6", 960, 470, 230, hexc("FFE03A"), at=0.2)


@shot("a1", 0)
def a1_0(ctx, t, d):
    # low and close, in front of the sofa: the pizza on the floor, the cans, the closed curtains
    ctx.save()
    ctx.translate(-760, -560)
    ctx.scale(1.8, 1.8)
    game_room(ctx, t, "2026", sky="night", curtains=1.0, mess=2, posters=False)
    sofa(ctx, 960, 760, 760)
    ctx.restore()
    pizza_box(ctx, 900, 980, 2.6)
    can(ctx, 1320, 1010, hexc("3DDC97"))
    can(ctx, 1460, 1030, hexc("FF5A5F"), down=True)
    can(ctx, 560, 1020, hexc("FFB23F"))
    tv_glow(ctx, t, 960, 700, 900, 0.18)


@shot("a1", 1)
def a1_1(ctx, t, d):
    # the side table by the sofa: his phone lies face up, a crossed-out bell on the screen
    game_room(ctx, t, "2026", sky="night", curtains=1.0, mess=0, posters=False)
    sofa(ctx, 820, 760, 900)
    rrect(ctx, 1330, 640, 340, 34, 8)                 # side table top
    fillstroke(ctx, WOOD, 7)
    for xx in (1360, 1610):
        rrect(ctx, xx, 674, 26, 230, 6)
        fillstroke(ctx, WOOD2, 5)
    ctx.save()                                         # the phone lying on it, seen a little from above
    ctx.translate(1500, 590)
    rrect(ctx, -110, -46, 220, 96, 18)
    fillstroke(ctx, hexc("2B2F3A"), 6)
    rrect(ctx, -96, -36, 192, 76, 10)
    rgba(ctx, hexc("1E2A44"))
    ctx.fill()
    ctx.new_path()
    ctx.move_to(-20, 8); ctx.curve_to(-20, -26, 20, -26, 20, 8); ctx.line_to(26, 16); ctx.line_to(-26, 16)
    ctx.close_path()
    fillstroke(ctx, WHITE, 3)
    line(ctx, -30, -28, 30, 26, hexc("FF4D5E"), 6)
    ctx.restore()
    caption(ctx, "SILENT")
    tv_glow(ctx, t, 820, 500, 700, 0.18)


@shot("a1b", 0)
def a1b_0(ctx, t, d):
    # the new pad's box, open on the floor; the headset round his neck
    game_room(ctx, t, "2026", sky="night", curtains=0.9, mess=1)
    dan_on_sofa(ctx, t, "dan24", x=1060, mood="grin", look=(-0.3, 0.1))
    rrect(ctx, 360, 900, 360, 130, 10)
    fillstroke(ctx, hexc("2E2A44"), 7)
    ctx.save()
    ctx.translate(540, 900)
    ctx.rotate(-0.5)
    rrect(ctx, -180, -130, 360, 130, 10)
    fillstroke(ctx, hexc("4C3F7A"), 7)
    ctx.restore()
    text(ctx, "NEW", 540, 990, WHITE, align="center", face="Bebas Neue", size=70, bold=False)



@shot("a1b", 1)
def a1b_1(ctx, t, d):
    grad(ctx, hexc("FFD166"), hexc("FF8FA3"))
    confetti(ctx, t, 40, 3)
    person(ctx, "dan24", 960, 1040, 0.78, pose="pad", mood="grin", look=(0, 0.2), glow=GLOW, t=t)


@shot("a2", 0)
def a2_0(ctx, t, d):
    game_room(ctx, t, "2026", sky="night", curtains=0.9, posters="door")
    doorway(ctx, 420, 860, 300, 700)
    person(ctx, "maya24", 420, 860, 0.6, mood="flat", look=(0.5, 0.1), t=t)
    dan_on_sofa(ctx, t, "dan24", x=1180, mood="grin", look=(0, 0.1))


@shot("a3", 0)
def a3_0(ctx, t, d):
    # Maya in the doorway, closer, keys in her hand
    wall(ctx, hexc("5B4B8A"), hexc("67579A"), 1080)
    doorway(ctx, 960, 1080, 560, 1000)
    person(ctx, "maya24", 960, 1100, 0.86, mood="smile", look=(0, 0.1), t=t, talk=True)


@shot("a4", 0)
def a4_0(ctx, t, d):
    game_room(ctx, t, "2026", sky="night", curtains=0.9)
    dan_on_sofa(ctx, t, "dan24", s=0.72, sy=760, mood="smile", look=(0, 0.15), talk=True)


@shot("a5", 0)
def a5_0(ctx, t, d):
    game_room(ctx, t, "2026", sky="night", curtains=0.9)
    k = clamp((t - 1.0) / 1.4)
    doorway(ctx, 420, 860, 300, 700, lit=True)
    if k < 1:
        person(ctx, "maya24", 420, 860, 0.6, mood="sad", look=(0.5, 0.2), t=t)
    # the door swings shut from the left and stays shut
    ctx.new_path()
    ctx.rectangle(420 - 150, 160, 300 * ease_in_out(k), 700)
    rgba(ctx, hexc("8C6A4A"))
    ctx.fill()
    dan_on_sofa(ctx, t, "dan24", x=1180, mood="grin", look=(0, 0.1))


@shot("a6", 0)
def a6_0(ctx, t, d):
    game_room(ctx, t, "2026", sky="night", curtains=0.9, posters="door")
    doorway(ctx, 420, 860, 300, 700, lit=False)
    ctx.rectangle(270, 160, 300, 700)
    rgba(ctx, hexc("8C6A4A"))
    ctx.fill()
    dan_on_sofa(ctx, t, "dan24", x=1180, mood="flat", look=(0, 0.05))


@shot("a6", 1)
def a6_1(ctx, t, d):
    pov(ctx, t, "sunrise", msg="NEW DAY")


@shot("a6b", 0)
def a6b_0(ctx, t, d):
    pov(ctx, t, "drive", msg="GETAWAY", press=int(t * 3) % 2)


@shot("a6b", 1)
def a6b_1(ctx, t, d):
    game_room(ctx, t, "2026", sky="night", curtains=0.9, mess=1)
    dan_on_sofa(ctx, t, "dan24", mood="flat", look=(0, 0.1))
    caption(ctx, "OUT HERE: JUST DAN")


@shot("a7", 0)
def a7_0(ctx, t, d):
    # the whole life in one row: 24 → 50 → 80, the same pad
    grad(ctx, hexc("2A1E5C"), hexc("D9467A"))
    for i, (key, x) in enumerate((("dan24", 380), ("dan50", 960), ("dan80", 1540))):
        if t > 0.3 + 0.5 * i:
            person(ctx, key, x, 1060, 0.66, pose="pad", mood=("grin", "flat", "sad")[i], look=(0, 0.1), glow=GLOW, t=t)
    big(ctx, t, "56 YEARS", 960, 170, 140, hexc("FFE03A"), at=1.8)


@shot("a7", 1)
def a7_1(ctx, t, d):
    # one more mission: the menu on the TV, the cursor on CONTINUE
    pov(ctx, t, "night", msg="ONE MORE MISSION")
    rrect(ctx, 700, 330, 520, 120, 20)
    fillstroke(ctx, hexc("10131C"), 6, 0.9)
    text(ctx, "CONTINUE", 960, 410, hexc("FFE03A"), align="center", face="Bebas Neue", size=80, bold=False)


# ------------------------------------------------------------------------------------------- shared props
def bed(ctx, x, y, w=760, col=hexc("6C7BD6"), sleeper=None, sleeper_x=None, mood="sleep", t=0.0, talk=False, made=False):
    """Bed seen from the foot end; y = mattress top. sleeper = cast key: the head rests on the pillow and the
    duvet is pulled up to the chin, with the body as a bump under it (nobody floats above the bed)."""
    rrect(ctx, x - w / 2, y - 300, w, 240, 20)                       # headboard
    fillstroke(ctx, WOOD2, 7)
    rrect(ctx, x - w / 2 + 20, y - 60, w - 40, 170, 20)              # sheet
    fillstroke(ctx, WHITE, 6)
    px = sleeper_x if sleeper_x is not None else x - w * 0.22
    ellipse(ctx, px, y - 70, 150, 60, WHITE, INK, 6)                 # pillow
    if sleeper:
        hs = 0.42 if P.CAST[sleeper]["age"] >= 12 else 0.5
        ctx.save()
        ctx.translate(px, y - 92)
        ctx.scale(hs, hs)
        P.head(ctx, P.CAST[sleeper], mood=mood, look=(0, 0.3), t=t, talk=talk)
        ctx.restore()
    # duvet: up to the chin on the sleeper's side, a soft bump over the body
    top = y - 30
    ctx.new_path()
    ctx.move_to(x - w / 2, top + 10)
    if sleeper:
        ctx.curve_to(px - 120, top - 10, px - 60, top - 30, px, top - 26)
        ctx.curve_to(px + 120, top - 30, px + 200, top - 50, px + 330, top - 20)
    ctx.curve_to(x + w / 2 - 60, top, x + w / 2, top, x + w / 2, top + 10)
    ctx.line_to(x + w / 2, y + 170)
    ctx.line_to(x - w / 2, y + 170)
    ctx.close_path()
    fillstroke(ctx, col, 7)
    line(ctx, x - w / 2 + 30, y + 60, x + w / 2 - 30, y + 60, mix(col, INK, 0.25), 4)


def kitchen(ctx, t, fy=860, era="2028", window_sky="day", rain=False):
    wall(ctx, hexc("F2E3C6") if era < "2045" else hexc("E6D3B0"), None, fy, stripes=False)
    for k in range(0, 12):                       # tiles behind the counter
        for j in range(3):
            rrect(ctx, 80 + k * 70, 420 + j * 60, 64, 54, 6)
            fillstroke(ctx, hexc("DDEBEA"), 3)
    rrect(ctx, 60, 600, 900, 260, 10)                # counter
    fillstroke(ctx, hexc("C9A27A"), 7)
    rrect(ctx, 40, 580, 940, 40, 8)
    fillstroke(ctx, hexc("EDE6DA"), 6)
    rrect(ctx, 1000, 260, 220, 600, 16)              # fridge
    fillstroke(ctx, hexc("EEF2F6"), 7)
    line(ctx, 1000, 480, 1220, 480, INK, 5)
    window(ctx, t, 1360, 200, 340, 280, sky=window_sky, rain=rain)
    floor(ctx, hexc("B89A72"), fy)


def kitchen_table(ctx, x, y, w=560, cloth=0):
    for side in (-1, 1):
        rrect(ctx, x + side * (w / 2 - 40) - 12, y + 30, 24, 160 + cloth, 6)
        fillstroke(ctx, WOOD2, 5)
    if cloth:                                       # a tablecloth hanging down in front of the legs
        rrect(ctx, x - w / 2 + 6, y + 10, w - 12, cloth, 10)
        fillstroke(ctx, hexc("E9DCC6"), 6)
    rrect(ctx, x - w / 2, y, w, 30, 8)
    fillstroke(ctx, WOOD, 7)


def chair_front(ctx, x, seat_y, col=WOOD2):
    rrect(ctx, x - 110, seat_y - 260, 220, 250, 16)
    fillstroke(ctx, col, 7)
    rrect(ctx, x - 130, seat_y - 14, 260, 34, 8)
    fillstroke(ctx, mix(col, WHITE, 0.15), 6)
    for side in (-1, 1):
        rrect(ctx, x + side * 110 - 10, seat_y + 20, 20, 170, 5)
        fillstroke(ctx, col, 5)


def photo(ctx, x, y, w, h, rot, draw, frame=WHITE, a=1.0):
    """A printed photo / polaroid: draw(ctx, w, h) paints the picture in local coords (0,0)-(w,h)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    rrect(ctx, -w / 2 - 20, -h / 2 - 20, w + 40, h + 80, 8)
    fillstroke(ctx, frame, 6, a)
    ctx.save()
    ctx.translate(-w / 2, -h / 2)
    ctx.rectangle(0, 0, w, h)
    ctx.clip()
    draw(ctx, w, h)
    ctx.restore()
    ctx.rectangle(-w / 2, -h / 2, w, h)
    outline(ctx, 4)
    ctx.restore()


def mini_people(keys, mood="smile"):
    """A drawer for photo(): the given cast standing side by side, scaled to the photo."""
    def draw(ctx, w, h):
        grad(ctx, hexc("BFE6FF"), hexc("FFF1D6"), 0, h)
        n = len(keys)
        s = h / 1350
        for i, k in enumerate(keys):
            P.person(ctx, k, w * (i + 1) / (n + 1), h * 1.08, s, mood=mood, look=(0, 0.1))
    return draw


def stairs(ctx, x0=0, y0=860, steps=8, sw=170, sh=70, col=hexc("C49A6C")):
    """A staircase going up to the right, seen from the front-left."""
    for k in range(steps):
        rrect(ctx, x0 + k * sw * 0.55, y0 - (k + 1) * sh, W, sh, 4)
        fillstroke(ctx, col if k % 2 == 0 else mix(col, WHITE, 0.1), 5)


def ball_at(ctx, x, y, r=46):
    circle(ctx, x, y, r, hexc("FF5A5F"), INK, 6)
    ctx.new_path()
    ctx.arc(x, y, r, -0.4, 0.9)
    outline(ctx, 4, 1.0, WHITE)


def bike_front(ctx, x, y, s=1.0):
    """A small bike seen from the front, wheel on the ground at y."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -16, -200, 32, 200, 14)
    fillstroke(ctx, hexc("2B2F3A"), 6)
    rrect(ctx, -26, -330, 52, 150, 12)
    fillstroke(ctx, hexc("3A86FF"), 6)
    line(ctx, -150, -330, 150, -330, INK, 14)
    for side in (-1, 1):
        rrect(ctx, side * 150 - 26, -346, 52, 32, 12)
        fillstroke(ctx, hexc("FF5A5F"), 5)
    ctx.restore()


def bike_side(ctx, hand_x, hand_y, ground_y, r=78):
    """A child's bike seen from the side, its handlebar grip in a hand at (hand_x, hand_y)."""
    fx, rx = hand_x + 20, hand_x + 300          # front and rear wheel centres
    wy = ground_y - r
    for x in (fx, rx):
        circle(ctx, x, wy, r, hexc("2B2F3A"), INK, 6)
        circle(ctx, x, wy, r - 14, hexc("D9DEE6"), INK, 3)
        circle(ctx, x, wy, 8, INK)
    seat = (rx - 40, wy - 140)
    crank = ((fx + rx) / 2 + 20, wy)
    head = (fx + 30, wy - 130)
    for a, b in ((head, crank), (crank, (rx, wy)), (seat, crank), (seat, (rx, wy)), (head, seat), (head, (fx, wy))):
        line(ctx, a[0], a[1], b[0], b[1], hexc("3A86FF"), 12)
    rrect(ctx, seat[0] - 40, seat[1] - 16, 80, 20, 8)
    fillstroke(ctx, INK, 3)
    line(ctx, head[0], head[1], hand_x, hand_y, INK, 9)


def baby_face(ctx, x, y, r, t=0.0, mood="happy", bow=False):
    """A baby's face, front on: big round head, tiny nose and mouth, a curl of hair."""
    skin = hexc("F3C9A5")
    circle(ctx, x - r * 0.95, y + r * 0.05, r * 0.2, skin, INK, max(3, r * 0.04))     # ears
    circle(ctx, x + r * 0.95, y + r * 0.05, r * 0.2, skin, INK, max(3, r * 0.04))
    circle(ctx, x, y, r, skin, INK, max(4, r * 0.05))
    ctx.new_path()                                                          # one curl of hair
    ctx.arc(x, y - r * 0.92, r * 0.16, math.pi * 0.9, math.pi * 2.3)
    outline(ctx, max(3, r * 0.04), col=hexc("7A4A2A"))
    if bow:                                                                 # a little pink bow
        for sx in (-1, 1):
            ctx.new_path()
            ctx.move_to(x + r * 0.35, y - r * 0.78)
            ctx.line_to(x + r * 0.35 + sx * r * 0.22, y - r * 0.92)
            ctx.line_to(x + r * 0.35 + sx * r * 0.22, y - r * 0.64)
            ctx.close_path()
            fillstroke(ctx, hexc("FF7AA2"), max(3, r * 0.03))
        circle(ctx, x + r * 0.35, y - r * 0.78, r * 0.06, hexc("FF7AA2"), INK, max(2, r * 0.03))
    for sx in (-1, 1):
        circle(ctx, x + sx * r * 0.55, y + r * 0.35, r * 0.16, hexc("F7A8A0"))        # cheeks
        ex, ey = x + sx * r * 0.36, y - r * 0.02
        if mood == "sleep":
            ctx.new_path()
            ctx.arc(ex, ey - r * 0.04, r * 0.13, 0.2, math.pi - 0.2)
            outline(ctx, max(3, r * 0.05))
        elif mood == "cry":
            line(ctx, ex - r * 0.14, ey + r * 0.02, ex + r * 0.14, ey - r * 0.04 * sx * -1, INK, max(3, r * 0.05))
        else:
            circle(ctx, ex, ey, r * 0.12, INK)
            circle(ctx, ex - r * 0.04, ey - r * 0.04, r * 0.04, WHITE)
    circle(ctx, x, y + r * 0.2, r * 0.06, hexc("E5A988"))                   # nose
    if mood == "cry":
        o = 0.7 + 0.3 * abs(math.sin(t * 9))
        ellipse(ctx, x, y + r * 0.52, r * 0.2, r * 0.17 * o, hexc("8A2E3A"), INK, max(3, r * 0.04))
    elif mood == "sleep":
        circle(ctx, x, y + r * 0.48, r * 0.05, hexc("C46A6A"))
    else:
        ctx.new_path()
        ctx.arc(x, y + r * 0.38, r * 0.16, 0.3, math.pi - 0.3)
        outline(ctx, max(3, r * 0.05))


def gravestone(ctx, x, y, w=220, h=280):
    ctx.new_path()
    ctx.move_to(x - w / 2, y)
    ctx.line_to(x - w / 2, y - h + w / 2)
    ctx.arc(x, y - h + w / 2, w / 2, math.pi, TAU)
    ctx.line_to(x + w / 2, y)
    ctx.close_path()
    fillstroke(ctx, hexc("A8ADB8"), 7)


def car_back(ctx, x, y, s=1.0, col=hexc("4D7CFE"), hand=0.0, packed=True):
    """A car seen from behind: rear window, lights; optional boxes inside and a hand in the back window."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -330, -260, 660, 220, 50)
    fillstroke(ctx, col, 8)
    rrect(ctx, -250, -420, 500, 190, 50)
    fillstroke(ctx, col, 8)
    rrect(ctx, -210, -390, 420, 140, 26)
    fillstroke(ctx, hexc("9FC9E8"), 6)
    if packed:
        for k, (bx, bw) in enumerate(((-180, 120), (-50, 140), (100, 110))):
            rrect(ctx, bx, -320, bw, 80, 6)
            fillstroke(ctx, hexc("D9B98A"), 4)
    if hand > 0:
        hy = -300 - 60 * hand
        rrect(ctx, 120, hy, 46, 70, 20)
        fillstroke(ctx, SKIN["leo18"], 5)
    for side in (-1, 1):
        rrect(ctx, side * 250 - 50, -190, 100, 40, 10)
        fillstroke(ctx, hexc("FF3B3B"), 5)
        rrect(ctx, side * 240 - 50, -50, 100, 60, 16)
        fillstroke(ctx, INK, 4)
    rrect(ctx, -80, -150, 160, 50, 8)
    fillstroke(ctx, WHITE, 5)
    ctx.restore()


def house_front(ctx, x, y, w=760, h=560, col=hexc("E9C46A"), window_lit=None, dan_at_window=None, t=0.0):
    """A house from the street; window_lit = (row, col) lit with Dan in it (drawn small, head+shoulders)."""
    rrect(ctx, x - w / 2, y - h, w, h, 8)
    fillstroke(ctx, col, 8)
    ctx.new_path()
    ctx.move_to(x - w / 2 - 30, y - h)
    ctx.line_to(x, y - h - 220)
    ctx.line_to(x + w / 2 + 30, y - h)
    ctx.close_path()
    fillstroke(ctx, hexc("8C4A3A"), 8)
    rrect(ctx, x - 70, y - 220, 140, 220, 8)
    fillstroke(ctx, hexc("7A4A3A"), 6)
    for i, (wx, wy) in enumerate(((x - w / 2 + 70, y - h + 70), (x + w / 2 - 250, y - h + 70))):
        rrect(ctx, wx, wy, 180, 160, 6)
        fillstroke(ctx, hexc("FFE9A8") if i == window_lit else hexc("CFEFFF"), 6)
        if i == window_lit and dan_at_window:
            ctx.save()
            ctx.rectangle(wx, wy, 180, 160)
            ctx.clip()
            dan_at_window(ctx, wx + 90, wy + 160)
            ctx.restore()
            line(ctx, wx + 90, wy, wx + 90, wy + 160, WOOD, 5)


def screen_frame(ctx, kind, t, x, y, w, h):
    """Small TV/monitor in a room — never empty."""
    tv(ctx, t, x, y, w, h, kind)


# =========================================================================================== 1. THE FIRST YEAR
@shot("b0", 0)
def b0_0(ctx, t, d):
    game_room(ctx, t, "2026", sky="night", curtains=1.0, mess=2)
    dan_on_sofa(ctx, t, "dan24", mood="flat", look=(0, 0.1))
    date_card(ctx, t, "DEC 2026")
    chap(t, d, 1, "THE FIRST YEAR")


@shot("b1", 0)
def b1_0(ctx, t, d):
    # "he has the flu": Dan on the phone to work, pad in his lap
    game_room(ctx, t, "2026", sky="day", curtains=1.0, mess=2)
    sofa(ctx, 960, 720, 620)
    seated(ctx, "dan24", 960, 720, 0.62, pose="call", mood="sad", look=(0.3, 0.1), t=t, talk=True)
    rrect(ctx, 1220, 230, 380, 140, 40)
    fillstroke(ctx, WHITE, 6)
    ctx.new_path()
    ctx.move_to(1260, 360); ctx.line_to(1200, 440); ctx.line_to(1320, 368)
    fillstroke(ctx, WHITE, 6)
    rrect(ctx, 1225, 335, 120, 30, 0)
    rgba(ctx, WHITE)
    ctx.fill()
    text(ctx, "*COUGH*", 1410, 325, INK, align="center", face="Bebas Neue", size=80, bold=False)


@shot("b1", 1)
def b1_1(ctx, t, d):
    # his friends: the group chat he answers with one word
    grad(ctx, hexc("2E2A5C"), hexc("5B4B8A"))
    phone_screen(ctx, t, 660, 90, 600, 860, [("them", "Drinks tonight?", 0.1), ("them", "Dan??", 0.6),
                                            ("me", "busy", 1.1)], title="THE BOYS", hand_key="dan24")


@shot("b1", 2)
def b1_2(ctx, t, d):
    game_room(ctx, t, "2026", sky="night", curtains=1.0, mess=2)
    dan_on_sofa(ctx, t, "dan24", s=0.72, sy=760, mood="smile", look=(0, 0.1))
    caption(ctx, "IT'S ONLY THE BEGINNING")


@shot("b1b", 0)
def b1b_0(ctx, t, d):
    # five in the morning: the first light under the curtains
    game_room(ctx, t, "2026", sky="dawn", curtains=1.0, light=0.9, mess=2)
    dan_on_sofa(ctx, t, "dan24", mood="sad", look=(0.6, -0.3))
    date_card(ctx, t, "5:04 AM")


@shot("b1b", 1)
def b1b_1(ctx, t, d):
    game_room(ctx, t, "2026", sky="dawn", curtains=1.0, light=0.9, mess=2)
    dan_on_sofa(ctx, t, "dan24", s=0.78, sy=800, mood="flat", look=(0, 0.1))


@shot("b2", 0)
def b2_0(ctx, t, d):
    # Sam, on a sunny street, voice message to Dan
    street(ctx, t, "day")
    person(ctx, "sam24", 960, 1040, 0.78, pose="call", mood="grin", look=(0, 0.1), t=t, talk=True)
    for k in range(4):                                  # balloons tied to the fence behind him: his birthday
        bx = 1400 + k * 90
        line(ctx, bx, 860, bx + 10 * math.sin(t + k), 520 - k * 20, INK, 3)
        ellipse(ctx, bx + 10 * math.sin(t + k), 470 - k * 20, 50, 62, [hexc("FF5A5F"), hexc("FFD166"), hexc("3A86FF"), hexc("6BCB77")][k], INK, 5)


@shot("b3", 0)
def b3_0(ctx, t, d):
    game_room(ctx, t, "2026", sky="night", curtains=1.0, mess=2)
    dan_on_sofa(ctx, t, "dan24", s=0.74, sy=780, mood="grin", look=(0, 0.1), talk=True)


@shot("b4", 0)
def b4_0(ctx, t, d):
    pov(ctx, t, "chase", msg="NEW HEIST", press=int(t * 4) % 2)
    date_card(ctx, t, "SATURDAY", x=170, y=110)


@shot("b4", 1)
def b4_1(ctx, t, d):
    # Sam's party: friends, a cake, the chair where Dan should be
    wall(ctx, hexc("FFD6A5"), hexc("FFE3BF"), 860)
    floor(ctx, hexc("C49A6C"), 860)
    confetti(ctx, t, 30, 9)
    for i, (k, x) in enumerate((("maya24", 420), ("sam24", 800))):
        person(ctx, k, x, 1000, 0.6, mood="smile", look=(0.3, 0.1), t=t)
    chair_front(ctx, 1300, 760, hexc("8AB17D"))
    rrect(ctx, 1220, 560, 160, 60, 8)                   # the card taped to the chair back
    fillstroke(ctx, WHITE, 5)
    text(ctx, "DAN", 1300, 606, INK, align="center", face="Bebas Neue", size=50, bold=False)
    kitchen_table(ctx, 1640, 800, 360)
    rrect(ctx, 1560, 720, 160, 80, 12)                  # the cake on the table
    fillstroke(ctx, hexc("FFB3C1"), 6)
    for k in range(3):
        line(ctx, 1600 + k * 40, 720, 1600 + k * 40, 680, hexc("3A86FF"), 7)
        circle(ctx, 1600 + k * 40, 668 + 3 * math.sin(t * 9 + k), 9, hexc("FFE03A"))


@shot("b5", 0)
def b5_0(ctx, t, d):
    # spring outside: the tree turning green, his window shut
    street(ctx, t, "day", houses=False)
    house_front(ctx, 760, 860, 760, 560, hexc("C9ADA7"))
    ctx.rectangle(450, 360, 180, 160)
    rgba(ctx, hexc("7A3B5E"))
    ctx.fill()
    g = clamp(t / 3)
    line(ctx, 1450, 860, 1450, 480, WOOD2, 30)
    for k in range(9):
        circle(ctx, 1450 + 120 * math.cos(k * 0.7), 440 + 80 * math.sin(k * 0.9), 90,
               mix(hexc("9AA0A6"), hexc("6BCB77"), g), INK, 5)
    date_card(ctx, t, "SPRING 2027")


@shot("b5", 1)
def b5_1(ctx, t, d):
    game_room(ctx, t, "2026", sky="day", curtains=1.0, mess=2, light=0.6)
    dan_on_sofa(ctx, t, "dan24", mood="flat", look=(0, 0.1))


@shot("b5b", 0)
def b5b_0(ctx, t, d):
    pov(ctx, t, "day", msg="ALWAYS SUMMER")


@shot("b6", 0)
def b6_0(ctx, t, d):
    # Maya sits on the sofa next to him, something small and white in her hands
    game_room(ctx, t, "2026", sky="night", curtains=1.0, mess=1)
    sofa(ctx, 960, 720, 900)
    seated(ctx, "maya24", 760, 720, 0.6, pose="test", mood="worried", look=(0.6, 0.1), t=t)
    seated(ctx, "dan24", 1160, 720, 0.6, pose="pad", mood="flat", look=(0, 0.1), t=t)


@shot("b6", 1)
def b6_1(ctx, t, d):
    # closer on Maya: the test held in both hands at her chest
    game_room(ctx, t, "2026", sky="night", curtains=1.0, mess=0, posters=False)
    person(ctx, "maya24", 960, 1640, 1.25, pose="test", mood="worried", look=(0, 0.2), t=t)


@shot("b7", 0)
def b7_0(ctx, t, d):
    game_room(ctx, t, "2026", sky="night", curtains=1.0, mess=1)
    sofa(ctx, 960, 740, 1000)
    seated(ctx, "maya24", 720, 740, 0.66, pose="stand", mood="worried", look=(0.7, 0.1), t=t, talk=True)
    seated(ctx, "dan24", 1200, 740, 0.66, pose="pad", mood="flat", look=(0, 0.1), t=t)


@shot("b8", 0)
def b8_0(ctx, t, d):
    pov(ctx, t, "night", msg="PAUSED")
    rrect(ctx, 600, 280, 720, 260, 30)
    fillstroke(ctx, hexc("10131C"), 6, 0.9)
    text(ctx, "PAUSED", 960, 440, WHITE, align="center", face="Bebas Neue", size=150, bold=False)


@shot("b8", 1)
def b8_1(ctx, t, d):
    # the test, big: two lines
    grad(ctx, hexc("FFD6E0"), hexc("FFF1D6"))
    ctx.save()
    ctx.translate(960, 540)
    ctx.rotate(-0.08)
    rrect(ctx, -520, -110, 1040, 220, 90)
    fillstroke(ctx, WHITE, 9)
    rrect(ctx, 0, -60, 300, 120, 30)
    fillstroke(ctx, hexc("EEF2F8"), 6)
    for k in range(2):
        if t > 0.6 + 0.6 * k:
            rrect(ctx, 90 + k * 90, -50, 22, 100, 8)
            rgba(ctx, hexc("E2365B"))
            ctx.fill()
    ctx.restore()


@shot("b9", 0)
def b9_0(ctx, t, d):
    # the pad on the floor, Dan on his feet laughing
    game_room(ctx, t, "2026", sky="night", curtains=1.0, mess=1)
    sofa(ctx, 960, 700, 900)
    person(ctx, "dan24", 1100, 980, 0.62, mood="grin", look=(-0.5, 0.1), t=t)
    person(ctx, "maya24", 800, 980, 0.62, mood="oh", look=(0.5, 0.1), t=t)
    P.pad(ctx, 1260, 1000, 0.5, rot=0.4)


@shot("b9", 1)
def b9_1(ctx, t, d):
    # the hug
    grad(ctx, hexc("FF9AA2"), hexc("FFDAC1"))
    heart(ctx, 960, 200, 1.6, hexc("FF4D6D"))
    hug(ctx, "maya24", "dan24", 870, 1060, 1080, 0.74, t=t)


@shot("b10", 0)
def b10_0(ctx, t, d):
    grad(ctx, hexc("FFD166"), hexc("FF8FA3"))
    confetti(ctx, t, 50, 4)
    person(ctx, "dan24", 960, 1150, 0.86, mood="grin", look=(0, 0.1), t=t, talk=True)


@shot("b10", 1)
def b10_1(ctx, t, d):
    game_room(ctx, t, "2026", sky="night", curtains=1.0, mess=1)
    person(ctx, "dan24", 960, 1000, 0.66, mood="grin", look=(0.3, 0), t=t, talk=True)
    big(ctx, t, "BEST DAD EVER", 960, 220, 120, hexc("FFE03A"), at=0.3)


@shot("b11", 0)
def b11_0(ctx, t, d):
    # he means it: his face, close, the screen light gone off it
    grad(ctx, hexc("3B2F6A"), hexc("1E1A3A"))
    person(ctx, "dan24", 960, 1700, 1.25, mood="smile", look=(0, 0.1), t=t, allow_cut=False)


@shot("b12", 0)
def b12_0(ctx, t, d):
    # night: Maya asleep, his side of the bed empty
    wall(ctx, hexc("2A2652"), hexc("302B5C"), 860)
    floor(ctx, hexc("5A4A3A"), 860)
    window(ctx, t, 1460, 160, 300, 260, sky="night", curtains=0.4)
    bed(ctx, 820, 720, 1000, hexc("6C7BD6"), sleeper="maya24", sleeper_x=620)
    ellipse(ctx, 1020, 650, 150, 60, WHITE, INK, 6)      # his pillow, untouched
    for k in range(3):
        text(ctx, "z", 700 + k * 40, 480 - k * 40 - 10 * math.sin(t * 2 + k), WHITE, face="Fredoka", size=50 + k * 10)


@shot("b12", 1)
def b12_1(ctx, t, d):
    # the glow from the next room: Dan back on the sofa, alone
    game_room(ctx, t, "2026", sky="night", curtains=1.0, mess=2)
    dan_on_sofa(ctx, t, "dan24", mood="flat", look=(0, 0.1))
    caption(ctx, "JUST TO FINISH THE MISSION")


# =========================================================================================== 2. THE BABY
@shot("c0", 0)
def c0_0(ctx, t, d):
    # hospital room at 4 a.m.: Maya holds Leo, Dan beside her
    wall(ctx, hexc("CFE8E6"), hexc("D9EEEC"), 860)
    floor(ctx, hexc("BFC9CC"), 860)
    window(ctx, t, 1400, 180, 300, 260, sky="night")
    date_card(ctx, t, "JAN 2028 · 4 AM")
    person(ctx, "maya24", 820, 1000, 0.62, pose="hold_baby", mood="smile", look=(0.4, 0.2), t=t)
    person(ctx, "dan24", 1160, 1000, 0.62, mood="grin", look=(-0.6, 0.2), t=t)
    chap(t, d, 2, "THE BABY", MINT)


@shot("c0", 1)
def c0_1(ctx, t, d):
    # Leo, close: a lot of hair, a very loud voice
    grad(ctx, hexc("BFE6FF"), hexc("FFF1D6"))
    ellipse(ctx, 960, 790, 380, 250, hexc("BFE6FF"), INK, 8)     # the swaddle
    baby_face(ctx, 960, 560, 190, t, mood="cry")
    for k in range(3):
        ctx.new_path()
        ctx.arc(960, 560, 260 + k * 50 + 20 * math.sin(t * 6), -0.5, 0.5)
        outline(ctx, 6, 0.6, WHITE)


@shot("c1", 0)
def c1_0(ctx, t, d):
    # the drawer: the pad put away for a whole week
    wall(ctx, hexc("F2E3C6"), None, 1080, stripes=False)
    rrect(ctx, 360, 300, 1200, 700, 20)
    fillstroke(ctx, WOOD, 8)
    rrect(ctx, 420, 420, 1080, 260, 14)
    fillstroke(ctx, hexc("8E6640"), 7)
    k = ease_in_out(clamp((t - 0.6) / 1.4))
    P.pad(ctx, 960, 540 - 40 * (1 - k), 1.2)
    rrect(ctx, 420, 420 + 0, 1080, 260 * k, 14)
    fillstroke(ctx, WOOD, 7)
    circle(ctx, 960, 420 + 130 * k, 22, hexc("D9B98A"), INK, 5)


@shot("c1b", 0)
def c1b_0(ctx, t, d):
    # night: Dan on the sofa, Leo asleep on his chest
    wall(ctx, hexc("2A2652"), hexc("302B5C"), 860)
    floor(ctx, hexc("5A4A3A"), 860)
    window(ctx, t, 1400, 160, 320, 280, sky="night", curtains=0.3)
    moon(ctx, t, 1500, 240, 40)
    sofa(ctx, 960, 720, 620)
    seated(ctx, "dan24", 960, 720, 0.64, pose="hold_baby", mood="smile", look=(0.4, 0.3), t=t, talk=True)


@shot("c1b", 1)
def c1b_1(ctx, t, d):
    # the promises: the park, the beach
    grad(ctx, hexc("8FD3FF"), hexc("E8F7FF"))
    ctx.rectangle(0, 760, W, 320)
    rgba(ctx, hexc("7BC67E"))
    ctx.fill()
    line(ctx, 0, 760, W, 760, INK, 6)
    for x in (300, 1600):
        line(ctx, x, 760, x, 520, WOOD2, 26)
        circle(ctx, x, 470, 120, hexc("4CAF50"), INK, 6)
    person(ctx, "dan24", 820, 980, 0.6, mood="grin", look=(0.5, 0.1), t=t)
    person(ctx, "leo5", 1060, 980, 0.6, pose="ball", mood="grin", look=(-0.5, 0.1), t=t)
    caption(ctx, "THE PARK")


@shot("c1b", 2)
def c1b_2(ctx, t, d):
    # the lake his own dad used to take him to: two rods, a jetty
    grad(ctx, hexc("FFB88C"), hexc("FFE3BF"), 0, 620)
    ctx.rectangle(0, 620, W, 460)
    rgba(ctx, hexc("4A90B8"))
    ctx.fill()
    for k in range(6):
        line(ctx, 200 + k * 300 + 30 * math.sin(t + k), 700 + k * 50, 380 + k * 300 + 30 * math.sin(t + k), 700 + k * 50, WHITE, 4, a=0.5)
    rrect(ctx, 520, 760, 880, 60, 8)
    fillstroke(ctx, WOOD, 7)
    for k in range(4):
        rrect(ctx, 560 + k * 250, 820, 30, 260, 6)
        fillstroke(ctx, WOOD2, 5)
    for x, a in ((800, -0.5), (1120, -0.35)):
        line(ctx, x, 760, x + 380 * math.cos(a - 0.6), 760 + 380 * math.sin(a - 0.6), INK, 6)
    caption(ctx, "THE LAKE")


@shot("c2", 0)
def c2_0(ctx, t, d):
    # Leo asleep in his cot; the drawer is open again
    wall(ctx, hexc("2A2652"), hexc("302B5C"), 860)
    floor(ctx, hexc("5A4A3A"), 860)
    rrect(ctx, 460, 560, 520, 300, 10)
    fillstroke(ctx, hexc("F4F1FF"), 7)
    baby_face(ctx, 650, 690, 56, t, mood="sleep")                   # head on the little pillow
    rrect(ctx, 480, 700, 480, 120, 18)                              # the blanket up to his chin
    fillstroke(ctx, hexc("9FD3F7"), 6)
    for k in range(9):
        line(ctx, 480 + k * 60, 560, 480 + k * 60, 860, WOOD2, 8)
    tv_glow(ctx, t, 1500, 500, 500, 0.35)
    rrect(ctx, 1300, 600, 400, 260, 10)                 # the chest of drawers
    fillstroke(ctx, WOOD, 7)
    rrect(ctx, 1290, 620, 420, 110, 8)                  # the top drawer pulled open
    fillstroke(ctx, hexc("8E6640"), 6)
    ctx.save()
    ctx.rectangle(1290, 560, 420, 100)
    ctx.clip()
    P.pad(ctx, 1500, 650, 0.6)                          # the pad sits inside it, only its top shows
    ctx.restore()
    rrect(ctx, 1290, 650, 420, 80, 8)
    fillstroke(ctx, hexc("8E6640"), 6)


@shot("c2", 1)
def c2_1(ctx, t, d):
    game_room(ctx, t, "2026", sky="night", curtains=1.0, mess=1)
    dan_on_sofa(ctx, t, "dan24", mood="flat", look=(0, 0.1))
    date_card(ctx, t, "3:12 AM")


@shot("c3", 0)
def c3_0(ctx, t, d):
    kitchen(ctx, t)
    k = ease_out(clamp((t - 0.3) / 0.8))
    rrect(ctx, 1000, 260, 220 * (1 - 0.8 * k), 600, 16)       # the fridge door swings open
    fillstroke(ctx, hexc("EEF2F6"), 7)
    if k > 0.5:
        rrect(ctx, 1060, 300, 140, 520, 6)
        fillstroke(ctx, hexc("F8FBFF"), 4)
        for j in range(3):
            line(ctx, 1060, 420 + j * 130, 1200, 420 + j * 130, INK, 4)
    person(ctx, "maya24", 700, 1000, 0.62, pose="carrier", mood="flat", look=(0.6, 0), t=t, carry="awake")
    date_card(ctx, t, "MARCH 2028")


@shot("c3", 1)
def c3_1(ctx, t, d):
    game_room(ctx, t, "2026", sky="day", curtains=1.0, mess=1, posters="door")
    doorway(ctx, 420, 860, 300, 700)
    person(ctx, "maya24", 420, 860, 0.6, pose="carrier", mood="smile", look=(0.5, 0.1), t=t, talk=True)
    dan_on_sofa(ctx, t, "dan24", x=1180, mood="flat", look=(0, 0.1))


@shot("c4", 0)
def c4_0(ctx, t, d):
    game_room(ctx, t, "2026", sky="day", curtains=1.0, mess=1)
    dan_on_sofa(ctx, t, "dan24", s=0.74, sy=780, mood="flat", look=(0, 0.1), talk=True)


@shot("c5", 0)
def c5_0(ctx, t, d):
    # the shop door: Maya comes out alone with Leo and the bags
    street(ctx, t, "grey", houses=False)
    rrect(ctx, 200, 120, 1520, 740, 10)
    fillstroke(ctx, hexc("D96C4A"), 8)
    rrect(ctx, 260, 150, 1400, 100, 10)
    fillstroke(ctx, WHITE, 6)
    text(ctx, "GROCERIES", 960, 230, INK, align="center", face="Bebas Neue", size=90, bold=False)
    rrect(ctx, 820, 320, 280, 540, 8)
    fillstroke(ctx, hexc("BDE0FE"), 6)
    for x in (360, 1360):
        rrect(ctx, x, 360, 220, 260, 8)
        fillstroke(ctx, hexc("BDE0FE"), 6)
        for j in range(3):
            circle(ctx, x + 50 + j * 60, 560, 24, [hexc("FFB23F"), hexc("E63946"), hexc("6BCB77")][j], INK, 4)
    person(ctx, "maya24", 960, 1000, 0.62, pose="carrier_bags", mood="flat", look=(0, 0.1), t=t, carry="asleep")


@shot("c5", 1)
def c5_1(ctx, t, d):
    street(ctx, t, "grey", rain=True)
    walker(ctx, "maya24", t, d, 300, 1400, 1010, 0.62, pose="carrier_bags", mood="sad", look=(0.2, 0.1), carry="asleep")


@shot("c5", 2)
def c5_2(ctx, t, d):
    # closer: the rain, the carrier, the bags pulling her arms down
    grad(ctx, hexc("6E7890"), hexc("A9B2C2"))
    rnd = random.Random(2)
    for k in range(120):
        rx = rnd.random() * (W + 200)
        ry = (rnd.random() * H + t * 1400) % H
        line(ctx, rx, ry, rx - 14, ry + 44, WHITE, 2.5, a=0.5)
    person(ctx, "maya24", 960, 1500, 1.05, pose="carrier_bags", mood="sad", look=(0, 0.2), t=t, carry="asleep")


@shot("c6", 0)
def c6_0(ctx, t, d):
    # she stops at the corner, puts the bags down for a moment
    street(ctx, t, "grey", rain=True)
    line(ctx, 1500, 860, 1500, 380, hexc("4A4A58"), 16)
    rrect(ctx, 1400, 330, 200, 80, 10)
    fillstroke(ctx, hexc("2A9D8F"), 6)
    person(ctx, "maya24", 1200, 1000, 0.62, pose="carrier", mood="sad", look=(0, 0.2), t=t, carry="asleep")
    P.bag(ctx, 1030, 850, 0.62)
    P.bag(ctx, 1370, 850, 0.62)


@shot("c6", 1)
def c6_1(ctx, t, d):
    # under the bus-stop roof she sits for a minute, Leo asleep against her, the bags at her feet
    street(ctx, t, "grey", rain=True, houses=True)
    rrect(ctx, 520, 300, 880, 40, 8)                    # shelter roof
    fillstroke(ctx, hexc("4A4A58"), 7)
    for xx in (540, 1360):
        rrect(ctx, xx, 340, 24, 560, 6)
        fillstroke(ctx, hexc("4A4A58"), 5)
    rrect(ctx, 600, 600, 720, 34, 8)                    # bench backrest, behind her
    fillstroke(ctx, WOOD, 6)
    for xx in (640, 1260):
        rrect(ctx, xx, 600, 20, 300, 4)                 # bench legs
        fillstroke(ctx, hexc("4A4A58"), 4)
    rrect(ctx, 600, 760, 720, 36, 8)                    # bench seat
    fillstroke(ctx, WOOD, 6)
    seated(ctx, "maya24", 960, 760, 0.62, pose="carrier", mood="sad", look=(0, 0.3), t=t, carry="asleep")
    P.bag(ctx, 760, 830, 0.62)
    P.bag(ctx, 1170, 830, 0.62)


@shot("c7", 0)
def c7_0(ctx, t, d):
    game_room(ctx, t, "2026", sky="grey", curtains=1.0, mess=2, posters="door")
    doorway(ctx, 420, 860, 300, 700)
    person(ctx, "maya24", 420, 860, 0.6, pose="carrier_bags", mood="sad", look=(0.5, 0.1), t=t, carry="asleep")
    dan_on_sofa(ctx, t, "dan24", x=1180, mood="flat", look=(0, 0.1))


@shot("c7", 1)
def c7_1(ctx, t, d):
    # by the front door: the bags on the floor, one tipped over, an apple rolling away
    wall(ctx, hexc("5B4B8A"), hexc("67579A"), 760)
    floor(ctx, hexc("A97C52"), 760)
    rrect(ctx, 200, 60, 420, 700, 8)
    fillstroke(ctx, hexc("8C6A4A"), 8)
    P.bag(ctx, 760, 700, 1.4)
    ctx.save()
    ctx.translate(1080, 860)
    ctx.rotate(1.2)
    P.bag(ctx, 0, -160, 1.4)
    ctx.restore()
    x = 1300 + 340 * ease_out(clamp(t / 2))
    circle(ctx, x, 950, 40, hexc("E63946"), INK, 6)


@shot("c8", 0)
def c8_0(ctx, t, d):
    # living room, summer: Leo holding on to the sofa
    wall(ctx, hexc("F6D7A7"), hexc("F9E0B8"), 860)
    floor(ctx, hexc("C49A6C"), 860)
    window(ctx, t, 1380, 170, 360, 300, sky="day")
    sofa(ctx, 860, 760, 700, hexc("E07A5F"))
    person(ctx, "leo1", 620, 1000, 0.75, pose="hand_up_small", mood="grin", look=(0.3, 0.1), t=t)
    date_card(ctx, t, "SUMMER 2029")


@shot("c8", 1)
def c8_1(ctx, t, d):
    # one step, then two: Leo lets go of the sofa
    wall(ctx, hexc("F6D7A7"), hexc("F9E0B8"), 860)
    floor(ctx, hexc("C49A6C"), 860)
    sofa(ctx, 500, 760, 600, hexc("E07A5F"))
    walker(ctx, "leo1", t, d, 800, 1100, 1000, 0.75, mood="oh", look=(0.4, 0.1))
    person(ctx, "maya24", 1500, 1000, 0.62, mood="grin", look=(-0.6, 0.2), t=t)


@shot("c9", 0)
def c9_0(ctx, t, d):
    wall(ctx, hexc("F6D7A7"), hexc("F9E0B8"), 860)
    floor(ctx, hexc("C49A6C"), 860)
    person(ctx, "maya24", 960, 1150, 0.9, mood="grin", look=(0.6, 0), t=t, talk=True)


@shot("c10", 0)
def c10_0(ctx, t, d):
    pov(ctx, t, "chase", msg="CHASE", press=int(t * 5) % 2)
    rrect(ctx, 1240, 110, 560, 90, 16)
    fillstroke(ctx, hexc("FF2E4D"), 5)
    text(ctx, "WANTED", 1420, 175, WHITE, align="center", face="Bebas Neue", size=60, bold=False)
    for k in range(3):
        star(ctx, 1560 + k * 60, 155, 24, hexc("FFE03A"))


@shot("c11", 0)
def c11_0(ctx, t, d):
    # Dan looks up, too late
    game_room(ctx, t, "2026", sky="day", curtains=0.9, mess=1)
    dan_on_sofa(ctx, t, "dan24", s=0.72, sy=780, mood="oh", look=(-0.8, 0.1))


@shot("c11", 1)
def c11_1(ctx, t, d):
    # Leo sitting on the carpet, clapping, the steps already over
    wall(ctx, hexc("F6D7A7"), hexc("F9E0B8"), 760)
    floor(ctx, hexc("C49A6C"), 760)
    ellipse(ctx, 960, 900, 600, 120, hexc("E9A1A1"), INK, 6)
    seated(ctx, "leo1", 960, 900, 0.9, pose="clap", mood="grin", look=(0, 0.1), t=t)
    for side in (-1, 1):
        for k in range(3):
            line(ctx, 960 + side * (200 + k * 20), 520 - k * 30, 960 + side * (240 + k * 20), 500 - k * 40, INK, 5)


@shot("c12", 0)
def c12_0(ctx, t, d):
    wall(ctx, hexc("F6D7A7"), hexc("F9E0B8"), 860)
    floor(ctx, hexc("C49A6C"), 860)
    person(ctx, "dan24", 800, 1000, 0.62, pose="pad_one", mood="smile", look=(0.5, 0.2), t=t, talk=True)
    person(ctx, "leo1", 1180, 1000, 0.62, mood="grin", look=(-0.5, 0.0), t=t)


@shot("c13", 0)
def c13_0(ctx, t, d):
    grad(ctx, hexc("FFE3BF"), hexc("FFC7A8"))
    ellipse(ctx, 960, 1000, 330, 200, hexc("9FD3F7"), INK, 8)       # his little shoulders, in the babygrow
    baby_face(ctx, 960, 560, 230, t, mood="happy")


@shot("c14", 0)
def c14_0(ctx, t, d):
    wall(ctx, hexc("F6D7A7"), hexc("F9E0B8"), 860)
    floor(ctx, hexc("C49A6C"), 860)
    person(ctx, "maya24", 960, 1000, 0.62, pose="hold_baby", mood="sad", look=(-0.3, 0.2), t=t)
    person(ctx, "dan24", 1400, 1000, 0.62, pose="pad_one", mood="flat", look=(-0.5, 0.1), t=t)


@shot("c14", 1)
def c14_1(ctx, t, d):
    # the empty doorway after her
    game_room(ctx, t, "2026", sky="day", curtains=0.9, mess=1, posters="door")
    doorway(ctx, 420, 860, 300, 700)
    dan_on_sofa(ctx, t, "dan24", x=1180, mood="flat", look=(-0.6, 0.1))


# ------------------------------------------------------------------------------------------- more helpers
def test_stick(ctx, x, y, s=1.0, lines=0):
    """A pregnancy test held across the hands (drawn over the hands so it sits in them)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -150, -26, 300, 52, 26)
    fillstroke(ctx, WHITE, 6)
    rrect(ctx, 10, -16, 90, 32, 8)
    fillstroke(ctx, hexc("EEF2F8"), 4)
    for k in range(lines):
        rrect(ctx, 36 + k * 30, -12, 10, 24, 4)
        rgba(ctx, hexc("E2365B"))
        ctx.fill()
    ctx.restore()


def star(ctx, x, y, r, col):
    ctx.new_path()
    for j in range(10):
        rr = r if j % 2 == 0 else r * 0.45
        an = -math.pi / 2 + j * math.pi / 5
        (ctx.move_to if j == 0 else ctx.line_to)(x + rr * math.cos(an), y + rr * math.sin(an))
    ctx.close_path()
    fillstroke(ctx, col, 4)


def dim(ctx, a=0.35, col=None):
    ctx.rectangle(0, 0, W, H)
    rgba(ctx, col or hexc("0B0A18"), a)
    ctx.fill()


def school_gate(ctx, t):
    street(ctx, t, "day", houses=False)
    rrect(ctx, 200, 200, 1520, 660, 10)
    fillstroke(ctx, hexc("E9C46A"), 8)
    rrect(ctx, 600, 230, 720, 110, 14)
    fillstroke(ctx, WHITE, 6)
    text(ctx, "SCHOOL", 960, 315, INK, align="center", face="Bebas Neue", size=96, bold=False)
    for x in (300, 1450):
        for j in range(2):
            rrect(ctx, x + j * 0, 420 + j * 200, 170, 140, 6)
            fillstroke(ctx, hexc("CFEFFF"), 6)
    for k in range(26):                               # railings
        line(ctx, k * 76, 700, k * 76, 900, hexc("2B2F3A"), 9)
    line(ctx, 0, 700, W, 700, hexc("2B2F3A"), 12)


def stage(ctx, t, lights=True):
    wall(ctx, hexc("2A1E3A"), None, 1080, stripes=False)
    for side in (-1, 1):                              # red curtains
        x = 0 if side < 0 else W - 330
        rrect(ctx, x, -20, 330, 900, 10)
        fillstroke(ctx, hexc("B3263A"), 8)
        for j in range(1, 5):
            line(ctx, x + j * 66, 0, x + j * 66, 880, INK, 3, a=0.35)
    rrect(ctx, -20, -20, W + 40, 120, 0)
    fillstroke(ctx, hexc("B3263A"), 8)
    ctx.rectangle(0, 700, W, 380)
    rgba(ctx, hexc("8E5A34"))
    ctx.fill()
    line(ctx, 0, 700, W, 700, INK, 8)
    if lights:
        glowc(ctx, 960, 520, 520, hexc("FFF1C2"), 0.45)


def tree_costume(ctx, x, y, s=1.0, key="leo7"):
    """A cardboard tree crown worn round the face (the face stays visible in the middle). Draw it BEFORE
    the child, so the head sits in the hole."""
    hc = -P.CAST[key]["h"] + 135
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for k in range(11):
        a = -math.pi / 2 + (k - 5) * 0.52
        circle(ctx, 210 * math.cos(a), hc + 200 * math.sin(a) + 10, 95, hexc("4CAF50"), INK, 6)
    ctx.restore()


def tree_kid(ctx, x, y, s, t=0.0, mood="smile", talk=False):
    tree_costume(ctx, x, y, s)
    person(ctx, "leo7", x, y, s, mood=mood, look=(0, 0.1), t=t, talk=talk, P=dict(P.CAST["leo7"], shirt="8B5A2B"))


def seat_row(ctx, y, n=7, empty=3, names=None, people=None, t=0.0):
    """A row of theatre seats seen from the stage; seat `empty` stays empty with a name card."""
    for i in range(n):
        x = 160 + i * 270
        rrect(ctx, x - 110, y - 330, 220, 330, 30)
        fillstroke(ctx, hexc("B3263A"), 7)
        rrect(ctx, x - 120, y - 10, 240, 230, 30)
        fillstroke(ctx, hexc("9E2A3A"), 7)
        if people and i in people:
            seated(ctx, people[i], x, y, 0.5, mood="smile", look=(0, 0.1), t=t)
        if i == empty:
            rrect(ctx, x - 110, y - 330, 220, 330, 30)
            fillstroke(ctx, hexc("B3263A"), 7)
            rrect(ctx, x - 80, y - 200, 160, 60, 10)
            fillstroke(ctx, WHITE, 5)
            text(ctx, "DAD", x, y - 152, INK, align="center", face="Bebas Neue", size=52, bold=False)


def garage(ctx, t):
    wall(ctx, hexc("9AA0A6"), None, 860, stripes=False)
    for k in range(14):
        line(ctx, 0, k * 66, W, k * 66, hexc("8A9096"), 3)
    floor(ctx, hexc("7A7F86"), 860)
    rrect(ctx, 200, 300, 1520, 40, 6)            # shelf
    fillstroke(ctx, WOOD, 6)
    for k in range(5):
        rrect(ctx, 260 + k * 160, 200, 120, 100, 8)
        fillstroke(ctx, hexc("D9B98A"), 5)


def fishing_rods(ctx, x, y, bag_=True):
    for k in range(2):
        line(ctx, x + k * 40, y, x + 160 + k * 50, y - 520, hexc("3A2A1A"), 9)
    if bag_:
        ctx.new_path()
        ctx.move_to(x - 40, y)
        ctx.line_to(x + 60, y - 380)
        ctx.line_to(x + 200, y - 360)
        ctx.line_to(x + 110, y + 10)
        ctx.close_path()
        fillstroke(ctx, hexc("DDE6EE"), 5, 0.7)


def cemetery(ctx, t):
    grad(ctx, hexc("9AA5B5"), hexc("D2D8E0"), 0, 760)
    ctx.rectangle(0, 760, W, 320)
    rgba(ctx, hexc("7E9A6A"))
    ctx.fill()
    line(ctx, 0, 760, W, 760, INK, 6)
    for x, s in ((200, 0.6), (520, 0.5), (1500, 0.55), (1780, 0.5)):
        gravestone(ctx, x, 800, 220 * s, 300 * s)
    for x in (120, 1840):
        line(ctx, x, 760, x, 300, WOOD2, 24)
        circle(ctx, x, 260, 140, hexc("5E7E5A"), INK, 6)


def wedding_hall(ctx, t):
    wall(ctx, hexc("FFF1E6"), hexc("FDE7D9"), 860)
    floor(ctx, hexc("D8C3A5"), 860)
    for k in range(9):                                  # string lights
        x = 120 + k * 210
        y = 120 + 30 * math.sin(k * 0.9)
        circle(ctx, x, y, 14, hexc("FFE08A"), INK, 3)
    ctx.new_path()
    ctx.move_to(0, 110)
    for k in range(10):
        ctx.line_to(120 + k * 210, 120 + 30 * math.sin(k * 0.9))
    outline(ctx, 3)
    for xx in (800, 1120):                              # the sign hangs from the string of lights
        line(ctx, xx, 200, xx, 128 + 8 * math.sin(xx / 210), INK, 3)
    rrect(ctx, 760, 200, 400, 120, 16)
    fillstroke(ctx, WHITE, 6)
    heart(ctx, 960, 262, 0.8, hexc("FF7AA2"))


def night_road(ctx, t):
    grad(ctx, NIGHT, DUSK, 0, 620)
    stars(ctx, t, 50, 3, 500)
    skyline(ctx, t, 640, seed=9, col=hexc("2A2652"), lit=0.4)
    ctx.rectangle(0, 620, W, 460)
    rgba(ctx, hexc("2A2A38"))
    ctx.fill()
    for k in range(8):
        y = 640 + k * 60
        w = 30 + k * 20
        lx = 960 - w / 2
        rrect(ctx, lx, y + ((t * 300) % 60), w, 20 + k * 4, 4)
        rgba(ctx, hexc("FFE03A"))
        ctx.fill()


def drone(ctx, x, y, s=1.0, t=0.0, box=True):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -90, -20, 180, 40, 14)
    fillstroke(ctx, hexc("2B2F3A"), 6)
    for side in (-1, 1):
        line(ctx, side * 90, 0, side * 160, -30, INK, 8)
        ellipse(ctx, side * 160, -40, 70 * abs(math.cos(t * 30)), 10, hexc("9AA0A6"), INK, 3)
    if box:
        line(ctx, -30, 20, -30, 70, INK, 4)
        line(ctx, 30, 20, 30, 70, INK, 4)
        rrect(ctx, -70, 70, 140, 100, 8)
        fillstroke(ctx, hexc("D9B98A"), 6)
    ctx.restore()


def self_driving_car(ctx, x, y, s=1.0, col=hexc("7FD1C9")):
    """A rounded little pod-car seen from the side, no driver inside."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -200, -150, 400, 130, 60)
    fillstroke(ctx, col, 7)
    rrect(ctx, -120, -210, 240, 90, 40)
    fillstroke(ctx, hexc("CFEFFF"), 6)
    for side in (-1, 1):
        circle(ctx, side * 120, -20, 44, INK)
        circle(ctx, side * 120, -20, 18, hexc("9AA0A6"))
    ctx.restore()


def boxes(ctx, n=6, seed=3, y=860):
    rnd = random.Random(seed)
    for k in range(n):
        x = 120 + rnd.random() * 1700
        w = 140 + rnd.random() * 120
        h = 100 + rnd.random() * 100
        rrect(ctx, x, y + 40 - h, w, h, 6)
        fillstroke(ctx, hexc("C9A77A"), 6)
        line(ctx, x, y + 40 - h * 0.7, x + w, y + 40 - h * 0.7, hexc("A8865A"), 4)


def rooftop_game(ctx, t):
    """In the game: a neon rooftop at 3 a.m., a few player avatars with name tags."""
    grad(ctx, hexc("1B1440"), hexc("5B2A86"), 0, 700)
    stars(ctx, t, 50, 8, 520)
    skyline(ctx, t, 760, seed=12, col=hexc("2B1E4A"), lit=0.6)
    ctx.rectangle(0, 760, W, 320)
    rgba(ctx, hexc("2A2438"))
    ctx.fill()
    line(ctx, 0, 760, W, 760, hexc("FF5FA8"), 6)


def avatar(ctx, x, y, s, col, tag, t=0.0):
    """A blocky game avatar (not a real person): no face details, a gamertag above."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -60, -380, 120, 120, 30)
    fillstroke(ctx, hexc("C9B8A8"), 6)
    rrect(ctx, -90, -260, 180, 200, 30)
    fillstroke(ctx, col, 6)
    for side in (-1, 1):
        rrect(ctx, side * 30 - 26, -60, 52, 60, 10)
        fillstroke(ctx, hexc("2B2F3A"), 5)
    rrect(ctx, -26, -340, 52, 16, 6)
    rgba(ctx, INK)
    ctx.fill()
    ctx.restore()
    from engine import text_width
    wd = text_width(ctx, tag, face="Space Mono", size=34, bold=True) + 30
    rrect(ctx, x - wd / 2, y - 380 * s - 70, wd, 50, 12)
    fillstroke(ctx, hexc("10131C"), 4, 0.85)
    text(ctx, tag, x, y - 380 * s - 34, hexc("6BFFB0"), align="center", face="Space Mono", size=34, bold=True)


def mansion_game(ctx, t):
    grad(ctx, hexc("FF6B8B"), hexc("FFC36B"), 0, 620)
    circle(ctx, 1500, 520, 120, hexc("FFE89A"))
    ctx.rectangle(0, 560, W, 120)
    rgba(ctx, hexc("2E86AB"))
    ctx.fill()
    rrect(ctx, 300, 260, 900, 420, 10)
    fillstroke(ctx, WHITE, 8)
    for k in range(5):
        rrect(ctx, 340 + k * 170, 320, 120, 140, 6)
        fillstroke(ctx, hexc("9FE8FF"), 5)
    ctx.rectangle(0, 680, W, 400)
    rgba(ctx, hexc("E7C9A0"))
    ctx.fill()
    line(ctx, 0, 680, W, 680, INK, 6)


def sports_car(ctx, x, y, s, col):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.new_path()
    ctx.move_to(-220, -30)
    ctx.line_to(-200, -90)
    ctx.line_to(-60, -110)
    ctx.line_to(20, -160)
    ctx.line_to(120, -160)
    ctx.line_to(200, -100)
    ctx.line_to(230, -40)
    ctx.line_to(230, -10)
    ctx.line_to(-220, -10)
    ctx.close_path()
    fillstroke(ctx, col, 7)
    for side in (-1, 1):
        circle(ctx, side * 130, -10, 44, INK)
        circle(ctx, side * 130, -10, 18, hexc("CCCCCC"))
    ctx.restore()


# =========================================================================================== 3. THE BOY
@shot("d0", 0)
def d0_0(ctx, t, d):
    game_room(ctx, t, "2032", sky="night", curtains=1.0, mess=2)
    dan_on_sofa(ctx, t, "dan30", mood="flat", look=(0, 0.2), pose="phone")
    date_card(ctx, t, "2032 · DAN, 30")
    chap(t, d, 3, "THE BOY", hexc("4D7CFE"))


@shot("d0", 1)
def d0_1(ctx, t, d):
    # wedding photos scroll by on his phone; under each, one small heart from him
    grad(ctx, hexc("33305E"), hexc("4A4680"))
    phone_screen(ctx, t, 640, 80, 640, 900, [], title="PHOTOS", hand_key="dan30")
    for i, keys in enumerate((("sam30", "maya24"), ("dan24", "maya24"))):
        pass
    ctx.save()
    ctx.rectangle(640, 190, 640, 790)
    ctx.clip()
    off = -200 * clamp(t / 3)
    for i in range(3):
        y = 230 + i * 330 + off
        rrect(ctx, 680, y, 560, 260, 16)
        fillstroke(ctx, hexc("FFF1E6"), 5)
        heart(ctx, 960, y + 120, 0.7, hexc("FF7AA2"))
        text(ctx, ["JUST MARRIED", "WE SAID YES", "MR & MRS"][i], 960, y + 230, INK, align="center", face="Bebas Neue", size=44, bold=False)
        heart(ctx, 1200, y + 30, 0.35, hexc("FF4D6D"))
    ctx.restore()


@shot("d1", 0)
def d1_0(ctx, t, d):
    grad(ctx, hexc("33305E"), hexc("4A4680"))
    phone_screen(ctx, t, 640, 60, 640, 920, [("them", "Meet Noah!", 0.2)], title="SAM", hand_key="dan30")
    photo(ctx, 960, 560, 360, 300, 0.0, mini_people(["sam30", "leo1"]))


@shot("d2", 0)
def d2_0(ctx, t, d):
    street(ctx, t, "day")
    person(ctx, "sam30", 960, 1060, 0.8, pose="call", mood="smile", look=(0, 0.1), t=t, talk=True)


@shot("d3", 0)
def d3_0(ctx, t, d):
    game_room(ctx, t, "2032", sky="night", curtains=1.0, mess=1)
    dan_on_sofa(ctx, t, "dan30", s=0.74, sy=780, mood="smile", look=(0, 0.1), talk=True)


@shot("d4", 0)
def d4_0(ctx, t, d):
    pov(ctx, t, "night", msg="UPDATE 1.4", key="dan30")
    k = clamp((t - 0.3) / 2.5)
    rrect(ctx, 560, 380, 800, 70, 30)
    fillstroke(ctx, hexc("10131C"), 6, 0.9)
    rrect(ctx, 570, 390, 780 * k, 50, 25)
    rgba(ctx, hexc("6BFFB0"))
    ctx.fill()


@shot("d4", 1)
def d4_1(ctx, t, d):
    pov(ctx, t, "day", msg="UPDATE 2.0", key="dan30")
    big(ctx, t, "NEW CITY DISTRICT", 960, 420, 110, hexc("FFE03A"), at=0.2)


@shot("d5", 0)
def d5_0(ctx, t, d):
    # working from the sofa in pyjamas: laptop on the cushion, pad on top of it
    game_room(ctx, t, "2032", sky="day", curtains=1.0, mess=2)
    sofa(ctx, 960, 720, 700)
    seated(ctx, "dan30", 960, 720, 0.62, pose="pad", mood="flat", look=(0.4, 0.2), t=t,
           P=dict(P.CAST["dan30"], shirt="8FB8DE", hood=None, pants="8FB8DE"))
    rrect(ctx, 1170, 620, 160, 100, 8)
    fillstroke(ctx, hexc("9AA0A6"), 5)
    rrect(ctx, 1180, 630, 140, 80, 6)
    rgba(ctx, hexc("BDE0FE"))
    ctx.fill()
    caption(ctx, "WORK, IN PYJAMAS")


@shot("d5", 1)
def d5_1(ctx, t, d):
    # the laptop: unread mail piling up, then a last one
    grad(ctx, hexc("33305E"), hexc("4A4680"))
    rrect(ctx, 360, 120, 1200, 760, 24)
    fillstroke(ctx, hexc("2B2F3A"), 8)
    rrect(ctx, 390, 150, 1140, 700, 10)
    fillstroke(ctx, hexc("F4F6FB"), 0)
    rrect(ctx, 280, 880, 1360, 60, 20)
    fillstroke(ctx, hexc("9AA0A6"), 7)
    rrect(ctx, 390, 150, 1140, 40, 10)                               # mail app title bar
    fillstroke(ctx, hexc("4C8DFF"), 0)
    subj = ["Where are you?", "Call me back", "Missed deadline", "Final warning", "Your contract"]
    for i, s_ in enumerate(subj):
        if i == 0 or t > 0.3 + i * 0.5:
            rrect(ctx, 420, 210 + i * 120, 1080, 100, 12)
            fillstroke(ctx, hexc("FFE3E3") if i == 4 else WHITE, 4)
            circle(ctx, 470, 260 + i * 120, 16, hexc("4C8DFF"))
            text(ctx, s_, 510, 276 + i * 120, INK, face="Fredoka", size=44, bold=True)


@shot("d5", 2)
def d5_2(ctx, t, d):
    # Maya leaves for work in the morning, Dan still on the sofa
    game_room(ctx, t, "2032", sky="day", curtains=1.0, mess=2, posters="door")
    doorway(ctx, 420, 860, 300, 700)
    person(ctx, "maya24", 420, 860, 0.6, mood="flat", look=(0.6, 0.1), t=t)
    dan_on_sofa(ctx, t, "dan30", x=1180, mood="flat", look=(0, 0.1))


@shot("d6", 0)
def d6_0(ctx, t, d):
    school_gate(ctx, t)
    person(ctx, "leo5", 960, 1020, 0.72, mood="grin", look=(0, 0.1), t=t)
    for side in (-1, 1):                                # his new backpack: the straps over his shoulders
        line(ctx, 960 + side * 70, 1020 - 700 * 0.72 + 300 * 0.72, 960 + side * 60, 1020 - 700 * 0.72 + 470 * 0.72,
             hexc("FFB23F"), 16)
    date_card(ctx, t, "SEPT 2033")


@shot("d7", 0)
def d7_0(ctx, t, d):
    # 4 a.m.: Dan still playing
    game_room(ctx, t, "2032", sky="night", curtains=1.0, mess=2)
    dim(ctx, 0.3)
    dan_on_sofa(ctx, t, "dan30", mood="flat", look=(0, 0.1))
    date_card(ctx, t, "4:00 AM")


@shot("d7", 1)
def d7_1(ctx, t, d):
    # the alarm ringing on the floor next to the sofa; Dan asleep on it, pad on his chest
    game_room(ctx, t, "2032", sky="day", curtains=1.0, mess=2, light=1.0)
    sofa(ctx, 960, 720, 700)
    seated(ctx, "dan30", 960, 720, 0.62, pose="pad", mood="sleep", look=(0, 0.6), t=t)
    for k in range(3):
        text(ctx, "z", 1080 + k * 40, 300 - k * 40, WHITE, face="Fredoka", size=50 + k * 10)
    sh = 8 * math.sin(t * 40)
    rrect(ctx, 1380 + sh, 860, 160, 110, 20)
    fillstroke(ctx, hexc("FF5A5F"), 6)
    text(ctx, "8:00", 1460 + sh, 935, WHITE, align="center", face="Space Mono", size=48, bold=True)


@shot("d8", 0)
def d8_0(ctx, t, d):
    school_gate(ctx, t)
    person(ctx, "leo5", 860, 1030, 0.6, mood="smile", look=(0.2, 0.1), t=t)
    person(ctx, "maya24", 1120, 1030, 0.6, pose="phone", mood="smile", look=(0, 0.1), t=t)


@shot("d8", 1)
def d8_1(ctx, t, d):
    # the photo: Leo and Maya, an empty space where a dad should be
    grad(ctx, hexc("33305E"), hexc("4A4680"))
    def pic(c, w, h):
        grad(c, hexc("BFE6FF"), hexc("FFF1D6"), 0, h)
        s = h / 1300
        P.person(c, "maya24", w * 0.25, h * 1.05, s, mood="smile", look=(0, 0.1))
        P.person(c, "leo5", w * 0.48, h * 1.05, s, mood="smile", look=(0, 0.1))
        c.set_dash([18, 12])
        rrect(c, w * 0.62, h * 0.15, w * 0.26, h * 0.85, 20)
        outline(c, 5, 0.6, WHITE)
        c.set_dash([])
    photo(ctx, 960, 500, 1000, 700, -0.03, pic)


@shot("d8b", 0)
def d8b_0(ctx, t, d):
    # bedtime: Leo in bed asks, Maya sits on the edge of the bed
    wall(ctx, hexc("2E3A6E"), hexc("34417A"), 860)
    floor(ctx, hexc("5A4A3A"), 860)
    for k in range(10):
        circle(ctx, 200 + k * 170, 160 + 40 * math.sin(k), 6, hexc("FFE08A"))
    bed(ctx, 860, 720, 900, hexc("FF8FA3"), sleeper="leo5", sleeper_x=660, mood="worried", t=t, talk=True)
    seated(ctx, "maya24", 1150, 690, 0.55, mood="sad", look=(-0.6, 0.1), t=t)


@shot("d8b", 1)
def d8b_1(ctx, t, d):
    grad(ctx, hexc("2E3A6E"), hexc("1E2650"))
    person(ctx, "maya24", 960, 1500, 1.15, mood="smile", look=(-0.3, 0.2), t=t, talk=True)
    caption(ctx, "DADDY WAS VERY TIRED")


@shot("d9", 0)
def d9_0(ctx, t, d):
    # Leo, seven, in the doorway with a ball
    game_room(ctx, t, "2032", sky="dusk" if False else "night", curtains=1.0, mess=1, posters="door")
    doorway(ctx, 420, 860, 300, 700)
    person(ctx, "leo7", 420, 860, 0.6, pose="ball", mood="smile", look=(0.6, 0.1), t=t)
    dan_on_sofa(ctx, t, "dan30", x=1180, mood="flat", look=(0, 0.1))
    date_card(ctx, t, "2035 · LEO, 7")


@shot("d9", 1)
def d9_1(ctx, t, d):
    # every evening: the same doorway, three evenings in a row
    grad(ctx, hexc("33305E"), hexc("4A4680"))
    for i, x in enumerate((360, 960, 1560)):
        rrect(ctx, x - 250, 160, 500, 760, 16)
        fillstroke(ctx, hexc("5A7C98"), 7)
        doorway(ctx, x, 860, 240, 600)
        person(ctx, "leo7", x, 860, 0.5, pose="ball", mood=("smile", "flat", "sad")[i], look=(0.5, 0.1), t=t)
        label(ctx, ["MON", "TUE", "WED"][i], x, 980, 70, WHITE)


@shot("d10", 0)
def d10_0(ctx, t, d):
    wall(ctx, hexc("5A7C98"), hexc("4F6F8A"), 1080)
    doorway(ctx, 960, 1080, 560, 1000)
    person(ctx, "leo7", 960, 1120, 1.05, pose="ball", mood="smile", look=(0.2, 0.1), t=t, talk=True)


@shot("d11", 0)
def d11_0(ctx, t, d):
    game_room(ctx, t, "2032", sky="night", curtains=1.0, mess=1)
    dan_on_sofa(ctx, t, "dan30", s=0.74, sy=780, mood="flat", look=(0, 0.1), talk=True)


@shot("d12", 0)
def d12_0(ctx, t, d):
    pov(ctx, t, "night", msg="MISSION COMPLETE", key="dan30")
    if t > 1.5:
        rrect(ctx, 640, 330, 640, 120, 20)
        fillstroke(ctx, hexc("10131C"), 6, 0.9)
        text(ctx, "NEXT MISSION >", 960, 410, hexc("FFE03A"), align="center", face="Bebas Neue", size=80, bold=False)


@shot("d12", 1)
def d12_1(ctx, t, d):
    # Leo on the stairs, the ball in his lap
    wall(ctx, hexc("D8C7A8"), None, 860, stripes=False)
    floor(ctx, hexc("A9805A"), 860)
    stairs(ctx, 300, 860, 9)
    seated(ctx, "leo7", 660, 580, 0.62, pose="ball", mood="sad", look=(0.6, 0.1), t=t)


@shot("d12b", 0)
def d12b_0(ctx, t, d):
    # kitchen: Leo asks, Maya answers
    kitchen(ctx, t, window_sky="grey")
    person(ctx, "leo7", 760, 1000, 0.62, mood="worried", look=(0.6, -0.2), t=t, talk=True)
    person(ctx, "maya24", 1160, 1000, 0.62, mood="sad", look=(-0.6, 0.2), t=t)


@shot("d12b", 1)
def d12b_1(ctx, t, d):
    kitchen(ctx, t, window_sky="grey")
    person(ctx, "maya24", 1000, 1200, 0.95, mood="smile", look=(-0.3, 0.2), t=t, talk=True)
    caption(ctx, "\u201cYES. VERY HARD.\u201d")


@shot("d13", 0)
def d13_0(ctx, t, d):
    # the empty doorway one evening; the TV glow alone
    game_room(ctx, t, "2032", sky="night", curtains=1.0, mess=2, posters="door")
    doorway(ctx, 420, 860, 300, 700)
    dan_on_sofa(ctx, t, "dan30", x=1180, mood="flat", look=(-0.7, 0.1))


@shot("d13", 1)
def d13_1(ctx, t, d):
    # that summer: Maya teaches Leo to ride his bike
    street(ctx, t, "day")
    person(ctx, "leo7", 860, 1020, 0.7, mood="grin", look=(0.4, 0.1), t=t)
    hx_ = 860 + (150 * 0.72 + 10) * 0.7                  # his right hand, by his side: it holds the handlebar
    hy_ = 1020 + (-760 * 0.40 + 40) * 0.7
    bike_side(ctx, hx_, hy_, 1020)
    circle(ctx, hx_, hy_, 16, SKIN["leo7"], INK, 5)
    person(ctx, "maya24", 1520, 1020, 0.7, mood="grin", look=(-0.6, 0.1), t=t)


@shot("d14", 0)
def d14_0(ctx, t, d):
    stage(ctx, t)
    tree_kid(ctx, 960, 900, 0.62, t=t, mood="smile")
    date_card(ctx, t, "2038 · THE PLAY")


@shot("d14", 1)
def d14_1(ctx, t, d):
    # a month of practice: Leo in front of the mirror at home
    wall(ctx, hexc("BFD8C2"), hexc("CCE3CE"), 860)
    floor(ctx, hexc("B89A72"), 860)
    rrect(ctx, 1160, 200, 420, 660, 30)
    fillstroke(ctx, hexc("DDF3FF"), 8)
    ctx.save()
    rrect(ctx, 1160, 200, 420, 660, 30)
    ctx.clip()
    ctx.translate(2 * 1370, 0)
    ctx.scale(-1, 1)
    P.person(ctx, "leo7", 1370, 960, 0.5, mood="smile", look=(-0.6, 0.1), t=t, talk=True)
    ctx.restore()
    rrect(ctx, 1160, 200, 420, 660, 30)
    rgba(ctx, WHITE, 0.15)
    ctx.fill()
    person(ctx, "leo7", 760, 1000, 0.62, mood="smile", look=(0.6, 0.1), t=t, talk=True)
    rrect(ctx, 120, 120, 320, 260, 10)
    fillstroke(ctx, WHITE, 6)
    for i in range(4):
        for j in range(7):
            x = 140 + j * 42
            y = 170 + i * 50
            rrect(ctx, x, y, 34, 40, 4)
            fillstroke(ctx, hexc("F4F6FB"), 3)
            if i * 7 + j < 26:
                line(ctx, x + 4, y + 4, x + 30, y + 36, hexc("E63946"), 4)


@shot("d15", 0)
def d15_0(ctx, t, d):
    # the audience seen from the stage: Maya, and the empty seat with his name
    wall(ctx, hexc("2A1E3A"), None, 1080, stripes=False)
    glowc(ctx, 960, 200, 700, hexc("FFF1C2"), 0.18)
    seat_row(ctx, 760, 7, empty=3, people={2: "maya24", 4: "mom60"}, t=t)


@shot("d15", 1)
def d15_1(ctx, t, d):
    # closer: the seat, the card DAD
    wall(ctx, hexc("2A1E3A"), None, 1080, stripes=False)
    glowc(ctx, 960, 400, 600, hexc("FFF1C2"), 0.25)
    rrect(ctx, 660, 200, 600, 820, 80)
    fillstroke(ctx, hexc("B3263A"), 9)
    rrect(ctx, 620, 760, 680, 260, 60)
    fillstroke(ctx, hexc("9E2A3A"), 9)
    rrect(ctx, 760, 500, 400, 150, 20)
    fillstroke(ctx, WHITE, 7)
    text(ctx, "DAD", 960, 615, INK, align="center", face="Bebas Neue", size=130, bold=False)


@shot("d16", 0)
def d16_0(ctx, t, d):
    # later: the play on Maya's phone, Dan's other hand still on the pad
    game_room(ctx, t, "2032", sky="night", curtains=1.0, mess=2)
    dan_on_sofa(ctx, t, "dan30", mood="flat", look=(0.3, 0.3), pose="phone")
    P.pad(ctx, 960 - 150 * 0.62 - 10, 720 - 20, 0.42)     # the pad on his thigh, under his other hand
    circle(ctx, 960 - 150 * 0.62 - 10, 715, 15, SKIN["dan30"], INK, 4)


@shot("d16", 1)
def d16_1(ctx, t, d):
    grad(ctx, hexc("33305E"), hexc("4A4680"))
    rrect(ctx, 560, 90, 800, 900, 50)
    fillstroke(ctx, INK, 8)
    ctx.save()
    rrect(ctx, 590, 120, 740, 840, 30)
    ctx.clip()
    stage(ctx, t)
    tree_kid(ctx, 960, 900, 0.5, t=t, mood="grin", talk=True)
    ctx.restore()
    rrect(ctx, 620, 900, 680, 14, 7)
    rgba(ctx, hexc("9AA0A6"))
    ctx.fill()
    rrect(ctx, 620, 900, 680 * clamp(t / 3), 14, 7)
    rgba(ctx, hexc("FF4D6D"))
    ctx.fill()


@shot("d17", 0)
def d17_0(ctx, t, d):
    stage(ctx, t)
    tree_kid(ctx, 960, 900, 0.62, t=t, mood="grin", talk=True)
    circle(ctx, 1500, 300, 110, hexc("FFE03A"), INK, 7)
    caption(ctx, "\u201cTHE SUN ALWAYS COMES BACK.\u201d")


@shot("d17", 1)
def d17_1(ctx, t, d):
    # he skips that part: the progress bar jumps
    grad(ctx, hexc("33305E"), hexc("4A4680"))
    rrect(ctx, 260, 420, 1400, 40, 20)
    fillstroke(ctx, hexc("9AA0A6"), 6)
    k = 0.3 if t < 1.0 else 0.95
    rrect(ctx, 260, 420, 1400 * k, 40, 20)
    fillstroke(ctx, hexc("FF4D6D"), 6)
    circle(ctx, 260 + 1400 * k, 440, 34, WHITE, INK, 6)
    if t > 1.0:
        big(ctx, t, "SKIP", 1010, 320, 130, WHITE, at=1.0)
        for k in range(2):
            ctx.new_path()
            ctx.move_to(780 + k * 50, 230); ctx.line_to(830 + k * 50, 270); ctx.line_to(780 + k * 50, 310)
            ctx.close_path()
            fillstroke(ctx, WHITE, 5)


# =========================================================================================== 4. THE FATHER
@shot("e0", 0)
def e0_0(ctx, t, d):
    game_room(ctx, t, "2042", sky="night", curtains=1.0, mess=2)
    dan_on_sofa(ctx, t, "dan40", mood="flat", look=(0, 0.1))
    date_card(ctx, t, "2042 · DAN, 40")
    chap(t, d, 4, "THE FATHER", hexc("9B5DE5"))


@shot("e0", 1)
def e0_1(ctx, t, d):
    # the bathroom mirror: the hairline
    wall(ctx, hexc("DDEBEA"), None, 1080, stripes=False)
    for k in range(14):
        for j in range(9):
            rrect(ctx, k * 140, j * 130, 136, 126, 6)
            fillstroke(ctx, hexc("E6F2F1"), 3)
    rrect(ctx, 460, 80, 1000, 900, 40)
    fillstroke(ctx, hexc("CFEFFF"), 10)
    person(ctx, "dan40", 960, 1600, 1.2, mood="worried", look=(0, -0.6), t=t)


@shot("e1", 0)
def e1_0(ctx, t, d):
    # his dad at the kitchen table, notes everywhere: names, the car, the year
    kitchen(ctx, t, era="2050")
    chair_front(ctx, 960, 760, WOOD2)
    seated(ctx, "dad", 960, 760, 0.6, mood="worried", look=(0.3, 0.1), t=t)
    kitchen_table(ctx, 960, 690, 700, cloth=170)
    for i, (x, y, s_) in enumerate(((300, 300, "CAR: GARAGE"), (1460, 520, "DAN = SON"), (300, 470, "IT IS 2042"))):
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(0.05 * (i - 1))
        rrect(ctx, -140, -60, 280, 120, 6)
        fillstroke(ctx, hexc("FFF59D"), 5)
        text(ctx, s_, 0, 16, INK, align="center", face="Bebas Neue", size=50, bold=False)
        ctx.restore()


@shot("e1", 1)
def e1_1(ctx, t, d):
    # the calendar on the wall, the year crossed out and written again
    wall(ctx, hexc("F2E3C6"), None, 1080, stripes=False)
    rrect(ctx, 560, 160, 800, 760, 16)
    fillstroke(ctx, WHITE, 8)
    rrect(ctx, 560, 160, 800, 160, 16)
    fillstroke(ctx, hexc("E63946"), 8)
    text(ctx, "2042", 960, 280, WHITE, align="center", face="Bebas Neue", size=120, bold=False)
    for k in range(5):
        for j in range(7):
            rrect(ctx, 590 + j * 106, 350 + k * 110, 96, 96, 6)
            fillstroke(ctx, hexc("F4F6FB"), 3)
    line(ctx, 840, 230, 1080, 270, hexc("2B2F3A"), 9)
    text(ctx, "2019?", 1240, 140, hexc("2B2F3A"), align="center", face="Fredoka", size=60, bold=True)


@shot("e2", 0)
def e2_0(ctx, t, d):
    kitchen(ctx, t, era="2050")
    person(ctx, "dad", 760, 1000, 0.64, mood="smile", look=(0.5, 0.1), t=t, talk=True)
    person(ctx, "dan40", 1180, 1000, 0.64, mood="flat", look=(-0.5, 0.2), t=t)


@shot("e2", 1)
def e2_1(ctx, t, d):
    # the old photo he holds up: the two of them at the lake, years ago
    grad(ctx, hexc("FFB88C"), hexc("FFE3BF"))
    def pic(c, w, h):
        c.rectangle(0, 0, w, h * 0.6)
        rgba(c, hexc("FFC9A0"))
        c.fill()
        c.rectangle(0, h * 0.6, w, h * 0.4)
        rgba(c, hexc("4A90B8"))
        c.fill()
        s = h / 1350
        P.person(c, "dad70", w * 0.35, h * 1.05, s, mood="grin", look=(0.3, 0.1))
        P.person(c, "leo7", w * 0.62, h * 1.05, s, mood="grin", look=(-0.3, 0.1), P=dict(P.CAST["leo7"], hair="5A3220"))
    photo(ctx, 960, 500, 900, 640, 0.04, pic, frame=hexc("FFF8E8"))
    caption(ctx, "THE LAKE")


@shot("e3", 0)
def e3_0(ctx, t, d):
    kitchen(ctx, t, era="2050")
    person(ctx, "dan40", 960, 1150, 0.86, pose="call", mood="flat", look=(0.4, 0.4), t=t, talk=True)


@shot("e4", 0)
def e4_0(ctx, t, d):
    # warmer, then cold again: the same tree through the seasons
    street(ctx, t, "day", houses=False)
    k = (t / 3.0) % 1.0
    col = [hexc("6BCB77"), hexc("F4A261"), hexc("FFFFFF")][int(k * 3) % 3]
    line(ctx, 960, 860, 960, 420, WOOD2, 40)
    for j in range(9):
        circle(ctx, 960 + 160 * math.cos(j * 0.7), 380 + 100 * math.sin(j * 0.9), 110, col, INK, 6)
    caption(ctx, ["SUMMER", "AUTUMN", "WINTER"][int(k * 3) % 3])


@shot("e4b", 0)
def e4b_0(ctx, t, d):
    garage(ctx, t)
    fishing_rods(ctx, 1200, 860)
    rrect(ctx, 400, 700, 300, 160, 10)
    fillstroke(ctx, hexc("4A7A5A"), 6)


@shot("e4b", 1)
def e4b_1(ctx, t, d):
    # dust on the bag, a spider web in the corner
    wall(ctx, hexc("8A9096"), None, 1000, stripes=False)
    floor(ctx, hexc("6E7378"), 1000)
    fishing_rods(ctx, 700, 1000)
    for k in range(40):
        rnd = random.Random(k)
        circle(ctx, 600 + rnd.random() * 400, 400 + rnd.random() * 500, 4, hexc("C9C9C9"), a=0.7)
    for r in (60, 110, 160):
        ctx.new_path()
        ctx.arc(1900, 0, r, math.pi / 2, math.pi)
        outline(ctx, 3, 0.6, WHITE)
    for a in (1.7, 2.2, 2.7):
        line(ctx, 1900, 0, 1900 + 180 * math.cos(a), 180 * math.sin(a), WHITE, 3, a=0.6)


@shot("e5", 0)
def e5_0(ctx, t, d):
    pov(ctx, t, "chase", msg="HEIST IN PROGRESS", key="dan40", press=int(t * 4) % 2)
    date_card(ctx, t, "TUESDAY, MARCH", x=170, y=110)


@shot("e5", 1)
def e5_1(ctx, t, d):
    # the phone ringing on the side table: MOM
    game_room(ctx, t, "2042", sky="day", curtains=1.0, mess=2)
    sofa(ctx, 820, 760, 900)
    rrect(ctx, 1330, 640, 340, 34, 8)
    fillstroke(ctx, WOOD, 7)
    for xx in (1360, 1610):
        rrect(ctx, xx, 674, 26, 230, 6)
        fillstroke(ctx, WOOD2, 5)
    sh = 5 * math.sin(t * 40)
    ctx.save()
    ctx.translate(1500 + sh, 590)
    rrect(ctx, -110, -46, 220, 96, 18)
    fillstroke(ctx, hexc("2B2F3A"), 6)
    rrect(ctx, -96, -36, 192, 76, 10)
    rgba(ctx, hexc("4CAF50"))
    ctx.fill()
    text(ctx, "MOM", -20, 16, WHITE, align="center", face="Bebas Neue", size=50, bold=False)
    circle(ctx, 60, 0, 22, WHITE)
    ctx.restore()
    for k in range(3):
        ctx.new_path()
        ctx.arc(1500, 590, 150 + k * 40, -0.9, -0.2)
        outline(ctx, 5, 0.6, WHITE)


@shot("e6", 0)
def e6_0(ctx, t, d):
    # three missed calls stacking up
    grad(ctx, hexc("33305E"), hexc("4A4680"))
    phone_screen(ctx, t, 640, 80, 640, 900, [("them", "Missed call: MOM", 0.1), ("them", "Missed call: MOM", 0.7),
                                            ("them", "Missed call: MOM", 1.3), ("them", "Call me. It's about Dad.", 1.9)],
                 title="CALLS", hand_key="dan40")


@shot("e6", 1)
def e6_1(ctx, t, d):
    game_room(ctx, t, "2042", sky="day", curtains=1.0, mess=2)
    sofa(ctx, 960, 720, 700)
    seated(ctx, "dan40", 960, 720, 0.66, pose="phone", mood="sad", look=(0.3, 0.3), t=t)
    P.pad(ctx, 760, 900, 0.5, rot=0.6)


@shot("e7", 0)
def e7_0(ctx, t, d):
    cemetery(ctx, t)
    gravestone(ctx, 900, 820, 240, 300)
    for k in range(5):
        circle(ctx, 820 + k * 40, 830, 22, [hexc("FFFFFF"), hexc("FFB3C1"), hexc("FFE08A")][k % 3], INK, 4)
    for i, (k, x) in enumerate((("mom60", 600), ("maya40", 1150), ("leo14", 1330))):
        person(ctx, k, x, 960, 0.5, mood="sad", look=(0.2 if x < 900 else -0.2, 0.3), t=t)
    person(ctx, "dan40", 1700, 960, 0.5, mood="sad", look=(-0.5, 0.3), t=t)


@shot("e7", 1)
def e7_1(ctx, t, d):
    # Dan at the back, alone by a tree; his right hand in his pocket keeps moving
    cemetery(ctx, t)
    person(ctx, "dan40", 960, 1500, 1.15, mood="sad", look=(0, 0.3), t=t)
    for k in range(3):                                    # small motion marks by the pocket
        a = 0.6 * math.sin(t * 9 + k)
        line(ctx, 1150 + k * 16, 1020 + 8 * a, 1170 + k * 16, 1010 + 8 * a, INK, 4, a=0.6)


@shot("e8", 0)
def e8_0(ctx, t, d):
    cemetery(ctx, t)
    person(ctx, "leo14", 820, 1020, 0.66, mood="sad", look=(0.4, 0.2), t=t)
    person(ctx, "dan40", 1100, 1020, 0.66, mood="sad", look=(-0.4, 0.2), t=t)


@shot("e8", 1)
def e8_1(ctx, t, d):
    # the gap between them, closer
    grad(ctx, hexc("9AA5B5"), hexc("D2D8E0"))
    person(ctx, "leo14", 640, 1500, 1.15, mood="flat", look=(0.2, 0.3), t=t)
    person(ctx, "dan40", 1300, 1500, 1.15, mood="flat", look=(-0.2, 0.3), t=t)


@shot("e9", 0)
def e9_0(ctx, t, d):
    game_room(ctx, t, "2042", sky="night", curtains=1.0, mess=2, posters="door")
    doorway(ctx, 420, 860, 300, 700)
    person(ctx, "leo14", 420, 860, 0.6, pose="pad_one_up", mood="smile", look=(0.6, 0.1), t=t)
    dan_on_sofa(ctx, t, "dan40", x=1180, mood="flat", look=(0, 0.1))


@shot("e9", 1)
def e9_1(ctx, t, d):
    # his own pad, held to his chest
    wall(ctx, hexc("5A5A78"), hexc("646484"), 1080)
    doorway(ctx, 960, 1080, 560, 1000)
    person(ctx, "leo14", 960, 1240, 1.0, pose="pad_one_up", mood="smile", look=(0.2, 0.1), t=t)


@shot("e10", 0)
def e10_0(ctx, t, d):
    wall(ctx, hexc("5A5A78"), hexc("646484"), 1080)
    doorway(ctx, 960, 1080, 560, 1000)
    person(ctx, "leo14", 960, 1500, 1.25, pose="pad_one_up", mood="smile", look=(0.3, 0.1), t=t, talk=True)


@shot("e11", 0)
def e11_0(ctx, t, d):
    game_room(ctx, t, "2042", sky="night", curtains=1.0, mess=2)
    dan_on_sofa(ctx, t, "dan40", s=0.74, sy=780, mood="flat", look=(-0.3, 0.1), talk=True)


@shot("e12", 0)
def e12_0(ctx, t, d):
    wall(ctx, hexc("5A5A78"), hexc("646484"), 1080)
    doorway(ctx, 960, 1080, 560, 1000)
    person(ctx, "leo14", 960, 1500, 1.25, pose="pad_one", mood="sad", look=(0, 0.3), t=t)


@shot("e12", 1)
def e12_1(ctx, t, d):
    # the closed door of Leo's room, a sign on it
    wall(ctx, hexc("5A5A78"), hexc("646484"), 1080)
    rrect(ctx, 660, 80, 600, 1000, 10)
    fillstroke(ctx, hexc("8C6A4A"), 9)
    circle(ctx, 1180, 600, 22, hexc("D9B98A"), INK, 5)
    ctx.save()
    ctx.translate(960, 360)
    ctx.rotate(-0.04)
    rrect(ctx, -200, -70, 400, 140, 10)
    fillstroke(ctx, WHITE, 6)
    text(ctx, "KNOCK FIRST", 0, 22, INK, align="center", face="Bebas Neue", size=70, bold=False)
    ctx.restore()


@shot("e13", 0)
def e13_0(ctx, t, d):
    game_room(ctx, t, "2042", sky="night", curtains=1.0, mess=2)
    dim(ctx, 0.35)
    dan_on_sofa(ctx, t, "dan40", mood="flat", look=(0, 0.1))


@shot("e13", 1)
def e13_1(ctx, t, d):
    pov(ctx, t, "sunrise", msg="WELCOME BACK", key="dan40")


# =========================================================================================== 5. FIFTY
@shot("f0", 0)
def f0_0(ctx, t, d):
    # the car packed for college in front of the house
    street(ctx, t, "day", houses=False)
    house_front(ctx, 560, 860, 760, 520, hexc("9DB4C0"))
    car_back(ctx, 1380, 1000, 0.9, packed=True)
    date_card(ctx, t, "AUG 2046 · LEO, 18")
    chap(t, d, 5, "FIFTY", hexc("F4A261"))


@shot("f0", 1)
def f0_1(ctx, t, d):
    street(ctx, t, "day", houses=False)
    person(ctx, "leo18", 760, 1020, 0.66, mood="smile", look=(0.4, 0.1), t=t)
    rrect(ctx, 1000, 760, 260, 220, 8)
    fillstroke(ctx, hexc("D9B98A"), 7)
    text(ctx, "COLLEGE", 1130, 890, INK, align="center", face="Bebas Neue", size=56, bold=False)
    person(ctx, "maya40", 1460, 1020, 0.66, mood="smile", look=(-0.5, 0.1), t=t)


@shot("f1", 0)
def f1_0(ctx, t, d):
    street(ctx, t, "day", houses=False)
    house_front(ctx, 960, 900, 900, 600, hexc("9DB4C0"), window_lit=None)
    person(ctx, "maya40", 1500, 1060, 0.7, mood="worried", look=(-0.6, -0.8), t=t, talk=True)


@shot("f2", 0)
def f2_0(ctx, t, d):
    # Dan at the upstairs window, the pad in his other hand
    street(ctx, t, "day", houses=False)

    def dan_in_window(c, x, y):
        P.person(c, "dan50", x, y + 760 * 0.42, 0.42, pose="wave", mood="flat", look=(0, 0.4), t=t)
    house_front(ctx, 760, 980, 1000, 760, hexc("9DB4C0"), window_lit=0, dan_at_window=dan_in_window, t=t)
    person(ctx, "leo18", 1560, 1040, 0.62, mood="sad", look=(-0.6, -0.6), t=t)


@shot("f2", 1)
def f2_1(ctx, t, d):
    # closer at the window: one hand waving, the other holding the pad
    wall(ctx, hexc("9DB4C0"), None, 1080, stripes=False)
    rrect(ctx, 420, 120, 1080, 780, 10)
    fillstroke(ctx, hexc("FFE9A8"), 9)
    ctx.save()
    ctx.rectangle(420, 120, 1080, 780)
    ctx.clip()
    person(ctx, "dan50", 960, 1700, 1.05, pose="wave", mood="flat", look=(0, 0.5), t=t)
    for cx in (420, 1340):                                          # curtains pulled to the sides
        rrect(ctx, cx, 120, 160, 800, 6)
        fillstroke(ctx, hexc("B5546E"), 6)
    ctx.restore()
    rrect(ctx, 380, 880, 1160, 70, 10)                              # the window sill, in front of him
    fillstroke(ctx, hexc("F4F1EA"), 8)
    P.pad(ctx, 760, 860, 0.55)                                      # the pad, put down on the sill


@shot("f2", 2)
def f2_2(ctx, t, d):
    street(ctx, t, "day", houses=False)
    person(ctx, "leo18", 860, 1040, 0.7, mood="sad", look=(0, -0.6), t=t)
    car_back(ctx, 1500, 1040, 0.7, packed=True)


@shot("f3", 0)
def f3_0(ctx, t, d):
    # the car pulls away; a hand goes up in the back window, then slowly down
    street(ctx, t, "day")
    k = clamp(t / 4)
    hand = math.sin(math.pi * clamp(t / 3.2))
    car_back(ctx, 960, 1040 - 120 * k, 1.0 - 0.45 * k, hand=hand, packed=True)


@shot("f3", 1)
def f3_1(ctx, t, d):
    # the empty street, the car small at the end
    street(ctx, t, "day")
    car_back(ctx, 960, 900, 0.22, packed=True)
    ctx.rectangle(0, 0, W, H)
    rgba(ctx, hexc("FFFFFF"), 0.08)
    ctx.fill()


@shot("f4", 0)
def f4_0(ctx, t, d):
    kitchen(ctx, t, era="2046")
    chair_front(ctx, 960, 760, WOOD2)
    seated(ctx, "maya40", 960, 760, 0.62, mood="sad", look=(0, 0.3), t=t)
    kitchen_table(ctx, 960, 690, 760, cloth=170)


@shot("f4", 1)
def f4_1(ctx, t, d):
    # the clock moves on; she hasn't moved
    kitchen(ctx, t, era="2046", window_sky="dawn" if False else "grey")
    chair_front(ctx, 1200, 760, WOOD2)
    seated(ctx, "maya40", 1200, 760, 0.62, mood="flat", look=(-0.3, 0.3), t=t)
    kitchen_table(ctx, 1200, 690, 600, cloth=170)
    circle(ctx, 500, 260, 110, WHITE, INK, 8)
    a = -math.pi / 2 + t * 2.2
    line(ctx, 500, 260, 500 + 80 * math.cos(a), 260 + 80 * math.sin(a), INK, 7)
    line(ctx, 500, 260, 500 + 50 * math.cos(a / 12 + 1), 260 + 50 * math.sin(a / 12 + 1), INK, 9)


@shot("f5", 0)
def f5_0(ctx, t, d):
    kitchen(ctx, t, era="2046", window_sky="grey")
    person(ctx, "maya40", 960, 1400, 1.0, mood="sad", look=(0, 0.1), t=t, talk=True)


@shot("f5", 1)
def f5_1(ctx, t, d):
    game_room(ctx, t, "2042", sky="grey", curtains=1.0, mess=2, posters="door")
    doorway(ctx, 420, 860, 300, 700)
    person(ctx, "maya40", 420, 860, 0.6, mood="sad", look=(0.6, 0.1), t=t, talk=True)
    dan_on_sofa(ctx, t, "dan50", x=1180, mood="flat", look=(0, 0.1))


@shot("f6", 0)
def f6_0(ctx, t, d):
    # winter: Maya with a suitcase in the snowy street, the door closing behind her
    street(ctx, t, "grey")
    rnd = random.Random(4)
    for k in range(120):
        x = (rnd.random() * W + 30 * math.sin(t + k)) % W
        y = (rnd.random() * H + t * 120) % H
        circle(ctx, x, y, 5, WHITE, a=0.85)
    walker(ctx, "maya40", t, d, 900, 1500, 1020, 0.62, mood="sad", look=(0.6, 0.1))
    date_card(ctx, t, "WINTER 2046")


@shot("f6", 1)
def f6_1(ctx, t, d):
    # the house door, closing very quietly — the same as on launch night
    wall(ctx, hexc("9DB4C0"), None, 1080, stripes=False)
    rrect(ctx, 600, 60, 720, 1020, 10)
    fillstroke(ctx, hexc("FFE6B0"), 9)
    k = ease_in_out(clamp((t - 0.4) / 2.0))
    rrect(ctx, 600, 60, 720 * k, 1020, 4)
    fillstroke(ctx, hexc("7A4A3A"), 8)


@shot("f7", 0)
def f7_0(ctx, t, d):
    # the empty flat: a rent letter on the floor
    game_room(ctx, t, "2042", sky="grey", curtains=1.0, mess=2)
    sofa(ctx, 960, 720, 700)
    ctx.save()
    ctx.translate(960, 950)
    ctx.rotate(-0.05)
    rrect(ctx, -260, -90, 520, 180, 10)
    fillstroke(ctx, WHITE, 6)
    text(ctx, "RENT OVERDUE", 0, 22, hexc("E63946"), align="center", face="Bebas Neue", size=80, bold=False)
    ctx.restore()


@shot("f7", 1)
def f7_1(ctx, t, d):
    # Dan at his mom's front door with one bag and the console box
    street(ctx, t, "grey", houses=False)
    house_front(ctx, 960, 900, 900, 600, hexc("C9ADA7"))
    person(ctx, "dan50", 760, 1040, 0.62, pose="bags", mood="sad", look=(0.4, 0.1), t=t)
    person(ctx, "mom", 1160, 1040, 0.62, mood="smile", look=(-0.5, 0.1), t=t)


@shot("f7", 2)
def f7_2(ctx, t, d):
    # his old room: the posters still on the wall
    game_room(ctx, t, "mom", sky="day", curtains=0.6, mess=0)
    poster(ctx, 1000, 260, 200, 260, hexc("3A2A6A"), 2)
    bed(ctx, 1000, 760, 700, hexc("5B8FD6"))
    caption(ctx, "HIS OLD ROOM")


@shot("f8", 0)
def f8_0(ctx, t, d):
    # mom at his door with a plate
    wall(ctx, hexc("7A8A5E"), hexc("85966A"), 1080)
    doorway(ctx, 960, 1080, 560, 1000)
    person(ctx, "mom", 960, 1300, 1.0, pose="tray", mood="smile", look=(0.2, 0.1), t=t)


@shot("f9", 0)
def f9_0(ctx, t, d):
    wall(ctx, hexc("7A8A5E"), hexc("85966A"), 1080)
    doorway(ctx, 960, 1080, 560, 1000)
    person(ctx, "mom", 960, 1500, 1.25, pose="tray", mood="smile", look=(0.3, 0.1), t=t, talk=True)


@shot("f10", 0)
def f10_0(ctx, t, d):
    game_room(ctx, t, "mom", sky="night", curtains=1.0, mess=1)
    dan_on_sofa(ctx, t, "dan50", s=0.74, sy=780, mood="flat", look=(0, 0.1), talk=True, sofa_col=hexc("6E8F5A"))


@shot("f11", 0)
def f11_0(ctx, t, d):
    # the tray on the floor outside the closed door, night after night
    wall(ctx, hexc("D8C7A8"), None, 860, stripes=False)
    floor(ctx, hexc("A9805A"), 860)
    rrect(ctx, 760, 120, 400, 740, 8)
    fillstroke(ctx, hexc("8C6A4A"), 8)
    glowc(ctx, 960, 870, 300, GLOW, 0.4)
    P.tray(ctx, 960, 930, 1.2)
    days = ("MONDAY", "TUESDAY", "WEDNESDAY", "THURSDAY")
    date_card(ctx, 1.0, days[min(3, int(t / max(d, 0.1) * 4))])


@shot("f12", 0)
def f12_0(ctx, t, d):
    game_room(ctx, t, "mom", sky="day", curtains=0.8, mess=1)
    sofa(ctx, 960, 720, 700, hexc("6E8F5A"))
    seated(ctx, "dan50", 960, 720, 0.62, pose="phone", mood="oh", look=(0.3, 0.3), t=t)
    date_card(ctx, t, "2052 · DAN, 50")


@shot("f12", 1)
def f12_1(ctx, t, d):
    # the envelope: an invitation
    grad(ctx, hexc("FFF1E6"), hexc("FDE7D9"))
    rrect(ctx, 460, 200, 1000, 680, 16)
    fillstroke(ctx, WHITE, 8)
    heart(ctx, 960, 360, 1.0, hexc("FF7AA2"))
    text(ctx, "LEO & ANNA", 960, 560, INK, align="center", face="Bebas Neue", size=120, bold=False)
    text(ctx, "ARE GETTING MARRIED", 960, 660, INK, align="center", face="Bebas Neue", size=70, bold=False)


@shot("f13", 0)
def f13_0(ctx, t, d):
    wedding_hall(ctx, t)
    person(ctx, "leo34", 860, 900, 0.5, mood="grin", look=(0.3, 0.1), t=t)
    person(ctx, "anna", 1080, 900, 0.5, mood="grin", look=(-0.3, 0.1), t=t)
    for k in range(6):
        chair_front(ctx, 200 + k * 300, 1000, hexc("F4F1E6"))
    seated(ctx, "dan50", 1700, 1000, 0.5, mood="flat", look=(-0.6, 0.0), t=t)


@shot("f13", 1)
def f13_1(ctx, t, d):
    # he slips out before the first dance, phone in hand: UPDATE TONIGHT
    wedding_hall(ctx, t)
    doorway(ctx, 1600, 860, 300, 700)
    walker(ctx, "dan50", t, d, 1200, 1600, 860, 0.6, pose="phone", mood="flat", look=(0.6, 0.3))
    caption(ctx, "NEW UPDATE TONIGHT")


@shot("f14", 0)
def f14_0(ctx, t, d):
    # the drive home at night; what he doesn't know about his son
    night_road(ctx, t)
    caption(ctx, "WHAT DOES LEO DO FOR A LIVING?")


@shot("f14", 1)
def f14_1(ctx, t, d):
    # a blank profile card in his head: question marks
    grad(ctx, hexc("2A2652"), hexc("1E1A3A"))
    rrect(ctx, 460, 140, 1000, 800, 24)
    fillstroke(ctx, hexc("F4F6FB"), 8)
    ctx.save()
    ctx.translate(700, 380)
    ctx.scale(0.8, 0.8)
    P.head(ctx, P.CAST["leo34"], mood="flat", look=(0, 0.1))
    ctx.restore()
    for i, lab in enumerate(("JOB", "FAVOURITE FOOD", "FIRST SHAVE")):
        text(ctx, lab, 900, 300 + i * 160, INK, face="Bebas Neue", size=64, bold=False)
        if t > 0.4 + 0.5 * i:
            text(ctx, "?", 1340, 300 + i * 160, hexc("E63946"), align="center", face="Bebas Neue", size=90, bold=False)


@shot("f14", 2)
def f14_2(ctx, t, d):
    # Leo shaving for the first time, years ago, nobody beside him
    wall(ctx, hexc("DDEBEA"), None, 1080, stripes=False)
    rrect(ctx, 460, 80, 1000, 900, 40)
    fillstroke(ctx, hexc("CFEFFF"), 10)
    person(ctx, "leo14", 960, 1600, 1.2, mood="flat", look=(0, 0.1), t=t)
    cy = 1600 + (-1080 + 135) * 1.2
    for k in range(7):
        circle(ctx, 890 + k * 23, cy + 95 * 1.2 + 10 * (k % 2) - 8 * abs(k - 3), 17, WHITE, INK, 3)


@shot("f15", 0)
def f15_0(ctx, t, d):
    # the game map: every street of a city that doesn't exist, all explored
    grad(ctx, hexc("10131C"), hexc("1B2A3A"))
    rnd = random.Random(14)
    for i in range(14):
        for j in range(8):
            if rnd.random() < 0.85:
                rrect(ctx, 120 + i * 122, 80 + j * 112, 100, 90, 8)
                fillstroke(ctx, hexc("2E86AB") if rnd.random() < 0.5 else hexc("3DDC97"), 3)
    text(ctx, "MAP 100%", 960, 1040, hexc("6BFFB0"), align="center", face="Bebas Neue", size=80, bold=False)


@shot("f15", 1)
def f15_1(ctx, t, d):
    # his son as a stranger: Leo's face behind frosted glass
    grad(ctx, hexc("2A2652"), hexc("1E1A3A"))
    person(ctx, "leo34", 960, 1500, 1.2, mood="flat", look=(0, 0.1), t=t)
    for k in range(60):
        rnd = random.Random(k)
        circle(ctx, rnd.random() * W, rnd.random() * H, 60 + rnd.random() * 80, hexc("DDE3F0"), a=0.35)


@shot("f16", 0)
def f16_0(ctx, t, d):
    # her profile online: by the sea, smiling
    grad(ctx, hexc("33305E"), hexc("4A4680"))
    rrect(ctx, 560, 60, 800, 960, 50)
    fillstroke(ctx, INK, 8)
    ctx.save()
    rrect(ctx, 590, 90, 740, 900, 30)
    ctx.clip()
    grad(ctx, hexc("8FD3FF"), hexc("E8F7FF"), 90, 600)
    ctx.rectangle(590, 560, 740, 200)
    rgba(ctx, hexc("2E86AB"))
    ctx.fill()
    ctx.rectangle(590, 760, 740, 300)
    rgba(ctx, hexc("F1DDB0"))
    ctx.fill()
    person(ctx, "maya50", 960, 1100, 0.7, mood="grin", look=(0, 0.1), t=t)
    ctx.restore()
    rrect(ctx, 590, 90, 740, 90, 0)
    rgba(ctx, WHITE, 0.92)
    ctx.fill()
    text(ctx, "MAYA", 960, 152, INK, align="center", face="Fredoka", size=46, bold=True)


@shot("f17", 0)
def f17_0(ctx, t, d):
    grad(ctx, hexc("33305E"), hexc("4A4680"))
    phone_screen(ctx, t, 640, 80, 640, 900, [], title="MAYA", typing=("Hey, it's been a while.", 0.2, "delete"),
                 hand_key="dan50")


@shot("f17", 1)
def f17_1(ctx, t, d):
    game_room(ctx, t, "mom", sky="night", curtains=1.0, mess=1)
    sofa(ctx, 960, 740, 700, hexc("6E8F5A"))
    seated(ctx, "dan50", 960, 740, 0.66, pose="phone", mood="sad", look=(0.3, 0.3), t=t)


@shot("f18", 0)
def f18_0(ctx, t, d):
    mansion_game(ctx, t)
    for k, col in enumerate((hexc("FF3B6B"), hexc("FFE03A"), hexc("2EC4FF"))):
        sports_car(ctx, 500 + k * 480, 900, 0.9, col)
    hud(ctx, 0, 0, W, H, "YOUR MANSION")


@shot("f18", 1)
def f18_1(ctx, t, d):
    # his crew, waiting by the pool
    mansion_game(ctx, t)
    for k, col in enumerate((hexc("3A86FF"), hexc("E63946"), hexc("8338EC"), hexc("FB5607"))):
        avatar(ctx, 420 + k * 360, 980, 0.9, col, ["xVIPERx", "NoSleep", "K1ng", "dr1ft"][k], t)


@shot("f18", 2)
def f18_2(ctx, t, d):
    # out here: one room
    game_room(ctx, t, "mom", sky="night", curtains=1.0, mess=2)
    dim(ctx, 0.2)
    dan_on_sofa(ctx, t, "dan50", mood="flat", look=(0, 0.1), sofa_col=hexc("6E8F5A"))
    caption(ctx, "OUT HERE: ONE ROOM")


@shot("f19", 0)
def f19_0(ctx, t, d):
    rooftop_game(ctx, t)
    tags = ["blaze99", "ghost_7", "M00N", "tokyoDrift"] if t < 2 else ["N3w_guy", "ZeroZ", "lil_ace", "VANTA"]
    for k, col in enumerate((hexc("3A86FF"), hexc("E63946"), hexc("8338EC"), hexc("FB5607"))):
        avatar(ctx, 420 + k * 360, 1000, 0.9, col, tags[k], t)


@shot("f19", 1)
def f19_1(ctx, t, d):
    # the crew chat: nobody asks how he is
    grad(ctx, hexc("10131C"), hexc("1B2A3A"))
    phone_screen(ctx, t, 560, 80, 800, 860, [("them", "ready?", 0.1), ("them", "go go go", 0.6),
                                            ("them", "gg", 1.1), ("them", "same time tmrw", 1.6)], title="CREW",
                 hand_key="dan50")


@shot("f20", 0)
def f20_0(ctx, t, d):
    # Sam's last picture, unanswered
    grad(ctx, hexc("33305E"), hexc("4A4680"))
    phone_screen(ctx, t, 640, 80, 640, 900, [("them", "Noah's first match!", 0.1), ("them", "Graduation", 0.5),
                                            ("them", "Miss you man", 0.9)], title="SAM", hand_key="dan50")
    if t > 1.6:
        text(ctx, "Seen", 1240, 940, hexc("7F8AAD"), align="right", face="Fredoka", size=34, bold=False)


@shot("f21", 0)
def f21_0(ctx, t, d):
    # mom on the stairs with the tray, slower now
    wall(ctx, hexc("D8C7A8"), None, 860, stripes=False)
    floor(ctx, hexc("A9805A"), 860)
    stairs(ctx, 300, 860, 9)
    person(ctx, "mom", 330, 860, 0.6, pose="tray", mood="worried", look=(0.6, -0.3), t=t)


@shot("f21", 1)
def f21_1(ctx, t, d):
    wall(ctx, hexc("D8C7A8"), None, 1080, stripes=False)
    rrect(ctx, 1500, 0, 30, 1080, 6)
    fillstroke(ctx, WOOD, 5)
    person(ctx, "mom", 960, 1400, 1.0, pose="tray", mood="worried", look=(0.3, 0.2), t=t)
    caption(ctx, "IT TAKES HER A LONG TIME")


@shot("f22", 0)
def f22_0(ctx, t, d):
    wall(ctx, hexc("7A8A5E"), hexc("85966A"), 1080)
    doorway(ctx, 960, 1080, 560, 1000, lit=False)
    person(ctx, "mom", 960, 1500, 1.25, mood="smile", look=(0.3, 0.1), t=t, talk=True,
           P=dict(P.CAST["mom"], age=80, hair="EDEDED"))


@shot("f23", 0)
def f23_0(ctx, t, d):
    game_room(ctx, t, "mom", sky="night", curtains=1.0, mess=1)
    dan_on_sofa(ctx, t, "dan50", s=0.74, sy=780, mood="flat", look=(0, 0.1), talk=True, sofa_col=hexc("6E8F5A"))


@shot("f24", 0)
def f24_0(ctx, t, d):
    # she stands in the doorway, small; he doesn't look up
    game_room(ctx, t, "mom", sky="night", curtains=1.0, mess=1, posters="door")
    doorway(ctx, 420, 860, 300, 700, lit=False)
    person(ctx, "mom", 420, 860, 0.54, mood="sad", look=(0.6, 0.1), t=t, P=dict(P.CAST["mom"], age=80, hair="EDEDED"))
    dan_on_sofa(ctx, t, "dan50", x=1180, mood="flat", look=(0, 0.1), sofa_col=hexc("6E8F5A"))


# =========================================================================================== 6. SIXTY
@shot("g0", 0)
def g0_0(ctx, t, d):
    # no tray outside the door anymore
    wall(ctx, hexc("C9BCA0"), None, 860, stripes=False)
    floor(ctx, hexc("9E8466"), 860)
    rrect(ctx, 760, 120, 400, 740, 8)
    fillstroke(ctx, hexc("7A5C40"), 8)
    glowc(ctx, 960, 870, 300, GLOW, 0.4)
    ctx.set_dash([16, 12])
    rrect(ctx, 800, 900, 320, 60, 10)
    outline(ctx, 4, 0.5, INK)
    ctx.set_dash([])
    date_card(ctx, t, "2062 · DAN, 60")
    chap(t, d, 6, "SIXTY", hexc("8AB17D"))


@shot("g1", 0)
def g1_0(ctx, t, d):
    # her room: the bed made, her glasses on the nightstand
    wall(ctx, hexc("E8D7E6"), hexc("EFDFEC"), 860)
    floor(ctx, hexc("B89A72"), 860)
    window(ctx, t, 1400, 200, 300, 260, sky="grey", curtains=0.3)
    bed(ctx, 800, 720, 760, hexc("C96E8E"))
    rrect(ctx, 1250, 640, 220, 220, 8)
    fillstroke(ctx, WOOD, 7)


@shot("g1", 1)
def g1_1(ctx, t, d):
    # the glasses, close
    wall(ctx, hexc("E8D7E6"), None, 1080, stripes=False)
    rrect(ctx, 300, 600, 1320, 480, 16)
    fillstroke(ctx, WOOD, 8)
    for side in (-1, 1):
        rrect(ctx, 960 + side * 170 - 140, 470, 280, 180, 60)
        fillstroke(ctx, hexc("DDF3FF"), 10)
    line(ctx, 920, 540, 1000, 540, INK, 10)
    for side in (-1, 1):
        line(ctx, 960 + side * 310, 520, 960 + side * 420, 600, INK, 9)


@shot("g2", 0)
def g2_0(ctx, t, d):
    # the big empty house, one small glow upstairs
    street(ctx, t, "dusk", houses=False)
    house_front(ctx, 960, 900, 1100, 640, hexc("B5A48A"))
    glowc(ctx, 560, 400, 160, GLOW, 0.6)


@shot("g3", 0)
def g3_0(ctx, t, d):
    # the world outside: self-driving pods, very tall trees
    street(ctx, t, "day", houses=False)
    for x in (200, 760, 1500):
        line(ctx, x, 860, x, 140, WOOD2, 46)
        for j in range(8):
            circle(ctx, x + 120 * math.cos(j * 0.8), 160 + 90 * math.sin(j * 1.1), 110, hexc("4E9A5A"), INK, 6)
    k = (t * 0.25) % 1.4
    self_driving_car(ctx, -300 + 2400 * k, 1000, 0.9)
    self_driving_car(ctx, 2200 - 2400 * ((t * 0.18) % 1.3), 1060, 0.9, hexc("FFB3C1"))
    date_card(ctx, t, "2062")


@shot("g3", 1)
def g3_1(ctx, t, d):
    # the pod drives past his window: nobody inside
    street(ctx, t, "day")
    self_driving_car(ctx, 960 + 120 * math.sin(t * 0.6), 1020, 1.6)
    caption(ctx, "NO DRIVER")


@shot("g4", 0)
def g4_0(ctx, t, d):
    # a drone sets the box down on the doorstep
    street(ctx, t, "grey", houses=False)
    house_front(ctx, 960, 920, 900, 620, hexc("B5A48A"))
    y = 300 + 450 * ease_in_out(clamp(t / 2.2))
    drone(ctx, 960, y, 1.0, t, box=t < 2.4)
    if t >= 2.4:
        rrect(ctx, 890, 840, 140, 100, 8)
        fillstroke(ctx, hexc("D9B98A"), 6)


@shot("g4", 1)
def g4_1(ctx, t, d):
    # the box waits on the step; nobody knocks
    wall(ctx, hexc("B5A48A"), None, 1080, stripes=False)
    rrect(ctx, 560, 0, 800, 900, 8)
    fillstroke(ctx, hexc("7A5C40"), 9)
    ctx.rectangle(0, 900, W, 180)
    rgba(ctx, hexc("9AA0A6"))
    ctx.fill()
    line(ctx, 0, 900, W, 900, INK, 7)
    rrect(ctx, 800, 760, 320, 220, 10)
    fillstroke(ctx, hexc("D9B98A"), 7)
    for i in range(3):
        rrect(ctx, 300 + i * 0, 0, 0, 0, 0)


@shot("g5", 0)
def g5_0(ctx, t, d):
    # sixtieth birthday: one candle on a supermarket cupcake, the TV glow
    game_room(ctx, t, "2062", sky="night", curtains=1.0, mess=1)
    sofa(ctx, 960, 720, 700, hexc("8A6E5A"))
    seated(ctx, "dan60", 960, 720, 0.62, pose="phone", mood="flat", look=(0.3, 0.3), t=t)
    rrect(ctx, 1400, 840, 120, 80, 10)
    fillstroke(ctx, hexc("F4A261"), 6)
    line(ctx, 1460, 840, 1460, 790, hexc("FF5FA8"), 8)
    circle(ctx, 1460, 775 + 3 * math.sin(t * 9), 12, hexc("FFE03A"))
    date_card(ctx, t, "DAN, 60")


@shot("g6", 0)
def g6_0(ctx, t, d):
    grad(ctx, hexc("33305E"), hexc("4A4680"))
    phone_screen(ctx, t, 560, 80, 800, 900, [("them", "Happy birthday, old friend. I think about the old days a lot. I hope you're well.", 0.2)],
                 title="SAM", hand_key="dan60")


@shot("g6", 1)
def g6_1(ctx, t, d):
    # Sam, sixty, on his porch
    street(ctx, t, "dusk")
    person(ctx, "sam60", 960, 1140, 0.84, pose="call", mood="smile", look=(0, 0.1), t=t, talk=True)


@shot("g7", 0)
def g7_0(ctx, t, d):
    grad(ctx, hexc("33305E"), hexc("4A4680"))
    phone_screen(ctx, t, 560, 80, 800, 900, [], title="LEO", hand_key="dan60")

    def baby(c, w, h):
        grad(c, hexc("FFE3EC"), hexc("FFF6E5"), 0, h)
        c.save()
        c.translate(w / 2, h * 0.55)
        c.scale(h / 420, h / 420)
        ellipse(c, 0, 110, 170, 100, hexc("FFC8DD"), INK, 6)
        baby_face(c, 0, -10, 120, 0.0, mood="happy", bow=True)
        c.restore()
    photo(ctx, 960, 470, 620, 520, 0.0, baby)


@shot("g8", 0)
def g8_0(ctx, t, d):
    # Leo, thirty-four, holding his daughter
    wall(ctx, hexc("FFF1E6"), hexc("FDE7D9"), 860)
    floor(ctx, hexc("D8C3A5"), 860)
    person(ctx, "leo34", 960, 1080, 0.78, pose="hold_baby", mood="smile", look=(0.2, 0.1), t=t, talk=True)


@shot("g9", 0)
def g9_0(ctx, t, d):
    grad(ctx, hexc("33305E"), hexc("4A4680"))
    phone_screen(ctx, t, 560, 80, 800, 900, [("them", "She has your eyes, Dad.", 0.0), ("me", "thanks", 0.8),
                                            ("me", "soon", 1.4)], title="LEO", hand_key="dan60")


@shot("g9", 1)
def g9_1(ctx, t, d):
    pov(ctx, t, "night", msg="RESUME", key="dan60")


@shot("g10", 0)
def g10_0(ctx, t, d):
    # the calendar pages fly: next week, next month, next update
    grad(ctx, hexc("2A2652"), hexc("1E1A3A"))
    for i, s_ in enumerate(("NEXT WEEK", "NEXT MONTH", "NEXT UPDATE")):
        if t > 0.2 + 0.9 * i:
            k = pop(t, 0.2 + 0.9 * i, 0.4)
            ctx.save()
            ctx.translate(960 + (i - 1) * 520, 520)
            ctx.rotate((i - 1) * 0.08)
            ctx.scale(k, k)
            rrect(ctx, -230, -260, 460, 520, 16)
            fillstroke(ctx, WHITE, 7)
            rrect(ctx, -230, -260, 460, 120, 16)
            fillstroke(ctx, hexc("E63946"), 7)
            text(ctx, s_, 0, 40, INK, align="center", face="Bebas Neue", size=80, bold=False)
            ctx.restore()


# =========================================================================================== 7. EIGHTY
@shot("h0", 0)
def h0_0(ctx, t, d):
    game_room(ctx, t, "2082", sky="night", curtains=1.0, mess=2)
    boxes(ctx, 4, 3)
    dan_on_sofa(ctx, t, "dan80", mood="flat", look=(0, 0.1), sofa_col=hexc("7A6E5A"))
    date_card(ctx, t, "2082 · DAN, 80")
    chap(t, d, 7, "EIGHTY", hexc("9AA0A6"))


@shot("h0", 1)
def h0_1(ctx, t, d):
    # his hands shaking on the buttons
    ctx.rectangle(0, 0, W, H)
    rgba(ctx, hexc("14121E"))
    ctx.fill()
    sh = 4 * math.sin(t * 31)
    P.pov_pad(ctx, 960 + sh, 760, 2.2, skin=SKIN["dan80"], sleeve=hx(P.CAST["dan80"]["shirt"]), t=t, press=int(t * 2) % 2)


@shot("h1", 0)
def h1_0(ctx, t, d):
    pov(ctx, t, "night", msg="SERVER NOTICE", key="dan80")
    rrect(ctx, 420, 230, 1080, 320, 24)
    fillstroke(ctx, hexc("10131C"), 7, 0.95)
    text(ctx, "SERVERS SHUTTING DOWN", 960, 340, hexc("FF6B6B"), align="center", face="Bebas Neue", size=90, bold=False)
    text(ctx, "THANK YOU FOR PLAYING", 960, 450, WHITE, align="center", face="Bebas Neue", size=60, bold=False)


@shot("h1", 1)
def h1_1(ctx, t, d):
    game_room(ctx, t, "2082", sky="night", curtains=1.0, mess=2)
    boxes(ctx, 4, 3)
    dan_on_sofa(ctx, t, "dan80", s=0.74, sy=780, mood="oh", look=(0, 0.1), sofa_col=hexc("7A6E5A"))


@shot("h2", 0)
def h2_0(ctx, t, d):
    pov(ctx, t, "drive", msg="LAST DRIVE", key="dan80")


@shot("h2", 1)
def h2_1(ctx, t, d):
    pov(ctx, t, "chase", msg="LAST HEIST", key="dan80", press=int(t * 3) % 2)


@shot("h3", 0)
def h3_0(ctx, t, d):
    rooftop_game(ctx, t)
    for k, col in enumerate((hexc("3A86FF"), hexc("E63946"), hexc("8338EC"), hexc("FB5607"), hexc("6BCB77"))):
        avatar(ctx, 300 + k * 330, 1000, 0.85, col, ["xVIPERx", "old_dan", "NoSleep", "lil_ace", "VANTA"][k], t)
    date_card(ctx, t, "3:00 AM")


@shot("h3", 1)
def h3_1(ctx, t, d):
    rooftop_game(ctx, t)
    msgs = [("them", "gg everyone", 0.1), ("them", "best years of my life", 0.6), ("them", "bye", 1.1)]
    phone_screen(ctx, t, 560, 80, 800, 760, msgs, title="ROOFTOP CHAT", hand_key="dan80")


@shot("h3", 2)
def h3_2(ctx, t, d):
    # gamertags only: he never knew a real name
    grad(ctx, hexc("10131C"), hexc("1B2A3A"))
    for i, tag in enumerate(("xVIPERx", "NoSleep", "lil_ace", "VANTA", "ghost_7", "K1ng")):
        x = 400 + (i % 3) * 560
        y = 330 + (i // 3) * 320
        rrect(ctx, x - 240, y - 90, 480, 180, 20)
        fillstroke(ctx, hexc("1B2A3A"), 5)
        text(ctx, tag, x, y - 10, hexc("6BFFB0"), align="center", face="Space Mono", size=48, bold=True)
        text(ctx, "REAL NAME: ?", x, y + 55, hexc("7F8AAD"), align="center", face="Bebas Neue", size=44, bold=False)


@shot("h4", 0)
def h4_0(ctx, t, d):
    # dawn: the screen goes black
    ctx.rectangle(0, 0, W, H)
    rgba(ctx, hexc("14121E"))
    ctx.fill()
    k = clamp((t - 0.6) / 1.2)
    if k < 1:
        tv(ctx, t, 120, 70, W - 240, 760, "sunrise")
        ctx.rectangle(120, 70, W - 240, 760)
        rgba(ctx, hexc("0C0D12"), k)
        ctx.fill()
    else:
        tv(ctx, t, 120, 70, W - 240, 760, black=True,
           reflection=lambda: person(ctx, "dan80", 960, 1400, 0.9, mood="oh", look=(0, 0.1), t=t))


@shot("h4", 1)
def h4_1(ctx, t, d):
    def refl():
        person(ctx, "dan80", 960, 1500, 1.0, mood="oh", look=(0, 0.1), t=t)
    ctx.rectangle(0, 0, W, H)
    rgba(ctx, hexc("14121E"))
    ctx.fill()
    tv(ctx, t, 120, 70, W - 240, 900, black=True, reflection=refl)


@shot("h5", 0)
def h5_0(ctx, t, d):
    # the reflection, clearer: white hair, tired eyes
    grad(ctx, hexc("1A1C26"), hexc("0C0D12"))
    person(ctx, "dan80", 960, 1650, 1.3, mood="sad", look=(0, 0.1), t=t)


@shot("h5", 1)
def h5_1(ctx, t, d):
    # alone in a room full of empty boxes
    game_room(ctx, t, "2082", sky="dawn", curtains=1.0, mess=2, light=0.8)
    boxes(ctx, 9, 5)
    dan_on_sofa(ctx, t, "dan80", mood="sad", look=(0, 0.2), sofa_col=hexc("7A6E5A"), pose="sit", glow=False)
    P.pad(ctx, 1280, 940, 0.5, rot=0.3)


@shot("h6", 0)
def h6_0(ctx, t, d):
    game_room(ctx, t, "2082", sky="dawn", curtains=1.0, mess=1, light=1.0)
    dim(ctx, 0.25)
    sofa(ctx, 960, 720, 700, hexc("7A6E5A"))
    seated(ctx, "dan80", 960, 720, 0.62, mood="flat", look=(0, 0.2), t=t)
    caption(ctx, "SILENCE")


@shot("h7", 0)
def h7_0(ctx, t, d):
    grad(ctx, hexc("2A2B38"), hexc("1A1B24"))
    person(ctx, "dan80", 960, 1650, 1.3, mood="worried", look=(0.4, -0.4), t=t)


@shot("h8", 0)
def h8_0(ctx, t, d):
    # memories, one after another: the boy on the sofa
    grad(ctx, hexc("F6D7A7"), hexc("F9E0B8"))
    sofa(ctx, 1110, 820, 600, hexc("E07A5F"))
    person(ctx, "leo1", 600, 1000, 0.95, pose="hand_up_small", mood="grin", look=(0.3, 0.1), t=t)
    dim(ctx, 0.15, hexc("FFE3BF"))


@shot("h8", 1)
def h8_1(ctx, t, d):
    # the bags in the rain
    street(ctx, t, "grey", rain=True)
    person(ctx, "maya24", 960, 1040, 0.66, pose="carrier_bags", mood="sad", look=(0, 0.1), t=t, carry="asleep")
    dim(ctx, 0.15, hexc("A9B2C2"))


@shot("h8", 2)
def h8_2(ctx, t, d):
    # the ball on the stairs; the tree with one line
    wall(ctx, hexc("D8C7A8"), None, 860, stripes=False)
    floor(ctx, hexc("A9805A"), 860)
    stairs(ctx, 300, 860, 9)
    ball_at(ctx, 1000, 860 - 6 * 70 - 50, 50)
    tree_kid(ctx, 1500, 1000, 0.6, t=t, mood="smile")


@shot("h8", 3)
def h8_3(ctx, t, d):
    # two memories side by side: the car pulling away | the tray outside the door
    ctx.save()
    ctx.rectangle(0, 0, W / 2, H)
    ctx.clip()
    ctx.translate(-480, 0)
    street(ctx, t, "day")
    car_back(ctx, 960, 1000, 0.7, hand=0.6)
    ctx.restore()
    ctx.save()
    ctx.rectangle(W / 2, 0, W / 2, H)
    ctx.clip()
    ctx.rectangle(W / 2, 0, W / 2, 860)
    rgba(ctx, hexc("D8C7A8"))
    ctx.fill()
    ctx.rectangle(W / 2, 860, W / 2, 220)
    rgba(ctx, hexc("A9805A"))
    ctx.fill()
    line(ctx, W / 2, 860, W, 860, INK, 7)
    rrect(ctx, 1240, 160, 400, 700, 8)
    fillstroke(ctx, hexc("8C6A4A"), 8)
    P.tray(ctx, 1440, 930, 1.2)
    ctx.restore()
    line(ctx, W / 2, 0, W / 2, H, INK, 10)


@shot("h9", 0)
def h9_0(ctx, t, d):
    game_room(ctx, t, "2082", sky="dawn", curtains=1.0, mess=2, light=1.0)
    boxes(ctx, 6, 5)
    sofa(ctx, 960, 760, 700, hexc("7A6E5A"))
    seated(ctx, "dan80", 960, 760, 0.7, pose="pad", mood="sad", look=(0, 0.1), t=t, talk=True)


@shot("h10", 0)
def h10_0(ctx, t, d):
    # the black screen, the pad on the floor
    ctx.rectangle(0, 0, W, H)
    rgba(ctx, hexc("14121E"))
    ctx.fill()
    tv(ctx, t, 120, 70, W - 240, 760, black=True,
       reflection=lambda: person(ctx, "dan80", 960, 1400, 0.9, mood="sad", look=(0, 0.3), t=t))
    ctx.new_path()                                      # the floor in front of the TV, in the dark
    ctx.rectangle(0, 900, W, H - 900)
    rgba(ctx, hexc("2A2433"))
    ctx.fill()
    line(ctx, 0, 900, W, 900, hexc("0C0B12"), 6)
    ellipse(ctx, 960, 1040, 200, 22, hexc("0C0B12"), a=0.6)          # its shadow
    P.pad(ctx, 960, 980, 0.9)


@shot("h10", 1)
def h10_1(ctx, t, d):
    # nobody left: the empty doorway
    game_room(ctx, t, "2082", sky="dawn", curtains=1.0, mess=2, light=1.0)
    doorway(ctx, 960, 860, 320, 700, lit=False)
    boxes(ctx, 6, 8)


@shot("h11", 0)
def h11_0(ctx, t, d):
    # somewhere a girl with his eyes is growing up: she runs to her dad
    street(ctx, t, "day")
    person(ctx, "leo34", 1260, 1040, 0.66, mood="grin", look=(-0.5, 0.1), t=t)
    walker(ctx, "leo5", t, d, 500, 900, 1040, 0.66, mood="grin", look=(0.5, 0.1), P=dict(P.CAST["leo5"], hair_style="pony", hair_back=True, female=True, iris="3E7BC1", shirt="FFB3C1"))


@shot("h11", 1)
def h11_1(ctx, t, d):
    # her voice, which he has never heard: a sound wave nobody plays
    grad(ctx, hexc("2A2B38"), hexc("1A1B24"))
    for k in range(60):
        h = 20 + 140 * abs(math.sin(k * 0.7)) * abs(math.sin(k * 0.13 + 1))
        rrect(ctx, 360 + k * 20, 540 - h / 2, 12, h, 6)
        rgba(ctx, hexc("7F8AAD"), 0.6)
        ctx.fill()
    circle(ctx, 960, 540, 90, WHITE, INK, 7)
    ctx.new_path()
    ctx.move_to(935, 490); ctx.line_to(1005, 540); ctx.line_to(935, 590); ctx.close_path()
    fillstroke(ctx, INK, 4)


# =========================================================================================== 8. ONE MORE CHANCE
@shot("i0", 0)
def i0_0(ctx, t, d):
    # black, then the keys jingle in the doorway light
    ctx.rectangle(0, 0, W, H)
    rgba(ctx, hexc("0C0D12"))
    ctx.fill()
    k = clamp((t - 0.5) / 1.5)
    ctx.rectangle(820, 200, 280 * k, 700)
    rgba(ctx, hexc("FFE6B0"))
    ctx.fill()
    chap(t, d, 8, "ONE MORE CHANCE", hexc("FFB23F"))


@shot("i1", 0)
def i1_0(ctx, t, d):
    wall(ctx, hexc("5B4B8A"), hexc("67579A"), 1080)
    doorway(ctx, 960, 1080, 560, 1000)
    person(ctx, "maya24", 960, 1300, 1.0, mood="smile", look=(0, 0.1), t=t, talk=True)


@shot("i2", 0)
def i2_0(ctx, t, d):
    game_room(ctx, t, "2026", sky="night", curtains=0.9)
    dan_on_sofa(ctx, t, "dan24", mood="oh", look=(-0.6, 0.1))
    date_card(ctx, t, "NOV 2026")


@shot("i2", 1)
def i2_1(ctx, t, d):
    # the pad warm in his hands, his own young hands
    ctx.rectangle(0, 0, W, H)
    rgba(ctx, hexc("14121E"))
    ctx.fill()
    glowc(ctx, 960, 700, 600, hexc("FF8A3D"), 0.25)
    P.pov_pad(ctx, 960, 760, 2.2, skin=SKIN["dan24"], sleeve=hx(P.CAST["dan24"]["shirt"]), t=t)


@shot("i3", 0)
def i3_0(ctx, t, d):
    pov(ctx, t, "sunrise", msg="LAUNCH NIGHT")


@shot("i4", 0)
def i4_0(ctx, t, d):
    game_room(ctx, t, "2026", sky="night", curtains=0.9, posters="door")
    doorway(ctx, 420, 860, 300, 700)
    person(ctx, "maya24", 420, 860, 0.6, mood="smile", look=(0.6, 0.1), t=t)
    look = (0, 0.1) if t < d * 0.45 else (-0.8, 0.1)
    dan_on_sofa(ctx, t, "dan24", x=1180, mood="flat", look=look)


@shot("i5", 0)
def i5_0(ctx, t, d):
    # the pad goes down on the cushion
    game_room(ctx, t, "2026", sky="night", curtains=0.9)
    sofa(ctx, 960, 720, 620)
    k = ease_in_out(clamp((t - 0.3) / 1.2))
    if k < 1:
        seated(ctx, "dan24", 960, 720, 0.62, pose="pad", mood="flat", look=(-0.4, 0.1), t=t)
    else:
        seated(ctx, "dan24", 960, 720, 0.62, pose="sit", mood="smile", look=(-0.6, 0.1), t=t)
        P.pad(ctx, 1200, 690, 0.5)


@shot("i6", 0)
def i6_0(ctx, t, d):
    # he stands up and goes to her
    game_room(ctx, t, "2026", sky="night", curtains=0.9, posters="door")
    doorway(ctx, 420, 860, 300, 700)
    person(ctx, "maya24", 420, 860, 0.6, mood="grin", look=(0.6, 0.1), t=t)
    sofa(ctx, 1180, 700, 620)
    P.pad(ctx, 1180, 680, 0.5)
    walker(ctx, "dan24", t, d, 1180, 720, 980, 0.62, mood="smile", look=(-0.6, 0.1), talk=t < 1.4)


@shot("i7", 0)
def i7_0(ctx, t, d):
    # out of the door together; the TV still glowing behind them
    street(ctx, t, "night")
    hug(ctx, "maya24", "dan24", 870, 1060, 1040, 0.66, t=t)


@shot("i7", 1)
def i7_1(ctx, t, d):
    # the empty room: the game still there, waiting
    game_room(ctx, t, "2026", sky="night", curtains=0.9, posters="door")
    doorway(ctx, 420, 860, 300, 700, lit=False)
    sofa(ctx, 960, 720, 620)
    P.pad(ctx, 960, 700, 0.5)
    tv_glow(ctx, t, 960, 500, 600, 0.3)


@shot("i7", 2)
def i7_2(ctx, t, d):
    # watch this one next: the yellow arrow points down at the end-screen video (bottom centre)
    grad(ctx, hexc("49D7FF"), hexc("4D7CFE"))
    big(ctx, t, "WATCH THIS ONE NEXT", 960, 300, 130, WHITE, at=0.2)
    y = 520 + 20 * math.sin(t * 4)
    ctx.new_path()
    ctx.move_to(900, y); ctx.line_to(1020, y); ctx.line_to(1020, y + 120); ctx.line_to(1100, y + 120)
    ctx.line_to(960, y + 240); ctx.line_to(820, y + 120); ctx.line_to(900, y + 120); ctx.close_path()
    fillstroke(ctx, hexc("FFE03A"), 9)


@shot("end", 0)
def end_0(ctx, t, d):
    # under the end screen: subscribe, the street at night, centre bottom kept free for the video card
    grad(ctx, hexc("FF5FA8"), hexc("7B3FF2"))
    big(ctx, t, "SUBSCRIBE", 960, 330, 170, WHITE, at=0.2)
    label(ctx, "THE REAL WHY BEHIND YOUR GENERATION", 960, 450, 56, WHITE, face="Bebas Neue", bold=False)
    y = 540 + 16 * math.sin(t * 4)
    ctx.new_path()
    ctx.move_to(920, y); ctx.line_to(1000, y); ctx.line_to(1000, y + 80); ctx.line_to(1060, y + 80)
    ctx.line_to(960, y + 170); ctx.line_to(860, y + 80); ctx.line_to(920, y + 80); ctx.close_path()
    fillstroke(ctx, hexc("FFE03A"), 8)


# ------------------------------------------------------------------------------------------- second designs
@shot("d6", 1)
def d6_1(ctx, t, d):
    # Leo at the gate, looking up the street for his dad
    school_gate(ctx, t)
    person(ctx, "leo5", 700, 1040, 0.56, mood="worried", look=(-0.8, -0.1), t=t)
    other = [dict(P.CAST["sam30"], shirt="6C8EBF", hood="4E6E9E"), dict(P.CAST["anna"], shirt="E9C46A", coat="E9C46A", pants="3A3F4C")]
    for k, x in enumerate((1180, 1460)):
        person(ctx, "sam30" if k == 0 else "anna", x, 1040, 0.56, mood="smile", look=(-0.3, 0.1), t=t, P=other[k])


@shot("e3", 1)
def e3_1(ctx, t, d):
    # his dad nods, hopeful, already thinking about the lake
    kitchen(ctx, t, era="2050")
    person(ctx, "dad", 960, 1400, 1.0, mood="grin", look=(0.3, 0.1), t=t)


@shot("e11", 1)
def e11_1(ctx, t, d):
    game_room(ctx, t, "2042", sky="night", curtains=1.0, mess=2, posters="door")
    doorway(ctx, 420, 860, 300, 700)
    person(ctx, "leo14", 420, 860, 0.6, pose="pad_one", mood="sad", look=(0.6, 0.1), t=t)
    dan_on_sofa(ctx, t, "dan40", x=1180, mood="flat", look=(0, 0.1), talk=True)


@shot("f20", 1)
def f20_1(ctx, t, d):
    # Sam puts his phone away, not angry, just tired
    street(ctx, t, "dusk")
    person(ctx, "sam30", 960, 1140, 0.84, mood="sad", look=(0, 0.3), t=t, P=dict(P.CAST["sam30"], age=48, hair="5A5A5A"))


@shot("f22", 1)
def f22_1(ctx, t, d):
    # she goes down the dark hallway, one hand on the wall
    wall(ctx, hexc("5E6A48"), hexc("66724F"), 860)
    floor(ctx, hexc("7A5A3A"), 860)
    glowc(ctx, 1600, 500, 400, hexc("FFE6B0"), 0.35)
    walker(ctx, "mom", t, d, 900, 1350, 900, 0.56, mood="flat", look=(0.6, 0.1), P=dict(P.CAST["mom"], age=80, hair="EDEDED"))


@shot("g0", 1)
def g0_1(ctx, t, d):
    # the kitchen: her chair pushed in, nobody cooks anymore
    kitchen(ctx, t, era="2062", window_sky="grey")
    chair_front(ctx, 960, 760, WOOD2)
    kitchen_table(ctx, 960, 690, 700, cloth=170)
    caption(ctx, "THE TRAY DOESN'T COME")


@shot("g5", 1)
def g5_1(ctx, t, d):
    # the first notification lights up the dark room
    grad(ctx, hexc("1E1A3A"), hexc("2A2652"))
    rrect(ctx, 460, 380, 1000, 220, 40)
    fillstroke(ctx, WHITE, 8, 0.95)
    circle(ctx, 580, 490, 60, hx("8D5A3B"), INK, 6)
    text(ctx, "SAM", 680, 470, INK, face="Bebas Neue", size=70, bold=False)
    text(ctx, "Happy birthday, old friend...", 680, 540, INK, face="Fredoka", size=44, bold=False)


@shot("g8", 1)
def g8_1(ctx, t, d):
    # the baby girl, close: his eyes
    grad(ctx, hexc("FFE3EC"), hexc("FFF6E5"))
    ellipse(ctx, 960, 960, 400, 230, hexc("FFC8DD"), INK, 8)
    baby_face(ctx, 960, 560, 240, t, mood="happy", bow=True)


@shot("i0", 1)
def i0_1(ctx, t, d):
    # the room is dark; the door opens on the hall light and Maya is there, keys in her hand, coat on
    ctx.rectangle(0, 0, W, H)
    rgba(ctx, hexc("14121E"))
    ctx.fill()
    doorway(ctx, 960, 1000, 420, 900)
    glowc(ctx, 960, 600, 700, hexc("FFE6B0"), 0.25)
    person(ctx, "maya24", 960, 1000, 0.8, mood="smile", look=(0, 0.1), t=t)
