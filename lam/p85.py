from h6 import *
from p77 import crocus_saffron
from p48 import colchicum_flower
from p26 import aethusa_specimen


# ------------------------------------------------------------ SAFRÀ
def saf_flower(x, y, s=1):
    out = path(f'M{f(x)} {f(y)} L{f(x)} {f(y - 80 * s)}', stroke='#f0e8f4', sw=8 * s) + line(x - 4 * s, y, x - 4 * s, y - 80 * s, stroke=INK, sw=0.7) + line(x + 4 * s, y, x + 4 * s, y - 80 * s, stroke=INK, sw=0.7)
    for a in (-0.62, 0.62, 0):
        out += path(smooth(tf(petal_shape(92, 24, 'oval'), x, y - 74 * s, a, s)), fill='#9a78c4', stroke=INK, sw=0.8)
    for d in (-0.22, 0.0, 0.22):
        p = at((0, -56), x, y - 74 * s, d, s)
        out += line(x, y - 78 * s, p[0], p[1], stroke='#e8c840', sw=1.4) + ellipse(p[0], p[1], 3 * s, 10 * s, d, fill='#f0cc30', stroke=INK, sw=0.5)
    for (pts) in ([(0, 0), (-18, -40), (-52, -48), (-66, -18)], [(0, 0), (16, -44), (50, -54), (68, -26)], [(0, 0), (4, -50), (22, -84), (30, -104)]):
        out += curve(tf(pts, x, y - 78 * s, 0, s), '#c81a1a', 3.6 * s)
    for a in (-0.42, 0.42):
        out += path(smooth(tf(petal_shape(74, 20, 'oval'), x, y - 74 * s, a * 1.7, s)), fill='#b498d8', stroke=INK, sw=0.8, extra="opacity='0.55'")
    return out


def corm(x, y, s=1):
    out = path(smooth(tf([(0, -30), (26, -14), (30, 10), (16, 24), (-16, 24), (-30, 10), (-26, -14)], x, y, 0, s)), fill='#b8925a', stroke=INK, sw=1)
    for k in range(9):
        t = -24 + k * 6
        out += curve(tf([(t * 0.3, -28), (t, -4), (t * 0.75, 22)], x, y, 0, s), '#8a6430', 0.8)
    for k in range(9):
        out += line(x + (-14 + k * 3.5) * s, y + 24 * s, x + (-22 + k * 5.5) * s, y + 50 * s, stroke='#d8c8a0', sw=1)
    return out


def safra():
    hj = ''
    for k, a in enumerate((-0.36, -0.22, -0.08, 0.06, 0.2, 0.34)):
        t = [at((0, 0), 130, 285, a, 1), at((a * 14, -110), 130, 285, a, 1), at((a * 60, -205), 130, 285, a, 1)]
        hj += curve(t, '#3f7a3a', 6) + curve(t, '#e8f0e0', 1.4)
    st = ''
    for k in range(3):
        st += curve([(70 + k * 6, 250 - k * 6), (120 + k * 20, 190 - k * 34), (190 + k * 10, 160 - k * 38)], '#c81a1a', 5) + ellipse(192 + k * 10, 158 - k * 38, 5, 8, 1.0, fill='#d8301a', stroke=INK, sw=0.6)
    return pack(
        hoja=(hj + callout(150, 170, 216, 200, 'raya BLANCA', 'start') + T(66, 'fina como hierba', 10.5, 228), 'Hoja', 'Muy fina', 'Hojas muy finas, como hierba, con una raya blanca en el centro. Salen con la flor o poco después y duran hasta mayo.'),
        flor=(saf_flower(140, 288, 1.4) + callout(236, 150, 246, 212, '3 hebras ROJAS', 'middle') + callout(140, 104, 62, 66, '3 estambres', 'middle'), 'Flor', 'Lila, octubre–noviembre', 'Flor lila a ras de suelo, con 3 hebras rojas largas que cuelgan y solo 3 estambres amarillos.'),
        tallo=(st + T(280, '150–200 flores = 1 gramo') + callout(130, 150, 70, 100, 'es la ESPECIA', 'middle'), 'Hebras', 'Los estigmas', 'Lo que se usa son los tres estigmas rojos. Hacen falta entre 150 y 200 flores para un gramo.'),
        raiz=(soil(110) + corm(110, 200, 1.35) + corm(215, 215, 0.8) + ''.join(line(110 + d, 160, 110 + d * 2.4, 70, stroke='#3f7a3a', sw=2) for d in (-5, 0, 5)) + T(286, 'bulbo con túnica de FIBRAS'), 'Raíz', 'Bulbo pequeño', 'Bulbo (cormo) de 2 a 4 cm, con una túnica de fibras pardas. Se compra: nunca se coge del campo.'),
        fruto=(corm(150, 170, 1.3) + corm(82, 200, 0.75) + corm(220, 200, 0.75) + T(80, 'No da semillas:', 11.5) + T(98, 'se multiplica por bulbos', 11.5), 'Fruto', 'Es estéril', 'El azafrán es estéril y no da semillas. Cada bulbo hace varios hijuelos al año.'),
        evitar=(ev(crocus_saffron(150, 280, 1.5), '3 hebras ROJAS; hojas finas', 'Azafrán', 'Crocus sativus', colchicum_flower(112, 282, 2.0) + colchicum_flower(188, 282, 1.8), 'SIN hojas; 6 estambres', 'Cólquico', 'Colchicum autumnale', 'Qué evitar: cólquico, MORTAL'),
                ['PELIGRO MORTAL: el cólquico florece igual y en los mismos meses. Tiene 6 estambres, ninguna hebra roja y sale sin hojas.', 'No hay azafrán silvestre: ninguna flor lila de otoño del campo es azafrán. Si alguien ha comido una: 112, aunque esté bien.']))


