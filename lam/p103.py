from h6 import *
from p31 import bryonia_vine


# ------------------------------------------------------------ MARXÍVOL
def hel_leaf(x, y, a=0, s=1, color='#2f5f32', n=9):
    out = line(x, y, *at((0, 50), x, y, a, s), stroke='#7a9a5a', sw=3 * s)
    for k in range(n):
        an = -1.9 + 3.8 * k / (n - 1)
        out += leaf(x, y, a + an, s * (1 - 0.13 * abs(an)), 92, 9, 'lanceolada', 'aserrado', teeth=9, tooth=2, color=color, vein='media', pairs=0, petiole=0, sw=0.9)
    return out


def hel_bell(x, y, s=1, a=math.pi):
    pts = [(-8, 0), (8, 0), (24, -20), (27, -44), (21, -54), (0, -50), (-21, -54), (-27, -44), (-24, -20)]
    out = path(smooth(tf(pts, x, y, a, s)), fill='#c4dc80', stroke=INK, sw=1)
    out += path(smooth(tf([(-23, -50), (0, -46), (23, -50)], x, y, a, s), False), stroke='#8a2a4a', sw=4 * s)
    for u in (-10, 0, 10):
        out += line(*at((u * 0.4, -3), x, y, a, s), *at((u, -44), x, y, a, s), stroke='#8aa850', sw=0.9 * s)
    return out


def hel_plant(x, y, s=1):
    out = line(x, y, x, y - 130 * s, stroke='#8aa060', sw=5 * s)
    for (h, a) in ((18, -1.1), (30, 1.1), (56, -0.9), (66, 0.9)):
        b = at((0, -36), x, y - h * s, a, s)
        out += hel_leaf(b[0], b[1], a, 0.6 * s)
    for (dx, h) in ((-40, 158), (-14, 186), (16, 182), (42, 152), (0, 150)):
        out += curve([(x, y - 120 * s), (x + dx * 0.7 * s, y - h * s), (x + dx * s, y - (h - 8) * s)], '#a8c070', 2 * s) + hel_bell(x + dx * s, y - (h - 6) * s, 0.42 * s)
    return out


def peony(x, y, s=1):
    out = line(x, y, x, y - 150 * s, stroke='#a85a4a', sw=4 * s)
    for (h, a) in ((30, -1.0), (52, 1.0), (86, -0.85), (100, 0.85)):
        b = at((0, -26), x, y - h * s, a, s)
        out += line(x, y - h * s, b[0], b[1], stroke='#a85a4a', sw=1.6 * s)
        for an in (-0.9, 0, 0.9):
            out += leaf(b[0], b[1], a + an, 0.62 * s, 80, 19, 'eliptica', color='#4f8a4a', pairs=4, petiole=2, sw=0.8)
    for r, c in ((38, '#d8487a'), (28, '#e06a94')):
        out += radial_flower(x, y - 172 * s, r * s, 8, c, 'ancho', center='#f0c840', cr=9 * s, sw=0.8)
    return out


def marxivol():
    fr = ''
    for (dx, a) in ((-24, -0.22), (0, 0), (24, 0.22)):
        fr += path(smooth(tf([(-12, 0), (12, 0), (15, -46), (7, -84), (12, -104), (0, -90), (-9, -82), (-15, -46)], 150 + dx, 226, a)), fill='#b8b070', stroke=INK, sw=1)
    return pack(
        hoja=(hel_leaf(150, 210, 0, 1.55) + T(66, '7–11 tiras dentadas', 10.5, 226), 'Hoja', 'Mano de tiras estrechas', 'Hojas verde muy oscuro, como una mano abierta con 7 a 11 tiras estrechas y dentadas.'),
        flor=(line(150, 60, 150, 96, stroke='#a8c070', sw=4) + hel_bell(150, 96, 2.6) + T(276, 'campana VERDE, borde granate', 10.5), 'Flor', 'Florece en invierno', 'Campanas verde claro que cuelgan, a menudo con el borde granate, de diciembre a abril.'),
        tallo=(hel_plant(150, 285, 1.0), 'Planta', 'Verde todo el invierno', 'Mata de 30 a 80 cm, siempre verde. Huele mal al frotarla.'),
        raiz=(root_panel('rizoma', '#3a2e28', base=shoot_base(150, 135, '#8aa060', 70), labels=((150, 142, 206, 256, 'negra; lo más tóxico'),)), 'Raíz', 'Rizoma negro', 'Rizoma negro y corto. Con las semillas, es lo más tóxico.'),
        fruto=(fr + T(258, '3 vainas hinchadas con pico', 10.5), 'Fruto', 'Tres vainas', 'Tres vainas hinchadas acabadas en pico, con semillas negras que se llevan las hormigas.'),
        evitar=(ev(peony(150, 288, 0.95), 'flor ROSA, hoja ancha; mayo', 'Peonía', 'solo ornamental', hel_plant(150, 288, 0.95), 'campanas VERDES; en invierno', 'Eléboro', 'Helleborus: muy tóxico', 'Peonía y eléboro, tóxico'),
                ['Tragar cualquier trozo: 91 562 04 20. Pulso raro, desmayo o vómitos que no paran: 112.', 'La savia fresca hace ampollas: guantes al podarlo.']))


