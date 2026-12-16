"""Gera as imagens do portfólio em arte ASCII (identidade de dez. 2026).

A regra é a mesma para toda imagem, para a identidade ser coerente:
- a imagem inteira é redesenhada em caracteres, sem a foto por baixo e sem borrão;
- mesma fonte (DejaVu Sans Mono), mesma rampa de caracteres e a mesma grade: 56 colunas
  nas imagens largas e 32 nas quadradas, para os caracteres continuarem legíveis no celular;
- fundo liso escuro, o mesmo tom do site no tema escuro;
- o caractere sai do brilho do ponto (do vazio ao "2", o mais cheio) e a cor sai da
  própria imagem, só clareada quando ficaria escura demais para ler no fundo.

A cor mais comum da imagem é tratada como fundo e vira vazio; a densidade do caractere
mede o quanto cada ponto se afasta dela, com os contornos reforçados. Assim telas claras
e escuras seguem a mesma regra e a interface continua reconhecível. No retrato, o brilho
desenha o rosto melhor que a distância de cor, então ele usa o brilho.

Rode `python3 tools/ascii.py` na raiz do repositório. As imagens saem em
src/dist/images/ascii/.
"""
import math
import pathlib

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

ROOT = pathlib.Path(__file__).resolve().parent.parent / "src" / "dist" / "images"
OUT = ROOT / "ascii"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

COLUMNS = {"wide": 56, "square": 32}  # mesma grade em todas as imagens do mesmo formato
BACKGROUND = (29, 28, 26)     # #1d1c1a, o fundo do site no tema escuro
RAMP = " .e/+*=2"             # do vazio ao mais cheio, a mesma da referência

# (arquivo de origem, recorte em frações (esq., topo, dir., base) ou None, largura, altura, nome de saída)
# Leitura por imagem: "cor" (fundo liso), "brilho" (retrato) e "contorno" (fundo em degradê).
LEITURA = {"avatar.png": "brilho", "agent-kit.png": "contorno"}

JOBS = [
    ("dialetto-site.webp", None, 1200, 800, "dialetto.png"),
    ("lucas-avatar.webp", None, 480, 480, "avatar.png"),
    ("monologue.png", None, 1200, 800, "monologue.png"),
    ("sonata.webp", None, 1200, 800, "sonata.png"),
    ("octa.webp", None, 1200, 800, "octa.png"),
    ("cmovee.webp", None, 1200, 800, "cmovee.png"),
    ("agent-kit.png", None, 1200, 800, "agent-kit.png"),
]


def mean_luma(gray):
    return sum(i * n for i, n in enumerate(gray.histogram())) / (gray.width * gray.height)


def legible(color, level):
    """Clareia a cor até ela aparecer no fundo escuro, sem mudar o tom."""
    r, g, b = color
    luma = 0.299 * r + 0.587 * g + 0.114 * b
    floor = 150 + 95 * level           # caracteres mais cheios ficam mais claros
    if luma >= floor:
        return color
    if luma < 1:
        return (int(floor),) * 3
    k = floor / luma
    return tuple(min(255, int(c * k)) for c in color)


def ascii_image(src, width, height, by="cor"):
    columns = COLUMNS["square" if width == height else "wide"]
    CELL = width // columns
    columns, rows = width // CELL, height // CELL
    base = ImageOps.fit(src.convert("RGB"), (columns * CELL, rows * CELL), Image.LANCZOS, centering=(0.5, 0.4))

    # Média de cada célula.
    small = base.resize((columns, rows), Image.BOX)
    light_screen = mean_luma(ImageOps.grayscale(small)) > 150
    # Cor de fundo: a cor mais comum da imagem (em tons agrupados). O fundo vira vazio e a
    # densidade do caractere mede o quanto cada célula se afasta dele.
    quant = small.quantize(colors=12, method=Image.Quantize.MEDIANCUT)
    counts = quant.getcolors()
    palette = quant.getpalette()
    mode = max(counts)[1]
    bg = tuple(palette[mode * 3:mode * 3 + 3])
    distance = Image.new("L", small.size)
    values = []
    for row in range(rows):
        for col in range(columns):
            r, g, b = small.getpixel((col, row))
            values.append(((r - bg[0]) ** 2 + (g - bg[1]) ** 2 + (b - bg[2]) ** 2) ** 0.5)
    top = sorted(values)[int(len(values) * 0.98)] or 1
    distance.putdata([min(255, int(v / top * 255)) for v in values])
    gray = distance
    if by == "brilho":
        # Retrato: o brilho desenha melhor o rosto; o tom mais comum (o fundo) vira vazio.
        gray = ImageOps.autocontrast(ImageOps.grayscale(small), cutoff=1)
        hist = gray.histogram()
        floor = max(range(256), key=lambda i: hist[i])
        gray = gray.point(lambda v: 0 if v <= floor else int((v - floor) * 255 / max(1, 255 - floor)))
    elif by == "contorno":
        # Fundo em degradê (céu, nuvens): só o que tem borda nítida vira caractere, como texto,
        # ícone e botões. As nuvens são suaves e não têm borda, então somem.
        gray = Image.new("L", small.size, 0)
    # Contornos por célula: realçam texto e bordas da interface.
    detail = ImageOps.grayscale(base.filter(ImageFilter.FIND_EDGES)).resize((columns, rows), Image.BOX)
    # O filtro marca a moldura da própria imagem como borda; a moldura não é desenho, então sai.
    edge = ImageDraw.Draw(detail)
    edge.rectangle((0, 0, columns - 1, rows - 1), outline=0)
    if by == "contorno":
        top = sorted(detail.get_flattened_data())[int(columns * rows * 0.97)] or 1
        detail = detail.point(lambda v: 0 if v < top * 0.18 else min(255, int(v / top * 255 * 1.3)))

    font = ImageFont.truetype(FONT, int(CELL * 1.0))
    out = Image.new("RGB", (columns * CELL, rows * CELL), BACKGROUND)
    draw = ImageDraw.Draw(out)
    for row in range(rows):
        for col in range(columns):
            level = gray.getpixel((col, row)) / 255
            level = min(1.0, level ** 1.1 + detail.getpixel((col, row)) / 255 * 0.9)
            char = RAMP[int(level * (len(RAMP) - 1) + 0.2)]
            if char == " ":
                continue
            color = small.getpixel((col, row))
            if light_screen:
                # Em tela clara a tinta é escura: usa a cor só se tiver tom, senão um claro neutro.
                r, g, b = color
                if max(r, g, b) - min(r, g, b) < 40:
                    color = (225, 223, 218)
            draw.text((col * CELL + CELL / 2, row * CELL + CELL / 2), char, font=font,
                      fill=legible(color, level), anchor="mm")
    return out.resize((width, height), Image.LANCZOS) if out.size != (width, height) else out


def sphere(size=720):
    """Esfera com luz de lado, em rosa, para os Estudos (a mesma arte de antes, agora em ASCII)."""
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


def main():
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*.png"):
        old.unlink()
    for src, box, w, h, name in JOBS:
        source = Image.open(ROOT / src).convert("RGB")
        if box:
            W, H = source.size
            source = source.crop((int(box[0] * W), int(box[1] * H), int(box[2] * W), int(box[3] * H)))
        img = ascii_image(source, w, h, LEITURA.get(name, "cor"))
        img.save(OUT / name, optimize=True)
        print(name, img.size)
    img = ascii_image(sphere(), 720, 720)
    img.save(OUT / "estudos.png", optimize=True)
    print("estudos.png", img.size)


if __name__ == "__main__":
    main()
