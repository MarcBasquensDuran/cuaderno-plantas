from h6 import *
from p66 import senecio_plant


def bel_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 60, 15, 'espatulada' if False else 'obovada', 'dentado', teeth=6, tooth=2, color='#6a9f48', pairs=3, petiole=6, sw=0.9)


def bel_head(x, y, r=24, pink=False):
    return composite_head(x, y, r, 24, '#ffffff' if not pink else '#f4b8c8', '#f0c020', r * 0.36, ligule_w=r * 0.09, layers=2)


def bel_plant(x, y, s=1):
    out = ''
    for (dx, h) in ((-40, 84), (6, 108), (44, 78)):
        out += curve([(x, y), (x + dx * 0.6 * s, y - h * 0.5 * s), (x + dx * s, y - h * s)], '#8aa860', 2 * s) + bel_head(x + dx * s, y - h * s, 21 * s)
    for a in (-1.5, -1.05, -0.6, 0.6, 1.05, 1.5):
        out += bel_leaf(x, y, a, 0.78 * s)
    return out


def ox_leaf(x, y, a=0, s=1, base=True):
    return leaf(x, y, a, s, 84 if base else 62, 18 if base else 9, 'obovada' if base else 'oblonga', 'dentado', teeth=7, tooth=6, color='#4f7f3f', pairs=4, petiole=24 if base else 0, sw=0.9)


def ox_plant(x, y, s=1):
    out = ''
    for a in (-1.35, 1.35):
        out += ox_leaf(x, y, a, 0.6 * s)
    for (dx, h) in ((-38, 160), (4, 200), (42, 150)):
        out += curve([(x, y), (x + dx * 0.4 * s, y - h * 0.5 * s), (x + dx * s, y - h * s)], '#6a8a4a', 2 * s)
        for k in range(3):
            t = 0.25 + k * 0.2
            out += ox_leaf(x + dx * t ** 1.3 * s, y - h * t * s, (-1) ** k * 0.8, 0.55 * s, False)
        out += composite_head(x + dx * s, y - h * s, 27 * s, 18, '#ffffff', '#f0c020', 9 * s, ligule_w=3 * s)
    return out


def cham_plant(x, y, s=1):
    out = ''
    for (dx, h) in ((-44, 130), (-14, 165), (20, 158), (48, 124)):
        out += curve([(x, y), (x + dx * 0.5 * s, y - h * 0.5 * s), (x + dx * s, y - h * s)], '#8aa860', 1.8 * s)
        for k in range(4):
            t = 0.2 + k * 0.17
            px, py = x + dx * t * s, y - h * t * s
            for sd in (-1, 1):
                e = at((0, -26), px, py, sd * 1.0, s)
                out += line(px, py, *e, stroke='#6a9a4a', sw=1 * s)
                for j in (0.35, 0.65, 0.95):
                    q = (px + (e[0] - px) * j, py + (e[1] - py) * j)
                    out += line(q[0], q[1], q[0] + 5 * s, q[1] - 6 * s, stroke='#6a9a4a', sw=0.8 * s) + line(q[0], q[1], q[0] - 5 * s, q[1] - 6 * s, stroke='#6a9a4a', sw=0.8 * s)
        out += composite_head(x + dx * s, y - h * s, 15 * s, 13, '#ffffff', '#f0c020', 6 * s, conical=True, ligule_w=2.4 * s, reflexed=True)
    return out


