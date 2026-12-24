from h6 import *
from p131 import pot
from p80 import prickly_fruit
from p37 import tomato_fruit


def pit_stem(x, y, a=0, s=1, L=150):
    """Tallo de cactus de 3 aristas con borde ondulado."""
    pts = []
    n = 8
    for k in range(n * 2 + 1):
        t = k / (n * 2)
        pts.append((13 + (4 if k % 2 else 0), -L * t))
    pts2 = [(-px, py) for px, py in pts[::-1]]
    out = path(smooth(tf(pts + [(0, -L - 9)] + pts2, x, y, a, s)), fill='#5f9a4a', stroke=INK, sw=1)
    out += line(*at((3, 0), x, y, a, s), *at((3, -L), x, y, a, s), stroke='#3f6f30', sw=2 * s)
    for k in range(1, n * 2, 2):
        for sd in (-1, 1):
            p = at((sd * 16, -L * k / (n * 2)), x, y, a, s)
            out += circle(*p, 1.6 * s, fill='#c8b080', stroke=INK, sw=0.4)
    return out


def pit_fruit(x, y, s=1, cut=False, col='#e0307a'):
    out = ''
    if cut:
        out += ellipse(x, y, 40 * s, 52 * s, 0, fill=col, stroke=INK, sw=1.2) + ellipse(x, y, 34 * s, 46 * s, 0, fill='#fdfcfa', stroke='none')
        for k in range(70):
            q = math.sqrt((k + 0.5) / 70)
            out += circle(x + 31 * s * q * math.cos(k * 2.4), y + 43 * s * q * math.sin(k * 2.4), 1.5 * s, fill='#22201e', stroke='none')
        return out
    for (dx, dy, a, L) in ((-32, -24, -0.9, 34), (32, -24, 0.9, 34), (-38, 10, -1.5, 30), (38, 10, 1.5, 30), (-16, -46, -0.35, 38), (16, -46, 0.35, 38), (0, -50, 0, 40)):
        out += leaf(x + dx * s, y + dy * s, a, s, L, 8, 'lanceolada', color='#9ac05a', vein='none', petiole=0, sw=0.8)
    out += ellipse(x, y, 40 * s, 52 * s, 0, fill=col, stroke=INK, sw=1.2)
    for (dx, dy, a) in ((-16, 14, -0.5), (16, 12, 0.5), (0, -8, 0), (-20, -14, -0.6), (20, -16, 0.6), (0, 34, 0)):
        out += path(poly(tf([(-9, 6), (0, -18), (9, 6)], x + dx * s, y + dy * s, a, s)), fill='#d8c04a', stroke=INK, sw=0.8)
    return out


def pit_plant(x, y, s=1):
    out = line(x, y - 40 * s, x, y - 160 * s, stroke='#a8845a', sw=9 * s) + pit_stem(x + 2 * s, y - 40 * s, 0, 0.78 * s, 145)
    for (a, k) in ((-2.3, 0.6), (2.3, 0.6), (-1.75, 0.55), (1.75, 0.55), (-2.75, 0.5), (2.75, 0.5)):
        out += pit_stem(x, y - 156 * s, a, k * s, 130)
    return out + pit_fruit(x - 52 * s, y - 92 * s, 0.32 * s) + pit_fruit(x + 54 * s, y - 88 * s, 0.32 * s) + pot(x, y, 0.9 * s)


