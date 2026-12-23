from h6 import *
from p76 import aconite_plant
from p99 import nig_flower, nig_leaf, nig_plant, nig_seed


def cya_floret(x, y, a, s, col='#4060e0'):
    out = line(x, y, *at((0, -22), x, y, a, s), stroke=col, sw=2.4 * s)
    pts = [(-3, -20)]
    for k in range(6):
        t = -0.85 + k * 0.34
        pts.append((26 * math.sin(t), -20 - 30 * math.cos(t)))
        if k < 5:
            pts.append((17 * math.sin(t + 0.17), -20 - 18 * math.cos(t + 0.17)))
    pts.append((3, -20))
    return out + path(poly(tf(pts, x, y, a, s)), fill=col, stroke=INK, sw=0.7)


def cya_head(x, y, s=1, back=True):
    out = ''
    for k in range(9):
        out += cya_floret(x, y, 2 * math.pi * k / 9 + 0.2, s, ('#3a58dc', '#4a68e8')[k % 2])
    for k in range(16):
        a = k * 2.39996
        rr = 15 * math.sqrt((k + 0.5) / 16) * s
        out += ellipse(x + rr * math.cos(a), y + rr * math.sin(a), 2.6 * s, 4.4 * s, a, fill='#6a3a9a', stroke=INK, sw=0.4)
    return out


def cya_side(x, y, s=1):
    out = ''
    for k in range(7):
        out += cya_floret(x, y - 26 * s, -1.25 + k * 0.415, 0.8 * s, ('#3a58dc', '#4a68e8')[k % 2])
    out += path(smooth(tf([(-12, 0), (-19, -14), (-14, -32), (0, -36), (14, -32), (19, -14), (12, 0), (0, 4)], x, y, 0, s)), fill='#8a9a6a', stroke=INK, sw=1)
    for r in range(3):
        for k in range(-2, 3):
            out += path(smooth(tf([(-4.5, 0), (0, -8), (4.5, 0)], x + k * 7 * s, y - (6 + r * 9) * s, 0, s), False), stroke='#3a2a1a', sw=1)
    return out


def cya_plant(x, y, s=1):
    out = ''
    for (dx, h) in ((-44, 155), (2, 200), (46, 150)):
        out += curve([(x, y), (x + dx * 0.4 * s, y - h * 0.5 * s), (x + dx * s, y - h * s)], '#9aa88a', 2 * s)
        for k in range(5):
            t = 0.12 + k * 0.15
            out += leaf(x + dx * t ** 1.3 * s, y - h * t * s, (-1) ** k * 0.6, 0.6 * s, 70, 4, 'lineal', color='#9ab08a', vein='media', pairs=0, petiole=0, sw=0.7)
        out += cya_side(x + dx * s, y - h * s, 0.55 * s)
    return out


