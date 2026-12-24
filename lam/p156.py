from h6 import *
from p62 import samara_pair, beech_leaf
from p61 import wood_block
from p39 import bean_plant


def dome(x, y, s=1, col='#5f8a45', h=190, w=78, trunk='#8a7a68', dots=None):
    """Árbol redondeado hecho de bolas de hoja."""
    out = path(poly([(x - 9 * s, y), (x - 6 * s, y - h * 0.5 * s), (x + 6 * s, y - h * 0.5 * s), (x + 9 * s, y)]), fill=trunk, stroke=INK, sw=1)
    cols = col if isinstance(col, (list, tuple)) else (col, light(col, 0.1), dark(col, 0.1))
    for k in range(64):
        q = math.sqrt((k + 0.5) / 64)
        out += circle(x + w * q * math.cos(k * 2.4) * s, y - (h * 0.68 - h * 0.32 * q * math.sin(k * 2.4)) * s, (13 + (k * 7) % 5) * s, fill=cols[k % len(cols)], stroke='none')
    if dots:
        for k in range(26):
            q = math.sqrt((k + 0.5) / 26)
            out += dots(x + w * q * math.cos(k * 2.4 + 0.5) * s, y - (h * 0.68 - h * 0.32 * q * math.sin(k * 2.4 + 0.5)) * s, k)
    return out


def wood(face, end, grain, a, b, danger=False):
    return wood_block(76, 130, 120, 96, face, end, grain=grain) + T(256, a, 11.5, 150, True) + T(276, b, 10.5, 150, danger, DANG if danger else LABEL)


def li_leaf(x, y, a=0, s=1, col='#5f9a45'):
    pts = []
    for k in range(5):
        c = (k - 2) * 1.12
        pts += [(20 * math.sin(c - 0.56), -20 * math.cos(c - 0.56)), (52 * math.sin(c - 0.18), -52 * math.cos(c - 0.18)), (80 * math.sin(c), -80 * math.cos(c)), (52 * math.sin(c + 0.18), -52 * math.cos(c + 0.18))]
    pts += [(20 * math.sin(2.8), -20 * math.cos(2.8)), (0, 8), (-20 * math.sin(2.8), -20 * math.cos(2.8))]
    out = line(*at((0, 6), x, y, a, s), *at((0, 70), x, y, a, s), stroke='#8a9a5a', sw=2.6 * s) + path(poly(tf(pts, x, y, a, s)), fill=col, stroke=INK, sw=1)
    return out + ''.join(line(x, y, *at((70 * math.sin((k - 2) * 1.12), -70 * math.cos((k - 2) * 1.12)), x, y, a, s), stroke=dark(col, 0.3), sw=0.9) for k in range(5))


def li_ball(x, y, r=26, s=1):
    out = line(x, y - r, x, y - r * 2.6, stroke='#7a6a4a', sw=2)
    out += circle(x, y, r * 0.86, fill='#7a5a34', stroke=INK, sw=1)
    for k in range(20):
        a = k * 0.314
        out += path(poly([(x + r * 0.8 * math.cos(a - 0.1), y + r * 0.8 * math.sin(a - 0.1)), (x + r * 1.3 * math.cos(a), y + r * 1.3 * math.sin(a)), (x + r * 0.8 * math.cos(a + 0.1), y + r * 0.8 * math.sin(a + 0.1))]), fill='#8a6a40', stroke=INK, sw=0.5)
    return out + ''.join(circle(x + r * 0.62 * math.sqrt((k + 0.5) / 12) * math.cos(k * 2.4), y + r * 0.62 * math.sqrt((k + 0.5) / 12) * math.sin(k * 2.4), r * 0.13, fill='#3a2a18', stroke='none') for k in range(12))


