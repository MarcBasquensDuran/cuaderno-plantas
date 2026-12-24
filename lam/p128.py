from h6 import *
from p22 import atractylis, dandelion_head
from p48 import colchicum
from p66 import senecio_plant


def cho_leaf(x, y, a=0, s=1, col='#6a8f45'):
    return leaf(x, y, a, s, 96, 15, 'oblanceolada', 'entero', color=col, pairs=0, vein='media', petiole=8, lobes=5, lobe_depth=0.65, runcinate=True, sw=0.9)


def cho_rosette(x, y, s=1):
    return ''.join(cho_leaf(x, y, a, s, ('#6a8f45', '#9a6a4a')[k % 2]) for k, a in enumerate((-1.75, 1.75, -1.35, 1.35, -0.95, 0.95, -0.5, 0.5, 0)))


def cho_plant(x, y, s=1):
    out = line(x, y, x, y - 130 * s, stroke='#6a9a5a', sw=3 * s)
    for (h, dx, k) in ((40, -48, 120), (64, 50, 145), (92, -36, 170), (112, 34, 190), (128, -4, 205)):
        out += curve([(x, y - h * s), (x + dx * 0.6 * s, y - (h + (k - h) * 0.4) * s), (x + dx * s, y - k * s)], '#6a9a5a', 1.8 * s)
        out += composite_head(x + dx * s, y - k * s, 10 * s, 10, '#f6dc30', '#e8c020', 2 * s, tubular_dots=False)
    return out + ''.join(line(x, y - (6 + k * 5) * s, x + (-1) ** k * 7 * s, y - (4 + k * 5) * s, stroke='#8a6a4a', sw=0.9) for k in range(7))


def mastegatatxes():
    milk = line(150, 270, 150, 150, stroke='#6a9a5a', sw=16) + ellipse(150, 148, 8, 4, 0, fill='#ffffff', stroke=INK, sw=0.9) + path(smooth([(150, 146), (163, 154), (166, 178), (160, 190), (155, 176), (156, 158)]), fill='#ffffff', stroke='#8a9aa8', sw=1.2) + T(110, 'LÁTEX blanco', 11.5, 150, True)
    return pack(
        hoja=(cho_leaf(105, 256, -0.08, 1.75) + cho_leaf(195, 256, 0.08, 1.75, '#9a6a4a') + T(290, 'dientes hacia ATRÁS; a veces roja', 10.5), 'Hoja', 'Como diente de león', 'Hojas con dientes hacia atrás, a menudo rojizas, en roseta.'),
        flor=(line(150, 292, 150, 180, stroke='#6a9a5a', sw=4) + composite_head(150, 160, 66, 11, '#f6dc30', '#e8c020', 9, tubular_dots=False), 'Flor', 'Amarilla, de verano', 'Florecitas amarillas de una decena de lengüetas, en verano.'),
        tallo=(cho_plant(150, 288, 1.1), 'Planta de verano', 'Como un junco', 'En verano, tallos verdes casi sin hojas, con cerdas abajo. Busca la roseta de invierno al lado.'),
        raiz=(root_panel('pivotante', '#b8926a', W=10, base=cho_rosette(150, 112, 0.6), labels=((150, 175, 206, 256, 'muy honda'),)), 'Roseta', 'Lo que se come', 'La roseta de invierno se corta por el cuello de la raíz.'),
        fruto=(milk, 'La prueba', 'Leche blanca', 'Al romperla suelta látex blanco. Si no, no es.'),
        evitar=(ev(cho_rosette(150, 262, 0.75), 'LÁTEX blanco', 'Achicoria dulce', 'muy lavada', senecio_plant(150, 285, 1.0), 'SIN látex; vilanos', 'Senecio', 'daña el HÍGADO', 'Qué evitar: senecio, tóxico'),
                ['Rompe una hoja de cada roseta: sin leche blanca, fuera.', 'Viñas con herbicida, no: hojas amarillas o tierra pelada entre filas son mala señal.']))


