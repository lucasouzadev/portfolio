"""Ilustração dos estudos: uma esfera rosa com luz de lado.

Gera src/dist/images/estudos.png. Rodar com: python3 -I tools/estudos.py
"""
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps

DIST = Path(__file__).resolve().parent.parent / "src" / "dist"


def sphere(size=720):
    """Esfera com luz de lado, em rosa."""
    im = Image.new("L", (size, size), 0)
    d = ImageDraw.Draw(im)
    r = size * 0.36
    cx, cy = size * 0.5, size * 0.52
    for y in range(size):
        for x in range(size):
            dx, dy = (x - cx) / r, (y - cy) / r
            dist = dx * dx + dy * dy
            if dist <= 1:
                z = math.sqrt(1 - dist)
                light = max(0, -0.55 * dx - 0.45 * dy + 0.7 * z)
                im.putpixel((x, y), int(40 + 215 * light ** 1.4))
    d.ellipse((cx - r * 0.95, cy - r * 0.55, cx - r * 0.15, cy + r * 0.35), fill=30)
    d.ellipse((cx - r * 0.7, cy - r * 0.35, cx - r * 0.45, cy - r * 0.1), fill=235)
    return ImageOps.colorize(im, "#1d1c1a", "#fbe3ec", mid="#e0466e")


if __name__ == "__main__":
    sphere().save(DIST / "images" / "estudos.png", optimize=True)