def liquidambar():
    fl = line(150, 70, 150, 210, stroke='#7a9a5a', sw=3) + ''.join(circle(150 + dx, 84 + k * 18, 12, fill='#a8b860', stroke=INK, sw=0.8) for k, dx in enumerate((-9, 9, -10, 10, -8, 8))) + line(150, 206, 196, 232, stroke='#7a9a5a', sw=2.4) + circle(200, 240, 16, fill='#8aa050', stroke=INK, sw=0.9) + T(284, 'poco vistosa, verdosa', 10.5)
    mapl = li_leaf(96, 150, -0.35, 0.6, '#6a9a45') + li_leaf(204, 150, 0.35, 0.6, '#6a9a45') + line(150, 60, 150, 280, stroke='#8a7a5a', sw=5) + samara_pair(150, 236, 1.1)
    alt = line(150, 60, 150, 284, stroke='#8a7a5a', sw=5) + li_leaf(96, 128, -0.35, 0.6, '#c8302a') + li_leaf(204, 176, 0.35, 0.6, '#e8902a') + li_ball(116, 254, 15)
    return pack(
        hoja=(li_leaf(150, 190, 0, 1.45), 'Hoja', 'Estrella de 5 puntas', 'Hojas en estrella de cinco puntas que huelen a resina.'),
        flor=(fl, 'Flor', 'Bolitas verdes', 'Flores verdosas en bolitas, poco vistosas, en marzo y abril.'),
        tallo=(dome(150, 290, 1.05, ('#c8302a', '#e8902a', '#8a2a5a', '#d8582a', '#f0b83a'), 220, 72), 'Árbol', 'Rojo, naranja y morado', 'En otoño lleva rojo, naranja y morado a la vez.'),
        raiz=(wood('#b87a52', '#a86a44', '#7a4428', 'se TUERCE al secar: peso encima', 'listones cada 30 cm'), 'Madera', 'Parda rojiza', 'Madera fina que se tuerce al secar. Pon listones cada 30 centímetros y peso.'),
        fruto=(li_ball(96, 180, 34) + li_ball(204, 160, 34) + T(260, 'pinchan y hacen RESBALAR', 11.5, 150, True), 'Fruto', 'Bola con pinchos', 'Bolas marrones con pinchos que cuelgan todo el invierno.'),
        evitar=(ev(alt, 'hojas ALTERNAS; bolas', 'Liquidámbar', 'huele a resina', mapl, 'de DOS en dos; con alas', 'Arce', 'Acer', 'Liquidámbar y arce', danger=False, neutral=True),
                ['Mira cómo salen las hojas: de una en una o de dos en dos.', 'Ninguno de los dos se come.']))


def ct_leaf(x, y, a=0, s=1, col='#7ab05a'):
    out = line(x, y, *at((0, 44), x, y, a, s), stroke='#8a9a5a', sw=3.4 * s)
    out += path(smooth(tf([(0, -6), (-26, 10), (-56, 0), (-70, -36), (-54, -84), (-16, -126), (0, -144), (16, -126), (54, -84), (70, -36), (56, 0), (26, 10)], x, y, a, s)), fill=col, stroke=INK, sw=1)
    return out + line(x, y - 4 * s, *at((0, -132), x, y, a, s), stroke=dark(col, 0.3), sw=1.4 * s) + ''.join(curve([at((0, -8 - k * 24), x, y, a, s), at((sd * 30, -30 - k * 24), x, y, a, s), at((sd * (54 - k * 9), -52 - k * 22), x, y, a, s)], dark(col, 0.28), 1.1 * s) for k in range(4) for sd in (-1, 1))


def ct_flower(x, y, s=1):
    out = ''.join(path(smooth(tf([(-5, -6), (-19, -30), (-12, -48), (0, -44), (12, -48), (19, -30), (5, -6)], x, y, k * 1.2566, s)), fill='#fdfaf4', stroke=INK, sw=0.9) for k in range(5))
    out += circle(x, y, 13 * s, fill='#fff6c8', stroke=INK, sw=0.7)
    out += ''.join(ellipse(*at((sd * 6, 16 + 5 * j), x, y, 0, s), 1.8 * s, 6 * s, sd * 0.3, fill='#e8a020', stroke='none') for sd in (-1, 1) for j in (0, 2))
    return out + ''.join(circle(*at((r * math.cos(k * 2.4), r * math.sin(k * 2.4)), x, y, 0, s), 1.7 * s, fill='#7a2a8a', stroke='none') for k, r in enumerate((17, 21, 25, 18, 23, 27, 20, 24, 16, 28, 22, 19)))


