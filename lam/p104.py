from h6 import *
from p34 import winged_leaf, orange_flower
from p60 import citrus_fruit, lemon_leaf
from p89 import orange, orange_tree


def cut_citrus(x, y, r=40, rind='#f4c860', flesh='#f07a68', pith=0.86, n=11):
    out = circle(x, y, r, fill=rind, stroke=INK, sw=1) + circle(x, y, r * 0.95, fill='#fdf4e0', stroke='none')
    for k in range(n):
        a = 2 * math.pi * k / n
        d = math.pi / n * 0.86
        out += path(smooth([(x + r * 0.1 * math.cos(a), y + r * 0.1 * math.sin(a)), (x + r * pith * math.cos(a - d), y + r * pith * math.sin(a - d)), (x + r * pith * 1.02 * math.cos(a + d), y + r * pith * 1.02 * math.sin(a + d))], k=0.25), fill=flesh, stroke=light(flesh, 0.4), sw=0.6)
    return out


def pill(x, y, s=1, c='#d84a4a', a=0.5):
    return path(smooth(tf([(-9, 0), (-9, -20), (0, -29), (9, -20), (9, 0)], x, y, a, s), k=0.4), fill=c, stroke=INK, sw=1) + path(smooth(tf([(-9, 0), (-9, 20), (0, 29), (9, 20), (9, 0)], x, y, a, s), k=0.4), fill='#fdfdf8', stroke=INK, sw=1)


def aranger():
    fr = curve([(150, 60), (146, 100)], '#6a6a3a', 5) + orange(108, 130, 44, '#f4cc58') + orange(188, 126, 44, '#f4c04a') + orange(148, 184, 46, '#f6d060') + T(250, 'en RACIMO, como uvas gigantes', 10.5) + leaf(150, 86, -1.2, 0.5, 90, 26, 'eliptica', color='#3f7a32', pairs=4, petiole=4)
    left = path('M104 120 L114 252 Q116 262 126 262 L174 262 Q184 262 186 252 L196 120Z', fill='#eef4f4', stroke=INK, sw=1.3) + path('M107 160 L114 252 Q116 261 126 261 L174 261 Q184 261 186 252 L193 160Z', fill='#f8b04a', stroke='none') + T(100, 'zumo de naranja dulce', 10.5)
    right = path('M54 120 L64 252 Q66 262 76 262 L124 262 Q134 262 136 252 L146 120Z', fill='#eef4f4', stroke=INK, sw=1.3) + path('M57 160 L64 252 Q66 261 76 261 L124 261 Q134 261 136 252 L143 160Z', fill='#f07a68', stroke='none') + pill(200, 160, 1.1, '#d84a4a', 0.5) + pill(230, 214, 1.0, '#4a7ad8', -0.4) + pill(182, 232, 0.9, '#e8b020', 1.2) + line(170, 262, 262, 130, stroke=DANG, sw=6)
    return pack(
        hoja=(winged_leaf(150, 264, 0, 1.9) + callout(166, 236, 228, 214, 'ALA ancha', 'start') + T(292, 'brillante, siempre verde', 10.5), 'Hoja', 'Con el rabillo alado', 'Hojas grandes y brillantes, siempre verdes, con un ala clara en el rabillo.'),
        flor=(orange_flower(110, 150, 50) + orange_flower(224, 140, 26) + T(262, 'blanca y perfumada; abril y mayo', 10.5), 'Flor', 'Azahar', 'Flores blancas muy perfumadas en abril y mayo.'),
        tallo=(orange_tree(150, 285, 1.0).replace('#f0921e', '#f4d058'), 'Árbol', 'De 4 a 6 m', 'Árbol siempre verde, de copa redonda, de 4 a 6 metros. Necesita veranos largos.'),
        raiz=(root_panel('lenosa', base=shoot_base(150, 110, woody=True, h=60), labels=((150, 165, 206, 258, 'raíz del patrón'),)), 'Raíz', 'La del patrón', 'La raíz es la del patrón del injerto. No soporta el agua encharcada.'),
        fruto=(fr, 'Fruto', 'Grande y en racimo', 'Frutos de 10 a 15 cm, amarillos o rosados, en racimo. Cuanto más esperan en el árbol, más dulces.'),
        evitar=(ev(left, 'casi nunca choca', 'Naranja', 'Citrus × sinensis', right, 'CHOCA con medicinas', 'Pomelo', 'un vaso basta', 'Qué evitar: pomelo y medicinas'),
                ['NO con simvastatina, lovastatina, ciclosporina, tacrolimus y varias medicinas del corazón, la tensión o el cáncer. Mira el prospecto.', 'Da igual separarlos unas horas: el efecto dura más de un día. Pregunta en la farmacia.']))


