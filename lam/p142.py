from h6 import *
from p60 import citrus_fruit, lemon_leaf, lemon_flower
from p131 import pot
from p140 import nightshade_orn
from p141 import white5


def nas_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 84, 29, 'ovada', 'aserrado', teeth=20, tooth=2.2, color='#4f8a3f', pairs=6, petiole=22, sw=0.9)


def nas_fruit(x, y, r=40, cut=False):
    out = line(x, y - r * 0.8, x + r * 0.12, y - r * 1.4, stroke='#8a6a3a', sw=r * 0.08)
    out += ellipse(x, y, r * 1.06, r * 0.96, 0, fill='#d8b050', stroke=INK, sw=1.2)
    if cut:
        out += ellipse(x, y, r * 0.98, r * 0.88, 0, fill='#fbf8ea', stroke='none')
        for k in range(5):
            a = k * 1.2566
            out += ellipse(x + r * 0.26 * math.sin(a), y - r * 0.26 * math.cos(a), r * 0.085, r * 0.16, a, fill='#5a3a1e', stroke=INK, sw=0.5)
        return out
    for k in range(46):
        q = r * 0.9 * math.sqrt((k + 0.5) / 46)
        out += circle(x + q * 1.04 * math.cos(k * 2.4), y + q * 0.94 * math.sin(k * 2.4), r * 0.032, fill='#f8ecc0', stroke='none')
    return out


def pear_fruit(x, y, s=1):
    return line(x, y - 58 * s, x + 6 * s, y - 80 * s, stroke='#8a6a3a', sw=3.4 * s) + path(smooth([(x, y - 62 * s), (x - 14 * s, y - 46 * s), (x - 20 * s, y - 14 * s), (x - 38 * s, y + 16 * s), (x - 24 * s, y + 46 * s), (x, y + 50 * s), (x + 24 * s, y + 46 * s), (x + 38 * s, y + 16 * s), (x + 20 * s, y - 14 * s), (x + 14 * s, y - 46 * s)]), fill='#b8c04a', stroke=INK, sw=1.2) + ellipse(x - 14 * s, y + 8 * s, 5 * s, 12 * s, 0.3, fill='#e0e4a0', stroke='none')


def nashi():
    fl = ''.join(line(150, 278, 150 + dx, dy, stroke='#8a9a5a', sw=2.4) for (dx, dy) in ((-74, 152), (0, 112), (74, 152), (-38, 214), (40, 214))) + ''.join(white5(150 + dx, dy, 40, 'ancho', '#b03a5a') for (dx, dy) in ((-74, 152), (0, 112), (74, 152), (-38, 214), (40, 214)))
    thin = curve([(20, 110), (150, 96), (280, 110)], '#8a6a4a', 7) + ''.join(line(px, 104, px, 138, stroke='#8a6a3a', sw=2) + nas_fruit(px, 156, 19) for px in (60, 236)) + ''.join(line(px, 102, px, 130, stroke='#8a6a3a', sw=1.6) + nas_fruit(px, 142, 11) + line(px - 15, 126, px + 15, 158, stroke=DANG, sw=3) + line(px + 15, 126, px - 15, 158, stroke=DANG, sw=3) for px in (116, 180)) + line(60, 206, 236, 206, stroke=INK, sw=1.4) + line(60, 200, 60, 212, stroke=INK, sw=1.4) + line(236, 200, 236, 212, stroke=INK, sw=1.4) + T(228, 'uno cada 15 cm', 12, 150, True) + T(248, 'en mayo', 10.5)
    tree = line(150, 290, 150, 180, stroke='#8a7a68', sw=14)
    for k in range(80):
        q = math.sqrt(((k * 13) % 80 + 0.5) / 80)
        tree += leaf(150 + 98 * q * math.cos(k * 2.4), 152 + 72 * q * math.sin(k * 2.4), k * 1.7, 0.5, 52, 17, 'ovada', color=('#4f8a3f', '#5f9a4a', '#3f7a34')[k % 3], sw=0.6, petiole=3)
    tree += ''.join(nas_fruit(150 + 78 * math.sqrt((k + 0.6) / 9) * math.cos(k * 2.4 + 1), 156 + 54 * math.sqrt((k + 0.6) / 9) * math.sin(k * 2.4 + 1), 10) for k in range(9))
    return pack(
        hoja=(nas_leaf(150, 244, 0, 1.85), 'Hoja', 'Dientes finos', 'Hojas ovaladas en punta con dientes finos y largos. Naranjas en otoño.'),
        flor=(fl, 'Flor', 'Blanca, en marzo', 'Ramilletes de flores blancas con puntitos rojos, en marzo y abril.'),
        tallo=(tree, 'Planta', 'Como un peral', 'Árbol de 3 a 5 metros, parecido al peral.'),
        raiz=(thin, 'Truco', 'Aclara en mayo', 'Quita frutitos en mayo y deja uno cada 15 centímetros.'),
        fruto=(nas_fruit(88, 178, 48) + nas_fruit(212, 178, 48, True) + T(270, 'PUNTITOS; crujiente y jugoso', 11), 'Fruto', 'Manzana con sabor a pera', 'Fruto redondo y dorado con puntitos, crujiente y muy jugoso.'),
        evitar=(ev(nas_fruit(150, 180, 52), 'REDONDO; crujiente', 'Nashi', 'cómelo recién cogido', pear_fruit(150, 184, 1.12), 'con CUELLO; madura en casa', 'Pera', 'también se come', 'Nashi y pera', False, True),
                ['Las dos se comen. Las pipas no se mastican.', 'El nashi no madura en casa: cógelo dorado.']))


