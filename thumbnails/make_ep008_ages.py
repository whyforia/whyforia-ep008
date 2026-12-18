"""ep008 thumbnail: 24 -> 50 -> 80, detailed faces (face08). Owner, 18 Dec 2026: the faces must really look young,
middle-aged and old. Same hoodie cut, same pad, the light gets darker and the mess piles up panel by panel."""
import os, sys, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
import face08 as F
from kit02 import hexc, grad, glowc, INK
from make_v2_research import canvas, ink_text, YEL
from make_ep008_sketch import pizza, can, arrow

WHITE = (1, 1, 1)
SCREEN = hexc("9FE8FF")


def scene(c):
    panels = ((24, "grin", ("4FC3FF", "8A5CFF"), 0), (50, "flat", ("FF8A3D", "FF4FA3"), 3),
              (80, "sad", ("3A2E6E", "1B1530"), 7))
    w = 640
    for i, (age, mood, (top, bot), mess) in enumerate(panels):
        x0 = i * w
        c.save(); c.rectangle(x0, 0, w, 1080); c.clip()
        grad(c, hexc(top), hexc(bot))
        glowc(c, x0 + w, 560, 520, SCREEN, 0.4)
        F.bust(c, x0 + 320, 500, 1.5, age, mood, look=(0.3, 0.6), glow=F.hx("9FE8FF"), pad=False)
        r = random.Random(i)
        for k in range(mess):     # the mess piles up in the bottom corners, never over the pad
            side = 1 if k % 2 else -1
            pizza(c, x0 + 320 + side * r.uniform(220, 300), 1060 - 24 * (k // 2), 0.8, r.uniform(-0.25, 0.25))
        for k in range(mess // 2):
            side = -1 if k % 2 else 1
            can(c, x0 + 320 + side * r.uniform(250, 290), 940 - 30 * k, 0.9, r.uniform(-0.4, 0.4))
        c.restore()
        ink_text(c, str(age), x0 + 320, 150, 150, YEL if i == 2 else WHITE)
    for i in range(1, 3):
        c.set_source_rgb(*INK); c.rectangle(i * w - 8, 0, 16, 1080); c.fill()
        arrow(c, i * w - 70, i * w + 70, 100)
    # one big pad across all three lives
    glowc(c, 960, 1000, 640, (1, 1, 1), 0.35)
    big_pad(c, 960, 975, 2.7)


def big_pad(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path()
    c.move_to(-130, -40); c.curve_to(-60, -66, 60, -66, 130, -40)
    c.curve_to(190, -16, 214, 84, 170, 98); c.curve_to(130, 110, 104, 46, 64, 34); c.line_to(-64, 34)
    c.curve_to(-104, 46, -130, 110, -170, 98); c.curve_to(-214, 84, -190, -16, -130, -40)
    c.close_path(); F.fs(c, (1, 1, 1), 5)
    c.new_path(); c.rectangle(-112, -18, 56, 18); F.fs(c, F.INK, 1.5)
    c.new_path(); c.rectangle(-93, -37, 18, 56); F.fs(c, F.INK, 1.5)
    for (bx, by, col) in ((86, -32, "FF2E4D"), (114, -8, "3A86FF"), (86, 16, "3DDC97"), (58, -8, "FFD23F")):
        c.new_path(); c.arc(bx, by, 13, 0, 6.2832); F.fs(c, F.hx(col), 3)
    for bx in (-36, 36):
        c.new_path(); c.arc(bx, 18, 15, 0, 6.2832); F.fs(c, F.hx("C9CED8"), 3)
    c.restore()


if __name__ == "__main__":
    s, c = canvas(); scene(c)
    out = os.path.join(os.path.dirname(__file__), "sketch", "ep008_thumb_E2_ages_faces.png")
    s.write_to_png(out); print(out)
