"""Gera as versões em dithering (duas cores) das imagens do portfólio.

Por quê: o dithering ordenado (matriz de Bayer) troca tons de cinza por um padrão
de pontos com só duas cores. Reduzimos a imagem antes e ampliamos sem suavizar,
para os pontos ficarem visíveis, como na referência.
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

# Pares de cores: (fundo/escuro, claro). Os mesmos tons ficam no CSS.
PALETTES = {
    "azul": ("#1d2bd8", "#f3f1ec"),
    "preto": ("#0d0d0d", "#e9e7e1"),
    "vermelho": ("#df3a1e", "#f1e6da"),
    "rosa": ("#2b1252", "#f7dbe7"),
    "cinza": ("#d8341b", "#cfccc6"),
}

JOBS = [
    # (arquivo, paleta, tamanho final, tamanho do ponto, contraste, recorte quadrado?)
    ("lucas-avatar.webp", "azul", 480, 3, 1.25, True),
    ("dialetto-site.webp", "preto", 1200, 3, 1.4, False),
    ("monologue.png", "rosa", 1200, 4, 1.8, False),
    ("sonata.webp", "azul", 1200, 3, 1.5, False),
    ("octa.webp", "rosa", 1200, 3, 1.5, False),
    ("cmovee.webp", "cinza", 1200, 3, 1.4, False),
    ("bancada.webp", "preto", 1200, 3, 1.5, False),
    ("agent-kit.png", "vermelho", 1200, 3, 1.3, False),
]


def dither(src, palette, width, cell, contrast, square):
    im = Image.open(ROOT / src).convert("RGB")
    if square:
        s = min(im.size)
        im = ImageOps.fit(im, (s, s))
    h = round(width * im.height / im.width)
    small = im.resize((width // cell, h // cell), Image.LANCZOS)
    g = ImageEnhance.Contrast(ImageOps.grayscale(small)).enhance(contrast)
    g = ImageOps.autocontrast(g, cutoff=1)
    px = g.load()
    out = Image.new("1", g.size)
    op = out.load()
    for y in range(g.height):
        for x in range(g.width):
            t = (BAYER8[y % 8][x % 8] + 0.5) * 4
            op[x, y] = 255 if px[x, y] > t else 0
    dark, light = PALETTES[palette]
    duo = ImageOps.colorize(out.convert("L"), dark, light)
    duo = duo.resize((g.width * cell, g.height * cell), Image.NEAREST)
    return duo.convert("P", palette=Image.ADAPTIVE, colors=2)


# Peças do mosaico do topo: pontos maiores, porque aparecem pequenas na tela
# e pontos finos reduzidos viram um xadrez borrado (moiré).
HERO = [
    ("lucas-avatar.webp", "azul", 480, 4, 1.25, True, "hero-retrato.png"),
    ("monologue.png", "rosa", 720, 6, 1.8, False, "hero-monologue.png"),
    ("cmovee.webp", "cinza", 720, 6, 1.4, False, "hero-cmovee.png"),
    ("dialetto-site.webp", "preto", 960, 6, 1.4, False, "hero-dialetto.png"),
]


def main():
    OUT.mkdir(exist_ok=True)
    for src, pal, w, cell, c, sq, name in HERO:
        img = dither(src, pal, w, cell, c, sq)
        img.save(OUT / name, optimize=True)
        print(name, img.size)
    for src, pal, w, cell, c, sq in JOBS:
        img = dither(src, pal, w, cell, c, sq)
        name = pathlib.Path(src).stem + ".png"
        img.save(OUT / name, optimize=True)
        print(name, img.size, (OUT / name).stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
