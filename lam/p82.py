from h6 import *
from p34 import ginger_leaf_shoot, rhizome, rhizome_cut
from p53 import ol_leaf, ol_flower


# ------------------------------------------------------------ CURCUMA
def cur_leaf(x, y, a=0, s=1, L=170, W=52):
    return leaf(x, y, a, s, L, W, 'eliptica', 'entero', color='#6fa04a', vein='pinnada', pairs=13, petiole=50, sw=1)


def cur_plant(x, y, s=1):
    out = ''
    for a in (-0.55, 0.5, -0.2, 0.18):
        out += cur_leaf(*at((0, -50), x, y, a, s), a, 0.85 * s, 160, 40)
    return out


def orange_rhizome(x, y, s=1):
    out = ''
    for (dx, dy, a, L, W) in ((0, 0, 0, 60, 15), (-14, -10, -1.1, 58, 9), (16, -8, 1.1, 60, 9), (-10, -32, -0.9, 44, 8), (12, -34, 0.9, 46, 8)):
        pts = [(-W * 0.7, 0), (-W, -L * 0.3), (-W * 0.9, -L * 0.8), (0, -L), (W * 0.9, -L * 0.8), (W, -L * 0.3), (W * 0.7, 0)]
        out += path(smooth(tf(pts, x + dx * s, y + dy * s, a, s)), fill='#c8904a', stroke=INK, sw=0.9)
        for k in range(5):
            t = 0.15 + k * 0.17
            p, q = tf([(-W * 0.8, -L * t), (W * 0.8, -L * t)], x + dx * s, y + dy * s, a, s)
            out += line(p[0], p[1], q[0], q[1], stroke='#8a5a2a', sw=0.6)
    return out


def orange_cut(x, y, r=26):
    return circle(x, y, r, fill='#b87a3a', stroke=INK, sw=1) + circle(x, y, r * 0.86, fill='#f08a10', stroke='none') + circle(x, y, r * 0.55, fill='#f8a020', stroke='#d87808', sw=1)


def curcuma():
    fl = line(150, 290, 150, 230, stroke='#7a9a4a', sw=6)
    for r in range(7):
        y = 230 - r * 21
        w = 34 - r * 2.6
        for sd in (-1, 0, 1):
            col = '#dce8c0' if r < 5 else '#f4d8e4'
            fl += path(smooth([(150 + sd * w * 0.7 - 13, y), (150 + sd * w * 1.05, y - 26), (150 + sd * w * 0.7 + 13, y)]), fill=col, stroke=INK, sw=0.7)
        if r in (1, 2, 3):
            fl += ellipse(150 + (r - 2) * 24, y - 8, 7, 9, 0, fill='#f8d020', stroke=INK, sw=0.7)
    right = ginger_leaf_shoot(130, 215, 0.75) + rhizome(150, 245, 0.7) + rhizome_cut(215, 250, 18)
    left = cur_plant(150, 215, 0.72) + orange_rhizome(125, 272, 0.55) + orange_cut(205, 255, 18)
    return pack(
        hoja=(cur_leaf(150, 224, 0.06, 1.0, 160, 54) + callout(178, 130, 236, 66, 'nervios inclinados', 'middle') + T(289, 'hasta 60 cm; sale del suelo', 10.5), 'Hoja', 'Grande y ancha',
              'Hojas muy grandes, anchas y acabadas en punta, con muchos nervios paralelos inclinados. Salen todas del suelo.'),
        flor=(fl + callout(174, 190, 226, 150, 'flor AMARILLA', 'start') + callout(136, 92, 60, 74, 'brácteas', 'middle'), 'Flor', 'Rara en maceta',
              'Espiga de brácteas claras, rosadas arriba, con flores amarillas. En maceta casi nunca florece.'),
        tallo=(cur_plant(150, 285, 1.0) + callout(150, 262, 226, 250, 'rabillos abrazados', 'start'), 'Tallo', 'Falso: hojas abrazadas',
               'No tiene un tallo de verdad: lo que parece tallo son los rabillos de las hojas, abrazados. Se seca en invierno.'),
        raiz=(orange_rhizome(110, 200, 1.35) + orange_cut(225, 170, 36) + callout(225, 206, 225, 250, 'NARANJA por dentro', 'middle') + T(272, 'mancha los dedos', 10.5, 100), 'Rizoma', 'Es la parte que se usa',
              'Rizoma en dedos, pardo por fuera y naranja intenso por dentro. Es la parte que se usa, y mancha mucho.'),
        fruto=(orange_rhizome(150, 200, 1.1) + T(90, 'Casi nunca da fruto ni semilla:', 11) + T(108, 'se planta un trozo de rizoma', 11) + callout(128, 146, 66, 140, 'yemas', 'middle'), 'Fruto', 'No se siembra',
               'La planta cultivada no da semillas útiles: se multiplica plantando trozos de rizoma con yemas.'),
        evitar=(ev(left, 'hoja ancha; NARANJA dentro', 'Cúrcuma', 'Curcuma longa', right, 'hoja estrecha; amarillo claro', 'Jengibre', 'Zingiber officinale', 'Cúrcuma y jengibre', False, True),
                ['El jengibre tiene hojas mucho más estrechas y el rizoma amarillo pálido por dentro. No es tóxico, pero no es lo mismo.',
                 'El peligro de la cúrcuma está en los complementos concentrados: han causado hepatitis. No la tomes como remedio con piedras en la vesícula o enfermedad del hígado.']))


