from h6 import *
from p18 import bearberry_mat
from p93 import currant_twig
from p132 import evo_leaf


def ner_leaf(x, y, a=0, s=1, under=False):
    return leaf(x, y, a, s, 70, 15, 'eliptica', color='#a85a24' if under else '#3f6f38', pairs=5, petiole=5, sw=0.9, waxy=not under)


def ner_flower(x, y, s=1, a=0, col='#e0406a'):
    out = path(smooth(tf([(-3, 0), (-6, -10), (-9, -20), (-16, -30), (-9, -35), (-4, -31), (0, -38), (4, -31), (9, -35), (16, -30), (9, -20), (6, -10), (3, 0)], x, y, a, s), k=0.35), fill=col, stroke=INK, sw=0.8)
    for u in (-3, 0, 3):
        out += line(*at((u * 0.6, -14), x, y, a, s), *at((u * 1.3, -28), x, y, a, s), stroke=light(col, 0.5), sw=0.8 * s)
    return out


def ner_truss(x, y, s=1):
    out = ''
    for (a, r) in ((-1.65, 10), (1.65, 10), (-1.1, 12), (1.1, 12), (-0.55, 13), (0.55, 13), (0, 14), (-0.8, 3), (0.8, 3), (-0.05, 2)):
        out += ner_flower(x + r * s * math.sin(a), y - r * s * math.cos(a), s, a)
    return out


def ner_plant(x, y, s=1):
    out = ''
    for (dx, h) in ((-62, 92), (-24, 132), (20, 138), (62, 98)):
        ex, ey = x + dx * s, y - h * s
        out += curve([(x + dx * 0.15 * s, y), (x + dx * 0.7 * s, y - h * 0.5 * s), (ex, ey)], '#7a5a44', 4 * s)
        for k in range(6):
            t = 0.35 + k * 0.11
            out += ner_leaf(x + dx * (0.2 + 0.8 * t) * s, y - h * t * s, (-1) ** k * 1.0, 0.5 * s, k == 2)
        out += ''.join(ner_leaf(ex, ey, a, 0.55 * s) for a in (-1.7, -1.2, 1.2, 1.7)) + ner_truss(ex, ey - 4 * s, 0.85 * s)
    return out


def bear_twig(x, y, s=1):
    out = bearberry_mat(x, y, s) + bearberry_mat(x + 8 * s, y - 34 * s, 0.85 * s)
    return out + ''.join(circle(x + dx * s, y - dy * s, 7.5 * s, fill='#c8281e', stroke=INK, sw=0.7) + circle(x + (dx - 2.4) * s, y - (dy + 2.4) * s, 1.8 * s, fill='#ffffff', stroke='none') for (dx, dy) in ((-60, 34), (-46, 30), (12, 60), (26, 56), (70, 32)))


