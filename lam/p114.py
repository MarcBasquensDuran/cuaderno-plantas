from h6 import *
from p16 import foxglove_rosette
from p24 import belladonna


def ram_leaf(x, y, a=0, s=1, under=False):
    c = '#4f8048' if not under else '#c89a70'
    out = leaf(x, y, a, s, 74, 26, 'obovada', 'festoneado', teeth=9, tooth=3.5, color=c, pairs=6, petiole=10, hairs=True, sw=0.9)
    for k in range(5):
        for sd in (-1, 1):
            p = at((sd * (6 + (k % 3) * 3), -16 - k * 11), x, y, a, s)
            q = at((sd * (13 + (k % 3) * 2), -21 - k * 11), x, y, a, s)
            out += line(*p, *q, stroke=dark(c, 0.3), sw=0.8 * s)
    return out


def ram_flower(x, y, r=20):
    out = radial_flower(x, y, r, 5, '#a884d8', 'ancho', center='#f0a030', cr=r * 0.24, sw=0.8)
    return out + path(poly([(x - r * 0.13, y), (x, y - r * 0.4), (x + r * 0.13, y)]), fill='#f4d040', stroke=INK, sw=0.5)


def ram_plant(x, y, s=1, flowers=True):
    out = ''
    if flowers:
        for (dx, h) in ((-34, 118), (4, 140), (40, 112)):
            out += curve([(x, y - 8 * s), (x + dx * 0.5 * s, y - h * 0.55 * s), (x + dx * s, y - h * s)], '#a86a5a', 1.8 * s) + ram_flower(x + dx * s, y - h * s, 17 * s)
    for a in (-1.75, -1.25, -0.75, -0.25, 0.25, 0.75, 1.25, 1.75):
        out += ram_leaf(x, y, a, 0.72 * s)
    return out


def orella_os():
    dry = ''.join(leaf(150, 218, a, 0.8, 44, 9, 'obovada', 'ondulado' if False else 'entero', color='#8a7a50', pairs=3, petiole=4, sw=0.8) for a in (-1.6, -1.1, -0.6, 0, 0.6, 1.1, 1.6))
    return pack(
        hoja=(ram_leaf(96, 232, 0, 1.75) + ram_leaf(212, 232, 0, 1.75, True) + T(268, 'por encima', 10.5, 96) + T(268, 'por debajo: pelo rojizo', 10.5, 212), 'Hoja', 'Muy arrugada', 'Hojas muy arrugadas, de borde festoneado, con pelos rojizos por debajo y en el rabillo.'),
        flor=(line(150, 292, 150, 170, stroke='#a86a5a', sw=4) + ram_flower(150, 158, 68), 'Flor', 'Lila con pico amarillo', 'Cinco pétalos lilas y un pico amarillo en el centro, de abril a junio.'),
        tallo=(rock_wall(232) + ram_plant(150, 236, 1.1), 'Planta', 'Roseta en la roca', 'Roseta plana agarrada a una grieta de roca a la sombra. El tallo de la flor no lleva hojas.'),
        raiz=(rock_wall(222) + dry + T(100, 'en verano se seca y se encoge', 10.5) + T(118, 'con la lluvia REVIVE', 11.5, 150, True), 'Resucita', 'Planta seca en agosto', 'En sequía se arruga y parece muerta. Cuando llueve, vuelve a estar verde.'),
        fruto=(line(150, 270, 150, 200, stroke='#a86a5a', sw=4) + path(smooth([(136, 200), (132, 160), (148, 108), (152, 108), (168, 160), (164, 200)]), fill='#a88a5a', stroke=INK, sw=1.2) + line(150, 198, 150, 112, stroke='#6a5434', sw=1) + T(290, 'cápsula con semillas como polvo', 10.5, 150), 'Fruto', 'Cápsula en punta', 'Una cápsula alargada con semillas diminutas. No las recojas.'),
        evitar=(ev(rock_wall(232) + ram_plant(150, 236, 1.0), 'en ROCA; solo se mira', 'Oreja de oso', 'NO se recoge', foxglove_rosette(150, 285, 1.0), 'GRANDE, gris; en el SUELO', 'Dedalera', 'Digitalis: MORTAL', 'Qué evitar: dedalera, MORTAL', left_warn=True),
                ['La oreja de oso solo vive aquí y en el Pirineo francés. Una foto y nada más.', 'Has tomado una hoja y tienes náuseas, pulso raro o ves amarillo: 112. Podría ser dedalera.']))


def scr_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 88, 34, 'ovada', 'aserrado', teeth=13, tooth=4, color='#4f7f44', pairs=6, petiole=16, sw=0.9)


