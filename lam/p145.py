from h6 import *
from p42 import spinach_leaf, spinach_rosette
from p66 import senecio_plant
from p129 import gm_vine


def nz_leaf(x, y, a=0, s=1):
    out = line(*at((0, 14), x, y, a, s), *at((0, 0), x, y, a, s), stroke='#8ab068', sw=4 * s) + path(smooth(tf([(-5, 0), (-26, -8), (-31, -20), (-18, -44), (-6, -70), (0, -80), (6, -70), (18, -44), (31, -20), (26, -8), (5, 0)], x, y, a, s), k=0.35), fill='#6fa04a', stroke=INK, sw=1)
    out += line(*at((0, 0), x, y, a, s), *at((0, -72), x, y, a, s), stroke='#a8cc84', sw=1.6 * s)
    rnd = random.Random(3)
    for _ in range(26):
        t = rnd.uniform(0.1, 0.85)
        w = 26 * (1 - t) + 2
        out += circle(*at((rnd.uniform(-w, w), -76 * t), x, y, a, s), 1.3 * s, fill='#e4f4d4', stroke='none')
    return out


def nz_plant(x, y, s=1):
    out = ''
    for sd in (-1, 1):
        out += path(smooth([(x, y), (x + sd * 54 * s, y - 20 * s), (x + sd * 118 * s, y - 14 * s)], False), stroke='#8ab068', sw=4 * s)
        for k in range(6):
            t = 0.14 + k * 0.16
            out += nz_leaf(x + sd * 118 * t * s, y - 18 * s, (-1) ** k * 0.55 + sd * 0.3, 0.5 * s)
    out += line(x, y, x, y - 66 * s, stroke='#8ab068', sw=4 * s)
    for (h, a) in ((24, -0.9), (32, 0.9), (52, -0.6), (58, 0.6), (66, 0)):
        out += nz_leaf(x, y - h * s, a, 0.62 * s)
    return out


def espinac_nz():
    pot = path('M80 170 L88 246 Q90 258 102 258 L198 258 Q210 258 212 246 L220 170Z', fill='#c8ccd0', stroke=INK, sw=1.3) + ellipse(150, 170, 70, 14, 0, fill='#9ac070', stroke=INK, sw=1.1) + nz_leaf(128, 178, -0.6, 0.4) + nz_leaf(172, 178, 0.6, 0.4) + ''.join(curve([(120 + k * 30, 148), (114 + k * 30, 132), (122 + k * 30, 118), (116 + k * 30, 102)], '#b8b8b0', 1.8) for k in range(3))
    fr = ''.join(line(150 + dx, 240, 150 + dx, 200, stroke='#8ab068', sw=4) + path(poly([(150 + dx - 26, 200), (150 + dx - 34, 140), (150 + dx - 14, 160), (150 + dx, 128), (150 + dx + 14, 160), (150 + dx + 34, 140), (150 + dx + 26, 200)]), fill=c, stroke=INK, sw=1.2) for (dx, c) in ((-52, '#8aa860'), (52, '#8a6a48')))
    return pack(
        hoja=(nz_leaf(150, 240, 0, 1.95) + T(290, 'brilla como con ESCARCHA', 10.5), 'Hoja', 'Triángulo grueso', 'Hojas gruesas en triángulo, que brillan como si tuvieran escarcha.'),
        flor=(line(150, 292, 150, 70, stroke='#8ab068', sw=8) + ''.join(nz_leaf(150, 260 - k * 62, (-1) ** k * 0.9, 1.0) + radial_flower(150 - (-1) ** k * 20, 244 - k * 62, 14, 4, '#e8e070', 'oval', center='#c8c030', cr=4, sw=0.8) for k in range(3)), 'Flor', 'Pequeña, en el tallo', 'Florecitas amarillas pegadas al tallo, junto a cada hoja.'),
        tallo=(nz_plant(150, 250, 1.05), 'Planta', 'Tapa el suelo', 'Planta que se extiende un metro por el suelo.'),
        raiz=(pot + T(280, '3 minutos, y TIRA el agua', 12, 150, True), 'En la cocina', 'Hervida', 'Hiérvela 3 minutos y tira el agua: así pierde parte de los oxalatos.'),
        fruto=(fr + T(280, 'semilla con cuernos: remójala', 10.5), 'Fruto', 'Con cuernecitos', 'Fruto duro con cuernecitos. Remójalo un día antes de sembrar.'),
        evitar=(ev(nz_plant(150, 230, 0.58), 'por el SUELO; en verano', 'Tetragonia', 'aguanta el calor', spinach_rosette(150, 262, 1.0), 'ROSETA; en invierno', 'Espinaca', 'también se come', 'Tetragonia y espinaca', False, True),
                ['Las dos llevan oxalatos: con piedras en el riñón, poca y hervida.', 'Corta solo las puntas: rebrota todo el verano.']))