def margarideta():
    return pack(
        hoja=(bel_leaf(100, 236, -0.15, 2.2) + bel_leaf(202, 236, 0.15, 2.2) + T(284, 'como una cucharita', 10.5), 'Hoja', 'Como cucharita', 'Hojas en forma de cucharita, todas en una roseta pegada al suelo.'),
        flor=(line(150, 292, 150, 170, stroke='#8aa860', sw=5) + bel_head(150, 160, 74), 'Flor', 'Blanca y amarilla', 'Una flor de 2 cm en cada tallo; se cierra de noche y con lluvia.'),
        tallo=(line(110, 285, 110, 130, stroke='#8aa860', sw=5) + bel_head(110, 118, 34) + line(206, 285, 206, 168, stroke='#8aa860', sw=5) + ''.join(path(smooth(tf([(-3, 0), (-5, -26), (0, -44), (5, -26), (3, 0)], 206, 170, a)), fill='#f4c0cc', stroke=INK, sw=0.7) for a in (-0.4, -0.2, 0, 0.2, 0.4)) + T(112, 'cerrada: ROSA', 10.5, 214) + T(226, 'SIN hojas', 10.5, 158, True), 'Tallo', 'Sin hojas', 'Tallo de 5 a 12 cm sin ninguna hoja. Cerrada se ve el rosa de abajo.'),
        raiz=(root_panel('fibrosa', '#b8a078', L=90, base=bel_plant(150, 112, 0.42)), 'Raíz', 'Corta', 'Rizoma corto con raicillas; por eso resiste la siega.'),
        fruto=(line(150, 285, 150, 190, stroke='#8aa860', sw=4) + ellipse(150, 176, 24, 22, 0, fill='#c8b060', stroke=INK, sw=1) + ''.join(ellipse(80 + (k % 5) * 35, 86 + (k // 5) * 24, 4, 7, 0.3, fill='#a89058', stroke=INK, sw=0.6) for k in range(10)) + T(136, 'semillas SIN pelusa', 10.5, 226), 'Fruto', 'Sin pelusa', 'Semillitas planas, sin pelusa.'),
        evitar=(ev(bel_plant(150, 280, 1.0), 'pequeña; tallo SIN hojas', 'Margarita', 'Bellis perennis', ox_plant(150, 288, 1.0), 'GRANDE; tallo CON hojas', 'Margarita mayor', 'Leucanthemum', 'Las dos margaritas', False, True),
                ['Ninguna de las dos es peligrosa si no tienes alergia a las compuestas.', 'Ni de parques con perros, ni de céspedes tratados.']))


def ull_bou():
    return pack(
        hoja=(ox_leaf(100, 226, -0.1, 1.75) + ox_leaf(208, 236, 0.1, 1.9, False) + T(288, 'abajo', 10.5, 74) + T(270, 'en el tallo', 10.5, 214), 'Hoja', 'Dos formas', 'Abajo, como cucharas con dientes y rabillo largo. En el tallo, estrechas y dentadas.'),
        flor=(line(150, 292, 150, 170, stroke='#6a8a4a', sw=5) + composite_head(150, 160, 84, 20, '#ffffff', '#f0c020', 27, ligule_w=9), 'Flor', 'Grande: 3 a 6 cm', 'Una flor grande en cada tallo, blanca con centro amarillo, de mayo a agosto.'),
        tallo=stem('redondo', '#6a8a4a', 'alternas', 'CON hojas', False, 'Tallo', 'Con hojas', 'Tallo de 30 a 80 cm con surcos y hojas alternas.', ribs=10),
        raiz=(root_panel('rizoma', '#b09870', W=7, base=ox_leaf(150, 124, -0.7, 0.55) + ox_leaf(150, 124, 0.7, 0.55), labels=((150, 142, 206, 256, 'hace matas'),)), 'Raíz', 'Rastrera', 'Rizomas cortos: forma matas cada vez mayores.'),
        fruto=(''.join(ellipse(80 + (k % 5) * 35, 150 + (k // 5) * 36, 5, 10, 0.2, fill='#4a4038', stroke=INK, sw=0.7) + line(80 + (k % 5) * 35, 142 + (k // 5) * 36, 80 + (k % 5) * 35, 158 + (k // 5) * 36, stroke='#d8d0c0', sw=1) for k in range(10)) + T(226, 'semillas negras con RAYAS'), 'Fruto', 'Con rayas', 'Semillas oscuras con rayas claras, sin pelusa.'),
        evitar=(ev(ox_plant(150, 288, 1.0), 'GRANDE; hoja ENTERA', 'Margarita mayor', 'no es manzanilla', cham_plant(150, 285, 1.0), 'hojas en HILOS; huele', 'Manzanilla', 'la de la infusión', 'Margarita o manzanilla', False, True),
                ['Para infusión, solo manzanilla: huele a manzana y su centro está hueco.', 'Con alergia a las margaritas, ninguna de las dos.']))


def oli_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 78, 13, 'lanceolada', 'dentado', teeth=7, tooth=4, color='#7a9a40', pairs=4, petiole=0, sw=0.8)


def oli_head(x, y, r=12):
    return composite_head(x, y, r, 12, '#f8d428', '#e0a018', r * 0.42, ligule_w=r * 0.2)


def oli_plant(x, y, s=1):
    out = ''
    for (dx, h) in ((-46, 165), (0, 205), (46, 160)):
        out += curve([(x, y), (x + dx * 0.5 * s, y - h * 0.45 * s), (x + dx * s, y - h * s)], '#8a8a4a', 2.6 * s)
        for k in range(6):
            t = 0.14 + k * 0.11
            out += oli_leaf(x + dx * t ** 1.1 * s, y - h * t * s, (-1) ** k * 0.9, 0.5 * s)
        for k in range(6):
            sd = (-1) ** k
            out += line(x + dx * (0.78 + k * 0.03) * s, y - h * (0.76 + k * 0.035) * s, x + dx * s + sd * (17 - k * 2) * s, y - h * (0.82 + k * 0.036) * s, stroke='#8a8a4a', sw=1 * s) + oli_head(x + dx * s + sd * (17 - k * 2) * s, y - h * (0.82 + k * 0.036) * s, 8 * s)
        out += oli_head(x + dx * s, y - h * 1.03 * s, 9 * s)
    return out


def hand_rash(x, y, s=1):
    out = path(smooth(tf([(-30, 60), (-36, 0), (-58, -20), (-50, -34), (-32, -22), (-32, -74), (-20, -78), (-14, -34), (-10, -92), (4, -92), (6, -34), (16, -84), (28, -80), (24, -26), (38, -58), (48, -52), (38, 6), (30, 60)], x, y, 0, s), k=0.35), fill='#f0c8a8', stroke=INK, sw=1.2)
    for (px, py, r) in ((-14, 8, 11), (12, -2, 9), (0, 26, 8), (20, 22, 6), (-4, -60, 5), (18, -52, 5), (-26, -44, 5)):
        c = at((px, py), x, y, 0, s)
        out += circle(c[0], c[1], r * s, fill='#d85a4a', stroke='none') + circle(c[0], c[1], r * 0.45 * s, fill='#f8d8c0', stroke='#b03a2a', sw=0.6)
    return out


def olivarda():
    drops = ''.join(circle(150 + 26 * math.sin(k * 1.3) * (1 if k % 2 else 0.4), 90 + k * 17, 2.6, fill='#f4f0a0', stroke='#a89a40', sw=0.5) for k in range(9))
    return pack(
        hoja=(oli_leaf(150, 262, 0, 2.4) + drops + T(290, 'PEGAJOSA, olor a resina', 10.5), 'Hoja', 'Pegajosa', 'Hojas alargadas con dientes y sin rabillo, cubiertas de gotitas pegajosas.'),
        flor=(oli_head(150, 160, 70) + T(262, 'flor en OTOÑO; de 1–1,5 cm', 10.5), 'Flor', 'Amarilla, en otoño', 'Muchas flores amarillas pequeñas de agosto a noviembre.'),
        tallo=(oli_plant(150, 286, 1.08), 'Planta', 'Mata de margen', 'Mata de 50 a 150 cm en caminos, obras y campos abandonados.'),
        raiz=(root_panel('lenosa', base=oli_plant(150, 112, 0.34)), 'Raíz', 'Muy profunda', 'Raíz leñosa muy profunda: sigue verde en pleno agosto.'),
        fruto=(hand_rash(150, 190, 1.15) + T(286, 'ECZEMA con ampollas', 11, 150, True, DANG), 'Peligro', 'Alergia en la piel', 'Puede causar un eczema fuerte, con ampollas, de uno a tres días después de tocarla.'),
        evitar=(ev(oli_plant(150, 288, 0.98), 'PEGAJOSA; hoja entera', 'Olivarda', 'da eczema', senecio_plant(150, 285, 1.0), 'hoja RECORTADA', 'Senecio', 'daña el hígado', 'Las dos, sin tocar', True, False, True),
                ['No la pongas en heridas ni en golpes: hay casos publicados justo por eso.', 'Déjala en el margen del olivar: allí ayuda contra la mosca. Ahogo o cara hinchada: 112.']))


SPECS = {'margarideta': margarideta, 'ull-bou': ull_bou, 'olivarda': olivarda}
