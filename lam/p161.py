from h6 import *


def fn_star(x, y, s=1):
    out = ''
    for k in range(9):
        L = (78, 60, 70)[k % 3]
        out += path(smooth(tf([(-6, 0), (-13, -L * 0.5), (-8, -L * 0.9), (0, -L), (8, -L * 0.9), (13, -L * 0.5), (6, 0)], x, y, k * 0.698, s)), fill=('#fbfaf4', '#f0eee4')[k % 2], stroke='#8a8a7a', sw=1) + ''.join(line(*at((d, -14 - j * 9), x, y, k * 0.698, s), *at((d + 3, -19 - j * 9), x, y, k * 0.698, s), stroke='#c8c6b8', sw=0.8) for d in (-5, 2) for j in range(int(L / 13)))
    for (dx, dy) in [(0, 0)] + [(17 * math.cos(k * 1.047), 17 * math.sin(k * 1.047)) for k in range(6)]:
        out += circle(x + dx * s, y + dy * s, 9.4 * s, fill='#f0e8b0', stroke=INK, sw=0.8) + ''.join(circle(x + (dx + 5 * math.cos(j * 1.05)) * s, y + (dy + 5 * math.sin(j * 1.05)) * s, 1.8 * s, fill='#d8b830', stroke='none') for j in range(6))
    return out


def fn_plant(x, y, s=1):
    out = ''
    for (dx, h) in ((-52, 104), (0, 150), (50, 116)):
        out += curve([(x + dx * 0.3 * s, y), (x + dx * 0.7 * s, y - h * 0.5 * s), (x + dx * s, y - h * s)], '#a8b09a', 3.4 * s)
        for k in range(4):
            t = 0.25 + k * 0.17
            out += leaf(x + dx * (0.3 + 0.7 * t) * s, y - h * t * s, (-1) ** k * 0.8, 0.42 * s, 70, 7, 'lineal', color='#b8c0ac', vein='media', petiole=0, sw=0.6)
    for a in (-1.3, -0.9, 0.9, 1.3, -0.4, 0.4):
        out += leaf(x, y, a, 0.6 * s, 84, 9, 'oblanceolada', color='#b8c0ac', vein='media', petiole=0, sw=0.7)
    return out + ''.join(fn_star(x + dx * s, y - h * s, 0.52 * s) for (dx, h) in ((-52, 104), (50, 116), (0, 150)))


def camera(x, y, s=1):
    return path(poly([(x - 58 * s, y - 30 * s), (x - 22 * s, y - 30 * s), (x - 14 * s, y - 44 * s), (x + 14 * s, y - 44 * s), (x + 22 * s, y - 30 * s), (x + 58 * s, y - 30 * s), (x + 58 * s, y + 40 * s), (x - 58 * s, y + 40 * s)]), fill='#4a4e54', stroke=INK, sw=1.4) + circle(x, y + 4 * s, 27 * s, fill='#8a9aa8', stroke=INK, sw=1.3) + circle(x, y + 4 * s, 17 * s, fill='#2a3a4a', stroke=INK, sw=1) + ellipse(x - 6 * s, y - 3 * s, 5 * s, 3.4 * s, 0.4, fill='#c8dce8', stroke='none') + circle(x + 44 * s, y - 18 * s, 5 * s, fill='#d83a2a', stroke=INK, sw=0.8)


def an_plant(x, y, s=1):
    out = ''
    for (dx, h) in ((-34, 96), (0, 116), (32, 100)):
        out += line(x + dx * 0.4 * s, y, x + dx * s, y - h * s, stroke='#a8b09a', sw=3 * s) + ''.join(circle(x + (dx + 11 * math.cos(k * 1.257)) * s, y - (h + 6 + 9 * math.sin(k * 1.257)) * s, 9.6 * s, fill=('#e8a0b4', '#f4d8dc')[k % 2], stroke=INK, sw=0.8) for k in range(5)) + circle(x + dx * s, y - (h + 6) * s, 8 * s, fill='#f0c0cc', stroke=INK, sw=0.8)
    return out + ''.join(leaf(x, y, a, 0.5 * s, 66, 16, 'espatulada', color='#a8b89a', vein='media', petiole=0, sw=0.7) for a in (-1.4, -1.0, 1.0, 1.4, -0.5, 0.5))


