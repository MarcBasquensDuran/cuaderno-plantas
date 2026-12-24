from h6 import *
from p135 import lil_plant
from p66 import senecio_head


def da_head(x, y, s=1, col='#c8285a', rows=5):
    out = ''
    for r in range(rows):
        R = (60 - r * 11) * s
        n = 16 - r * 2
        for k in range(n):
            a = k * 2 * math.pi / n + r * 0.2
            out += path(smooth(tf([(-2, -4), (-8 * R / 60 / s, -R / s * 0.6), (0, -R / s), (8 * R / 60 / s, -R / s * 0.6), (2, -4)], x, y, a, s)), fill=(col, light(col, 0.14))[k % 2] if r < rows - 1 else dark(col, 0.12), stroke=INK, sw=0.6)
    return out + circle(x, y, 6 * s, fill=dark(col, 0.25), stroke='none')


def da_leaf(x, y, a=0, s=1):
    return leaflet_set(x, y, a, s, 5, 92, 21, 62, '#4f8a42', margin='dentado', shape='ovada')


def da_tuber(x, y, s=1):
    out = ''
    for (a, L) in ((2.2, 74), (2.7, 88), (3.14, 94), (3.6, 88), (4.1, 72)):
        out += path(smooth(tf([(-3, 0), (-13, -L * 0.45), (-9, -L * 0.85), (0, -L), (9, -L * 0.85), (13, -L * 0.45), (3, 0)], x, y, a, s)), fill='#c8a070', stroke=INK, sw=1)
    return out + line(x, y + 4 * s, x, y - 34 * s, stroke='#7a9a5a', sw=11 * s) + ellipse(x - 7 * s, y - 6 * s, 4 * s, 6 * s, 0, fill='#d86a7a', stroke=INK, sw=0.7)


def da_plant(x, y, s=1):
    out = line(x, y, x, y - 160 * s, stroke='#5f8a45', sw=5 * s)
    for (dx, h, b) in ((-50, 164, 90), (52, 172, 104)):
        out += line(x, y - b * s, x + dx * s, y - h * s, stroke='#5f8a45', sw=3 * s)
    for (h, a) in ((18, -1.15), (18, 1.15), (62, -1.0), (62, 1.0), (108, -0.75), (112, 0.75)):
        out += da_leaf(x, y - h * s, a, 0.56 * s)
    return out + da_head(x - 50 * s, y - 172 * s, 0.5 * s, '#e8902a') + da_head(x + 52 * s, y - 180 * s, 0.5 * s, '#e85a8a') + da_head(x, y - 194 * s, 0.6 * s)


def plate(x, y, s=1):
    return ellipse(x, y, 92 * s, 34 * s, 0, fill='#ffffff', stroke=INK, sw=1.3) + ellipse(x, y - 3 * s, 70 * s, 23 * s, 0, fill='#f4f6f4', stroke='#c8ccc8', sw=1)


def bouquet(x, y, s=1, flower=None):
    out = ''.join(line(x + d * 0.2 * s, y + 60 * s, x + d * s, y - 40 * s, stroke='#5f8a45', sw=3 * s) for d in (-38, 0, 38))
    out += path(poly([(x - 50 * s, y - 22 * s), (x + 50 * s, y - 22 * s), (x + 14 * s, y + 62 * s), (x - 14 * s, y + 62 * s)]), fill='#e4d8f0', stroke=INK, sw=1.2)
    return out + ''.join(flower(x + d * s, y - (46 + (12 if d == 0 else 0)) * s) for d in (-38, 38, 0)) + path(poly([(x + 22 * s, y + 6 * s), (x + 60 * s, y - 2 * s), (x + 64 * s, y + 16 * s), (x + 26 * s, y + 24 * s)]), fill='#fff4c0', stroke=INK, sw=1) + text(x + 43 * s, y + 15 * s, '€', 13 * s, 'middle', weight='bold')


def petals(x, y, s, col, n=16):
    rnd = random.Random(6)
    return ''.join(path(smooth(tf([(0, 0), (-7, -14), (0, -27), (7, -14)], x + rnd.uniform(-54, 54) * s, y + rnd.uniform(-10, 14) * s, rnd.random() * 6, s)), fill=(col, light(col, 0.18), '#e8902a')[k % 3], stroke=INK, sw=0.6) for k in range(n))


