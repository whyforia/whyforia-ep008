"""Thumbnails v2 after the niche research (15 Dec 2026, research/thumbnail-research-2026-12-15.md in whyforia-core).
What the winners in 'why gen z' do and our v1 did not: bright saturated background, the accusation in quotes as huge
text (white + one yellow word, thick ink), ONE big face (head ~45% of frame height) with an exaggerated emotion,
one concrete metaphor object drawn large, a dense frame. Same scene, two texts per episode = one-variable A/B test.
Writes thumbnails/v2/*.png (1280x720) + a desktop/phone preview sheet."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
from engine import text, rrect
from kit02 import (Char, INK, WHITE, CORAL, GOLD, MINT, SKYB, ROSE, CREAM, PAPER, hexc, mix, line, fillstroke, rgba,
                   grad, glowc, heart, phone, card, stamp, coin, bill_note)

OUT = os.path.join(os.path.dirname(__file__), "v2")
os.makedirs(OUT, exist_ok=True)
W, H = 1920, 1080
T = 1.7
YEL = hexc("FFE03A")

DAN = Char("dan", seed=1, skin=hexc("F1C9A5"))
MAYA = Char("maya", seed=2, skin=hexc("B07A55"), hair=hexc("7A4528"), hair_style="pony")
ZOE = Char("maya", seed=2, skin=hexc("F1C9A5"), body=hexc("2A9D8F"), hair=hexc("7A4528"), hair_style="pony")


def canvas():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1280, 720)
    c = cairo.Context(s)
    c.scale(1280 / W, 1280 / W)
    return s, c


def ink_text(c, s, x, y, size, col, ink=16, align="center", face="Bebas Neue"):
    # drop shadow, thick ink ring, fill
    for k in range(20):
        a = k * math.pi / 10
        text(c, s, x + 10 + ink * math.cos(a), y + 12 + ink * math.sin(a), hexc("000000"), align=align, face=face, size=size, bold=False)
    for k in range(20):
        a = k * math.pi / 10
        text(c, s, x + ink * math.cos(a), y + ink * math.sin(a), INK, align=align, face=face, size=size, bold=False)
    text(c, s, x, y, col, align=align, face=face, size=size, bold=False)


def quote(c, parts, x, y, size, maxw=1120):
    """parts = [(word, colour), ...] drawn as one centred line, with curly quotes in the first/last colour."""
    from engine import text_width
    words = [p[0] for p in parts]
    ws = [text_width(c, w, "Bebas Neue", size, False) for w in words]
    gap = size * 0.22
    total = sum(ws) + gap * (len(ws) - 1)
    if total > maxw:
        return quote(c, parts, x, y, size * maxw / total, maxw)
    xx = x - total / 2
    for (w, col), wd in zip(parts, ws):
        ink_text(c, w, xx, y, size, col, align="left")
        xx += wd + gap


def big(c, ch, x, y, s, **kw):
    c.save(); c.translate(x, y); c.scale(s, s); ch.draw(c, T, 0, 0, **kw); c.restore()


def drop(c, x, y, r, col=SKYB):
    c.new_path(); c.move_to(x, y - 1.8 * r)
    c.curve_to(x + r * 0.9, y - 0.6 * r, x + r, y + 0.3 * r, x, y + r)
    c.curve_to(x - r, y + 0.3 * r, x - r * 0.9, y - 0.6 * r, x, y - 1.8 * r)
    fillstroke(c, col, max(4, r * 0.18))
    c.new_path(); c.arc(x - r * 0.3, y - 0.2 * r, r * 0.22, 0, 2 * math.pi); rgba(c, WHITE, 0.9); c.fill()


def rays(c, x, y, col, a=0.18, n=18):
    for k in range(n):
        a0 = k * 2 * math.pi / n
        c.new_path(); c.move_to(x, y)
        c.line_to(x + 3000 * math.cos(a0), y + 3000 * math.sin(a0))
        c.line_to(x + 3000 * math.cos(a0 + math.pi / n), y + 3000 * math.sin(a0 + math.pi / n))
        c.close_path(); rgba(c, col, a); c.fill()


def paper_sheet(c, x, y, rot, rej=True, s=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -120, -155, 240, 310, 10); fillstroke(c, PAPER, 6)
    for k in range(6):
        line(c, [(-85, -105 + k * 34), (60 - (k % 3) * 25, -105 + k * 34)], 7, hexc("C9BFA8"))
    if rej:
        c.save(); c.rotate(-0.25)
        rrect(c, -110, -10, 220, 70, 10); c.set_line_width(9); rgba(c, CORAL); c.stroke()
        text(c, "REJECTED", 0, 46, CORAL, align="center", face="Bebas Neue", size=66, bold=False)
        c.restore()
    c.restore()


def save(s, name):
    p = os.path.join(OUT, name); s.write_to_png(p); print("wrote", p); return p


def scene_job(c):
    """ep003: Zoe drowning in REJECTED applications; huge sad face, sweat and a tear."""
    grad(c, hexc("FFD23F"), hexc("FF8A3D"))
    rays(c, 1400, 600, WHITE, 0.12)
    # mountain of rejected applications behind and around her
    import random
    rnd = random.Random(7)
    for k in range(34):
        x = rnd.uniform(900, 1950); y = rnd.uniform(380, 1150) + (x - 900) * -0.05
        paper_sheet(c, x, y, rnd.uniform(-0.6, 0.6), rej=rnd.random() < 0.75, s=rnd.uniform(0.8, 1.15))
    big(c, ZOE, 560, 2650, 3.6, facing=1, action="slump", look=(1, -0.1), mouth="sad", brow="sad", fear=0.9, blush=0.2)
    drop(c, 830, 330, 28, hexc("BDE6FF"))   # sweat
    for (tx, ty, r) in ((520, 830, 24), (515, 915, 18), (735, 830, 24), (740, 915, 18)):
        drop(c, tx, ty, r)                  # tears
    for k, (x, y, r) in enumerate(((1180, 860, 0.12), (1500, 980, -0.15))):
        paper_sheet(c, x, y, r, s=1.25)


def scene_kids(c):
    """ep004: Maya, huge, side-eyeing a baby onesie hung with a giant price tag (LendingTree 2026: $303,418)."""
    grad(c, hexc("7FE3FF"), hexc("3FA7FF"))
    rays(c, 1350, 520, WHITE, 0.13)
    # onesie on a hanger
    cx, cy = 1250, 600
    line(c, [(cx, cy - 330), (cx, cy - 280)], 12, INK)
    c.new_path(); c.arc(cx, cy - 345, 26, math.pi * 0.1, math.pi * 1.2); c.set_line_width(10); rgba(c, INK); c.stroke()
    line(c, [(cx - 230, cy - 200), (cx, cy - 280), (cx + 230, cy - 200)], 12, INK)
    c.new_path()
    c.move_to(cx - 150, cy - 230); c.line_to(cx - 270, cy - 130); c.line_to(cx - 190, cy - 50); c.line_to(cx - 150, cy - 90)
    c.line_to(cx - 150, cy + 150); c.curve_to(cx - 150, cy + 260, cx - 60, cy + 300, cx, cy + 300)
    c.curve_to(cx + 60, cy + 300, cx + 150, cy + 260, cx + 150, cy + 150)
    c.line_to(cx + 150, cy - 90); c.line_to(cx + 190, cy - 50); c.line_to(cx + 270, cy - 130); c.line_to(cx + 150, cy - 230)
    c.curve_to(cx + 80, cy - 180, cx - 80, cy - 180, cx - 150, cy - 230); c.close_path()
    fillstroke(c, hexc("FFF1A8"), 10)
    heart(c, cx, cy + 30, s=1.6, col=ROSE, lw=6)
    for k in (-1, 0, 1):
        c.new_path(); c.arc(cx + k * 40, cy + 230, 11, 0, 2 * math.pi); fillstroke(c, WHITE, 4)
    # price tag on a string
    line(c, [(cx + 150, cy - 60), (cx + 300, cy + 40)], 6, INK)
    c.save(); c.translate(cx + 410, cy + 120); c.rotate(0.22)
    c.new_path(); c.move_to(-150, -60); c.line_to(190, -60); c.line_to(190, 60); c.line_to(-150, 60); c.line_to(-210, 0); c.close_path()
    fillstroke(c, WHITE, 9)
    c.new_path(); c.arc(-160, 0, 12, 0, 2 * math.pi); fillstroke(c, hexc("3FA7FF"), 5)
    text(c, "$303,418", 20, 30, CORAL, align="center", face="Bebas Neue", size=96, bold=False)
    c.restore()
    for k, (x, y) in enumerate(((1700, 300), (1060, 900), (1780, 820))):
        coin(c, x, y, r=46)
    bill_note(c, 1620, 980, s=1.4, rot=-0.2)
    big(c, MAYA, 470, 2650, 3.6, facing=1, action="hold", look=(1, 0.1), mouth="grit", brow="down", fear=0.5, blush=0.2)
    drop(c, 745, 640, 28, hexc("BDE6FF"))


def scene_ai(c):
    """ep005: Dan, huge, blushing at an AI chat full of hearts; Maya small in the back, unimpressed."""
    grad(c, hexc("FF7AC0"), hexc("8A3FFF"))
    rays(c, 1300, 480, WHITE, 0.12)
    big(c, MAYA, 1700, 1200, 1.05, facing=-1, action="hold", look=(-1, 0.2), mouth="flat", brow="down")
    big(c, DAN, 520, 2650, 3.6, facing=1, action="phone", look=(1, 0.2), mouth="grin", blush=1.0, prop=None,
        glow=hexc("FF8FD1"))
    # the AI chat, big
    x, y, rot = 1000, 640, 0.10
    phone(c, x, y, s=1.35, rot=rot, screen=hexc("2A1F55"))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(1.35, 1.35)
    c.new_path(); c.arc(0, -205, 50, 0, 2 * math.pi); fillstroke(c, hexc("FF5FA8"), 7)
    text(c, "AI", 0, -184, WHITE, align="center", face="Bebas Neue", size=66, bold=False)
    for i, t in enumerate(("miss you", "you're perfect", "always here")):
        yy = -105 + i * 95
        rrect(c, -130 if i % 2 == 0 else -100, yy - 38, 240, 70, 24); fillstroke(c, hexc("FF8FD1") if i % 2 == 0 else WHITE, 5)
        text(c, t, -10 if i % 2 == 0 else 20, yy + 10, INK, align="center", face="Fredoka", size=30, bold=True)
    c.restore()
    for k, (hx, hy, sc) in enumerate(((1350, 470, 1.3), (1560, 640, 1.0), (900, 250, 0.9), (1430, 900, 0.8))):
        heart(c, hx, hy, s=sc, col=hexc("FF3D8B") if k % 2 == 0 else WHITE, lw=6)


SETS = [
    ("ep003", scene_job, [("J1_try_harder", [("“JUST", WHITE), ("TRY", WHITE), ("HARDER.”", YEL)]),
                          ("J2_lazy", [("“LAZY.”", YEL)])]),
    ("ep004", scene_kids, [("K1_just_have_kids", [("“JUST", WHITE), ("HAVE", WHITE), ("KIDS!”", YEL)]),
                           ("K2_selfish", [("“SELFISH?”", YEL)])]),
    ("ep005", scene_ai, [("S1_not_real", [("“SHE'S", WHITE), ("NOT", WHITE), ("REAL.”", YEL)]),
                         ("S2_replaced", [("REPLACED", WHITE), ("BY", WHITE), ("AI.", YEL)])]),
]

if __name__ == "__main__":
    only = sys.argv[1:]
    paths = []
    for ep, scene, variants in SETS:
        if only and ep not in only:
            continue
        for name, parts in variants:
            s, c = canvas()
            scene(c)
            size = 230 if len(parts) > 1 else 300
            quote(c, parts, 1330 if ep != "ep005" else 1290, 250 if len(parts) > 1 else 290, size)
            paths.append(save(s, f"{ep}_thumb_{name}.png"))
    cols = 2
    rows = (len(paths) + 1) // 2
    prev = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * 650 + 10 + cols * 330, rows * 370 + 10)
    pc = cairo.Context(prev); pc.set_source_rgb(0.1, 0.1, 0.12); pc.paint()
    for i, p in enumerate(paths):
        im = cairo.ImageSurface.create_from_png(p)
        x = 10 + (i % 2) * 650; y = 10 + (i // 2) * 370
        pc.save(); pc.translate(x, y); pc.scale(0.5, 0.5); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
        px = 10 + cols * 650 + (i % 2) * 330
        pc.save(); pc.translate(px, y); pc.scale(320 / 1280, 320 / 1280); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
    prev.write_to_png(os.path.join(OUT, "v2_preview.png"))
