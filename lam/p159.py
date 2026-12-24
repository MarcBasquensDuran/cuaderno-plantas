from h6 import *
from p151 import gt_pod
from p150 import cup, nope


def gi_stem(x, y, s=1, H=200, a=0, fl=9):
    tx, ty = at((0, -H), x, y, a, s)
    out = line(x, y, tx, ty, stroke='#5a8a4a', sw=4 * s)
    for (h, sd, L) in ((0.3, 1, 70), (0.42, -1, 76), (0.55, 1, 60)):
        px, py = at((0, -H * h), x, y, a, s)
        out += line(px, py, *at((sd * L * 0.42, -H * h - L), x, y, a, s), stroke='#5a8a4a', sw=3 * s)
    for k in range(fl):
        px, py = at(((-1) ** k * 9, -H * 0.6 - k * 9.5), x, y, a, s)
        out += pea_flower(px, py, (0.98 - 0.05 * k) * s, '#f4cc18', a + (-1) ** k * 0.7)
    return out


def gi_plant(x, y, s=1):
    return ''.join(gi_stem(x + a * 14 * s, y, s * q, 200, a, 7) for (a, q) in ((-0.55, 0.88), (0.55, 0.88), (-0.24, 0.98), (0.24, 0.98), (0, 1.06)))


def go_leaf(x, y, a=0, s=1):
    return ''.join(leaf(x, y, a + d, s, 34, 10, 'oblanceolada', 'entero', color='#6a9a4a', vein='media', petiole=2, sw=0.7) for d in (-0.8, 0, 0.8))


def go_stem(x, y, s=1, H=190, a=0):
    out = line(x, y, *at((0, -H), x, y, a, s), stroke='#4f7f3a', sw=4.6 * s) + line(*at((1.2, 0), x, y, a, s), *at((1.2, -H), x, y, a, s), stroke='#8ab06a', sw=1 * s)
    for k in range(4):
        out += go_leaf(*at((0, -22 - k * 19), x, y, a, s), a + (-1) ** k * 1.0, 0.72 * s)
    for k in range(7):
        px, py = at(((-1) ** k * 10, -H * 0.52 - k * 13), x, y, a, s)
        out += pea_flower(px, py, (0.86 - 0.03 * k) * s, '#f0c418', a + (-1) ** k * 0.9)
    return out


def go_plant(x, y, s=1):
    return ''.join(go_stem(x + a * 14 * s, y, s * q, 190, a) for (a, q) in ((-0.62, 0.88), (0.62, 0.88), (-0.28, 0.98), (0.28, 0.98), (0, 1.06)))


def sect(x, y, r, five):
    if five:
        pts = []
        for k in range(10):
            R = r if k % 2 == 0 else r * 0.72
            pts.append((x + R * math.sin(k * 0.6283), y - R * math.cos(k * 0.6283)))
        return path(poly(pts), fill='#5a8a3a', stroke=INK, sw=1.4) + circle(x, y, r * 0.55, fill='#d8e4b0', stroke='#8aa060', sw=1)
    return circle(x, y, r, fill='#5a8a4a', stroke=INK, sw=1.4) + circle(x, y, r * 0.72, fill='#d8e4b0', stroke='#8aa060', sw=1) + circle(x, y, r * 0.3, fill='#f4f4e8', stroke='none')


