from h6 import *
from p15 import poppy_plant
from p42 import leek
from p101 import nar_bulb


def dune(y=236):
    return path(smooth([(12, y + 10), (90, y - 6), (180, y + 8), (288, y - 4)], False), stroke='none', sw=0) + path(poly([(12, y + 10), (60, y - 2), (110, y - 4), (170, y + 7), (230, y + 2), (288, y - 4), (288, 288), (12, 288)]), fill='#ecdcb0', stroke='none') + ''.join(circle(24 + (k * 47) % 254, y + 16 + (k * 29) % max(8, 270 - y), 0.9, fill='#c8b078', stroke='none') for k in range(34))


def pan_flower(x, y, r=40):
    out = ''
    for k in range(6):
        a = k * 1.0472 + 0.2
        out += path(smooth(tf([(-r * 0.07, 0), (-r * 0.1, -r * 0.8), (0, -r * 1.35), (r * 0.1, -r * 0.8), (r * 0.07, 0)], x, y, a)), fill='#fdfdf8', stroke=INK, sw=0.9)
    pts = []
    for k in range(48):
        a = 2 * math.pi * k / 48
        q = r * (0.62 if k % 4 < 2 else 0.5)
        pts.append((x + q * math.sin(a), y - q * math.cos(a)))
    out += path(smooth(pts), fill='#ffffff', stroke=INK, sw=0.9)
    for k in range(6):
        a = k * 1.0472 + 0.72
        e = (x + r * 0.74 * math.sin(a), y - r * 0.74 * math.cos(a))
        out += line(x, y, *e, stroke='#c8d8b0', sw=max(0.8, r * 0.03)) + ellipse(*e, r * 0.045, r * 0.11, a, fill='#f0b030', stroke=INK, sw=0.5)
    return out + circle(x, y, r * 0.14, fill='#d8e4b8', stroke='none')


def pan_plant(x, y, s=1, bulb=False):
    out = ''
    for a in (-0.7, -0.4, 0.4, 0.7):
        out += leaf(x, y, a, s, 135, 8, 'lineal', color='#8aa8a0', vein='paralela', pairs=2, petiole=0, sw=0.8)
    out += line(x, y, x, y - 130 * s, stroke='#9ab098', sw=5 * s)
    for (dx, h) in ((-34, 156), (2, 178), (38, 152)):
        out += line(x, y - 128 * s, x + dx * s, y - h * s, stroke='#9ab098', sw=2.4 * s) + pan_flower(x + dx * s, y - h * s, 20 * s)
    return out + (nar_bulb(x, y + 40 * s, 0.7 * s) if bulb else '')


