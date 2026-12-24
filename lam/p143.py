from h6 import *
from p25 import grape_bunch, conker, tendril
from p129 import gm_vine
from p136 import pok_plant


def mk_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 92, 36, 'ovada', 'aserrado', teeth=22, tooth=1.8, color='#4f8f42', pairs=6, petiole=0, sw=0.9, waxy=True) + line(x, y, *at((0, 26), x, y, a, s), stroke='#b83a4a', sw=3 * s)


def mk_fruit(x, y, s=1, cut=False):
    if cut:
        out = circle(x, y, 17 * s, fill='#7aa83a', stroke=INK, sw=1) + circle(x, y, 14.6 * s, fill='#a8cc5a', stroke='none') + circle(x, y, 5 * s, fill='#f0f4d8', stroke='none')
        for k in range(18):
            a = k * 0.349
            out += line(x + 5 * s * math.cos(a), y + 5 * s * math.sin(a), x + 13 * s * math.cos(a), y + 13 * s * math.sin(a), stroke='#d8eca8', sw=0.8 * s) + ellipse(x + 8 * s * math.cos(a), y + 8 * s * math.sin(a), 1.5 * s, 0.9 * s, a, fill='#22201e', stroke='none')
        return out
    return ellipse(x, y, 13 * s, 17 * s, 0, fill='#7aa83a', stroke=INK, sw=1) + ellipse(x - 4 * s, y - 6 * s, 2.2 * s, 5 * s, 0.2, fill='#d8eca8', stroke='none') + line(x, y - 16 * s, x, y - 26 * s, stroke='#a83a4a', sw=1.8 * s)


def mk_vine(x, y, s=1):
    out = line(x - 66 * s, y - 196 * s, x + 66 * s, y - 196 * s, stroke='#a8845a', sw=7 * s) + line(x + 56 * s, y, x + 56 * s, y - 196 * s, stroke='#a8845a', sw=6 * s)
    out += path(smooth([(x - 30 * s, y), (x - 24 * s, y - 100 * s), (x - 30 * s, y - 190 * s), (x + 10 * s, y - 206 * s), (x + 58 * s, y - 200 * s)], False), stroke='#9a6a5a', sw=4 * s)
    for (dx, h, a) in ((-44, 90, -1.2), (-10, 130, 1.0), (-52, 160, -0.9), (-20, 212, -0.3), (18, 216, 0.3), (48, 206, 0.8), (6, 176, 2.2)):
        out += mk_leaf(x + dx * s, y - h * s, a, 0.44 * s)
    for (dx, h) in ((-12, 160), (4, 150), (20, 164), (32, 148), (-4, 132), (18, 130)):
        out += mk_fruit(x + dx * s, y - h * s, 0.62 * s)
    return out


