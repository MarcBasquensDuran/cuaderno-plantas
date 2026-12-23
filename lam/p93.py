from h6 import *
from p25 import tendril
from p71 import red_raceme


def crepe(x, y, r=60, color='#d878b0', blotch=None):
    """Flor de jara: 5 pétalos arrugados y muchos estambres."""
    out = ''
    for k in range(5):
        a = 2 * math.pi * k / 5
        out += path(smooth(tf(petal_shape(r, r * 0.62, 'ancho'), x, y, a)), fill=color, stroke=INK, sw=0.9)
        for u in (-0.36, -0.12, 0.14, 0.38):
            p, q, m = at((0, -r * 0.3), x, y, a + u * 0.5), at((0, -r * 0.9), x, y, a + u), at((r * 0.05, -r * 0.6), x, y, a + u * 0.8)
            out += curve([p, m, q], dark(color, 0.16), 0.8)
        if blotch:
            b = at((0, -r * 0.34), x, y, a)
            out += ellipse(b[0], b[1], r * 0.12, r * 0.17, a, fill=blotch, stroke='none')
    for k in range(30):
        a, q = k * 2.4, r * 0.27 * math.sqrt((k + 1) / 30)
        out += circle(x + q * math.cos(a), y + q * math.sin(a), max(1.2, r * 0.035), fill='#f0c020', stroke='#a87a10', sw=0.4)
    return out


def est_twig(x, y, s=1, kind='albidus'):
    out = curve([(x, y), (x + 5 * s, y - 100 * s), (x, y - 190 * s)], '#8a7058', 3.4 * s)
    col, W, L = ('#b8c4b0', 17, 58) if kind == 'albidus' else ('#3f6a3a', 9, 84)
    for k in range(5):
        for sd in (-1, 1):
            out += leaf(x + 3 * s, y - (30 + k * 32) * s, sd * 1.0, 0.85 * s, L, W, 'eliptica' if kind == 'albidus' else 'lanceolada', color=col, pairs=4, petiole=2, sw=0.8, waxy=kind != 'albidus')
    return out + crepe(x, y - 206 * s, 34 * s, '#d878b0' if kind == 'albidus' else '#fdfaf4', None if kind == 'albidus' else '#7a1a3a')


