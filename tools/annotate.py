"""Draw red boxes, circles, arrows and labels on a screenshot.

Used by Claude Code (feynman-teacher skill) to show where things are in VS Code.

Examples
--------
Take a screenshot (macOS), then mark the title bar:

    screencapture -x screens/full.png
    .venv/bin/python tools/annotate.py screens/full.png screens/01-title-bar.png \
        --crop 0 0 3024 1964 \
        --box 0 0 3024 80 "Title Bar" \
        --arrow 1500 300 1500 85

Coordinates are pixels of the input image (after --crop, of the cropped image).
On a Retina Mac the screenshot is 2x the point size you see.
Several --box / --circle / --arrow / --label options can be combined.
"""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RED = (230, 30, 30)


def font(size):
    for path in ("/System/Library/Fonts/Supplemental/Arial Bold.ttf",
                 "/System/Library/Fonts/Supplemental/Arial.ttf",
                 "/System/Library/Fonts/Helvetica.ttc",
                 "/Library/Fonts/Arial.ttf"):
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def label(draw, x, y, text, size):
    f = font(size)
    pad0 = size // 2
    x, y = max(x, pad0), max(y, pad0)
    l, t, r, b = draw.textbbox((x, y), text, font=f)
    pad = size // 3
    draw.rectangle((l - pad, t - pad, r + pad, b + pad), fill=(255, 255, 255), outline=RED, width=max(3, size // 10))
    draw.text((x, y), text, fill=RED, font=f)


def arrow(draw, x1, y1, x2, y2, width):
    draw.line((x1, y1, x2, y2), fill=RED, width=width)
    import math
    ang = math.atan2(y2 - y1, x2 - x1)
    head = width * 5
    for da in (math.radians(150), math.radians(-150)):
        draw.line((x2, y2, x2 + head * math.cos(ang + da), y2 + head * math.sin(ang + da)), fill=RED, width=width)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("output")
    ap.add_argument("--crop", nargs=4, type=int, metavar=("X1", "Y1", "X2", "Y2"))
    ap.add_argument("--box", nargs=5, action="append", default=[], metavar=("X1", "Y1", "X2", "Y2", "TEXT"),
                    help="red rectangle with a label above it (use '' for no label)")
    ap.add_argument("--circle", nargs=4, action="append", default=[], metavar=("CX", "CY", "R", "TEXT"))
    ap.add_argument("--arrow", nargs=4, action="append", default=[], type=int, metavar=("FROM_X", "FROM_Y", "TO_X", "TO_Y"))
    ap.add_argument("--label", nargs=3, action="append", default=[], metavar=("X", "Y", "TEXT"))
    ap.add_argument("--max-width", type=int, default=1800, help="downscale the result to this width (0 = keep)")
    a = ap.parse_args()

    img = Image.open(a.input).convert("RGB")
    if a.crop:
        img = img.crop(tuple(a.crop))
    d = ImageDraw.Draw(img)
    w = max(4, img.width // 300)
    size = max(22, img.width // 55)

    for x1, y1, x2, y2, text in a.box:
        x1, y1, x2, y2 = map(int, (x1, y1, x2, y2))
        d.rounded_rectangle((x1, y1, x2, y2), radius=w * 3, outline=RED, width=w)
        if text:
            label(d, x1 + w * 4, y1 - size - w * 4 if y1 > size * 2 else y2 + w * 4, text, size)
    for cx, cy, r, text in a.circle:
        cx, cy, r = map(int, (cx, cy, r))
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=RED, width=w)
        if text:
            label(d, cx + r + w * 3, cy - size // 2, text, size)
    for x1, y1, x2, y2 in a.arrow:
        arrow(d, x1, y1, x2, y2, w)
    for x, y, text in a.label:
        label(d, int(x), int(y), text, size)

    if a.max_width and img.width > a.max_width:
        img = img.resize((a.max_width, int(img.height * a.max_width / img.width)))
    Path(a.output).parent.mkdir(parents=True, exist_ok=True)
    img.save(a.output)
    print(a.output)


if __name__ == "__main__":
    main()