def miz_leaf(x, y, a=0, s=1, L=150):
    out = path(smooth(tf([(-7, 0), (-4, -L * 0.5), (0, -L), (4, -L * 0.5), (7, 0)], x, y, a, s)), fill='#f4f6ec', stroke=INK, sw=0.9)
    for k in range(7):
        t = 0.3 + k * 0.1
        l = 44 * math.sin(math.pi * (0.25 + (t - 0.3) * 1.05)) * s
        for sd in (-1, 1):
            b = at((0, -L * t), x, y, a, s)
            out += leaf(b[0], b[1], a + sd * 0.85, 1, l, l * 0.13, 'lanceolada', color='#6aa848', vein='media', pairs=0, petiole=0, sw=0.7)
            c = at((0, -l * 0.5), b[0], b[1], a + sd * 0.85, 1)
            out += leaf(c[0], c[1], a + sd * 0.35, 1, l * 0.42, l * 0.08, 'lanceolada', color='#6aa848', vein='none', petiole=0, sw=0.6)
    t = at((0, -L * 0.94), x, y, a, s)
    return out + leaf(t[0], t[1], a, s, 34, 9, 'lanceolada', color='#6aa848', vein='media', pairs=0, petiole=0, sw=0.7)


def miz_plant(x, y, s=1):
    return ''.join(miz_leaf(x, y, a, s, L) for (a, L) in ((-1.05, 120), (1.05, 120), (-0.72, 138), (0.72, 138), (-0.4, 150), (0.4, 150), (-0.1, 158), (0.16, 156)))


def mizuna():
    fl = line(150, 292, 150, 96, stroke='#8ab068', sw=4)
    for k in range(9):
        a = k * 0.7
        fl += line(150, 150 - k * 3, 150 + 56 * math.cos(a), 134 - k * 3 + 34 * math.sin(a), stroke='#8ab068', sw=1.6) + cross_flower(150 + 56 * math.cos(a), 134 - k * 3 + 34 * math.sin(a), 17, '#f2e040')
    cut = miz_plant(150, 244, 0.8) + line(60, 226, 240, 226, stroke=DANG, sw=2.4, extra="stroke-dasharray='7 5'")
    return pack(
        hoja=(miz_leaf(150, 288, 0, 1.35, 158), 'Hoja', 'Pluma verde', 'Hojas muy recortadas, como plumas, con la penca blanca.'),
        flor=(fl, 'Flor', 'Cuatro pétalos', 'Flores amarillas de cuatro pétalos en cruz, cuando se espiga.'),
        tallo=(miz_plant(150, 284, 1.02), 'Planta', 'Roseta espesa', 'Roseta espesa de decenas de hojas finas.'),
        raiz=(cut + T(268, 'corta a 3 cm: REBROTA', 12, 150, True) + T(286, 'hasta 4 cortes', 10.5), 'Truco', 'Corta y rebrota', 'Corta a tres centímetros del suelo: rebrota tres o cuatro veces.'),
        fruto=(''.join(path(smooth([(96 + k * 54, 236), (90 + k * 54, 170), (96 + k * 54, 104), (102 + k * 54, 170)]), fill='#9ab86a', stroke=INK, sw=1) + ''.join(circle(96 + k * 54, 128 + j * 16, 3.4, fill='#6a4a2a', stroke='none') for j in range(7)) for k in range(3)) + T(270, 'vaina fina con bolitas', 10.5), 'Fruto', 'Vaina fina', 'Vainas finas con semillas redondas y pardas.'),
        evitar=(ev(miz_plant(150, 286, 0.62), 'huele a MOSTAZA', 'Mizuna', 'ensalada', senecio_plant(150, 286, 0.98), 'botón amarillo; NO huele', 'Senecio (hierba cana)', 'daña el HÍGADO', 'Qué evitar: senecio en la ensalada'),
                ['Rompe la hoja y huele: si no huele a mostaza, fuera del bol.', 'Has comido senecio una vez: 91 562 04 20. Barriga hinchada o piel amarilla: urgencias.']))


