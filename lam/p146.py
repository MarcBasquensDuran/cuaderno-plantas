from h6 import *
from p37 import potato_plant_soil
from p49 import jerusalem_plant, jerusalem_tuber


def clo_leaf(x, y, a=0, s=1, col='#6aa04a'):
    out = line(*at((0, 0), x, y, a, s), *at((0, 62), x, y, a, s), stroke='#c87a7a', sw=2.6 * s)
    for an in (-2.09, 0, 2.09):
        out += path(smooth(tf([(0, 0), (-20, -18), (-26, -38), (-14, -50), (0, -40), (14, -50), (26, -38), (20, -18)], x, y, a + an, s)), fill=col, stroke=INK, sw=1) + line(x, y, *at((0, -39), x, y, a + an, s), stroke=dark(col, 0.35), sw=1 * s)
    return out


def oca_tuber(x, y, s=1, a=0, col='#d85a6a'):
    pts = [(-46, 0), (-40, -13), (-18, -18), (12, -18), (38, -12), (46, 0), (38, 12), (12, 18), (-18, 18), (-40, 13)]
    out = path(smooth(tf(pts, x, y, a, s)), fill=col, stroke=INK, sw=1.1)
    for k in range(6):
        u = -32 + k * 13
        out += path(smooth(tf([(u, -14), (u + 5, -4), (u + 1, 8)], x, y, a, s), False), stroke=dark(col, 0.32), sw=1.8 * s) + ellipse(*at((u + 8, 2), x, y, a, s), 3 * s, 1.8 * s, a, fill=light(col, 0.5), stroke='none')
    return out


def oca_plant(x, y, s=1, tub=True):
    out = ''
    for (dx, h, a) in ((-52, 70, -0.5), (-26, 96, -0.2), (0, 116, 0), (28, 98, 0.2), (54, 72, 0.5), (-12, 62, -0.1), (16, 64, 0.2)):
        out += curve([(x, y), (x + dx * 0.4 * s, y - h * 0.4 * s), (x + dx * s, y - (h - 26) * s)], '#c87a7a', 2.8 * s) + clo_leaf(x + dx * s, y - h * s, a, 0.5 * s)
    out += line(x, y - 90 * s, x + 6 * s, y - 158 * s, stroke='#c87a7a', sw=2 * s) + radial_flower(x + 6 * s, y - 164 * s, 13 * s, 5, '#f2c430', 'ancho', center='#d89a20', cr=3 * s, sw=0.8)
    if tub:
        out += ''.join(line(x, y, x + dx * s, y + dy * s, stroke='#e8dcc0', sw=1.6 * s) + oca_tuber(x + dx * s, y + dy * s, 0.42 * s, a, c) for (dx, dy, a, c) in ((-44, 26, 0.5, '#d85a6a'), (0, 36, 0, '#f0c040'), (46, 24, -0.5, '#d85a6a')))
    return out


