from h6 import *
from p27 import passi_leaf, passi_flower
from p25 import tendril
from p21 import walnut_fruit, ailanthus_leaf


# ------------------------------------------------------------ FEIJOA
def fei_leaf(x, y, a=0, s=1, under=False):
    return leaf(x, y, a, s, 62, 20, 'eliptica', color='#dde4de' if under else '#4f7f5a', pairs=5, petiole=6, sw=0.9)


def fei_flower(x, y, r=40):
    out = ''
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        out += path(smooth(tf(petal_shape(r, r * 0.55, 'ancho'), x, y, a)), fill='#fbeef0', stroke=INK, sw=1)
        p = at((0, -r * 0.5), x, y, a)
        out += ellipse(p[0], p[1], r * 0.17, r * 0.26, a, fill='#d8587a', stroke='none')
    for k in range(26):
        a = -math.pi / 2 + (k - 12.5) * 0.24
        q = r * (0.78 + 0.1 * (k % 2))
        out += line(x, y, x + q * math.cos(a), y + q * math.sin(a), stroke='#d0202a', sw=max(1, r * 0.035)) + circle(x + q * math.cos(a), y + q * math.sin(a), max(1.2, r * 0.045), fill='#f4d040', stroke=INK, sw=0.3)
    return out


def fei_fruit(x, y, s=1, cut=False):
    out = ellipse(x, y, 25 * s, 36 * s, 0, fill='#6fa05a', stroke=INK, sw=1.1)
    if cut:
        out += ellipse(x, y, 21 * s, 32 * s, 0, fill='#f6f0d8', stroke='none')
        for (dx, dy) in ((-6, -11), (6, -11), (-6, 11), (6, 11)):
            out += ellipse(x + dx * s, y + dy * s, 5.4 * s, 9 * s, 0, fill='#dce8c0', stroke='#a8b888', sw=0.7)
        return out
    return out + ''.join(line(x + (k - 1.5) * 5 * s, y - 33 * s, x + (k - 1.5) * 8 * s, y - 46 * s, stroke='#5a7a45', sw=3 * s) for k in range(4)) + ellipse(x - 9 * s, y - 10 * s, 4 * s, 10 * s, 0.2, fill='#a0c48a', stroke='none')


def fei_twig(x, y, s=1, silver=False):
    out = curve([(x, y), (x + 6 * s, y - 100 * s), (x, y - 200 * s)], '#a08a70', 3.6 * s)
    for k in range(6):
        for sd in (-1, 1):
            if silver:
                out += leaf(x + 3 * s, y - (24 + k * 30) * s, sd * 0.9, 0.8 * s, 74, 9, 'lanceolada', color=('#b8c8b8', '#d8e0d8')[(k + (sd > 0)) % 2], vein='media', pairs=0, petiole=4, sw=0.7)
            else:
                out += fei_leaf(x + 3 * s, y - (24 + k * 30) * s, sd * 1.0, 0.78 * s, (k + (sd > 0)) % 3 == 0)
    if silver:
        for (dx, h) in ((-22, 60), (24, 100), (-20, 140)):
            out += ellipse(x + dx * s, y - h * s, 6 * s, 10 * s, 0, fill='#c8a050', stroke=INK, sw=0.7)
    else:
        out += fei_fruit(x - 32 * s, y - 62 * s, 0.56 * s) + fei_fruit(x + 36 * s, y - 104 * s, 0.56 * s)
    return out