def dalia():
    return pack(
        hoja=(da_leaf(150, 278, 0, 1.6), 'Hoja', 'De 3 a 5 hojuelas', 'Hojas grandes de tres a cinco hojuelas dentadas.'),
        flor=(da_head(150, 172, 1.65), 'Flor', 'Muchísimos pétalos', 'Flor de muchísimos pétalos. Las hay de todos los colores menos azul.'),
        tallo=(da_plant(150, 290, 0.98), 'Planta', 'Pide tutor', 'Mata de medio metro a metro y medio. Pide un tutor.'),
        raiz=(soil(96) + da_tuber(150, 128, 1.45) + T(286, 'en noviembre, SÁCALO y guárdalo', 11.5, 150, True, '#2a1a0a'), 'Raíz', 'Tubérculos en manojo', 'Tubérculos en manojo. Se sacan en noviembre y se guardan en arena seca.'),
        fruto=(plate(150, 180, 1.2) + petals(150, 180, 1.2, '#c8285a', 18) + T(248, 'solo PÉTALOS, lavados', 12, 150, True) + T(268, 'tira el centro de la flor', 10.5), 'En la cocina', 'Solo pétalos', 'Se comen solo los pétalos, crudos y lavados.'),
        evitar=(ev(da_plant(150, 290, 0.88), 'de TU huerto, sin tratar', 'Dalia propia', 'pétalos', bouquet(150, 176, 1.25, lambda px, py: da_head(px, py, 0.62)), 'de FLORISTERÍA', 'Flor comprada', 'puede llevar PESTICIDAS', 'Qué evitar: flor de floristería'),
                ['Vale para cualquier flor: si no la has cultivado tú o no la venden como comida, no se come.', 'Labios hinchados o ahogo: 112. Dudas: 91 562 04 20.']))


def cr_leaf(x, y, a=0, s=1):
    out = line(x, y, *at((0, -120), x, y, a, s), stroke='#6a9a55', sw=4 * s)
    for k in range(6):
        for sd in (-1, 1):
            px, py = at((0, -14 - k * 17), x, y, a, s)
            w = (0.55, 0.8, 1, 1, 0.9, 0.7)[k]
            out += leaf(px, py, a + sd * 0.95, s * w, 48, 13, 'oblanceolada', 'dentado', teeth=5, tooth=5, color='#7aa85a', vein='media', petiole=0, sw=0.7)
    return out + leaf(*at((0, -112), x, y, a, s), a, s, 30, 12, 'oblanceolada', 'dentado', teeth=4, tooth=4, color='#7aa85a', vein='media', petiole=0, sw=0.7)


def cr_head(x, y, s=1, two=False):
    out = composite_head(x, y, 40 * s, 14, '#fdfaf0' if two else '#f4d030', '#e0a81a', 14 * s)
    return out + (circle(x, y, 22 * s, stroke='#f4d030', sw=8 * s) + circle(x, y, 14 * s, fill='#e0a81a', stroke=INK, sw=0.7) if two else '')


def cr_plant(x, y, s=1):
    out = line(x, y, x, y - 130 * s, stroke='#7a9a5a', sw=4.4 * s)
    pts = ((-50, 158, False), (50, 164, True), (0, 190, False))
    for (dx, h, _) in pts:
        out += line(x, y - 90 * s, x + dx * s, y - h * s, stroke='#7a9a5a', sw=2.6 * s)
    for (h, a) in ((10, -1.2), (16, 1.2), (44, -1.0), (52, 1.0), (82, -0.8), (90, 0.8)):
        out += cr_leaf(x, y - h * s, a, 0.62 * s)
    return out + ''.join(cr_head(x + dx * s, y - h * s, 0.66 * s, t) for (dx, h, t) in pts)