def estepa():
    fr = ''
    for (cx, op) in ((95, False), (205, True)):
        fr += ellipse(cx, 160, 30, 34, 0, fill='#a88058', stroke=INK, sw=1.1)
        if op:
            for k in range(5):
                a = -math.pi / 2 + 2 * math.pi * k / 5
                fr += path(poly([(cx, 160), (cx + 34 * math.cos(a - 0.35), 160 + 34 * math.sin(a - 0.35)), (cx + 44 * math.cos(a), 160 + 44 * math.sin(a)), (cx + 34 * math.cos(a + 0.35), 160 + 34 * math.sin(a + 0.35))]), fill='#c8a070', stroke=INK, sw=0.8)
            fr += ''.join(circle(cx + 10 * math.cos(k), 160 + 10 * math.sin(k * 1.7), 2, fill='#4a3020', stroke='none') for k in range(12))
        else:
            fr += curve([(cx, 126), (cx, 194)], '#7a5838', 1) + curve([(cx - 20, 136), (cx - 8, 162), (cx - 16, 188)], '#7a5838', 1) + curve([(cx + 20, 136), (cx + 8, 162), (cx + 16, 188)], '#7a5838', 1)
    return pack(
        hoja=(leaf(95, 262, -0.05, 1.8, 72, 24, 'eliptica', color='#b8c4b0', pairs=5, petiole=2, hairs=True) + leaf(215, 262, 0.05, 1.7, 100, 12, 'lanceolada', color='#3f6a3a', pairs=6, petiole=3, waxy=True) + T(286, 'blanca: TERCIOPELO', 10.5, 90) + T(286, 'pringosa: PEGAJOSA', 10.5, 218), 'Hoja', 'Dos jaras', 'Jara blanca: hojas gris blanquecinas, suaves como terciopelo. Jara pringosa: largas, verdes y pegajosas.'),
        flor=(crepe(92, 160, 58) + crepe(216, 160, 54, '#fdfaf4', '#7a1a3a') + T(244, 'blanca: flor ROSA', 10.5, 92) + T(244, 'pringosa: BLANCA', 10.5, 216) + T(270, 'pétalos arrugados; duran un día', 10), 'Flor', 'Como papel de seda', 'Flores de 5 pétalos arrugados como papel de seda, con muchos estambres amarillos. Duran un día.'),
        tallo=stem('redondo', '#8a7058', 'opuestas', 'leñoso, muy ramoso', False, 'Tallo', 'Arbusto', 'Arbusto muy ramificado. La blanca, de hasta 1,5 metros; la pringosa llega a 2,5. Arde con facilidad.', woody=True, sec='Corte: leñoso'),
        raiz=(root_panel('lenosa', base=shoot_base(150, 110, woody=True, h=50), labels=((150, 165, 206, 258, 'no soporta el trasplante'),)), 'Raíz', 'Delicada', 'Raíz leñosa y delicada: compra la planta pequeña y no rompas el cepellón.'),
        fruto=(fr + T(240, 'cápsula que se abre en 5') + T(258, 'semillas que brotan tras el FUEGO', 10), 'Fruto', 'Cápsula de cinco puertas', 'Cápsulas duras que se abren en cinco partes. Sus semillas germinan mejor después de un incendio.'),
        evitar=(ev(est_twig(150, 290, 1.0), 'hoja GRIS; flor rosa', 'Jara blanca', 'Cistus albidus', est_twig(150, 290, 1.0, 'lad'), 'hoja PEGAJOSA; flor blanca', 'Jara pringosa', 'Cistus ladanifer', 'Las dos jaras de esta ficha', False, True),
                ['Ninguna de las dos es tóxica. Solo se usan por fuera.', 'Arden muy deprisa: no las acumules ni plantes pegadas a la casa.']))


# ------------------------------------------------------------ ARÍTJOL
def sm_leaf(x, y, a=0, s=1, spines=True, color='#3f7a3a'):
    pts = [(0, 0), (-10, 9), (-24, 6), (-30, -10), (-24, -34), (-12, -62), (0, -84), (12, -62), (24, -34), (30, -10), (24, 6), (10, 9)]
    out = line(x, y, *at((0, 24), x, y, a, s), stroke='#6a7a3a', sw=2 * s)
    out += path(smooth(tf(pts, x, y, a, s)), fill=color, stroke=INK, sw=1)
    for u in (-0.72, -0.36, 0, 0.36, 0.72):
        out += curve(tf([(0, 0), (u * 30, -26), (u * 20, -56), (0, -82)], x, y, a, s), light(color, 0.45), 1 * s)
    if spines:
        for (px, py) in ((-29, -14), (-23, -38), (-13, -61), (29, -14), (23, -38), (13, -61)):
            q, r = at((px, py), x, y, a, s), at((px * 1.22, py - 3), x, y, a, s)
            out += line(q[0], q[1], r[0], r[1], stroke='#8a4a2a', sw=1.6 * s)
    return out