def kum_fruit(x, y, s=1, cut=False, a=0):
    out = ellipse(x, y, 15 * s, 22 * s, a, fill='#f08a1e', stroke=INK, sw=1)
    if cut:
        return out + ellipse(x, y, 11 * s, 17.5 * s, a, fill='#fce0a0', stroke='none') + ''.join(line(x, y, x + 11 * s * math.sin(k * 1.0472), y - 17 * s * math.cos(k * 1.0472), stroke='#f8f0d8', sw=1.8 * s) for k in range(6)) + ellipse(x - 4 * s, y - 4 * s, 2 * s, 4 * s, 0.3, fill='#e8e4c8', stroke=INK, sw=0.5) + ellipse(x + 4 * s, y + 5 * s, 2 * s, 4 * s, -0.3, fill='#e8e4c8', stroke=INK, sw=0.5)
    for k in range(16):
        q = math.sqrt((k + 0.5) / 16)
        out += circle(x + 13 * s * q * math.cos(k * 2.4), y + 19 * s * q * math.sin(k * 2.4), 0.8 * s, fill='#c8641a', stroke='none')
    return out + ellipse(x - 5 * s, y - 8 * s, 2 * s, 5 * s, 0.2, fill='#fcd8a0', stroke='none')


def kum_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 62, 17, 'lanceolada', color='#3f7f38', pairs=5, petiole=5, sw=0.9, waxy=True)


def kum_plant(x, y, s=1):
    out = line(x, y - 46 * s, x, y - 100 * s, stroke='#8a7a5a', sw=7 * s)
    for k in range(60):
        q = math.sqrt(((k * 13) % 60 + 0.5) / 60)
        out += leaf(x + 58 * q * math.cos(k * 2.4) * s, y - (140 - 48 * q * math.sin(k * 2.4)) * s, k * 1.7, 0.46 * s, 52, 14, 'lanceolada', color=('#3f7f38', '#4f8f42', '#2f6f30')[k % 3], sw=0.6, petiole=2)
    for k in range(14):
        q = math.sqrt((k + 0.6) / 14)
        out += kum_fruit(x + 54 * q * math.cos(k * 2.4 + 1) * s, y - (138 - 42 * q * math.sin(k * 2.4 + 1)) * s, 0.36 * s)
    return out + pot(x, y, 0.92 * s)