def scr_flower(x, y, s=1, a=0):
    out = path(smooth(tf([(-9, 8), (-13, -4), (-9, -14), (0, -17), (9, -14), (13, -4), (9, 8), (0, 12)], x, y, a, s)), fill='#a8b070', stroke=INK, sw=0.9)
    out += path(smooth(tf([(-11, -8), (-9, -20), (-1, -24), (1, -24), (9, -20), (11, -8), (0, -4)], x, y, a, s)), fill='#7a3a30', stroke=INK, sw=0.9)
    out += path(smooth(tf([(-7, 10), (-5, 18), (5, 18), (7, 10)], x, y, a, s)), fill='#c0c488', stroke=INK, sw=0.7)
    for d in (-3, 3):
        p = at((d, 4), x, y, a, s)
        out += circle(p[0], p[1], 1.8 * s, fill='#f0e080', stroke=INK, sw=0.4)
    return out


def scr_plant(x, y, s=1):
    out = line(x, y, x, y - 205 * s, stroke='#7a7a4a', sw=4 * s)
    for (h, k) in ((26, 0.66), (62, 0.6), (96, 0.46)):
        for sd in (-1, 1):
            b = at((sd * 6, -4), x, y - h * s, 0, s)
            out += scr_leaf(b[0], b[1], sd * 1.15, k * s)
    for (h, L) in ((128, 30), (150, 25), (172, 19), (192, 12)):
        for sd in (-1, 1):
            e = (x + sd * L * s, y - (h + 12) * s)
            out += line(x, y - h * s, e[0], e[1], stroke='#7a7a4a', sw=1.2 * s) + scr_flower(e[0], e[1], 0.42 * s, sd * 0.3)
    return out + scr_flower(x, y - 212 * s, 0.42 * s)


def escrofularia():
    knots = ''.join(ellipse(96 + k * 27, 146 + (k % 2) * 10, 17, 13, 0.2 * (-1) ** k, fill='#b89468', stroke=INK, sw=1) for k in range(5))
    return pack(
        hoja=(scr_leaf(150, 246, 0, 1.75) + T(290, 'borde DENTADO; huele mal', 10.5), 'Hoja', 'Dentada, de mal olor', 'Hojas opuestas, en triángulo o corazón, con dientes. Frotadas huelen mal.'),
        flor=(scr_flower(150, 170, 3.4) + T(262, 'casco pardo rojizo, de 1 cm', 10.5), 'Flor', 'Un casco pequeño', 'Flor de 1 cm, verde con un casco pardo rojizo. La visitan mucho las avispas.'),
        tallo=stem('cuadrado', '#8a8a54', 'opuestas', 'hojas de DOS en dos', False, 'Tallo', 'Cuadrado', 'Tallo cuadrado, de 50 a 120 cm. El de la especie de agua tiene alas en las esquinas.'),
        raiz=(root_panel('fibrosa', '#a88a60', L=110, base=shoot_base(150, 110, '#8a8a54', 40)) + knots + T(284, 'NUDOS en la raíz', 10.5, 150, True), 'Raíz', 'Con nudos', 'Raíz corta y nudosa: de ahí el nombre «nodosa».'),
        fruto=(''.join(path(smooth(tf([(-16, 14), (-17, -6), (-3, -28), (3, -28), (17, -6), (16, 14), (0, 20)], 82 + k * 68, 170, 0, 1.15)), fill='#9a8a5a', stroke=INK, sw=1) + line(82 + k * 68, 190, 82 + k * 68, 142, stroke='#5a4a2a', sw=0.8) for k in range(3)) + T(236, 'cápsulas SECAS en punta'), 'Fruto', 'Cápsulas secas', 'Cápsulas pardas y secas. La belladona da bayas negras y jugosas.'),
        evitar=(ev(scr_plant(150, 288, 1.0), 'tallo CUADRADO; hoja DENTADA', 'Escrofularia', 'solo por fuera', belladonna(150, 285, 1.0), 'hoja LISA; baya NEGRA', 'Belladona', 'Atropa: MORTAL', 'Qué evitar: belladona, MORTAL', left_warn=True),
                ['Las dos dan flores pardas en bosques frescos. Mira el tallo, el borde de la hoja y el tamaño de la flor.', 'Pupilas grandes, boca seca, confusión o latidos rápidos: 112 YA.']))


def pru_head(x, y, s=1):
    out = ''
    for r in range(6):
        w = 20 - r * 1.6
        for sd in (-1, 0, 1):
            out += path(smooth(tf([(-9, 5), (-10, -4), (0, -11), (10, -4), (9, 5), (0, 8)], x + sd * w * 0.62 * s, y - r * 13 * s, 0, s * 0.9)), fill=('#7a5a5a', '#8a9a5a')[(r + abs(sd)) % 2], stroke=INK, sw=0.7)
        for sd in (-1, 1):
            if r < 5:
                out += labiate_flower(x + sd * (w + 1) * s, y - (r * 13 + 2) * s, 0.5 * s, '#7a5ab8', sd * 0.8)
    return out


