from h6 import *
from p52 import pot, latex_drop
from p79 import palm, date_cluster
from p100 import bay_twig


def esp_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 92, 20, 'eliptica', color='#3a743a', pairs=7, petiole=34, sw=1, waxy=True)


def esp_flower(x, y, s=1, a=0, L=92):
    """(x,y) = base de la espata."""
    out = line(x, y, *at((0, L), x, y, a, s), stroke='#7aa05a', sw=3 * s)
    out += path(smooth(tf([(0, 2), (-25, -22), (-30, -58), (-14, -92), (0, -114), (14, -92), (30, -58), (25, -22)], x, y, a, s)), fill='#ffffff', stroke=INK, sw=1.1)
    out += line(*at((0, 0), x, y, a, s), *at((0, -106), x, y, a, s), stroke='#c8d0b8', sw=1.1 * s)
    for sd in (-1, 1):
        out += path(smooth(tf([(sd * 3, -8), (sd * 18, -40), (sd * 9, -84)], x, y, a, s), False), stroke='#d8dcc8', sw=0.9 * s)
    out += line(*at((0, 0), x, y, a, s), *at((3, -16), x, y, a, s), stroke='#a8b878', sw=3 * s)
    c = at((5, -42), x, y, a, s)
    out += ellipse(c[0], c[1], 7 * s, 28 * s, a + 0.06, fill='#ece4a8', stroke=INK, sw=0.9)
    for k in range(18):
        out += circle(*at((5 + ((k % 3) - 1) * 4, -20 - (k // 3) * 9), x, y, a, s), 1.5 * s, fill='#c8b860', stroke='none')
    return out


def esp_plant(x, y, s=1):
    out = ''.join(esp_leaf(x, y - 66 * s, a, 0.9 * s) for a in (-1.35, 1.35, -0.9, 0.9, -0.45, 0.45))
    out += esp_flower(x - 28 * s, y - 158 * s, 0.6 * s, -0.12, 170) + esp_flower(x + 32 * s, y - 146 * s, 0.6 * s, 0.14, 150)
    return out + pot(x, y, 84 * s, 48 * s)


def lil_flower(x, y, s=1):
    out = ''
    for k in range(6):
        out += path(smooth(tf([(-5, 0), (-17, -34), (-13, -62), (0, -84), (13, -62), (17, -34), (5, 0)], x, y, k * 1.0472, s)), fill='#ffffff' if k % 2 else '#f8eef0', stroke=INK, sw=1) + line(x, y, *at((0, -66), x, y, k * 1.0472, s), stroke='#e8b8c4', sw=2.4 * s)
    for k in range(6):
        e = at((0, -40), x, y, k * 1.0472 + 0.5, s)
        out += line(x, y, *e, stroke='#c8d8a0', sw=1.6 * s) + ellipse(e[0], e[1], 7 * s, 3 * s, k * 1.0472 + 0.5, fill='#a8481e', stroke=INK, sw=0.6)
    return out


def lil_plant(x, y, s=1):
    out = line(x, y, x, y - 150 * s, stroke='#6a9a4a', sw=6 * s)
    for k in range(12):
        out += leaf(x, y - (12 + k * 10) * s, (-1) ** k * 1.05, 0.62 * s, 80, 9, 'lineal', color='#5f9a4a', vein='media', petiole=1, sw=0.8)
    return out + lil_flower(x, y - 168 * s, 0.72 * s)


def espatifil():
    thirsty = ''.join(path(smooth([(150, 226), (150 + sd * 44, 188), (150 + sd * w, 262)], False), stroke='#7a9a5a', sw=3) + leaf(150 + sd * w * 0.94, 246, sd * 2.8, 0.42, 92, 20, 'eliptica', color='#6a8a4a', pairs=5, petiole=2, sw=0.8) for sd in (-1, 1) for w in (74, 96)) + pot(150, 286, 76, 54)
    return pack(
        hoja=(esp_leaf(150, 236, 0, 1.75), 'Hoja', 'Oscura y en punta', 'Hojas verde oscuro, brillantes y acabadas en punta, con rabillo largo.'),
        flor=(esp_flower(150, 236, 1.5, 0, 40), 'Flor', 'Cuchara blanca', 'Una sola hoja blanca en forma de cuchara, con una mazorca clara en el centro.'),
        tallo=(esp_plant(150, 286, 1.05), 'Planta', 'Mata sin tallo', 'Mata de 40 a 80 cm. Las hojas salen de la tierra.'),
        raiz=(thirsty + T(94, 'mustio: tiene SED', 12, 150, True) + T(112, 'riega y se levanta en horas', 10.5), 'Riego', 'Avisa él', 'Cuando tiene sed se cae. Riega y en pocas horas se levanta.'),
        fruto=(ellipse(150, 166, 24, 88, 0, fill='#8aa858', stroke=INK, sw=1.2) + ''.join(circle(136 + (k % 3) * 14, 96 + (k // 3) * 16, 5, fill='#a8c070', stroke='#5a7a34', sw=0.8) for k in range(27)) + T(284, 'mazorca verde: no se come', 10.5), 'Fruto', 'Mazorca verde', 'Cuando pasa la flor, la mazorca se vuelve verde. No se come.'),
        evitar=(ev(esp_plant(150, 288, 1.0), 'UNA hoja blanca', 'Lirio de la paz', 'irrita la boca', lil_plant(150, 288, 1.02), '6 PÉTALOS y polen', 'Lilium (azucena)', 'MATA a los GATOS', 'Dos «lirios» distintos', True, False, True),
                ['El Lilium destruye el riñón del gato: basta lamer el polen. Veterinario ya.', 'Escozor de boca por el espatifilo: enjuaga y agua fría. Le cuesta respirar o tragar: 112.']))


def fic_leaf(x, y, a=0, s=1):
    out = leaf(x, y, a, s, 74, 21, 'ovada', color='#4f8f42', pairs=8, petiole=9, sw=0.9, waxy=True)
    return out + path(smooth(tf([(-3.5, -70), (0, -88), (3.5, -70)], x, y, a, s), False), fill='#4f8f42', stroke=INK, sw=0.8)


def fic_twig(x, y, s=1):
    """Rama colgante: (x,y) = arriba."""
    out = curve([(x, y), (x + 14 * s, y + 90 * s), (x + 4 * s, y + 190 * s)], '#a89878', 4 * s)
    for k in range(9):
        out += fic_leaf(x + (10 + 3 * math.sin(k * 0.6)) * s, y + (16 + k * 20) * s, math.pi - (-1) ** k * 0.95, 0.72 * s)
    return out


def fic_tree(x, y, s=1):
    out = curve([(x, y - 46 * s), (x + 5 * s, y - 100 * s), (x, y - 146 * s)], '#a89878', 9 * s)
    rnd = random.Random(5)
    for k in range(64):
        a = rnd.uniform(0, 6.283)
        q = math.sqrt(rnd.random())
        out += fic_leaf(x + 72 * q * math.cos(a) * s, y - (164 - 52 * q * math.sin(a)) * s, math.pi + rnd.uniform(-0.7, 0.7), 0.36 * s)
    return out + pot(x, y, 76 * s, 48 * s)


def ficus_interior():
    dust = fic_leaf(150, 236, 0, 1.9)
    rnd = random.Random(9)
    for k in range(60):
        dust += circle(rnd.uniform(60, 240), rnd.uniform(80, 240), rnd.uniform(1.2, 2.6), fill='#a89a80', stroke='none')
    figs = curve([(60, 90), (150, 120), (244, 96)], '#a89878', 6) + ''.join(line(90 + k * 40, 104 + (12 if k in (1, 2) else 4), 90 + k * 40, 140, stroke='#a89878', sw=2) + circle(90 + k * 40, 158, 17, fill=('#d8883a', '#8a3a3a', '#c8a03a', '#a84a2a')[k], stroke=INK, sw=1) + circle(84 + k * 40, 152, 4, fill='#ffffff', stroke='none') for k in range(4))
    return pack(
        hoja=(fic_leaf(150, 250, 0, 2.1), 'Hoja', 'Con punta larga', 'Hojas finas y brillantes con la punta larga.'),
        flor=(figs + T(214, 'higuitos del tamaño de un guisante', 10.5) + T(232, 'las flores están DENTRO', 11, 150, True) + T(262, 'en maceta casi nunca salen', 10.5), 'Flor', 'Escondida', 'Las flores van dentro de higuitos, como en la higuera. En maceta casi nunca salen.'),
        tallo=(line(150, 60, 150, 150, stroke='#a89878', sw=18) + ellipse(150, 150, 9, 4, 0, fill='#f4ecd8', stroke=INK, sw=1) + latex_drop(150, 154, 2.6) + latex_drop(142, 206, 1.8) + latex_drop(156, 244, 1.4) + T(130, 'LECHE blanca', 12, 218, True, DANG) + T(148, 'irrita y da alergia', 10.5, 218), 'Tallo', 'Gotea leche', 'Al cortarlo gotea leche blanca, que irrita y da alergia.'),
        raiz=(dust + T(284, 'el polvo lleva LÁTEX: trapo húmedo', 11, 150, True, DANG), 'En casa', 'El polvo da alergia', 'El látex pasa al polvo de las hojas. Límpialas con un trapo húmedo.'),
        fruto=(fic_tree(150, 286, 1.08), 'Planta', 'Arbolito de salón', 'Arbolito de ramas colgantes, de 1 a 3 metros en maceta.'),
        evitar=(ev(bay_twig(150, 288, 1.0), 'HUELE; dura, sin leche', 'Laurel', 'Laurus nobilis', fic_twig(150, 72, 1.0), 'no huele; gotea LECHE', 'Ficus', 'da alergia', 'Laurel y ficus', False),
                ['Alérgico al látex o a los higos: mejor sin ficus en casa.', 'Ahogo, cara hinchada o mareo con ronchas: 112. Asma: inhalador y sal de la habitación.']))


def cic_leaf(x, y, a=0, s=1, L=150, bend=0.35):
    out = ''
    pts = [(bend * L * (t ** 2) * 0.6, -L * t * (1 - 0.18 * abs(bend) * t)) for t in [k / 24 for k in range(25)]]
    P = tf(pts, x, y, a, s)
    out += path(smooth(P, False), stroke='#4a6a2a', sw=2.6 * s)
    for k in range(3, 25):
        t = k / 24
        ln = 34 * math.sin(math.pi * (0.12 + 0.8 * t)) * s
        px, py = P[k]
        qx, qy = P[k - 1]
        ang = math.atan2(px - qx, -(py - qy))
        for sd in (-1, 1):
            an = ang + sd * 0.95
            out += line(px, py, px + ln * math.sin(an), py - ln * math.cos(an), stroke='#3f7a38', sw=2.4 * s)
    return out


def cic_seed(x, y, s=1):
    return ellipse(x, y, 12 * s, 15 * s, 0, fill='#e06a24', stroke=INK, sw=0.9) + ellipse(x - 4 * s, y - 5 * s, 2.6 * s, 4.6 * s, 0.3, fill='#ffffff', stroke='none')


def cic_plant(x, y, s=1, seeds=True):
    out = path(poly([(x - 27 * s, y), (x + 27 * s, y), (x + 23 * s, y - 74 * s), (x - 23 * s, y - 74 * s)]), fill='#8a6a48', stroke=INK, sw=1.1)
    for r in range(6):
        for c in range(5):
            out += path(poly([(x + (c * 10 - 25 + (r % 2) * 4) * s, y - (4 + r * 12) * s), (x + (c * 10 - 15 + (r % 2) * 4) * s, y - (4 + r * 12) * s), (x + (c * 10 - 20 + (r % 2) * 4) * s, y - (14 + r * 12) * s)]), fill='#a8845a', stroke='#5a4028', sw=0.6)
    for a in (-1.7, 1.7, -1.3, 1.3, -0.9, 0.9, -0.5, 0.5, 0):
        out += cic_leaf(x, y - 76 * s, a, 0.74 * s, 150, 0.5 * (1 if a > 0 else -1 if a < 0 else 0))
    if seeds:
        out += ellipse(x, y - 86 * s, 30 * s, 18 * s, 0, fill='#d8b070', stroke=INK, sw=1) + ''.join(cic_seed(x + dx * s, y - dy * s, 0.62 * s) for (dx, dy) in ((-18, 86), (-6, 80), (7, 81), (19, 87), (-11, 96), (2, 95), (13, 97)))
    return out


def date_palm(x, y, s=1):
    return palm(x, y, s, False, False) + date_cluster(x - 20 * s, y - 186 * s, 0.6 * s) + date_cluster(x + 22 * s, y - 186 * s, 0.6 * s)


def cica():
    lf = cic_leaf(150, 286, 0, 1.45, 150, 0.0)
    dog = (path(smooth([(70, 226), (64, 176), (92, 158), (170, 162), (196, 150), (206, 126), (236, 128), (256, 146), (246, 160), (222, 166), (214, 200), (208, 226), (196, 226), (192, 196), (110, 200), (96, 226), (84, 226), (84, 200)]), fill='#c89a62', stroke=INK, sw=1.3)
           + path(smooth([(206, 128), (196, 146), (202, 162), (214, 148)]), fill='#9a6a3a', stroke=INK, sw=1) + circle(228, 140, 3, fill=INK, stroke='none') + circle(254, 147, 4, fill=INK, stroke='none')
           + path(smooth([(68, 178), (48, 156), (50, 134)], False), stroke='#c89a62', sw=8))
    male = path(smooth([(126, 250), (118, 180), (128, 110), (150, 78), (172, 110), (182, 180), (174, 250)]), fill='#d8b060', stroke=INK, sw=1.2) + ''.join(line(124 + (k % 2) * 3, 240 - k * 14, 176 - (k % 2) * 3, 234 - k * 14, stroke='#a88030', sw=1) for k in range(11))
    return pack(
        hoja=(lf + T(74, 'PINCHA', 12, 238, True, DANG) + T(90, 'tiesa', 10.5, 238), 'Hoja', 'Pluma tiesa', 'Hojas de pluma, tiesas, con hojitas estrechas que pinchan.'),
        flor=(male + T(282, 'cono del MACHO', 11, 150, True), 'Cono', 'No da flores', 'No tiene flores: el macho hace un cono y la hembra, un nido peludo.'),
        tallo=(cic_plant(150, 286, 1.02), 'Planta', 'Palmera baja falsa', 'Tronco gordo y bajo con una corona de hojas en la punta.'),
        raiz=(dog + ''.join(cic_seed(222 + dx, 218 - dy, 0.8) for (dx, dy) in ((0, 0), (22, 2), (44, 0))) + T(82, 'UNA semilla puede matarlo', 12, 150, True, DANG) + T(258, 'veterinario de urgencias YA', 11.5, 150, True, DANG), 'Mascotas', 'Mortal para perros', 'Un perro puede morir con una sola semilla. Veterinario sin esperar síntomas.'),
        fruto=(''.join(cic_seed(150 + dx, 150 + dy, 2.1) for (dx, dy) in ((-58, 0), (0, -16), (58, 0), (-28, 46), (30, 46))) + T(262, 'NARANJAS, como nueces', 11) + T(282, 'lo MÁS TÓXICO', 12.5, 150, True, DANG), 'Semilla', 'Naranja y muy tóxica', 'Semillas naranjas del tamaño de una nuez. Destruyen el hígado.'),
        evitar=(ev(date_palm(150, 290, 0.8), 'ALTA; dátiles colgando', 'Palmera datilera', 'Phoenix dactylifera', cic_plant(150, 286, 0.84), 'BAJA; semillas en el centro', 'Cica', 'MUY TÓXICA', 'Qué evitar: cica por palmera'),
                ['Ha comido una semilla: 112 o urgencias, aunque esté bien. El hígado falla a los 2–3 días.', 'Perro que la muerde: veterinario ya.']))


SPECS = {'espatifil': espatifil, 'ficus-interior': ficus_interior, 'cica': cica}
