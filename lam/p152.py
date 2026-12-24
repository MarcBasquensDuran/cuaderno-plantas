from h6 import *
from p48 import lentil_leaf
from p95 import galega_plant
from p138 import ech_plant


def ve_pod(x, y, s=1, a=0):
    return path(smooth(tf([(0, 0), (-7, 12), (-7, 74), (0, 92), (7, 74), (7, 12)], x, y, a, s)), fill='#6a5038', stroke=INK, sw=1) + ''.join(circle(*at((0, 18 + k * 12), x, y, a, s), 4.6 * s, fill='#8a6a4a', stroke='none') for k in range(5))


def ve_seed(x, y, r=13, kind='veca'):
    if kind == 'veca':
        return circle(x, y, r, fill='#4a3a30', stroke=INK, sw=1) + ellipse(x + r * 0.3, y - r * 0.4, r * 0.3, r * 0.16, 0.5, fill='#8a7a6a', stroke='none') + line(x - r * 0.6, y + r * 0.6, x - r * 0.1, y + r * 0.85, stroke='#c8b8a0', sw=1.6)
    if kind == 'peeled':
        return circle(x, y, r, fill='#e88a4a', stroke=INK, sw=1) + ellipse(x + r * 0.3, y - r * 0.35, r * 0.3, r * 0.16, 0.5, fill='#f8c8a0', stroke='none')
    return ellipse(x, y, r * 1.25, r * 0.55, 0, fill='#e8783a', stroke=INK, sw=1) + ellipse(x, y - r * 0.12, r * 0.8, r * 0.24, 0, fill='#f4a070', stroke='none')


def ve_plant(x, y, s=1):
    out = ''
    for a in (-0.42, 0, 0.42):
        q = 1 - abs(a) * 0.3
        tx, ty = at((0, -190 * q), x, y, a, s)
        out += curve([(x, y), at((a * 20, -100), x, y, a, s), (tx, ty)], '#6a9a4a', 2.6 * s)
        for k in range(5):
            px, py = at((a * 14, -30 - k * 32 * q), x, y, a, s)
            out += lentil_leaf(px, py, a + (-1) ** k * 0.9, 0.66 * s, 5, '#6a9a4a') + (pea_flower(px, py, 0.62 * s, '#c84a98', a + (-1) ** k * 0.4) if k > 1 else '')
    return out


def soilcut(y=200):
    return path(poly([(8, y), (292, y), (292, 292), (8, 292)]), fill='#b89468', stroke='none') + line(8, y, 292, y, stroke='#7a5a34', sw=2)


def green_manure(pl, txt):
    out = soilcut(200) + pl(72, 202, 0.5) + path('M126 160 L158 160 M148 150 L160 160 L148 170', stroke=OK, sw=4)
    rnd = random.Random(3)
    out += ''.join(ellipse(184 + rnd.random() * 96, 212 + rnd.random() * 34, 9, 3.4, rnd.random() * 3, fill='#6a9a4a', stroke=INK, sw=0.5) for _ in range(24))
    out += line(262, 84, 214, 206, stroke='#a8784a', sw=6) + path(poly([(204, 200), (224, 206), (216, 236), (200, 226)]), fill='#a8acb2', stroke=INK, sw=1.1)
    return out + T(268, txt[0], 11.5, 150, True, '#2a1a0a') + T(285, txt[1], 10.5, 150, False, '#2a1a0a')