def pru_leaf(x, y, a=0, s=1, P=12):
    return leaf(x, y, a, s, 70, 19, 'ovada', 'entero', color='#5a8a48', pairs=4, petiole=P, sw=0.9)


def pru_plant(x, y, s=1):
    out = ''
    for (dx, h) in ((-44, 96), (0, 128), (46, 92)):
        out += curve([(x, y), (x + dx * 0.6 * s, y - h * 0.4 * s), (x + dx * s, y - h * s)], '#8a6a5a', 3 * s)
        for sd in (-1, 1):
            out += pru_leaf(x + dx * 0.72 * s, y - h * 0.48 * s, sd * 1.05, 0.5 * s, 4)
            out += pru_leaf(x + dx * s, y - (h - 2) * s, sd * 1.35, 0.42 * s, 0)
        out += pru_head(x + dx * s, y - (h + 8) * s, 0.62 * s)
    for a in (-1.35, 1.35):
        out += pru_leaf(x, y, a, 0.7 * s)
    return out


def ajuga(x, y, s=1):
    out = line(x, y, x, y - 170 * s, stroke='#7a8a5a', sw=3.5 * s)
    for a in (-1.3, -0.9, 0.9, 1.3):
        out += leaf(x, y, a, 0.8 * s, 74, 19, 'obovada', 'entero', color='#5f7a4a', pairs=4, petiole=10, sw=0.9)
    for k in range(5):
        h = 58 + k * 26
        for sd in (-1, 1):
            out += leaf(x, y - h * s, sd * 1.05, 0.42 * s, 50, 17, 'ovada', 'entero', color='#6a6a7a', pairs=3, petiole=0, sw=0.8)
            out += path(smooth(tf([(-3, 0), (-3, -9), (-10, -15), (0, -20), (10, -15), (3, -9), (3, 0)], x + sd * 9 * s, y - (h + 5) * s, sd * 0.8, 0.9 * s)), fill='#4a6ad0', stroke=INK, sw=0.6)
    return out


def prunella():
    return pack(
        hoja=(pru_leaf(98, 238, -0.1, 2.0) + pru_leaf(206, 238, 0.1, 2.0) + T(284, 'de DOS en dos, poco olor', 10.5), 'Hoja', 'Ovalada y sencilla', 'Hojas ovaladas, opuestas, casi sin dientes y casi sin olor.'),
        flor=(line(150, 292, 150, 236, stroke='#8a6a5a', sw=5) + pru_leaf(150, 246, -1.35, 0.95, 0) + pru_leaf(150, 246, 1.35, 0.95, 0) + pru_head(150, 226, 1.75) + T(290, 'dos hojas justo DEBAJO', 10.5, 226), 'Flor', 'Piña violeta', 'Espiga corta y gruesa como una piñita, con flores violeta de dos labios.'),
        tallo=stem('cuadrado', '#8a6a5a', 'opuestas', 'bajo: 10–30 cm', False, 'Tallo', 'Cuadrado', 'Tallo cuadrado, bajo, que se tumba y enraíza.'),
        raiz=(root_panel('rizoma', '#b8a078', W=7, base=pru_leaf(150, 128, -0.6, 0.7) + pru_leaf(150, 128, 0.6, 0.7), labels=((150, 142, 206, 256, 'se extiende sola'),)), 'Raíz', 'Rastrera', 'Tallos rastreros finos con raicillas: tapiza el césped.'),
        fruto=(line(150, 288, 150, 236, stroke='#7a6040', sw=4) + ''.join(path(smooth(tf([(-9, 5), (-10, -4), (0, -11), (10, -4), (9, 5), (0, 8)], 150 + sd * 20, 232 - r * 22, 0, 1.6)), fill='#8a6a44', stroke=INK, sw=0.8) for r in range(6) for sd in (-1, 0, 1)) + T(76, 'piñita SECA todo el invierno', 10.5), 'Fruto', 'Piñita seca', 'La espiga seca queda en pie. Cada casilla guarda cuatro semillas.'),
        evitar=(ev(pru_plant(150, 285, 1.0), 'PIÑITA en la punta', 'Prunela', 'Prunella vulgaris', ajuga(150, 285, 1.0), 'flores azules en todo el tallo', 'Búgula', 'Ajuga reptans', 'Prunela y búgula', False, True),
                ['La búgula no es peligrosa, pero no es la que buscas.', 'Herida profunda, sucia o de mordisco: agua, jabón y al médico.']))


SPECS = {'orella-os': orella_os, 'escrofularia': escrofularia, 'prunella': prunella}
