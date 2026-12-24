from h6 import *
from p03 import palm_leaf
from p52 import latex_drop
from p105 import fei_twig


def pap_leaf(x, y, a=0, s=1):
    out = line(*at((0, 78), x, y, a, s), *at((0, 0), x, y, a, s), stroke='#a8c078', sw=4 * s)
    for k in range(7):
        an = -2.1 + k * 0.7
        out += leaf(x, y, a + an, s, 78, 19, 'eliptica', 'dentado', teeth=4, tooth=8, color='#5f9a4a', pairs=5, petiole=0, sw=0.9)
    return out


def pap_fruit(x, y, s=1, col='#f0a030', cut=False, tint=None):
    pts = [(-9, -58), (-26, -28), (-32, 16), (-20, 48), (0, 58), (20, 48), (32, 16), (26, -28), (9, -58)]
    out = path(smooth(tf(pts, x, y, 0, s)), fill=col, stroke=INK, sw=1.2)
    if tint:
        out += path(smooth(tf([(-26, 10), (0, 0), (26, 10), (16, 42), (0, 50), (-16, 42)], x, y, 0, s)), fill=tint, stroke='none')
    if cut:
        out += path(smooth(tf([(px * 0.86, py * 0.9) for px, py in pts], x, y, 0, s)), fill='#f47a3a', stroke='none')
        out += path(smooth(tf([(0, -34), (-13, -6), (-13, 22), (0, 38), (13, 22), (13, -6)], x, y, 0, s)), fill='#f8c08a', stroke='#c85a20', sw=0.9)
        for k in range(20):
            q = 1 - abs(k // 4 - 2) * 0.22
            out += circle(x + ((k % 4) - 1.5) * 6.4 * q * s, y + (-18 + (k // 4) * 11) * s, 3.2 * s, fill='#22261e', stroke='#8a8a7a', sw=0.5)
    return out


def pap_tree(x, y, s=1):
    out = path(poly([(x - 9 * s, y), (x + 9 * s, y), (x + 7 * s, y - 150 * s), (x - 7 * s, y - 150 * s)]), fill='#b8a888', stroke=INK, sw=1) + ''.join(line(x - 8 * s, y - (12 + k * 13) * s, x + 8 * s, y - (12 + k * 13) * s, stroke='#8a7a5a', sw=1) for k in range(8))
    for a in (-1.7, -1.15, -0.6, 0, 0.6, 1.15, 1.7):
        b = at((0, -42), x, y - 148 * s, a, s)
        out += pap_leaf(b[0], b[1], a, 0.5 * s)
    for (dx, h, c) in ((-14, 132, '#7aa04a'), (14, 130, '#8aa84a'), (-15, 112, '#d8b83a'), (15, 108, '#f0a030'), (0, 118, '#a8b040')):
        out += pap_fruit(x + dx * s, y - h * s, 0.3 * s, c)
    return out


def papaia():
    return pack(
        hoja=(pap_leaf(150, 190, 0, 1.25), 'Hoja', 'Mano enorme', 'Hojas enormes de siete dedos, con el rabo hueco y largo.'),
        flor=(radial_flower(150, 160, 78, 5, '#fdf8e0', 'lanceolada', center='#e8d070', cr=12, sw=1.1) + T(270, 'quédate con la de DOS sexos', 11, 150, True), 'Flor', 'Crema, de cera', 'Flores crema pegadas al tronco. Hay plantas macho, hembra y con los dos sexos.'),
        tallo=(pap_tree(150, 288, 1.05), 'Planta', 'Tronco sin ramas', 'Tronco recto sin ramas, de 2 a 4 metros, con corona de hojas.'),
        raiz=(root_panel('fibrosa', '#d8b88a', L=120, base=pap_tree(150, 112, 0.34)) + path(smooth([(20, 262), (90, 256), (160, 264), (230, 256), (284, 262)], False), stroke='#5a9ac8', sw=6) + T(288, 'con agua en la raíz, muere en 2 días', 10, 150, True, DANG), 'Raíz', 'Teme el agua', 'Raíces blandas. Si el suelo se encharca, muere en dos días.'),
        fruto=(pap_fruit(150, 164, 1.6, '#f0a030', True) + T(284, 'pulpa naranja, semillas negras', 10.5), 'Fruto', 'Naranja por dentro', 'Pulpa naranja con semillas negras en el centro.'),
        evitar=(ev(pap_fruit(150, 170, 1.55, '#f0a030'), 'AMARILLA; cede al dedo', 'Madura', 'se come', pap_fruit(150, 158, 1.55, '#5f9a44') + latex_drop(140, 252, 1.6) + latex_drop(158, 256, 1.2), 'DURA; suelta LECHE', 'Verde', 'NO en el embarazo', 'Papaya madura y papaya verde'),
                ['En el embarazo, solo bien madura. Con alergia al látex puede dar reacción.', 'Labios hinchados o ahogo: 112.']))


def lit_leaf(x, y, a=0, s=1, col='#3f7f3c'):
    out = line(*at((0, 16), x, y, a, s), *at((0, -84), x, y, a, s), stroke='#a87a5a', sw=2.6 * s)
    for (h, l) in ((14, 74), (46, 78), (78, 72)):
        for sd in (-1, 1):
            b = at((0, -h), x, y, a, s)
            out += leaf(b[0], b[1], a + sd * (1.0 - h * 0.006), s, l, 14, 'lanceolada', color=col, pairs=6, petiole=5, sw=0.9, waxy=True)
    return out


def lit_fruit(x, y, r=20, col='#d84a5a', peeled=False):
    out = circle(x, y, r, fill=col, stroke=INK, sw=1.1)
    for k in range(28):
        q = r * 0.92 * math.sqrt((k + 0.5) / 28)
        px, py = x + q * math.cos(k * 2.4), y + q * math.sin(k * 2.4)
        out += path(poly([(px - r * 0.09, py + r * 0.07), (px, py - r * 0.1), (px + r * 0.09, py + r * 0.07)]), fill=dark(col, 0.25), stroke='none')
    if peeled:
        out += path(smooth([(x - r * 0.82, y - r * 0.05), (x - r * 0.4, y + r * 0.12), (x, y - r * 0.06), (x + r * 0.4, y + r * 0.12), (x + r * 0.82, y - r * 0.05), (x + r * 0.62, y - r * 0.7), (x, y - r * 0.96), (x - r * 0.62, y - r * 0.7)]), fill='#fbf8f4', stroke=INK, sw=1) + ellipse(x - r * 0.3, y - r * 0.5, r * 0.13, r * 0.2, 0.5, fill='#ffffff', stroke='#e0dcd4', sw=0.6)
    return out


def lit_bunch(x, y, s=1, col='#d84a5a'):
    out = ''
    P = ((-30, 34), (0, 28), (30, 36), (-44, 66), (-14, 62), (16, 66), (44, 70), (-28, 96), (2, 98), (32, 100))
    for (dx, dy) in P:
        out += line(x, y, x + dx * s, y + dy * s, stroke='#a87a5a', sw=1.8 * s)
    return out + ''.join(lit_fruit(x + dx * s, y + dy * s, 15 * s, col) for (dx, dy) in P)


def lit_twig(x, y, s=1, col='#d84a5a'):
    return curve([(x, y - 220 * s), (x + 6 * s, y - 180 * s), (x, y - 126 * s)], '#a87a5a', 5 * s) + lit_leaf(x - 24 * s, y - 176 * s, -1.5, 0.62 * s) + lit_leaf(x + 26 * s, y - 178 * s, 1.5, 0.62 * s) + lit_bunch(x, y - 128 * s, s, col)


def litxi():
    kid = circle(96, 128, 26, fill='#f0d0b0', stroke=INK, sw=1.2) + path(smooth([(70, 122), (76, 98), (98, 92), (120, 102), (122, 120), (98, 108)]), fill='#5a3a24', stroke=INK, sw=1) + path(poly([(86, 128), (93, 128)], False), stroke=INK, sw=2) + path(poly([(100, 128), (107, 128)], False), stroke=INK, sw=2) + path(smooth([(88, 144), (96, 140), (104, 144)], False), stroke=INK, sw=1.6) + path(smooth([(66, 226), (72, 166), (96, 156), (120, 166), (126, 226)]), fill='#5a8ac0', stroke=INK, sw=1.2)
    plate = ellipse(208, 206, 54, 14, 0, fill='#ffffff', stroke=INK, sw=1.2) + ''.join(lit_fruit(208 + dx, 194 - dy, 13) for (dx, dy) in ((-28, 0), (0, 2), (28, 0), (-14, 20), (14, 20), (0, 40)))
    flw = line(150, 292, 150, 90, stroke='#a87a5a', sw=4)
    for k in range(9):
        for sd in (-1, 1):
            w = 84 - k * 8
            flw += line(150, 262 - k * 19, 150 + sd * w, 236 - k * 19, stroke='#a87a5a', sw=1.6) + ''.join(circle(150 + sd * w * (0.3 + j * 0.18), 262 - k * 19 - 26 * (0.3 + j * 0.18) + (j % 2) * 4, 4.2, fill='#d8dc90', stroke='#8a8a3a', sw=0.6) for j in range(5))
    return pack(
        hoja=(lit_leaf(150, 256, 0, 1.4), 'Hoja', 'De 4 a 8 folíolos', 'Hojas de 4 a 8 folíolos brillantes. Las nuevas son rojizas.'),
        flor=(flw, 'Flor', 'Racimo sin pétalos', 'Grandes racimos de florecitas verdosas sin pétalos, de marzo a mayo.'),
        tallo=(line(150, 290, 150, 190, stroke='#8a7a68', sw=18) + ''.join(leaf(150 + 96 * math.sqrt(((k * 13) % 97) / 97) * math.cos(k * 2.4), 148 + 62 * math.sqrt(((k * 13) % 97) / 97) * math.sin(k * 2.4), k * 1.7, 0.5, 60, 14, 'lanceolada', color=('#3f7f3c', '#4f8f48', '#2f6f34')[k % 3], sw=0.6, petiole=2) for k in range(97)) + ''.join(lit_fruit(150 + 74 * math.sqrt((k + 0.6) / 13) * math.cos(k * 2.4 + 1), 146 + 46 * math.sqrt((k + 0.6) / 13) * math.sin(k * 2.4 + 1), 7) for k in range(13)), 'Planta', 'Copa redonda', 'Árbol siempre verde de copa redonda, de 4 a 8 metros.'),
        raiz=(kid + plate + T(262, 'nunca en AYUNAS', 13, 150, True, DANG) + T(282, 'baja el azúcar: convulsiones', 10.5), 'Niños', 'Nunca en ayunas', 'Un niño en ayunas que come muchos lichis puede sufrir una bajada de azúcar grave.'),
        fruto=(lit_fruit(100, 164, 50) + lit_fruit(212, 164, 50, '#d84a5a', True) + T(246, 'cáscara rugosa, pulpa BLANCA', 11) + T(268, 'semilla: no se come', 11, 150, True, WARN), 'Fruto', 'Rojo y blanco', 'Cáscara roja y rugosa, pulpa blanca y una semilla marrón que no se come.'),
        evitar=(ev(lit_twig(150, 270, 0.7), 'ROJO del todo', 'Maduro', 'se come', lit_twig(150, 270, 0.7, '#8ab050'), 'VERDE', 'Sin madurar', 'NO se come', 'Lichi maduro y lichi verde'),
                ['El verde lleva más de la sustancia que baja el azúcar. No madura después de cogerlo.', 'Niño muy dormido, confuso o con convulsiones tras comer lichis: 112.']))


def gua_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 84, 24, 'eliptica', color='#6a9a50', pairs=9, petiole=7, sw=0.9)


def gua_fruit(x, y, s=1, cut=False, col='#e8d860'):
    out = path(smooth(tf([(-9, -40), (-28, -18), (-34, 12), (-20, 38), (0, 43), (20, 38), (34, 12), (28, -18), (9, -40)], x, y, 0, s)), fill=col, stroke=INK, sw=1.2)
    if cut:
        out += path(smooth(tf([(-7, -34), (-24, -15), (-28, 11), (-17, 32), (0, 36), (17, 32), (28, 11), (24, -15), (7, -34)], x, y, 0, s)), fill='#f08a8a', stroke='none') + ellipse(x, y + 4 * s, 16 * s, 19 * s, 0, fill='#f4a0a0', stroke='#d86a6a', sw=0.8)
        out += ''.join(circle(x + 13 * math.sqrt((k + 0.5) / 16) * math.cos(k * 2.4) * s, y + 4 * s + 16 * math.sqrt((k + 0.5) / 16) * math.sin(k * 2.4) * s, 2.1 * s, fill='#f4e8c0', stroke='#a8884a', sw=0.5) for k in range(16))
        return out
    return out + ''.join(path(poly(tf([(-3, 40), (0, 51), (3, 40)], x, y, (k - 2) * 0.16, s)), fill='#8a7a3a', stroke=INK, sw=0.6) for k in range(5))


def gua_twig(x, y, s=1):
    out = curve([(x, y), (x + 5 * s, y - 100 * s), (x, y - 200 * s)], '#b87a50', 4 * s)
    for k in range(5):
        for sd in (-1, 1):
            out += gua_leaf(x + 3 * s, y - (30 + k * 36) * s, sd * 1.0, 0.74 * s)
    for (dx, h) in ((-30, 66), (32, 104), (-28, 146)):
        out += line(x, y - (h + 26) * s, x + dx * s, y - (h + 20) * s, stroke='#8a9a4a', sw=1.6) + gua_fruit(x + dx * s, y - h * s, 0.44 * s)
    return out


def guaiaba():
    bark = path(poly([(104, 290), (196, 290), (188, 62), (112, 62)]), fill='#c88a5a', stroke=INK, sw=1.2) + ''.join(path(smooth([(116 + (k * 37) % 48, 84 + k * 33), (142 + (k * 37) % 48, 92 + k * 33), (138 + (k * 37) % 48, 116 + k * 33), (118 + (k * 37) % 48, 110 + k * 33)]), fill=('#a8b888', '#e0b088', '#b0a080')[k % 3], stroke='#8a5a38', sw=0.9) for k in range(6))
    bag = gua_twig(90, 264, 0.82) + path(poly([(186, 150), (258, 150), (262, 238), (182, 238)]), fill='#e0c89a', stroke=INK, sw=1.2) + path(poly([(206, 150), (238, 150), (232, 134), (212, 134)]), fill='#d0b480', stroke=INK, sw=1) + line(222, 134, 222, 104, stroke='#b87a50', sw=3) + T(262, 'bolsa de papel', 10.5, 222)
    fl = radial_flower(150, 164, 78, 5, '#fdfcf6', 'oval', center='#e8e4c0', cr=10, sw=1)
    for k in range(60):
        a, q = k * 2.4, 46 * math.sqrt((k + 1) / 60)
        fl += line(150, 164, 150 + q * math.cos(a), 164 + q * math.sin(a), stroke='#e8e4c8', sw=0.7) + circle(150 + q * math.cos(a), 164 + q * math.sin(a), 2.1, fill='#e8d078', stroke='none')
    return pack(
        hoja=(gua_leaf(150, 256, 0, 2.1), 'Hoja', 'Nervios hundidos', 'Hojas de dos en dos con los nervios muy marcados y hundidos.'),
        flor=(fl, 'Flor', 'Blanca, con muchos estambres', 'Flor blanca con un penacho de estambres, de junio a agosto.'),
        tallo=(bark, 'Tronco', 'Se pela en láminas', 'Corteza lisa y cobriza que se pela en láminas finas.'),
        raiz=(bag + T(284, 'contra la mosca de la fruta', 11, 150, True), 'Truco', 'En bolsa', 'Mete cada fruto en una bolsa de papel contra la mosca de la fruta.'),
        fruto=(gua_fruit(94, 164, 1.45) + gua_fruit(210, 164, 1.45, True) + T(268, 'huele fortísimo cuando está madura', 10.5), 'Fruto', 'Amarilla y perfumada', 'Fruto amarillo con pulpa rosa o blanca y semillas muy duras.'),
        evitar=(ev(gua_twig(150, 288, 1.0), 'AMARILLA; nervios hundidos', 'Guayaba', 'Psidium guajava', fei_twig(150, 288, 0.98), 'VERDE; envés de plata', 'Feijoa', 'también se come', 'Guayaba y feijoa', False, True),
                ['Las dos se comen. La feijoa aguanta mucho más frío: en Cataluña es la buena opción.', 'Semillas duras: cuidado con los dientes.']))


SPECS = {'papaia': papaia, 'litxi': litxi, 'guaiaba': guaiaba}
