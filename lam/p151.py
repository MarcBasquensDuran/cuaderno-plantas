from h6 import *
from p85 import saf_flower
from p150 import yarn, dyepot, cup, nope


def gt_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 92, 20, 'eliptica', 'entero', color='#5f9a45', pairs=5, petiole=3, sw=0.8)


def gt_twig(x, y, s=1, H=170, a=0):
    tx, ty = at((0, -H), x, y, a, s)
    out = line(x, y, tx, ty, stroke='#6a9a45', sw=3 * s)
    for k in range(7):
        px, py = at((0, -14 - k * 13), x, y, a, s)
        out += gt_leaf(px, py, a + (-1) ** k * 0.75, 0.34 * s)
    for k in range(9):
        px, py = at(((-1) ** k * 7, -H * 0.62 - k * 7.4), x, y, a, s)
        out += pea_flower(px, py, (0.62 - 0.03 * k) * s, '#f0c820', a + (-1) ** k * 0.7)
    return out


def gt_plant(x, y, s=1):
    return ''.join(gt_twig(x + a * 18 * s, y, s * q, 168, a) for (a, q) in ((-0.75, 0.86), (-0.38, 0.98), (0.38, 0.98), (0.75, 0.86), (0, 1.08)))


def gt_pod(x, y, s=1, a=0):
    return path(smooth(tf([(0, 0), (-8, 14), (-8, 60), (0, 78), (8, 60), (8, 14)], x, y, a, s)), fill='#5a4030', stroke=INK, sw=1) + ''.join(ellipse(*at((0, 20 + k * 12), x, y, a, s), 4.4 * s, 4 * s, a, fill='#8a6a4a', stroke='none') for k in range(4))


def ginesta_tints():
    return pack(
        hoja=(gt_leaf(150, 262, 0, 1.9), 'Hoja', 'Sencilla y estrecha', 'Hojas sencillas, estrechas y alternas.'),
        flor=(line(150, 292, 150, 180, stroke='#6a9a45', sw=5) + pea_flower(150, 178, 3.5, '#f0c820', 0), 'Flor', 'Mariposa amarilla', 'Flores amarillas de mariposa, en racimo.'),
        tallo=(gt_plant(150, 290, 1.02), 'Planta', 'Baja y sin espinas', 'Mata baja, de tallos verdes con rayas y sin espinas.'),
        raiz=(dyepot(100, 200, 0.82, '#e0c020') + yarn(226, 180, 1.1, '#d8c42a') + T(262, 'GUANTES y ventana abierta', 12, 150, True, DANG) + T(282, 'olla solo para teñir', 10.5), 'Cómo se tiñe', 'Con cuidado', 'Tiñe de amarillo. Guantes, ventana abierta y olla solo para teñir.'),
        fruto=(''.join(gt_pod(76 + k * 50, 92 + (k % 2) * 16, 1.6, 0.08 * (k - 1.5)) for k in range(4)) + T(264, 'semillas: lo MÁS TÓXICO', 12, 150, True, DANG), 'Fruto', 'Vaina plana', 'Vainas planas y marrones. Las semillas son lo más tóxico.'),
        evitar=(ev(dyepot(150, 200, 0.95, '#e0c020'), 'solo para TEÑIR', 'Para teñir', 'con guantes', cup(146, 184, 1.2, '#d8c040') + nope(), 'en INFUSIÓN', 'Tomarla', 'TÓXICA', 'Qué evitar: tomar esta retama'),
                ['Lleva alcaloides como la citisina. No la tomes, aunque lo diga un libro antiguo.', 'La ha comido o bebido: 91 562 04 20 ya. Convulsiones o respira mal: 112.']))


def in_leaf(x, y, a=0, s=1, n=5, col='#5f9a5a'):
    out = line(x, y, *at((0, -130), x, y, a, s), stroke='#7a9a5a', sw=2 * s)
    for k in range(n):
        for sd in (-1, 1):
            px, py = at((0, -26 - k * 100 / n), x, y, a, s)
            out += leaf(px, py, a + sd * 1.15, s, 32, 12, 'obovada', 'entero', color=col, pairs=3, petiole=2, sw=0.7)
    px, py = at((0, -126), x, y, a, s)
    return out + leaf(px, py, a, s, 32, 12, 'obovada', 'entero', color=col, pairs=3, petiole=2, sw=0.7)


def in_plant(x, y, s=1):
    out = line(x, y, x, y - 190 * s, stroke='#8a7a5a', sw=4 * s)
    for (h, a) in ((40, -1.15), (62, 1.15), (92, -1.0), (112, 1.0), (142, -0.8), (160, 0.8), (188, 0)):
        out += in_leaf(x, y - h * s, a, 0.6 * s)
    for (h, sd) in ((78, -1), (98, 1), (128, -1), (148, 1)):
        for k in range(6):
            out += pea_flower(x + sd * (8 + k * 4) * s, y - (h + 6 + k * 7) * s, 0.42 * s, '#e88aa0', sd * 0.6)
    return out