def ginesta():
    fib = ''.join(line(56 + k * 9, 236, 50 + k * 11, 92, stroke='#5a8a4a', sw=5) for k in range(5)) + line(48, 176, 106, 172, stroke='#a8784a', sw=6) + path('M122 160 L150 160 M140 150 L152 160 L140 170', stroke=OK, sw=4) + ''.join(curve([(176, 100), (190 + k * 5, 160), (172 + k * 9, 232)], ('#e8dcb0', '#d8c890')[k % 2], 3.4) for k in range(10)) + T(262, 'en remojo, unos 8–10 días', 11.5, 150, True) + T(281, 'el agua queda TÓXICA', 11, 150, True, DANG)
    seeds = gt_pod(84, 72, 2.0, 0.05) + ''.join(ellipse(166 + (k % 4) * 28, 124 + (k // 4) * 32, 9, 7, 0.3, fill='#8a5a2a', stroke=INK, sw=1) for k in range(8)) + T(248, '7 u 8 semillas: un niño', 12, 150, True, DANG) + T(266, 'en urgencias', 12, 150, True, DANG)
    return pack(
        hoja=(line(110, 292, 110, 70, stroke='#5a8a4a', sw=13) + leaf(116, 150, 0.7, 1.0, 64, 11, 'lanceolada', color='#6a9a5a', pairs=3, petiole=2, sw=0.9) + sect(218, 172, 40, False) + T(236, 'corte: REDONDO', 11, 218, True), 'Tallo', 'Como un junco', 'Tallo verde, redondo y liso como un junco, casi sin hojas.'),
        flor=(line(150, 292, 150, 180, stroke='#5a8a4a', sw=7) + pea_flower(150, 176, 3.7, '#f4cc18', 0), 'Flor', 'Grande y perfumada', 'Flor amarilla grande, muy perfumada.'),
        tallo=(gi_plant(150, 290, 0.96), 'Planta', 'De 1 a 3 m', 'Mata de uno a tres metros, casi sin hojas.'),
        raiz=(fib, 'Fibra', 'Como el lino', 'Las varas, en remojo, sueltan una fibra fuerte. El agua queda tóxica.'),
        fruto=(seeds, 'Fruto', 'Lo MÁS TÓXICO', 'Las semillas son lo más tóxico: siete u ocho mandaron a un niño a urgencias.'),
        evitar=(ev(gi_plant(150, 280, 0.72), 'para mirar y para fibra', 'En el monte', 'con guantes', cup(146, 184, 1.2, '#d8c040') + nope(), 'flores en INFUSIÓN', 'Tomarla', 'convulsiones', 'Qué evitar: tomar gayomba'),
                ['No la tomes ni aunque ponga «retama» en un libro.', 'Ha comido semillas: 91 562 04 20, y di cuántas. Convulsiones o respira mal: 112.']))


def godua():
    broom_ = line(150, 60, 150, 176, stroke='#a8784a', sw=9) + ''.join(curve([(150 + d * 0.3, 170), (150 + d * 0.7, 216), (150 + d, 262)], ('#4f7f3a', '#6a9a4a')[k % 2], 3) for k, d in enumerate(range(-44, 46, 5))) + line(134, 178, 166, 178, stroke='#c8a060', sw=7) + T(284, 'escobas de ramas', 11.5, 150, True)
    pod = lambda x, a: gt_pod(x, 78, 1.8, a) + ''.join(line(*at((sd * 14, 20 + k * 11), x, 78, a, 1), *at((sd * 25, 16 + k * 11), x, 78, a, 1), stroke='#8a7a6a', sw=1.2) for sd in (-1, 1) for k in range(10))
    return pack(
        hoja=(go_leaf(104, 172, 0, 2.7) + sect(222, 160, 38, True) + T(226, 'tallo: 5 CANTOS', 11, 222, True) + T(226, 'de TRES en tres', 11, 100, True), 'Hoja y tallo', 'Tres hojitas; 5 cantos', 'Hojitas de tres en tres y tallo con cinco cantos.'),
        flor=(line(150, 292, 150, 180, stroke='#4f7f3a', sw=6) + pea_flower(150, 176, 3.4, '#f0c418', 0), 'Flor', 'Amarilla', 'Flor amarilla, con poco perfume.'),
        tallo=(go_plant(150, 290, 0.96), 'Planta', 'En suelo SIN cal', 'Mata de uno a dos metros, en suelos sin cal.'),
        raiz=(broom_, 'Uso', 'La escoba', 'Con sus ramas se hacían escobas.'),
        fruto=(pod(104, 0.1) + pod(196, -0.1) + T(264, 'PELOS solo en el borde', 11.5, 150, True), 'Fruto', 'Vaina negra', 'Vaina negra con pelos solo en el borde.'),
        evitar=(ev(sect(150, 146, 52, False) + T(226, 'liso, como un junco', 13), 'REDONDO', 'Gayomba', 'tóxica', sect(150, 146, 52, True) + T(226, 'se notan al girarlo', 13), '5 CANTOS', 'Escoba', 'TÓXICA para el corazón', 'Dos retamas: las dos tóxicas', left_warn=True),
                ['Frena el corazón y contrae el útero: nunca en el embarazo ni con medicinas del corazón.', 'Desmayo, pulso raro o embarazo: 112. Dudas: 91 562 04 20.']))


def ar_spiny(x, y, s=1, H=190, a=0, fl=True):
    out = line(x, y, *at((0, -H), x, y, a, s), stroke='#8a9a7a', sw=4.4 * s)
    n = int(H / 21)
    for k in range(n):
        px, py = at((0, -16 - k * 20), x, y, a, s)
        sd = (-1) ** k
        L = (46 - k * 2.4) * s
        b = a + sd * 1.0
        ex, ey = px + L * math.sin(b), py - L * math.cos(b)
        out += path(poly([(px - 2.4 * s, py + 2 * s), (ex, ey), (px + 2.4 * s, py - 2 * s)]), fill='#8a9a7a', stroke=INK, sw=0.7)
        if fl:
            out += ''.join(pea_flower(px + (ex - px) * t, py + (ey - py) * t - 5 * s, 0.56 * s, '#f0c830', a + (j - 1) * 0.7) for j, t in enumerate((0.3, 0.55, 0.75)))
    return out


def ar_plant(x, y, s=1):
    return ''.join(ar_spiny(x + a * 16 * s, y, s * q, 180, a) for (a, q) in ((-0.95, 0.72), (0.95, 0.72), (-0.5, 0.86), (0.5, 0.86), (0, 0.98)))


def flame(x, y, s=1):
    return path(smooth([(x, y), (x - 34 * s, y - 26 * s), (x - 26 * s, y - 66 * s), (x - 8 * s, y - 84 * s), (x - 4 * s, y - 128 * s), (x + 20 * s, y - 88 * s), (x + 36 * s, y - 44 * s), (x + 26 * s, y - 12 * s)]), fill='#e8702a', stroke=INK, sw=1.2) + path(smooth([(x, y - 4 * s), (x - 16 * s, y - 24 * s), (x - 4 * s, y - 64 * s), (x + 16 * s, y - 34 * s), (x + 12 * s, y - 10 * s)]), fill='#f8d040', stroke='none')


def argelaga():
    oven = path('M60 250 L60 170 A90 90 0 0 1 240 170 L240 250 Z', fill='#c88a62', stroke=INK, sw=1.4) + path('M108 250 L108 200 A42 42 0 0 1 192 200 L192 250 Z', fill='#2a1a14', stroke=INK, sw=1.2) + flame(150, 248, 0.62) + T(276, 'solo para ENCENDER el horno', 11.5, 150, True)
    house = path(poly([(90, 190), (150, 130), (210, 190)]), fill='#b8604a', stroke=INK, sw=1.2) + path(poly([(100, 190), (200, 190), (200, 256), (100, 256)]), fill='#f0e4cc', stroke=INK, sw=1.2) + path(poly([(138, 214), (162, 214), (162, 256), (138, 256)]), fill='#8a5a3a', stroke=INK, sw=1)
    return pack(
        hoja=(ar_spiny(150, 292, 1.35, 170, 0, False) + ''.join(leaf(150 + sd * 5, 250 - k * 54, sd * 0.6, 0.9, 26, 7, 'eliptica', color='#7a9a5a', vein='media', petiole=1, sw=0.7) for k in range(4) for sd in (-1, 1)), 'Pinchos', 'Fuertes y grises', 'Pinchos fuertes y grises, con hojitas que caen pronto.'),
        flor=(line(60, 256, 246, 118, stroke='#8a9a7a', sw=8) + ''.join(pea_flower(88 + k * 32, 232 - k * 24, 1.35, '#f0c830', (-1) ** k * 0.4) for k in range(5)), 'Flor', 'Amarilla en FEBRERO', 'Flores amarillas ya en febrero, pegadas a los pinchos.'),
        tallo=(ar_plant(150, 290, 1.0), 'Planta', 'Mata de pinchos', 'Mata de medio metro a dos metros, toda de pinchos.'),
        raiz=(oven, 'Uso', 'La leña del horno', 'Era la leña para encender los hornos de pan.'),
        fruto=(''.join(gt_pod(76 + k * 50, 88 + (k % 2) * 14, 1.4, 0.08 * (k - 1.5)) for k in range(4)) + T(256, 'vaina con bultos', 11, 150, True) + T(276, 'no se come', 10.5), 'Fruto', 'Vaina estrecha', 'Vainas estrechas donde se notan las semillas.'),
        evitar=(ev(house, 'LEJOS: casa despejada', 'Sin aliagas', 'desbrozada en invierno', house + ar_plant(64, 262, 0.42) + ar_plant(236, 262, 0.42) + flame(64, 214, 0.42) + flame(236, 214, 0.42), 'JUNTO a casa', 'Aliagas pegadas', 'arden como gasolina', 'Qué evitar: aliagas junto a casa'),
                ['Del 15 de marzo al 15 de octubre, ni fuego en el bosque ni a menos de 500 m sin permiso.', 'Fuego: 112. Pincho clavado que se hincha: médico.']))


SPECS = {'ginesta': ginesta, 'godua': godua, 'argelaga': argelaga}
