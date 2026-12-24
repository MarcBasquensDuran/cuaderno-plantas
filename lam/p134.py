from h6 import *
from p10 import aloe_leaf
from p52 import pot, needles_bundle


def mon_leaf(x, y, a=0, s=1, holes=True, col='#3f7f3c', petiole=40):
    """Hoja con cortes y agujeros junto al nervio."""
    pts = [(0, 0)]
    n = 6
    R = []
    for k in range(n):
        t0 = k / n
        w = 66 * math.sin(math.pi * (0.3 + 0.62 * t0)) + 6
        y0 = 16 - 118 * t0
        R += [(w * 0.92, y0 + 1), (w, y0 - 7), (w * 0.93, y0 - 14), (w * 0.52, y0 - 13), (w * 0.52, y0 - 17)] if holes else [(w, y0)]
    top = [(0, -128)]
    pts = [(0, 0), (20, 18)] + R + top + [(-px, py) for px, py in R[::-1]] + [(-20, 18)]
    out = line(*at((0, petiole), x, y, a, s), *at((0, 0), x, y, a, s), stroke='#6a9a4a', sw=4 * s)
    out += path(smooth(tf(pts, x, y, a, s), k=0.25), fill=col, stroke=INK, sw=1.1) + line(*at((0, 0), x, y, a, s), *at((0, -122), x, y, a, s), stroke=light(col, 0.5), sw=2 * s)
    for k in range(6):
        y0 = 4 - 118 * k / 6
        for sd in (-1, 1):
            w = 60 * math.sin(math.pi * (0.3 + 0.62 * k / 6))
            out += line(*at((0, y0), x, y, a, s), *at((sd * w * 0.88, y0 - 2 + 6), x, y, a, s), stroke=light(col, 0.35), sw=0.9 * s)
            if holes and k in (1, 2, 3, 4):
                out += ellipse(*at((sd * 11, y0 - 11), x, y, a, s), 5.5 * s, 3 * s, a + sd * 0.2, fill='#fdfbf4', stroke=INK, sw=0.7)
    return out


def mon_fruit(x, y, s=1, ripe=False):
    out = path(smooth([(x - 26 * s, y), (x - 30 * s, y - 60 * s), (x - 24 * s, y - 130 * s), (x, y - 152 * s), (x + 24 * s, y - 130 * s), (x + 30 * s, y - 60 * s), (x + 26 * s, y)]), fill='#f4ecc8' if ripe else '#5f8f48', stroke=INK, sw=1.2)
    for r in range(12):
        for c in range(5):
            px, py = x + (c - 2) * 11.5 * s + (r % 2) * 5 * s - 2.5 * s, y - (10 + r * 11.4) * s
            if abs(px - x) > 24 * s:
                continue
            if ripe and r < 8:
                out += circle(px, py, 3.4 * s, fill='#fffbe8', stroke='#d8c890', sw=0.6)
            else:
                out += path(poly([(px + 6.6 * s * math.cos(q * 1.0472), py + 6.2 * s * math.sin(q * 1.0472)) for q in range(6)]), fill='#6f9f54', stroke='#3a5a2a', sw=0.7)
    return out


def scales(x, y, s=1):
    return ''.join(path(poly([(x + dx * s + 6 * s * math.cos(q * 1.0472), y + dy * s + 5 * s * math.sin(q * 1.0472)) for q in range(6)]), fill='#8aa860', stroke='#3a5a2a', sw=0.7) for (dx, dy) in ((-46, 0), (-34, 8), (40, 2), (52, 9), (-20, 12), (24, 12)))


def mon_plant(x, y, s=1):
    out = curve([(x, y - 46 * s), (x - 4 * s, y - 110 * s), (x + 4 * s, y - 170 * s)], '#6a8a4a', 9 * s)
    for (dx, h, a) in ((-20, 96, -1.0), (24, 104, 0.95), (-14, 150, -0.45), (20, 158, 0.5)):
        b = at((0, -26), x, y - h * s, a, s)
        out += line(x, y - h * s, b[0], b[1], stroke='#6a9a4a', sw=3 * s) + mon_leaf(b[0], b[1], a, 0.56 * s, petiole=8)
    out += curve([(x + 2 * s, y - 100 * s), (x + 26 * s, y - 74 * s), (x + 34 * s, y - 40 * s)], '#8a6a48', 2.4 * s)
    return out + pot(x, y, 84 * s, 46 * s)