def tra_plant(x, y, s=1):
    out = ''
    for (dx, h, k) in ((-34, 150, 0), (6, 195, 1), (44, 140, 2)):
        out += curve([(x, y), (x + dx * 0.4 * s, y - h * 0.5 * s), (x + dx * s, y - h * s)], '#8aa870', 2.8 * s)
        for j in range(3):
            t = 0.1 + j * 0.2
            out += leaf(x + dx * t ** 1.3 * s, y - h * t * s, (-1) ** j * 0.5, s, 96, 5.5, 'lineal', color='#7aa06a', vein='media', pairs=0, petiole=0, sw=0.7)
        px, py = x + dx * s, y - h * s
        if k == 1:
            out += tra_head(px, py, 26 * s)
        elif k == 0:
            out += pappus_clock(px, py, 25 * s, 26)
        else:
            out += path(smooth(tf([(-7, 0), (-9, -14), (0, -44), (9, -14), (7, 0)], px, py, 0, s)), fill='#8aa870', stroke=INK, sw=0.9)
    return out


def tra_head(x, y, r=40):
    out = ''
    for k in range(8):
        out += path(smooth(tf([(-r * 0.09, 0), (-r * 0.1, -r * 0.6), (0, -r * 1.15), (r * 0.1, -r * 0.6), (r * 0.09, 0)], x, y, k * 0.785)), fill='#8aa870', stroke=INK, sw=0.7)
    return out + composite_head(x, y, r, 20, '#f8dc30', '#e8c020', r * 0.16, layers=2, tubular_dots=False)


def barba_cabra():
    def clock(x, h, op):
        o = circle(x, 118, 27, fill='#ffffff', stroke=INK, sw=1.3) + line(x, 118, x + 15 * math.sin(h / 12 * 2 * math.pi), 118 - 15 * math.cos(h / 12 * 2 * math.pi), stroke=INK, sw=2.4) + line(x, 118, x, 97, stroke=INK, sw=1.4)
        o += line(x, 270, x, 215, stroke='#8aa870', sw=5)
        return o + (tra_head(x, 206, 38) if op else path(smooth(tf([(-14, 0), (-18, -20), (0, -64), (18, -20), (14, 0)], x, 222, 0, 1)), fill='#8aa870', stroke=INK, sw=1.1))
    return pack(
        hoja=(leaf(118, 282, -0.1, 1.5, 135, 9, 'lineal', color='#7aa06a', vein='media', pairs=0, petiole=0) + leaf(182, 282, 0.1, 1.5, 135, 9, 'lineal', color='#7aa06a', vein='media', pairs=0, petiole=0) + T(74, 'como HIERBA, con látex', 10.5), 'Hoja', 'Como hierba', 'Hojas largas y estrechas que abrazan el tallo y sueltan látex blanco.'),
        flor=(line(150, 292, 150, 170, stroke='#8aa870', sw=5) + tra_head(150, 160, 72), 'Flor', 'Amarilla', 'Flor amarilla de 3 a 5 cm con ocho puntas verdes detrás.'),
        tallo=(clock(90, 10, True) + clock(212, 13, False) + T(286, 'mañana: abierta', 10.5, 90) + T(286, 'tarde: CERRADA', 10.5, 212), 'Reloj', 'Se cierra al mediodía', 'La flor se abre por la mañana y se cierra hacia el mediodía.'),
        raiz=(root_panel('pivotante', '#d8c098', W=14, base=shoot_base(150, 110, '#8aa870', 50), labels=((150, 175, 206, 256, 'se come cocida'),)), 'Raíz', 'Como un salsifí', 'Raíz como una zanahoria fina. En otoño, antes de florecer.'),
        fruto=(line(150, 292, 150, 170, stroke='#8aa870', sw=4) + pappus_clock(150, 158, 78, 46), 'Fruto', 'Bola gigante', 'Bola de semillas de hasta 10 cm, como un diente de león gigante.'),
        evitar=(ev(tra_plant(150, 288, 0.98), 'LÁTEX blanco', 'Barba cabruna', 'con flor al lado', colchicum(150, 285, 1.1), 'SIN látex', 'Cólquico', 'Colchicum: MORTAL', 'Qué evitar: cólquico, MORTAL'),
                ['Sin flor parece hierba. Rompe la hoja: si no sale leche, déjala.', 'Vómitos y diarrea fuertes horas después: 112.']))