# ------------------------------------------------------------ LLIMER
def lime(x, y, r=30, a=0, color='#7ab83a'):
    out = path(smooth(tf([(0, -r * 1.12), (r * 0.8, -r * 0.7), (r, 0), (r * 0.76, r * 0.75), (0, r * 1.05), (-r * 0.76, r * 0.75), (-r, 0), (-r * 0.8, -r * 0.7)], x, y, a)), fill=color, stroke=INK, sw=1)
    return out + ''.join(circle(x + r * 0.7 * math.cos(k * 2.4) * math.sqrt(k / 20), y + r * 0.8 * math.sin(k * 2.4) * math.sqrt(k / 20), 0.9, fill=dark(color, 0.2), stroke='none') for k in range(20)) + ellipse(x - r * 0.35, y - r * 0.4, r * 0.16, r * 0.28, 0.5, fill=light(color, 0.5), stroke='none')


def small_citrus(x, y, a=0, s=1):
    tip = at((0, -12), x, y, a, s)
    return path(poly(tf([(-1.5, 0), (-4.5, -9), (0, -12), (4.5, -9), (1.5, 0)], x, y, a, s)), fill='#5a8a45', stroke=INK, sw=0.7) + leaf(tip[0], tip[1], a, s, 66, 19, 'eliptica', 'festoneado', teeth=12, tooth=1, color='#4f8f3a', pairs=5, petiole=1, sw=0.9, waxy=True)


def lime_twig(x, y, s=1, fr='lime'):
    out = curve([(x, y), (x + 8 * s, y - 100 * s), (x - 4 * s, y - 200 * s)], '#5a7a3a', 3.4 * s)
    for k in range(7):
        sd = (-1) ** k
        yy = y - (22 + k * 27) * s
        out += small_citrus(x + 3 * s, yy, sd * 0.95, 0.85 * s) + line(x + 3 * s, yy, x + 3 * s - sd * 11 * s, yy - 7 * s, stroke='#4a5a2a', sw=1.6 * s)
    if fr == 'lime':
        out += lime(x - 34 * s, y - 62 * s, 21 * s) + lime(x + 40 * s, y - 118 * s, 21 * s)
    else:
        out += citrus_fruit(x - 36 * s, y - 64 * s, 0.9 * s) + citrus_fruit(x + 40 * s, y - 118 * s, 0.9 * s)
    return out


