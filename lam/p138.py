from h6 import *
from p22 import dandelion_head
from p36 import dandelion_plant
from p72 import borage_plant, bristles
from p73 import amaranth_plant


def liver_belly(note):
    body = path(smooth([(96, 88), (204, 88), (212, 150), (232, 206), (204, 262), (96, 262), (68, 206), (88, 150)]), fill='#f0d090', stroke=INK, sw=1.3)
    body += path(smooth([(98, 146), (150, 132), (198, 146), (186, 166), (140, 176), (104, 178)]), fill='#8a3a2a', stroke=INK, sw=1.2) + ellipse(150, 226, 4, 5, 0, fill='#a87848', stroke='none')
    return body + T(74, 'HÍGADO', 12.5, 150, True, DANG) + T(284, note, 11, 150, True, DANG)


def tus_leaf(x, y, a=0, s=1, under=False):
    n = 40
    pts = []
    for k in range(n + 1):
        th = -2.75 + 5.5 * k / n
        r = 62 + (5 if k % 5 == 0 else 0) + 4 * math.cos(th * 2)
        pts.append((r * math.sin(th), -34 - r * math.cos(th)))
    out = line(*at((0, 66), x, y, a, s), *at((0, -24), x, y, a, s), stroke='#a87a5a', sw=4 * s)
    out += path(smooth(tf(pts + [(0, -20)], x, y, a, s), k=0.35), fill='#eef0e6' if under else '#6a9a4c', stroke=INK, sw=1.1)
    for th in (-2.1, -1.4, -0.7, 0, 0.7, 1.4, 2.1):
        out += line(*at((0, -22), x, y, a, s), *at((52 * math.sin(th), -34 - 52 * math.cos(th)), x, y, a, s), stroke='#b0b4a0' if under else '#3f6a2c', sw=1.2 * s)
    return out


def tus_flower(x, y, s=1, h=130):
    out = line(x, y, x, y - h * s, stroke='#c8987a', sw=6 * s)
    for k in range(int(h / 12)):
        yy = y - (6 + k * 12) * s
        sd = (-1) ** k
        out += path(poly([(x, yy + 4 * s), (x + sd * 9 * s, yy - 9 * s), (x, yy - 7 * s)]), fill='#a85a4a', stroke=INK, sw=0.6)
    return out + dandelion_head(x, y - (h + 8) * s, 24 * s)


def tus_plant(x, y, s=1):
    return ''.join(tus_flower(x + dx * s, y, s, h) for (dx, h) in ((-44, 92), (-12, 146), (24, 116), (52, 74)))


def tussilag():
    return pack(
        hoja=(tus_leaf(82, 206, 0, 0.92) + tus_leaf(218, 206, 0, 0.92, True) + T(66, 'arriba', 10.5, 92) + T(66, 'debajo: BLANCA', 11, 212, True), 'Hoja', 'Casco de caballo', 'Hojas grandes con forma de casco, blancas y afelpadas por debajo.'),
        flor=(tus_flower(150, 292, 2.0, 66), 'Flor', 'Amarilla en febrero', 'Flor amarilla como un sol pequeño, a final de invierno.'),
        tallo=(tus_plant(150, 286, 1.12) + T(72, 'flor SIN hojas', 11, 226, True), 'Planta', 'Primero la flor', 'En febrero sale la flor, sin hojas. Las hojas nacen después.'),
        raiz=(root_panel('rizoma', '#c8b088', W=9, base=tus_flower(150, 112, 0.36, 90)) + T(284, 'se extiende muy lejos', 10.5), 'Raíz', 'Rizoma largo', 'Rizomas largos que se extienden mucho bajo tierra.'),
        fruto=(liver_belly('no avisa hasta que es tarde'), 'Peligro', 'El hígado', 'Tomado semanas o meses, cierra las venas del hígado.'),
        evitar=(ev(dandelion_plant(150, 284, 1.1), 'tallo LISO, con leche', 'Diente de león', 'Taraxacum officinale', tus_plant(150, 286, 1.0), 'tallo con ESCAMAS', 'Tusílago', 'daña el HÍGADO', 'Qué evitar: tusílago'),
                ['No lo tomes para la tos: hay plantas seguras, como la malva o el tomillo.', 'Barriga hinchada, piel amarilla o vómitos con sangre: urgencias o 112. Dudas: 91 562 04 20.']))


