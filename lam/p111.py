from h6 import *
from p14 import juniper_twig
from p109 import plank
from p63 import poplar_leaf


def pau_leaf(x, y, a=0, s=1, color='#6fa050'):
    return heart_leaf(x, y, a, s, 3.6, color, petiole=44, teeth=0) if False else cordate_leaf(x, y, a, s, 62, color, tip=0.5, notch=0.3, teeth=0, tooth=0, petiole=44, hairs=True)


def pau_flower(x, y, s=1, a=0, col='#b0a0d8'):
    pts = [(-7, 0), (7, 0), (12, -30), (17, -46), (30, -58), (14, -62), (0, -72), (-14, -62), (-30, -58), (-17, -46), (-12, -30)]
    out = path(smooth(tf(pts, x, y, a, s)), fill=col, stroke=INK, sw=0.9)
    for u in (-7, 0, 7):
        out += line(*at((u * 0.5, -8), x, y, a, s), *at((u, -48), x, y, a, s), stroke='#f4e8b0' if u == 0 else dark(col, 0.18), sw=1.4 * s)
    return out + path(smooth(tf([(-9, 3), (9, 3), (8, -9), (-8, -9)], x, y, a, s)), fill='#a88a5a', stroke=INK, sw=0.7)


def pau_twig(x, y, s=1, cat=False):
    out = curve([(x, y), (x + 4 * s, y - 100 * s), (x, y - 160 * s)], '#8a7a64', 5 * s)
    for (h, sds) in ((30, (-1, 1)), (84, (-1, 1))):
        for sd in sds:
            b = at((0, -34), x, y - h * s, sd * 1.15, s)
            out += pau_leaf(b[0], b[1], sd * 1.15, 0.62 * s)
        if cat:
            b = at((0, -34), x, y - h * s, 0, s)
            out += pau_leaf(b[0], b[1], 0.05, 0.5 * s)
    if cat:
        for (dx, L) in ((-26, 110), (-10, 128), (14, 120), (30, 100)):
            out += line(x + dx * s, y - 158 * s, x + dx * s, y - (158 - L) * s, stroke='#7a9a4a', sw=4 * s)
        for k in range(5):
            out += radial_flower(x + (k - 2) * 15 * s, y - (172 + (k % 2) * 12) * s, 10 * s, 5, '#fdfaf4', 'ancho', center='#e8c840', cr=2.4 * s, sw=0.6)
    else:
        for k in range(7):
            sd = (-1) ** k
            out += pau_flower(x + sd * 8 * s, y - (150 + k * 6) * s, 0.42 * s, sd * 0.8 if k < 6 else 0)
    return out


def paulownia():
    return pack(
        hoja=(pau_leaf(150, 212, 0, 1.12) + T(286, 'hasta 40 cm; blanda y PELUDA', 10.5), 'Hoja', 'Enorme, de corazón', 'Hojas enormes en forma de corazón, blandas y peludas, de dos en dos.'),
        flor=(pau_flower(110, 262, 2.3, -0.1) + pau_flower(222, 240, 1.4, 0.2) + T(284, 'LILA, en ramos derechos; abril', 10.5), 'Flor', 'Campana lila', 'Campanas lila perfumadas en ramos derechos, antes que las hojas.'),
        tallo=stem('redondo', '#a89a84', 'opuestas', 'crece 2–3 m al año', True, 'Tallo', 'Muy rápido', 'Crece de 2 a 3 metros al año. Las ramas se parten con el viento.', woody=True, sec='Corte: con hueco'),
        raiz=(plank(40, 110, 220, 110, '#ecdcc0', '#c8b088', 5, 4) + T(250, 'LIGERÍSIMA: pesa como el corcho', 10.5) + T(268, 'se marca con la uña', 10), 'Madera', 'Muy ligera', 'De las maderas más ligeras. Para cajas, colmenas, cometas e instrumentos.'),
        fruto=(''.join(path(smooth([(80 + k * 70, 116), (104 + k * 70, 150), (102 + k * 70, 186), (80 + k * 70, 206), (58 + k * 70, 186), (56 + k * 70, 150)]), fill='#a88a5a', stroke=INK, sw=1.1) + line(80 + k * 70, 118, 80 + k * 70, 204, stroke='#6a5030', sw=1.2) for k in range(3)) + T(240, 'cápsulas en PUNTA, todo el invierno', 10.5), 'Fruto', 'Cápsula en punta', 'Cápsulas como nueces acabadas en punta, con miles de semillas con ala.'),
        evitar=(ev(pau_twig(150, 288, 0.95), 'de DOS en dos; flor LILA', 'Paulonia', 'Paulownia tomentosa', pau_twig(150, 288, 0.95, True), 'de TRES; vainas largas', 'Catalpa', 'Catalpa bignonioides', 'Paulonia y catalpa', False, True),
                ['La catalpa tiene las hojas de tres en tres, flores blancas y vainas como judías largas. Ninguna de las dos se come.', 'No es un «árbol milagro», y en sitios frescos se escapa: corta las cápsulas secas.']))