def sm_vine(x, y, s=1, thorny=True):
    pts = [(x - 40 * s, y), (x + 10 * s, y - 60 * s), (x - 14 * s, y - 130 * s), (x + 24 * s, y - 215 * s)]
    out = curve(pts, '#6a7a3a', 3 * s)
    if thorny:
        for (dx, dy, u) in ((-26, -16, 1), (0, -42, -1), (9, -72, 1), (-6, -104, -1), (-14, -130, 1), (-4, -164, -1), (12, -194, 1)):
            out += path(poly([(x + dx * s, y + (dy + 4) * s), (x + dx * s, y + (dy - 4) * s), (x + (dx + u * 10) * s, y + (dy + 3) * s)]), fill='#a8603a', stroke=INK, sw=0.5)
    for (dx, dy, a) in ((-20, -24, -1.0), (8, -70, 1.05), (-13, -126, -1.0), (2, -178, 1.0)):
        b = at((0, -24), x + dx * s, y + dy * s, a, s)
        out += sm_leaf(b[0], b[1], a, 0.72 * s, thorny, '#3f7a3a' if thorny else '#5fa04a')
        if thorny:
            out += tendril(x + dx * s, y + dy * s, 0.6 * s, 1 if a < 0 else -1)
    for k in range(6):
        out += circle(x + (-34 + (k % 3) * 9) * s, y + (-84 + (k // 3) * 9) * s, 5 * s, fill='#d0281e' if k % 3 else '#2a1a1e', stroke=INK, sw=0.6)
    return out


def aritjol():
    fl = curve([(60, 280), (130, 190), (240, 80)], '#6a7a3a', 3)
    for (cx, cy) in ((106, 220), (160, 160), (206, 114)):
        for k in range(6):
            a = -1.1 + k * 0.44
            fx, fy = cx + 28 * math.sin(a), cy - 28 * math.cos(a)
            fl += line(cx, cy, fx, fy, stroke='#a8b070', sw=1) + radial_flower(fx, fy, 9, 6, '#f4f0d4', 'lineal', center='#d8d8a0', cr=2, sw=0.5)
    fr = line(150, 70, 150, 110, stroke='#8a7a4a', sw=3)
    for k in range(11):
        a = -1.3 + k * 0.26
        rr = 62 + (k % 3) * 16
        cx, cy = 150 + rr * math.sin(a) * 0.9, 106 + rr * math.cos(a) * 0.9
        fr += line(150, 108, cx, cy, stroke='#8a7a4a', sw=1) + circle(cx, cy, 11, fill=('#d0281e', '#d0281e', '#2a1a1e')[k % 3], stroke=INK, sw=0.8) + circle(cx - 3, cy - 3, 2.4, fill='#ffffff', stroke='none')
    tal = curve([(80, 290), (130, 200), (110, 130), (170, 60)], '#6a7a3a', 7)
    for (px, py, u) in ((96, 262, 1), (126, 216, -1), (120, 160, 1), (118, 120, -1), (146, 86, 1)):
        tal += path(poly([(px, py + 8), (px, py - 8), (px + u * 22, py + 6)]), fill='#a8603a', stroke=INK, sw=0.8)
    tal += sm_leaf(170, 176, 1.1, 0.9) + tendril(128, 190, 2.2, 1) + tendril(126, 196, 2.0, -1) + T(270, '2 ZARCILLOS y PINCHOS', 10.5, 214, True)
    return pack(
        hoja=(sm_leaf(150, 226, 0, 1.85) + callout(196, 176, 244, 84, 'nervios CURVOS', 'middle') + T(294, 'dura, brillante, a veces con pinchos', 10.5), 'Hoja', 'Corazón o flecha', 'Hojas en forma de corazón o de flecha, duras y brillantes, con nervios curvos y a menudo pinchitos en el borde.'),
        flor=(fl + T(284, 'perfumadas; agosto–octubre', 10.5, 206), 'Flor', 'Blanco verdosa', 'Racimos de florecitas blanco verdosas en estrella, perfumadas, al final del verano.'),
        tallo=(tal, 'Tallo', 'Pincha y tiene zarcillos', 'Tallo leñoso con pinchos ganchudos y dos zarcillos en la base de cada hoja. Es la clave para no confundirlo.'),
        raiz=(root_panel('rizoma', '#b89878', base=shoot_base(150, 135, '#6a7a3a', 70), labels=((150, 142, 206, 256, 'rizoma nudoso'),)), 'Raíz', 'Rizoma', 'Rizoma nudoso con raíces largas. Se vendía como «depurativo», sin pruebas de que sirva.'),
        fruto=(fr + T(232, 'rojas y luego negras') + T(252, 'NO se comen', 11.5, 150, True, DANG), 'Fruto', 'Racimos de bolitas', 'Racimos de bolitas rojas que luego se vuelven negras. No se comen: dan vómitos.'),
        evitar=(ev(sm_vine(150, 290, 1.0), 'PINCHA; tiene zarcillos', 'Zarzaparrilla', 'Smilax aspera', sm_vine(150, 290, 1.0, False), 'BLANDA; sin pinchos', 'Nueza negra', 'Dioscorea communis', 'Qué evitar: nueza negra, tóxica'),
                ['PELIGRO: la nueza negra también tiene hojas de corazón brillantes, pero blandas, y su tallo no pincha ni tiene zarcillos.', 'Comprueba cada brote antes de cocinarlo. Las bolitas rojas de las dos son tóxicas.']))


# ------------------------------------------------------------ LLIGABOSC
def hon_flower(x, y, a=0, s=1, color='#f8e8b8', back='#e0909a'):
    out = path(smooth(tf([(-3, 0), (3, 0), (5, -48), (8, -58), (-8, -58), (-5, -48)], x, y, a, s)), fill=back, stroke=INK, sw=0.8)
    out += path(smooth(tf([(-8, -56), (-20, -66), (-24, -84), (-10, -80), (2, -86), (8, -70), (8, -56)], x, y, a, s)), fill=color, stroke=INK, sw=0.8)
    out += path(smooth(tf([(4, -56), (18, -58), (30, -48), (26, -40), (14, -46), (4, -50)], x, y, a, s)), fill=color, stroke=INK, sw=0.8)
    for u in (-6, 0, 6, 12, 18):
        p, q = at((2, -56), x, y, a, s), at((u, -100 + abs(u) * 0.8), x, y, a, s)
        out += line(p[0], p[1], q[0], q[1], stroke='#c8c090', sw=0.9 * s) + ellipse(q[0], q[1], 1.6 * s, 4 * s, a, fill='#e8c040', stroke=INK, sw=0.4)
    return out


def hon_pair(x, y, s=1, fused=False, a=0):
    if fused:
        out = path(smooth(tf([(-46, -4), (-30, -22), (0, -26), (30, -22), (46, -4), (30, 14), (0, 18), (-30, 14)], x, y, a, s)), fill='#6a9a6a', stroke=INK, sw=1)
        return out + line(*at((-42, -4), x, y, a, s), *at((42, -4), x, y, a, s), stroke='#4a7a4a', sw=1)
    return ''.join(leaf(x, y, a + sd * 1.35, s, 52, 19, 'eliptica', color='#6a9a6a', pairs=4, petiole=1, sw=0.9) for sd in (-1, 1))


def hon_vine(x, y, s=1, berries=True):
    out = curve([(x - 20 * s, y), (x + 14 * s, y - 70 * s), (x - 6 * s, y - 140 * s), (x + 4 * s, y - 210 * s)], '#a87a5a', 3 * s)
    for (dx, dy, f) in ((0, -34, False), (12, -80, False), (0, -126, False), (-3, -172, True)):
        out += hon_pair(x + dx * s, y + dy * s, 0.9 * s, f)
    if berries:
        for (dx, dy) in ((-14, -184), (0, -190), (13, -184), (-7, -196), (7, -197)):
            out += circle(x + (dx - 3) * s, y + dy * s, 6.6 * s, fill='#e0401e', stroke=INK, sw=0.7)
    else:
        for a in (-0.9, 0, 0.9):
            out += hon_flower(x - 2 * s, y - 176 * s, a, 0.45 * s)
    return out


def currant_twig(x, y, s=1):
    out = curve([(x, y), (x - 6 * s, y - 110 * s), (x + 6 * s, y - 205 * s)], '#8a7a64', 4 * s)
    for (h, a) in ((60, -1.0), (105, 1.0), (150, -0.9), (195, 0.6)):
        b = at((0, -30), x, y - h * s, a, s)
        out += line(x, y - h * s, b[0], b[1], stroke='#7a9a5a', sw=1.6 * s) + path(smooth(tf(palmate_outline(30, 3, 0.3, 0, 0), b[0], b[1], a, s)), fill='#5f9a4a', stroke=INK, sw=0.9)
    for (dx, h) in ((-26, 92), (24, 140)):
        for k in range(7):
            out += circle(x + (dx + (k % 2) * 7 - 3) * s, y - (h - k * 9) * s, 5.4 * s, fill='#d8202a', stroke=INK, sw=0.6)
        out += line(x, y - (h + 8) * s, x + dx * s, y - h * s, stroke='#7a9a5a', sw=1)
    return out


def lligabosc():
    fr = hon_pair(150, 176, 2.0, True)
    for (dx, dy) in ((-30, -12), (0, -22), (30, -12), (-15, -40), (15, -40)):
        fr += circle(150 + dx, 156 + dy, 17, fill='#e0401e', stroke=INK, sw=1) + circle(144 + dx, 150 + dy, 4, fill='#ffffff', stroke='none')
    return pack(
        hoja=(line(150, 290, 150, 70, stroke='#a87a5a', sw=4) + hon_pair(150, 230, 1.6) + hon_pair(150, 120, 1.7, True) + T(66, 'arriba: SOLDADAS', 10.5, 226, True) + T(276, 'abajo: sueltas', 10.5, 226), 'Hoja', 'Opuestas; arriba, soldadas', 'Hojas de dos en dos. En las especies de aquí más comunes, las de arriba están soldadas y el tallo parece atravesarlas.'),
        flor=(hon_flower(100, 270, -0.12, 1.9) + hon_flower(210, 262, 0.1, 1.5, '#fbf4e0', '#f0c8a0') + T(290, 'huele al ANOCHECER', 10.5, 200, True), 'Flor', 'Trompeta de dos labios', 'Flores en trompeta de dos labios, crema o rosadas, con estambres largos. Huelen más al anochecer.'),
        tallo=stem('redondo', '#a87a5a', 'opuestas', 'SIN pinchos', True, 'Tallo', 'Trepa girando', 'Tallo leñoso que trepa girando, sin pinchos ni zarcillos. La corteza se pela en tiras.', twining=True),
        raiz=(root_panel('lenosa', base=shoot_base(150, 110, woody=True, h=50), labels=((150, 165, 206, 258, 'fresca y a la sombra'),)), 'Raíz', 'Le gusta la sombra', 'Raíz leñosa. Quiere el pie a la sombra y las ramas al sol.'),
        fruto=(fr + T(236, 'bayas ROJAS sobre hojas soldadas', 10.5) + T(256, 'TÓXICAS', 12, 150, True, DANG), 'Fruto', 'Bayas tóxicas', 'Bayas rojas o anaranjadas en grupitos sobre las hojas soldadas. Son tóxicas: vómitos y diarrea.'),
        evitar=(ev(currant_twig(150, 290, 0.88), 'racimos que CUELGAN', 'Grosellero', 'Ribes rubrum: se come', hon_vine(150, 290, 1.0), 'grupito SOBRE la hoja', 'Madreselva', 'Lonicera implexa', 'Grosella y madreselva, tóxica'),
                ['Las bayas de la madreselva están en grupitos encima de dos hojas soldadas; las grosellas cuelgan en racimos.', 'Niño que ha comido bayas: 91 562 04 20. Vómitos que no paran o mucho sueño: 112.']))


SPECS = {'estepa': estepa, 'aritjol': aritjol, 'lligabosc': lligabosc}
