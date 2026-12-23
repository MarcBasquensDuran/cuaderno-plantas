from h6 import *
from p32 import melilot_plant
from p13 import galega_or_licorice


# ------------------------------------------------------------ TRÈVOL ROIG
def clover_leaf(x, y, a=0, s=1, mark=True, color='#5f9a4a', L=54, W=19):
    out = line(x, y, *at((0, 62), x, y, a, s), stroke='#7a9a5a', sw=2 * s)
    for an in (-1.25, 0, 1.25):
        out += leaf(x, y, a + an, s, L, W, 'eliptica', 'entero', color=color, pairs=6, petiole=1, sw=0.9)
        if mark:
            p = tf([(-W * 0.72, -L * 0.36), (0, -L * 0.62), (W * 0.72, -L * 0.36)], x, y, a + an, s)
            out += path(poly(p, False), stroke='#d8e8c8', sw=3.4 * s)
    return out


def clover_head(x, y, r=40, color='#d05a90'):
    out = ''
    for ring, n in ((1.0, 17), (0.78, 14), (0.55, 11), (0.32, 7)):
        for k in range(n):
            a = -2.0 + 4.0 * k / (n - 1)
            p, q = at((0, -r * ring * 0.45), x, y, a), at((0, -r * ring), x, y, a)
            out += ellipse((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, r * 0.085, r * ring * 0.3 + r * 0.06, a, fill=mix(color, '#ffffff', 0.25 * (1 - ring)), stroke=dark(color, 0.35), sw=0.5)
    return out


def clover_plant(x, y, s=1, col='#d05a90'):
    out = ''
    for (dx, h) in ((-40, 150), (4, 195), (44, 160)):
        out += curve([(x, y), (x + dx * 0.5 * s, y - h * 0.5 * s), (x + dx * s, y - h * s)], '#7a9a5a', 2.6 * s)
        out += clover_leaf(x + dx * 1.0 * s - 16 * s, y - (h - 8) * s, -1.0, 0.5 * s) + clover_leaf(x + dx * 1.0 * s + 16 * s, y - (h - 8) * s, 1.0, 0.5 * s)
        out += clover_head(x + dx * s, y - (h + 6) * s, 21 * s, col)
    for (dx, a) in ((-52, -0.6), (52, 0.6), (-18, -0.2), (22, 0.25)):
        out += clover_leaf(x + dx * s, y - 58 * s, a, 0.62 * s)
    return out


def galega_plant(x, y, s=1):
    out = line(x, y, x, y - 195 * s, stroke='#7a9a5a', sw=3.4 * s)
    for (h, a) in ((30, -1.0), (60, 1.0), (92, -0.95), (120, 0.95)):
        out += leaflet_set(x, y - h * s, a, 0.62 * s, 13, 120, 7, 26, '#6a9f55')
    for k in range(13):
        out += pea_flower(x + (-1) ** k * 6 * s, y - (138 + k * 6) * s, 0.46 * s, '#b8a0e0', (-1) ** k * 0.6)
    return out


def trevol_roig():
    return pack(
        hoja=(clover_leaf(150, 190, 0, 1.75) + callout(166, 132, 236, 84, 'mancha en V', 'middle') + T(66, '3 folíolos', 10.5, 84), 'Hoja', 'De tres folíolos', 'Hojas de tres folíolos ovalados, con una mancha clara en forma de V.'),
        flor=(line(150, 290, 150, 170, stroke='#7a9a5a', sw=4) + clover_leaf(106, 214, -1.1, 0.8) + clover_leaf(194, 214, 1.1, 0.8) + clover_head(150, 176, 84) + T(290, 'hojas justo debajo', 10.5, 226), 'Flor', 'Cabezuela rosa', 'Cabezuelas redondas rosa púrpura, con hojas justo debajo. Cada florecita sabe dulce.'),
        tallo=stem('redondo', '#7a9a5a', 'alternas', 'con pelos', True, 'Tallo', 'De 20 a 50 cm', 'Tallos levantados y peludos, de 20 a 50 cm.', hairs=True),
        raiz=(root_panel('pivotante', '#d0b890', W=12, base=clover_leaf(150, 78, 0, 0.5), labels=((150, 175, 206, 256, 'nódulos: abona la tierra'),)) + ''.join(circle(150 + dx, 150 + k * 16, 4.2, fill='#e0a898', stroke=INK, sw=0.6) for k, dx in enumerate((-24, 24, -24, 20, -16))), 'Raíz', 'Con nódulos', 'Raíz con nódulos de bacterias que fijan el nitrógeno del aire: es un gran abono verde.'),
        fruto=(clover_head(110, 170, 46, '#a87a58') + ''.join(ellipse(200 + (k % 3) * 24, 150 + (k // 3) * 26, 7, 9, 0, fill=('#d8b050', '#8a5a8a')[k % 2], stroke=INK, sw=0.7) for k in range(6)) + T(240, 'cabezuela parda; semillas amarillas y moradas', 10) + T(266, 'mohoso o con manchas: NO', 11, 150, True, DANG), 'Fruto', 'Cabezuela seca', 'La cabezuela se vuelve parda. No uses trébol mohoso: el moho le hace producir sustancias que impiden coagular.'),
        evitar=(ev(clover_plant(150, 288, 1.0), 'TRES folíolos; cabezuela', 'Trébol rojo', 'Trifolium pratense', galega_plant(150, 290, 1.0), '9–17 folíolos; RACIMO lila', 'Galega', 'Galega officinalis', 'Qué evitar: galega, tóxica'),
                ['La galega, de riberas y prados húmedos, tiene 9–17 folíolos y racimos lilas. Es tóxica y baja el azúcar.', 'El trébol rojo lleva sustancias parecidas a los estrógenos: NO con cáncer hormonal, embarazo ni anticoagulantes.']))


# ------------------------------------------------------------ ALFALS
def alf_leaf(x, y, a=0, s=1):
    out = line(x, y, *at((0, 34), x, y, a, s), stroke='#7a9a5a', sw=1.8 * s)
    m = at((0, -18), x, y, a, s)
    out += line(x, y, m[0], m[1], stroke='#7a9a5a', sw=1.6 * s)
    out += leaf(m[0], m[1], a, s, 52, 11, 'oblanceolada', color='#5f9a4a', pairs=5, petiole=1, sw=0.8)
    for sd in (-1, 1):
        out += leaf(x, y, a + sd * 1.0, s, 50, 11, 'oblanceolada', color='#5f9a4a', pairs=5, petiole=1, sw=0.8)
    for (bx, by, aa) in ((m[0], m[1], a), (x, y, a + 1.0), (x, y, a - 1.0)):
        for u in (-3, 0, 3):
            p, q = at((u, -45 - (3 - abs(u))), bx, by, aa, s), at((u * 1.3, -51 - (3 - abs(u))), bx, by, aa, s)
            out += line(p[0], p[1], q[0], q[1], stroke='#3f6a2a', sw=1 * s)
    return out


def alf_raceme(x, y, s=1):
    return line(x, y + 20 * s, x, y - 34 * s, stroke='#7a9a5a', sw=1.8 * s) + ''.join(pea_flower(x + (-1) ** k * 7 * s, y - (k * 5 - 4) * s, 0.55 * s, '#8a6ac0', (-1) ** k * 0.7) for k in range(8))


def alf_plant(x, y, s=1):
    out = ''
    for (dx, h) in ((-44, 160), (0, 200), (44, 165)):
        out += curve([(x, y), (x + dx * 0.5 * s, y - h * 0.5 * s), (x + dx * s, y - h * s)], '#7a9a5a', 2.6 * s)
        for k in range(4):
            t = 0.25 + k * 0.17
            out += alf_leaf(x + dx * t * s + (-1) ** k * 16 * s, y - (h * t + 12) * s, (-1) ** k * 0.9, 0.5 * s)
        out += alf_raceme(x + dx * s, y - h * s, 0.72 * s)
    return out


def alfals():
    sp = path(smooth([(100 + (10 + 3.0 * k) * math.cos(k * 0.55) * 0.9, 160 + (10 + 3.0 * k) * math.sin(k * 0.55) * 0.9) for k in range(0, 17)], False), stroke='#7a6030', sw=9) + path(smooth([(100 + (10 + 3.0 * k) * math.cos(k * 0.55) * 0.9, 160 + (10 + 3.0 * k) * math.sin(k * 0.55) * 0.9) for k in range(0, 17)], False), stroke='#a8884a', sw=6)
    sp += ''.join(ellipse(205 + (k % 3) * 24, 150 + (k // 3) * 26, 8, 5.5, 0.5, fill='#c8a850', stroke=INK, sw=0.7) for k in range(6)) + T(236, 'fruto en ESPIRAL', 10.5, 100) + T(236, 'semillas', 10.5, 228)
    jar = path('M82 120 L82 262 Q82 272 92 272 L208 272 Q218 272 218 262 L218 120', fill='#eef4f4', stroke=INK, sw=1.3) + ''.join(line(90 + k * 8, 118, 90 + k * 8, 126, stroke='#8a8a8a', sw=1) for k in range(16)) + line(80, 118, 220, 118, stroke='#8a8a8a', sw=3)
    rnd = random.Random(5)
    for _ in range(34):
        px, py = rnd.uniform(96, 204), rnd.uniform(170, 262)
        jar += curve([(px, py), (px + rnd.uniform(-6, 6), py - 14), (px + rnd.uniform(-10, 10), py - 26)], '#d4d8b8', 3) + ellipse(px + rnd.uniform(-10, 10), py - 28, 4, 2.8, rnd.uniform(-0.8, 0.8), fill='#7ab850', stroke='#4a7a2a', sw=0.5)
    jar += T(80, 'enjuaga 2–3 veces al día', 10.5) + T(100, 'y cómelos COCIDOS', 11.5, 150, True, DANG)
    return pack(
        hoja=(alf_leaf(150, 226, 0, 2.0) + callout(158, 96, 220, 82, 'dientes solo', 'start') + text(220, 96, 'en la PUNTA', 10.5), 'Hoja', 'Tres folíolos estrechos', 'Hojas de tres folíolos estrechos, con dientecitos solo en la punta. El del centro tiene un rabillo más largo.'),
        flor=(alf_raceme(150, 220, 2.5) + T(290, 'VIOLETA; mayo–septiembre'), 'Flor', 'Racimo corto violeta', 'Racimos cortos de flores violeta con forma de flor de guisante.'),
        tallo=(jar, 'Brotes', 'Germinados en casa', 'Usa semilla para germinar, no la de sembrar. En 5 días tendrás brotes; crudos pueden llevar bacterias: cocínalos.'),
        raiz=(root_panel('pivotante', '#c8a878', W=13, L=172, base=shoot_base(150, 110, '#7a9a5a', 45), labels=((150, 200, 206, 256, 'varios METROS'),)), 'Raíz', 'Larguísima', 'Raíz larguísima, de varios metros, que aguanta la sequía y abre la tierra.'),
        fruto=(sp, 'Fruto', 'Como un caracol', 'Vainitas enrolladas en espiral, como un caracol, con semillas amarillentas.'),
        evitar=(ev(alf_plant(150, 288, 1.0), 'racimo CORTO, violeta', 'Alfalfa', 'Medicago sativa', melilot_plant(150, 288, 0.88), 'racimo LARGO, amarillo', 'Meliloto', 'Melilotus officinalis', 'Alfalfa y meliloto', False, True),
                ['El meliloto tiene racimos largos amarillos y huele a heno. Mohoso es peligroso: impide que la sangre coagule.', 'La alfalfa, NO con lupus ni con Sintrom o warfarina. Los brotes crudos, no para niños pequeños, embarazadas ni mayores.']))


# ------------------------------------------------------------ STEVIA
def st_leaf(x, y, a=0, s=1, color='#6aa84f'):
    out = leaf(x, y, a, s, 96, 20, 'oblanceolada', color=color, vein='paralela', pairs=3, petiole=2, sw=1)
    for sd in (-1, 1):
        for k in range(4):
            t = 0.55 + k * 0.1
            w = 19 * math.sin(math.pi * t ** 1.5)
            p, q = at((sd * w, -96 * t), x, y, a, s), at((sd * (w + 5), -96 * t - 5), x, y, a, s)
            r = at((sd * w * 0.94, -96 * t - 8), x, y, a, s)
            out += path(poly([p, q, r]), fill=color, stroke=INK, sw=0.7)
    return out


def st_plant(x, y, s=1, white=True):
    out = ''
    for (dx, h) in ((-36, 165), (4, 205), (42, 160)):
        out += curve([(x, y), (x + dx * 0.4 * s, y - h * 0.5 * s), (x + dx * s, y - h * s)], '#8aa060', 2.6 * s)
        for k in range(6):
            t = 0.2 + k * 0.13
            for sd in (-1, 1):
                out += st_leaf(x + dx * t ** 1.2 * s, y - h * t * s, sd * 1.0, 0.42 * s)
        if white:
            for (ex, ey) in ((-10, -8), (0, -14), (10, -7), (-4, -2), (6, -1)):
                out += radial_flower(x + (dx + ex) * s, y - h * s + ey * s, 5.4 * s, 5, '#fdfdf8', 'oval', center='#f4f0d8', cr=1.2 * s, sw=0.5)
    return out


def stevia():
    fl = ''
    for (cx, cy, r) in ((100, 150, 40), (200, 130, 30), (170, 215, 26)):
        fl += radial_flower(cx, cy, r, 5, '#fdfdf8', 'oval', center='#f4f0d8', cr=r * 0.16, sw=0.9) + curve([(cx, cy), (cx - 8, cy - 8), (cx - 6, cy - 18)], '#e8e0c0', 1.4) + curve([(cx, cy), (cx + 8, cy - 6), (cx + 12, cy - 14)], '#e8e0c0', 1.4)
    cup = path('M70 170 L80 252 Q82 262 92 262 L150 262 Q160 262 162 252 L172 170Z', fill='#f8f4ea', stroke=INK, sw=1.3) + ellipse(121, 170, 51, 11, 0, fill='#c8b060', stroke=INK, sw=1.1) + path('M170 186 q34 4 26 34 q-8 22 -32 18', stroke=INK, sw=3) + st_leaf(112, 176, 1.0, 0.45)
    cup += ''.join(curve([(100 + k * 20, 150), (94 + k * 20, 136), (102 + k * 20, 122), (96 + k * 20, 108)], '#c8c8c0', 1.6) for k in range(3)) + T(84, '1–2 hojas por taza', 11.5, 150, True, OK) + T(286, 'solo en INFUSIÓN', 11, 150, True)
    return pack(
        hoja=(st_leaf(150, 270, 0.02, 1.9) + callout(176, 130, 236, 76, 'dientes solo ARRIBA', 'middle') + T(66, 'muy DULCE', 11, 84, True), 'Hoja', 'Dulce', 'Hojas de dos en dos, alargadas, dentadas solo en la mitad de arriba. Al masticarlas son muy dulces.'),
        flor=(fl + T(272, 'blancas, de 5 puntas; en otoño'), 'Flor', 'Pequeña y blanca', 'Florecitas blancas de cinco puntas en otoño. Corta antes: al florecer, la hoja es menos dulce.'),
        tallo=stem('redondo', '#8aa060', 'opuestas', 'fino y con pelo', False, 'Tallo', 'De 40 a 80 cm', 'Tallos finos y peludos que se vuelven leñosos abajo. Se parten con el viento.', hairs=True),
        raiz=(root_panel('fibrosa', '#d0b890', base=shoot_base(150, 110, '#8aa060', 45), L=100), 'Raíz', 'Superficial', 'Raíces finas y superficiales: no aguanta la sequía ni las heladas.'),
        fruto=(cup, 'Cómo se usa', 'En infusión', 'Una o dos hojas por taza, junto con otras hierbas. En la Unión Europea la hoja solo está permitida en infusiones.'),
        evitar=(ev(st_plant(150, 290, 1.0), 'planta comprada, con etiqueta', 'Estevia', 'Stevia rebaudiana', path('M96 110 L204 110 L196 262 L104 262Z', fill='#fdfdfd', stroke=INK, sw=1.4) + path('M96 110 L204 110 L200 150 L100 150Z', fill='#dce8f4', stroke=INK, sw=1) + text(150, 136, 'E 960', 18, 'middle', weight='bold') + ''.join(circle(120 + (k % 5) * 15, 190 + (k // 5) * 18, 3, fill='#e8e8e8', stroke='#b8b8b8', sw=0.6) for k in range(15)), 'extracto PURIFICADO', 'Edulcorante', 'glucósidos de esteviol', 'La hoja y el polvo de tienda', False, True),
                ['El polvo blanco de tienda es un extracto purificado, no la hoja molida. Los dos endulzan sin azúcar.', 'No cura la diabetes: sigue con tu tratamiento y tus controles. No pruebes hojas del campo para ver si son dulces.']))


SPECS = {'trevol-roig': trevol_roig, 'alfals': alfals, 'stevia': stevia}