def feijoa():
    net = line(20, 262, 280, 262, stroke='#b8a070', sw=2)
    for k in range(27):
        net += line(20 + k * 10, 236, 30 + k * 10 - 10, 262, stroke='#8a9a8a', sw=0.7)
    net += line(20, 236, 280, 236, stroke='#6a7a6a', sw=1.4) + line(20, 249, 280, 249, stroke='#8a9a8a', sw=0.7)
    net += fei_fruit(80, 212, 0.62) + fei_fruit(140, 216, 0.62) + fei_fruit(214, 212, 0.62) + ''.join(line(110 + k * 50, 110, 110 + k * 50, 160, stroke='#8a8a80', sw=1.4, extra="stroke-dasharray='4 4'") for k in range(3)) + T(96, 'cae cuando está madura', 10.5) + T(284, 'pon una malla debajo', 10.5)
    return pack(
        hoja=(fei_leaf(95, 236, -0.05, 2.2) + fei_leaf(212, 236, 0.05, 2.2, True) + T(276, 'por encima: verde', 10.5, 92) + T(276, 'por debajo: PLATA', 10.5, 214), 'Hoja', 'Verde y plateada', 'Hojas de dos en dos, verdes por encima y plateadas por debajo, siempre verdes.'),
        flor=(fei_flower(150, 180, 84) + T(290, 'los pétalos son DULCES', 10.5), 'Flor', 'Pétalos que se comen', 'Pétalos carnosos blanco rosados y un penacho de estambres rojos. Los pétalos se comen.'),
        tallo=stem('redondo', '#a08a70', 'opuestas', 'corteza que se pela', False, 'Tallo', 'Arbusto de 2–4 m', 'Arbusto siempre verde de 2 a 4 metros. Sirve de seto.', woody=True, sec='Corte: leñoso'),
        raiz=(net, 'Cosecha', 'Del suelo', 'Cae al suelo cuando está madura. Pon una malla debajo en octubre y recoge cada dos días.'),
        fruto=(fei_fruit(95, 165, 1.7) + fei_fruit(210, 165, 1.7, True) + T(262, 'se come con cuchara'), 'Fruto', 'Huevo verde perfumado', 'Fruto verde como un huevo pequeño, con pulpa crema y gelatina en el centro. Sabe a piña y fresa.'),
        evitar=(ev(fei_twig(150, 290, 1.0), 'hoja OPUESTA y ancha', 'Feijoa', 'Acca sellowiana', fei_twig(150, 290, 1.0, True), 'plateada por los DOS lados', 'Olivo de Bohemia', 'Elaeagnus: fruto seco', 'Feijoa y olivo de Bohemia', False, True),
                ['Ninguna de las dos es tóxica. La feijoa es verde por encima y su fruto es grande y perfumado.', 'Planta dos variedades distintas: con una sola suele dar poco.']))


# ------------------------------------------------------------ MARACUJÀ
def pas_fruit(x, y, r=40, color='#5a2a5a', cut=False, wrinkled=False):
    if cut:
        out = circle(x, y, r, fill=color, stroke=INK, sw=1.1) + circle(x, y, r * 0.88, fill='#f4e8dc', stroke='none') + circle(x, y, r * 0.72, fill='#f0b030', stroke='none')
        for k in range(17):
            a, q = k * 2.4, r * 0.62 * math.sqrt((k + 0.6) / 17)
            out += ellipse(x + q * math.cos(a), y + q * math.sin(a), r * 0.08, r * 0.055, a, fill='#1e1a1e', stroke='#f8d070', sw=1.4)
        return out
    out = circle(x, y, r, fill=color, stroke=INK, sw=1.1)
    if wrinkled:
        for k in range(8):
            a = k * 0.8
            out += curve([(x + r * 0.7 * math.cos(a), y + r * 0.7 * math.sin(a)), (x + r * 0.35 * math.cos(a + 0.4), y + r * 0.35 * math.sin(a + 0.4)), (x + r * 0.62 * math.cos(a + 0.9), y + r * 0.62 * math.sin(a + 0.9))], light(color, 0.35), 1.4)
    return out + ellipse(x - r * 0.35, y - r * 0.4, r * 0.14, r * 0.22, 0.6, fill=light(color, 0.55), stroke='none')


def pas_vine(x, y, s=1, blue=False):
    out = curve([(x - 20 * s, y), (x + 14 * s, y - 70 * s), (x - 12 * s, y - 140 * s), (x + 10 * s, y - 215 * s)], '#6a8a4a', 3 * s)
    for (dx, h, a) in ((2, 40, -1.0), (8, 86, 1.0), (-10, 140, -0.95)):
        b = at((0, -26), x + dx * s, y - h * s, a, s)
        out += passi_leaf(b[0], b[1], a, 0.72 * s, 5 if blue else 3, not blue, '#4f8a3a', 26)
        out += tendril(x + dx * s, y - h * s, 0.7 * s, 1 if a < 0 else -1)
    out += passi_flower(x + 34 * s, y - 188 * s, 28 * s, '#ffffff', ('#4a7ad0', '#ffffff', '#2a3a8a') if blue else ('#e8e0f0', '#ffffff', '#6a3a8a'))
    if blue:
        out += ellipse(x + 34 * s, y - 34 * s, 13 * s, 17 * s, 0, fill='#f09020', stroke=INK, sw=0.9) + ellipse(x - 36 * s, y - 100 * s, 13 * s, 17 * s, 0, fill='#f09020', stroke=INK, sw=0.9)
    else:
        out += pas_fruit(x + 34 * s, y - 34 * s, 17 * s) + pas_fruit(x - 36 * s, y - 100 * s, 17 * s)
    return out