# ------------------------------------------------------------ TAPERERA
def cap_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 44, 23, 'aovada-ancha', 'entero', color='#7a9a6a', pairs=3, petiole=8, sw=0.9)


def cap_flower(x, y, s=1):
    out = ''
    for a in (-1.15, 1.15, -0.4, 0.4):
        out += path(smooth(tf(petal_shape(46, 24, 'escotado'), x, y, a, s)), fill='#fdf8fa', stroke=INK, sw=0.8)
    for k in range(30):
        a = -1.2 + k * 2.4 / 29
        L = 50 + (k * 7 % 5) * 3
        p = at((0, -L), x, y, a, s)
        out += line(x, y, p[0], p[1], stroke='#a86ab8', sw=0.8) + circle(p[0], p[1], 1.7 * s, fill='#6a3a7a', stroke='none')
    p = at((0, -66), x, y, 0.1, s)
    return out + line(x, y, p[0], p[1], stroke='#5a7a3a', sw=1.6) + ellipse(p[0], p[1], 2.6 * s, 5 * s, 0.1, fill='#5a8a3a', stroke=INK, sw=0.5)


def caper_bud(x, y, s=1):
    return ellipse(x, y, 9 * s, 11 * s, 0, fill='#7a9a4a', stroke=INK, sw=0.8) + curve([(x, y - 11 * s), (x + 3 * s, y), (x, y + 11 * s)], '#4f6a2a', 0.8)


def caper_branch(x, y, s=1, thorns=True):
    pts = [(x - 70 * s, y - 10 * s), (x - 20 * s, y - 70 * s), (x + 20 * s, y - 130 * s), (x + 60 * s, y - 200 * s)]
    out = curve(pts, '#8a7a5a', 2.6 * s)
    for k in range(8):
        t = k / 7
        px, py = x + (-62 + 116 * t) * s, y + (-20 - 170 * t) * s
        sd = (-1) ** k
        if thorns:
            for u in (-1, 1):
                out += path(f'M{f(px)} {f(py)} q{f(u * 6 * s)} {f(1 * s)} {f(u * 7 * s)} {f(8 * s)}', stroke='#b8602a', sw=1.6 * s)
        out += cap_leaf(px, py, 0.5 + sd * 1.15, 0.8 * s)
        if k in (4, 5, 7):
            q = at((0, -26), px, py, 0.5 - sd * 1.0, s)
            out += line(px, py, q[0], q[1], stroke='#7a9a4a', sw=1.2) + caper_bud(q[0], q[1], 0.7 * s)
    return out + cap_flower(x - 12 * s, y - 92 * s, 0.62 * s)


def lathyris(x, y, s=1):
    out = line(x, y, x, y - 170 * s, stroke='#7a9a80', sw=4 * s)
    for k in range(9):
        for sd in (-1, 1):
            out += leaf(x, y - (14 + k * 17) * s, sd * (1.25 if k % 2 else 0.95), 0.62 * s, 90, 9, 'lanceolada', color='#6a9a80', vein='media', pairs=0, petiole=0, sw=0.6)
    for a in (-0.8, 0.0, 0.8):
        p = at((0, -46), x, y - 168 * s, a, s)
        out += line(x, y - 168 * s, p[0], p[1], stroke='#7a9a80', sw=2 * s)
        for (dx, dy) in ((-7, 0), (7, 0), (0, -9)):
            out += circle(p[0] + dx * s, p[1] + dy * s, 7.5 * s, fill='#8ab060', stroke=INK, sw=0.7)
    out += path(f'M{f(x + 3 * s)} {f(y - 60 * s)} q{f(9 * s)} {f(10 * s)} {f(3 * s)} {f(20 * s)} q{f(-8 * s)} {f(-8 * s)} {f(-3 * s)} {f(-20 * s)}Z', fill='#ffffff', stroke='#8a8a8a', sw=0.9)
    return out


