from h6 import *
from p42 import leek
from p48 import colchicum, colchicum_flower
from p54 import arrow_leaf
from p101 import nar_plant


def sar_leaf(x, y, a=0, s=1, under=False):
    c = '#5a8f42' if not under else '#c8d8b8'
    out = line(*at((0, 0), x, y, a, s), *at((0, 40), x, y, a, s), stroke='#8aa860', sw=2.4 * s)
    out += path(smooth(tf([(0, 0), (-16, 4), (-40, 14), (-30, -14), (-24, -40), (-12, -72), (0, -92), (12, -72), (24, -40), (30, -14), (40, 14), (16, 4)], x, y, a, s), k=0.4), fill=c, stroke=INK, sw=1)
    for p in ((0, -86), (-22, -28), (22, -28), (-28, 6), (28, 6)):
        out += line(x, y, *at(p, x, y, a, s), stroke=dark(c, 0.35), sw=0.9)
    if under:
        for k in range(46):
            px, py = (k * 37 % 44) - 22, -(k * 23 % 70)
            if abs(px) < 24 + py * 0.22:
                q = at((px, py), x, y, a, s)
                out += circle(q[0], q[1], 1.5 * s, fill='#ffffff', stroke='none')
    return out


def sar_spike(x, y, s=1, L=80):
    out = line(x, y, x, y - L * s, stroke='#8aa860', sw=2.4 * s)
    for k in range(34):
        w = 9 * (1 - k / 44)
        out += circle(x + w * math.sin(k * 2.1) * s, y - (4 + k * L / 34) * s, 3.4 * s, fill=('#a8c078', '#98b068')[k % 2], stroke='#5a7a3a', sw=0.4)
    return out


def sar_plant(x, y, s=1):
    out = ''
    for (dx, h) in ((-40, 130), (0, 170), (42, 126)):
        out += curve([(x, y), (x + dx * 0.5 * s, y - h * 0.4 * s), (x + dx * s, y - h * 0.6 * s)], '#8aa860', 3.4 * s) + sar_spike(x + dx * s, y - h * 0.58 * s, s, h * 0.42)
        for k in range(2):
            t = 0.25 + k * 0.18
            for sd in (-1, 1):
                out += sar_leaf(*at((sd * 14, -8), x + dx * t * 1.4 * s, y - h * t * s, 0, s), sd * 1.0, 0.4 * s)
    return out