def ech_flower(x, y, s=1, a=0, col='#4a6ad8'):
    out = path(smooth(tf([(-4, 0), (-6, -16), (-15, -36), (-16, -46), (-6, -50), (2, -44), (10, -54), (17, -46), (13, -34), (6, -16), (4, 0)], x, y, a, s)), fill=col, stroke=INK, sw=0.9)
    for (dx, dy) in ((-7, -62), (0, -66), (7, -68), (13, -62)):
        out += line(*at((dx * 0.4, -38), x, y, a, s), *at((dx, dy), x, y, a, s), stroke='#d04a6a', sw=1.2 * s) + circle(*at((dx, dy), x, y, a, s), 1.8 * s, fill='#8a7ab8', stroke='none')
    return out


def ech_plant(x, y, s=1):
    out = ''
    for a in (-1.35, 1.35, -0.95, 0.95):
        out += leaf(x, y - 6 * s, a, 0.8 * s, 110, 11, 'lanceolada', color='#6a9058', vein='media', pairs=0, petiole=4, sw=0.9, hairs=True)
    out += line(x, y, x, y - 196 * s, stroke='#8aa068', sw=5 * s) + bristles(x, y, x, y - 190 * s, 40, 8 * s)
    for k in range(16):
        sd = (-1) ** k
        h = 62 + k * 9
        out += leaf(x, y - h * s, sd * 1.1, 0.34 * s, 90, 10, 'lanceolada', color='#6a9058', vein='media', pairs=0, petiole=2, sw=0.6)
        out += ech_flower(x + sd * 6 * s, y - (h + 2) * s, 0.42 * s, sd * 0.85, '#d86a9a' if k % 5 == 4 else '#4a6ad8')
    return out + ech_flower(x, y - 196 * s, 0.4 * s, 0, '#d86a9a')


