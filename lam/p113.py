from h6 import *
from p65 import lentisk_leaf, lentisk_berries


def mol_leaf(x, y, a=0, s=1, n=12, color='#7aa85a'):
    out = line(x, y, *at((0, -170), x, y, a, s), stroke='#8a9a5a', sw=2 * s)
    for k in range(n):
        for sd in (-1, 1):
            b = at((0, -14 - k * 150 / n), x, y, a, s)
            out += leaf(b[0], b[1], a + sd * 1.1, s, 40, 4.4, 'lineal', color=color, vein='media', pairs=0, petiole=0, sw=0.6)
    return out


def pink_berries(x, y, s=1, col='#e87a8a', n=22):
    out = line(x, y, x, y + 76 * s, stroke='#a88a6a', sw=1.6 * s)
    for k in range(n):
        t = k / n
        w = 20 * (1 - 0.6 * t)
        dx = w * math.sin(k * 2.4)
        out += line(x, y + (4 + t * 70) * s, x + dx * s, y + (10 + t * 70) * s, stroke='#a88a6a', sw=0.7) + circle(x + dx * s, y + (12 + t * 70) * s, 5 * s, fill=(col, light(col, 0.25), dark(col, 0.12))[k % 3], stroke=INK, sw=0.5) + circle(x + (dx - 1.6) * s, y + (10.4 + t * 70) * s, 1.1 * s, fill='#ffffff', stroke='none')
    return out


def mol_tree(x, y, s=1):
    out = path(poly([(x - 10 * s, y), (x + 10 * s, y), (x + 6 * s, y - 90 * s), (x - 6 * s, y - 90 * s)]), fill='#8a7058', stroke=INK, sw=1)
    for k in range(13):
        a = -1.25 + k * 0.208
        top = (x + 62 * s * math.sin(a), y - (110 + 74 * math.cos(a)) * s)
        out += curve([(x, y - 88 * s), top, (top[0] + 14 * s * math.sin(a), top[1] + 40 * s), (top[0] + 16 * s * math.sin(a), top[1] + 92 * s)], '#7aa85a', 5 * s) + curve([(top[0] + 4, top[1] + 10), (top[0] + 14 * s * math.sin(a) + 5, top[1] + 46 * s), (top[0] + 16 * s * math.sin(a) + 5, top[1] + 84 * s)], '#a0c880', 2 * s)
    for (dx, dy) in ((-50, 118), (-18, 140), (22, 134), (52, 116)):
        out += pink_berries(x + dx * s, y - dy * s, 0.42 * s, '#e87a8a', 14)
    return out


def lent_twig(x, y, s=1):
    out = curve([(x, y), (x + 4 * s, y - 100 * s), (x, y - 190 * s)], '#8a6a4a', 4 * s)
    for (h, a) in ((24, -1.1), (52, 1.1), (88, -1.0), (116, 1.0), (152, -0.7), (166, 0.7)):
        out += lentisk_leaf(x, y - h * s, a, 0.72 * s)
    return out + lentisk_berries(x + 4 * s, y - 70 * s, 0.8 * s)