def llimer():
    hand = path(smooth([(96, 262), (90, 214), (76, 184), (86, 178), (104, 200), (104, 140), (114, 138), (120, 188), (124, 126), (135, 126), (137, 186), (144, 134), (154, 136), (153, 192), (164, 156), (173, 160), (168, 212), (160, 262)], k=0.35), fill='#f0c8a8', stroke=INK, sw=1.2)
    for (dx, dy, r) in ((112, 214, 9), (138, 206, 11), (128, 236, 8), (152, 226, 7)):
        hand += ellipse(dx, dy, r, r * 0.8, 0, fill='#d86a4a', stroke='#8a3a2a', sw=0.8)
    hand += circle(230, 104, 22, fill='#f8d040', stroke=INK, sw=1) + ''.join(line(230 + 27 * math.cos(k * 0.785), 104 + 27 * math.sin(k * 0.785), 230 + 38 * math.cos(k * 0.785), 104 + 38 * math.sin(k * 0.785), stroke='#e8b020', sw=3) for k in range(8)) + lime(226, 206, 24) + T(80, 'jugo + SOL', 12, 110, True, DANG) + T(286, 'ampollas en 1–3 días', 11, 150, True, DANG)
    return pack(
        hoja=(small_citrus(150, 262, 0, 2.6) + T(290, 'pequeña; ala ESTRECHA', 10.5), 'Hoja', 'Pequeña', 'Hojas pequeñas con un ala estrecha en el rabillo. Huelen a lima al frotarlas.'),
        flor=(orange_flower(110, 150, 40) + orange_flower(216, 130, 24) + T(250, 'blancas, varias veces al año', 10.5), 'Flor', 'Pequeña y blanca', 'Flores blancas pequeñas que salen varias veces al año.'),
        tallo=stem('redondo', '#5a7a3a', 'alternas', 'ESPINAS cortas', False, 'Rama', 'Con espinas', 'Arbolito de 2 a 4 metros, muy ramoso, con espinas cortas. La Tahití casi no tiene.', woody=True, sec='Corte: leñoso'),
        raiz=(root_panel('lenosa', base=shoot_base(150, 110, woody=True, h=60), labels=((150, 165, 206, 258, 'en maceta, 40 litros'),)), 'Raíz', 'Mejor en maceta', 'Es el cítrico más friolero: en maceta de 40 litros puedes guardarlo en noviembre.'),
        fruto=(lime(100, 160, 44) + cut_citrus(212, 160, 42, '#7ab83a', '#c8e088', 0.88, 10) + T(240, 'piel fina, muy jugosa') + T(258, 'amarilla si madura del todo', 10), 'Fruto', 'Verde y jugoso', 'Fruto verde, de piel fina y muy jugoso. Si madura del todo se vuelve amarillo.'),
        evitar=(frame(hand, 'Qué evitar: lima y sol', None),
                ['Exprímela DENTRO de casa y lávate las manos con jabón antes de salir al sol. Cuidado con los niños en la playa y la barbacoa.', 'Si te ha caído: lava, tapa del sol 48 horas y, con ampollas grandes o en un niño, al médico.']))


# ------------------------------------------------------------ PLATANERA
def ban_leaf(x, y, a=0, s=1, torn=True):
    out = leaf(x, y, a, s, 150, 26, 'oblonga', color='#5fa84a', vein='media', pairs=0, petiole=10, sw=1)
    for k in range(9):
        t = 0.14 + k * 0.085
        for sd in (-1, 1):
            p, q = at((0, -150 * t), x, y, a, s), at((sd * 25, -150 * t - 9), x, y, a, s)
            out += line(p[0], p[1], q[0], q[1], stroke='#3a7a2a', sw=(1.6 if torn and k % 3 == 1 else 0.6) * s)
    return out


def banana(x, y, a=0, s=1, color='#f6d838'):
    out = path(smooth(tf([(0, 0), (-9, -10), (-13, -34), (-7, -60), (4, -74), (9, -70), (7, -52), (6, -30), (9, -8)], x, y, a, s)), fill=color, stroke=INK, sw=1)
    return out + curve(tf([(0, -6), (-4, -34), (4, -66)], x, y, a, s), dark(color, 0.25), 0.9 * s)


def ban_tree(x, y, s=1, fruit=True):
    out = path(poly([(x - 14 * s, y), (x + 14 * s, y), (x + 9 * s, y - 100 * s), (x - 9 * s, y - 100 * s)]), fill='#a8b868', stroke=INK, sw=1) + ''.join(curve([(x + d * s, y), (x + d * 0.6 * s, y - 98 * s)], '#7a8a40', 1) for d in (-6, 2, 8))
    for a in (-1.25, -0.75, -0.25, 0.25, 0.75, 1.25):
        out += ban_leaf(x, y - 96 * s, a, 0.72 * s)
    if fruit:
        out += curve([(x + 4 * s, y - 98 * s), (x + 30 * s, y - 100 * s), (x + 38 * s, y - 40 * s)], '#8a9a50', 4 * s)
        for r in range(3):
            for k in range(3):
                out += banana(x + (30 + k * 8 + r * 2) * s, y - (68 - r * 15) * s, 0.4 * (k - 1), 0.24 * s, '#c8d048')
        out += path(smooth([(x + 38 * s, y - 44 * s), (x + 30 * s, y - 26 * s), (x + 38 * s, y - 8 * s), (x + 46 * s, y - 26 * s)]), fill='#8a2a4a', stroke=INK, sw=0.8)
    return out


