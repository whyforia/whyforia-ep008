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
        F.bust(c, x0 + 320, 545, 1.5, age, mood, look=(0.7, 0.15), glow=F.hx("9FE8FF"))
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


if __name__ == "__main__":
    s, c = canvas(); scene(c)
    out = os.path.join(os.path.dirname(__file__), "sketch", "ep008_thumb_E2_ages_faces.png")
    s.write_to_png(out); print(out)
