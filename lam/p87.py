from h6 import *
from p13 import gentian_plant
from p19 import blackberry_branch
from p40 import carrot_root


# ------------------------------------------------------------ ROLDOR
def rol_leaf(x, y, a=0, s=1):
    L, W = 74, 19
    out = leaf(x, y, a, s, L, W, 'ovada', 'entero', color='#5f8f4a', vein='media', pairs=0, petiole=0, sw=0.9)
    for sd in (-1, 1):
        out += curve(tf([(0, -2), (sd * W * 0.55, -L * 0.33), (sd * W * 0.4, -L * 0.66), (sd * 1.5, -L * 0.94)], x, y, a, s), '#2f5a24', max(0.7, 1.1 * s))
    return out


def rol_fruit(x, y, s=1, color='#1e1424'):
    out = ''
    for k in range(5):
        a = 2 * math.pi * k / 5
        p = at((0, -9), x, y, a, s)
        out += ellipse(p[0], p[1], 6.4 * s, 9 * s, a, fill=color, stroke='#0c0810', sw=0.7)
        q = at((-2, -12), x, y, a, s)
        out += ellipse(q[0], q[1], 1.3 * s, 2.6 * s, a, fill='#b8a8c8', stroke='none')
    return out + circle(x, y, 2.6 * s, fill='#4a3a4a', stroke='none')


def rol_branch(x, y, s=1, colors=('#1e1424', '#1e1424', '#8a2a3a', '#1e1424')):
    pts = [(x - 30 * s, y), (x - 14 * s, y - 80 * s), (x + 10 * s, y - 150 * s), (x + 46 * s, y - 215 * s)]
    out = curve(pts, '#9a8a78', 3 * s)
    for k in range(6):
        t = k / 5
        px, py = x + (-26 + 62 * t ** 1.3) * s, y + (-24 - 170 * t) * s
        for sd in (-1, 1):
            out += rol_leaf(px, py, 0.25 + sd * 1.15, (0.82 - 0.2 * t) * s)
    out += curve([(x + 2 * s, y - 126 * s), (x + 40 * s, y - 116 * s), (x + 60 * s, y - 74 * s)], '#8a5a5a', 1.6 * s)
    for k, c in enumerate(colors):
        out += rol_fruit(x + (34 + k * 9) * s, y + (-116 + k * 18) * s, 0.78 * s, c)
    return out


def roldor():
    fl = curve([(60, 280), (150, 200), (240, 70)], '#9a8a78', 4)
    for k in range(9):
        t = k / 8
        cx, cy = 92 + 130 * t, 246 - 156 * t
        sd = (-1) ** k
        fl += line(cx, cy, cx + sd * 13, cy + 12, stroke='#8aa060', sw=1.2) + radial_flower(cx + sd * 15, cy + 15, 11, 5, '#c8d490', 'oval', center='#a8b060', sw=0.6)
        for u in (-0.6, 0, 0.6):
            fl += line(cx + sd * 15, cy + 15, cx + sd * 15 + 15 * math.sin(u), cy + 15 + 15 * math.cos(u), stroke='#c8283a', sw=1.6)
    return pack(
        hoja=(line(150, 285, 150, 70, stroke='#9a8a78', sw=5) + rol_leaf(150, 220, -1.25, 1.45) + rol_leaf(150, 220, 1.25, 1.45) + rol_leaf(150, 130, -1.15, 1.2) + rol_leaf(150, 130, 1.15, 1.2) + callout(196, 196, 236, 262, '3 NERVIOS desde la base', 'middle') + T(286, 'de dos en dos', 10.5, 84), 'Hoja', 'De dos en dos, con 3 nervios', 'Hojas lisas y enteras, de dos en dos, sin rabillo y con tres nervios que salen de la base. No huelen.'),
        flor=(fl + T(286, 'verdosa, con hilos rojos; primavera', 10.5, 176), 'Flor', 'Pequeña, en racimo', 'Racimos de florecillas verdosas con hilos rojos que cuelgan, de marzo a junio.'),
        tallo=stem('cuadrado', '#9a8a78', 'opuestas', 'SIN pinchos', False, 'Tallo', 'Gris, de 4 aristas', 'Ramas largas, grises, de cuatro aristas y SIN pinchos: es la regla que más ayuda cuando se cogen moras.'),
        raiz=(root_panel('rizoma', '#a88a6a', base=shoot_base(150, 135, '#9a8a78', 75, woody=True), labels=((150, 142, 208, 256, 'rebrota y se extiende'),)), 'Raíz', 'Cepa que rebrota', 'Cepa y raíces que se extienden y rebrotan: para quitarlo hay que sacarla entera.'),
        fruto=(rol_fruit(105, 165, 3.1) + rol_fruit(222, 150, 1.5, '#b83a4a') + callout(105, 128, 70, 82, '5 gajos en ESTRELLA', 'middle') + T(232, 'maduro: NEGRO BRILLANTE', 10.5, 105, True, DANG) + T(196, 'antes, rojo', 10.5, 222) + T(262, 'junio–septiembre'), 'Fruto', 'Lo más peligroso', 'Fruto con cinco gajos en estrella: primero rojo y después negro brillante. Es lo más peligroso y madura con las moras.'),
        evitar=(ev(blackberry_branch(), 'PINCHA; hecha de bolitas', 'Zarzamora', 'Rubus: la mora de verdad', rol_branch(140, 290, 1.0), 'NO pincha; 5 gajos', 'Emborrachacabras', 'Coriaria myrtifolia', 'Mora y emborrachacabras, MORTAL'),
                ['PELIGRO MORTAL: crece dentro de las zarzas y madura a la vez. Regla para niños: «si la rama no pincha, no es mora».', 'Provoca convulsiones. Si alguien ha comido, aunque sea uno: 112 enseguida. No provoques el vómito.']))