def lliri_mar():
    return pack(
        hoja=(''.join(leaf(150, 270, a, 1.3, 135, 9, 'lineal', color='#8aa8a0', vein='paralela', pairs=2, petiole=0, sw=0.9) for a in (-0.6, -0.2, 0.2, 0.6)) + T(290, 'cintas GRIS azulado', 10.5), 'Hoja', 'Cintas de la arena', 'Hojas como cintas gris azulado que salen directamente de la arena.'),
        flor=(pan_flower(150, 166, 66) + T(284, 'COPA con dientes; huele de noche', 10.5), 'Flor', 'Blanca, en agosto', 'Flor blanca muy grande y perfumada, con una copa dentada en el centro.'),
        tallo=(dune(244) + pan_plant(150, 262, 1.02), 'Planta', 'En la duna', 'Mata de 30 a 50 cm en dunas y playas. Muchas veces es zona protegida.'),
        raiz=(root_panel('ninguna', '#8a5a34', base=pan_plant(150, 112, 0.36)) + line(150, 112, 150, 178, stroke='#e8e0c8', sw=8) + nar_bulb(150, 208, 1.05) + T(150, 'no huele', 10.5, 224) + T(164, 'a CEBOLLA', 10.5, 224, True, DANG), 'Bulbo', 'Hondo y tóxico', 'Bulbo hondo, como una cebolla sin olor. Es lo más tóxico.'),
        fruto=(''.join(path(smooth(tf([(-13, 8), (-15, -6), (-3, -14), (12, -9), (15, 6), (4, 13)], 76 + (k % 4) * 50, 130 + (k // 4) * 50, k * 0.7, 1)), fill='#1c1a1c', stroke=INK, sw=1) for k in range(8)) + T(236, 'semillas como CARBÓN: flotan', 10.5), 'Fruto', 'Semillas de carbón', 'Semillas negras y ligeras que flotan semanas en el mar.'),
        evitar=(ev(pan_plant(150, 236, 0.85, True), 'bulbo SIN olor', 'Azucena de mar', 'TÓXICA', leek(150, 262, 0.9), 'huele a AJO', 'Puerro silvestre', 'comestible', 'No la confundas', False, True, True),
                ['Bulbo u hoja en cinta sin olor a ajo: no se come. Nunca.', 'Ha comido un trozo: 91 562 04 20. Temblor o desmayo: 112.']))


def ery_leaf(x, y, a=0, s=1, col='#a8c4cc'):
    pts = [(0, 0), (-14, -10), (-40, -8), (-34, -20), (-52, -36), (-32, -38), (-34, -60), (-16, -52), (0, -78), (16, -52), (34, -60), (32, -38), (52, -36), (34, -20), (40, -8), (14, -10)]
    out = path(poly(tf(pts, x, y, a, s)), fill=col, stroke=INK, sw=1)
    for p in ((-38, -10), (-48, -35), (-32, -56), (0, -74), (32, -56), (48, -35), (38, -10)):
        out += line(x, y, *at(p, x, y, a, s), stroke='#eef6f8', sw=1.8 * s) + line(*at(p, x, y, a, s), *at((p[0] * 1.12, p[1] * 1.12), x, y, a, s), stroke='#8a8a5a', sw=1.1 * s)
    return out


def ery_head(x, y, s=1):
    out = ''
    for k in range(7):
        a = -1.9 + k * 0.633
        out += path(poly(tf([(0, 0), (-7, -16), (-12, -20), (-6, -26), (0, -44), (6, -26), (12, -20), (7, -16)], x, y, a, s)), fill='#a8c4cc', stroke=INK, sw=0.8)
    out += ellipse(x, y - 4 * s, 15 * s, 17 * s, 0, fill='#6a90c8', stroke=INK, sw=0.9)
    for k in range(22):
        a = k * 2.39996
        rr = math.sqrt((k + 0.5) / 22)
        out += circle(x + 13 * s * rr * math.cos(a), y - 4 * s + 15 * s * rr * math.sin(a), 1.9 * s, fill='#a8c8f0', stroke='#3a5a90', sw=0.4)
    return out


def ery_plant(x, y, s=1):
    out = ''
    for (dx, h) in ((-46, 118), (0, 158), (46, 114)):
        out += curve([(x, y), (x + dx * 0.5 * s, y - h * 0.5 * s), (x + dx * s, y - h * s)], '#8ab0c0', 4 * s)
        for sd in (-1, 1):
            out += ery_leaf(x + dx * 0.6 * s, y - h * 0.52 * s, sd * 1.1, 0.4 * s)
        out += ery_head(x + dx * s, y - h * s, 0.8 * s)
    for a in (-1.3, 1.3, -0.7, 0.7):
        out += ery_leaf(x, y, a, 0.62 * s)
    return out


def panical_mar():
    return pack(
        hoja=(ery_leaf(150, 236, 0, 2.05) + T(276, 'dura, azulada, nervios BLANCOS', 10.5), 'Hoja', 'Dura y pinchosa', 'Hojas duras y azuladas, con nervios blancos y puntas como agujas.'),
        flor=(line(150, 292, 150, 200, stroke='#8ab0c0', sw=6) + ery_head(150, 186, 2.3), 'Flor', 'Bola azul con collar', 'Cabezuela azul con un collar de hojas espinosas.'),
        tallo=(dune(240) + ery_plant(150, 256, 1.0), 'Planta', 'Azul plateada', 'Mata rígida azul plateada de 20 a 50 cm, en la duna.'),
        raiz=(root_panel('pivotante', '#c8a878', W=14, branches=4, base=ery_plant(150, 112, 0.36), labels=((150, 175, 206, 256, 'baja varios METROS'),)), 'Raíz', 'Sujeta la duna', 'Raíz de varios metros que sujeta la arena. No se arranca.'),
        fruto=(''.join(ellipse(80 + (k % 5) * 35, 150 + (k // 5) * 38, 8, 12, 0.2, fill='#b8a070', stroke=INK, sw=0.8) + ''.join(line(80 + (k % 5) * 35 + j * 3, 139 + (k // 5) * 38, 80 + (k % 5) * 35 + j * 5, 131 + (k // 5) * 38, stroke='#7a6a3a', sw=1) for j in (-1, 0, 1)) for k in range(10)) + T(232, 'frutitos con escamas'), 'Fruto', 'Con escamas', 'Frutitos secos con escamas que ruedan con el viento.'),
        evitar=(ev(ery_plant(150, 280, 0.95), 'AZUL; solo se mira', 'Cardo marino', 'NO se recoge', cas_plant(150, 285, 1.0), 'flor AMARILLA; savia amarilla', 'Amapola marina', 'TÓXICA', 'Qué evitar: su vecina tóxica', left_warn=True),
                ['En 1698 una familia inglesa buscó raíz de cardo marino, cogió la de amapola marina y deliró durante horas.', 'Púa clavada, roja y caliente: al médico.']))


def cas_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 120, 36, 'aovada', 'ondulado', teeth=8, tooth=5, color='#9ab8b0', pairs=7, petiole=10, lobes=5, lobe_depth=0.45, hairs=True, sw=0.9)


def horn(x, y, s=1, a=0, L=150):
    return path(smooth(tf([(-3.4, 0), (-4, -L * 0.5), (6, -L), (9, -L * 0.98), (3.6, -L * 0.5), (3.4, 0)], x, y, a, s)), fill='#7a9a6a', stroke=INK, sw=0.9)


def cas_plant(x, y, s=1):
    out = ''
    for a in (-1.35, -0.8, 0.8, 1.35):
        out += cas_leaf(x, y, a, 0.62 * s)
    for (dx, h, f_) in ((-34, 150, 1), (16, 180, 1), (46, 120, 0)):
        out += curve([(x, y), (x + dx * 0.4 * s, y - h * 0.5 * s), (x + dx * s, y - h * s)], '#8ab0a0', 2.8 * s)
        out += radial_flower(x + dx * s, y - h * s, 24 * s, 4, '#f8d820', 'ancho', center='#e0a820', cr=5 * s, stamens=10, a0=0.4, sw=0.8) if f_ else horn(x + dx * s, y - h * s, 0.62 * s, 0.25)
    return out


def cascall_mari():
    return pack(
        hoja=(cas_leaf(150, 268, 0, 1.6) + T(290, 'gruesa, GRIS AZULADA', 10.5, 226), 'Hoja', 'Gris azulada', 'Hojas gruesas y onduladas, gris azulado, con pelos.'),
        flor=(radial_flower(150, 164, 82, 4, '#f8d820', 'ancho', center='#e0a820', cr=13, stamens=22, a0=0.4) + T(274, '4 pétalos de seda, AMARILLA', 10.5), 'Flor', 'Amapola amarilla', 'Flor amarilla de 4 pétalos, de 6 a 9 cm, que dura un día.'),
        tallo=(''.join(circle(20 + (k * 37) % 262, 262 + (k * 17) % 22, 7 + k % 4, fill='#c8c4b8', stroke='#8a8478', sw=0.7) for k in range(24)) + cas_plant(150, 262, 1.02), 'Planta', 'Playa de piedras', 'Mata de 30 a 80 cm en playas de piedra, ramblas y escombros.'),
        raiz=(root_panel('pivotante', '#d8a83a', W=15, base=cas_leaf(150, 110, -0.8, 0.5) + cas_leaf(150, 110, 0.8, 0.5), labels=((150, 175, 206, 256, 'AMARILLA'),)), 'Raíz', 'Amarilla y tóxica', 'Raíz con savia amarilla y mal olor. Ha causado intoxicaciones por confusión.'),
        fruto=(horn(112, 285, 1.2, 0.05) + horn(186, 285, 1.1, 0.2) + T(76, 'CUERNO de hasta 30 cm', 10.5, 150, True), 'Fruto', 'Un cuerno', 'Fruto como un cuerno finísimo, de hasta 30 cm. Es la clave.'),
        evitar=(ev(cas_plant(150, 285, 1.0), 'AMARILLA; CUERNO', 'Amapola marina', 'TÓXICA', poppy_plant(), 'ROJA; sin cuerno', 'Amapola', 'otra ficha', 'Las dos amapolas', False, True, True),
                ['No recojas raíces en la playa, ni de cardo ni de acelga: se han confundido con esta.', 'Mucho sueño, confusión o respiración lenta: 112.']))


SPECS = {'lliri-mar': lliri_mar, 'panical-mar': panical_mar, 'cascall-mari': cascall_mari}