def citrus_twig(x, y, s=1, thorn=False):
    out = curve([(x, y), (x + 6 * s, y - 100 * s), (x, y - 200 * s)], '#5a7a3a', 3.6 * s)
    return out


def kumquat():
    eat = kum_fruit(88, 150, 1.7) + kum_fruit(150, 150, 1.7, True) + path(poly([(196, 150), (210, 168), (240, 124)], False), stroke=OK, sw=9) + T(238, 'entero, CON piel', 13, 150, True, OK) + T(258, 'piel dulce, pulpa ácida', 10.5) + T(280, 'niño pequeño: partido', 10.5, 150, True, WARN)
    return pack(
        hoja=(kum_leaf(150, 256, 0, 2.6) + T(290, 'huele a naranja', 10.5, 226), 'Hoja', 'Pequeña y brillante', 'Hojas pequeñas, brillantes y en punta. Huelen a naranja.'),
        flor=(kum_leaf(104, 268, -0.6, 1.4) + kum_leaf(196, 268, 0.6, 1.4) + radial_flower(150, 158, 74, 5, '#ffffff', 'oval', center='#d8e0a0', cr=11, stamens=16, stamen_color='#f0d050', sw=1.1), 'Flor', 'Azahar', 'Flores blancas muy perfumadas, de junio a agosto.'),
        tallo=(kum_plant(150, 288, 1.1), 'Planta', 'Ideal en maceta', 'Arbolito denso, perfecto para maceta y balcón.'),
        raiz=(eat, 'Cómo se come', 'Entero', 'Se come entero, con la piel. A niños pequeños, partido y sin pepitas.'),
        fruto=(kum_fruit(96, 168, 3.0) + kum_fruit(208, 168, 3.0, True) + T(270, 'como una OLIVA naranja', 11), 'Fruto', 'Oliva naranja', 'Fruto naranja del tamaño de una oliva, con pocas pepitas.'),
        evitar=(ev(kum_plant(150, 288, 1.0), 'OVALADO; huele a naranja', 'Kumquat', 'Citrus japonica', nightshade_orn(150, 288, 1.0), 'BOLITA lisa; NO huele', 'Cerecillo de Jerusalén', 'TÓXICO', 'Qué evitar: cerecillo por kumquat'),
                ['Rasca el fruto: si no huele a naranja, no se come.', 'Niño que ha comido bolitas de la maceta: 91 562 04 20. Confusión o mucho sueño: 112.']))


def pon_fruit(x, y, s=1, cut=False):
    pts = [(0, -62), (-12, -54), (-24, -42), (-38, -20), (-42, 10), (-32, 40), (-14, 56), (0, 62), (14, 56), (32, 40), (42, 10), (38, -20), (24, -42), (12, -54)]
    out = path(smooth(tf(pts, x, y, 0, s)), fill='#e8d23a', stroke=INK, sw=1.2)
    if cut:
        return out + path(smooth(tf([(px * 0.93, py * 0.95) for px, py in pts], x, y, 0, s)), fill='#fdfcf4', stroke='none') + ellipse(x, y + 4 * s, 14 * s, 26 * s, 0, fill='#f0ec9a', stroke='#d8d070', sw=1) + ''.join(ellipse(x + (k - 1) * 7 * s, y + (-6 + (k % 2) * 16) * s, 2.4 * s, 5 * s, 0.2, fill='#e0d8b0', stroke=INK, sw=0.5) for k in range(3))
    for k in range(30):
        q = math.sqrt((k + 0.5) / 30)
        out += path(smooth([(x + (37 * q * math.cos(k * 2.4) - 5) * s, y + (54 * q * math.sin(k * 2.4) + 3) * s), (x + 37 * q * math.cos(k * 2.4) * s, y + (54 * q * math.sin(k * 2.4) - 4) * s), (x + (37 * q * math.cos(k * 2.4) + 5) * s, y + (54 * q * math.sin(k * 2.4) + 3) * s)], False), stroke='#a8901a', sw=1.3)
    return out