# ------------------------------------------------------------ RANUNCLE
def but_leaf(x, y, a=0, s=1, color='#4f8f42'):
    out = line(x, y, *at((0, 46), x, y, a, s), stroke='#7a9a5a', sw=2.2 * s)
    for an in (-1.25, 0, 1.25):
        for d in (-0.32, 0, 0.32):
            out += leaf(x, y, a + an + d, s * (1 if d == 0 else 0.86), 66, 13, 'obovada', 'dentado', teeth=3, tooth=7, color=color, vein='media', pairs=0, petiole=0, sw=0.8)
    return out


def but_flower(x, y, r=40, shine=True):
    out = radial_flower(x, y, r, 5, '#f8dc18', 'ancho', center='#a8c040', cr=r * 0.17, sw=0.9)
    for k in range(5):
        a = 2 * math.pi * k / 5
        p = at((0, -r * 0.68), x, y, a)
        out += ellipse(p[0], p[1], r * 0.2, r * 0.09, a, fill='#fffbd0', stroke='none') if shine else ''
    for k in range(22):
        a = 2 * math.pi * k / 22
        q = r * (0.3 + 0.06 * (k % 2))
        out += line(x + r * 0.17 * math.cos(a), y + r * 0.17 * math.sin(a), x + q * math.cos(a), y + q * math.sin(a), stroke='#d8a810', sw=max(0.6, r * 0.022)) + circle(x + q * math.cos(a), y + q * math.sin(a), max(1, r * 0.035), fill='#e8b010', stroke='none')
    return out


def but_plant(x, y, s=1):
    out = ''
    for (dx, a) in ((-46, -0.9), (46, 0.9), (0, 0.1)):
        b = at((0, -60), x, y, a, s)
        out += curve([(x, y), b], '#7a9a5a', 2 * s) + but_leaf(b[0], b[1], a, 0.62 * s)
    for (dx, h) in ((-36, 160), (6, 195), (44, 155)):
        out += curve([(x, y), (x + dx * 0.4 * s, y - h * 0.6 * s), (x + dx * s, y - h * s)], '#7a9a5a', 2 * s) + but_flower(x + dx * s, y - h * s, 20 * s)
    return out


def potentilla(x, y, s=1):
    out = curve([(x - 95 * s, y), (x, y - 8 * s), (x + 95 * s, y)], '#a86a4a', 2.4 * s)
    for (dx, h) in ((-62, 70), (0, 96), (60, 74)):
        out += line(x + dx * s, y - 4 * s, x + dx * s, y - h * s, stroke='#8a9a5a', sw=1.8 * s)
        for k in range(5):
            out += leaf(x + dx * s, y - h * s, -1.7 + k * 0.85, 0.62 * s, 50, 13, 'obovada', 'aserrado', teeth=6, tooth=4, color='#5f9a4a', vein='media', pairs=0, petiole=0, sw=0.7)
    for (dx, h) in ((-30, 130), (32, 136)):
        out += line(x + dx * s, y - 6 * s, x + dx * s, y - h * s, stroke='#8a9a5a', sw=1.4 * s) + radial_flower(x + dx * s, y - h * s, 17 * s, 5, '#f4dc50', 'escotado', center='#e0c030', cr=4 * s, sw=0.7)
    return out