def neret():
    mount = path(poly([(12, 262), (90, 120), (140, 178), (200, 92), (288, 230), (288, 262)]), fill='#a8b4b8', stroke=INK, sw=1.1) + path(poly([(180, 122), (200, 92), (222, 126), (206, 118), (196, 128)]), fill='#ffffff', stroke='none') + path(smooth([(12, 262), (60, 222), (130, 212), (210, 226), (288, 214), (288, 270), (12, 270)]), fill='#6a8a4c', stroke=INK, sw=1)
    rnd = random.Random(3)
    for k in range(70):
        mount += circle(rnd.uniform(24, 278), rnd.uniform(232, 264), rnd.uniform(3, 5), fill=('#e0406a', '#c83058', '#4f7a3c')[k % 3], stroke='none')
    return pack(
        hoja=(ner_leaf(98, 250, -0.1, 2.4) + ner_leaf(206, 250, 0.1, 2.4, True) + T(66, 'arriba: brillante', 10.5, 92) + T(66, 'debajo: ÓXIDO', 11, 212, True), 'Hoja', 'Óxido por debajo', 'Hojas duras, brillantes por arriba y de color óxido por debajo.'),
        flor=(line(150, 292, 150, 220, stroke='#7a5a44', sw=6) + ner_truss(150, 214, 2.4), 'Flor', 'Campanitas rosas', 'Ramilletes de campanitas rosa fuerte en la punta, en junio y julio.'),
        tallo=(ner_plant(150, 284, 1.05), 'Planta', 'Mata de 1 m', 'Mata leñosa y espesa de hasta un metro.'),
        raiz=(mount + T(66, 'Pirineo, de 1.500 a 2.500 m', 11, 150, True) + T(290, 'tiñe de rosa laderas enteras', 10.5), 'Dónde', 'Alta montaña', 'Cubre laderas enteras del Pirineo entre 1.500 y 2.500 metros.'),
        fruto=(''.join(path(smooth(tf([(-9, 0), (-12, -26), (-5, -52), (5, -52), (12, -26), (9, 0)], 150, 224, a, 1.2)), fill='#9a6a3a', stroke=INK, sw=1) + line(*at((0, -4), 150, 224, a, 1.2), *at((0, -50), 150, 224, a, 1.2), stroke='#5a3a1a', sw=1) for a in (-1.1, -0.4, 0.4, 1.1)) + line(150, 288, 150, 222, stroke='#7a5a44', sw=5) + T(110, 'cajitas secas', 10.5), 'Fruto', 'Cajita seca', 'Cajitas secas que se abren en cinco, con semillas como polvo.'),
        evitar=(ev(bear_twig(150, 262, 0.62), 'rastrera; envés VERDE', 'Gayuba', 'Arctostaphylos', ner_plant(150, 288, 0.84), 'envés ÓXIDO; flor rosa', 'Neret', 'TÓXICO', 'Qué evitar: neret por gayuba'),
                ['Dale la vuelta a la hoja: si es de color óxido, es neret.', 'Mareo fuerte, pulso lento o desmayo: 112, tumbado y con las piernas en alto. Ha masticado hojas: 91 562 04 20.']))


def daf_flower(x, y, s=1, a0=0):
    return radial_flower(x, y, 13 * s, 4, '#e07ab4', 'oval', center='#f0d060', cr=2.6 * s, a0=a0, sw=0.7)


def daf_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 74, 15, 'obovada', color='#7aa85a', pairs=5, petiole=3, sw=0.9)


def daf_branch(x, y, s=1, mode='fruit', H=210):
    out = curve([(x, y), (x + 4 * s, y - H * 0.5 * s), (x - 2 * s, y - H * s)], '#9a8468', 7 * s)
    if mode == 'fruit':
        for a in (-1.0, -0.5, 0, 0.5, 1.0):
            out += daf_leaf(x - 2 * s, y - H * s, a, 0.95 * s)
        for k in range(12):
            sd = (-1) ** k
            px, py = x + 2 * s + sd * 10.5 * s, y - (H * 0.3 + k * 9.6) * s
            out += circle(px, py, 7.6 * s, fill='#d8241e', stroke=INK, sw=0.8) + circle(px - 2.4 * s, py - 2.4 * s, 1.8 * s, fill='#ffffff', stroke='none')
    else:
        for k in range(21):
            sd = (-1, 1, 0)[k % 3]
            out += daf_flower(x + 2 * s + sd * 12 * s, y - (H * 0.28 + k * 7) * s, s, k)
        out += ''.join(daf_leaf(x - 2 * s, y - H * s, a, 0.32 * s) for a in (-0.4, 0, 0.4))
    return out