def ct_pods(x, y, s=1, n=6, L=170):
    return ''.join(path(smooth(tf([(0, 0), (-3, 14), (-4, L * 0.5), (-2, L), (2, L), (4, L * 0.5), (3, 14)], x + (k - (n - 1) / 2) * 17 * s, y + (k % 2) * 10 * s, 0.03 * (k - 2.5), s)), fill='#8a6a44' if k % 2 else '#9a7a50', stroke=INK, sw=0.9) for k in range(n))


def catalpa():
    tree = dome(150, 288, 1.0, '#7ab05a', 210, 86, dots=lambda px, py, k: circle(px, py, 5, fill='#fdfaf4', stroke='#c8c0b0', sw=0.5) if k % 2 else line(px, py, px + 1, py + 34, stroke='#8a6a44', sw=2.6))
    left = bean_plant(150, 285, 1.0)
    right = curve([(40, 82), (150, 64), (260, 82)], '#8a7a64', 6) + ct_leaf(80, 96, 2.7, 0.55) + ct_leaf(222, 96, 3.6, 0.55) + ct_pods(150, 74, 1.0, 6, 176)
    return pack(
        hoja=(ct_leaf(150, 232, 0, 1.25), 'Hoja', 'Corazón ENORME', 'Hojas enormes en forma de corazón, de tres en tres.'),
        flor=(ct_flower(150, 164, 1.9), 'Flor', 'Blanca, con manchas', 'Flores blancas y rizadas con manchas moradas y amarillas.'),
        tallo=(tree, 'Árbol', 'Copa redonda', 'Copa ancha y redonda, con flores blancas en junio.'),
        raiz=(wood('#c8b088', '#b8a078', '#8a7048', 'blanda y fácil de TALLAR', 'aguanta bien enterrada: postes'), 'Madera', 'Ligera y fácil', 'Madera ligera, fácil de tallar. Aguanta bien enterrada.'),
        fruto=(ct_pods(118, 62, 1.0, 6, 176) + ''.join(ellipse(236, 110 + k * 40, 14, 5, 0.1, fill='#c8b090', stroke=INK, sw=0.8) + ''.join(line(236 + sd * 14, 110 + k * 40, 236 + sd * 28, 104 + k * 40 + j * 5, stroke='#d8ccb0', sw=1) for sd in (-1, 1) for j in range(3)) for k in range(3)) + T(286, 'NO son judías', 13, 150, True, DANG), 'Fruto', 'Vaina finísima', 'Vainas finas de veinte a cuarenta centímetros. No son judías.'),
        evitar=(ev(left, 'mata de HUERTO', 'Judía', 'bien cocida', right, 'cuelgan de un ÁRBOL', 'Catalpa', 'no se come; raíz TÓXICA', 'Qué evitar: «judías» de árbol'),
                ['Ninguna judía crece en un árbol de la calle.', 'Se ha comido vaina o raíz: 91 562 04 20. Urgencias: 112.']))


def mg_leaf(x, y, a=0, s=1, under=False):
    col = '#a8683a' if under else '#2f6a35'
    return leaf(x, y, a, s, 150, 52, 'eliptica', 'entero', color=col, pairs=8, petiole=20, sw=1, waxy=not under)


def mg_flower(x, y, s=1):
    out = ''
    for (R, n, w) in ((86, 6, 34), (66, 5, 28), (44, 4, 20)):
        for k in range(n):
            out += path(smooth(tf([(-6, -4), (-w * 0.8, -R * 0.5), (-w * 0.6, -R * 0.9), (0, -R), (w * 0.6, -R * 0.9), (w * 0.8, -R * 0.5), (6, -4)], x, y, k * 2 * math.pi / n + R, s)), fill=('#fdfaf0', '#f8f2e0')[k % 2], stroke=INK, sw=0.8)
    out += ellipse(x, y - 4 * s, 10 * s, 16 * s, 0, fill='#d8d08a', stroke=INK, sw=0.9)
    return out + ''.join(line(x + 9 * s * math.cos(k * 0.45), y + 10 * s + 3 * s * math.sin(k), x + 15 * s * math.cos(k * 0.45), y + 14 * s + 5 * s * math.sin(k), stroke='#c86a8a', sw=1.6 * s) for k in range(7))