def maracuja():
    return pack(
        hoja=(passi_leaf(150, 216, 0, 1.9, 3, True, '#4f8a3a', 30) + T(66, 'TRES dedos, con dientes', 10.5), 'Hoja', 'De tres dedos', 'Hojas brillantes de tres lóbulos con el borde dentado. No se toman: sueltan cianuro.'),
        flor=(passi_flower(150, 172, 92, '#ffffff', ('#e8e0f0', '#ffffff', '#6a3a8a')) + T(288, 'corona BLANCA y morada', 10.5), 'Flor', 'Corona de hilos', 'Flor grande blanca con una corona de hilos blancos y morados. Dura un día.'),
        tallo=stem('redondo', '#6a8a4a', 'alternas', 'con ZARCILLOS', True, 'Tallo', 'Trepadora rápida', 'Trepadora que crece de 5 a 10 metros al año. Necesita valla.', twining=True),
        raiz=(root_panel('fibrosa', '#c8a878', base=shoot_base(150, 110, '#6a8a4a', 50), L=100, labels=((150, 150, 210, 256, 'injertada dura más'),)), 'Raíz', 'Delicada', 'Raíz superficial y delicada a los hongos. Injertada sobre pasionaria azul resiste mejor.'),
        fruto=(pas_fruit(72, 150, 34, '#7ab04a') + pas_fruit(150, 150, 34, '#5a2a5a', False, True) + pas_fruit(228, 150, 34, '#5a2a5a', True) + T(208, 'VERDE: NO', 11, 72, True, DANG) + T(208, 'arrugado: SÍ', 11, 150, True, OK) + T(208, 'con cuchara', 10.5, 228) + T(256, 'recoge el que cae solo', 10.5), 'Fruto', 'Solo maduro', 'Morado y arrugado, listo. El verde no se come: suelta cianuro.'),
        evitar=(ev(pas_vine(150, 290, 1.0), 'TRES dedos; fruto morado', 'Maracuyá', 'Passiflora edulis', pas_vine(150, 290, 1.0, True), 'CINCO dedos; fruto NARANJA', 'Pasionaria azul', 'P. caerulea: no se come', 'Maracuyá y pasionaria azul', False),
                ['La pasionaria azul de las vallas da frutos naranjas sosos, y verdes son tóxicos. No los comas.', 'Niño que ha comido frutos verdes u hojas: 91 562 04 20 ya. Respira mal o convulsiona: 112.']))


# ------------------------------------------------------------ PACANER
def pec_leaf(x, y, a=0, s=1):
    out = line(x, y, *at((0, -150), x, y, a, s), stroke='#8a9a5a', sw=2.4 * s)
    for k in range(6):
        for sd in (-1, 1):
            b = at((0, -20 - k * 23), x, y, a, s)
            out += leaf(b[0], b[1], a + sd * 1.1, s, 58, 10, 'lanceolada', 'aserrado', teeth=10, tooth=1.6, color='#5f9545', vein='media', pairs=0, petiole=2, sw=0.8)
    t = at((0, -150), x, y, a, s)
    return out + leaf(t[0], t[1], a, s, 58, 10, 'lanceolada', 'aserrado', teeth=10, tooth=1.6, color='#5f9545', vein='media', pairs=0, petiole=2, sw=0.8)


def pecan(x, y, s=1, a=0):
    out = path(smooth(tf([(0, -46), (12, -32), (18, 0), (14, 28), (0, 44), (-14, 28), (-18, 0), (-12, -32)], x, y, a, s)), fill='#b87a42', stroke=INK, sw=1.1)
    for u in (-7, 0, 6):
        p, q = at((u, -26), x, y, a, s), at((u * 0.7, -40), x, y, a, s)
        out += line(p[0], p[1], q[0], q[1], stroke='#3a2414', sw=2.4 * s)
    return out + ellipse(*at((-6, 6), x, y, a, s), 3 * s, 13 * s, a, fill='#d8a468', stroke='none')