def pon_twig(x, y, s=1):
    out = curve([(x, y), (x + 6 * s, y - 100 * s), (x - 2 * s, y - 210 * s)], '#6a7a3a', 5 * s)
    for (h, sd) in ((30, 1), (76, -1), (120, 1), (164, -1)):
        out += line(x + 3 * s, y - h * s, x + sd * 26 * s, y - (h + 14) * s, stroke='#5a5a2a', sw=2.4 * s)
    for (h, sd) in ((46, -1), (150, 1), (176, -1), (196, 0.5)):
        out += leaf(x + 3 * s, y - h * s, sd * 0.95, 0.8 * s, 92, 30, 'eliptica', 'aserrado', teeth=12, tooth=1.2, color='#4f8a3a', pairs=6, petiole=5, sw=0.9)
    return out + line(x + 3 * s, y - 118 * s, x + 34 * s, y - 104 * s, stroke='#6a7a3a', sw=3 * s) + pon_fruit(x + 36 * s, y - 66 * s, 0.6 * s)


def poncem():
    candy = ''.join(path(poly([(70 + (k % 4) * 44, 120 + (k // 4) * 46), (102 + (k % 4) * 44, 116 + (k // 4) * 46), (106 + (k % 4) * 44, 144 + (k // 4) * 46), (74 + (k % 4) * 44, 148 + (k // 4) * 46)]), fill='#d8d070', stroke=INK, sw=1) + ''.join(circle(76 + (k % 4) * 44 + j * 8, 126 + (k // 4) * 46 + (j % 2) * 10, 1.4, fill='#ffffff', stroke='none') for j in range(4)) for k in range(8)) + T(244, 'la piel BLANCA, confitada', 12, 150, True) + T(264, 'fruta escarchada, roscón', 10.5)
    lem = curve([(150, 288), (156, 188), (150, 82)], '#5a7a3a', 4) + ''.join(lemon_leaf(152, 268 - k * 36, (-1) ** k * 0.95, 0.62) for k in range(6)) + citrus_fruit(120, 176, 0.82) + citrus_fruit(184, 214, 0.82)
    return pack(
        hoja=(leaf(150, 262, 0, 1.9, 92, 34, 'eliptica', 'aserrado', teeth=14, tooth=1.4, color='#4f8a3a', pairs=7, petiole=6), 'Hoja', 'Ancha, con dientecitos', 'Hojas anchas con dientecitos. Huelen a limón y a violeta.'),
        flor=(radial_flower(150, 164, 84, 5, '#f4ecf8', 'lanceolada', center='#f0d860', cr=13, stamens=16, stamen_color='#f0d050', sw=1.1), 'Flor', 'Blanca y violeta', 'Flores perfumadas, blancas con tinte violeta.'),
        tallo=(pon_twig(140, 288, 0.94) + T(66, 'PINCHOS largos', 11, 226, True), 'Rama', 'Con pinchos', 'Ramas desordenadas con pinchos largos. El fruto pesa: pon puntal.'),
        raiz=(candy, 'En la cocina', 'Confitado', 'Se aprovecha la piel blanca, cocida y confitada.'),
        fruto=(pon_fruit(88, 172, 1.35) + pon_fruit(214, 172, 1.35, True) + T(278, 'casi todo PIEL blanca', 11.5, 150, True), 'Fruto', 'Enorme y con bultos', 'Fruto enorme lleno de bultos. Casi todo es piel blanca.'),
        evitar=(ev(pon_twig(140, 288, 0.8), 'ENORME; piel gorda', 'Cidro', 'Citrus medica', lem, 'pequeño; mucha pulpa', 'Limón', 'también se come', 'Cidro y limón', False, True),
                ['Lávate las manos tras pelarlo: su aceite, con sol, quema la piel.', 'Si no puedes tomar pomelo por una medicina, no comas mucha piel de cítricos sin preguntar.']))


SPECS = {'nashi': nashi, 'kumquat': kumquat, 'poncem': poncem}
