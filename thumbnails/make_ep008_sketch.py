"""ep008 thumbnail sketches (18 Dec 2026). Topic: GTA 6 and a whole life passing by (owner, 18 Dec).
Research (YouTube 18 Dec, 'gta 6 ruin your life' / 'gta 6 addiction'): what gets clicked is ONE person with a controller
in a wrecked room (Dez2fly 235k: trash, pizza boxes, screen glow), a person glued to the couch with a pad (444k),
one huge word ('ADDICTED' 252k) or a short quote ('I'LL CUT MYSELF IF YOU PLAY' 2.6M); sunset/neon palette.
No game art, no GTA logo, no Rockstar characters: the game is only a glowing screen; 'GTA 6' only as plain text."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
from engine import text, rrect
from kit02 import Char, INK, WHITE, hexc, mix, fillstroke, rgba, grad, glowc, circle
from make_v2_research import canvas, quote, big, rays, YEL, T, ink_text

OUT = os.path.join(os.path.dirname(__file__), "sketch")
os.makedirs(OUT, exist_ok=True)
RED = hexc("FF2E4D")
SCREEN = hexc("9FE8FF")
DAN = Char("dan", seed=1, skin=hexc("F1C9A5"), hair=hexc("6B3E26"), hair_style="quiff")
OLD_DAN = Char("dan", seed=1, skin=hexc("F1C9A5"), hair=hexc("F2F2F2"), hair_style="quiff", wrinkles=True, glasses=True,
               body=hexc("6C7A89"), hood=False)


def sunset(c, top="FF4FA3", bot="FFB23F"):
    grad(c, hexc(top), hexc(bot))
    circle(c, 1500, 640, 260); rgba(c, hexc("FFE36E"), 0.9); c.fill()
    for i in range(6):  # sun stripes
        c.rectangle(1200, 600 + i * 48, 600, 14 + i * 3); rgba(c, hexc(bot), 1); c.fill()
    for (x, h) in ((1150, 620), (1810, 700), (260, 560)):
        palm(c, x, 1080, h)


def palm(c, x, y, h):
    c.save(); rgba(c, hexc("3B1E4A"), 0.95)
    c.move_to(x - 14, y); c.curve_to(x - 10, y - h * 0.5, x + 20, y - h * 0.8, x + 30, y - h); c.line_to(x + 44, y - h)
    c.curve_to(x + 34, y - h * 0.8, x + 6, y - h * 0.5, x + 14, y); c.close_path(); c.fill()
    for a in (-2.6, -2.0, -1.3, -0.6, 0.0, 0.5):
        c.save(); c.translate(x + 36, y - h); c.rotate(a)
        c.move_to(0, 0); c.curve_to(90, -50, 170, -20, 230, 40); c.curve_to(160, 0, 90, -10, 0, 14); c.close_path(); c.fill()
        c.restore()
    c.restore()


def controller(c, x, y, s=1.0, rot=-0.25, skin=None):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.new_path(); c.move_to(-90, -30); c.curve_to(-40, -50, 40, -50, 90, -30)
    c.curve_to(130, -10, 150, 60, 120, 70); c.curve_to(90, 80, 70, 30, 40, 20); c.line_to(-40, 20)
    c.curve_to(-70, 30, -90, 80, -120, 70); c.curve_to(-150, 60, -130, -10, -90, -30); c.close_path()
    fillstroke(c, WHITE, 9)
    rrect(c, -78, -22, 46, 16, 5); fillstroke(c, INK, 3)          # d-pad
    rrect(c, -63, -37, 16, 46, 5); fillstroke(c, INK, 3)
    for dx, dy, col in ((52, -30, RED), (78, -8, hexc("3A86FF")), (52, 14, hexc("3DDC97")), (26, -8, YEL)):
        circle(c, dx, dy, 11); fillstroke(c, col, 4)
    if skin is not None:                                         # thumbs on top: the pad is in his hands
        for hx in (-112, 112):
            circle(c, hx, 34, 30); fillstroke(c, skin, 8)
    c.restore()


def holding(c, ch, x, y, s, pad=0.7, **kw):
    big(c, ch, x, y, s, facing=1, action="hold", **kw)
    glowc(c, x + 150 * s, y - 440 * s, 160 * s, WHITE, 0.35)
    controller(c, x + 150 * s, y - 440 * s, s * pad, rot=-0.12, skin=ch.skin)


def pizza(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -120, -24, 240, 48, 8); fillstroke(c, hexc("E8C48A"), 7)
    text(c, "PIZZA", 0, 14, hexc("C0392B"), align="center", face="Bebas Neue", size=34, bold=False)
    c.restore()


def can(c, x, y, s=1.0, rot=0.0, col="3DDC97"):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -26, -50, 52, 100, 12); fillstroke(c, hexc(col), 6)
    c.rectangle(-26, -10, 52, 16); rgba(c, INK, 1); c.fill()
    c.restore()


def tv_glow(c):
    glowc(c, 1920, 540, 900, SCREEN, 0.55)


def scene_one_more(c):
    sunset(c)
    tv_glow(c)
    for i, (x, y, r) in enumerate(((120, 1010, 0.2), (300, 1040, -0.1), (1260, 1030, 0.15), (1700, 1000, -0.2))):
        pizza(c, x, y, 1.1, r)
    for (x, y, r) in ((200, 950, -0.3), (1380, 960, 0.5), (1560, 1020, 1.3), (60, 900, 0.1)):
        can(c, x, y, 1.2, r)
    holding(c, OLD_DAN, 560, 880 + 448 * 3.1, 3.1, look=(1, 0.2), mouth="flat", brow="sad", glow=SCREEN)
    quote(c, [("“ONE MORE", WHITE), ("MISSION.”", YEL)], 1390, 260, 150)


def scene_split(c):
    c.save(); c.rectangle(0, 0, 960, 1080); c.clip()
    sunset(c, "4FC3FF", "8A5CFF")
    holding(c, DAN, 300, 900 + 448 * 2.5, 2.5, look=(1, 0.2), mouth="grin", glow=SCREEN)
    c.restore()
    c.save(); c.rectangle(960, 0, 960, 1080); c.clip()
    grad(c, hexc("3A3F5C"), hexc("7A2E5A"))
    for (x, y, r) in ((1120, 1030, 0.2), (1760, 1050, -0.1)):
        pizza(c, x, y, 1.0, r)
    holding(c, OLD_DAN, 1260, 900 + 448 * 2.5, 2.5, look=(1, 0.2), mouth="sad", brow="sad", glow=SCREEN)
    c.restore()
    c.set_source_rgb(*INK); c.rectangle(950, 0, 20, 1080); c.fill()
    ink_text(c, "2026", 760, 200, 170, WHITE)
    ink_text(c, "2074", 1720, 200, 170, YEL)


def scene_addicted(c):
    sunset(c, "8A2BE2", "FF4FA3")
    tv_glow(c)
    for (x, y, r) in ((140, 1000, 0.3), (380, 1050, -0.2), (1500, 1020, 0.1)):
        pizza(c, x, y, 1.2, r)
    for (x, y, r) in ((260, 930, 0.4), (1680, 990, -0.6), (1820, 1040, 1.4)):
        can(c, x, y, 1.3, r, "FFB23F")
    holding(c, DAN, 560, 880 + 448 * 3.1, 3.1, look=(1, 0.3), mouth="flat", brow="sad", glow=SCREEN)
    quote(c, [("ADDICTED", WHITE), ("SINCE 2026.", YEL)], 1390, 260, 150)


SETS = [("A_one_more_mission", scene_one_more), ("B_2026_2074", scene_split), ("C_addicted_since", scene_addicted)]




MID_DAN = Char("dan", seed=1, skin=hexc("EBC29E"), hair=hexc("8A8F98"), hair_style="quiff", wrinkles=True, body=hexc("3E6E8E"))


def arrow(c, x0, x1, y, col=YEL):
    c.save()
    c.set_line_width(26); c.set_source_rgb(*INK); c.move_to(x0, y); c.line_to(x1 - 40, y); c.stroke()
    c.set_line_width(14); c.set_source_rgb(*col); c.move_to(x0, y); c.line_to(x1 - 40, y); c.stroke()
    c.move_to(x1, y); c.line_to(x1 - 70, y - 50); c.line_to(x1 - 70, y + 50); c.close_path()
    c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    c.restore()


def scene_half_face(c):
    # one face, split down the middle: young on the left, old on the right, same controller
    x, s = 900, 3.3
    y = 900 + 440 * s
    c.save(); c.rectangle(0, 0, x + 6, 1080); c.clip()
    sunset(c, "4FC3FF", "8A5CFF")
    holding(c, DAN, x, y, s, look=(1, 0.2), mouth="grin", glow=SCREEN)
    c.restore()
    c.save(); c.rectangle(x + 6, 0, 1920, 1080); c.clip()
    sunset(c, "3A3F5C", "7A2E5A")
    for (px, py, r) in ((1500, 1030, 0.2), (1800, 1050, -0.1)):
        pizza(c, px, py, 1.1, r)
    holding(c, OLD_DAN, x, y, s, look=(1, 0.2), mouth="sad", brow="sad", glow=SCREEN)
    c.restore()
    c.set_source_rgb(*INK); c.rectangle(x - 4, 0, 20, 1080); c.fill()
    ink_text(c, "24", 420, 230, 220, WHITE)
    ink_text(c, "80", 1640, 230, 220, YEL)


def scene_ages(c):
    # three panels, the same man in the same pose with the same pad: 24 (bright day), 50 (sunset), 80 (night)
    panels = ((DAN, "24", "grin", None, ("4FC3FF", "8A5CFF"), 0),
              (MID_DAN, "50", "flat", None, ("FF8A3D", "FF4FA3"), 2),
              (OLD_DAN, "80", "sad", "sad", ("3A2E6E", "1B1530"), 5))
    w = 640
    for i, (ch, age, m, br, (top, bot), mess) in enumerate(panels):
        x0 = i * w
        c.save(); c.rectangle(x0, 0, w, 1080); c.clip()
        grad(c, hexc(top), hexc(bot))
        glowc(c, x0 + w, 620, 520, SCREEN, 0.45)
        rnd = __import__("random").Random(i)
        for k in range(mess):
            pizza(c, x0 + rnd.uniform(60, w - 60), 1040 - 26 * (k % 3), 0.9, rnd.uniform(-0.3, 0.3))
        for k in range(mess):
            can(c, x0 + rnd.uniform(40, w - 40), 990 + rnd.uniform(-20, 30), 1.0, rnd.uniform(-1.4, 1.4))
        kw = dict(look=(1, 0.2), mouth=m, glow=SCREEN)
        if br:
            kw["brow"] = br
        holding(c, ch, x0 + 150, 880 + 440 * 2.2, 2.2, pad=0.5, **kw)
        c.restore()
        ink_text(c, age, x0 + 360, 190, 190, YEL if i == 2 else WHITE)
    for i in range(1, 3):
        c.set_source_rgb(*INK); c.rectangle(i * w - 8, 0, 16, 1080); c.fill()
        arrow(c, i * w - 70, i * w + 70, 130)


def scene_reflection(c):
    # young Dan in front of a dark TV: in the glass, the old man he becomes
    grad(c, hexc("8A2BE2"), hexc("FF4FA3"))
    rrect(c, 980, 120, 860, 560, 30); fillstroke(c, hexc("10131C"), 16)
    c.save(); rrect(c, 1000, 140, 820, 520, 22); c.clip()
    grad(c, hexc("1B2130"), hexc("2A3550"))
    c.save(); c.push_group()
    holding(c, OLD_DAN, 1400, 600 + 448 * 2.3, 2.3, look=(-1, 0.2), mouth="sad", brow="sad")
    c.pop_group_to_source(); c.paint_with_alpha(0.75); c.restore()
    c.restore()
    holding(c, DAN, 360, 860 + 440 * 3.0, 3.0, look=(1, -0.2), mouth="grin", glow=SCREEN)
    ink_text(c, "2026", 1180, 1010, 150, WHITE)
    arrow(c, 1320, 1560, 950)
    ink_text(c, "2074", 1720, 1010, 150, YEL)


SETS += [("D_half_face", scene_half_face), ("E_ages", scene_ages), ("F_reflection", scene_reflection)]


if __name__ == "__main__":
    for name, fn in SETS:
        s, c = canvas(); fn(c)
        s.write_to_png(os.path.join(OUT, f"ep008_thumb_{name}.png"))
        print(name)