def soup(x, y, s=1):
    return path(smooth([(x - 70 * s, y), (x - 58 * s, y + 42 * s), (x - 26 * s, y + 62 * s), (x + 26 * s, y + 62 * s), (x + 58 * s, y + 42 * s), (x + 70 * s, y)]), fill='#8ab0c8', stroke=INK, sw=1.3) + ellipse(x, y, 70 * s, 16 * s, 0, fill='#d8c890', stroke=INK, sw=1.2) + cr_leaf(x - 30 * s, y + 6 * s, 1.2, 0.42 * s) + cr_leaf(x + 34 * s, y + 4 * s, -1.2, 0.42 * s) + ''.join(curve([(x + (k - 1) * 28 * s, y - 24 * s), (x + ((k - 1) * 28 - 6) * s, y - 40 * s), (x + ((k - 1) * 28 + 4) * s, y - 54 * s), (x + ((k - 1) * 28 - 2) * s, y - 68 * s)], '#b0b0a8', 2.2) for k in range(3))


def under(x, y, s=1, bad=False):
    """Cabezuela de lado: collar de escamas."""
    out = line(x, y + 40 * s, x, y + 100 * s, stroke='#7a9a5a', sw=6 * s)
    if bad:
        out += ''.join(path(poly(tf([(-5, 0), (-6, -30), (0, -42), (6, -30), (5, 0)], x + (k - 1.5) * 15 * s, y + 3 * s, (k - 1.5) * 0.4, s)), fill='#f2d21a', stroke=INK, sw=0.7) for k in range(4))
        out += path(poly([(x - 30 * s, y - 2 * s), (x + 30 * s, y - 2 * s), (x + 26 * s, y + 46 * s), (x - 26 * s, y + 46 * s)]), fill='#8aa060', stroke=INK, sw=1.1)
        for k in range(7):
            px = x + (k - 3) * 9 * s
            out += line(px, y + 45 * s, px, y + 8 * s, stroke='#5a7040', sw=1.1) + path(poly([(px - 4 * s, y + 12 * s), (px, y - 3 * s), (px + 4 * s, y + 12 * s)]), fill='#141414', stroke='none')
        return out
    out += ''.join(path(smooth(tf([(-4, 0), (-10, -26), (0, -44), (10, -26), (4, 0)], x + (k - 3) * 13 * s, y + 6 * s, (k - 3) * 0.34, s)), fill='#f4d030', stroke=INK, sw=0.8) for k in range(7))
    out += path(smooth([(x - 40 * s, y), (x - 32 * s, y + 30 * s), (x, y + 46 * s), (x + 32 * s, y + 30 * s), (x + 40 * s, y)]), fill='#8ab060', stroke=INK, sw=1.1)
    for r in range(3):
        for k in range(6 - r):
            px, py = x + (k - (5 - r) / 2) * 12 * s, y + (8 + r * 12) * s
            out += ellipse(px, py, 6.4 * s, 7 * s, 0, fill='#a8c480', stroke=INK, sw=0.7) + path(smooth([(px - 5 * s, py - 4 * s), (px, py - 8 * s), (px + 5 * s, py - 4 * s)], False), stroke='#f0ead0', sw=2 * s)
    return out