def oca():
    sun = circle(150, 104, 30, fill='#f4c430', stroke=INK, sw=1.2) + ''.join(line(150 + 38 * math.cos(k * 0.524), 104 + 38 * math.sin(k * 0.524), 150 + 52 * math.cos(k * 0.524), 104 + 52 * math.sin(k * 0.524), stroke='#e0a020', sw=4) for k in range(12)) + oca_tuber(90, 206, 0.9, 0.1) + oca_tuber(196, 200, 0.9, -0.1, '#f0c040') + oca_tuber(146, 236, 0.9, 0)
    return pack(
        hoja=(clo_leaf(150, 176, 0, 1.75), 'Hoja', 'Como un trébol', 'Hojas de tres corazones, como un trébol.'),
        flor=(line(150, 292, 150, 200, stroke='#c87a7a', sw=5) + radial_flower(150, 160, 80, 5, '#f2c430', 'ancho', center='#d89a20', cr=12, veins=True, sw=1.1), 'Flor', 'Amarilla con rayas', 'Flores amarillas de cinco pétalos, en verano.'),
        tallo=(oca_plant(150, 236, 1.1), 'Planta', 'Mata baja', 'Mata baja y blanda de 30 a 40 centímetros.'),
        raiz=(sun + T(282, 'al SOL unos días: se endulza', 11.5, 150, True), 'Truco', 'Al sol', 'Deja los tubérculos al sol unos días antes de cocerlos.'),
        fruto=(oca_tuber(150, 106, 1.7, 0) + oca_tuber(150, 178, 1.7, 0, '#f0c040') + oca_tuber(150, 250, 1.7, 0, '#e8a0a8'), 'Tubérculo', 'Brillante y arrugado', 'Tubérculos brillantes con arrugas, rosas, rojos o amarillos.'),
        evitar=(ev(oca_plant(150, 226, 0.92), 'hoja de TRÉBOL', 'Oca', 'hojas ácidas', f'<g transform="translate(150 286) scale(0.9) translate(-150 -286)">' + potato_plant_soil(150, 0.9) + '</g>', 'hoja COMPUESTA', 'Patata', 'hojas TÓXICAS', 'Oca y patata'),
                ['Con piedras en el riñón, no comas oca: lleva muchos oxalatos.', 'Ha comido hojas o bolitas verdes de patata: 91 562 04 20. Confusión o mucho sueño: 112.']))


def yac_leaf(x, y, a=0, s=1):
    out = line(*at((0, 28), x, y, a, s), *at((0, 0), x, y, a, s), stroke='#8aa868', sw=5 * s) + path(smooth(tf([(-5, 0), (-16, -6), (-20, -18), (-46, -22), (-52, -34), (-40, -54), (-22, -80), (0, -108), (22, -80), (40, -54), (52, -34), (46, -22), (20, -18), (16, -6), (5, 0)], x, y, a, s), k=0.35), fill='#6a9a50', stroke=INK, sw=1)
    out += line(*at((0, 0), x, y, a, s), *at((0, -98), x, y, a, s), stroke='#a8c888', sw=1.8 * s)
    for sd in (-1, 1):
        out += line(*at((0, -18), x, y, a, s), *at((sd * 40, -36), x, y, a, s), stroke='#a8c888', sw=1.2 * s) + line(*at((0, -34), x, y, a, s), *at((sd * 28, -62), x, y, a, s), stroke='#a8c888', sw=1.1 * s)
    return out


def yac_root(x, y, s=1, a=0, cut=False):
    pts = [(-5, -54), (-15, -36), (-24, -4), (-20, 28), (-7, 52), (0, 62), (7, 52), (20, 28), (24, -4), (15, -36), (5, -54)]
    out = path(smooth(tf(pts, x, y, a, s)), fill='#a8784e', stroke=INK, sw=1.1)
    if cut:
        return out + path(smooth(tf([(px * 0.86, py * 0.93) for px, py in pts], x, y, a, s)), fill='#f8f0c8', stroke='none') + ''.join(line(*at((px, -30), x, y, a, s), *at((px * 1.5, 34), x, y, a, s), stroke='#e4d89a', sw=1.2 * s) for px in (-8, 0, 8))
    return out + ''.join(path(smooth(tf([(-15, -20 + k * 16), (0, -17 + k * 16), (15, -21 + k * 16)], x, y, a, s), False), stroke='#7a5030', sw=0.9) for k in range(4))


def yac_plant(x, y, s=1, roots=True):
    out = line(x, y, x, y - 180 * s, stroke='#8aa868', sw=5 * s)
    for (h, a, k) in ((20, -1.2, 0.72), (26, 1.2, 0.72), (68, -1.05, 0.66), (76, 1.05, 0.66), (114, -0.85, 0.54), (122, 0.85, 0.54), (152, -0.5, 0.36), (156, 0.5, 0.36)):
        out += yac_leaf(*at((0, -14), x, y - h * s, a, s), a, k * s)
    for (dx, h) in ((-16, 188), (0, 202), (17, 186)):
        out += line(x, y - 170 * s, x + dx * s, y - h * s, stroke='#8aa868', sw=1.6 * s) + composite_head(x + dx * s, y - h * s, 10 * s, 12, '#f0a020', '#c87818', 4 * s)
    if roots:
        out += ''.join(yac_root(x + dx * s, y + dy * s, 0.42 * s, a) for (dx, dy, a) in ((-34, 22, 0.9), (-13, 30, 0.3), (12, 30, -0.3), (34, 22, -0.9)))
    return out