def sarro():
    return pack(
        hoja=(sar_leaf(94, 208, 0, 1.35) + sar_leaf(212, 208, 0, 1.35, True) + T(286, 'punta de FLECHA', 10.5, 94) + T(286, 'HARINA debajo', 10.5, 212, True), 'Hoja', 'Flecha con harina', 'Hojas en punta de flecha, con un polvillo harinoso por debajo.'),
        flor=(sar_spike(150, 288, 2.1, 96) + T(180, 'SIN hojas', 10.5, 226) + T(194, 'entre las flores', 10.5, 226), 'Flor', 'Espiga verde', 'Espiga verde sin hojas, en la punta.'),
        tallo=(sar_plant(150, 286, 1.12), 'Planta', 'Junto a las majadas', 'Mata de 20 a 60 cm donde ha dormido el ganado.'),
        raiz=(root_panel('pivotante', '#c8a068', W=17, base=sar_leaf(150, 88, -0.6, 0.45) + sar_leaf(150, 88, 0.6, 0.45), labels=((150, 175, 206, 256, 'perenne: rebrota'),)), 'Raíz', 'Gruesa', 'Raíz gruesa y amarillenta. Vive muchos años: corta, no arranques.'),
        fruto=(''.join(circle(74 + (k % 6) * 30, 140 + (k // 6) * 30, 5, fill='#2a2420', stroke=INK, sw=0.6) for k in range(18)) + T(236, 'semillas negras, de 2 mm'), 'Fruto', 'Semillas negras', 'Semillitas negras y brillantes.'),
        evitar=(ev(sar_plant(150, 286, 1.0), 'HARINA; hojas en TALLO', 'Zurrón', 'siempre cocido', ''.join(arrow_leaf(150 + dx, 210 + dy, a, 0.95) for (dx, dy, a) in ((-34, 6, -0.45), (0, 0, 0), (34, 6, 0.45))), 'LISA; sale del SUELO', 'Aro', 'QUEMA la boca', 'Qué evitar: aro, tóxico'),
                ['Pasa el dedo por debajo de la hoja: el zurrón suelta harina. El aro, no.', 'En los mismos corrales crecen acónito y vedegambre, mortales. Hormigueo en la boca: 112.']))


def all_umbel(x, y, r=40, n=26, col='#d8a8d8', fr=0.13, round_=True):
    out = ''
    for k in range(n):
        a = k * 2.39996
        rr = r * math.sqrt((k + 0.5) / n)
        ex, ey = x + rr * math.cos(a), y + rr * math.sin(a) * (1 if round_ else 0.7)
        out += line(x, y + (0 if round_ else r * 0.7), ex, ey, stroke='#8aa870', sw=0.6)
    for k in range(n):
        a = k * 2.39996
        rr = r * math.sqrt((k + 0.5) / n)
        ex, ey = x + rr * math.cos(a), y + rr * math.sin(a) * (1 if round_ else 0.7)
        out += radial_flower(ex, ey, r * fr, 6, col, 'oval', center='#f4f0c0', cr=max(1, r * fr * 0.24), sw=0.4)
    return out


def bulb(x, y, s=1, kids=True, holes=False):
    out = ''
    if kids:
        for (dx, dy) in ((-26, 8), (26, 8), (-18, 24), (18, 24)):
            out += ellipse(x + dx * s, y + dy * s, 8 * s, 10 * s, 0, fill='#e8dcc0', stroke=INK, sw=0.8)
    out += path(smooth([(x - 7 * s, y - 36 * s), (x - 11 * s, y - 20 * s), (x - 24 * s, y), (x - 19 * s, y + 22 * s), (x, y + 28 * s), (x + 19 * s, y + 22 * s), (x + 24 * s, y), (x + 11 * s, y - 20 * s), (x + 7 * s, y - 36 * s)]), fill='#f4ecd8', stroke=INK, sw=1.1)
    if holes:
        for k in range(18):
            px, py = (k * 17 % 34) - 17, (k * 11 % 36) - 14
            out += circle(x + px * s, y + py * s, 1.4 * s, fill='#a88a60', stroke='none')
    return out + ''.join(line(x + k * 4 * s, y + 27 * s, x + k * 8 * s, y + 46 * s, stroke='#b8a078', sw=1) for k in range(-3, 4))


def por_plant(x, y, s=1):
    out = ''
    for (sd, h, a) in ((-1, 14, 0.75), (1, 26, 0.7), (-1, 42, 0.55), (1, 56, 0.5)):
        out += leaf(x, y - h * s, sd * a, s, 118, 8, 'lineal', color='#7a9f78', vein='media', pairs=0, petiole=0, sw=0.8)
    out += line(x, y, x, y - 178 * s, stroke='#8aa880', sw=5 * s) + all_umbel(x, y - 184 * s, 30 * s, 34)
    return out


def porradell():
    clean = path(smooth([(70, 250), (66, 170), (72, 120), (84, 118), (90, 170), (96, 118), (108, 118), (110, 172), (120, 128), (130, 132), (126, 200), (120, 250)], k=0.35), fill='#f0c8a8', stroke=INK, sw=1.1) + ''.join(circle(60 + (k * 23) % 76, 200 + (k * 31) % 60, 5 + k % 3, fill='#e8f4fa', stroke='#7aa8c0', sw=0.8) for k in range(10)) + leaf(212, 250, 0.2, 1, 130, 9, 'lineal', color='#7a9f78', vein='media', pairs=0, petiole=0) + ''.join(path(smooth([(196 + k * 16, 112), (190 + k * 16, 100), (200 + k * 16, 90), (194 + k * 16, 78)], False), stroke='#8a9a6a', sw=1.6) for k in range(3))
    return pack(
        hoja=(leaf(120, 280, -0.12, 1.45, 135, 11, 'lineal', color='#7a9f78', vein='media', pairs=0, petiole=0) + leaf(180, 280, 0.12, 1.45, 135, 11, 'lineal', color='#7a9f78', vein='media', pairs=0, petiole=0) + T(74, 'PLANA; huele a AJO', 11, 150, True), 'Hoja', 'Plana, con olor a ajo', 'Hojas planas con quilla, como las del puerro. Huelen a ajo.'),
        flor=(line(150, 292, 150, 200, stroke='#8aa880', sw=7) + all_umbel(150, 156, 76, 60, '#d8a8d8', 0.12), 'Flor', 'Bola lila', 'Bola de muchas florecitas lila sobre un tallo de hasta un metro.'),
        tallo=(por_plant(150, 288, 1.05), 'Planta', 'Como un puerro', 'Un puerro delgado en márgenes, viñas y olivares.'),
        raiz=(root_panel('ninguna', '#e8dcc0', base=por_plant(150, 112, 0.36)) + bulb(150, 178, 1.35) + T(268, 'con BULBILLOS; huele a ajo', 10.5), 'Bulbo', 'Con hijitos', 'Bulbo blanco rodeado de bulbillos, con olor a ajo.'),
        fruto=(clean + T(278, 'lávate y huele CADA UNO', 11, 150, True, DANG), 'La prueba', 'Dedos limpios', 'Tus dedos ya huelen a ajo y te engañan. Lávate y huele cada planta.'),
        evitar=(ev(por_plant(150, 288, 0.95), 'huele a AJO', 'Ajo porro', 'uno a uno', colchicum(150, 285, 1.1), 'NO huele', 'Cólquico', 'Colchicum: MORTAL', 'Qué evitar: cólquico, MORTAL', left_warn=True),
                ['Sin olor a ajo en una sola planta, tira TODO el puñado. Cocerlo no quita el veneno.', 'Vómitos y diarrea fuertes horas después: 112 YA, aunque luego mejores.']))


def ros_plant(x, y, s=1):
    out = ''
    for a in (-0.85, -0.45, 0.45, 0.85):
        out += leaf(x, y, a, s, 105, 6, 'lineal', color='#6a9a58', vein='media', pairs=0, petiole=0, sw=0.8)
    out += line(x, y, x, y - 145 * s, stroke='#8aa870', sw=3 * s)
    for k in range(9):
        a = -1.2 + k * 0.3
        e = at((0, -38), x, y - 144 * s, a, s)
        out += line(x, y - 144 * s, *e, stroke='#8aa870', sw=1 * s) + radial_flower(*e, 12 * s, 6, '#f0a8c8', 'oval', center='#f8f0c0', cr=3 * s, sw=0.6)
    return out


def all_rosat():
    big = ''
    for k in range(7):
        a = -1.15 + k * 0.383
        e = at((0, -92), 150, 238, a, 1)
        big += line(150, 238, *e, stroke='#8aa870', sw=2.4)
    for k in range(7):
        a = -1.15 + k * 0.383
        e = at((0, -92), 150, 238, a, 1)
        big += radial_flower(*e, 29, 6, '#f0a8c8', 'oval', center='#f8f0c0', cr=6, stamens=6)
    return pack(
        hoja=(''.join(leaf(150, 274, a, 1.4, 130, 8, 'lineal', color='#6a9a58', vein='media', pairs=0, petiole=0) for a in (-0.45, 0, 0.45)) + T(290, 'planas y estrechas; AJO', 10.5), 'Hoja', 'Estrecha', 'Hojas planas y estrechas, casi todas abajo, con olor a ajo.'),
        flor=(line(150, 292, 150, 238, stroke='#8aa870', sw=4) + big, 'Flor', 'Campanitas rosas', 'De 5 a 30 flores rosas grandes, de 6 pétalos, en la punta de un solo tallo.'),
        tallo=(ros_plant(150, 286, 1.12), 'Planta', 'Pequeña y rosa', 'Planta de 20 a 60 cm en prados secos y viñas.'),
        raiz=(root_panel('ninguna', '#e8dcc0', base=ros_plant(150, 112, 0.36)) + bulb(150, 178, 1.3, False, True) + T(262, 'piel con AGUJERITOS', 10.5, 150, True), 'Bulbo', 'Piel de colador', 'Bulbo pequeño con la piel llena de agujeritos. Déjalo en tierra.'),
        fruto=(line(150, 290, 150, 230, stroke='#8aa870', sw=4) + ''.join(line(150, 230, *at((0, -70), 150, 230, a, 1), stroke='#a89a6a', sw=1.6) + ellipse(*at((0, -76), 150, 230, a, 1), 11, 13, a, fill='#c8b880', stroke=INK, sw=0.9) for a in (-1.0, -0.5, 0, 0.5, 1.0)) + T(90, 'cápsulas de tres partes'), 'Fruto', 'Cápsulas', 'Cápsulas secas con semillas negras.'),
        evitar=(ev(ros_plant(150, 286, 1.0), 'racimo en TALLO; a AJO', 'Ajo rosado', 'solo en flor', ''.join(colchicum_flower(150 + dx, 275, 1.25) for dx in (-34, 0, 34)), 'sale del SUELO, en otoño', 'Cólquico', 'Colchicum: MORTAL', 'Qué evitar: cólquico, MORTAL'),
                ['Solo en flor y oliendo cada uno con los dedos limpios.', 'Vómitos y diarrea fuertes horas después de comer ajos silvestres: 112 YA.']))


SPECS = {'sarro': sarro, 'porradell': porradell, 'all-rosat': all_rosat}