def veca():
    return pack(
        hoja=(lentil_leaf(150, 284, 0, 2.0, 6, '#6a9a4a'), 'Hoja', 'Pluma con ZARCILLO', 'Hojas en pluma con un zarcillo en la punta.'),
        flor=(line(150, 292, 150, 180, stroke='#6a9a4a', sw=5) + pea_flower(150, 176, 3.4, '#c84a98', 0), 'Flor', 'Rosa morada', 'Flores rosa moradas pegadas al tallo, sin rabillo.'),
        tallo=(ve_plant(150, 288, 1.0), 'Planta', 'Trepa por la avena', 'Se siembra con avena para que trepe.'),
        raiz=(green_manure(ve_plant, ('siega en ABRIL, con la primera flor', 'mezcla, espera 3–4 semanas y planta')), 'Abono verde', 'Segar y enterrar', 'Se siega en abril y se mezcla con la tierra. A las 3 o 4 semanas se planta.'),
        fruto=(''.join(ve_pod(74 + k * 34, 84 + (k % 2) * 14, 1.35, 0.06 * (k - 1)) for k in range(3)) + ''.join(ve_seed(200 + (k % 3) * 30, 110 + (k // 3) * 32, 11) for k in range(6)) + T(240, 'semilla TÓXICA', 13, 150, True, DANG) + T(262, 'también cocida', 11.5, 150, True, DANG), 'Fruto', 'Vaina parda', 'Vainas pardas con semillas redondas, tóxicas también cocidas.'),
        evitar=(ev(''.join(ve_seed(102 + (k % 3) * 48, 120 + (k // 3) * 44, 17, 'lentil') for k in range(9)), 'PLANA, como un disco', 'Lenteja roja', 'se come', ''.join(ve_seed(102 + (k % 3) * 48, 120 + (k // 3) * 44, 16, 'peeled') for k in range(9)), 'REDONDEADA', 'Veza pelada', 'TÓXICA', 'Qué evitar: veza por lenteja'),
                ['Se ha vendido veza pelada como lenteja roja. Cocerla no quita el veneno.', 'La ha comido: 91 562 04 20. Temblores, convulsiones o respira mal: 112.']))


def esp_leaflets(x, y, a=0, s=1):
    return leaflet_set(x, y, a, s, 17, 150, 6.5, 26, '#6a9f55')


def es_spike(x, y, s=1, H=90, a=0):
    out = line(x, y, *at((0, -H), x, y, a, s), stroke='#8aa860', sw=2 * s)
    n = int(H / 6)
    for k in range(n):
        px, py = at(((-1) ** k * 7, -8 - k * 5.6), x, y, a, s)
        out += pea_flower(px, py, (0.66 - 0.022 * k) * s, ('#f08ab0', '#e87aa4')[k % 2], a + (-1) ** k * 0.7)
    return out


def es_plant(x, y, s=1):
    out = ''
    for (a, h) in ((-0.42, 170), (0, 196), (0.42, 170)):
        tx, ty = at((0, -h * 0.58), x, y, a, s)
        out += line(x, y, tx, ty, stroke='#7a9a5a', sw=2.8 * s) + es_spike(tx, ty, 0.95 * s, 84, a * 0.7)
    for (h, a) in ((12, -1.25), (14, 1.25), (40, -0.9), (44, 0.9), (72, -0.7), (76, 0.7)):
        out += esp_leaflets(x + math.sin(a) * h * 0.2 * s, y - h * s, a, 0.5 * s)
    return out


def es_fruit(x, y, s=1):
    out = ''.join(path(poly([(x + 17 * s * math.cos(t - 0.12), y + 21 * s * math.sin(t - 0.12)), (x + 27 * s * math.cos(t), y + 31 * s * math.sin(t)), (x + 17 * s * math.cos(t + 0.12), y + 21 * s * math.sin(t + 0.12))]), fill='#a8804a', stroke=INK, sw=0.6) for t in [-0.9 + k * 0.3 for k in range(7)])
    return out + ellipse(x, y, 18 * s, 22 * s, 0, fill='#b8925a', stroke=INK, sw=1) + ''.join(curve([(x - 12 * s, y + (k * 9 - 12) * s), (x, y + (k * 9 - 7) * s), (x + 13 * s, y + (k * 9 - 12) * s)], '#7a5a30', 1 * s) for k in range(4)) + ''.join(curve([(x + (k * 9 - 9) * s, y - 15 * s), (x + (k * 10 - 10) * s, y), (x + (k * 9 - 9) * s, y + 15 * s)], '#7a5a30', 1 * s) for k in range(3))


def esparceta():
    root = soilcut(120) + es_plant(150, 122, 0.34) + ''.join(curve([(150, 122), (150 + d * 0.4, 190), (150 + d, 270)], '#c8a878', w) for (d, w) in ((0, 9), (-34, 4), (38, 4), (-62, 3), (66, 3))) + ''.join(circle(150 + dx, 150 + k * 13, 5, fill='#e8b0a0', stroke=INK, sw=0.7) for k, dx in enumerate((-12, 14, -18, 20, -26, 28))) + T(286, 'bolitas que cogen NITRÓGENO del aire', 11, 150, True, '#2a1a0a')
    return pack(
        hoja=(esp_leaflets(150, 286, 0, 1.4), 'Hoja', 'Pluma sin zarcillo', 'Hojas en pluma, de 13 a 25 hojitas, sin zarcillo.'),
        flor=(line(150, 294, 150, 250, stroke='#8aa860', sw=4) + es_spike(150, 256, 2.05, 90), 'Flor', 'Espiga rosa con rayas', 'Espigas de flores rosas con rayas más oscuras.'),
        tallo=(es_plant(150, 288, 1.0), 'Planta', 'Aguanta la sequía', 'Mata de 30 a 70 cm que dura varios años.'),
        raiz=(root, 'Raíz', 'Abona sola', 'Raíz honda con bolitas que cogen nitrógeno del aire.'),
        fruto=(es_fruit(92, 160, 2.0) + es_fruit(206, 160, 2.0) + T(252, 'redondo, con PINCHOS', 11.5, 150, True) + T(272, 'una sola semilla dentro', 10.5), 'Fruto', 'Con pinchos', 'Fruto redondo y plano, con pinchos y una sola semilla.'),
        evitar=(ev(es_plant(150, 288, 0.95), 'ROSA; sitios secos', 'Esparceta', 'forraje', galega_plant(150, 290, 0.95), 'LILA; sitios húmedos', 'Galega', 'TÓXICA para el ganado', 'Qué evitar: galega en el forraje'),
                ['Antes de dar hierba a los animales, mira que no haya galega.', 'Animal que se ahoga tras pastar: veterinario ya.']))


def fa_leaf(x, y, a=0, s=1):
    out = line(x, y, *at((0, -130), x, y, a, s), stroke='#6a9a55', sw=2.4 * s)
    for k in range(7):
        w = 1 - abs(k - 2.4) * 0.12
        for sd in (-1, 1):
            px, py = at((0, -18 - k * 16), x, y, a, s)
            out += leaf(px, py, a + sd * 1.05, s * w, 46, 13, 'lanceolada', 'dentado', teeth=5, tooth=5, color='#7aa85f', vein='media', petiole=0, sw=0.7)
    return out + leaf(*at((0, -126), x, y, a, s), a, s, 24, 9, 'lanceolada', 'dentado', teeth=4, tooth=3, color='#7aa85f', vein='media', petiole=0, sw=0.7)


def fa_scorp(x, y, s=1, flip=1):
    out = ''
    pts = []
    for k in range(16):
        t = k / 15
        r = 40 * (1 - t * 0.72)
        an = 2.6 - t * 6.0
        pts.append((x + flip * (r * math.cos(an)) * s, y - (r * math.sin(an)) * s))
    out += path(smooth([(x + flip * -26 * s, y + 44 * s)] + pts, False), stroke='#7a9a5a', sw=3 * s)
    for k, (px, py) in enumerate(pts):
        dx, dy = px - x, py - y
        d = math.hypot(dx, dy) or 1
        ox, oy = px + dx / d * 11 * s, py + dy / d * 11 * s
        r = (10 - k * 0.42) * s
        if k < 8:
            out += ''.join(line(ox, oy, ox + dx / d * 15 * s + j * 4 * s, oy + dy / d * 15 * s - j * 3 * s, stroke='#6a5ab8', sw=0.9 * s) for j in (-1, 0, 1)) + radial_flower(ox, oy, r, 5, '#a89af0', 'ancho', center='#e8e4ff', cr=r * 0.25, sw=0.6)
        else:
            out += circle(ox, oy, r * 0.62, fill='#8a9a7a', stroke=INK, sw=0.6)
    return out


def fa_plant(x, y, s=1):
    out = line(x, y, x, y - 150 * s, stroke='#7a9a5a', sw=4 * s)
    for (h, a) in ((16, -1.2), (24, 1.2), (56, -1.0), (66, 1.0), (98, -0.8), (108, 0.8)):
        out += fa_leaf(x, y - h * s, a, 0.56 * s)
    for (dx, h, fl) in ((-46, 150, -1), (46, 154, 1), (0, 190, 1)):
        out += line(x, y - 110 * s, x + dx * 0.85 * s, y - (h - 24) * s, stroke='#7a9a5a', sw=2.6 * s) + fa_scorp(x + dx * s, y - h * s, 0.62 * s, fl)
    return out


def bee(x, y, s=1, a=0):
    return ''.join(ellipse(*at((d, -9), x, y, a, s), 5 * s, 10 * s, a + d * 0.06, fill='#e4eef4', stroke=INK, sw=0.7) for d in (-5, 5)) + ellipse(x, y, 13 * s, 8 * s, a, fill='#e8b030', stroke=INK, sw=1) + ''.join(line(*at((d, -7), x, y, a, s), *at((d, 7), x, y, a, s), stroke='#2a2018', sw=2.6 * s) for d in (-5, 1, 7)) + circle(*at((-13, 0), x, y, a, s), 5 * s, fill='#2a2018', stroke='none')


def facelia():
    return pack(
        hoja=(fa_leaf(150, 286, 0, 1.6), 'Hoja', 'Muy recortada', 'Hojas muy recortadas, como de helecho.'),
        flor=(fa_scorp(150, 160, 2.0), 'Flor', 'En ESPIRAL', 'Flores lila en espiral, como cola de escorpión.'),
        tallo=(fa_plant(150, 288, 0.98), 'Planta', 'En flor en 6–8 semanas', 'Mata de medio metro que florece en dos meses.'),
        raiz=(green_manure(fa_plant, ('siega en flor, tras 2 semanas de abejas', 'no dejes que grane')), 'Abono verde', 'Segar y enterrar', 'Se siega en flor y se entierra antes de que grane.'),
        fruto=(fa_scorp(96, 176, 1.1) + bee(196, 118, 1.5) + bee(236, 172, 1.3, 0.3) + bee(186, 214, 1.2, -0.3) + T(274, 'da muchísimo néctar', 11.5, 150, True), 'Para qué', 'Llama abejas', 'Da muchísimo néctar: llena el huerto de abejas.'),
        evitar=(ev(fa_plant(150, 288, 0.9), 'hojas RECORTADAS', 'Facelia', 'abono verde', ech_plant(150, 290, 1.0), 'hojas ENTERAS', 'Viborera', 'daña el HÍGADO', 'Qué evitar: viborera'),
                ['Ninguna de las dos se come. Siega con guantes: sus pelos irritan.', 'Se ha comido viborera: 91 562 04 20. Urgencias: 112.']))


SPECS = {'veca': veca, 'esparceta': esparceta, 'facelia': facelia}