# ------------------------------------------------------------ JUSQUIAM
def hyo_leaf(x, y, a=0, s=1, L=130, W=44):
    return leaf(x, y, a, s, L, W, 'ovada', 'dentado', teeth=6, tooth=8, color='#8a9a72', pairs=5, petiole=4, hairs=True, lobes=3, lobe_depth=0.35, sw=0.9)


def hyo_flower(x, y, s=1):
    out = path(smooth(tf([(-10, 34), (-15, 12), (-12, -2), (12, -2), (15, 12), (10, 34)], x, y, 0, s)), fill='#8a9a62', stroke=INK, sw=0.8)
    for k in range(5):
        a = -1.25 + k * 0.625
        out += path(smooth(tf(petal_shape(36, 16, 'ancho'), x, y, a, s)), fill='#ecdfa4', stroke=INK, sw=0.8)
        for u in (-0.22, 0, 0.22):
            p, q = at((0, -5), x, y, a + u * 0.6, s), at((0, -29), x, y, a + u, s)
            out += line(p[0], p[1], q[0], q[1], stroke='#7a3a78', sw=1 * s)
        c, d = at((-8, -19), x, y, a, s), at((8, -21), x, y, a, s)
        out += line(c[0], c[1], d[0], d[1], stroke='#7a3a78', sw=0.8 * s)
    return out + ellipse(x, y - 3 * s, 11 * s, 7 * s, 0, fill='#5a2050', stroke=INK, sw=0.6)


def hyo_jar(x, y, s=1, lid=True):
    out = path(smooth(tf([(-12, 0), (-15, -16), (-10, -30), (10, -30), (15, -16), (12, 0)], x, y, 0, s)), fill='#c8b888', stroke=INK, sw=0.9)
    for k in range(5):
        cx = -12 + k * 6
        out += path(poly(tf([(cx - 3.4, -30), (cx, -41), (cx + 3.4, -30)], x, y, 0, s)), fill='#b8a870', stroke=INK, sw=0.6)
    if lid:
        out += path(smooth(tf([(-9, -33), (-6, -40), (6, -40), (9, -33)], x, y, 0, s)), fill='#9a8a58', stroke=INK, sw=0.7)
    return out