def kiwi_mini():
    fl = radial_flower(100, 160, 52, 5, '#ffffff', 'ancho', center='#d8e0b0', cr=8, sw=1) + ''.join(line(100, 160, 100 + 26 * math.cos(k * 0.449), 160 + 26 * math.sin(k * 0.449), stroke='#d8d8c0', sw=0.9) + circle(100 + 26 * math.cos(k * 0.449), 160 + 26 * math.sin(k * 0.449), 3, fill='#22201e', stroke='none') for k in range(14))
    fl += radial_flower(214, 160, 52, 5, '#ffffff', 'ancho', center='#c8dc90', cr=13, sw=1) + ''.join(line(214, 160, 214 + 16 * math.cos(k * 0.785), 160 + 16 * math.sin(k * 0.785), stroke='#ffffff', sw=2.6) for k in range(8)) + T(234, 'MACHO', 11.5, 100, True) + T(234, 'HEMBRA', 11.5, 214, True) + T(262, 'hacen falta las dos', 10.5)
    cat = path(smooth([(58, 262), (62, 206), (84, 176), (118, 172), (142, 196), (150, 262)]), fill='#8a8a88', stroke=INK, sw=1.2) + circle(100, 146, 32, fill='#8a8a88', stroke=INK, sw=1.2) + path(poly([(72, 132), (72, 98), (94, 118)]), fill='#8a8a88', stroke=INK, sw=1.1) + path(poly([(128, 132), (128, 98), (106, 118)]), fill='#8a8a88', stroke=INK, sw=1.1) + circle(88, 144, 4, fill='#c8e05a', stroke=INK, sw=1) + circle(112, 144, 4, fill='#c8e05a', stroke=INK, sw=1) + path(poly([(97, 154), (103, 154), (100, 158)]), fill='#e08a8a', stroke=INK, sw=0.6)
    cat += line(218, 268, 218, 92, stroke='#9a6a5a', sw=11) + ''.join(line(202, 268 - k * 14, 234, 254 - k * 14, stroke='#8a8a88', sw=1.2) + line(234, 268 - k * 14, 202, 254 - k * 14, stroke='#8a8a88', sw=1.2) for k in range(9)) + T(290, 'MALLA contra los gatos', 11.5, 150, True)
    return pack(
        hoja=(mk_leaf(150, 236, 0, 1.75) + T(290, 'rabillo ROJIZO', 11, 222, True), 'Hoja', 'Rabillo rojizo', 'Hojas ovaladas y brillantes con el rabillo rojizo.'),
        flor=(fl, 'Flor', 'Macho y hembra', 'Hay plantas macho, de anteras negras, y plantas hembra. Hacen falta las dos.'),
        tallo=(mk_vine(150, 290, 1.05), 'Planta', 'Necesita pérgola', 'Trepadora muy fuerte: pide una pérgola robusta.'),
        raiz=(cat, 'Truco', 'Le gusta a los gatos', 'A los gatos les encanta y muerden el tronco. Rodéalo con malla.'),
        fruto=(mk_fruit(92, 172, 3.2) + mk_fruit(210, 172, 3.2, True) + T(268, 'SIN pelo: se come con piel', 11.5, 150, True), 'Fruto', 'Liso, como una uva', 'Fruto verde sin pelo, del tamaño de una uva gorda. Se come con piel.'),
        evitar=(ev(mk_vine(150, 290, 0.92), 'VERDE; estrella de pipas', 'Minikiwi', 'Actinidia arguta', gm_vine(150, 288, 0.98), 'bolas ROJAS', 'Gatmaimó (nueza negra)', 'TÓXICO', 'Qué evitar: gatmaimó'),
                ['Alergia al kiwi: no lo pruebes. Labios hinchados o ahogo: 112.', 'Bolas rojas de una trepadora de seto: no se comen. 91 562 04 20.']))


def mac_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 104, 17, 'oblanceolada', 'espinoso', teeth=7, tooth=2.6, color='#3f7a3a', pairs=7, petiole=5, sw=0.9, waxy=True)


def mac_nut(x, y, r=20, state='shell'):
    if state == 'husk':
        return line(x, y - r, x, y - r * 1.5, stroke='#6a8a3a', sw=r * 0.12) + circle(x, y, r * 1.16, fill='#6f9f48', stroke=INK, sw=1.1) + path(smooth([(x, y - r * 1.1), (x + r * 0.22, y - r * 0.2), (x, y + r * 1.08)], False), stroke='#3f5f28', sw=1.8)
    out = circle(x, y, r, fill='#a86a34', stroke=INK, sw=1.1)
    if state == 'cut':
        return out + circle(x, y, r * 0.78, fill='#f8f0d8', stroke='#6a3a1a', sw=1.2)
    return out + ellipse(x - r * 0.35, y - r * 0.35, r * 0.18, r * 0.28, 0.5, fill='#d8a878', stroke='none') + ''.join(circle(x + r * 0.7 * math.sqrt((k + 0.5) / 12) * math.cos(k * 2.4), y + r * 0.7 * math.sqrt((k + 0.5) / 12) * math.sin(k * 2.4), r * 0.035, fill='#6a3a1a', stroke='none') for k in range(12)) + circle(x, y + r * 0.86, r * 0.07, fill='#f8f0d8', stroke='none')