def ranuncle():
    fr = line(110, 290, 110, 186, stroke='#7a9a5a', sw=4)
    for k in range(26):
        a, q = k * 2.4, 34 * math.sqrt((k + 1) / 26)
        fr += ellipse(110 + q * math.cos(a), 156 + q * math.sin(a), 9, 7, a, fill='#a8b860', stroke=INK, sw=0.7)
    fr += path(smooth([(210, 190), (200, 160), (214, 132), (236, 130), (232, 150), (238, 176), (226, 194)]), fill='#a8b860', stroke=INK, sw=1.1) + curve([(216, 132), (208, 120), (212, 112)], '#7a8a40', 3) + T(224, 'con un PICO', 10.5, 222)
    return pack(
        hoja=(but_leaf(150, 212, 0, 1.6) + T(66, '3 partes recortadas', 10.5, 226), 'Hoja', 'En tres partes', 'Hojas divididas en tres partes, cada una recortada, a veces con manchas claras.'),
        flor=(but_flower(150, 172, 86) + T(284, 'pétalos BARNIZADOS'), 'Flor', 'Amarillo brillante', 'Cinco pétalos amarillos tan brillantes que parecen barnizados, con muchos estambres.'),
        tallo=(but_plant(150, 285, 1.05), 'Planta', 'De 15 a 80 cm', 'De 15 a 80 cm. El que se arrastra (R. repens) enraíza en cada nudo.'),
        raiz=(root_panel('estolon', '#d8c8a0', W=6, base=but_leaf(150, 88, 0, 0.5), labels=((180, 142, 210, 250, 'rebrota de cada trozo'),)), 'Raíz', 'Rebrota', 'En el huerto, saca todos los trozos: cada nudo da otra planta. Con guantes.'),
        fruto=(fr, 'Fruto', 'Bolita de picos', 'Bolita de frutitos verdes, cada uno con un pico.'),
        evitar=(ev(potentilla(150, 275, 1.0), '5 folíolos; amarillo MATE', 'Potentilla', 'Potentilla reptans', but_plant(150, 288, 1.0), 'amarillo BARNIZADO', 'Ranúnculo', 'Ranunculus: quema', 'Qué evitar: ranúnculo fresco'),
                ['Nada de cataplasmas «para el reuma» ni para verrugas: hace quemaduras profundas.', 'Mordisco: enjuaga y agua a sorbos. Si lo ha tragado: 91 562 04 20. Lengua hinchada: 112.']))


# ------------------------------------------------------------ VIDALBA
def vid_leaf(x, y, a=0, s=1):
    out = line(x, y, *at((0, -92), x, y, a, s), stroke='#8a9a5a', sw=2.4 * s)
    for (h, sd) in ((34, -1), (34, 1), (70, -1), (70, 1)):
        b = at((0, -h), x, y, a, s)
        c = at((0, -14), b[0], b[1], a + sd * 1.15, s)
        out += line(b[0], b[1], c[0], c[1], stroke='#8a9a5a', sw=1.4 * s) + leaf(c[0], c[1], a + sd * 1.0, s, 44, 14, 'aovada-ancha', 'dentado', teeth=3, tooth=3, color='#6a9f4a', pairs=3, petiole=1, sw=0.8)
    t = at((0, -92), x, y, a, s)
    return out + leaf(t[0], t[1], a, s, 48, 15, 'aovada-ancha', 'dentado', teeth=3, tooth=3, color='#6a9f4a', pairs=3, petiole=2, sw=0.8)


def vid_flower(x, y, r=20):
    out = radial_flower(x, y, r, 4, '#f6f4e4', 'oval', center='#d8e0a8', cr=r * 0.1, sw=0.8)
    for k in range(20):
        a = 2 * math.pi * k / 20
        out += line(x, y, x + r * 0.62 * math.cos(a), y + r * 0.62 * math.sin(a), stroke='#d8d8a8', sw=max(0.7, r * 0.05)) + circle(x + r * 0.64 * math.cos(a), y + r * 0.64 * math.sin(a), max(0.8, r * 0.05), fill='#e8e0a0', stroke='none')
    return out


