from h6 import *
from p39 import bean_plant, bean_pod
from p65 import robinia_leaf


# ------------------------------------------------------------ GLICINA
def hang_raceme(x, y, s=1, L=130, color='#b09ae0', w=22):
    out = line(x, y, x, y + L * s, stroke='#8aa060', sw=1.8 * s)
    n = int(L / 9)
    for k in range(n):
        t = k / n
        ww = w * (1 - 0.8 * t)
        for sd in (-1, 1):
            out += pea_flower(x + sd * ww * 0.55 * s, y + (8 + k * 9) * s, (0.62 - 0.3 * t) * s, color if k % 2 else light(color, 0.3), sd * 1.3)
    return out


def velvet_pod(x, y, s=1, a=0):
    out = path(smooth(tf([(-3, 0), (3, 0), (11, 26), (14, 60), (12, 96), (0, 122), (-12, 96), (-13, 60), (-9, 26)], x, y, a, s)), fill='#a8a878', stroke=INK, sw=1)
    for h in (40, 70, 98):
        p = at((0, h), x, y, a, s)
        out += ellipse(p[0], p[1], 9 * s, 10 * s, 0, fill=light('#a8a878', 0.3), stroke='#7a7a50', sw=0.7)
    rnd = random.Random(2)
    for _ in range(40):
        q = at((rnd.uniform(-9, 9), rnd.uniform(20, 108)), x, y, a, s)
        out += line(q[0], q[1], q[0] + 1.6, q[1] - 2.4, stroke='#d8d8b0', sw=0.6)
    return out


def wis_branch(x, y, s=1, pods=True):
    out = curve([(x - 95 * s, y - 196 * s), (x - 20 * s, y - 214 * s), (x + 40 * s, y - 192 * s), (x + 95 * s, y - 208 * s)], '#8a7a64', 6 * s)
    for (dx, a) in ((-62, -2.0), (-30, 0.7), (24, -0.7), (70, 2.0)):
        out += leaflet_set(x + dx * s, y - 204 * s, a, 0.5 * s, 11, 110, 10, 34, '#6aa04a')
    out += hang_raceme(x - 34 * s, y - 204 * s, s, 130)
    out += velvet_pod(x + 30 * s, y - 196 * s, 0.9 * s, 0.05) + velvet_pod(x + 58 * s, y - 200 * s, 0.75 * s, -0.08) if pods else hang_raceme(x + 40 * s, y - 200 * s, s, 120)
    return out