def taperera():
    fr = ''.join(caper_bud(60 + k * 30, 130, 0.7 + k * 0.13) for k in range(4)) + T(168, 'capullos: ALCAPARRAS', 10.5, 105, True)
    fr += ellipse(215, 215, 22, 32, 0.3, fill='#7a9a4a', stroke=INK, sw=1) + curve([(206, 186), (196, 160), (200, 132)], '#7a9a4a', 3)
    for d in (-9, 0, 9):
        fr += curve([(222 + d * 0.6, 188), (215 + d, 215), (206 + d * 0.5, 244)], '#4f6a2a', 0.9)
    fr += T(270, 'fruto: ALCAPARRÓN', 10.5, 205, True)
    tal = curve([(60, 280), (130, 190), (220, 70)], '#8a7a5a', 7)
    for (px, py) in ((84, 248), (130, 190), (176, 128)):
        tal += path(f'M{px} {py} q-14 0 -18 14 q12 -2 18 -14Z', fill='#c8682a', stroke=INK, sw=0.7) + path(f'M{px} {py} q12 6 8 20 q-9 -6 -8 -20Z', fill='#c8682a', stroke=INK, sw=0.7)
        tal += cap_leaf(px + 4, py - 2, 1.75, 1.0)
    return pack(
        hoja=(cap_leaf(150, 236, 0, 3.7) + callout(196, 140, 246, 72, 'casi REDONDA', 'middle') + T(290, 'carnosa, verde azulada'), 'Hoja', 'Redonda y carnosa', 'Hojas redondeadas, carnosas y alternas, de color verde azulado.'),
        flor=(cap_flower(150, 212, 2.0) + T(272, 'blanca con plumero VIOLETA') + T(288, 'dura una mañana', 10), 'Flor', 'Grande, mayo–septiembre', 'Flor blanca de 5 a 6 cm con un gran plumero de estambres violeta. Se abre al amanecer y dura unas horas.'),
        tallo=(tal + callout(122, 206, 60, 130, '2 espinas ganchudas', 'middle'), 'Tallo', 'Rama con espinas', 'Ramas largas que cuelgan o se arrastran, con dos espinas ganchudas al pie de cada hoja.'),
        raiz=(root_panel('lenosa', base=shoot_base(150, 110, woody=True, h=40), labels=((150, 170, 208, 258, 'muy profunda'),)), 'Raíz', 'Profunda', 'Raíz leñosa muy profunda, que busca agua entre las piedras. Por eso no necesita riego.'),
        fruto=(fr, 'Lo que se come', 'Capullos y frutos, curados', 'Las alcaparras son los capullos cerrados; los alcaparrones, los frutos tiernos. Siempre se curan en sal o vinagre.'),
        evitar=(ev(caper_branch(150, 288, 1.0), 'hoja REDONDA; sin leche', 'Alcaparra', 'Capparis spinosa', lathyris(150, 288, 1.0), 'suelta LECHE; hojas en cruz', 'Tártago', 'Euphorbia lathyris', 'Qué evitar: tártago, tóxico'),
                ['PELIGRO: los frutos verdes del tártago parecen alcaparras y se han encurtido por error. Provocan vómitos y diarrea muy fuertes.', 'Si al cortarla suelta leche blanca, NO es alcaparra: tírala y lávate las manos sin tocarte los ojos.']))


# ------------------------------------------------------------ COMÍ
def cum_leaf(x, y, a=0, s=1):
    out = path(poly([at((0, 20), x, y, a, s), at((0, -30), x, y, a, s)], False), stroke='#6a9a80', sw=1.8 * s)
    for (h, sd, an) in ((-10, -1, 0.6), (-10, 1, 0.6), (-30, -1, 0.3), (-30, 1, 0.3), (-30, 0, 0)):
        b = at((0, h), x, y, a, s)
        m = at((0, -24), b[0], b[1], a + sd * an, s)
        out += line(b[0], b[1], m[0], m[1], stroke='#6a9a80', sw=1.5 * s)
        for u in (-0.3, 0, 0.3):
            e = at((0, -38), m[0], m[1], a + sd * an + u, s)
            out += line(m[0], m[1], e[0], e[1], stroke='#6a9a80', sw=1.3 * s)
    return out