# ------------------------------------------------------------ TÉ
def tea_leaf(x, y, a=0, s=1, color='#3f7a3a', L=90, W=26):
    return leaf(x, y, a, s, L, W, 'eliptica', 'aserrado', teeth=18, tooth=1.6, color=color, pairs=7, petiole=7, sw=0.9, waxy=True)


def tea_flower(x, y, r=26):
    return radial_flower(x, y, r, 6, '#fffdf4', 'ancho', center='#e8c030', cr=r * 0.2, stamens=34, stamen_color='#e0a818', sw=0.8)


def tea_shoot(x, y, s=1):
    out = curve([(x, y), (x + 3 * s, y - 70 * s), (x, y - 130 * s)], '#7aa050', 2.6 * s)
    out += tea_leaf(x + 2 * s, y - 30 * s, -0.95, 0.95 * s) + tea_leaf(x + 3 * s, y - 60 * s, 0.9, 0.9 * s)
    out += tea_leaf(x + 1 * s, y - 100 * s, -0.55, 0.62 * s, '#8ab85a') + tea_leaf(x, y - 118 * s, 0.45, 0.5 * s, '#a0c868')
    out += leaf(x, y - 128 * s, 0, 0.42 * s, 90, 9, 'lanceolada', color='#c8dc98', vein='media', pairs=0, petiole=0, sw=0.7)
    return out


def tea_bush(x, y, s=1):
    out = ''
    for a in (-0.6, -0.2, 0.25, 0.65):
        t = at((0, -170), x, y, a, s)
        out += line(x, y, t[0], t[1], stroke='#7a6248', sw=2.4 * s)
        for k in range(6):
            p = at((0, -55 - k * 21), x, y, a, s)
            out += tea_leaf(p[0], p[1], a + (-1) ** k * 0.95, 0.42 * s)
        out += tea_leaf(t[0], t[1], a, 0.36 * s, '#a0c868')
    out += tea_flower(x - 30 * s, y - 110 * s, 13 * s) + tea_flower(x + 42 * s, y - 140 * s, 12 * s)
    return out


def oleander_twig(x, y, s=1):
    out = curve([(x, y), (x, y - 190 * s)], '#6a7a4a', 3 * s)
    for h in (40, 90, 140):
        for a in (-0.75, 0, 0.75):
            out += leaf(x, y - h * s, a, 0.62 * s, 120, 13, 'lanceolada', color='#4a6a4a', vein='media', pairs=0, petiole=3, sw=0.7)
    out += ol_flower(x - 16 * s, y - 196 * s, 17 * s) + ol_flower(x + 20 * s, y - 206 * s, 15 * s)
    return out