def plane_tree(x, y, s=1):
    out = path(poly([(x - 9 * s, y), (x + 9 * s, y), (x + 6 * s, y - 100 * s), (x - 6 * s, y - 100 * s)]), fill='#c8c8a8', stroke=INK, sw=1)
    for (dx, dy, r) in ((-3, 20, 5), (3, 44, 5), (-2, 68, 4), (3, 86, 3)):
        out += ellipse(x + dx * s, y - dy * s, 3.4 * s, r * 1.6 * s, 0, fill='#8a9a6a', stroke='none')
    for (dx, dy, r) in ((-36, 130, 38), (36, 130, 38), (0, 166, 44), (0, 120, 36)):
        out += circle(x + dx * s, y - dy * s, r * s, fill='#6a9f4a', stroke='#3f6a2a', sw=1)
    for (dx, dy) in ((-52, 100), (-20, 92), (24, 90), (54, 102)):
        out += line(x + dx * s, y - (dy + 16) * s, x + dx * s, y - dy * s, stroke='#8a7a4a', sw=1) + circle(x + dx * s, y - dy * s, 5.4 * s, fill='#a88a4a', stroke=INK, sw=0.7)
    return out


def plataner_fruiter():
    fl = curve([(110, 56), (150, 80), (156, 130)], '#8a9a50', 8)
    for r in range(3):
        for k in range(5):
            fl += banana(118 + k * 17, 130 + r * 20, 0.3 * (k - 2) * 0.6, 0.42, '#a8c050')
    fl += path(smooth([(156, 176), (128, 214), (154, 284), (184, 214)]), fill='#8a2a4a', stroke=INK, sw=1.2) + curve([(156, 180), (146, 220), (154, 276)], '#5a1a30', 1.2) + T(230, 'punta', 10.5, 226) + T(244, 'GRANATE', 10.5, 226, True)
    return pack(
        hoja=(ban_leaf(150, 276, 0, 1.42) + T(290, '', 10), 'Hoja', 'Enorme', 'Hojas de hasta 2 metros, con un nervio central grueso. El viento las rasga y no pasa nada.'),
        flor=(fl, 'Flor', 'Corazón granate', 'La flor cuelga con una punta granate como un corazón. Encima van saliendo las manos de plátanos.'),
        tallo=(ban_tree(150, 288, 1.1), 'Planta', 'No es un árbol', 'Es una hierba gigante: su «tronco» son hojas enrolladas. Cada tallo da un racimo y muere.'),
        raiz=(root_panel('fibrosa', '#c8a878', base=shoot_base(150, 110, '#a8b868', 60), L=110, labels=((150, 150, 210, 256, 'deja UN solo hijo'),)), 'Raíz', 'Saca hijos', 'De la base salen hijos. Deja solo uno por mata para que el fruto engorde.'),
        fruto=(banana(100, 236, -0.35, 1.9) + banana(142, 236, -0.05, 1.9) + banana(188, 236, 0.25, 1.9) + T(272, 'verde se corta; madura colgado', 10.5), 'Fruto', 'Plátano', 'Se corta verde, cuando pierde las aristas, y madura colgado en casa.'),
        evitar=(ev(ban_tree(150, 288, 0.95), 'HIERBA gigante; da plátanos', 'Platanera', 'Musa', plane_tree(150, 288, 1.0), 'ÁRBOL de calle; bolas', 'Plátano de sombra', 'Platanus: no da fruta', 'Platanera y plátano de sombra', False, True),
                ['Comparten el nombre, nada más. Muchas plataneras de jardín (Musa basjoo) tampoco dan fruta comestible.', 'Con alergia al látex, prueba con cuidado: puede dar reacción. Labios hinchados o ahogo: 112.']))


SPECS = {'aranger': aranger, 'llimer': llimer, 'plataner-fruiter': plataner_fruiter}