def blauet():
    return pack(
        hoja=(''.join(leaf(150, 270, a, 1.35, 130, 6, 'lineal', color='#9ab08a', vein='media', pairs=0, petiole=0, sw=0.9) for a in (-0.5, -0.17, 0.17, 0.5)) + T(290, 'finas y GRISES, con pelusa', 10.5), 'Hoja', 'Fina y gris', 'Hojas estrechas, grises, con pelusa blanca.'),
        flor=(cya_head(150, 166, 1.55) + T(282, 'solo los PÉTALOS', 11, 150, True), 'Flor', 'Azul intenso', 'Trompetitas azules recortadas alrededor de un centro violeta.'),
        tallo=(cya_plant(150, 288, 1.12), 'Planta', 'Fina y ramificada', 'Planta fina de 30 a 80 cm, de campos de cereal.'),
        raiz=(root_panel('pivotante', '#c8b48a', W=7, base=cya_plant(150, 112, 0.32), labels=((150, 175, 206, 256, 'planta de un año'),)), 'Raíz', 'Fina', 'Raíz fina. Vive un año y se siembra sola.'),
        fruto=(cya_side(96, 230, 1.7) + ''.join(ellipse(200 + (k % 2) * 34, 140 + (k // 2) * 40, 6, 12, 0.1, fill='#c8c0b0', stroke=INK, sw=0.8) + ''.join(line(200 + (k % 2) * 34, 129 + (k // 2) * 40, 200 + (k % 2) * 34 + j * 3, 118 + (k // 2) * 40, stroke='#b88a4a', sw=1) for j in (-2, -1, 0, 1, 2)) for k in range(4)) + T(262, 'escamas de borde oscuro', 10.5, 96) + T(262, 'semilla con cepillo', 10.5, 220), 'Fruto', 'Con cepillo', 'Bajo la flor, escamas de borde oscuro. La semilla lleva un cepillito corto.'),
        evitar=(ev(cya_plant(150, 288, 1.0), 'trompetitas; hoja GRIS', 'Aciano', 'solo pétalos', aconite_plant(150, 288, 1.0), 'CASCO; hoja en mano', 'Acónito', 'Aconitum: MORTAL', 'Qué evitar: otras flores azules'),
                ['Otra azul tóxica de sembrado es la espuela de caballero: lleva un espolón detrás de la flor.', 'Nada de lavados caseros de ojos. Ojo rojo con dolor o mala visión: urgencias.']))


def agr_flower(x, y, r=50, col='#d060a8'):
    out = ''
    for k in range(5):
        out += path(smooth(tf([(-r * 0.07, 0), (-r * 0.06, -r * 0.8), (0, -r * 1.42), (r * 0.06, -r * 0.8), (r * 0.07, 0)], x, y, 0.628 + k * 1.2566)), fill='#6a8a4a', stroke=INK, sw=0.7)
    out += radial_flower(x, y, r, 5, col, 'escotado', center='#f4e0ec', cr=r * 0.16, sw=0.9)
    for k in range(5):
        for v in (-0.12, 0, 0.12):
            a = k * 1.2566 + v
            out += line(x + r * 0.25 * math.sin(a), y - r * 0.25 * math.cos(a), x + r * 0.72 * math.sin(a), y - r * 0.72 * math.cos(a), stroke='#7a1a5a', sw=max(0.6, r * 0.014), extra=f'stroke-dasharray="{f(r * 0.08)} {f(r * 0.05)}"')
    return out


def agr_seed(x, y, r=12):
    out = path(smooth([(x - r, y + r * 0.2), (x - r * 0.7, y - r * 0.8), (x + r * 0.3, y - r), (x + r, y - r * 0.2), (x + r * 0.7, y + r * 0.8), (x - r * 0.4, y + r * 0.9)]), fill='#2a2228', stroke=INK, sw=1)
    for k in range(14):
        a = k * 2.4
        rr = r * 0.8 * math.sqrt((k + 0.5) / 14)
        out += circle(x + rr * math.cos(a), y + rr * math.sin(a), r * 0.1, fill='#6a5a64', stroke='none')
    return out


def agr_plant(x, y, s=1):
    out = ''
    for (dx, h) in ((-42, 158), (4, 198), (46, 152)):
        out += curve([(x, y), (x + dx * 0.4 * s, y - h * 0.5 * s), (x + dx * s, y - h * s)], '#8aa07a', 2.2 * s)
        for k in range(3):
            t = 0.2 + k * 0.22
            for sd in (-1, 1):
                out += leaf(x + dx * t ** 1.3 * s, y - h * t * s, sd * 0.6, 0.6 * s, 70, 4.5, 'lineal', color='#8aa88a', vein='media', pairs=0, petiole=0, sw=0.7)
        out += agr_flower(x + dx * s, y - h * s, 17 * s)
    return out


def niella():
    cap = path(smooth([(112, 214), (106, 168), (120, 124), (150, 112), (180, 124), (194, 168), (188, 214), (150, 226)]), fill='#c8b88a', stroke=INK, sw=1.2) + ''.join(line(116 + k * 8.5, 218, 120 + k * 7.6, 124, stroke='#9a885a', sw=1) for k in range(9)) + ''.join(path(smooth([(126 + k * 12, 122), (122 + k * 14, 92), (116 + k * 17, 66)], False), stroke='#8a9a5a', sw=3) for k in range(5))
    return pack(
        hoja=(''.join(leaf(150, 270, a, 1.35, 130, 6, 'lineal', color='#8aa88a', vein='media', pairs=0, petiole=0, sw=0.9) for a in (-0.35, 0.35)) + ''.join(leaf(150, 210, a, 1.0, 120, 6, 'lineal', color='#8aa88a', vein='media', pairs=0, petiole=0, sw=0.9) for a in (-0.7, 0.7)) + T(290, 'finas, de DOS en dos, con pelo', 10.5), 'Hoja', 'Fina y peluda', 'Hojas estrechas de dos en dos, con pelos blancos.'),
        flor=(agr_flower(150, 168, 62) + T(284, 'puntas verdes MÁS LARGAS', 11, 150, True), 'Flor', 'Rosa, con cinco lanzas', 'Cinco pétalos rosas con rayitas y cinco puntas verdes que sobresalen.'),
        tallo=(agr_plant(150, 288, 1.1), 'Planta', 'Alta y fina', 'Planta de 40 a 90 cm entre el cereal.'),
        raiz=(root_panel('pivotante', '#c8b48a', W=8, base=agr_plant(150, 112, 0.32), labels=((150, 175, 206, 256, 'planta de un año'),)), 'Raíz', 'Fina', 'Raíz fina. Vive un año.'),
        fruto=(cap + ''.join(agr_seed(230 + (k % 2) * 32, 120 + (k // 2) * 32, 11) for k in range(6)) + T(256, 'semillas negras con BULTITOS', 10.5) + T(274, 'TÓXICAS y sin olor', 11, 150, True, DANG), 'Fruto', 'Semillas tóxicas', 'Cápsula con semillas negras de bultitos, sin olor. Son la parte más tóxica.'),
        evitar=(ev(agr_flower(150, 130, 34) + agr_seed(120, 240, 20) + agr_seed(180, 240, 20), 'redonda, BULTITOS, sin olor', 'Neguilla (niella)', 'TÓXICA', nig_flower(150, 130, 40) + nig_seed(120, 240, 1.9) + nig_seed(180, 240, 1.9, 0.5), 'TRES esquinas; a orégano', 'Ajenuz', 'la especia', 'Dos «neguillas»', False, True, True),
                ['A las dos las llaman «neguilla». Compra la especia envasada: Nigella sativa.', 'Alguien ha comido semillas de niella: 91 562 04 20. Mucho sueño o respiración lenta: 112.']))


def dam_cap(x, y, s=1, col='#b8c890'):
    out = ''
    for k in range(-2, 3):
        out += path(smooth(tf([(k * 5, -78), (k * 13, -100), (k * 20, -116)], x, y, 0, s), False), stroke='#7a8a4a', sw=2.6 * s)
    out += path(smooth(tf([(0, 0), (-34, -10), (-42, -40), (-28, -72), (0, -82), (28, -72), (42, -40), (34, -10)], x, y, 0, s)), fill=col, stroke=INK, sw=1.2)
    for k in (-2, -1, 0, 1, 2):
        out += path(smooth(tf([(k * 4, -2), (k * 17, -40), (k * 5, -80)], x, y, 0, s), False), stroke='#9a5a5a', sw=3.4 * s)
    return out


def aranyes():
    coll = ''
    for k in range(9):
        a = -1.6 + k * 0.4
        coll += line(150, 214, *at((0, -96), 150, 214, a, 1), stroke='#6a9a4a', sw=1.3) + ''.join(line(*at((0, -96 * t), 150, 214, a, 1), *at((sd * 13, -96 * t - 15), 150, 214, a, 1), stroke='#6a9a4a', sw=1) for t in (0.5, 0.75) for sd in (-1, 1))
    return pack(
        hoja=(nig_leaf(150, 276, 0, 2.9, '#6a9a4a') + T(66, 'HILOS sin olor', 10.5, 226), 'Hoja', 'En hilos', 'Hojas partidas en hilos finos, sin olor a anís.'),
        flor=(nig_flower(150, 164, 62, True, '#6a8ae0') + T(284, 'metida en un COLLAR de hilos', 11, 150, True), 'Flor', 'En una nube verde', 'Flor azul metida en un collar de hilos verdes.'),
        tallo=(nig_plant(150, 288, 1.0, True, '#6a8ae0'), 'Planta', 'Fina y ligera', 'Planta de 20 a 50 cm, de cunetas y jardines.'),
        raiz=(root_panel('pivotante', '#d8c8a0', W=6, base=nig_leaf(150, 110, -0.4, 0.8, '#6a9a4a') + nig_leaf(150, 110, 0.4, 0.8, '#6a9a4a'), labels=((150, 165, 206, 256, 'no se trasplanta'),)), 'Raíz', 'Fina', 'Raíz fina que no aguanta el trasplante.'),
        fruto=(line(150, 292, 150, 214, stroke='#8aa860', sw=4) + coll + dam_cap(150, 214, 1.15) + T(284, 'GLOBO con rayas', 10.5, 226), 'Fruto', 'Un globo', 'Fruto hinchado como un globo, con rayas granates y cuernos. Bonito en ramos secos.'),
        evitar=(ev(nig_plant(150, 290, 0.95, True, '#6a8ae0'), 'COLLAR de hilos verdes', 'Arañuela', 'no se come', nig_plant(150, 290, 0.95), 'SIN collar', 'Ajenuz', 'la especia', 'Arañuela y ajenuz', False, True, True),
                ['No guardes sus semillas en la cocina: parecen ajenuz o sésamo negro.', 'Una cucharada de semillas comida por error: 91 562 04 20.']))


SPECS = {'blauet': blauet, 'niella': niella, 'aranyes': aranyes}