def glicina():
    sd = velvet_pod(80, 70, 1.5, 0) + ''.join(ellipse(200 + (k % 2) * 40 - 14, 120 + (k // 2) * 46, 17, 18, 0, fill='#6a5038', stroke=INK, sw=1) + ellipse(195 + (k % 2) * 40 - 14, 114 + (k // 2) * 46, 5, 5, 0, fill='#a08a68', stroke='none') for k in range(4)) + T(226, 'planas, como MONEDAS', 10.5, 208) + T(280, 'una sola ya da vómitos a un niño', 10.5, 150, True, DANG)
    tr = curve([(120, 292), (182, 236), (118, 180), (180, 122), (130, 62)], '#8a7a64', 15) + curve([(178, 292), (118, 236), (180, 180), (120, 122), (172, 62)], '#a08c70', 12)
    return pack(
        hoja=(leaflet_set(150, 282, 0, 1.7, 13, 122, 10, 32, '#6aa04a') + T(66, '7–19 folíolos', 10.5, 226), 'Hoja', 'Compuesta', 'Hojas de 7 a 19 folíolos ovalados acabados en punta.'),
        flor=(hang_raceme(150, 66, 1.55, 130), 'Flor', 'Racimo que cuelga', 'Racimos colgantes de 15 a 40 cm, lila o blancos, muy perfumados, en abril y mayo.'),
        tallo=(tr + T(286, 'se ENROSCA', 10.5, 240), 'Tronco', 'Retorcido', 'Trepadora leñosa que se enrosca y puede doblar una barandilla o romper canalones.'),
        raiz=(root_panel('lenosa', base=shoot_base(150, 110, woody=True, h=60), labels=((150, 165, 206, 258, 'fuerte; levanta losas'),)), 'Raíz', 'Fuerte', 'Raíz leñosa y fuerte. También es tóxica.'),
        fruto=(sd, 'Fruto', 'Vaina de terciopelo', 'Vainas aterciopeladas con semillas planas como monedas. Son lo más tóxico.'),
        evitar=(ev(bean_plant(150, 285, 1.0), 'vaina LISA; mata de huerto', 'Judía', 'Phaseolus: siempre cocida', wis_branch(150, 296, 0.9), 'vaina de TERCIOPELO; cuelga', 'Glicina', 'Wisteria: tóxica', 'Qué evitar: vainas de glicina'),
                ['Los niños juegan a cocinitas con estas vainas. Una semilla masticada: 91 562 04 20 ya.', 'Corta las vainas en julio. Vómitos que no paran, desmayo o mucho sueño: 112.']))


# ------------------------------------------------------------ LLORER REIAL
def lc_leaf(x, y, a=0, s=1, under=False):
    out = leaf(x, y, a, s, 130, 27, 'oblonga', 'aserrado', teeth=9, tooth=2.6, color='#9ab87a' if under else '#2f6a32', pairs=7, petiole=16, sw=1, waxy=not under)
    if under:
        for (dx, dy) in ((-7, -14), (7, -15), (-10, -30)):
            p = at((dx, dy), x, y, a, s)
            out += circle(p[0], p[1], 2.8 * s, fill='#8a4a2a', stroke=INK, sw=0.5)
    return out


def bay_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 84, 19, 'lanceolada', 'ondulado' if False else 'entero', color='#5a8a4a', pairs=7, petiole=12, sw=1)


def lc_twig(x, y, s=1, fruit=True):
    out = curve([(x, y), (x + 6 * s, y - 90 * s), (x, y - 170 * s)], '#6a8a4a', 4 * s)
    for (h, a) in ((22, -1.1), (48, 1.1), (80, -0.95), (108, 0.95), (138, -0.6), (150, 0.5)):
        out += lc_leaf(x, y - h * s, a, 0.68 * s)
    if fruit:
        out += line(x, y - 120 * s, x + 6 * s, y - 206 * s, stroke='#7a9a5a', sw=1.6 * s) + ''.join(circle(x + (4 + (-1) ** k * 9) * s, y - (146 + k * 9) * s, 6.4 * s, fill=('#2a1a2a', '#8a1a2a')[k % 3 == 0], stroke=INK, sw=0.6) for k in range(7))
    return out


def bay_twig(x, y, s=1):
    out = curve([(x, y), (x - 4 * s, y - 90 * s), (x + 4 * s, y - 180 * s)], '#6a7a4a', 3.6 * s)
    for k in range(8):
        out += bay_leaf(x, y - (24 + k * 21) * s, (-1) ** k * (1.0 - k * 0.07), 0.78 * s)
    return out + ''.join(circle(x + (-10 + 9 * k) * s, y - (150 + (k % 2) * 6) * s, 3.4 * s, fill='#f0e8a8', stroke=INK, sw=0.5) for k in range(3))


def llorer_reial():
    fl = line(150, 292, 150, 70, stroke='#7a9a5a', sw=4)
    for k in range(13):
        for sd in (-1, 1):
            yy = 268 - k * 15.5
            fl += line(150, yy, 150 + sd * 20, yy - 6, stroke='#7a9a5a', sw=1.2) + radial_flower(150 + sd * 25, yy - 7, 11, 5, '#fdfcf4', 'ancho', center='#e8d060', cr=2.6, sw=0.6)
    fr = line(110, 290, 110, 80, stroke='#7a9a5a', sw=3) + ''.join(line(110, 270 - k * 24, 110 + (-1) ** k * 20, 264 - k * 24, stroke='#7a9a5a', sw=1.4) + circle(110 + (-1) ** k * 33, 262 - k * 24, 14, fill=('#2a1a2a', '#8a1a2a')[k % 3 == 1], stroke=INK, sw=0.9) for k in range(8))
    fr += ellipse(230, 160, 17, 23, 0, fill='#d8b888', stroke=INK, sw=1.1) + T(202, 'HUESO:', 10.5, 230, True, DANG) + T(216, 'cianuro', 10.5, 230, True, DANG)
    return pack(
        hoja=(lc_leaf(92, 246, -0.04, 1.3) + lc_leaf(208, 246, 0.04, 1.3, True) + T(288, 'haz: muy BRILLANTE', 10, 84) + T(288, 'envés: 2–4 PUNTITOS', 10, 214, True, DANG), 'Hoja', 'Grande y brillante', 'Hojas de 10 a 18 cm, gruesas y muy brillantes, con dientecitos. Por debajo, junto al rabillo, 2 a 4 puntitos.'),
        flor=(fl, 'Flor', 'Espiga blanca tiesa', 'Espigas tiesas de florecitas blancas en abril y mayo.'),
        tallo=stem('redondo', '#6a8a4a', 'alternas', 'verde de joven', False, 'Tallo', 'Seto de 2–6 m', 'Arbusto siempre verde, muy usado en setos. Al podarlo huele a almendra amarga.', woody=True, sec='Corte: leñoso'),
        raiz=(root_panel('lenosa', base=shoot_base(150, 110, woody=True, h=60), labels=((150, 165, 206, 258, 'raíz fuerte'),)), 'Raíz', 'Leñosa', 'Raíz leñosa y fuerte, que rebrota.'),
        fruto=(fr, 'Fruto', 'Como cerezas pequeñas', 'Frutos como cerezas pequeñas, de rojo a negro. El hueso, al morderlo, suelta cianuro.'),
        evitar=(ev(bay_twig(150, 288, 1.0), 'MATE, sin dientes; a laurel', 'Laurel de cocina', 'Laurus nobilis', lc_twig(150, 288, 1.0), 'huele a ALMENDRA AMARGA', 'Laurel cerezo', 'Prunus: suelta cianuro', 'Qué evitar: laurel cerezo'),
                ['Rompe la hoja antes de echarla al guiso: si huele a ALMENDRA AMARGA, tírala. Mira los puntitos del envés.', 'Los restos de poda matan al ganado y sueltan cianuro en un coche cerrado. Respira mal o mareado: 112.']))


# ------------------------------------------------------------ LABURN
def lab_leaf(x, y, a=0, s=1):
    out = line(x, y, *at((0, 40), x, y, a, s), stroke='#8aa060', sw=2 * s)
    for an in (-1.2, 0, 1.2):
        out += leaf(x, y, a + an, s, 62, 18, 'eliptica', color='#7aa85a', pairs=5, petiole=3, sw=0.9)
    return out


def lab_pod(x, y, s=1, a=0, opened=False):
    out = path(smooth(tf([(-2, 0), (2, 0), (9, 14), (8, 32), (10, 48), (8, 66), (0, 80), (-6, 66), (-7, 48), (-5, 32), (-7, 14)], x, y, a, s)), fill='#a8985a' if not opened else '#d8c88a', stroke=INK, sw=1)
    for h in (22, 40, 58):
        p = at((1, h), x, y, a, s)
        out += ellipse(p[0], p[1], 5 * s, 6 * s, 0, fill='#1e1a1e' if opened else '#b8a86a', stroke=INK, sw=0.6)
    return out


def lab_branch(x, y, s=1):
    out = curve([(x - 90 * s, y - 190 * s), (x, y - 212 * s), (x + 90 * s, y - 196 * s)], '#7a8a5a', 5 * s)
    for (dx, a) in ((-70, 2.6), (-14, 0.3), (74, -2.7)):
        out += lab_leaf(x + dx * s, y - (170 if a > 1 or a < -1 else 232) * s, a, 0.62 * s)
    out += hang_raceme(x - 36 * s, y - 204 * s, s, 140, '#f0cc28', 20)
    for (dx, a) in ((26, 0.1), (42, -0.05), (58, -0.2)):
        out += line(x + 40 * s, y - 206 * s, x + dx * s, y - 180 * s, stroke='#8aa060', sw=1.4) + lab_pod(x + dx * s, y - 182 * s, 0.95 * s, a)
    return out


def laburn():
    return pack(
        hoja=(lab_leaf(150, 208, 0, 1.75) + T(66, 'TRES folíolos', 10.5, 226), 'Hoja', 'De tres folíolos', 'Hojas de tres folíolos ovalados, con pelo suave por debajo.'),
        flor=(hang_raceme(150, 66, 1.55, 130, '#f0cc28', 22), 'Flor', 'Racimo amarillo', 'Racimos colgantes de flores amarillas, de 10 a 30 cm, en mayo y junio.'),
        tallo=stem('redondo', '#7a9a5a', 'alternas', 'corteza VERDE y lisa', False, 'Tallo', 'Árbol pequeño', 'Árbol de 3 a 7 metros con la corteza verde y lisa. Los perros que la roen se intoxican.', woody=True, sec='Corte: madera oscura'),
        raiz=(root_panel('lenosa', base=shoot_base(150, 110, woody=True, h=60), labels=((150, 165, 206, 258, 'también tóxica'),)), 'Raíz', 'También tóxica', 'Raíz leñosa con nódulos. Es tan tóxica como el resto.'),
        fruto=(lab_pod(92, 90, 1.9, 0) + lab_pod(168, 90, 1.9, 0, True) + T(150, 'semillas', 10.5, 240) + T(164, 'NEGRAS', 11, 240, True, DANG) + T(276, 'parecen judías o guisantes', 10.5, 150, True, DANG), 'Fruto', 'Vaina como de judía', 'Vainas de 4 a 8 cm con semillas negras. Son lo más tóxico, verdes o maduras.'),
        evitar=(ev(bean_plant(150, 285, 1.0), 'mata de HUERTO', 'Judía', 'Phaseolus: siempre cocida', lab_branch(150, 300, 0.86), 'ÁRBOL; racimos amarillos', 'Lluvia de oro', 'Laburnum: muy tóxica', 'Qué evitar: lluvia de oro'),
                ['Ninguna «judía» que cuelgue de un árbol se come. Una vaina masticada: 91 562 04 20 ya.', 'Vómitos fuertes, sueño, temblor o convulsiones: 112.']))


SPECS = {'glicina': glicina, 'llorer-reial': llorer_reial, 'laburn': laburn}
