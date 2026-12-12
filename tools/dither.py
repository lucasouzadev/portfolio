"""Gera as versões em dithering das capturas do portfólio.

Por quê: o dithering ordenado (matriz de Bayer) troca os tons da imagem por um
padrão de pontos com poucas cores. Aqui são três tons da identidade (fundo
escuro, lilás e quase branco). Reduzimos a imagem antes e ampliamos sem
suavizar, para os pontos ficarem visíveis, como nas referências.
Rode `python3 tools/dither.py` na raiz do repositório.
"""
import pathlib
from PIL import Image, ImageOps, ImageEnhance

ROOT = pathlib.Path(__file__).resolve().parent.parent / "src" / "dist" / "images"
OUT = ROOT / "dither"

BAYER8 = [
    [0, 48, 12, 60, 3, 51, 15, 63], [32, 16, 44, 28, 35, 19, 47, 31],
    [8, 56, 4, 52, 11, 59, 7, 55], [40, 24, 36, 20, 43, 27, 39, 23],
    [2, 50, 14, 62, 1, 49, 13, 61], [34, 18, 46, 30, 33, 17, 45, 29],
    [10, 58, 6, 54, 9, 57, 5, 53], [42, 26, 38, 22, 41, 25, 37, 21],
]

# Mesmos tons de ponto.css: --paper, --accent e --ink.
PALETTE = ["#121218", "#7c7ef2", "#ececfd"]

JOBS = [
    # (arquivo, largura final, tamanho do ponto, contraste)
    ("dialetto-site.webp", 1200, 3, 1.4),
    ("monologue.png", 1200, 4, 1.6),
    ("sonata.webp", 1200, 3, 1.5),
    ("octa.webp", 1200, 3, 1.5),
    ("cmovee.webp", 1200, 3, 1.4),
    ("bancada.webp", 1200, 3, 1.5),
    ("agent-kit.png", 1200, 3, 1.3),
]


def hex_rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def dither(src, width, cell, contrast):
    im = Image.open(ROOT / src).convert("RGB")
    h = round(width * im.height / im.width)
    small = im.resize((width // cell, h // cell), Image.LANCZOS)
    g = ImageEnhance.Contrast(ImageOps.grayscale(small)).enhance(contrast)
    g = ImageOps.autocontrast(g, cutoff=1)
    steps = len(PALETTE) - 1
    colors = [hex_rgb(c) for c in PALETTE]
    out = Image.new("RGB", g.size)
    px, op = g.load(), out.load()
    for y in range(g.height):
        for x in range(g.width):
            v = px[x, y] / 255 * steps
            base = int(v)
            frac = v - base
            t = (BAYER8[y % 8][x % 8] + 0.5) / 64
            level = min(steps, base + (1 if frac > t else 0))
            op[x, y] = colors[level]
    out = out.resize((g.width * cell, g.height * cell), Image.NEAREST)
    return out.convert("P", palette=Image.ADAPTIVE, colors=len(PALETTE))


def main():
    OUT.mkdir(exist_ok=True)
    for src, w, cell, c in JOBS:
        img = dither(src, w, cell, c)
        name = pathlib.Path(src).stem + ".png"
        img.save(OUT / name, optimize=True)
        print(name, img.size)


if __name__ == "__main__":
    main()
