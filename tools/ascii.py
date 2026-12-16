"""Gera as imagens em arte ASCII do portfólio (identidade de dez. 2026).

O estilo: a imagem original fica desfocada no fundo e, por cima do que importa
nela, entra uma grade de caracteres de máquina de escrever. O caractere de cada
célula sai do brilho daquele ponto e a cor sai da própria imagem, clareada, com
um brilho leve em volta. Por quê: a foto continua reconhecível (cor e forma),
e os caracteres dão a textura de código que combina com um portfólio de dev.

Rode `python3 tools/ascii.py` na raiz do repositório. As imagens saem em
src/dist/images/ascii/.
"""
import math
import pathlib

from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

ROOT = pathlib.Path(__file__).resolve().parent.parent / "src" / "dist" / "images"
OUT = ROOT / "ascii"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

# Do mais claro para o mais escuro: o ponto quase some, o 2 é o mais "cheio".
RAMP = ".e/+*=2"

# Capturas de tela costumam ser escuras e cinzas; nelas a arte some. Por isso cada
# projeto ganha um degradê de três cores da sua identidade (escuro, meio, claro)
# antes de virar ASCII. Fotos e artes já coloridas ficam com as cores originais.
TINTS = {
    "azul": ("#0a1050", "#2f4cff", "#e9edff"),
    "violeta": ("#140c3a", "#6a5cff", "#efeaff"),
    "rosa": ("#2b1252", "#e0466e", "#fbe3ec"),
    "vermelho": ("#2a0805", "#e2321c", "#f6ece2"),
}

# (arquivo de origem, recorte em frações (esq., topo, dir., base) ou None, largura, altura,
#  colunas, degradê ou None, nome de saída). O recorte fica com a parte da captura que tem
# forma (título, botões, o afinador), porque o resto das telas é fundo liso.
JOBS = [
    ("dialetto-site.webp", (0.12, 0.0, 0.88, 0.62), 1200, 800, 40, "azul", "dialetto.png"),
    ("lucas-avatar.webp", None, 480, 480, 26, None, "avatar.png"),
    ("monologue.png", None, 1200, 800, 44, None, "monologue.png"),
    ("sonata.webp", (0.5, 0.05, 1.0, 1.0), 1200, 800, 40, "violeta", "sonata.png"),
    ("octa.webp", None, 1200, 800, 44, "rosa", "octa.png"),
    ("cmovee.webp", None, 1200, 800, 44, "vermelho", "cmovee.png"),
    ("agent-kit.png", None, 1200, 800, 44, "vermelho", "agent-kit.png"),
]


def tint(im, name):
    dark, mid, light = TINTS[name]
    gray = ImageOps.autocontrast(ImageOps.grayscale(im), cutoff=1)
    # Telas claras viram escuras, para o desenho ficar claro sobre fundo escuro.
    if sum(i * n for i, n in enumerate(gray.histogram())) / (gray.width * gray.height) > 140:
        gray = ImageOps.invert(gray)
    return ImageOps.colorize(gray, dark, light, mid=mid)


def ascii_image(src, width, height, columns, blur=None, threshold=18):
    base = ImageOps.fit(src.convert("RGB"), (width, height), Image.LANCZOS, centering=(0.5, 0.35))
    cell = width / columns
    rows = int(height / cell)

    # Fundo: a mesma imagem bem desfocada e um pouco mais saturada.
    background = base.filter(ImageFilter.GaussianBlur(blur or cell * 0.9))
    background = ImageEnhance.Color(background).enhance(1.25)

    # Onde pôr caracteres: só onde a imagem se destaca do próprio fundo (o "assunto"),
    # medido contra uma versão ainda mais desfocada, como a cor do ambiente.
    small = base.resize((columns, rows), Image.BOX)
    ambient = base.filter(ImageFilter.GaussianBlur(width / 6)).resize((columns, rows), Image.BOX)
    diff = ImageOps.grayscale(ImageChops.difference(small, ambient))
    luma = ImageOps.autocontrast(ImageOps.grayscale(small), cutoff=2)
    edges = ImageOps.grayscale(ImageOps.expand(small, border=2, fill=small.getpixel((0, 0)))
                               .filter(ImageFilter.FIND_EDGES)).crop((2, 2, columns + 2, rows + 2))
    # A borda da grade não conta como contorno (o filtro acha uma "borda" falsa ali).
    edges = ImageOps.expand(edges.crop((1, 1, columns - 1, rows - 1)), border=1, fill=0)

    font = ImageFont.truetype(FONT, int(cell * 0.82))
    glyphs = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(glyphs)
    for row in range(rows):
        for col in range(columns):
            strength = diff.getpixel((col, row)) + edges.getpixel((col, row)) * 0.6
            if strength < threshold:
                continue
            level = luma.getpixel((col, row)) / 255
            char = RAMP[min(len(RAMP) - 1, int(level * len(RAMP)))]
            r, g, b = small.getpixel((col, row))
            mix = 0.5 + 0.25 * level  # clareia a cor do ponto, como na referência
            color = (int(r + (255 - r) * mix), int(g + (255 - g) * mix), int(b + (255 - b) * mix))
            alpha = int(150 + 105 * min(1, strength / 90))
            x = col * cell + cell * 0.5
            y = row * cell + cell * 0.5 + (height - rows * cell) / 2
            draw.text((x, y), char, font=font, fill=color + (alpha,), anchor="mm")

    glow = glyphs.filter(ImageFilter.GaussianBlur(cell * 0.18))
    out = background.convert("RGBA")
    out = Image.alpha_composite(out, glow)
    out = Image.alpha_composite(out, glyphs)
    return out.convert("RGB")


def sphere(size=720):
    """Esfera com luz de lado, em rosa e roxo, para os Estudos (a arte que já existia, agora colorida)."""
    im = Image.new("L", (size, size), 235)
    d = ImageDraw.Draw(im)
    r = size * 0.34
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
    im = im.filter(ImageFilter.GaussianBlur(2))
    return ImageOps.colorize(im, "#2b1252", "#f6c9da", mid="#e0466e")


def main():
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*.png"):
        old.unlink()
    for src, box, w, h, cols, colors, name in JOBS:
        source = Image.open(ROOT / src).convert("RGB")
        if box:
            W, H = source.size
            source = source.crop((int(box[0] * W), int(box[1] * H), int(box[2] * W), int(box[3] * H)))
        if colors:
            source = tint(source, colors)
        img = ascii_image(source, w, h, cols)
        img.save(OUT / name, optimize=True)
        print(name, img.size)
    img = ascii_image(sphere(), 720, 720, 30)
    img.save(OUT / "estudos.png", optimize=True)
    print("estudos.png", img.size)


if __name__ == "__main__":
    main()