def dafne():
    hand = path(smooth([(96, 262), (92, 196), (104, 150), (150, 140), (196, 150), (208, 196), (204, 262)]), fill='#e8b890', stroke=INK, sw=1.2)
    for (dx, h, a) in ((-42, 84, -0.28), (-15, 100, -0.08), (14, 98, 0.08), (40, 80, 0.26)):
        hand += path(smooth(tf([(-10, 0), (-11, -h * 0.6), (-7, -h), (7, -h), (11, -h * 0.6), (10, 0)], 150 + dx, 166, a, 0.82)), fill='#e8b890', stroke=INK, sw=1.1)
    hand += path(smooth(tf([(-12, 0), (-12, -40), (-7, -66), (7, -66), (12, -40), (12, 0)], 200, 226, 0.75, 0.95)), fill='#e8b890', stroke=INK, sw=1.1) + circle(192, 224, 13, fill='#e8b890', stroke='none')
    for (px, py, r) in ((128, 196, 13), (162, 184, 10), (172, 220, 15), (138, 232, 9)):
        hand += circle(px, py, r + 5, fill='#e07a6a', stroke='none') + circle(px, py, r, fill='#f6dcb8', stroke='#a84a3a', sw=1.1)
    return pack(
        hoja=(line(150, 292, 150, 200, stroke='#9a8468', sw=8) + ''.join(daf_leaf(150, 204, a, 1.6) for a in (-1.3, -0.8, 0.8, 1.3, -0.35, 0.35)) + T(284, 'en la punta, tras la flor', 10.5, 222), 'Hoja', 'Blanda, en la punta', 'Hojas blandas, juntas en la punta de la rama. Salen después de las flores.'),
        flor=(daf_branch(150, 288, 1.12, 'flower', 196) + T(270, 'rama SIN hojas', 11, 232, True), 'Flor', 'Rosa, en rama desnuda', 'Flores rosas muy perfumadas, pegadas a la rama aún sin hojas, de febrero a mayo.'),
        tallo=(''.join(daf_branch(150 + dx, 286, 0.72, 'flower', h) for (dx, h) in ((-62, 170), (0, 230), (62, 180))), 'Planta', 'Mata de menos de 1 m', 'Mata de pocas ramas tiesas, de menos de un metro.'),
        raiz=(hand + T(286, 'la savia hace AMPOLLAS', 12, 150, True, DANG), 'Piel', 'Ampollas', 'La savia y la corteza hacen ampollas. Quita la ropa y lava 15 minutos.'),
        fruto=(line(150, 262, 150, 70, stroke='#9a8468', sw=16) + ''.join(circle(150 + sd * 29, 108 + k * 50 + (14 if sd > 0 else 0), 23, fill='#d8241e', stroke=INK, sw=1.2) + circle(143 + sd * 29, 101 + k * 50 + (14 if sd > 0 else 0), 5, fill='#ffffff', stroke='none') for k in range(3) for sd in (-1, 1)) + T(284, 'PEGADAS a la rama: MORTALES', 11.5, 150, True, DANG), 'Fruto', 'Baya roja MORTAL', 'Bayas rojo vivo pegadas a la rama, sin rabito. Unas pocas pueden matar.'),
        evitar=(ev(currant_twig(150, 286, 0.86), 'CUELGAN en racimo', 'Grosella roja', 'Ribes rubrum', daf_branch(150, 288, 0.8), 'PEGADAS a la rama', 'Mezereón', 'MORTAL', 'Qué evitar: mezereón por grosella'),
                ['Bayas rojas pegadas a la rama, sin rabito: no se tocan.', 'Ha tragado UNA sola baya: 112 ya. No provoques el vómito: volvería a quemar.']))


def act_leaf(x, y, a=0, s=1):
    out = line(x, y, *at((0, -58), x, y, a, s), stroke='#6a9a4a', sw=2.4 * s)
    for (d, an, k) in ((-58, 0, 1.0), (-52, -1.0, 0.86), (-52, 1.0, 0.86), (-24, -1.2, 0.66), (-24, 1.2, 0.66)):
        b = at((0, d), x, y, a, s)
        out += leaf(b[0], b[1], a + an, s * k, 62, 22, 'ovada', 'aserrado', teeth=8, tooth=4.4, color='#5f9a4a', pairs=5, petiole=5, sw=0.9)
    return out


