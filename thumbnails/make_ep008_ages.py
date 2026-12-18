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
GTA_TEXT = os.environ.get("GTA_TEXT", "")


def scene(c):
    panels = ((24, "grin", ("4FC3FF", "8A5CFF"), 0), (50, "flat", ("FF8A3D", "FF4FA3"), 3),
              (80, "sad", ("3A2E6E", "1B1530"), 7))
    w = 640
    # 1) the three backgrounds and the dividers
    for i, (age, mood, (top, bot), mess) in enumerate(panels):
        x0 = i * w
        c.save(); c.rectangle(x0, 0, w, 1080); c.clip()
        grad(c, hexc(top), hexc(bot))
        glowc(c, x0 + w, 560, 520, SCREEN, 0.4)
        c.restore()
    for i in range(1, 3):
        c.set_source_rgb(*INK); c.rectangle(i * w - 8, 0, 16, 1080); c.fill()
    # 2) one big pad across all three lives, whole, BEHIND the three men
    glowc(c, 960, 250, 700, (1, 1, 1), 0.3)
    big_pad(c, 960, 250, 3.6)
    # 3) the men in front of it, then the mess, the ages and the arrows
    for i, (age, mood, (top, bot), mess) in enumerate(panels):
        x0 = i * w
        c.save(); c.rectangle(x0, 0, w, 1080); c.clip()
        F.bust(c, x0 + 320, 545, 1.5, age, mood, look=(0.3, 0.6), glow=F.hx("9FE8FF"), pad=False)
        r = random.Random(i)
        for k in range(mess):
            side = 1 if k % 2 else -1
            pizza(c, x0 + 320 + side * r.uniform(230, 290), 1060 - 24 * (k // 2), 0.7, r.uniform(-0.25, 0.25))
        for k in range(mess // 2):
            side = -1 if k % 2 else 1
            can(c, x0 + 320 + side * r.uniform(250, 290), 960 - 30 * k, 0.9, r.uniform(-0.4, 0.4))
        c.restore()
        ink_text(c, str(age), x0 + 320, 150, 150, YEL if i == 2 else WHITE)
    for i in range(1, 3):
        block_arrow(c, i * w, 97, 1.0)
    if GTA_TEXT:   # plain words in our own font: names the topic, no logo, no game lettering
        from make_v2_research import quote
        line = {"1": [("WHAT", WHITE), ("GTA 6", YEL), ("DOES TO YOU", WHITE)],
                "2": [("GTA 6", YEL), ("CHANGES YOU", WHITE)]}[GTA_TEXT]
        quote(c, line, 960, 1045, 170, maxw=1760)


def block_arrow(c, x, y, s):
    """A fat block arrow centred on the divider: drop shadow, dark outline, yellow body, light top edge."""
    pts = [(-110, -34), (30, -34), (30, -78), (120, 0), (30, 78), (30, 34), (-110, 34)]
    def path(dx=0, dy=0):
        c.new_path()
        for k, (px, py) in enumerate(pts):
            (c.move_to if k == 0 else c.line_to)(x + (px + dx) * s, y + (py + dy) * s)
        c.close_path()
    path(8, 10); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
    path(); c.set_line_join(1)
    g = cairo.LinearGradient(0, y - 78 * s, 0, y + 78 * s)
    g.add_color_stop_rgb(0, 1.0, 0.93, 0.35); g.add_color_stop_rgb(1, 1.0, 0.72, 0.1)
    c.set_source(g); c.fill_preserve()
    c.set_source_rgb(*F.INK); c.set_line_width(12 * s); c.stroke()
    c.new_path(); c.move_to(x - 96 * s, y - 20 * s); c.line_to(x + 22 * s, y - 20 * s)
    c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(7 * s); c.set_line_cap(1); c.stroke()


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
    out = os.path.join(os.path.dirname(__file__), "sketch",
                       "ep008_thumb_E2_ages_faces%s.png" % (("_gta" + GTA_TEXT) if GTA_TEXT else ""))
    s.write_to_png(out); print(out)