def macadamia():
    dog = (path(smooth([(70, 226), (64, 176), (92, 158), (170, 162), (196, 150), (206, 126), (236, 128), (256, 146), (246, 160), (222, 166), (214, 200), (208, 226), (196, 226), (192, 196), (110, 204), (104, 230), (74, 236), (72, 226)]), fill='#c89a62', stroke=INK, sw=1.3)
           + path(smooth([(206, 128), (196, 146), (202, 162), (214, 148)]), fill='#9a6a3a', stroke=INK, sw=1) + path(poly([(222, 140), (234, 140)], False), stroke=INK, sw=2) + circle(254, 147, 4, fill=INK, stroke='none'))
    fl = line(150, 56, 150, 288, stroke='#a8b878', sw=3.4)
    for k in range(23):
        for sd in (-1, 1):
            w = 26 - k * 0.5
            yy = 74 + k * 9
            fl += line(150, yy, 150 + sd * w, yy + 5, stroke='#d8c8a0', sw=1.2) + ellipse(150 + sd * w, yy + 5, 6.4, 4, sd * 0.4, fill='#f8f0dc', stroke=INK, sw=0.6) + line(150 + sd * (w + 5), yy + 5, 150 + sd * (w + 15), yy + 2, stroke='#e8d8b0', sw=1)
    tree = line(150, 290, 150, 190, stroke='#8a7a68', sw=13)
    for k in range(90):
        q = math.sqrt(((k * 13) % 90 + 0.5) / 90)
        tree += leaf(150 + 92 * q * math.cos(k * 2.4), 148 + 78 * q * math.sin(k * 2.4), k * 1.7, 0.5, 60, 10, 'oblanceolada', color=('#3f7a3a', '#4f8a42', '#2f6a30')[k % 3], sw=0.6, petiole=2)
    tree += ''.join(mac_nut(150 + 74 * math.sqrt((k + 0.6) / 10) * math.cos(k * 2.4 + 1), 152 + 58 * math.sqrt((k + 0.6) / 10) * math.sin(k * 2.4 + 1), 7, 'husk') for k in range(10))
    return pack(
        hoja=(''.join(mac_leaf(150, 262, a, 1.45) for a in (-0.75, 0.75, 0)) + T(290, 'de TRES en tres', 11.5, 226, True), 'Hoja', 'De tres en tres', 'Hojas duras y brillantes, de tres en tres.'),
        flor=(fl, 'Flor', 'Racimo colgante', 'Racimos colgantes de florecitas crema, en marzo y abril.'),
        tallo=(tree, 'Planta', 'Árbol grande', 'Árbol siempre verde de 6 a 10 metros. No sirve para maceta.'),
        raiz=(dog + ''.join(mac_nut(232 + dx, 218 - dy, 9) for (dx, dy) in ((0, 0), (20, 2), (10, 16))) + T(84, 'PERROS: no', 13, 150, True, DANG) + T(262, 'vómitos, temblor, no se tiene en pie', 10.5) + T(282, 'veterinario', 12, 150, True, DANG), 'Mascotas', 'Mala para perros', 'A los perros les da vómitos, debilidad de las patas, temblor y fiebre.'),
        fruto=(mac_nut(74, 168, 34, 'husk') + mac_nut(156, 168, 34) + mac_nut(236, 168, 34, 'cut') + T(238, 'piel verde → cáscara durísima → nuez', 10) + T(268, 'fruto seco: ALERGIA', 11.5, 150, True, DANG), 'Fruto', 'Bola perfecta', 'Bola marrón de cáscara durísima, con una nuez crema dentro.'),
        evitar=(ev(mac_nut(150, 168, 48) + T(248, 'cáscara DURÍSIMA', 11), 'sin mancha grande', 'Macadamia', 'se come', conker(150, 168, 2.7) + T(248, 'cáscara blanda', 11), 'gran MANCHA clara', 'Castaña de Indias', 'TÓXICA', 'Qué evitar: castaña de Indias'),
                ['Las bolas marrones de los parques son castañas de Indias: no se comen.', 'Alergia con ahogo o cara hinchada: 112. Perro que ha comido macadamias: veterinario.']))


def lab_leaf(x, y, a=0, s=1, under=False):
    out = line(*at((0, 40), x, y, a, s), *at((0, 0), x, y, a, s), stroke='#8a9a5a', sw=3 * s)
    ol = palmate_outline(62, 3, 0.2, teeth=6, tooth=4)
    out += path(smooth(tf(ol, x, y, a, s)), fill='#e8e4d8' if under else '#4f8a3f', stroke=INK, sw=1)
    for th in (-2.5, -1.57, -0.64):
        out += line(x, y, *at((52 * math.cos(th), 52 * math.sin(th) + 6), x, y, a, s), stroke='#b0a890' if under else '#2f5f28', sw=1.2 * s)
    return out