def needle_whorl(x, y, s=1, bands=2, col='#5f8a6a'):
    out = circle(x, y, 7 * s, fill='#8a6a4a', stroke=INK, sw=1)
    for k in range(3):
        a = 2 * math.pi * k / 3
        out += path(smooth(tf([(-7, -4), (-8, -40), (-5, -80), (0, -104), (5, -80), (8, -40), (7, -4)], x, y, a, s)), fill=col, stroke=INK, sw=1)
        for u in ((-3, 3) if bands == 2 else (0,)):
            p, q = at((u, -10), x, y, a, s), at((u * 0.7, -84), x, y, a, s)
            out += line(p[0], p[1], q[0], q[1], stroke='#f0f4f0', sw=(3 if bands == 2 else 5) * s)
    return out


def cadec():
    bott = path('M70 130 L70 120 L78 112 L78 96 L102 96 L102 112 L110 120 L110 240 L70 240Z', fill='#2a1a12', stroke=INK, sw=1.3) + path(poly([(72, 160), (108, 160), (108, 200), (72, 200)]), fill='#fdfcf4', stroke=INK, sw=0.8) + text(90, 184, 'cada', 12, 'middle') + line(52, 252, 128, 88, stroke=DANG, sw=7)
    bott += path(smooth([(180, 250), (176, 200), (188, 176), (214, 172), (238, 180), (246, 204), (242, 250)]), fill='#f0d0b0', stroke=INK, sw=1.2) + circle(211, 146, 30, fill='#f4d8bc', stroke=INK, sw=1.2) + circle(201, 146, 2.4, fill=INK, stroke='none') + circle(221, 146, 2.4, fill=INK, stroke='none') + curve([(203, 160), (211, 157), (219, 160)], INK, 1.4) + curve([(204, 118), (212, 108), (220, 116)], '#8a5a30', 2) + T(284, 'NUNCA en la piel ni por boca', 11.5, 150, True, DANG)
    return pack(
        hoja=(needle_whorl(150, 176, 0.95, 2) + T(290, 'DOS rayas blancas por hoja', 10.5), 'Hoja', 'Dos rayas blancas', 'Agujas que pinchan, de tres en tres, con dos rayas blancas por encima. El enebro común tiene una.'),
        flor=(''.join(ellipse(90 + k * 40, 160, 8, 14, 0, fill='#d8c060', stroke=INK, sw=0.9) for k in range(4)) + T(220, 'polen en marzo y abril') + T(240, 'hay plantas macho y hembra', 10), 'Flor', 'Conos con polen', 'Conitos amarillos que sueltan polen en primavera. Las «bayas» salen en las plantas hembra.'),
        tallo=(juniper_twig(150, 288, 1.1, cade=True), 'Rama', 'Pincha', 'Arbusto o arbolito de 1 a 8 metros, muy lento, de garrigas y encinares secos.'),
        raiz=(plank(40, 110, 220, 110, '#c87a4a', '#8a4a28', 9, 5) + T(250, 'rojiza, olorosa, casi incorruptible', 10.5) + T(268, 'estacas, cajas, tallas', 10), 'Madera', 'Rojiza y olorosa', 'Madera rojiza de grano fino, muy duradera. Buena para tallas, cajas y estacas.'),
        fruto=(''.join(circle(90 + k * 60, 150, 24, fill='#a8522a', stroke=INK, sw=1.1) + ''.join(line(90 + k * 60, 150, 90 + k * 60 + 10 * math.sin(j * 2.09), 150 - 10 * math.cos(j * 2.09), stroke='#5a2a14', sw=1.4) for j in range(3)) for k in range(3)) + T(208, 'MARRÓN ROJIZO: no se come', 11, 150, True) + T(230, 'la de la ginebra es azul negra', 10.5), 'Fruto', '«Baya» rojiza', 'Bolitas marrón rojizo. No sirven para la ginebra ni para adobos.'),
        evitar=(frame(bott, 'Qué evitar: aceite de cada', None),
                ['El aceite de cada (miera) es un alquitrán TÓXICO. Untado en la piel ha matado a bebés; una cucharada daña riñón e hígado.', 'Si se ha usado en un niño: 112 YA. Adulto: 91 562 04 20. Tampoco en perros ni gatos.']))


def moi_leaf(x, y, a=0, s=1, under=False):
    return leaf(x, y, a, s, 92, 31, 'eliptica', 'aserrado', teeth=12, tooth=3, color='#f0f2ea' if under else '#4f8a42', pairs=9, petiole=12, sw=0.9)