def act_spike(x, y, s=1, fruit=False):
    out = line(x, y, x, y - 92 * s, stroke='#6a9a4a', sw=3 * s)
    if fruit:
        for k in range(12):
            sd = (-1) ** k
            w = (24 - k * 0.9) * s
            yy = y - (20 + k * 6.6) * s
            out += line(x, yy + 5 * s, x + sd * w, yy, stroke='#6a9a4a', sw=1.3 * s) + ellipse(x + sd * w, yy, 6.6 * s, 8 * s, 0, fill='#17151e', stroke=INK, sw=0.8) + circle(x + sd * w - 2 * s, yy - 3 * s, 1.7 * s, fill='#ffffff', stroke='none')
    else:
        for k in range(150):
            t = ((k * 37) % 150) / 150
            a = k * 2.4
            r = 24 * (0.5 + 0.5 * math.sin(math.pi * min(1, t + 0.15))) * s
            px, py = x + r * math.cos(a), y - (26 + t * 66) * s + r * 0.4 * math.sin(a)
            out += line(x, y - (26 + t * 66) * s, px, py, stroke='#d8dcc8', sw=0.8 * s) + circle(px, py, 2 * s, fill='#fdfcf4', stroke='#a8a888', sw=0.4)
    return out


def act_plant(x, y, s=1, fruit=True):
    out = line(x, y, x, y - 140 * s, stroke='#6a9a4a', sw=4 * s)
    for (h, a) in ((60, -1.05), (76, 1.05)):
        out += act_leaf(x, y - h * s, a, 0.86 * s)
    return out + act_spike(x, y - 124 * s, 0.98 * s, fruit)


def nab_twig(x, y, s=1):
    out = curve([(x, y), (x - 4 * s, y - 100 * s), (x + 6 * s, y - 200 * s)], '#5a9a42', 4 * s)
    for k in range(9):
        out += leaf(x, y - (26 + k * 21) * s, (-1) ** k * 0.95, 1.15 * s, 38, 13, 'ovada', 'aserrado', teeth=9, tooth=1, color='#6aa04a', pairs=4, petiole=2, sw=0.8)
    for (dx, h) in ((-34, 38), (36, 66), (-34, 120), (34, 148)):
        px, py = x + dx * s, y - h * s
        out += line(x, py - 16 * s, px, py - 10 * s, stroke='#5a9a42', sw=1.1) + circle(px, py, 10 * s, fill='#3a4a86', stroke=INK, sw=0.8) + circle(px, py + 5 * s, 3.6 * s, fill='#22305e', stroke='#8a9ac8', sw=0.8)
    return out


def actea():
    return pack(
        hoja=(act_leaf(150, 286, 0, 1.75), 'Hoja', 'Muy dividida', 'Hojas grandes, divididas varias veces, con dientes de sierra.'),
        flor=(act_spike(150, 286, 2.1), 'Flor', 'Espiga esponjosa', 'Una sola espiga corta y esponjosa de flores blancas, de mayo a julio.'),
        tallo=(act_plant(150, 286, 1.05, False), 'Planta', 'De 30 a 60 cm', 'Hierba de sombra de 30 a 60 cm, con pocas hojas grandes.'),
        raiz=(root_panel('rizoma', '#3a2c24', W=11, base=act_plant(150, 112, 0.3)) + T(284, 'negra: también TÓXICA', 11, 150, True, DANG), 'Raíz', 'Rizoma negro', 'Rizoma negro y retorcido. Es de lo más tóxico de la planta.'),
        fruto=(act_spike(150, 286, 2.1, True) + T(272, 'NEGRAS', 12, 232, True, DANG), 'Fruto', 'Racimo negro', 'Racimo tieso de bayas negras, brillantes y ovaladas. Tóxicas.'),
        evitar=(ev(nab_twig(150, 286, 1.0), 'SUELTAS; con redondel', 'Arándano', 'Vaccinium myrtillus', act_plant(150, 288, 0.9), 'NEGRAS, en RACIMO', 'Hierba de San Cristóbal', 'TÓXICA', 'Qué evitar: bayas en racimo'),
                ['El arándano es una mata leñosa con bayas sueltas. Baya negra en racimo, no se toca.', 'Ha comido bayas: 91 562 04 20. Confusión, ahogo o desmayo: 112.']))


SPECS = {'neret': neret, 'dafne': dafne, 'actea': actea}