def mg_cone(x, y, s=1):
    out = ellipse(x, y, 30 * s, 48 * s, 0, fill='#a8905a', stroke=INK, sw=1.1)
    for r in range(5):
        for k in range(3):
            px, py = x + (k - 1) * 17 * s + (r % 2) * 6 * s - 3 * s, y + (r - 2) * 17 * s
            out += ellipse(px, py, 8 * s, 8 * s, 0, fill='#8a7244', stroke=INK, sw=0.7)
            if (r + k) % 2 == 0:
                out += ellipse(px, py, 5.4 * s, 6.4 * s, 0, fill='#d8202a', stroke=INK, sw=0.7)
    for (dx, dy, L) in ((26, -10, 26), (30, 22, 34), (-28, 14, 30)):
        out += line(x + dx * s, y + dy * s, x + dx * 1.2 * s, y + (dy + L) * s, stroke='#e8e0d0', sw=1) + ellipse(x + dx * 1.2 * s, y + (dy + L + 6) * s, 6 * s, 7.4 * s, 0, fill='#d8202a', stroke=INK, sw=0.8)
    return out + line(x, y + 48 * s, x, y + 78 * s, stroke='#7a6a4a', sw=6 * s)


def magnolia():
    left = line(150, 290, 150, 90, stroke='#8a7a5a', sw=5) + ''.join(mg_leaf(150, 250 - k * 34, (-1) ** k * 0.9, 0.62, k == 1) for k in range(5)) + mg_flower(150, 92, 0.42)
    right = line(150, 290, 150, 90, stroke='#7a8a5a', sw=5) + ''.join(mg_leaf(150, 250 - k * 34, (-1) ** k * 0.9, 0.62) for k in range(5)) + path(smooth([(147, 92), (144, 72), (150, 60), (156, 72), (153, 92)]), fill='#c83a3a', stroke=INK, sw=0.9) + ''.join(path(smooth([(214, 180 + j * 24), (207, 192 + j * 24), (214, 199 + j * 24), (221, 192 + j * 24)]), fill='#ffffff', stroke=INK, sw=1) for j in range(3))
    return pack(
        hoja=(mg_leaf(98, 244, -0.08, 1.12) + mg_leaf(206, 244, 0.08, 1.12, True) + T(290, 'debajo, pelo CANELA', 11, 208, True), 'Hoja', 'Dura y brillante', 'Hojas duras y brillantes, con pelo de color canela por debajo.'),
        flor=(mg_flower(150, 172, 1.2), 'Flor', 'Blanca, enorme', 'Flor blanca de hasta veinticinco centímetros que huele a limón.'),
        tallo=(dome(150, 290, 1.02, '#2f6a35', 220, 74, dots=lambda px, py, k: circle(px, py, 6, fill='#fdfaf0', stroke='#a8a898', sw=0.6) if k % 3 == 0 else ''), 'Árbol', 'Siempre verde', 'Árbol siempre verde, de copa densa.'),
        raiz=(wood('#e0d4a8', '#d0c498', '#a89a60', 'clara y fina: muy buena al TORNO', 'para interior'), 'Madera', 'Clara y fina', 'Madera clara de grano fino, muy buena al torno.'),
        fruto=(mg_cone(150, 150, 1.45) + T(284, 'semillas rojas: NO se comen', 12, 150, True, DANG), 'Fruto', 'Piña con semillas rojas', 'Piña de la que cuelgan semillas rojas. No se comen.'),
        evitar=(ev(left, 'debajo, CANELA', 'Magnolio', 'sin leche', right, 'suelta LECHE blanca', 'Ficus de hoja grande', 'irrita la piel', 'Qué evitar: la leche del ficus'),
                ['Si al romper una hoja sale leche blanca, no es un magnolio.', 'Niño que ha comido semillas o hojas: 91 562 04 20. Urgencias: 112.']))


SPECS = {'liquidambar': liquidambar, 'catalpa': catalpa, 'magnolia': magnolia}