def pecan_half(x, y, s=1):
    out = path(smooth([(x, y - 40 * s), (x + 13 * s, y - 28 * s), (x + 16 * s, y), (x + 11 * s, y + 28 * s), (x, y + 38 * s), (x - 11 * s, y + 28 * s), (x - 16 * s, y), (x - 13 * s, y - 28 * s)]), fill='#c88a50', stroke=INK, sw=1)
    for u in (-6, 6):
        out += curve([(x + u * s, y - 28 * s), (x + u * 1.3 * s, y), (x + u * s, y + 26 * s)], '#8a5428', 2.4 * s)
    return out


def pec_twig(x, y, s=1):
    out = curve([(x, y), (x + 4 * s, y - 110 * s), (x, y - 200 * s)], '#8a7a64', 5 * s)
    for (h, a) in ((40, -1.1), (70, 1.1), (130, -0.8), (150, 0.8)):
        out += pec_leaf(x + 2 * s, y - h * s, a, 0.62 * s)
    for (dx, dy, a) in ((-12, 188, -0.4), (12, 188, 0.4), (0, 200, 0)):
        out += pecan(x + dx * s, y - dy * s, 0.42 * s, a)
    return out


def ail_twig(x, y, s=1):
    out = line(x, y, x, y - 150 * s, stroke='#8a7a64', sw=5 * s)
    for (h, a) in ((20, -0.8), (40, 0.8), (90, -0.25), (100, 0.35)):
        out += ailanthus_leaf(x, y - h * s, a, 0.52 * s)
    return out


def pacaner():
    fl = line(60, 80, 240, 80, stroke='#8a7a64', sw=6)
    for g in (90, 170):
        for d in (-14, 0, 14):
            fl += catkin(g + d, 84, 2.0, 62, 5, '#b8b868')
    fl += T(246, 'amentos de TRES en tres', 10.5)
    return pack(
        hoja=(pec_leaf(150, 284, 0, 1.18) + T(66, '9–17 folíolos en HOZ', 10.5, 228), 'Hoja', 'Folíolos en hoz', 'Hojas de 9 a 17 folíolos dentados y curvados como una hoz.'),
        flor=(fl, 'Flor', 'Amentos colgantes', 'Las flores masculinas cuelgan de tres en tres. Necesita otra variedad cerca para polinizarse.'),
        tallo=stem('redondo', '#8a7a64', 'alternas', 'pasa de 20 METROS', False, 'Tronco', 'Árbol enorme', 'Árbol de 20 a 35 metros: no es para un jardín pequeño. Buena madera, la del «hickory».', woody=True, sec='Corte: madera dura'),
        raiz=(root_panel('pivotante', '#a08060', W=14, L=172, base=shoot_base(150, 110, woody=True, h=60), labels=((150, 200, 206, 256, 'hondísima: no la dobles'),)), 'Raíz', 'Larguísima', 'Raíz central larguísima. Haz un hoyo hondo y no la dobles al plantar.'),
        fruto=(pecan(80, 160, 1.4) + pecan_half(150, 160, 1.4) + path(smooth([(222, 222), (196, 170), (206, 112), (222, 104), (238, 112), (248, 170)]), fill='#6a8a45', stroke=INK, sw=1.1) + line(222, 106, 222, 220, stroke='#3f5a28', sw=1.4) + pecan(222, 160, 0.7) + T(254, 'ALÉRGENO: puede ser grave', 11, 150, True, DANG) + T(274, 'rancia o con moho: a la basura', 10.5), 'Fruto', 'Nuez alargada', 'Nuez alargada y lisa en una cáscara verde que se abre en cuatro. Alérgeno, como la nuez.'),
        evitar=(ev(pec_twig(150, 290, 0.88), 'folíolos DENTADOS en hoz', 'Pacano', 'Carya illinoinensis', ail_twig(150, 290, 1.0), 'huele MAL; semillas con ala', 'Ailanto', 'Ailanthus: invasor', 'Pacano y ailanto', False),
                ['El ailanto no da nueces, huele mal al romper la hoja y su savia irrita la piel.', 'ALERGIA a la nuez: tampoco pecanas. Ahogo, voz ronca o mareo: 112 y adrenalina.']))


SPECS = {'feijoa': feijoa, 'maracuja': maracuja, 'pacaner': pacaner}