def te_verd():
    fr = ''
    for a in (0, 2.094, 4.189):
        fr += circle(105 + 24 * math.sin(a), 165 - 24 * math.cos(a), 26, fill='#7a9a50', stroke=INK, sw=1)
    for (x, y) in ((205, 150), (235, 180), (200, 200)):
        fr += circle(x, y, 13, fill='#6a4a2a', stroke=INK, sw=0.9) + circle(x - 4, y - 4, 3, fill='#a07a50', stroke='none')
    left = tea_shoot(150, 285, 1.35)
    return pack(
        hoja=(tea_leaf(150, 252, 0.08, 1.9) + callout(192, 160, 236, 70, 'dientecitos finos', 'middle') + T(289, 'dura y brillante, 5–10 cm'), 'Hoja', 'Siempre verde',
              'Hojas duras, brillantes y ovaladas, con dientecitos finos en el borde. No caen en invierno.'),
        flor=(line(150, 70, 150, 110, stroke='#7a8a4a', sw=3) + tea_flower(150, 170, 66) + T(268, 'octubre–diciembre'), 'Flor', 'Blanca, en otoño',
              'Flores blancas de 2 a 4 cm, algo colgantes, con muchísimos estambres amarillos. Salen en otoño.'),
        tallo=(tea_shoot(120, 288, 1.45) + callout(120, 88, 204, 78, 'la yema', 'start') + callout(146, 118, 204, 112, 'y 2 hojas', 'start'), 'Brote', 'Lo que se cosecha',
               'Se cosecha la punta tierna: la yema y las dos primeras hojas, desde el tercer año.'),
        raiz=(root_panel('lenosa', base=shoot_base(150, 110, woody=True, h=55), labels=((150, 165, 205, 258, 'pide tierra ÁCIDA'),)), 'Raíz', 'Profunda y leñosa',
              'Raíz leñosa y profunda. Solo vive en tierra ácida: con cal, las hojas amarillean.'),
        fruto=(fr + T(236, 'cápsula de 3 lóbulos', 10.5, 105) + T(236, 'semillas', 10.5, 212), 'Fruto', 'Cápsula de tres lóbulos',
               'Cápsulas verdes de tres lóbulos, con semillas redondas pardas del tamaño de una avellana pequeña.'),
        evitar=(ev(left, 'hojas ALTERNAS y dentadas', 'Té', 'Camellia sinensis', oleander_twig(150, 288, 1.0), 'hojas de TRES en TRES, lisas', 'Adelfa', 'Nerium oleander: MORTAL', 'Qué evitar: adelfa, MORTAL'),
                ['PELIGRO: no hagas infusión de un arbusto de jardín si no es un té comprado con etiqueta. La adelfa, MORTAL, tiene las hojas largas, lisas y de tres en tres.',
                 'El laurel cerezo (huele a almendra amarga) y el rododendro también son tóxicos.']))


# ------------------------------------------------------------ CITRONELLA
def grass_blade(x, y, a, s, L=210, color='#8ab070', bend=0.5, w=5):
    """Hoja en cinta arqueada."""
    c, d = [], []
    n = 14
    px, py, ang = x, y, a
    for i in range(n + 1):
        t = i / n
        ww = w * s * (1 - t ** 3) * min(1, 0.6 + t)
        c.append((px + ww * math.cos(ang), py + ww * math.sin(ang)))
        d.append((px - ww * math.cos(ang), py - ww * math.sin(ang)))
        px += L * s / n * math.sin(ang)
        py -= L * s / n * math.cos(ang)
        ang += bend * (1 if a >= 0 else -1) * (0.3 + t) / n * 2.4
    out = path(smooth(c + d[::-1]), fill=color, stroke=INK, sw=0.6)
    mid = [((p[0] + q[0]) / 2, (p[1] + q[1]) / 2) for p, q in zip(c, d)]
    return out + path(smooth(mid, False), stroke=dark(color, 0.3), sw=0.6)