def hyo_plant(x, y, s=1):
    out = curve([(x, y), (x + 4 * s, y - 100 * s), (x + 24 * s, y - 195 * s)], '#8a9a62', 5 * s)
    for (h, a, k) in ((8, -1.15, 0.85), (12, 1.15, 0.85), (60, -1.0, 0.62), (70, 1.05, 0.6), (115, -0.95, 0.45)):
        out += hyo_leaf(x + h * 0.03 * s, y - h * s, a, k * s)
    for k in range(4):
        out += hyo_jar(x + (12 + k * 5) * s + 11 * s, y - (92 + k * 21) * s, 0.48 * s)
    return out + hyo_flower(x + 18 * s, y - 186 * s, 0.72 * s) + hyo_flower(x + 46 * s, y - 206 * s, 0.6 * s)


def jusquiam():
    fr = hyo_jar(100, 215, 2.5) + hyo_jar(222, 215, 1.8, False)
    fr += path(smooth([(196, 116), (204, 100), (240, 100), (248, 116)]), fill='#9a8a58', stroke=INK, sw=0.9)
    rnd = random.Random(2)
    for _ in range(16):
        fr += circle(222 + rnd.uniform(-16, 16), 156 + rnd.uniform(-6, 6), 2.4, fill='#6a5a44', stroke='none')
    parsnip = carrot_root(150, 130, 1.1, '#efe4c4', 130) + ''.join(leaflet_set(150, 130, a, 0.6, 5, 90, 12, 34, '#6f9a4a', 'aserrado') for a in (-0.5, 0, 0.5))
    right = carrot_root(150, 192, 0.7, '#c8b48a', 130) + hyo_plant(142, 194, 0.56)
    return pack(
        hoja=(hyo_leaf(150, 262, 0, 1.5) + callout(176, 140, 238, 72, 'PEGAJOSA y peluda', 'middle') + T(290, 'huele mal', 11, 226, True), 'Hoja', 'Gris, con dientes grandes', 'Hojas blandas, grisáceas, peludas y pegajosas, con dientes grandes e irregulares. Huelen muy mal.'),
        flor=(hyo_flower(150, 176, 2.5) + T(288, 'amarilla con red de venas MORADAS'), 'Flor', 'Embudo amarillo y morado', 'Flores en embudo amarillo pálido con una red de venas moradas y la garganta oscura. Las del beleño blanco no tienen red.'),
        tallo=(stem_panel('redondo', color='#8a9a62', nodes='alternas', hairs=True, label_sec='Corte: macizo', labels=((112, 200, 172, 250, 'pelos PEGAJOSOS'),)), 'Tallo', 'Peludo y pegajoso', 'Tallo recto, cubierto de pelos pegajosos, de 30 a 80 cm.'),
        raiz=(root_panel('pivotante', '#c8b48a', W=17, base=shoot_base(150, 110, '#8a9a62', 40), labels=((150, 175, 206, 252, 'NO es una chirivía'),)), 'Raíz', 'Gruesa: MORTAL', 'Raíz gruesa y clara que se ha confundido con chirivía o achicoria. Es de lo más tóxico de la planta.'),
        fruto=(fr + T(258, 'jarritas con TAPA', 10.5, 100, True) + T(258, 'semillas grises', 10.5, 222), 'Fruto', 'Como una jarrita', 'Cápsulas en fila, como jarritas con tapa, llenas de semillas grises que se han confundido con las de amapola.'),
        evitar=(ev(parsnip, 'raíz de huerto; no pegajosa', 'Chirivía', 'Pastinaca sativa', right, 'PEGAJOSA y maloliente', 'Beleño', 'Hyoscyamus niger', 'Chirivía y beleño, MORTAL'),
                ['PELIGRO MORTAL: su raíz se ha comido por chirivía, sus hojas como verdura y sus semillas como de amapola.', 'Boca seca, piel roja, pupilas enormes y delirio después de comer una planta: 112. No lo quemes: el humo también intoxica.']))


# ------------------------------------------------------------ VELADRE
def ver_leaf(x, y, a=0, s=1, L=150, W=50, color='#7a9a5a'):
    out = leaf(x, y, a, s, L, W, 'eliptica', 'entero', color=color, vein='media', pairs=0, petiole=0, sw=1)
    for k in range(-4, 5):
        if k:
            u = k / 5
            out += curve(tf([(0, -2), (u * W, -L * 0.35), (u * W * 0.92, -L * 0.6), (0, -L * 0.97)], x, y, a, s), dark(color, 0.35) if k % 2 else light(color, 0.35), 1.8 * s)
    return out