def llengua_bou():
    hairs = path(poly([(20, 236), (280, 236), (280, 270), (20, 270)]), fill='#8aa068', stroke=INK, sw=1.1) + ''.join(ellipse(40 + k * 37, 236, 9, 6, 0, fill='#5a2a3a', stroke=INK, sw=0.8) + path(poly([(35 + k * 37, 234), (40 + k * 37 + (k % 3 - 1) * 9, 118 + (k % 2) * 26), (45 + k * 37, 234)]), fill='#eef2e6', stroke=INK, sw=0.9) for k in range(7))
    snake = path(smooth([(150, 108), (188, 132), (190, 176), (172, 214), (150, 236), (128, 214), (110, 176), (112, 132)]), fill='#8a7a5a', stroke=INK, sw=1.3) + circle(130, 156, 6, fill=INK, stroke='none') + circle(170, 156, 6, fill=INK, stroke='none') + ''.join(circle(120 + (k % 5) * 15, 178 + (k // 5) * 14, 2.6, fill='#5a4a30', stroke='none') for k in range(12))
    return pack(
        hoja=(leaf(150, 278, 0, 1.75, 118, 14, 'lanceolada', color='#6a9058', vein='media', pairs=0, petiole=6, hairs=True) + T(290, 'ESTRECHA y áspera', 11, 226, True), 'Hoja', 'Estrecha y áspera', 'Hojas estrechas y ásperas, con un solo nervio. El primer año, en roseta.'),
        flor=(ech_flower(110, 248, 2.4) + ech_flower(222, 240, 1.6, 0.1, '#d86a9a') + T(276, 'EMBUDO; estambres fuera', 11.5, 150, True), 'Flor', 'Embudo azul', 'Flor en embudo, rosa al abrirse y azul después, con estambres que asoman.'),
        tallo=(ech_plant(150, 288, 1.0), 'Planta', 'Espiga de 30 a 90 cm', 'Espiga alta y peluda llena de flores azules.'),
        raiz=(hairs + T(72, 'pelos que se CLAVAN', 12, 150, True, DANG) + T(290, 'con un punto oscuro en la base', 10.5), 'Pelos', 'Pinchan', 'Pelos duros con un punto oscuro en la base. Se clavan en la piel.'),
        fruto=(snake + T(262, 'como cabeza de víbora', 11), 'Fruto', 'Cabeza de víbora', 'La semilla parece la cabeza de una víbora: de ahí el nombre.'),
        evitar=(ev(borage_plant(150, 288, 1.0), 'ESTRELLA; hoja ancha', 'Borraja', 'Borago officinalis', ech_plant(150, 288, 0.94), 'EMBUDO; hoja estrecha', 'Viborera', 'daña el HÍGADO', 'Qué evitar: viborera por borraja'),
                ['Mira la flor: estrella de 5 puntas con cono negro, borraja. Embudo, viborera.', 'Una vez no suele pasar nada: 91 562 04 20. Tomada muchos días, pide análisis del hígado.']))


def scorpion(x, y, s=1, a=0, sd=1):
    """Cima enrollada con dos filas de flores."""
    pts = []
    for k in range(44):
        t = k / 43
        th = t * 6.2 if t > 0.42 else 0
        if t <= 0.42:
            pts.append((0, -150 * t))
        else:
            u = (t - 0.42) / 0.58
            r = 25 * (1 - 0.72 * u)
            ang = math.pi - u * 7.2
            pts.append((sd * (25 + r * math.cos(ang)), -63 - r * math.sin(ang)))
    P = tf(pts, x, y, a, s)
    out = path(smooth(P, False), stroke='#8aa070', sw=3.4 * s)
    for k in range(4, 24, 2):
        px, py = P[k]
        out += radial_flower(px - sd * 7 * s, py, 6.4 * s, 5, '#ffffff', 'ancho', center='#e8d870', cr=1.6 * s, sw=0.6)
    for k in range(25, 43, 2):
        out += circle(P[k][0], P[k][1], 3 * s, fill='#c8d4b0', stroke=INK, sw=0.5)
    return out


def hel_lf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 76, 27, 'ovada', color='#9ab088', pairs=5, petiole=22, sw=0.9, hairs=True)


def hel_plant(x, y, s=1):
    out = ''
    for (dx, h) in ((-46, 84), (0, 118), (46, 88)):
        out += curve([(x, y), (x + dx * 0.4 * s, y - h * 0.5 * s), (x + dx * s, y - h * s)], '#8aa070', 3.6 * s)
    for (px, py, a) in ((-14, 34, -1.2), (14, 34, 1.2), (-32, 64, -1.1), (34, 66, 1.1), (0, 66, -0.8), (0, 84, 0.8), (-44, 80, -0.4), (46, 84, 0.4)):
        out += hel_lf(*at((0, -12), x + px * s, y - py * s, a, s), a, 0.56 * s)
    return out + scorpion(x - 46 * s, y - 84 * s, 0.72 * s, -0.25, -1) + scorpion(x, y - 116 * s, 0.85 * s, 0, 1) + scorpion(x + 46 * s, y - 88 * s, 0.72 * s, 0.25, 1)


def heliotropi():
    basket = hel_plant(222, 224, 0.62) + amaranth_plant(82, 224, 0.72, False) + path(smooth([(30, 206), (270, 206), (246, 268), (54, 268)], k=0.2), fill='#c89a5a', stroke=INK, sw=1.3) + ''.join(line(44 + k * 24, 208, 56 + k * 21, 266, stroke='#8a6430', sw=1) for k in range(10))
    return pack(
        hoja=(hel_lf(150, 240, 0, 1.9) + T(290, 'gris y suave de pelos', 10.5), 'Hoja', 'Ovalada y gris', 'Hojas ovaladas, gris verdosas y suaves de pelos, con rabillo largo.'),
        flor=(scorpion(116, 290, 2.1, 0, 1) + T(72, 'cola de ESCORPIÓN', 11.5, 222, True), 'Flor', 'Cola de escorpión', 'Florecitas blancas en dos filas, en una espiga que se enrolla.'),
        tallo=(hel_plant(150, 284, 1.08), 'Planta', 'Mata de 10 a 40 cm', 'Mata baja y gris que crece en verano entre las verduras.'),
        raiz=(basket + T(290, 'se cuela en la CESTA', 12, 150, True, DANG), 'En el huerto', 'Entre las verduras', 'Se cuela al recoger verduras de verano. Revisa el manojo.'),
        fruto=(liver_belly('daño que no se cura'), 'Peligro', 'El hígado', 'De las plantas más dañinas para el hígado, y no avisa.'),
        evitar=(ev(amaranth_plant(150, 286, 0.98, False), 'espiga RECTA y verde', 'Bledo', 'Amaranthus', hel_plant(150, 286, 0.98), 'ENROLLADA; gris', 'Heliotropo', 'MUY TÓXICO', 'Qué evitar: heliotropo por bledo'),
                ['Hoja gris y peluda con espiga enrollada: fuera de la cesta.', 'Se ha comido: 91 562 04 20 y análisis, aunque esté bien. Barriga hinchada o piel amarilla: 112.']))


SPECS = {'tussilag': tussilag, 'llengua-bou': llengua_bou, 'heliotropi': heliotropi}