def crisantem():
    return pack(
        hoja=(cr_leaf(150, 284, 0, 1.65), 'Hoja', 'Muy recortada', 'Hojas muy recortadas, algo gruesas, que huelen a crisantemo.'),
        flor=(cr_head(92, 160, 1.45) + cr_head(212, 160, 1.45, True) + T(248, 'toda amarilla, o con borde blanco', 11, 150, True), 'Flor', 'Margarita amarilla', 'Margaritas amarillas, o blancas con el centro amarillo.'),
        tallo=(cr_plant(150, 290, 1.0), 'Planta', 'Para comer, SIN flor', 'Mata de 30 a 80 cm. Para comer se corta antes de la flor.'),
        raiz=(soup(150, 160, 1.3) + T(268, 'se echa al FINAL: 1 minuto', 12, 150, True) + T(286, 'más tiempo, amarga', 10.5), 'En la cocina', 'Un minuto', 'Se echa al final de la sopa, un minuto. Más tiempo amarga.'),
        fruto=(line(30, 226, 270, 226, stroke='#7a5a34', sw=2) + cr_plant(82, 226, 0.0001) + ''.join(cr_leaf(84 + d, 224, a, 0.62) for (d, a) in ((-10, -0.6), (0, 0), (10, 0.6))) + line(44, 196, 126, 196, stroke=DANG, sw=2.6, extra="stroke-dasharray='7 5'") + path('M136 160 L166 160 M156 150 L168 160 L156 170', stroke=OK, sw=4) + ''.join(cr_leaf(224 + d, 224, a, 0.5) for (d, a) in ((-14, -0.8), (-5, -0.3), (5, 0.3), (14, 0.8))) + T(254, 'corta a 10 cm: REBROTA', 12, 150, True) + T(274, 'de 2 a 3 veces', 10.5), 'Truco', 'Corta y rebrota', 'Córtalo a diez centímetros del suelo y rebrota dos o tres veces.'),
        evitar=(ev(under(150, 130, 1.25), 'escamas de borde CLARO', 'Crisantemo comestible', 'huele al frotarlo', under(150, 130, 1.25, True), 'collar de puntas NEGRAS', 'Senecio', 'daña el HÍGADO', 'Qué evitar: senecio'),
                ['Mira DEBAJO de la flor. Si dudas, no lo comas: siembra shungiku.', 'Has comido senecio: 91 562 04 20. Urgencias: 112.']))


def he_flower(x, y, s=1, a=0):
    out = ''
    for k in (1, 3, 5, 0, 2, 4):
        w = 13 if k % 2 else 18
        out += path(smooth(tf([(-3, 0), (-w, -36), (-w * 0.6, -62), (0, -72), (w * 0.6, -62), (w, -36), (3, 0)], x, y, a + k * 1.0472, s)), fill='#e8762a' if k % 2 else '#ec8a3a', stroke=INK, sw=0.9) + line(*at((0, -8), x, y, a + k * 1.0472, s), *at((0, -62), x, y, a + k * 1.0472, s), stroke='#f8c060', sw=2.4 * s)
    out += circle(x, y, 11 * s, fill='#f4c840', stroke='none')
    return out + ''.join(line(x, y, *at((0, -38), x, y, a + 0.5 + k * 0.32, s), stroke='#f4c840', sw=1.6 * s) + ellipse(*at((0, -40), x, y, a + 0.5 + k * 0.32, s), 2.4 * s, 5 * s, a + k, fill='#5a2a1a', stroke='none') for k in range(6))


def he_bud(x, y, s=1, a=0):
    return path(smooth(tf([(-3, 0), (-8, -30), (-6, -56), (0, -64), (6, -56), (8, -30), (3, 0)], x, y, a, s)), fill='#e89a4a', stroke=INK, sw=0.9) + line(*at((0, -4), x, y, a, s), *at((0, -56), x, y, a, s), stroke='#a8602a', sw=0.9)


def he_blades(x, y, s=1, n=9):
    out = ''
    for k in range(n):
        t = -1 + 2 * k / (n - 1)
        L = (150 - abs(t) * 20) * s
        out += path(smooth([(x + t * 8 * s - 5 * s, y), (x + t * 44 * s - 5 * s, y - L * 0.62), (x + t * 108 * s, y - L * (0.95 - 0.4 * abs(t))), (x + t * 44 * s + 6 * s, y - L * 0.56), (x + t * 8 * s + 5 * s, y)]), fill=('#6a9f4a', '#7aac58')[k % 2], stroke=INK, sw=0.7)
    return out


def he_plant(x, y, s=1):
    out = line(x + 4 * s, y - 20 * s, x + 4 * s, y - 196 * s, stroke='#7a9a5a', sw=5 * s) + he_blades(x, y, s)
    out += line(x + 4 * s, y - 176 * s, x + 44 * s, y - 206 * s, stroke='#7a9a5a', sw=3 * s) + line(x + 4 * s, y - 180 * s, x - 34 * s, y - 204 * s, stroke='#7a9a5a', sw=3 * s)
    return out + he_bud(x + 44 * s, y - 202 * s, 0.7 * s, 0.4) + he_bud(x - 6 * s, y - 192 * s, 0.6 * s, 0.1) + he_flower(x - 38 * s, y - 208 * s, 0.62 * s, -0.4)