def yacon():
    crown = path(smooth([(80, 176), (96, 132), (150, 118), (204, 132), (220, 176), (196, 214), (150, 222), (104, 214)]), fill='#c87a6a', stroke=INK, sw=1.2) + ''.join(path(smooth([(px - 8, py + 8), (px, py - 18), (px + 8, py + 8)]), fill='#e8b0b8', stroke=INK, sw=0.9) for (px, py) in ((108, 140), (138, 126), (170, 126), (196, 144), (122, 176), (156, 168), (188, 178)))
    return pack(
        hoja=(yac_leaf(150, 246, 0, 1.6), 'Hoja', 'Grande y suave', 'Hojas grandes y suaves, con dos orejas en la base.'),
        flor=(composite_head(150, 164, 84, 14, '#f0a020', '#c87818', 32), 'Flor', 'Girasol pequeño', 'Florecitas como girasoles de 3 centímetros, en otoño.'),
        tallo=(yac_plant(150, 236, 0.92), 'Planta', 'De 1,5 a 2 m', 'Planta alta de hojas grandes, con raíces gruesas debajo.'),
        raiz=(crown + T(66, 'la CORONA: guárdala', 12, 150, True) + T(254, 'yemas rojizas: de aquí sale', 10.5) + T(272, 'la planta del año siguiente', 10.5), 'Para plantar', 'La corona', 'Los bultos rojizos con yemas se guardan en arena para plantar en primavera.'),
        fruto=(yac_root(96, 162, 1.5) + yac_root(208, 162, 1.5, 0, True) + T(284, 'crujiente y dulce, como PERA', 11, 150, True), 'Raíz', 'Como un boniato', 'Raíces pardas como boniatos, crujientes y dulces por dentro.'),
        evitar=(ev(yac_plant(150, 232, 0.82), 'raíz LISA y gorda', 'Yacón', 'Smallanthus', jerusalem_plant(150, 232, 0.66), 'tubérculo NUDOSO', 'Tupinambo', 'también se come', 'Yacón y tupinambo', False, True),
                ['Los dos dan gases: empieza con poca cantidad.', 'No tomes infusión de hojas de yacón. Ronchas con ahogo o desmayo: 112.']))


def cyp_head(x, y, s=1, col='#d8a830'):
    out = ''
    for (a, L) in ((-1.3, 90), (1.3, 96), (-0.6, 70)):
        out += leaf(x, y, a, s, L, 3.4, 'lineal', color='#6aa04a', vein='media', pairs=0, petiole=0, sw=0.6)
    for (a, L) in ((-0.9, 40), (-0.45, 52), (0, 56), (0.45, 52), (0.9, 40)):
        e = at((0, -L), x, y, a, s)
        out += line(x, y, *e, stroke='#8ab068', sw=1.4 * s)
        for k in range(7):
            out += ellipse(*at((0, -8), e[0], e[1], a + (k - 3) * 0.42, s), 1.9 * s, 9 * s, a + (k - 3) * 0.42, fill=col, stroke=INK, sw=0.5)
    return out


def xuf_tuber(x, y, r=12, col='#b08048'):
    out = ellipse(x, y, r, r * 1.08, 0, fill=col, stroke=INK, sw=1)
    return out + ''.join(path(smooth([(x - r * 0.85, y - r * 0.5 + k * r * 0.45), (x, y - r * 0.4 + k * r * 0.5), (x + r * 0.85, y - r * 0.55 + k * r * 0.45)], False), stroke=dark(col, 0.4), sw=1) for k in range(3))