def sco_leaf(x, y, a=0, s=1):
    out = leaf(x, y, a, s, 125, 26, 'oblanceolada', 'espinoso', teeth=10, tooth=8, color='#7aa05a', pairs=0, vein='media', petiole=0, lobes=6, lobe_depth=0.6, sw=0.9)
    return out + line(x, y, *at((0, -116), x, y, a, s), stroke='#e8c8d0', sw=5 * s)


def sco_rosette(x, y, s=1):
    return ''.join(sco_leaf(x, y, a, s) for a in (-1.6, 1.6, -1.15, 1.15, -0.7, 0.7, -0.25, 0.25))


def sco_plant(x, y, s=1):
    out = line(x, y, x, y - 195 * s, stroke='#8aa860', sw=9 * s) + ''.join(path(poly(tf([(0, 0), (16, -8), (3, -16)], x + sd * 4 * s, y - (12 + k * 21) * s, 0, s, sx=sd * s) if False else [(x + sd * 4 * s, y - (12 + k * 21) * s), (x + sd * 19 * s, y - (20 + k * 21) * s), (x + sd * 5 * s, y - (29 + k * 21) * s)]), fill='#8aa860', stroke=INK, sw=0.7) for k in range(8) for sd in (-1, 1))
    for (sd, h) in ((-1, 90), (1, 118), (-1, 150), (1, 172), (-1, 192)):
        out += composite_head(x + sd * 21 * s, y - h * s, 15 * s, 15, '#f6cc20', '#e0a818', 4 * s, layers=2, tubular_dots=False)
    for a in (-1.4, 1.4):
        out += sco_leaf(x, y, a, 0.55 * s)
    return out


def cardet():
    penca = path(smooth([(90, 270), (94, 180), (102, 96), (108, 96), (110, 180), (110, 270)]), fill='#f4e4dc', stroke=INK, sw=1.1) + path(smooth([(150, 270), (152, 180), (150, 90), (156, 90), (164, 180), (168, 270)]), fill='#f4e4dc', stroke=INK, sw=1.1) + path(smooth([(208, 270), (204, 180), (196, 98), (202, 96), (218, 180), (226, 270)]), fill='#f4e4dc', stroke=INK, sw=1.1)
    return pack(
        hoja=(sco_leaf(150, 276, 0, 1.6) + T(290, 'nervio ancho, blanco o ROSADO', 10.5), 'Hoja', 'Espinosa, de nervio ancho', 'Hoja espinosa con el nervio ancho, blanco o rosado.'),
        flor=(line(150, 292, 150, 180, stroke='#8aa860', sw=7) + composite_head(150, 164, 70, 18, '#f6cc20', '#e0a818', 14, layers=2, tubular_dots=False), 'Flor', 'Amarilla', 'Flor amarilla de lengüetas, en verano. Los cardos de liga la tienen rosa.'),
        tallo=(sco_plant(150, 288, 1.05), 'Planta de verano', 'Con alas y pinchos', 'En verano, tallo de hasta 80 cm con alas espinosas.'),
        raiz=(root_panel('pivotante', '#d8c8a0', W=15, base=sco_rosette(150, 112, 0.5), labels=((150, 175, 206, 256, 'látex LÍQUIDO'),)), 'Roseta', 'De primavera', 'La roseta de febrero a abril. Al cortar sale látex blanco y líquido.'),
        fruto=(penca + T(74, 'PENCAS peladas', 11, 150, True), 'Lo que se come', 'Solo la penca', 'Se quita todo lo verde y se come solo el nervio, hervido.'),
        evitar=(ev(sco_plant(150, 288, 0.95), 'con TALLO; flor AMARILLA', 'Cardillo', 'mejor comprado', atractylis(150, 262, 0.95), 'SIN tallo; flor ROSA', 'Cardo de liga', 'Atractylis: MORTAL', 'Qué evitar: cardo de liga, MORTAL', left_warn=True),
                ['En roseta, sin flor, no te fíes: compra las pencas en el mercado.', 'Alguien ha comido un cardo dudoso: 112 YA, aunque esté bien. Los síntomas tardan de 6 a 36 horas.']))


SPECS = {'mastegatatxes': mastegatatxes, 'barba-cabra': barba_cabra, 'cardet': cardet}