def flor_neu():
    cliff = path(poly([(8, 292), (8, 96), (70, 104), (92, 168), (150, 176), (160, 292)]), fill='#a8a8a2', stroke=INK, sw=1.3) + fn_plant(118, 176, 0.52) + line(196, 88, 268, 160, stroke=DANG, sw=9) + circle(232, 124, 48, stroke=DANG, sw=9) + T(224, 'PROTEGIDA', 13, 228, True, DANG) + T(244, 'no se corta', 11, 228)
    return pack(
        hoja=(leaf(112, 270, -0.05, 1.55, 118, 14, 'oblanceolada', color='#a8b88a', pairs=0, petiole=0, sw=1) + leaf(194, 270, 0.05, 1.55, 118, 14, 'oblanceolada', color='#f0f0e8', pairs=0, petiole=0, sw=1) + T(290, 'encima', 11, 112) + T(290, 'debajo: BLANCA', 11, 196, True), 'Hoja', 'Blanca por debajo', 'Hojas estrechas, blancas y peludas por debajo.'),
        flor=(path(poly([(30, 60), (270, 60), (270, 262), (30, 262)]), fill='#5a7a94', stroke='none') + fn_star(150, 160, 1.15) + T(284, 'lo blanco son HOJAS de fieltro', 11, 150, True), 'Flor', 'Estrella de fieltro', 'Estrella blanca de fieltro. Las flores son los botones del centro.'),
        tallo=(path(poly([(10, 60), (290, 60), (290, 290), (10, 290)]), fill='#dce4ea', stroke='none') + fn_plant(150, 284, 1.02), 'Planta', 'De 5 a 20 cm', 'Mata pequeña y blanca, de 5 a 20 centímetros.'),
        raiz=(cliff, 'Ley', 'Protegida en Cataluña', 'Está protegida: en Cataluña está prohibido cogerla.'),
        fruto=(''.join(line(74 + k * 50, 196, 74 + k * 50, 150, stroke='#c8c0a8', sw=1.6) + ''.join(line(74 + k * 50, 150, 74 + k * 50 + d, 118, stroke='#e0dcc8', sw=2) for d in (-16, -8, 0, 8, 16)) + ellipse(74 + k * 50, 200, 5, 10, 0, fill='#8a7a5a', stroke=INK, sw=0.8) for k in range(4)) + T(256, 'vuelan con el viento', 11, 150, True), 'Semilla', 'Con penacho', 'Semillas con un penacho que vuelan con el viento.'),
        evitar=(ev(camera(150, 166, 1.15), 'una FOTO', 'Mirarla', 'sin salir del camino', path(poly([(20, 74), (280, 74), (280, 252), (20, 252)]), fill='#dce4ea', stroke='none') + fn_star(150, 128, 0.72) + line(150, 186, 150, 250, stroke='#a8b09a', sw=6) + line(66, 240, 234, 92, stroke=DANG, sw=9), 'CORTARLA', 'Llevársela', 'prohibido', 'Qué evitar: coger edelweiss'),
                ['La que venden en los puestos de montaña es cultivada: pide la etiqueta.', 'Si ves a alguien arrancándola: agentes rurales, 93 561 70 00, o 112.']))


def ge_leaf(x, y, a=0, s=1):
    out = line(x, y, *at((0, -46), x, y, a, s), stroke='#b8c4b8', sw=5 * s)
    px, py = at((0, -42), x, y, a, s)
    for d in (-0.95, -0.48, 0, 0.48, 0.95):
        out += line(px, py, *at((0, -36), px, py, a + d, s), stroke='#b8c4b8', sw=6 * s) + line(px, py, *at((0, -34), px, py, a + d, s), stroke='#e4ebe4', sw=2 * s)
    return out


def ge_plant(x, y, s=1):
    out = ''.join(ge_leaf(x, y, a, 0.72 * s) for a in (-1.4, -1.0, 1.0, 1.4, -0.6, 0.6))
    for (a, H) in ((-0.34, 140), (0, 164), (0.34, 140)):
        out += line(x, y, *at((0, -H), x, y, a, s), stroke='#b8c4b8', sw=3.6 * s)
        for k in range(3):
            out += ge_leaf(*at((0, -26 - k * 24), x, y, a, s), a + (-1) ** k * 0.9, 0.34 * s)
        for k in range(7):
            qx, qy = at(((-1) ** k * 6, -H * 0.56 - k * 10), x, y, a, s)
            out += circle(qx, qy, 6.4 * s, fill='#c8d0b8', stroke=INK, sw=0.7) + circle(qx, qy - 2 * s, 3.6 * s, fill='#e8cc40', stroke='none')
    return out