def xuf_plant(x, y, s=1, weed=False):
    out = ''
    for k in range(11):
        a = -1.0 + k * 0.2
        out += leaf(x + (k - 5) * 1.6 * s, y, a, s, 128 - abs(k - 5) * 5, 3.6, 'lineal', color='#6aa04a', vein='media', pairs=0, petiole=0, sw=0.6)
    out += line(x, y, x, y - 150 * s, stroke='#8ab068', sw=3 * s) + cyp_head(x, y - 150 * s, 0.72 * s, '#8a2a2a' if weed else '#d8a830')
    if weed:
        out += path(smooth([(x - 62 * s, y + 34 * s), (x - 20 * s, y + 22 * s), (x + 24 * s, y + 34 * s), (x + 64 * s, y + 24 * s)], False), stroke='#4a3426', sw=2 * s) + ''.join(ellipse(x + dx * s, y + dy * s, 9 * s, 6 * s, 0, fill='#2e221c', stroke=INK, sw=0.8) for (dx, dy) in ((-52, 32), (-20, 22), (14, 31), (50, 27)))
    else:
        for (dx, dy) in ((-44, 24), (-24, 38), (0, 30), (22, 40), (44, 26)):
            out += line(x, y, x + dx * s, y + dy * s, stroke='#d8c8a0', sw=1.2 * s) + xuf_tuber(x + dx * s, y + dy * s, 6.6 * s)
    return out


def xufa():
    tri = path(poly([(150, 100), (204, 196), (96, 196)]), fill='#8ab068', stroke=INK, sw=1.4) + path(poly([(150, 122), (186, 186), (114, 186)]), fill='#c8dcaa', stroke='none') + T(244, 'el tallo tiene 3 CANTOS', 12, 150, True) + T(264, 'gíralo entre los dedos', 10.5)
    glass = path(poly([(108, 90), (192, 90), (182, 250), (118, 250)]), fill='#ffffff', stroke=INK, sw=1.4) + path(poly([(111, 116), (189, 116), (181, 247), (119, 247)]), fill='#f4ecd8', stroke='none') + line(162, 128, 186, 56, stroke='#d84a4a', sw=6) + T(276, 'casera: nevera y 24 HORAS', 12, 150, True, WARN)
    return pack(
        hoja=(''.join(leaf(150 + (k - 3) * 5, 286, -0.72 + k * 0.24, 1.5, 118, 5, 'lineal', color='#6aa04a', vein='media', pairs=0, petiole=0, sw=0.8) for k in range(7)), 'Hoja', 'Como hierba', 'Hojas largas y finas como las de una hierba.'),
        flor=(line(150, 292, 150, 200, stroke='#8ab068', sw=5) + cyp_head(150, 204, 1.7), 'Flor', 'Espiguitas doradas', 'Espiguitas doradas en lo alto de un tallo.'),
        tallo=(tri, 'Tallo', 'Triangular', 'Tallo de tres cantos: gíralo entre los dedos.'),
        raiz=(glass, 'Horchata', 'Fría y fresca', 'La horchata casera se guarda en la nevera y se bebe en 24 horas.'),
        fruto=(''.join(xuf_tuber(70 + (k % 4) * 54, 124 + (k // 4) * 58, 22) for k in range(12)), 'Chufa', 'Bolita arrugada', 'Tubérculos pardos y arrugados, dulces, de 1 centímetro.'),
        evitar=(ev(xuf_plant(150, 236, 0.8), 'espiga DORADA; sueltas', 'Chufa', 'dulce', xuf_plant(150, 236, 0.8, True), 'espiga ROJIZA; en cadena', 'Juncia real', 'amarga', 'Chufa y juncia real', False),
                ['La juncia, mala hierba, tiene tubérculos negros en cadena y amargos.', 'Chufa seca y niños pequeños: se atragantan. 5 golpes en la espalda y 112.']))


SPECS = {'oca': oca, 'yacon': yacon, 'xufa': xufa}
