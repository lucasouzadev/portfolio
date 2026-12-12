"""Gera as imagens em dithering do portfólio.

Por quê: o dithering ordenado (matriz de Bayer) troca os tons da imagem por um
padrão de pontos com só duas cores. Reduzimos a imagem antes e ampliamos sem
suavizar, para os pontos ficarem visíveis. Cada card tem seu par de cores.
Rode `python3 tools/dither.py` na raiz do repositório.
"""
import math
import pathlib
from PIL import Image, ImageOps, ImageEnhance, ImageDraw, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parent.parent / "src" / "dist" / "images"
OUT = ROOT / "dither"

BAYER8 = [
    [0, 48, 12, 60, 3, 51, 15, 63], [32, 16, 44, 28, 35, 19, 47, 31],
    [8, 56, 4, 52, 11, 59, 7, 55], [40, 24, 36, 20, 43, 27, 39, 23],
    [2, 50, 14, 62, 1, 49, 13, 61], [34, 18, 46, 30, 33, 17, 45, 29],
    [10, 58, 6, 54, 9, 57, 5, 53], [42, 26, 38, 22, 41, 25, 37, 21],
]

# (escuro, claro)
PALETTES = {
    "azul": ("#1d2bd8", "#eef0fb"),
    "tinta": ("#18181b", "#ecebe7"),
    "vermelho": ("#d8341b", "#f3e9de"),
    "rosa": ("#2b1252", "#f7dbe7"),
    "verde": ("#0f5132", "#e3f4e8"),
}

# (arquivo de origem, paleta, largura, altura, ponto, contraste, nome de saída)
JOBS = [
    ("dialetto-site.webp", "azul", 960, 960, 3, 1.4, "dialetto.png"),
    ("lucas-avatar.webp", "tinta", 240, 240, 3, 1.3, "avatar.png"),
    ("monologue.png", "rosa", 900, 600, 4, 1.8, "monologue.png"),
    ("sonata.webp", "azul", 900, 600, 3, 1.5, "sonata.png"),
    ("octa.webp", "rosa", 900, 600, 3, 1.5, "octa.png"),
    ("cmovee.webp", "vermelho", 900, 600, 3, 1.4, "cmovee.png"),
    ("bancada.webp", "tinta", 900, 600, 3, 1.5, "bancada.png"),
    ("agent-kit.png", "vermelho", 900, 600, 3, 1.3, "agent-kit.png"),
]


def dither_image(im, palette, width, height, cell, contrast):
    im = ImageOps.fit(im.convert("RGB"), (width, height), centering=(0.5, 0.3))
    small = im.resize((width // cell, height // cell), Image.LANCZOS)
    g = ImageEnhance.Contrast(ImageOps.grayscale(small)).enhance(contrast)
    g = ImageOps.autocontrast(g, cutoff=1)
    px = g.load()
    out = Image.new("1", g.size)
    op = out.load()
    for y in range(g.height):
        for x in range(g.width):
            op[x, y] = 255 if px[x, y] > (BAYER8[y % 8][x % 8] + 0.5) * 4 else 0
    dark, light = PALETTES[palette]
    duo = ImageOps.colorize(out.convert("L"), dark, light)
    duo = duo.resize((g.width * cell, g.height * cell), Image.NEAREST)
    return duo.convert("P", palette=Image.ADAPTIVE, colors=2)


def sphere(size=600):
    """Uma esfera com luz de lado, para o card de Estudos (como o olho da referência)."""
    im = Image.new("L", (size, size), 255)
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
    # pupila
    d.ellipse((cx - r * 0.95, cy - r * 0.55, cx - r * 0.15, cy + r * 0.35), fill=30)
    d.ellipse((cx - r * 0.7, cy - r * 0.35, cx - r * 0.45, cy - r * 0.1), fill=235)
    return im.filter(ImageFilter.GaussianBlur(2)).convert("RGB")


def main():
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*.png"):
        old.unlink()
    for src, pal, w, h, cell, c, name in JOBS:
        img = dither_image(Image.open(ROOT / src), pal, w, h, cell, c)
        img.save(OUT / name, optimize=True)
        print(name, img.size)
    img = dither_image(sphere(), "rosa", 600, 600, 4, 1.1)
    img.save(OUT / "estudos.png", optimize=True)
    print("estudos.png", img.size)


if __name__ == "__main__":
    main()