def bas_leaf(x, y, a=0, s=1, stem_='#a83a5a'):
    return line(*at((0, 16), x, y, a, s), *at((0, 0), x, y, a, s), stroke=stem_, sw=4 * s) + leaf(x, y, a, s, 78, 34, 'ovada', color='#4f9a48', pairs=4, petiole=0, sw=1, waxy=True)


def bas_vine(x, y, s=1):
    pole = line(x + 4 * s, y, x + 4 * s, y - 225 * s, stroke='#a88a60', sw=5 * s)
    pts = [(x + (4 + 9 * math.sin(k * 0.9)) * s, y - k * 9 * s) for k in range(25)]
    out = pole + path(smooth(pts, False), stroke='#a83a5a', sw=4.4 * s)
    for (h, sd) in ((22, 1), (52, -1), (86, 1), (120, -1), (154, 1), (188, -1)):
        out += bas_leaf(x + (4 + sd * 16) * s, y - h * s, sd * 1.15, 0.7 * s)
    for (h, sd) in ((70, 1), (140, 1), (102, -1)):
        for k in range(5):
            out += circle(x + (4 + sd * (18 + k * 7)) * s, y - (h - 6 + k * 3) * s, 4.4 * s, fill='#3a1a3e', stroke=INK, sw=0.6)
    return out


def espinac_malabar():
    fl = path(smooth([(60, 270), (130, 190), (238, 110)], False), stroke='#a83a5a', sw=9) + ''.join(ellipse(74 + k * 20, 246 - k * 17 - 14, 10, 13, 0.7, fill='#f4c8dc', stroke=INK, sw=0.9) + circle(74 + k * 20 - 5, 246 - k * 17 - 24, 4, fill='#d8508a', stroke='none') for k in range(8))
    return pack(
        hoja=(bas_leaf(150, 246, 0, 1.95), 'Hoja', 'Gruesa y brillante', 'Hojas gruesas y brillantes, algo resbaladizas al partirlas.'),
        flor=(fl, 'Flor', 'Botoncitos rosas', 'Florecitas blancas y rosas que casi no se abren.'),
        tallo=(bas_vine(150, 290, 1.02), 'Planta', 'Se enrosca', 'Trepa enroscándose, de 2 a 4 metros, con el tallo rojo o verde.'),
        raiz=(path(poly([(70, 176), (230, 176), (216, 262), (84, 262)]), fill='#c87a50', stroke=INK, sw=1.3) + path(poly([(62, 160), (238, 160), (238, 180), (62, 180)]), fill='#d88a60', stroke=INK, sw=1.3) + ''.join(line(100 + k * 34, 160, 100 + k * 34, 62, stroke='#a88a60', sw=4) for k in range(4)) + ''.join(bas_leaf(100 + k * 34, 146 - (k % 2) * 34, (-1) ** k * 0.8, 0.5) for k in range(4)) + T(290, 'buena para BALCÓN al sol', 11.5, 150, True), 'En casa', 'En el balcón', 'Va muy bien en maceta de 15 litros con cañas, a pleno sol.'),
        fruto=(path(smooth([(60, 270), (130, 190), (238, 110)], False), stroke='#a83a5a', sw=9) + ''.join(circle(74 + k * 24, 246 - k * 20 - 16, 14, fill='#3a1a3e', stroke=INK, sw=1) + circle(69 + k * 24, 241 - k * 20 - 16, 3, fill='#ffffff', stroke='none') for k in range(7)) + T(284, 'jugo morado: tiñe', 10.5, 214), 'Fruto', 'Bolita morada', 'Bolitas negro moradas con un jugo que tiñe mucho.'),
        evitar=(ev(bas_vine(150, 288, 0.96), 'hoja GORDA; de huerto', 'Espinaca de Malabar', 'Basella alba', gm_vine(150, 288, 0.98), 'hoja FINA; bolas ROJAS', 'Gatmaimó', 'TÓXICO', 'Qué evitar: gatmaimó'),
                ['No recojas nunca una trepadora silvestre como si fuera espinaca.', 'Ha comido bolas rojas de un seto: 91 562 04 20. Vómitos con sangre o debilidad: 112.']))


SPECS = {'espinac-nz': espinac_nz, 'mizuna': mizuna, 'espinac-malabar': espinac_malabar}