def pitaia():
    fl = path(poly([(12, 60), (288, 60), (288, 292), (12, 292)]), fill='#22304e', stroke='none') + circle(246, 98, 17, fill='#f4f0d0', stroke='none')
    for k in range(18):
        a = -1.75 + 3.5 * k / 17
        fl += leaf(150, 226, a, 1, 118, 9, 'lanceolada', color='#d8e0a0', vein='none', petiole=0, sw=0.7)
    for k in range(13):
        a = -1.1 + 2.2 * k / 12
        fl += leaf(150, 222, a, 1, 104, 17, 'obovada', color='#ffffff', vein='none', petiole=0, sw=0.8)
    for k in range(30):
        a = -0.8 + 1.6 * k / 29
        fl += line(150, 214, 150 + 60 * math.sin(a), 214 - 60 * math.cos(a), stroke='#f4eec0', sw=0.9) + circle(150 + 60 * math.sin(a), 214 - 60 * math.cos(a), 2.3, fill='#f0d050', stroke='none')
    fl += path(smooth([(136, 226), (164, 226), (160, 284), (140, 284)]), fill='#9ac05a', stroke=INK, sw=1)
    return pack(
        hoja=(pit_stem(150, 280, 0, 1.25, 150) + T(100, '3 aristas', 11, 226, True) + T(116, 'NO tiene hojas', 10.5, 226), 'Tallo', 'Cactus trepador', 'No tiene hojas: son tallos verdes de tres aristas con pinchitos.'),
        flor=(fl, 'Flor', 'Una sola noche', 'Flor blanca enorme que se abre una noche y se cierra con el sol.'),
        tallo=(pit_plant(150, 288, 1.0), 'Planta', 'Atada a un poste', 'Se ata a un poste y los brazos cuelgan desde arriba.'),
        raiz=(circle(112, 160, 40, fill='#f4eec0', stroke=INK, sw=1) + ''.join(circle(112 + 34 * math.sqrt((k + 0.5) / 26) * math.cos(k * 2.4), 160 + 34 * math.sqrt((k + 0.5) / 26) * math.sin(k * 2.4), 3, fill='#f0d050', stroke=INK, sw=0.4) for k in range(26)) + line(140, 146, 246, 92, stroke='#a8784a', sw=8) + path(smooth([(150, 134), (124, 142), (118, 158), (134, 158), (156, 148)]), fill='#6a5a4a', stroke=INK, sw=1) + T(240, 'pincel, de NOCHE', 12, 150, True) + T(260, 'polen de OTRA variedad', 10.5), 'Truco', 'Pincel de noche', 'Lleva polen de una flor a otra variedad con un pincel, de noche.'),
        fruto=(pit_fruit(92, 176, 1.12) + pit_fruit(214, 176, 1.12, True) + T(268, 'pulpa blanca con pipas negras', 10.5), 'Fruto', 'Rosa con escamas', 'Fruto rosa fuerte con escamas verdes y pulpa blanca con pipas negras.'),
        evitar=(ev(pit_fruit(150, 180, 1.2), 'ESCAMAS; sin pelitos', 'Pitahaya', 'se coge con la mano', prickly_fruit(150, 176, 2.7), 'PELITOS que se clavan', 'Higo chumbo', 'nunca sin guantes', 'Pitahaya e higo chumbo', False),
                ['Las dos se comen. El higo chumbo, siempre con guantes y bien cepillado.', 'La de pulpa roja tiñe de rosa la orina: no es sangre.']))


def pin_leaf(x, y, a=0, s=1, L=130, W=8, col='#5f8f5a'):
    out = leaf(x, y, a, s, L, W, 'lineal', color=col, vein='media', pairs=0, petiole=0, sw=0.9)
    for k in range(9):
        for sd in (-1, 1):
            p = at((sd * W * 0.95 * (1 - k / 11), -L * (0.1 + k * 0.09)), x, y, a, s)
            q = at((sd * (W * 0.95 * (1 - k / 11) + 4), -L * (0.1 + k * 0.09) - 3), x, y, a, s)
            out += line(*p, *q, stroke='#a85a3a', sw=0.9 * s)
    return out


def pineapple(x, y, s=1, col='#e8b02a', crown=True):
    """(x,y) = base del fruto."""
    out = ''
    if crown:
        for (a, L) in ((-0.9, 48), (0.9, 48), (-0.55, 62), (0.55, 62), (-0.25, 72), (0.25, 72), (0, 78)):
            out += leaf(x, y - 104 * s, a, s, L, 7, 'lanceolada', color='#5f9a5a', vein='media', pairs=0, petiole=0, sw=0.8)
    out += path(smooth([(x - 28 * s, y - 4 * s), (x - 38 * s, y - 34 * s), (x - 36 * s, y - 78 * s), (x - 20 * s, y - 106 * s), (x + 20 * s, y - 106 * s), (x + 36 * s, y - 78 * s), (x + 38 * s, y - 34 * s), (x + 28 * s, y - 4 * s)]), fill=col, stroke=INK, sw=1.2)
    for r in range(8):
        w = (24, 32, 35, 35, 34, 31, 26, 17)[r]
        n = (3, 4, 5, 4, 5, 4, 3, 2)[r]
        for k in range(n):
            px = x + (k - (n - 1) / 2) * (2 * w / n) * s
            py = y - (12 + r * 12.4) * s
            out += path(poly([(px - 7 * s, py), (px, py - 7 * s), (px + 7 * s, py), (px, py + 7 * s)]), fill=light(col, 0.18), stroke=dark(col, 0.4), sw=0.9) + circle(px, py, 1.4 * s, fill=dark(col, 0.5), stroke='none')
    return out


def pin_plant(x, y, s=1, col='#e8b02a'):
    out = line(x, y - 46 * s, x, y - 92 * s, stroke='#8aa060', sw=8 * s)
    out += pineapple(x, y - 86 * s, 0.62 * s, col)
    for (a, L) in ((-1.45, 118), (1.45, 118), (-1.1, 126), (1.1, 126), (-0.75, 116), (0.75, 116)):
        out += pin_leaf(x, y - 46 * s, a, 0.86 * s, L)
    return out + pot(x, y, 0.95 * s)