def lemongrass(x, y, s=1, base='#f0ecd8', color='#8ab090'):
    out = ''
    for k, a in enumerate((-0.75, 0.7, -0.5, 0.48, -0.25, 0.25, 0.02)):
        out += grass_blade(x + (k - 3) * 3 * s, y - 40 * s, a, s, 200 + 10 * (k % 3), color, 0.75, 4.6)
    for k in range(5):
        xx = x + (k - 2) * 10 * s
        out += path(smooth([(xx - 6 * s, y), (xx - 7 * s, y - 14 * s), (xx - 3 * s, y - 52 * s), (xx + 3 * s, y - 52 * s), (xx + 7 * s, y - 14 * s), (xx + 6 * s, y)]), fill=base, stroke=INK, sw=0.8)
    return out


def citronella():
    hoja = grass_blade(120, 285, 0.12, 1.15, 210, '#8ab090', 0.45, 9) + callout(146, 180, 214, 200, 'borde que CORTA', 'start') + T(280, 'huele a LIMÓN', 11.5, 226, True)
    pan = curve([(150, 290), (150, 150), (156, 70)], '#a0a870', 2)
    for k in range(9):
        yy = 90 + k * 18
        sd = (-1) ** k
        pan += curve([(152, yy), (152 + sd * 18, yy - 2), (152 + sd * 34, yy + 16)], '#a0a870', 1)
        for j in range(4):
            pan += ellipse(152 + sd * (14 + j * 6), yy + 2 + j * 4, 2.2, 5, sd * -0.7, fill='#c8b890', stroke=INK, sw=0.4)
    st = lemongrass(105, 285, 0.8) + circle(236, 86, 28, fill='#f4f0dc', stroke=INK, sw=1) + circle(236, 86, 19, fill='none', stroke='#b8c090', sw=1.4) + circle(236, 86, 10, fill='none', stroke='#b8c090', sw=1.4)
    st += T(130, 'Corte: en CAPAS', 10.5, 232) + callout(126, 268, 180, 262, 'base blanca', 'start')
    right = lemongrass(150, 288, 0.95, '#c85a5a', '#7aa070')
    return pack(
        hoja=(hoja, 'Hoja', 'Cinta larga que corta', 'Hojas como cintas de 50 a 100 cm, verde azuladas y arqueadas. Huelen a limón con fuerza y el borde corta: usa guantes.'),
        flor=(pan + T(280, 'aquí casi nunca florece', 10.5, 226 - 6), 'Flor', 'Espiga, muy rara', 'Panícula suelta y pardusca. En nuestro clima casi nunca florece.'),
        tallo=(st, 'Tallo', 'Grueso y blanquecino', 'Falsos tallos hechos de hojas abrazadas en capas, blancos y gruesos en la base, como un puerro fino. Es lo que se usa en la cocina.'),
        raiz=(root_panel('fibrosa', '#c8b080', base=lemongrass(150, 112, 0.36), L=130), 'Raíz', 'En cabellera; se divide', 'Muchas raíces finas. La mata se multiplica separando tallos con un trozo de raíz.'),
        fruto=(T(130, 'No da semillas útiles:', 11.5) + T(150, 'pon un tallo en agua', 11.5) + path('M120 190 L126 260 L174 260 L180 190', fill='#dcecf0', stroke=INK, sw=1) + line(150, 172, 150, 246, stroke='#e8e4c8', sw=9) + ''.join(line(150, 246, 134 + k * 8, 258, stroke='#b8a070', sw=1) for k in range(5)),
               'Fruto', 'Se planta de esqueje', 'No se siembra: un tallo con la base entera, en un vaso de agua, echa raíces en 2 o 3 semanas.'),
        evitar=(ev(lemongrass(150, 288, 0.95), 'base BLANCA: cocina', 'Hierba limón', 'Cymbopogon citratus', right, 'base ROJIZA: antimosquitos', 'Citronela', 'C. winterianus, C. nardus', 'La de cocina y la de los mosquitos', False, True),
                ['La citronela de los mosquitos tiene la base de los tallos rojiza y no se usa para cocinar.', 'Otras hierbas de hoja en cinta, como la hierba de la Pampa, no huelen a limón.']))


SPECS = {'curcuma': curcuma, 'te-verd': te_verd, 'citronella': citronella}
