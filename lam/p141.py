from h6 import *
from p71 import dulcamara
from p132 import cor_twig, tro_panicle
from p70 import privet


def goj_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 70, 10, 'lanceolada', color='#7a9a78', vein='media', pairs=0, petiole=4, sw=0.9)


def goj_berry(x, y, s=1, a=0):
    pts = [(0, 0), (-7, 6), (-9, 16), (-5, 27), (0, 31), (5, 27), (9, 16), (7, 6)]
    out = path(smooth(tf(pts, x, y, a, s)), fill='#e8402a', stroke=INK, sw=0.9) + path(poly(tf([(-5, 5), (-2, -2), (2, -2), (5, 5)], x, y, a, s)), fill='#7a9a4a', stroke=INK, sw=0.6)
    return out + ellipse(*at((-3, 13), x, y, a, s), 1.4 * s, 4 * s, a, fill='#ffffff', stroke='none')


def goj_branch(x, y, s=1):
    P = [(x - 58 * s, y), (x - 50 * s, y - 110 * s), (x - 4 * s, y - 176 * s), (x + 46 * s, y - 140 * s), (x + 62 * s, y - 60 * s)]
    out = path(smooth(P, False), stroke='#b8a888', sw=4 * s)
    for (dx, h, a) in ((-54, 60, -1.2), (-52, 96, 0.9), (-40, 134, -0.9), (-20, 164, -0.2), (10, 174, 0.3), (36, 156, 0.9), (52, 118, 1.3), (58, 82, -2.4), (60, 66, 2.3)):
        out += goj_leaf(x + dx * s, y - h * s, a, 0.62 * s)
    for (dx, h) in ((-46, 122), (-8, 172), (24, 166), (44, 138), (56, 96)):
        out += line(x + dx * s, y - h * s, x + dx * s, y - (h - 12) * s, stroke='#8a9a5a', sw=1.2) + goj_berry(x + dx * s, y - (h - 12) * s, 0.72 * s)
    for (dx, h, sd) in ((-55, 40, 1), (-51, 80, -1), (50, 126, 1)):
        out += line(x + dx * s, y - h * s, x + (dx + sd * 14) * s, y - (h + 6) * s, stroke='#8a6a4a', sw=1.8 * s)
    return out