def vat(x, y, s=1, col='#c8c840'):
    return path(poly([(x - 60 * s, y - 70 * s), (x + 60 * s, y - 70 * s), (x + 50 * s, y + 50 * s), (x - 50 * s, y + 50 * s)]), fill='#e8eef0', stroke=INK, sw=1.3) + path(poly([(x - 57 * s, y - 40 * s), (x + 57 * s, y - 40 * s), (x + 50 * s, y + 49 * s), (x - 50 * s, y + 49 * s)]), fill=col, stroke='none') + ellipse(x, y - 40 * s, 57 * s, 11 * s, 0, fill='#3a4a8a', stroke=INK, sw=0.9) + ''.join(circle(x + 30 * math.sin(k * 2.4) * s, y - (40 + 3 * math.cos(k)) * s, (4 + k % 3) * s, fill='#8a6a9a', stroke='#3a4a8a', sw=0.7) for k in range(8))


def goggles(x, y, s=1):
    return path(smooth([(x - 74 * s, y - 24 * s), (x - 20 * s, y - 32 * s), (x + 20 * s, y - 32 * s), (x + 74 * s, y - 24 * s), (x + 72 * s, y + 24 * s), (x + 24 * s, y + 30 * s), (x, y + 10 * s), (x - 24 * s, y + 30 * s), (x - 72 * s, y + 24 * s)]), fill='#cfe4ee', stroke=INK, sw=3) + line(x - 72 * s, y, x - 104 * s, y - 10 * s, stroke='#4a4a50', sw=9 * s) + line(x + 72 * s, y, x + 104 * s, y - 10 * s, stroke='#4a4a50', sw=9 * s) + line(x - 50 * s, y - 8 * s, x - 30 * s, y - 18 * s, stroke='#ffffff', sw=4 * s)


def indi():
    cl = lambda x, col, t: path(poly([(x - 30, 96), (x + 30, 96), (x + 34, 200), (x - 34, 200)]), fill=col, stroke=INK, sw=1.2) + T(224, t, 11, x, True)
    return pack(
        hoja=(in_leaf(150, 286, 0, 1.55), 'Hoja', 'En pluma', 'Hojas en pluma, de 9 a 13 hojitas ovaladas.'),
        flor=(line(150, 292, 150, 90, stroke='#8a9a5a', sw=4) + ''.join(pea_flower(150 + (-1) ** k * 18, 266 - k * 21, 1.35 - k * 0.07, '#e88aa0', (-1) ** k * 0.6) for k in range(9)), 'Flor', 'Racimo rosado', 'Racimos cortos de flores rosadas.'),
        tallo=(in_plant(150, 290, 0.86), 'Planta', 'Necesita calor', 'Mata de un metro que pide mucho calor.'),
        raiz=(vat(150, 160, 1.15) + T(246, '1 de índigo, 2 de cal, 3 de fructosa', 11.5, 150, True) + T(266, 'agua AMARILLA VERDOSA: lista', 10.5) + T(284, 'agua azul: aún no', 10.5), 'La tina', 'Fácil: «1-2-3»', 'La tina lleva índigo, cal apagada y fructosa. Está lista cuando el agua es amarilla verdosa.'),
        fruto=(cl(66, '#b8c850', 'al salir') + cl(150, '#4a8a90', '2 minutos') + cl(236, '#1e2e80', '10 minutos') + T(262, 'el AIRE la vuelve azul', 12, 150, True) + T(282, 'repite de 3 a 6 veces', 10.5), 'Color', 'Verde que se hace azul', 'La tela sale verde y se vuelve azul al aire.'),
        evitar=(ev(goggles(150, 130, 0.95) + T(196, 'y guantes', 14, 150, True) + T(222, 'cal al agua', 13), 'GAFAS siempre', 'Con gafas', 'cal poco a poco', path(smooth([(58, 160), (104, 120), (150, 108), (196, 120), (242, 160), (196, 196), (150, 206), (104, 196)]), fill='#ffffff', stroke=INK, sw=2) + circle(150, 158, 34, fill='#8a5a3a', stroke=INK, sw=1.2) + circle(150, 158, 15, fill='#1a1412', stroke='none') + ''.join(curve([(70 + k * 24, 150 + (k % 3) * 9), (88 + k * 22, 144 + (k % 2) * 12)], '#d83030', 2.4) for k in (0, 1, 5, 6)) + ''.join(circle(96 + k * 22, 80 + (k % 2) * 14, 5, fill='#f0f0e8', stroke='#8a8a80', sw=1) for k in range(6)), 'SIN gafas', 'Cal en el ojo', 'QUEMA', 'Qué evitar: la cal sin gafas'),
                ['Salpicadura: agua corriente 15 minutos, sin frotar, y a urgencias.', 'Dudas: 91 562 04 20. Urgencias: 112.']))


def ca_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 110, 36, 'lanceolada', 'espinoso', teeth=8, tooth=6, color='#5f8f4a', pairs=5, petiole=2, sw=0.9, waxy=True)