def pebre_bord():
    return pack(
        hoja=(mol_leaf(150, 280, 0, 1.2) + T(66, 'huele a PIMIENTA', 10.5, 226), 'Hoja', 'Plumas colgantes', 'Hojas largas con 15 a 40 folíolos muy estrechos. Al frotarlas huelen a pimienta.'),
        flor=(line(150, 70, 150, 270, stroke='#a88a6a', sw=2.4) + ''.join(radial_flower(150 + (24 * (1 - k / 40)) * math.sin(k * 2.4) * 1.6, 84 + k * 5.8, 8, 5, '#f8f4d8', 'oval', center='#d8d080', cr=1.8, sw=0.5) for k in range(30)), 'Flor', 'Racimo claro', 'Racimos colgantes de florecitas amarillentas. Solo los árboles hembra dan bolitas.'),
        tallo=(mol_tree(150, 290, 1.05), 'Árbol', 'Como un sauce llorón', 'Árbol de ramas colgantes, de 5 a 12 metros, muy usado en paseos marítimos.'),
        raiz=(root_panel('lenosa', base=shoot_base(150, 110, woody=True, h=60), labels=((150, 165, 206, 258, 'rompe aceras y tubos'),)), 'Raíz', 'Rompe aceras', 'Raíces fuertes que rompen aceras y tuberías.'),
        fruto=(pink_berries(110, 80, 2.0) + T(150, 'cómpralas,', 10.5, 224) + T(166, 'no de la calle', 10.5, 224) + T(280, 'ALERGIA: familia del ANACARDO', 11, 150, True, DANG), 'Fruto', 'Bolitas rosas', 'Bolitas rosadas de piel fina. Unas pocas por plato. No, con alergia al anacardo o al pistacho.'),
        evitar=(ev(mol_tree(150, 290, 0.92), 'ramas que CUELGAN; rosas', 'Falso pimentero', 'comprado, unos granos', lent_twig(150, 288, 1.0), 'hoja corta y dura; rojo-negro', 'Lentisco', 'Pistacia: no es especia', 'Falso pimentero y lentisco', False, True),
                ['No es pimienta. Ahogo, voz ronca o mareo tras comerla: 112 y adrenalina.', 'No recojas de árboles de calle: se fumigan. Niño que come un puñado: 91 562 04 20.']))


def car_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 130, 16, 'lanceolada', color='#4f9048', vein='paralela', pairs=4, petiole=4, sw=0.9)