def moi_twig(x, y, s=1, fruit=True):
    out = curve([(x, y), (x + 4 * s, y - 90 * s), (x, y - 170 * s)], '#8a7a64', 4 * s)
    for k, (h, a) in enumerate(((22, -1.1), (44, 1.1), (76, -0.95), (100, 0.95), (134, -0.6), (142, 0.7))):
        out += moi_leaf(x, y - h * s, a, 0.68 * s, k % 2 == 0)
    if fruit:
        for k in range(9):
            a = -1.1 + k * 0.275
            out += line(x, y - 166 * s, x + 32 * s * math.sin(a), y - (166 + 28 * math.cos(a)) * s, stroke='#8a9a5a', sw=1) + circle(x + 32 * s * math.sin(a), y - (168 + 28 * math.cos(a)) * s, 6.4 * s, fill='#d8402a', stroke=INK, sw=0.6)
    return out


def white_poplar(x, y, s=1):
    out = curve([(x, y), (x - 4 * s, y - 90 * s), (x, y - 190 * s)], '#a8a090', 4 * s)
    for k, (h, a) in enumerate(((22, 1.1), (50, -1.1), (84, 0.95), (114, -0.95), (146, 0.7), (172, -0.4))):
        b = at((0, -24), x, y - h * s, a, s)
        out += line(x, y - h * s, b[0], b[1], stroke='#a8a090', sw=1.4 * s) + path(smooth(tf(palmate_outline(34, 5, 0.38, 0, 0), b[0], b[1], a, s), k=0.3), fill='#f0f2ec' if k % 2 else '#5f8f4f', stroke=INK, sw=0.9)
    return out


def moixera():
    fl = ''
    for k in range(30):
        a, q = k * 2.4, 92 * math.sqrt((k + 0.5) / 30)
        fl += radial_flower(150 + q * math.cos(a), 165 + q * math.sin(a) * 0.62, 14, 5, '#fdfcf6', 'ancho', center='#d8d8a0', cr=2.6, stamens=8, stamen_color='#c8b060', sw=0.6)
    fr = ''.join(circle(80 + (k % 4) * 46, 134 + (k // 4) * 48, 19, fill='#d8402a', stroke=INK, sw=1) + ''.join(circle(80 + (k % 4) * 46 + 9 * math.cos(j * 1.3), 134 + (k // 4) * 48 + 9 * math.sin(j * 1.3), 1.2, fill='#f4c8a8', stroke='none') for j in range(5)) for k in range(8)) + T(232, 'como manzanitas, con PUNTITOS') + T(254, 'blandos como las serbas; pepitas, no', 10.5)
    return pack(
        hoja=(moi_leaf(92, 246, -0.05, 1.75) + moi_leaf(212, 246, 0.05, 1.75, True) + T(284, 'por encima: verde', 10.5, 90) + T(284, 'por debajo: FIELTRO blanco', 10, 212), 'Hoja', 'Blanca por debajo', 'Hojas ovaladas y dentadas, verdes por encima y blancas como fieltro por debajo. Con el viento el árbol parece plateado.'),
        flor=(fl + T(272, 'ramilletes blancos; mayo y junio', 10.5), 'Flor', 'Ramillete blanco', 'Ramilletes planos de flores blancas en mayo y junio.'),
        tallo=stem('redondo', '#9a8a7a', 'alternas', 'corteza gris y lisa', False, 'Tallo', 'De 5 a 15 m', 'Árbol de montaña de corteza gris y lisa.', woody=True, sec='Corte: rojizo'),
        raiz=(plank(40, 110, 220, 110, '#e0b898', '#b88868', 10, 3) + T(250, 'dura, tenaz y muy fina', 10.5) + T(268, 'mangos, torno, engranajes', 10), 'Madera', 'Dura y tenaz', 'Madera dura de grano finísimo: mangos, husos, reglas y engranajes de molino.'),
        fruto=(fr, 'Fruto', 'Manzanitas rojas', 'Frutos rojos con puntitos. Muy maduros, en mermelada colada. Las pepitas no se mastican.'),
        evitar=(ev(moi_twig(150, 285, 1.0), 'DENTADA; frutos rojos', 'Mostajo', 'Sorbus aria', white_poplar(150, 290, 1.0), 'con PICOS; sin frutos', 'Álamo blanco', 'Populus alba', 'Mostajo y álamo blanco', False, True),
                ['Los dos tienen el envés blanco. Solo el mostajo da frutos rojos; el álamo suelta pelusa.', 'Las bayas rojas del acebo son tóxicas: mira siempre el fieltro blanco de la hoja.']))


SPECS = {'paulownia': paulownia, 'cadec': cadec, 'moixera': moixera}