def ver_flower(x, y, r=10):
    return radial_flower(x, y, r, 6, '#dfe8b8', 'oval', center='#a8b870', cr=r * 0.2, stamens=6, stamen_color='#d8b830', sw=0.7)


def veladre():
    fl = irregular_panicle(110, 290, 1.0, 215, lambda x, y: ver_flower(x, y, 6), '#8aa070', 3, 5, 7, 52, False) + ver_flower(228, 130, 44)
    al = line(150, 292, 150, 70, stroke='#8aa070', sw=9)
    for k, (h, a) in enumerate(((20, -1.0), (62, 1.05), (104, -0.95), (146, 0.95))):
        al += ver_leaf(150, 292 - h, a, 0.78 - 0.08 * k)
    fr = ''
    for a in (-0.45, 0, 0.45):
        fr += path(smooth(tf([(0, 0), (-15, -30), (-9, -74), (0, -92), (9, -74), (15, -30)], 105, 230, a, 1)), fill='#b8a870', stroke=INK, sw=1)
    for k in range(5):
        cx, cy = 200 + (k % 3) * 28, 150 + (k // 3) * 36
        fr += ellipse(cx, cy, 6, 15, 0.4, fill='#e8dcb0', stroke=INK, sw=0.7) + ellipse(cx, cy, 2.4, 8, 0.4, fill='#a88a50', stroke='none')
    return pack(
        hoja=(ver_leaf(150, 282, 0, 1.4, 146, 52) + callout(182, 150, 244, 72, 'PLEGADA', 'middle') + T(292, 'peluda por debajo', 10.5, 236), 'Hoja', 'Plegada como un acordeón', 'Hojas grandes con pliegues a lo largo, como un acordeón, y peludas por debajo. Las de la genciana son lisas y sin pelo.'),
        flor=(fl + T(196, '6 puntas,', 10.5, 230) + T(212, 'verdosa', 10.5, 230) + T(270, 'julio–agosto', 10, 230), 'Flor', 'Estrella verdosa', 'Panícula larga de flores en estrella de seis puntas, verdosas o blanquecinas, en julio y agosto.'),
        tallo=(al + callout(150, 146, 66, 96, 'UNA A UNA', 'middle'), 'Tallo', 'Hojas alternas: la clave', 'Las hojas salen UNA A UNA, girando alrededor del tallo. En la genciana salen de dos en dos, enfrentadas.'),
        raiz=(soil(110) + shoot_base(150, 118, '#8aa070', 55) + path(smooth([(118, 118), (112, 160), (130, 186), (170, 186), (188, 160), (182, 118)]), fill='#5a4434', stroke=INK, sw=1.1) + ''.join(curve([(122 + k * 5.6, 178), (110 + k * 8, 225), (92 + k * 11.6, 280)], '#d8c8a8', 3) for k in range(11)) + callout(150, 160, 240, 146, 'lo MÁS tóxico', 'middle'), 'Raíz', 'Rizoma oscuro: MORTAL', 'Rizoma corto y oscuro con muchas raíces claras. Es lo más tóxico: se ha usado por error para licor de genciana.'),
        fruto=(fr + T(264, 'cápsula de 3 puntas', 10.5, 105) + T(240, 'semillas aladas', 10.5, 228), 'Fruto', 'Cápsula', 'Cápsulas de tres puntas con semillas planas y aladas, a finales de verano.'),
        evitar=(ev(gentian_plant(False), 'hojas de DOS en DOS; lisas', 'Genciana amarilla', 'Gentiana lutea', gentian_plant(True), 'UNA a UNA; plegadas', 'Vedegambre', 'Veratrum album', 'Genciana y vedegambre, MORTAL'),
                ['PELIGRO MORTAL: crecen juntas en los prados de montaña y sin flor son casi iguales. Mira cómo salen las hojas.', 'No hagas licor con raíces cogidas por ti. Vómitos, mareo y pulso lento después de beberlo: 112.']))


SPECS = {'roldor': roldor, 'jusquiam': jusquiam, 'veladre': veladre}