def pinya():
    crown = ''.join(leaf(96, 214, a, 1, L, 8, 'lanceolada', color='#5f9a5a', vein='media', pairs=0, petiole=0, sw=0.8) for (a, L) in ((-0.8, 70), (0.8, 70), (-0.45, 88), (0.45, 88), (0, 98))) + path(poly([(86, 214), (106, 214), (103, 236), (89, 236)]), fill='#e8dcb0', stroke=INK, sw=1) + path(poly([(146, 176), (176, 176), (176, 168), (192, 182), (176, 196), (176, 188), (146, 188)]), fill='#c8b890', stroke=INK, sw=0.9)
    crown += ''.join(leaf(238, 192, a, 0.82, L, 8, 'lanceolada', color='#5f9a5a', vein='media', pairs=0, petiole=0, sw=0.8) for (a, L) in ((-0.8, 70), (0.8, 70), (-0.45, 88), (0.45, 88), (0, 98))) + pot(238, 240, 0.82)
    fl = pineapple(150, 280, 1.7, '#c86a7a', False)
    for (dx, dy) in ((-40, 96), (0, 118), (42, 92), (-20, 60), (24, 146)):
        fl += radial_flower(150 + dx, 280 - dy, 13, 3, '#7a5ac8', 'oval', center='#e8e0f0', cr=2.6, sw=0.7)
    return pack(
        hoja=(pin_leaf(150, 286, 0, 1.6, 132, 11) + T(120, 'borde con', 10.5, 226) + T(134, 'PINCHOS', 11, 226, True), 'Hoja', 'Tiesa y con pinchos', 'Hojas largas y tiesas, con pinchos en el borde.'),
        flor=(fl, 'Flor', 'Cien flores juntas', 'Cada escama es una flor lila. Todas juntas hacen una sola piña.'),
        tallo=(pin_plant(150, 288, 1.0), 'Planta', 'Una piña por planta', 'Roseta de hojas con una sola piña en el centro.'),
        raiz=(crown + T(266, 'corta, seca 3 días y planta', 11, 150, True) + T(284, 'fruto en 2–3 años', 10.5), 'Truco', 'De la corona', 'Arranca la corona de una piña madura, sécala 3 días y plántala.'),
        fruto=(pineapple(150, 286, 1.18), 'Fruto', 'Amarilla y con olor', 'Madura cuando amarillea desde abajo y huele.'),
        evitar=(ev(pineapple(150, 262, 1.0), 'AMARILLA; huele', 'Madura', 'se come', pineapple(150, 262, 1.0, '#5f8f48'), 'VERDE; sin olor', 'Verde', 'irrita y purga', 'Piña madura y piña verde'),
                ['La verde da vómitos y diarrea. La madura puede escocer un poco la boca.', 'Labios hinchados o ahogo: 112. Con alergia al látex, prueba con cuidado.']))


def tam_leaf(x, y, a=0, s=1):
    return heart_leaf(x, y, a, s, S=4.2, color='#5f9448', petiole=34, tip=1.2, sw=1)


def tam_fruit(x, y, s=1, col='#c0302a', cut=False, a=0):
    """(x,y) = centro."""
    pts = [(0, -38), (-15, -26), (-21, 0), (-14, 26), (0, 38), (14, 26), (21, 0), (15, -26)]
    out = line(*at((0, -36), x, y, a, s), *at((0, -84), x, y, a, s), stroke='#8a9a4a', sw=2.6 * s) if not cut else ''
    out += path(smooth(tf(pts, x, y, a, s)), fill=col, stroke=INK, sw=1.1)
    if cut:
        out += path(smooth(tf([(px * 0.84, py * 0.88) for px, py in pts], x, y, a, s)), fill='#f0a040', stroke='none') + ''.join(ellipse(*at((sd * 6.4, 0), x, y, a, s), 5.4 * s, 22 * s, a, fill='#8a1a3a', stroke='none') + ''.join(circle(*at((sd * 6.4 + (k % 2) * 4 - 2, -16 + k * 5), x, y, a, s), 1.7 * s, fill='#f4dca0', stroke='none') for k in range(7)) for sd in (-1, 1))
        return out
    return out + ellipse(*at((-8, -10), x, y, a, s), 2.8 * s, 8 * s, a + 0.2, fill='#f0a8a0', stroke='none')