def ca_head(x, y, s=1, col='#f08020'):
    out = ''
    for k in range(26):
        a = -1.05 + 2.1 * ((k * 11) % 26) / 25
        L = 52 * (0.84 + 0.05 * (k % 4))
        px, py = at((0, -L), x, y - 12 * s, a, s)
        out += line(x, y - 12 * s, px, py, stroke=(col, '#e85a1a', '#f0a030')[k % 3], sw=3 * s)
        for d in (-0.5, 0, 0.5):
            out += line(px, py, *at((0, -9), px, py, a + d, s), stroke=(col, '#e85a1a', '#f0a030')[k % 3], sw=1.6 * s)
    out += path(smooth(tf([(-14, -18), (-27, 4), (-20, 28), (0, 36), (20, 28), (27, 4), (14, -18)], x, y, 0, s)), fill='#7aa050', stroke=INK, sw=1)
    for (dx, dy, a) in ((-24, 8, -1.2), (24, 8, 1.2), (-19, 26, -1.9), (19, 26, 1.9), (0, 32, 3.14), (-12, -2, -0.5), (12, -2, 0.5)):
        out += path(smooth(tf([(-6, 0), (-4, -16), (0, -26), (4, -16), (6, 0)], x + dx * s, y + dy * s, a, s)), fill='#5f8f4a', stroke=INK, sw=0.8)
    return out


def ca_plant(x, y, s=1):
    out = line(x, y, x, y - 150 * s, stroke='#a8a878', sw=4 * s)
    for (dx, h, b) in ((-58, 150, 92), (58, 158, 104)):
        out += line(x, y - b * s, x + dx * s, y - h * s, stroke='#a8a878', sw=3 * s)
    for (h, a) in ((22, -1.15), (38, 1.15), (62, -1.0), (80, 1.0), (110, -0.7), (126, 0.7)):
        out += ca_leaf(x, y - h * s, a, 0.5 * s)
    return out + ca_head(x - 58 * s, y - 160 * s, 0.6 * s) + ca_head(x + 58 * s, y - 168 * s, 0.6 * s, '#e85a1a') + ca_head(x, y - 178 * s, 0.76 * s)


def ca_petal(x, y, s=1, a=0, col='#e8601a'):
    out = line(x, y, *at((0, -56), x, y, a, s), stroke=col, sw=3.6 * s)
    px, py = at((0, -56), x, y, a, s)
    return out + ''.join(line(px, py, *at((0, -24), px, py, a + d, s), stroke=col, sw=2.8 * s) for d in (-0.7, -0.35, 0, 0.35, 0.7))


def saf_thread(x, y, s=1, a=0):
    return path(smooth(tf([(-1.6, 0), (-2.4, -46), (-8, -92), (0, -86), (8, -92), (2.4, -46), (1.6, 0)], x, y, a, s)), fill='#b8141a', stroke='#6a0a10', sw=0.8) + line(*at((0, 0), x, y, a, s), *at((0, 16), x, y, a, s), stroke='#f0c040', sw=2.4 * s)


def cartam():
    return pack(
        hoja=(ca_leaf(150, 272, 0, 1.75), 'Hoja', 'Dura y con pinchos', 'Hojas duras, brillantes y con pinchos.'),
        flor=(line(150, 292, 150, 226, stroke='#a8a878', sw=6) + ca_head(150, 200, 1.6), 'Flor', 'Naranja que se hace roja', 'Cabezuelas naranjas que se vuelven rojas al madurar.'),
        tallo=(ca_plant(150, 290, 1.0), 'Planta', 'Cardo de medio metro a uno', 'Cardo de medio metro a un metro, de sitios secos.'),
        raiz=(dyepot(150, 186, 1.0, '#c82a50', False) + T(92, 'en FRÍO', 13, 150, True) + T(256, '1.º, lavar el amarillo', 11, 150, True) + T(274, '2.º, carbonato; 3.º, limón', 11, 150, True), 'Cómo se tiñe', 'Siempre en frío', 'Se lava el amarillo, se saca el rojo con carbonato y se fija con limón. Todo en frío.'),
        fruto=(yarn(92, 156, 1.15, '#ecc030') + yarn(212, 156, 1.15, '#e86a90') + T(236, '1.º amarillo', 11, 92, True) + T(236, '2.º ROSA', 11, 212, True) + T(266, 'el rosa se va con el sol', 10.5), 'Color', 'Amarillo y rosa', 'Da dos colores: primero amarillo, después rosa.'),
        evitar=(ev(''.join(saf_thread(98 + k * 52, 206 + (k % 2) * 14, 1.1, (k - 1) * 0.12) for k in range(3)), 'HEBRA con boca de trompeta', 'Azafrán', 'Crocus sativus', ''.join(ca_petal(92 + k * 40, 210 + (k % 2) * 14, 1.2, (k - 1.5) * 0.1) for k in range(4)), 'TUBITO con 5 puntas', 'Cártamo', 'embarazo y Sintrom: NO', 'Qué evitar: cártamo por azafrán'),
                ['Se vende como «azafrán» barato. No es azafrán.', 'Embarazada que lo ha tomado, o sangrado: médico. Dudas: 91 562 04 20. Urgencias: 112.']))


SPECS = {'ginesta-tints': ginesta_tints, 'indi': indi, 'cartam': cartam}