def car_pod(x, y, s=1, a=0, col='#a8c470', open_=False):
    out = path(smooth(tf([(0, -44), (13, -26), (17, 4), (11, 32), (0, 42), (-11, 32), (-17, 4), (-13, -26)], x, y, a, s)), fill=col, stroke=INK, sw=1.1)
    for u in (-9, 0, 9):
        out += curve(tf([(u * 0.4, -40), (u, 0), (u * 0.4, 38)], x, y, a, s), dark(col, 0.25), 1.2 * s)
    out += line(*at((0, 42), x, y, a, s), *at((0, 54), x, y, a, s), stroke='#8a9a5a', sw=3 * s)
    if open_:
        out += path(smooth(tf([(0, -34), (9, -20), (11, 4), (7, 26), (0, 33), (-7, 26), (-11, 4), (-9, -20)], x, y, a, s)), fill='#f4f0dc', stroke=INK, sw=0.8)
        for k in range(8):
            p = at((-3.6 + (k % 2) * 7, -22 + (k // 2) * 14), x, y, a, s)
            out += path(poly(tf([(-4, -5), (4, -4), (5, 4), (-3, 6)], p[0], p[1], k, s)), fill='#3a2a22', stroke=INK, sw=0.5)
    return out


def car_plant(x, y, s=1):
    out = ''
    for (dx, a, h) in ((-26, -0.16, 160), (0, 0, 185), (26, 0.16, 160)):
        top = at((0, -h), x + dx * 0.4 * s, y, a, s)
        out += line(x + dx * 0.4 * s, y, top[0], top[1], stroke='#7aa05a', sw=4 * s)
        for k in range(5):
            p = at((0, -46 - k * (h - 40) / 5), x + dx * 0.4 * s, y, a, s)
            out += car_leaf(p[0], p[1], a + (-1) ** k * 0.95, 0.56 * s)
    out += curve([(x + 8 * s, y), (x + 40 * s, y - 4 * s), (x + 76 * s, y - 14 * s)], '#a8b870', 2 * s) + ''.join(car_pod(x + (36 + k * 18) * s, y - (14 + k * 4) * s, 0.24 * s) for k in range(3))
    return out


def cardamom():
    return pack(
        hoja=(car_leaf(150, 280, 0, 1.55) + T(66, 'huele a limón y canela', 10.5, 222), 'Hoja', 'Larga y perfumada', 'Hojas largas en forma de lanza que huelen a limón y canela. Perfuman el arroz.'),
        flor=(path(smooth([(150, 250), (112, 200), (108, 140), (150, 104), (192, 140), (188, 200)]), fill='#fdfdfa', stroke=INK, sw=1.1) + ''.join(curve([(150, 236), (150 + u * 0.6, 180), (150 + u, 124)], '#a83a7a', 1.8) for u in (-24, -12, 0, 12, 24)) + T(276, 'blanca con rayas GRANATES', 10.5), 'Flor', 'Blanca y rayada', 'Flores blancas con rayas granates, a ras de suelo. En casa casi nunca florece.'),
        tallo=(car_plant(140, 285, 1.05), 'Planta', 'Como un jengibre', 'Mata de cañas de 1 a 2 metros. En casa, por la hoja.'),
        raiz=(root_panel('rizoma', '#c8a878', base=car_leaf(150, 134, -0.3, 0.6) + car_leaf(150, 134, 0.25, 0.6), labels=((150, 142, 206, 256, 'se divide en abril'),)), 'Raíz', 'Rizoma', 'Rizoma que se divide en primavera para sacar plantas nuevas.'),
        fruto=(car_pod(95, 165, 1.4) + car_pod(205, 165, 1.4, 0, '#a8c470', True) + T(262, 'machaca las semillas al momento', 10.5), 'Fruto', 'Vaina verde', 'Vainas verdes de tres caras con semillas oscuras. Ábrelas justo antes de usarlas.'),
        evitar=(ev(car_pod(110, 160, 1.2) + car_pod(190, 160, 1.2), 'pequeña, VERDE y lisa', 'Cardamomo verde', 'Elettaria cardamomum', car_pod(110, 160, 1.7, 0.1, '#6a4a34') + car_pod(205, 170, 1.5, -0.1, '#5a3a28'), 'grande, PARDA, ahumada', 'Cardamomo negro', 'Amomum: otro sabor', 'Los dos cardamomos', False, True),
                ['El negro sabe a humo: va en guisos, no en postres. Las vainas blancas son verdes blanqueadas.', 'Con piedras en la vesícula, úsalo en la comida, no como remedio.']))


def van_vine(x, y, s=1, flower=True):
    out = curve([(x - 26 * s, y), (x + 14 * s, y - 70 * s), (x - 14 * s, y - 140 * s), (x + 12 * s, y - 210 * s)], '#6aa04a', 9 * s)
    for (dx, h, a) in ((-6, 34, -1.0), (10, 72, 1.0), (-4, 108, -1.0), (-10, 148, 1.0), (4, 184, -0.9)):
        out += leaf(x + dx * s, y - h * s, a, 0.62 * s, 96, 21, 'eliptica', color='#4f9048', vein='paralela', pairs=3, petiole=2, sw=0.9, waxy=True) + curve([(x + dx * s, y - h * s), (x + (dx - 14 * (1 if a > 0 else -1)) * s, y - (h - 10) * s), (x + (dx - 20 * (1 if a > 0 else -1)) * s, y - (h - 24) * s)], '#c8c8a0', 2 * s)
    if flower:
        out += ''.join(line(x + (34 + k * 9) * s, y - 60 * s, x + (32 + k * 11) * s, y - 4 * s, stroke='#8aa850', sw=5 * s) for k in range(3)) + line(x + 12 * s, y - 72 * s, x + 54 * s, y - 60 * s, stroke='#8aa850', sw=3 * s)
    return out


def vainilla():
    fl = ''
    for k in range(5):
        fl += path(smooth(tf([(0, 0), (-13, -36), (-10, -80), (0, -96), (10, -80), (13, -36)], 150, 176, -1.9 + k * 0.95)), fill='#dce4a0', stroke=INK, sw=1)
    fl += path(smooth([(134, 172), (122, 210), (134, 250), (150, 240), (166, 250), (178, 210), (166, 172)]), fill='#f0e8b0', stroke=INK, sw=1.1) + ellipse(150, 222, 9, 18, 0, fill='#e8b830', stroke=INK, sw=0.8) + T(284, 'dura UNA mañana', 10.5)
    pods = ''.join(path(smooth([(60 + k * 26, 96), (68 + k * 26, 100), (70 + k * 26, 180), (64 + k * 26, 232), (57 + k * 26, 228), (56 + k * 26, 150)]), fill='#7aa84a', stroke=INK, sw=1) for k in range(2)) + ''.join(path(smooth([(170 + k * 30, 96), (177 + k * 30, 100), (179 + k * 30, 180), (172 + k * 30, 234), (166 + k * 30, 228), (166 + k * 30, 150)]), fill='#2a1a14', stroke=INK, sw=1) for k in range(3)) + T(256, 'verde: NO huele', 10.5, 78) + T(256, 'curada: NEGRA', 10.5, 206, True)
    return pack(
        hoja=(leaf(150, 270, 0, 1.75, 104, 25, 'eliptica', color='#4f9048', vein='paralela', pairs=4, petiole=4, waxy=True) + T(66, 'gruesa, carnosa, BRILLANTE', 10.5), 'Hoja', 'Gruesa y brillante', 'Hojas planas, gruesas y brillantes, de una en una.'),
        flor=(fl, 'Flor', 'De orquídea', 'Flor verde amarillenta que dura una mañana. Se poliniza a mano con un palillo.'),
        tallo=(van_vine(150, 288, 1.05, False), 'Planta', 'Orquídea trepadora', 'Trepa con raíces que salen de cada nudo. La savia irrita la piel: guantes.'),
        raiz=(line(150, 290, 150, 70, stroke='#8a7050', sw=26) + curve([(150, 290), (166, 220), (140, 150), (160, 80)], '#6aa04a', 11) + ''.join(curve([(152, 250 - k * 44), (190, 244 - k * 44), (206, 262 - k * 44)], '#c8c8a0', 4) for k in range(4)) + T(284, 'raíces en el aire: pulveriza', 10, 226), 'Raíz', 'En el aire', 'Raíces que se agarran al tutor y beben la humedad del aire.'),
        fruto=(pods, 'Fruto', 'Vaina curada', 'La vaina verde no huele. Curada durante meses se vuelve negra y perfumada.'),
        evitar=(ev(path(smooth([(118, 80), (128, 84), (131, 170), (122, 250), (113, 244), (112, 150)]), fill='#2a1a14', stroke=INK, sw=1) + path(smooth([(168, 80), (178, 84), (181, 170), (172, 250), (163, 244), (162, 150)]), fill='#2a1a14', stroke=INK, sw=1), 'VAINA larga y flexible', 'Vainilla', 'Vanilla planifolia', ''.join(ellipse(90 + (k % 3) * 60, 130 + (k // 3) * 66, 15, 27, 0.2, fill='#1e1614', stroke=INK, sw=1) + curve([(84 + (k % 3) * 60, 114 + (k // 3) * 66), (90 + (k % 3) * 60, 130 + (k // 3) * 66), (86 + (k % 3) * 60, 146 + (k // 3) * 66)], '#5a4a40', 1.2) for k in range(6)), 'SEMILLA negra arrugada', 'Haba tonka', 'mucha cumarina', 'Qué evitar: haba tonka en casa'),
                ['El haba tonka huele a vainilla, pero lleva mucha cumarina, que daña el hígado: déjala para profesionales.', 'El «extracto» barato es vainillina de laboratorio: no es tóxico, solo distinto.']))


SPECS = {'pebre-bord': pebre_bord, 'cardamom': cardamom, 'vainilla': vainilla}
