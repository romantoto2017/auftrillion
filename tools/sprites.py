"""Convierte los escudos y logos de fuentes/ en pixel art (assets/). Uso: python3 tools/sprites.py"""
from collections import deque
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance

R = Path(__file__).resolve().parent.parent
SRC, OUT = R / "fuentes", R / "assets"
XS = [34.6, 76, 117.4, 158.6, 199.4, 240.4, 282, 322.6, 364]
YS = [165, 206.4, 247.6, 289, 330.6, 372, 413, 455]
GRID = """nacional juventud penarol liverpool defensor racing boston-river plaza-colonia wanderers
cerro-largo danubio torque cerro progreso miramar-misiones river-plate albion tacuarembo
oriental atenas central-espanol deportivo-maldonado colon rentistas fenix uruguay-montevideo artigas
rampla la-luz cerrito - deportivo-italiano huracan - - paysandu
bella-vista huracan-buceo - bella-italia - - - mar-de-fondo platense
- - - canadian - - - los-halcones salto
alto-peru - academia boca-juniors-mvd deportivo-cem lsm dilio estudiantes-del-plata keguay
- liffa los-gorriones melilla nuevo-casabo paso-de-la-arena real-montevideo rincon -"""


def cutout(im, tol):
    """Fondo transparente: inunda desde los bordes comparando con el vecino (el fondo es un degradé)."""
    im = im.convert("RGBA"); w, h = im.size; p = im.load()
    seen, q = set(), deque()
    for x in range(w): q += [(x, 0), (x, h - 1)]
    for y in range(h): q += [(0, y), (w - 1, y)]
    ref = p[0, 0]
    while q:
        x, y = q.popleft()
        if (x, y) in seen or not (0 <= x < w and 0 <= y < h): continue
        c = p[x, y]
        if max(abs(c[i] - ref[i]) for i in range(3)) > tol: continue
        seen.add((x, y)); q += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
    for xy in seen: p[xy] = (0, 0, 0, 0)
    left = {(x, y) for x in range(w) for y in range(h)} - seen  # borra motas sueltas del JPG
    while left:
        comp, q = set(), [next(iter(left))]
        while q:
            x, y = q.pop()
            if (x, y) not in left: continue
            left.discard((x, y)); comp.add((x, y)); q += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
        if len(comp) < 9:
            for xy in comp: p[xy] = (0, 0, 0, 0)
    return im.crop(im.getbbox())