def cat_(x, y, s=1, col='#8a8a88'):
    out = path(smooth([(x + 30 * s, y - 4 * s), (x + 74 * s, y - 20 * s), (x + 70 * s, y - 64 * s)], False), stroke=col, sw=10 * s)
    out += path(smooth([(x - 40 * s, y), (x - 36 * s, y - 54 * s), (x - 14 * s, y - 84 * s), (x + 18 * s, y - 84 * s), (x + 40 * s, y - 50 * s), (x + 44 * s, y)]), fill=col, stroke=INK, sw=1.2)
    for sd in (-1, 1):
        out += path(poly([(x + sd * 30 * s, y - 124 * s), (x + sd * 30 * s, y - 160 * s), (x + sd * 6 * s, y - 138 * s)]), fill=col, stroke=INK, sw=1.1)
    out += circle(x, y - 110 * s, 34 * s, fill=col, stroke=INK, sw=1.2) + ''.join(ellipse(x + sd * 13 * s, y - 114 * s, 5 * s, 6.4 * s, 0, fill='#c8e05a', stroke=INK, sw=0.8) + ellipse(x + sd * 13 * s, y - 114 * s, 1.5 * s, 5.4 * s, 0, fill='#141414', stroke='none') for sd in (-1, 1))
    return out + path(poly([(x - 4 * s, y - 102 * s), (x + 4 * s, y - 102 * s), (x, y - 97 * s)]), fill='#e88a90', stroke=INK, sw=0.7) + ''.join(line(x + sd * 8 * s, y - (98 + j * 5) * s, x + sd * 40 * s, y - (92 + j * 9) * s, stroke=INK, sw=0.8) for sd in (-1, 1) for j in (0, 1))


def hemerocallis():
    cook = ''.join(he_bud(66 + k * 26, 172, 1.0, 0.05 * (k - 2)) for k in range(5)) + path('M196 140 L222 140 M212 130 L224 140 L212 150', stroke=OK, sw=4) + ellipse(256, 156, 34, 13, 0, fill='#e8f0f4', stroke=INK, sw=1.1) + path(smooth([(222, 156), (228, 188), (284, 188), (290, 156)], False), stroke=INK, sw=1.2) + T(222, '5 minutos y TIRA EL AGUA', 12, 150, True) + T(244, 'sin estambres, y pocos', 11) + T(264, 'la primera vez, UNO', 11.5, 150, True, DANG)
    return pack(
        hoja=(he_blades(150, 288, 1.35), 'Hoja', 'Cintas desde el suelo', 'Hojas largas como cintas, todas salen del suelo.'),
        flor=(he_flower(150, 172, 1.55), 'Flor', 'Dura UN día', 'Flores naranjas de seis pétalos. Cada una dura un día.'),
        tallo=(he_plant(150, 290, 0.92), 'Planta', 'Vara sin hojas', 'Vara sin hojas con varias flores, que se abren de una en una.'),
        raiz=(cook, 'En la cocina', 'Cocidos y pocos', 'Los capullos se hierven cinco minutos y se tira el agua. La primera vez, uno solo.'),
        fruto=(cat_(116, 246, 1.05) + he_flower(228, 132, 0.8) + line(188, 172, 268, 92, stroke=DANG, sw=8) + T(272, 'MORTAL para los gatos', 13.5, 150, True, DANG) + T(290, 'también el polen y el agua del jarrón', 10.5), 'Peligro', 'Gatos', 'Mata a los gatos: hojas, flores, polen y hasta el agua del jarrón.'),
        evitar=(ev(he_plant(150, 290, 0.86), 'hojas solo DESDE EL SUELO', 'Lirio de día', 'cocido, y sin gato', lil_plant(150, 290, 0.98), 'hojas POR TODO el tallo', 'Azucena (Lilium)', 'no se come', 'Qué evitar: azucena'),
                ['Las dos matan a los gatos. Un gato que la ha tocado: veterinario YA, aunque esté bien.', 'No comas brotes de primavera: se confunden con narciso y cólquico. 91 562 04 20. Urgencias: 112.']))


SPECS = {'dalia': dalia, 'crisantem': crisantem, 'hemerocallis': hemerocallis}