def cum_umbel(x, y, s=1, fruit=False):
    out = ''
    for k in range(5):
        a = -1.0 + k * 0.5
        e = at((0, -40), x, y, a, s)
        out += line(x, y, e[0], e[1], stroke='#7a9a70', sw=1.4 * s)
        for j in range(5):
            an = a + (j - 2) * 0.5
            q = at((0, -12), e[0], e[1], an, s)
            out += line(e[0], e[1], q[0], q[1], stroke='#7a9a70', sw=0.8 * s)
            out += ellipse(q[0], q[1], 2.2 * s, 6 * s, an, fill='#b89858', stroke=INK, sw=0.4) if fruit else mini_flower(q[0], q[1], 5 * s, '#fbeef4', '#d8a0b8')
    for a in (-1.9, -1.5, 1.5, 1.9):
        e = at((0, -40), x, y, a, s)
        out += line(x, y, e[0], e[1], stroke='#6a9a80', sw=1.3 * s)
    return out


def cum_plant(x, y, s=1):
    out = line(x, y, x, y - 80 * s, stroke='#7a9a70', sw=2.4 * s)
    for (a, L) in ((-0.55, 90), (0.0, 105), (0.55, 90)):
        e = at((0, -L), x, y - 70 * s, a, s)
        out += line(x, y - 70 * s, e[0], e[1], stroke='#7a9a70', sw=1.6 * s) + cum_umbel(e[0], e[1], 0.62 * s)
    for (h, a) in ((10, -1.1), (16, 1.1), (45, -0.9), (52, 0.95), (90, -1.0), (96, 1.0)):
        out += cum_leaf(*at((0, -18), x, y - h * s, a, s), a, 0.85 * s)
    return out


def cumin_seed(x, y, s=1, a=0):
    out = ellipse(x, y, 11 * s, 34 * s, a, fill='#b89858', stroke=INK, sw=1)
    for d in (-6, 0, 6):
        out += curve(tf([(d * 0.4, -31), (d, 0), (d * 0.4, 31)], x, y, a, s), '#7a5a2a', 1.3)
    return out + curve(tf([(0, -34), (2, -42)], x, y, a, s), '#7a5a2a', 1.6)


def comi_cuina():
    fr = cumin_seed(80, 160, 1.5) + cumin_seed(130, 165, 1.5, 0.2)
    fr += path('M205 120 q34 34 6 86 q-22 -40 -6 -86Z', fill='#6a4a2a', stroke=INK, sw=1) + curve([(208, 126), (222, 162), (210, 200)], '#c8a870', 1.6)
    return pack(
        hoja=(cum_leaf(150, 240, 0, 2.0) + T(294, 'HILOS largos, verde azulados'), 'Hoja', 'Dividida en hilos', 'Hojas partidas en hilos finos y largos, verde azulados. Nunca en trocitos planos.'),
        flor=(line(150, 290, 150, 190, stroke='#7a9a70', sw=3) + cum_umbel(150, 185, 2.1) + callout(80, 212, 74, 262, 'brácteas como agujas', 'middle'), 'Flor', 'Blanca o rosada', 'Sombrillas pequeñas, de 3 a 6 radios, con flores blancas o rosadas y brácteas largas como agujas debajo.'),
        tallo=stem('redondo', '#7a9a70', 'alternas', 'fino, 20–40 cm', False, 'Tallo', 'Bajo y ramificado', 'Planta pequeña y algo tumbada, de 20 a 40 cm, con tallos finos, lisos y sin manchas.'),
        raiz=(root_panel('pivotante', '#e4d8bc', W=6, base=shoot_base(150, 110, '#7a9a70', 30), labels=((150, 170, 208, 250, 'fina; planta anual'),)), 'Raíz', 'Fina', 'Raíz pivotante fina. La planta vive unos 4 meses.'),
        fruto=(fr + T(250, 'COMINO: recto,', 10.5, 105, True) + T(266, 'con pelillos', 10.5, 105) + T(250, 'alcaravea: curva', 10.5, 220), 'Fruto', 'La especia', 'Granos rectos de 4 a 6 mm, pardos, con costillas y pelillos. Los de alcaravea son curvos y más oscuros.'),
        evitar=(ev(cum_plant(150, 288, 0.92), 'hojas en HILOS; sembrado', 'Comino', 'Cuminum cyminum', aethusa_specimen(), 'hojas PLANAS; barbas colgantes', 'Perejil de perro', 'Aethusa cynapium', 'Qué evitar: perejil de perro, MORTAL'),
                ['PELIGRO MORTAL: entre los cominos pueden nacer el perejil de perro o la cicuta, de hojas en trocitos planos como de perejil.', 'Siembra en líneas marcadas y arranca todo lo que no tenga hojas en hilo. El olor no basta.']))


SPECS = {'safra': safra, 'taperera': taperera, 'comi-cuina': comi_cuina}