def pixel(im, size, colors=10):
    w, h = im.size; k = size / max(w, h)
    im = im.resize((max(1, round(w * k)), max(1, round(h * k))), Image.BOX)
    a = im.getchannel("A").point(lambda v: 255 if v > 110 else 0)
    rgb = ImageEnhance.Color(ImageEnhance.Contrast(im.convert("RGB")).enhance(1.2)).enhance(1.25)
    rgb = rgb.quantize(colors, dither=Image.Dither.NONE).convert("RGBA"); rgb.putalpha(a)
    out = Image.new("RGBA", (size, size)); out.paste(rgb, ((size - im.width) // 2, (size - im.height) // 2))
    return out


def marichal(size=44):
    """Cara de Marichal: base muestreada de la foto y rasgos retocados a mano (coordenadas de la foto)."""
    f = Image.open(SRC / "marichal.jpg").convert("RGB")
    f = ImageEnhance.Brightness(f).enhance(1.12)
    head = Image.new("L", f.size)  # recorta el cuello siguiendo la mandíbula
    ImageDraw.Draw(head).polygon([(0, 0), (197, 0), (197, 165), (153, 168), (148, 200), (132, 224), (110, 238),
                                  (84, 238), (62, 224), (48, 200), (42, 168), (0, 165)], fill=255)
    f = f.convert("RGBA"); p = f.load(); h = head.load()
    for x in range(f.width):
        for y in range(f.height):
            if not h[x, y] or min(p[x, y][:3]) > 205 and (y < 110 or x < 20 or x > 178): p[x, y] = (0, 0, 0, 0)
    f = f.crop((12, 0, 188, 240)); k = size / 240
    m = f.resize((round(176 * k), size), Image.BOX)
    al = m.getchannel("A").point(lambda v: 255 if v > 140 else 0)
    m = m.convert("RGB").quantize(14, dither=Image.Dither.NONE).convert("RGBA"); m.putalpha(al)
    d = ImageDraw.Draw(m); X = lambda x: round((x - 12) * k); Y = lambda y: round(y * k)
    hair, dark, white, lip = (38, 24, 22), (20, 14, 16), (250, 246, 240), (196, 104, 92)
    brown = (84, 48, 36)
    d.line([(X(46), Y(106)), (X(58), Y(99)), (X(86), Y(99))], fill=hair)
    d.line([(X(114), Y(99)), (X(140), Y(99)), (X(152), Y(106))], fill=hair)
    for cx in (69, 126):
        x, y = X(cx), Y(117)
        d.line([(x - 2, y - 1), (x + 2, y - 1)], fill=(226, 158, 134))
        d.line([(x - 2, y), (x + 2, y)], fill=white); d.line([(x, y), (x + 1, y)], fill=dark)
    d.line([(X(62), Y(178)), (X(78), Y(168)), (X(98), Y(163)), (X(118), Y(168)), (X(136), Y(178))], fill=brown, width=2)
    d.line([(X(78), Y(178)), (X(118), Y(178))], fill=white)
    d.line([(X(84), Y(184)), (X(112), Y(184))], fill=lip); d.point([(X(74), Y(174)), (X(122), Y(174))], fill=white)
    d.polygon([(X(76), Y(212)), (X(98), Y(203)), (X(120), Y(212)), (X(112), Y(236)), (X(84), Y(236))], fill=brown)
    d.line([(X(84), Y(230)), (X(112), Y(230))], fill=hair)
    out = Image.new("RGBA", (size, size)); out.paste(m, ((size - m.width) // 2, 0), m)
    return out


BLANCA = (58, 44, 44), (255, 252, 244), (232, 224, 210), (184, 170, 156), (52, 40, 40)
DORADA = (92, 48, 8), (255, 232, 120), (255, 190, 30), (214, 140, 10), (112, 62, 8)


def cabra(cara, colores):
    """Cuerpo de cabra mirando a la derecha con la cara de Marichal: dos cuadros de 72x64, uno por paso."""
    out = Image.new("RGBA", (144, 64)); d = ImageDraw.Draw(out)
    borde, luz, pelo, sombra, pezuna = colores
    for f, patas in enumerate(([(8, -2), (15, 2), (35, -2), (42, 2)], [(8, 2), (15, -2), (35, 2), (42, -2)])):
        o = f * 72
        for i, (x, paso) in enumerate(patas):  # las dos de atrás van en sombra
            lejos = i in (1, 2); x += o
            d.polygon([(x - 1, 46), (x + 6, 46), (x + 5 + paso, 60), (x + paso, 60)], fill=sombra if lejos else pelo, outline=borde)
            d.rectangle([x + paso, 59, x + 5 + paso, 63], fill=pezuna)
        d.polygon([(o + 7, 31), (o + 1, 24), (o + 1, 30), (o + 5, 38)], fill=luz, outline=borde)  # colita parada
        d.rounded_rectangle([o + 4, 29, o + 52, 50], 8, fill=pelo, outline=borde)
        d.rectangle([o + 11, 30, o + 40, 33], fill=luz); d.rectangle([o + 8, 32, o + 13, 35], fill=luz)
        d.rectangle([o + 11, 46, o + 45, 49], fill=sombra)
        for x, y in ((14, 38), (21, 42), (27, 37), (18, 47), (9, 42)):  # mechones
            d.line([(o + x, y), (o + x + 1, y + 2)], fill=sombra)
        out.alpha_composite(cara, (o + 28, 0))
    return out


def dorar(im):
    g = im.copy(); p = g.load()
    ramp = [(92, 48, 8), (150, 88, 8), (214, 140, 10), (255, 184, 20), (255, 222, 90), (255, 246, 190)]
    for x in range(g.width):
        for y in range(g.height):
            r, gg, b, a = p[x, y]
            if a: p[x, y] = ramp[min(5, int((r * .3 + gg * .59 + b * .11) / 40))] + (255,)
    return g


if __name__ == "__main__":
    im = Image.open(SRC / "images.jpg").convert("RGB")
    for r, line in enumerate(GRID.split("\n")):
        for c, name in enumerate(line.split()):
            if name == "-": continue
            x, y = XS[c], YS[r]
            pixel(cutout(im.crop((int(x - 19), int(y - 19), int(x + 20), int(y + 20))), 34), 24).save(OUT / f"escudos/{name}.png")
    logos = Image.open(SRC / "auf-logotipos-2023-ig-1.png").convert("RGB")
    for name, box in dict(a=(85, 405, 245, 565), b=(360, 415, 490, 560), c=(610, 425, 745, 556), d=(875, 420, 1005, 555)).items():
        l = logos.crop(box).convert("RGBA"); p = l.load()
        for i in range(l.width):
            for j in range(l.height):
                if min(p[i, j][:3]) > 215: p[i, j] = (0, 0, 0, 0)
        pixel(l.crop(l.getbbox()), 32, 8).save(OUT / f"divisiones/{name}.png")
    for f in (SRC / "libertadores").glob("*.png"):  # escudos vectoriales del paquete football-badges (MIT)
        l = Image.open(f).convert("RGBA"); l = l.crop(l.getbbox())
        if f.stem == "lib":  # solo la copa, sin el texto
            pixel(l.crop((0, 0, l.width, int(l.height * .6))).crop(l.crop((0, 0, l.width, int(l.height * .6))).getbbox()), 32, 8).save(OUT / "divisiones/lib.png")
        else:
            pixel(l, 24, 24).save(OUT / f"escudos/{f.stem}.png")

    m = marichal(); oro = dorar(m)
    m.save(OUT / "marichal.png"); oro.save(OUT / "marichal-dorado.png")
    cabra(m, BLANCA).save(OUT / "cabra.png"); cabra(oro, DORADA).save(OUT / "cabra-dorado.png")