def lab_vine(x, y, s=1):
    out = path(smooth([(x - 60 * s, y), (x - 40 * s, y - 100 * s), (x - 46 * s, y - 190 * s), (x + 10 * s, y - 206 * s), (x + 62 * s, y - 196 * s)], False), stroke='#7a5a3a', sw=4.4 * s)
    out += lab_leaf(x - 20 * s, y - 116 * s, 0.6, 0.44 * s) + lab_leaf(x - 12 * s, y - 186 * s, -0.2, 0.46 * s, True) + lab_leaf(x + 44 * s, y - 176 * s, 0.3, 0.46 * s)
    out += tendril(x - 44 * s, y - 70 * s, 1.1 * s, 1) + tendril(x + 60 * s, y - 196 * s, 1.0 * s, 1)
    return out + grape_bunch(x + 22 * s, y - 128 * s, 1.25 * s, '#2e2450')


def raim_america():
    dog = path(smooth([(196, 262), (190, 206), (206, 178), (238, 172), (262, 192), (270, 262)]), fill='#c89a62', stroke=INK, sw=1.2) + circle(224, 146, 32, fill='#c89a62', stroke=INK, sw=1.2) + ellipse(196, 150, 9, 22, 0.2, fill='#9a6a3a', stroke=INK, sw=1) + ellipse(252, 150, 9, 22, -0.2, fill='#9a6a3a', stroke=INK, sw=1) + circle(214, 142, 3.4, fill=INK, stroke='none') + circle(234, 142, 3.4, fill=INK, stroke='none') + ellipse(224, 158, 6, 4, 0, fill=INK, stroke='none')
    kid = ellipse(78, 146, 20, 27, 0, fill='#2e2450', stroke=INK, sw=1.1) + line(78, 108, 78, 184, stroke='#c03028', sw=2.4, extra="stroke-dasharray='5 4'") + ellipse(48, 226, 10, 24, 0, fill='#8aa86a', stroke=INK, sw=1) + ellipse(72, 226, 10, 24, 0, fill='#8aa86a', stroke=INK, sw=1) + ellipse(96, 226, 10, 24, 0, fill='#8aa86a', stroke=INK, sw=1) + ellipse(120, 226, 10, 24, 0, fill='#8aa86a', stroke=INK, sw=1)
    fl = curve([(150, 290), (150, 180), (150, 76)], '#8a9a5a', 4)
    rnd = random.Random(3)
    for k in range(80):
        t = (k % 40) / 40
        w = 56 * (1 - t) + 12
        px, py = 150 + rnd.uniform(-w, w), 236 - t * 150
        fl += circle(px, py, 4.4, fill='#c8d88a', stroke='#6a8a3a', sw=0.7) + ''.join(line(px, py, px + 8 * math.cos(j * 1.26 + k), py + 8 * math.sin(j * 1.26 + k), stroke='#e8ecc0', sw=0.8) for j in range(5))
    return pack(
        hoja=(lab_leaf(86, 190, 0, 1.05) + lab_leaf(214, 190, 0, 1.05, True) + T(80, 'arriba', 10.5, 86) + T(80, 'debajo: FIELTRO', 11, 214, True), 'Hoja', 'Fieltro por debajo', 'Hojas poco recortadas, blancas y afelpadas por debajo.'),
        flor=(fl, 'Flor', 'Racimito verde', 'Racimitos de florecitas verdes y perfumadas, en mayo y junio.'),
        tallo=(lab_vine(150, 290, 1.08), 'Planta', 'Parra de patio', 'Parra muy fuerte y sana, casi sin tratamientos.'),
        raiz=(dog + kid + T(74, 'NIÑO: a lo largo', 11, 80, True, DANG) + T(74, 'PERRO: nunca', 11, 224, True, DANG) + T(284, 'atraganta · daña el riñón', 11, 150, True, DANG), 'Cuidado', 'Niños y perros', 'A niños pequeños, partida a lo largo. A los perros les daña el riñón.'),
        fruto=(grape_bunch(150, 92, 2.6, '#2e2450') + T(284, 'sabe a FRESA', 12, 150, True), 'Fruto', 'Uva que sabe a fresa', 'Uva negra muy perfumada, con la piel que se separa sola.'),
        evitar=(ev(lab_vine(150, 290, 0.95), 'ZARCILLOS; trepa', 'Uva fresa', 'Vitis labrusca', pok_plant(150, 288, 0.98), 'tallo ROJO; no trepa', 'Hierba carmín', 'MUY TÓXICA', 'Qué evitar: «uvas» sin parra'),
                ['Uvas sin zarcillos ni parra no son uvas.', 'Ha comido hierba carmín: 91 562 04 20 ya. Perro que ha comido uvas: veterinario ya.']))


SPECS = {'kiwi-mini': kiwi_mini, 'macadamia': macadamia, 'raim-america': raim_america}