def monstera():
    needles = needles_bundle(150, 158, 84)
    return pack(
        hoja=(mon_leaf(150, 218, 0, 1.25, petiole=50), 'Hoja', 'Cortes y agujeros', 'Hojas enormes con cortes hasta casi el nervio y agujeros junto a él.'),
        flor=(''.join(ellipse(150, 170, r, r * 1.5, 0, fill=c, stroke=INK, sw=1) for r, c in ((66, '#f4ecc8'),)) + ellipse(150, 178, 22, 74, 0, fill='#e8dc98', stroke=INK, sw=1) + ''.join(circle(138 + (k % 3) * 12, 118 + (k // 3) * 14, 3, fill='#d0c070', stroke='none') for k in range(27)) + T(292, 'en casa casi nunca florece', 10.5), 'Flor', 'Rara en casa', 'Una hoja crema en forma de barca con una mazorca dentro. En casa casi nunca florece.'),
        tallo=(curve([(110, 290), (118, 190), (112, 74)], '#6a8a4a', 20) + ''.join(curve([(116, 250 - k * 56), (170, 256 - k * 50), (206, 288 - k * 44)], '#8a6a48', 6) for k in range(3)) + T(84, 'raíces en el AIRE', 11, 206, True), 'Tallo', 'Trepador', 'Tallo grueso que trepa y echa raíces largas al aire.'),
        raiz=(needles + T(270, 'agujas que se CLAVAN en la boca', 11.5, 150, True, DANG), 'Al microscopio', 'Agujas', 'Lleva dentro agujas microscópicas que se clavan en la boca al masticar.'),
        fruto=(mon_fruit(150, 252, 1.15) + T(276, 'VERDE quema la boca', 12, 150, True, DANG), 'Fruto', 'Verde, no', 'Piña verde de escamas. Sin madurar quema la boca.'),
        evitar=(ev(mon_fruit(150, 246, 1.05, True) + scales(150, 262, 1.0), 'las escamas CAEN solas', 'Fruto maduro', 'en casa, NO lo pruebes', mon_fruit(150, 246, 1.05), 'escamas PEGADAS', 'Fruto verde', 'QUEMA la boca', 'Fruto maduro y fruto verde', True, False, True),
                ['En casa no lo pruebes: madura por partes y es fácil equivocarse.', 'Le cuesta tragar o respirar: 112. Si solo escuece: enjuaga, agua fría y 91 562 04 20.']))


def san_leaf(x, y, a=0, s=1, L=190, W=17, edge=True):
    ol = [(-W * 0.6, 0), (-W, -L * 0.35), (-W * 0.92, -L * 0.7), (-W * 0.4, -L * 0.93), (0, -L), (W * 0.4, -L * 0.93), (W * 0.92, -L * 0.7), (W, -L * 0.35), (W * 0.6, 0)]
    out = path(smooth(tf(ol, x, y, a, s)), fill='#e8d060' if edge else '#4a7a4a', stroke=INK, sw=1.1)
    out += path(smooth(tf([(px * 0.74, py * 0.97 - L * 0.01) for px, py in ol], x, y, a, s)), fill='#5a8a56', stroke='none')
    for k in range(11):
        t = 0.07 + k * 0.08
        w = W * 0.72 * (1 if t < 0.72 else (1 - t) / 0.3)
        out += path(smooth(tf([(-w, -L * t), (-w * 0.4, -L * t - 5), (w * 0.2, -L * t + 1), (w, -L * t - 5)], x, y, a, s), False), stroke='#2f5a34', sw=3.6 * s)
    return out


def san_plant(x, y, s=1):
    return ''.join(san_leaf(x + dx * s, y - 44 * s, a, s, L, 14) for (dx, a, L) in ((-20, -0.22, 150), (22, 0.24, 140), (-8, -0.07, 186), (12, 0.09, 172), (0, 0.0, 120))) + pot(x, y, 86 * s, 50 * s)


def aloe_plant(x, y, s=1):
    return ''.join(aloe_leaf(x, y - 40 * s, a, 0.92 * s, 150, 19) for a in (-1.15, 1.15, -0.75, 0.75, -0.35, 0.35, 0)) + pot(x, y, 80 * s, 46 * s)


def sansevieria():
    fl = line(150, 290, 150, 80, stroke='#8aa868', sw=5)
    for k in range(18):
        fl += radial_flower(150 + (-1) ** k * (14 + (k % 3) * 7), 250 - k * 9.6, 13, 6, '#eef4e0', 'lineal', center='#d8e0b0', cr=2.4, sw=0.6)
    return pack(
        hoja=(san_leaf(150, 288, 0, 1.12, 206, 30) + T(120, 'rayas', 10.5, 232) + T(134, 'atravesadas', 10.5, 232), 'Hoja', 'Espada rayada', 'Hojas tiesas como espadas, con rayas atravesadas y a menudo borde amarillo.'),
        flor=(fl + T(286, 'rara en casa', 10.5, 226), 'Flor', 'Rara y perfumada', 'Espiga de flores verdosas y perfumadas. En casa sale pocas veces.'),
        tallo=(san_plant(150, 286, 1.08), 'Planta', 'Sin tallo', 'Las hojas salen de pie, directas de la tierra.'),
        raiz=(root_panel('rizoma', '#e0a050', W=14, base=''.join(san_leaf(150 + dx, 112, a, 0.32) for (dx, a) in ((-14, -0.12), (0, 0), (14, 0.12)))) + T(284, 'se pudre con mucha agua', 10.5), 'Raíz', 'Rizoma naranja', 'Rizoma grueso y anaranjado. Se pudre con demasiada agua.'),
        fruto=(''.join(circle(110 + k * 40, 160 - (k % 2) * 20, 17, fill='#e8782a', stroke=INK, sw=1) + circle(104 + k * 40, 153 - (k % 2) * 20, 4, fill='#ffffff', stroke='none') for k in range(3)) + line(80, 200, 220, 200, stroke='#8aa868', sw=4) + ''.join(line(110 + k * 40, 200, 110 + k * 40, 177 - (k % 2) * 20, stroke='#8aa868', sw=2) for k in range(3)) + T(250, 'bolitas naranjas, muy raras en casa', 10.5), 'Fruto', 'Casi nunca', 'Bolitas naranjas que en casa casi nunca salen. No se comen.'),
        evitar=(ev(aloe_plant(150, 286, 0.78), 'GEL dentro; pinchitos', 'Aloe vera', 'Aloe vera', san_plant(150, 286, 1.0), 'RAYAS; borde liso', 'Sansevieria', 'no es aloe', 'Aloe y sansevieria', False),
                ['No uses la sansevieria para quemaduras ni para beber: no es aloe.', 'Ha tragado un trozo grande: 91 562 04 20. Perro o gato con vómitos: veterinario.']))


def kal_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 62, 25, 'ovada', 'festoneado', teeth=7, tooth=3.4, color='#4f8f48', pairs=3, petiole=8, sw=1, waxy=True)


def kal_flower(x, y, s=1, col='#e8482a'):
    return radial_flower(x, y, 12 * s, 4, col, 'oval', center='#f8d850', cr=2.6 * s, sw=0.7)


def kal_plant(x, y, s=1, col='#e8482a'):
    out = ''
    for (dx, h) in ((-44, 128), (0, 152), (44, 130)):
        out += curve([(x, y - 48 * s), (x + dx * 0.5 * s, y - 92 * s), (x + dx * s, y - h * s)], '#7aa05a', 3.4 * s)
    for a in (-1.5, 1.5, -1.05, 1.05, -0.55, 0.55, 0):
        out += kal_leaf(x, y - 54 * s, a, 0.92 * s)
    for (dx, h) in ((-44, 128), (0, 152), (44, 130)):
        for k in range(11):
            q = 22 * math.sqrt((k + 0.4) / 11) * s
            out += kal_flower(x + dx * s + q * math.cos(k * 2.4) * 1.25, y - h * s + q * math.sin(k * 2.4) * 0.8, 0.86 * s, col)
    return out + pot(x, y, 82 * s, 48 * s)


def aranto_leaf(x, y, a=0, s=1, L=104):
    out = leaf(x, y, a, s, L, 19, 'lanceolada', color='#7a9a70', vein='media', petiole=8, sw=1)
    for k in range(9):
        t = 0.08 + k * 0.095
        w = 19 * math.sin(math.pi * min(1, 0.12 + t * 0.92)) + 1.5
        for sd in (-1, 1):
            p = at((sd * w, -L * t), x, y, a, s)
            out += ellipse(p[0], p[1], 3.6 * s, 2.6 * s, a, fill='#a8c880', stroke=INK, sw=0.5) + ellipse(p[0], p[1] - 2.5 * s, 2.2 * s, 2.8 * s, a, fill='#c0d898', stroke=INK, sw=0.4)
    return out


def aranto_plant(x, y, s=1):
    out = line(x, y - 44 * s, x, y - 180 * s, stroke='#9a8a7a', sw=6 * s)
    for (h, a) in ((66, -1.35), (76, 1.35), (106, -1.0), (116, 1.0), (146, -0.65), (154, 0.65), (178, 0)):
        out += aranto_leaf(x, y - h * s, a, (0.86 if h < 140 else 0.62) * s)
    return out + pot(x, y, 78 * s, 46 * s)


def kalanchoe():
    heart = path(smooth([(150, 236), (88, 176), (82, 128), (112, 104), (150, 132), (188, 104), (218, 128), (212, 176)]), fill='#d8404a', stroke=INK, sw=1.3) + path(poly([(56, 172), (108, 172), (122, 146), (138, 206), (156, 126), (170, 186), (182, 172), (246, 172)], False), stroke='#ffffff', sw=4)
    cl = ''
    for k in range(24):
        q = 92 * math.sqrt((k + 0.4) / 24)
        cl += kal_flower(150 + q * math.cos(k * 2.4), 160 + q * math.sin(k * 2.4) * 0.82, 1.85, ('#e8482a', '#f07a2a')[k % 5 == 0])
    return pack(
        hoja=(kal_leaf(150, 256, 0, 2.7), 'Hoja', 'Gorda, de borde ondulado', 'Hojas gordas y brillantes con el borde ondulado.'),
        flor=(cl + T(280, '4 pétalos: lo MÁS tóxico', 11.5, 150, True, DANG), 'Flor', 'Ramillete de colores', 'Ramilletes de florecitas de cuatro pétalos. Es la parte más tóxica.'),
        tallo=(kal_plant(150, 286, 1.08), 'Planta', 'Maceta de regalo', 'Mata compacta de 20 a 40 cm que se vende en flor en invierno.'),
        raiz=(heart + T(266, 'daña el CORAZÓN', 13, 150, True, DANG) + T(284, 'actúa como la digital', 10.5), 'Peligro', 'El corazón', 'Sus sustancias actúan en el corazón como la digital.'),
        fruto=(aranto_leaf(150, 256, 0, 1.65) + T(290, 'el «aranto»: hijitos en el BORDE', 10.5, 150, True), 'Pariente', 'El aranto', 'Otro kalanchoe: lleva plantitas en el borde de la hoja. Igual de tóxico.'),
        evitar=(ev(kal_plant(150, 286, 1.0), 'ramilletes de colores', 'Kalanchoe', 'TÓXICO', aranto_plant(150, 288, 0.86), 'hijitos en el borde', 'Aranto', 'NO cura el cáncer', 'Dos kalanchoes tóxicos', True, False, True),
                ['No tomes aranto en jugo ni en infusión: no cura el cáncer y puede dañar el corazón.', 'Lo ha tomado: 112 o urgencias. Ha mordido una hoja: 91 562 04 20. Mascota: veterinario enseguida.']))


SPECS = {'monstera': monstera, 'sansevieria': sansevieria, 'kalanchoe': kalanchoe}