def plume(x, y, r=30):
    out = ''
    for k in range(16):
        a = 2 * math.pi * k / 16
        pts = [(x + r * 0.15 * math.cos(a), y + r * 0.15 * math.sin(a)), (x + r * 0.6 * math.cos(a + 0.12), y + r * 0.6 * math.sin(a + 0.12)), (x + r * math.cos(a + 0.45), y + r * math.sin(a + 0.45))]
        out += curve(pts, '#8a8a86', max(1.6, r * 0.075)) + curve(pts, '#e4e4e0', max(0.9, r * 0.045))
    return out + ''.join(ellipse(x + r * 0.14 * math.cos(k), y + r * 0.14 * math.sin(k), r * 0.09, r * 0.06, k, fill='#8a5a3a', stroke=INK, sw=0.5) for k in range(6))


def vid_vine(x, y, s=1):
    out = curve([(x - 30 * s, y), (x + 14 * s, y - 80 * s), (x - 8 * s, y - 150 * s), (x + 20 * s, y - 215 * s)], '#8a7a5a', 4 * s)
    for (dx, h, a) in ((0, 50, -1.15), (8, 66, 1.15), (0, 128, -1.1), (-4, 140, 1.1)):
        out += vid_leaf(x + dx * s, y - h * s, a, 0.66 * s)
    for (dx, h) in ((-26, 196), (6, 214), (36, 196), (54, 176)):
        out += plume(x + dx * s, y - h * s, 17 * s)
    return out


def vidalba():
    basket = path(smooth([(60, 180), (76, 262), (224, 262), (240, 180)], k=0.2), fill='#c8a878', stroke=INK, sw=1.4)
    for r in range(6):
        basket += curve([(63 + r * 2.6, 188 + r * 13), (150, 194 + r * 13), (237 - r * 2.6, 188 + r * 13)], '#8a6a40', 2)
    basket += curve([(70, 180), (90, 96), (150, 76), (210, 96), (230, 180)], '#a88850', 8) + T(286, 'tallos SECOS de más de un año', 10.5)
    return pack(
        hoja=(vid_leaf(150, 278, 0, 1.65) + T(66, '5 folíolos', 10.5, 230), 'Hoja', 'De cinco folíolos', 'Hojas de dos en dos con cinco folíolos. Se agarra enrollando los rabillos: no tiene zarcillos.'),
        flor=(vid_flower(150, 166, 80) + T(276, '4 piezas crema y muchos estambres', 10.5), 'Flor', 'Crema, con pelusa', 'Florecitas blanco crema con muchos estambres, en ramos, en verano.'),
        tallo=stem('estriado', '#9a8a68', 'opuestas', 'con SURCOS hondos', False, 'Tallo', 'Liana leñosa', 'Liana leñosa de hasta 20 metros, con surcos hondos y corteza que se deshilacha.', ribs=6, woody=True),
        raiz=(basket, 'Para qué sirve', 'Cestería', 'Los tallos secos, flexibles y largos, se usaban para cestas y atados. Trabájalos secos y con guantes.'),
        fruto=(plume(150, 165, 80) + T(276, 'PLUMAS plateadas todo el invierno', 10.5), 'Fruto', 'Bola de plumas', 'Bolas de plumas plateadas que aguantan en los setos todo el invierno.'),
        evitar=(ev(vid_vine(150, 290, 0.95), 'SIN zarcillos; hoja partida', 'Clemátide', 'Clematis: quema', bryonia_vine(150, 285, 1.0), 'ZARCILLOS; hoja de mano', 'Nueza', 'Bryonia: muy tóxica', 'Qué evitar: comer sus brotes', True, False, True),
                ['En algunos sitios se comían sus brotes hervidos: no lo recomendamos. Quema, y se confunde con la nueza.', 'Tragada fresca: 91 562 04 20. Savia en el ojo: 15 minutos de agua y a urgencias.']))


SPECS = {'marxivol': marxivol, 'ranuncle': ranuncle, 'vidalba': vidalba}
