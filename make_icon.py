"""Generates the app icons in ./icons (run once: python make_icon.py). Needs Pillow."""
import math
from pathlib import Path

from PIL import Image, ImageDraw

SIZE = 512
SCALE = 4  # draw big, then downscale for smooth edges
BG = (30, 41, 59, 255)
ACCENT = (56, 189, 248, 255)
FACE = (248, 250, 252, 255)
DARK = (30, 41, 59, 255)


def draw_timer(draw, cx, cy, r):
    """Stopwatch: button on top, ring, face, 12 ticks and two hands."""
    draw.rounded_rectangle(
        (cx - 0.14 * r, cy - 1.30 * r, cx + 0.14 * r, cy - 1.0 * r), 0.05 * r, fill=ACCENT)
    draw.rounded_rectangle(
        (cx - 0.30 * r, cy - 1.38 * r, cx + 0.30 * r, cy - 1.22 * r), 0.08 * r, fill=ACCENT)
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=ACCENT)
    f = 0.84 * r
    draw.ellipse((cx - f, cy - f, cx + f, cy + f), fill=FACE)
    for i in range(12):
        tick = 0.16 * r if i % 3 == 0 else 0.08 * r
        w = 0.06 * r if i % 3 == 0 else 0.035 * r
        a = math.radians(i * 30)
        x0, y0 = cx + math.sin(a) * (f - 0.08 * r), cy - math.cos(a) * (f - 0.08 * r)
        x1, y1 = cx + math.sin(a) * (f - 0.08 * r - tick), cy - math.cos(a) * (f - 0.08 * r - tick)
        draw.line((x0, y0, x1, y1), fill=DARK, width=int(w))
    w = int(0.075 * r)
    draw.line((cx, cy, cx, cy - 0.52 * r), fill=DARK, width=w)
    draw.line((cx, cy, cx + 0.36 * r, cy + 0.2 * r), fill=ACCENT, width=w)
    d = 0.1 * r
    draw.ellipse((cx - d, cy - d, cx + d, cy + d), fill=DARK)


def canvas(background):
    return Image.new("RGBA", (SIZE * SCALE, SIZE * SCALE), background)


def save(img, path):
    img.resize((SIZE, SIZE), Image.LANCZOS).save(path)


def main():
    out = Path(__file__).parent / "icons"
    out.mkdir(exist_ok=True)
    big = SIZE * SCALE

    icon = canvas((0, 0, 0, 0))
    d = ImageDraw.Draw(icon)
    d.rounded_rectangle((0, 0, big, big), big * 0.22, fill=BG)
    draw_timer(d, big / 2, big * 0.54, big * 0.30)
    save(icon, out / "icon.png")

    # Adaptive icon: Android masks the edges, so keep the art in the central 66%.
    fg = canvas((0, 0, 0, 0))
    draw_timer(ImageDraw.Draw(fg), big / 2, big * 0.54, big * 0.24)
    save(fg, out / "icon_foreground.png")
    save(canvas(BG), out / "icon_background.png")


if __name__ == "__main__":
    main()