def bottle_(x, y, s=1, label='', home=False):
    out = path(smooth([(x - 9 * s, y - 128 * s), (x - 9 * s, y - 92 * s), (x - 27 * s, y - 70 * s), (x - 28 * s, y), (x + 28 * s, y), (x + 27 * s, y - 70 * s), (x + 9 * s, y - 92 * s), (x + 9 * s, y - 128 * s)]), fill='#c8d890' if not home else '#a8b070', stroke=INK, sw=1.4) + path(poly([(x - 10 * s, y - 140 * s), (x + 10 * s, y - 140 * s), (x + 10 * s, y - 124 * s), (x - 10 * s, y - 124 * s)]), fill='#a8784a', stroke=INK, sw=1)
    if home:
        return out + ge_plant(x, y - 6 * s, 0.4 * s) + text(x, y - 74 * s, '?', 24 * s, 'middle', weight='bold', fill=DANG)
    return out + path(poly([(x - 25 * s, y - 60 * s), (x + 25 * s, y - 60 * s), (x + 25 * s, y - 16 * s), (x - 25 * s, y - 16 * s)]), fill='#fbf8ec', stroke=INK, sw=1) + text(x, y - 34 * s, label, 11 * s, 'middle', weight='bold')


def genepi():
    rock = path(smooth([(8, 292), (8, 190), (70, 168), (120, 196), (176, 178), (240, 204), (292, 180), (292, 292)]), fill='#a8a8a2', stroke=INK, sw=1.2) + curve([(120, 196), (132, 240), (122, 290)], '#6a6a64', 4) + ge_plant(126, 206, 0.72) + T(270, 'grietas a más de 2.300 m', 11.5, 190, True, '#1e1e1e')
    return pack(
        hoja=(path(poly([(20, 60), (280, 60), (280, 262), (20, 262)]), fill='#5a7060', stroke='none') + ge_leaf(150, 246, 0, 2.1) + T(284, 'sedosa y PLATEADA', 11.5, 150, True), 'Hoja', 'Dedos plateados', 'Hojas partidas en dedos finos, sedosas y plateadas.'),
        flor=(path(poly([(20, 60), (280, 60), (280, 262), (20, 262)]), fill='#5a7060', stroke='none') + line(150, 262, 150, 86, stroke='#b8c4b8', sw=6) + ''.join(circle(150 + (-1) ** k * 24, 236 - k * 21, 17, fill='#c8d0b8', stroke=INK, sw=1) + ''.join(circle(150 + (-1) ** k * 24 + 7 * math.cos(j * 1.05), 232 - k * 21 + 6 * math.sin(j * 1.05), 3.6, fill='#e8cc40', stroke='none') for j in range(6)) for k in range(8)) + T(284, 'huele MUY fuerte', 11.5, 150, True), 'Flor', 'Botoncitos amarillos', 'Botoncitos amarillos en espiga, de olor muy fuerte.'),
        tallo=(path(poly([(10, 60), (290, 60), (290, 290), (10, 290)]), fill='#6a8070', stroke='none') + ge_plant(150, 270, 1.05), 'Planta', 'De 5 a 20 cm', 'Matita plateada de 5 a 20 centímetros.'),
        raiz=(rock, 'Dónde vive', 'Grietas de altura', 'Vive en grietas de roca, donde cogerla ha costado muchas caídas.'),
        fruto=(''.join(ellipse(70 + (k % 7) * 27, 130 + (k // 7) * 30, 3.4, 7, 0.3 * (k % 3 - 1), fill='#a8905a', stroke=INK, sw=0.7) for k in range(21)) + T(238, 'rarísima en el Pirineo', 11.5, 150, True) + T(260, 'NO se recoge', 13, 150, True, DANG), 'Semilla', 'Diminuta', 'Semillas diminutas. Es rarísima aquí: no se recoge.'),
        evitar=(ev(bottle_(150, 250, 1.15, 'génépi'), 'con ETIQUETA', 'Licor comprado', 'una copita, adultos', bottle_(150, 250, 1.15, '', True) + line(74, 250, 226, 92, stroke=DANG, sw=8), 'CASERO', 'Licor casero', 'TUYONA sin control', 'Qué evitar: licor casero de genepí'),
                ['La tuyona, en cantidad, da convulsiones. Nunca con epilepsia, embarazo ni niños.', 'Convulsiones o desmayo: 112. Dudas: 91 562 04 20.']))


def lq_branch(x, y, a, s, depth, col):
    if depth == 0:
        return ''
    L = 34 * s
    ex, ey = x + L * math.sin(a), y - L * math.cos(a)
    w = (4.2 + depth * 2.2) * s
    nx, ny = math.cos(a), math.sin(a)
    out = path(poly([(x - nx * w, y - ny * w), (ex - nx * w * 0.8, ey - ny * w * 0.8), (ex + nx * w * 0.8, ey + ny * w * 0.8), (x + nx * w, y + ny * w)]), fill=col, stroke=INK, sw=0.7)
    for k in range(5):
        t = k / 5
        for sd in (-1, 1):
            px, py = x + (ex - x) * t + sd * nx * w, y + (ey - y) * t + sd * ny * w
            out += line(px, py, px + sd * nx * 3.4 * s, py + sd * ny * 3.4 * s - 2 * s, stroke='#3a2a1a', sw=0.8 * s)
    return out + lq_branch(ex, ey, a - 0.48, s * 0.82, depth - 1, light(col, 0.06)) + lq_branch(ex, ey, a + 0.44, s * 0.82, depth - 1, light(col, 0.06))


def lq_plant(x, y, s=1, col='#8a6a44', base='#a83a2a'):
    out = ''.join(lq_branch(x + a * 24 * s, y - 6 * s, a, s, 4, col) for a in (-0.95, 0.95, -0.45, 0.45, 0))
    return out + (''.join(ellipse(x + a * 24 * s, y - 6 * s, 11 * s, 6 * s, 0, fill=base, stroke='none') for a in (-0.95, -0.45, 0, 0.45, 0.95)) if base else '')


def liquen_islandia():
    ear = path(smooth([(76, 262), (72, 196), (92, 176), (208, 176), (228, 196), (224, 262)]), fill='#f0ece0', stroke='none')
    mug = path(smooth([(188, 130), (226, 138), (222, 178), (184, 184)], False), stroke='#8a9aa8', sw=9) + path(poly([(92, 112), (196, 112), (186, 206), (102, 206)]), fill='#f4f6f8', stroke=INK, sw=1.4) + ellipse(144, 112, 52, 12, 0, fill='#c8a860', stroke=INK, sw=1.2) + ''.join(curve([(120 + k * 24, 96), (114 + k * 24, 82), (122 + k * 24, 68)], '#b0b0a8', 2.2) for k in range(3)) + T(236, '1,5 g, tapado 10 minutos', 11.5, 150, True) + T(256, 'a sorbos; hasta 4 tazas al día', 10.5) + T(276, 'medicinas, 1 HORA aparte', 11.5, 150, True, DANG)
    edge = path(poly([(70, 292), (96, 180), (70, 90), (112, 70), (140, 150), (176, 70), (218, 88), (196, 184), (212, 292)]), fill='#8a6a44', stroke=INK, sw=1.3) + ''.join(line(px, py, px + dx, py + dy, stroke='#2a1a10', sw=2.6) for (px, py, dx, dy) in [(74 + k * 4, 276 - k * 20, -13, -5) for k in range(5)] + [(92 - k * 5, 166 - k * 17, -13, -4) for k in range(5)] + [(210 - k * 3, 276 - k * 20, 13, -5) for k in range(5)] + [(198 + k * 4, 168 - k * 17, 13, -4) for k in range(5)]) + T(60, 'PESTAÑAS en el borde', 11, 208, True)
    grow = lq_plant(150, 238, 0.8) + T(268, 'crece MILÍMETROS al año', 12, 150, True) + T(287, 'y guarda plomo del aire', 10.5)
    return pack(
        hoja=(edge, 'De cerca', 'Con pestañas', 'Tiras pardas con pestañas oscuras en el borde.'),
        flor=(T(150, 'NO tiene flores', 15, 150, True) + T(176, 'ni hojas ni raíz', 12) + circle(104, 226, 22, fill='#c8b0d8', stroke=INK, sw=1.1) + circle(196, 226, 22, fill='#8ab86a', stroke=INK, sw=1.1) + T(231, '+', 20, 150, True) + T(268, 'hongo', 11, 104, True) + T(268, 'alga', 11, 196, True), 'Qué es', 'Hongo y alga juntos', 'No es una planta: es un hongo y un alga que viven juntos.'),
        tallo=(lq_plant(150, 284, 1.22), 'Liquen', 'Pardo y tieso', 'Matita parda y tiesa, a menudo rojiza en la base.'),
        raiz=(mug, 'Infusión', 'Garganta y tos seca', 'Un gramo y medio en agua hirviendo, a sorbos. Hasta cuatro tazas al día.'),
        fruto=(grow, 'No lo recojas', 'Lentísimo', 'Crece milímetros al año y guarda metales del aire. Cómpralo.'),
        evitar=(ev(lq_plant(150, 256, 0.72), 'PARDO, con pestañas', 'Liquen de Islandia', 'comprado', lq_plant(150, 256, 0.72, '#d8e030', None), 'amarillo LIMÓN', 'Liquen del lobo', 'VENENO', 'Qué evitar: liquen del lobo'),
                ['No recojas líquenes: los hay tóxicos, y todos guardan contaminación.', 'Has tomado otro liquen: 91 562 04 20. Urgencias: 112.']))


SPECS = {'flor-neu': flor_neu, 'genepi': genepi, 'liquen-islandia': liquen_islandia}