def tam_tree(x, y, s=1, col='#c0302a'):
    out = line(x, y, x, y - 118 * s, stroke='#a8987a', sw=9 * s) + line(x, y - 112 * s, x - 46 * s, y - 160 * s, stroke='#a8987a', sw=5 * s) + line(x, y - 112 * s, x + 46 * s, y - 162 * s, stroke='#a8987a', sw=5 * s)
    for (dx, h, a) in ((-60, 146, -1.3), (-50, 172, -0.5), (-8, 162, -0.2), (18, 160, 0.4), (52, 174, 0.5), (62, 148, 1.3)):
        out += tam_leaf(x + dx * s, y - h * s, a, 0.44 * s)
    for (dx, h) in ((-34, 92), (-18, 78), (18, 84), (36, 94), (2, 96)):
        out += tam_fruit(x + dx * s, y - h * s, 0.42 * s, col)
    return out


def nightshade_orn(x, y, s=1):
    """Cerecillo de Jerusalén: bolitas naranjas y rojas."""
    out = ''
    for (dx, h) in ((-40, 120), (0, 146), (40, 122), (-20, 150), (22, 152)):
        out += curve([(x, y - 46 * s), (x + dx * 0.5 * s, y - 84 * s), (x + dx * s, y - h * s)], '#5a7a3a', 2.6 * s)
    for k in range(18):
        dx = ((k * 37) % 96 - 48)
        h = 72 + (k * 29) % 82
        out += leaf(x + dx * s, y - h * s, ((k % 3) - 1) * 0.9, 0.5 * s, 62, 13, 'lanceolada', color='#3f7a38', pairs=4, petiole=2, sw=0.7)
    for (dx, h, c) in ((-40, 112, '#f08a1e'), (-14, 134, '#e0402a'), (14, 108, '#f08a1e'), (40, 120, '#e0402a'), (0, 90, '#e0402a'), (-28, 86, '#f0b03a'), (30, 88, '#f08a1e')):
        out += circle(x + dx * s, y - h * s, 8.6 * s, fill=c, stroke=INK, sw=0.8) + circle(x + (dx - 3) * s, y - (h + 3) * s, 2 * s, fill='#ffffff', stroke='none')
    return out + pot(x, y, 0.84 * s)


def tamarillo():
    peel = tam_fruit(96, 172, 1.25) + path(poly([(134, 168), (160, 168), (160, 160), (176, 174), (160, 188), (160, 180), (134, 180)]), fill='#c8b890', stroke=INK, sw=0.9) + tam_fruit(218, 172, 1.25, '#f0a040', True) + path(smooth([(196, 224), (186, 246), (204, 254), (222, 242)]), fill='#c0302a', stroke=INK, sw=0.9)
    fl = ''.join(line(150, 270, 150 + dx, dy, stroke='#8a9a4a', sw=2.4) for (dx, dy) in ((-62, 156), (0, 126), (62, 156), (-30, 206), (34, 206))) + ''.join(radial_flower(150 + dx, dy, 32, 5, '#f4c8d4', 'lanceolada', center='#f0d040', cr=7, sw=0.9) for (dx, dy) in ((-62, 156), (0, 126), (62, 156), (-30, 206), (34, 206)))
    return pack(
        hoja=(tam_leaf(150, 240, 0, 1.3) + T(66, 'huele MAL', 11, 230, True), 'Hoja', 'Corazón enorme', 'Hojas enormes con forma de corazón. Huelen mal al frotarlas.'),
        flor=(fl, 'Flor', 'Estrella rosada', 'Racimos de florecitas rosadas de cinco puntas y perfume suave.'),
        tallo=(tam_tree(150, 288, 1.05), 'Planta', 'Arbolito frágil', 'Arbolito de 2 a 3 metros con ramas que se rompen con el viento.'),
        raiz=(peel + T(280, 'escalda y quita la PIEL', 12, 150, True), 'En la cocina', 'Sin piel', 'La piel amarga: escáldalo un minuto y pélalo.'),
        fruto=(tam_fruit(96, 178, 1.6) + tam_fruit(208, 178, 1.6, cut=True) + T(278, 'como un HUEVO rojo', 11, 150, True), 'Fruto', 'Huevo rojo', 'Fruto de 5 a 8 cm con forma de huevo, rojo o naranja, con pepitas oscuras.'),
        evitar=(ev(tam_tree(150, 288, 0.8), 'HUEVO; rabillo largo', 'Tamarillo', 'solo maduro y pelado', nightshade_orn(150, 288, 1.0), 'BOLITA de maceta', 'Cerecillo de Jerusalén', 'TÓXICO', 'Qué evitar: bolitas de maceta'),
                ['Ninguna bolita roja o naranja de una maceta de adorno se come.', 'Ha comido fruto verde o bolitas: 91 562 04 20. Confusión o mucho sueño: 112.']))


SPECS = {'pitaia': pitaia, 'pinya': pinya, 'tamarillo': tamarillo}