def goji():
    pill = path(smooth([(78, 118), (150, 118), (150, 158), (78, 158)], k=0.3), fill='#ffffff', stroke=INK, sw=1.3) + T(143, 'SINTROM', 12, 114, True, DANG) + line(150, 200, 150, 200) + T(150, '+', 26, 176, True) + ''.join(goj_berry(202 + (k % 3) * 22, 112 + (k // 3) * 26, 0.85) for k in range(6))
    drop = path('M150 196 C136 222 128 232 128 244 A22 22 0 0 0 172 244 C172 232 164 222 150 196 Z', fill='#c8202a', stroke=INK, sw=1.2)
    return pack(
        hoja=(line(150, 292, 150, 90, stroke='#b8a888', sw=5) + ''.join(goj_leaf(150, 262 - k * 34, (-1) ** k * 0.95, 1.5) for k in range(5)) + goj_leaf(150, 96, 0, 0.7), 'Hoja', 'Estrecha y gris', 'Hojas estrechas, gris verdosas, de una en una o en ramilletes.'),
        flor=(line(150, 290, 150, 200, stroke='#8a9a5a', sw=4) + radial_flower(150, 160, 78, 5, '#a88ad0', 'oval', center='#e8e0c8', cr=11, veins=True, stamens=5, stamen_color='#d8c050', sw=1.1), 'Flor', 'Lila, de 5 puntas', 'Flores lila de cinco puntas, de mayo a septiembre.'),
        tallo=(goj_branch(150, 288, 1.15), 'Rama', 'Colgante, con espinas', 'Ramas largas que se arquean, con algunas espinas.'),
        raiz=(pill + drop + T(286, 'SANGRADO: nunca juntos', 12.5, 150, True, DANG), 'Peligro', 'Goji y Sintrom', 'El zumo o la infusión de goji con Sintrom o warfarina puede causar sangrado.'),
        fruto=(''.join(line(150 + dx, 70, 150 + dx, 104, stroke='#8a9a5a', sw=2.4) + goj_berry(150 + dx, 104, 3.2 if dx == 0 else 2.6) for dx in (-72, 0, 72)) + T(266, 'gota ROJO naranja', 11), 'Fruto', 'Gota roja', 'Bayas alargadas, rojo anaranjado, de 1 a 2 cm.'),
        evitar=(ev(goj_branch(150, 288, 1.0), 'ESPINAS; no trepa', 'Goji', 'Lycium barbarum', dulcamara(150, 270, 1.05), 'TREPA; cono AMARILLO', 'Dulcamara', 'TÓXICA', 'Qué evitar: dulcamara por goji'),
                ['Mira la flor: pétalos hacia atrás y cono amarillo, dulcamara.', 'Niño que ha comido bayas rojas sin identificar: 91 562 04 20. Mucho sueño o confusión: 112.']))


def aro_leaf(x, y, a=0, s=1, col='#4f8a3f'):
    return leaf(x, y, a, s, 76, 24, 'obovada', 'aserrado', teeth=16, tooth=1.2, color=col, pairs=5, petiole=5, sw=0.9)


def aro_berry(x, y, r=12):
    out = circle(x, y, r, fill='#1e1a2a', stroke=INK, sw=0.9) + circle(x - r * 0.35, y - r * 0.35, r * 0.2, fill='#ffffff', stroke='none')
    for k in range(5):
        a = math.pi / 2 + (k - 2) * 0.34
        out += line(x + r * 0.75 * math.cos(a), y + r * 0.75 * math.sin(a), x + r * 1.25 * math.cos(a), y + r * 1.25 * math.sin(a), stroke='#6a4a4a', sw=1.6)
    return out


def aro_twig(x, y, s=1):
    out = curve([(x, y), (x + 6 * s, y - 100 * s), (x, y - 190 * s)], '#8a6a5a', 4 * s)
    for k in range(6):
        out += aro_leaf(x + 3 * s, y - (28 + k * 28) * s, (-1) ** k * 1.0, 0.74 * s)
    for (bx, by) in ((-32, 128), (34, 100), (0, 196)):
        for (dx, dy) in ((-13, 18), (0, 22), (13, 18), (-7, 6), (8, 6)):
            out += line(x + bx * 0.4 * s, y - (by + 6) * s, x + (bx + dx) * s, y - (by - dy) * s, stroke='#a84a4a', sw=1.1)
        for (dx, dy) in ((-13, 18), (0, 22), (13, 18), (-7, 6), (8, 6)):
            out += aro_berry(x + (bx + dx) * s, y - (by - dy) * s, 6 * s)
    return out


def white5(x, y, r, kind='ancho', an='#e06a8a'):
    out = radial_flower(x, y, r, 5, '#ffffff', kind, center='#d8e0a0', cr=r * 0.14, sw=0.9)
    for k in range(14):
        a = k * 0.4488
        out += line(x, y, x + r * 0.42 * math.cos(a), y + r * 0.42 * math.sin(a), stroke='#d8d8c0', sw=0.8) + circle(x + r * 0.42 * math.cos(a), y + r * 0.42 * math.sin(a), max(1.4, r * 0.06), fill=an, stroke='none')
    return out


def aronia():
    fl = ''.join(line(150, 270, 150 + dx, dy, stroke='#8a9a5a', sw=2.4) for (dx, dy) in ((-72, 160), (0, 118), (72, 160), (-36, 214), (38, 214))) + ''.join(white5(150 + dx, dy, 36) for (dx, dy) in ((-72, 160), (0, 118), (72, 160), (-36, 214), (38, 214)))
    jar = path(poly([(108, 120), (192, 120), (196, 246), (104, 246)]), fill='#5a1a3a', stroke=INK, sw=1.3) + path(poly([(102, 104), (198, 104), (198, 122), (102, 122)]), fill='#c8a050', stroke=INK, sw=1.2) + path(poly([(118, 158), (182, 158), (182, 206), (118, 206)]), fill='#fbf6e6', stroke=INK, sw=1) + T(188, 'arònia', 12.5, 150, True)
    return pack(
        hoja=(aro_leaf(98, 252, -0.1, 2.0) + aro_leaf(206, 252, 0.1, 2.0, '#c0302a') + T(66, 'verde', 10.5, 90) + T(66, 'ROJA en otoño', 10.5, 212, True), 'Hoja', 'Dientecitos finos', 'Hojas ovaladas con dientecitos, de una en una. Rojas en otoño.'),
        flor=(fl, 'Flor', 'Blanca y rosa', 'Ramilletes de flores blancas con puntitos rosas, en abril y mayo.'),
        tallo=(aro_twig(150, 288, 1.1), 'Rama', 'Mata de 1 a 2 m', 'Arbusto de varios tallos, de 1 a 2 metros.'),
        raiz=(jar + T(272, 'mejor en ZUMO o mermelada', 11.5, 150, True), 'En la cocina', 'Seca la boca', 'Cruda seca mucho la boca. Congélala antes y haz zumo o mermelada.'),
        fruto=(line(150, 70, 150, 100, stroke='#a84a4a', sw=4) + ''.join(line(150, 98, 150 + dx, dy, stroke='#a84a4a', sw=2.4) + aro_berry(150 + dx, dy + 14, 24) for (dx, dy) in ((-74, 148), (0, 160), (74, 148), (-38, 212), (38, 212))), 'Fruto', 'Con coronita', 'Bayas negras con una coronita en la punta, en ramillete.'),
        evitar=(ev(aro_twig(150, 288, 0.98), 'hoja con DIENTES; coronita', 'Aronia', 'Aronia melanocarpa', privet(150, 280, 1.1), 'hoja LISA, de dos en dos', 'Aligustre', 'TÓXICO', 'Qué evitar: aligustre por aronia'),
                ['La baya de aronia lleva una coronita en la punta, como la manzana. La del aligustre es lisa.', 'Niño que ha comido bayas de seto: 91 562 04 20.']))


def ame_leaf(x, y, a=0, s=1, under=False):
    return leaf(x, y, a, s, 54, 21, 'ovada', 'aserrado', teeth=12, tooth=1.3, color='#dfe4d6' if under else '#5f9048', pairs=5, petiole=11, sw=0.9)


def ame_twig(x, y, s=1):
    out = curve([(x, y), (x - 6 * s, y - 100 * s), (x + 4 * s, y - 200 * s)], '#6a4a4a', 4 * s)
    for k in range(7):
        out += ame_leaf(*at((0, -9), x, y - (26 + k * 25) * s, (-1) ** k * 0.95, s), (-1) ** k * 0.95, 0.86 * s)
    for (bx, by, sd) in ((-34, 100, -1), (36, 140, 1), (30, 66, 1)):
        for j in range(4):
            px, py = x + (bx - sd * j * 5) * s, y - (by - 12 + j * 9) * s
            out += line(x, y - (by + 22) * s, px, py, stroke='#8a6a4a', sw=1) + aro_berry(px, py, 5.8 * s)
    return out


def corner():
    rock = rock_wall(232) + ame_twig(150, 240, 0.9)
    fl = line(150, 292, 150, 200, stroke='#8a9a5a', sw=4) + white5(150, 156, 84, 'lanceolada', '#e8d060')
    return pack(
        hoja=(ame_leaf(96, 226, -0.06, 2.4) + ame_leaf(206, 226, 0.06, 2.4, True) + T(286, 'arriba', 10.5, 92) + T(286, 'debajo: con pelusa', 10.5, 206), 'Hoja', 'Pelusa por debajo', 'Hojas ovaladas con dientecitos, afelpadas por debajo cuando son jóvenes.'),
        flor=(fl, 'Flor', 'Cinco tiras blancas', 'Flores blancas de cinco pétalos largos y separados, en abril.'),
        tallo=(rock, 'Dónde', 'Entre rocas', 'Arbusto de 1 a 3 metros en laderas rocosas con cal.'),
        raiz=(''.join(path(poly([(40, 120 + k * 34), (260, 120 + k * 34), (260, 150 + k * 34), (40, 150 + k * 34)]), fill=c, stroke=INK, sw=1) + T(140 + k * 34, t, 11, 150, True, '#ffffff') for k, (c, t) in enumerate((('#8aa050', 'costa: junio'), ('#6a8a40', 'media montaña: julio'), ('#4a6a34', 'alta montaña: agosto')))) + T(250, 'cuando estén casi NEGRAS', 11, 150, True), 'Cuándo', 'Según la altura', 'Maduran de junio a agosto, según la altura.'),
        fruto=(line(150, 66, 150, 110, stroke='#8a6a4a', sw=4) + ''.join(line(150, 108, 150 + dx, dy, stroke='#8a6a4a', sw=2.4) + aro_berry(150 + dx, dy + 16, 25) for (dx, dy) in ((-60, 150), (58, 144), (0, 196))) + T(284, 'CORONITA en la punta', 11.5, 150, True), 'Fruto', 'Con coronita', 'Bolitas negro azuladas con una coronita en la punta.'),
        evitar=(ev(ame_twig(150, 288, 1.0), 'alterna; CORONITA', 'Guillomo', 'Amelanchier ovalis', cor_twig(150, 282, 0.98), 'hojas de DOS en dos', 'Cornejo rojo', 'no se come', 'Guillomo y cornejo rojo', False),
                ['Sin coronita en la punta, no es guillomo.', 'Escupe las pipas o trágalas enteras: no las mastiques.']))


SPECS = {'goji': goji, 'aronia': aronia, 'corner': corner}
