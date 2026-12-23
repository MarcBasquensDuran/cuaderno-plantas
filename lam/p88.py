from h6 import *
from p37 import solanum_flower, nightshade_plant
from p71 import dulcamara
from p77 import belladonna_plant, bella_berry
from p41 import pea_plant
from p48 import bryony_shoot
from p25 import tendril


# ------------------------------------------------------------ MORELLA
def mor_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 105, 42, 'ovada', 'festoneado', teeth=6, tooth=5, color='#4f7a3a', pairs=5, petiole=24, sw=0.9)


def mor_cluster(x, y, s=1, col='#1e1424', n=6):
    out = ''
    for k in range(n):
        a = math.pi + (k - (n - 1) / 2) * 0.42
        p = at((0, -34), x, y, a, s)
        out += line(x, y, p[0], p[1], stroke='#7a9a4a', sw=1.6 * s) + circle(p[0], p[1], 9 * s, fill=col, stroke=INK, sw=0.8)
        out += circle(p[0] - 3 * s, p[1] - 3 * s, 1.8 * s, fill='#ffffff', stroke='none', extra="opacity='0.4'")
    return out


def morella():
    fl = ''
    for (x, y, r) in ((85, 150, 26), (120, 200, 22), (62, 205, 20)):
        fl += line(x, y, 110, 80, stroke='#7a9a4a', sw=1.6) + solanum_flower(x, y, r, '#ffffff', '#f0c020')
    fl += line(222, 150, 210, 80, stroke='#7a7a5a', sw=1.6) + solanum_flower(222, 160, 32, '#8a5ac0', '#f0c020')
    fr = mor_cluster(72, 100, 1.2, '#7aa050') + mor_cluster(150, 130, 1.2, '#1e1424')
    for (dx, dy, c) in ((0, 0, '#d8281e'), (18, 14, '#e8701e'), (-14, 22, '#d8281e'), (8, 36, '#8ab050')):
        fr += line(236, 86, 236 + dx, 116 + dy, stroke='#7a7a5a', sw=1.2) + ellipse(236 + dx, 126 + dy, 7, 10, 0, fill=c, stroke=INK, sw=0.8)
    fr += T(200, 'VERDES: tóxicas', 10.5, 82, True, DANG) + T(222, 'maduras: NEGRO mate', 10.5, 136) + T(200, 'dulcamara:', 10.5, 238) + T(216, 'ROJAS', 10.5, 238, True, DANG)
    return pack(
        hoja=(mor_leaf(150, 246, 0, 1.55) + callout(190, 180, 240, 84, 'blanda, ondulada', 'middle') + T(294, 'como de pimiento o berenjena', 10.5, 225 - 10), 'Hoja', 'Ovalada y blanda', 'Hojas ovaladas, blandas, de borde ondulado, sin olor. Los plantones se confunden con los de pimiento y berenjena.'),
        flor=(fl + T(250, 'hierba mora: BLANCA', 10.5, 92) + T(250, 'dulcamara: MORADA', 10.5, 226), 'Flor', 'Como de tomatera', 'Hierba mora: florecitas blancas con un cono amarillo. Dulcamara: moradas, con el mismo cono.'),
        tallo=stem('redondo', '#6a7a4a', 'alternas', 'blando, ramificado', False, 'Tallo', 'Hierba de 20–60 cm', 'Hierba blanda y ramificada de 20 a 60 cm. La dulcamara, en cambio, trepa y es leñosa en la base.'),
        raiz=(root_panel('pivotante', '#e0d4b4', W=8, base=shoot_base(150, 110, '#6a7a4a', 45), labels=((150, 170, 206, 250, 'sale fácil a mano'),)), 'Raíz', 'Fina, se arranca bien', 'Raíz fina: de joven se arranca con la mano. Hazlo antes de que dé bayas.'),
        fruto=(fr + T(266, 'del tamaño de un guisante'), 'Fruto', 'Racimitos de bolitas', 'Hierba mora: racimitos de bolitas verdes que se vuelven negras y mates. Dulcamara: bayas ovaladas verdes, naranjas y rojas a la vez.'),
        evitar=(ev(nightshade_plant(150, 288, 1.05), 'pequeñas, en RACIMITOS', 'Hierba mora', 'Solanum nigrum: tóxica', belladonna_plant(150, 288, 1.0), 'GRANDES, sobre una estrella', 'Belladona', 'Atropa: MORTAL', 'Las dos son tóxicas', True, False, True),
                ['Las DOS son tóxicas. La belladona es mucho peor: bayas sueltas, grandes como cerezas y brillantes, sobre una estrella verde.', 'Al recoger acelgas, espinacas o guisantes, comprueba que no se ha colado hierba mora. Si un niño ha comido bayas verdes: 91 562 04 20; con sueño o confusión, 112.']))


# ------------------------------------------------------------ MATAPOLL
def dg_flower(x, y, s=1):
    out = radial_flower(x, y, 12 * s, 4, '#fbf6e0', 'oval', center='#e8d8a0', cr=2.6 * s, a0=0.4, sw=0.7)
    return out


def dg_twig(x, y, s=1, top=True, n=34):
    pts = [(x, y), (x + 5 * s, y - 90 * s), (x, y - 190 * s)]
    out = curve(pts, '#8a5a3a', 3 * s)
    for k in range(n):
        t = k / (n - 1)
        px = x + 5 * s * math.sin(math.pi * t)
        a = (1 if k % 2 else -1) * (0.95 - 0.35 * t) + (0.18 if k % 4 < 2 else -0.12)
        out += leaf(px, y - (20 + 165 * t) * s, a, 0.62 * s, 66, 6.5, 'oblanceolada', color='#7a9a78', vein='media', pairs=0, petiole=0, sw=0.6)
    if top:
        for (dx, dy) in ((-20, -200), (-8, -212), (8, -214), (22, -202), (0, -196), (14, -190), (-14, -186)):
            out += line(x, y - 180 * s, x + dx * s, y + dy * s, stroke='#a8a880', sw=1 * s) + dg_flower(x + dx * s, y + dy * s, 0.75 * s)
        for (dx, dy, c) in ((-30, -186, '#d8301e'), (30, -186, '#d8301e'), (32, -172, '#5a1a1a')):
            out += ellipse(x + dx * s, y + dy * s, 5 * s, 6.6 * s, 0, fill=c, stroke=INK, sw=0.7)
    return out


def olivilla(x, y, s=1):
    out = curve([(x, y), (x + 4 * s, y - 100 * s), (x, y - 200 * s)], '#7a6a4a', 3 * s)
    for k in range(15):
        for sd in (-1, 1):
            out += leaf(x + 2 * s, y - (24 + k * 12) * s, sd * 0.95, 0.6 * s, 58, 4, 'lineal', color='#3f6a3a', vein='media', pairs=0, petiole=0, sw=0.6)
    for (h, sd) in ((90, 1), (130, -1), (165, 1)):
        out += labiate_flower(x + sd * 14 * s, y - h * s, 0.42 * s, '#a8b4e4', sd * 0.7)
    return out


def matapoll():
    fl = line(150, 290, 150, 200, stroke='#8a5a3a', sw=4)
    for (dx, dy) in ((-58, 150), (-30, 112), (4, 96), (40, 112), (62, 152), (-16, 152), (24, 156)):
        fl += line(150, 210, 150 + dx, dy, stroke='#a8a880', sw=2) + dg_flower(150 + dx, dy, 2.0)
    tal = curve([(70, 285), (110, 190), (190, 110), (240, 90)], '#8a5a3a', 11) + curve([(110, 190), (128, 224), (152, 250), (188, 262)], '#e0c89a', 5) + curve([(116, 184), (140, 212), (172, 230), (206, 234)], '#e0c89a', 4)
    fr = ''
    for (cx, cy, c) in ((90, 150, '#7aa050'), (150, 165, '#d8301e'), (210, 150, '#4a1414')):
        fr += line(cx, cy - 26, cx, cy - 56, stroke='#a8a880', sw=2) + ellipse(cx, cy, 20, 26, 0, fill=c, stroke=INK, sw=1) + ellipse(cx - 7, cy - 9, 3, 5, 0, fill='#ffffff', stroke='none')
    return pack(
        hoja=(dg_twig(130, 292, 1.12, False) + callout(168, 170, 236, 84, 'JUNTAS y tiesas', 'middle') + T(286, 'no huele', 10.5, 240), 'Hoja', 'Estrecha, muy abundante', 'Hojas estrechas acabadas en punta, muy juntas y tiesas, que cubren toda la rama. No huelen ni sueltan leche.'),
        flor=(fl + T(64, 'perfumada', 10.5, 236) + T(284, 'julio–octubre', 10, 226), 'Flor', 'Blanco crema, 4 puntas', 'Ramilletes de flores blanco crema de cuatro puntas, muy perfumadas, en verano y otoño.'),
        tallo=(tal + callout(152, 250, 196, 290, 'se rasga en TIRAS', 'middle') + T(66, 'muy FLEXIBLE', 11, 226, True), 'Tallo', 'No se parte: se rasga', 'Ramas rectas y muy flexibles: al doblarlas no se parten, la corteza se rasga en tiras. Su savia hace ampollas.'),
        raiz=(root_panel('lenosa', base=shoot_base(150, 110, woody=True, h=50), labels=((150, 165, 206, 258, 'corteza muy irritante'),)), 'Raíz', 'Leñosa: tóxica', 'Raíz leñosa, tan tóxica e irritante como el resto. No la toques sin guantes.'),
        fruto=(fr + T(222, 'de verde a ROJO y casi negro') + T(242, 'QUEMAN la boca', 11.5, 150, True, DANG), 'Fruto', 'Bayas ovaladas', 'Bayas ovaladas pequeñas, de verde a rojo vivo y casi negras, que salen a la vez que las flores. Queman la boca.'),
        evitar=(ev(olivilla(150, 290, 1.0), 'HUELE; hojas de dos en dos', 'Romero', 'Salvia rosmarinus', dg_twig(150, 290, 1.0), 'NO huele; bayas rojas', 'Torvisco', 'Daphne gnidium', 'Romero y torvisco, muy tóxico'),
                ['Frota una hoja: el romero huele con fuerza; el torvisco, no. Y el torvisco no se parte al doblarlo.', 'No uses sus ramas como pinchos ni para remover la comida: quema la boca. Si alguien ha comido bayas: 112.']))


# ------------------------------------------------------------ CARBASSINA
def bry_leaf(x, y, a=0, s=1, color='#6a9a4a'):
    out = line(x, y, *at((0, 34), x, y, a, s), stroke='#7a9a4a', sw=1.8 * s)
    lobes = ((-2.05, 38), (2.05, 38), (-1.05, 52), (1.05, 52), (0, 66))
    for an, L in lobes:
        out += leaf(x, y, a + an, s, L, L * 0.34, 'ovada', 'dentado', teeth=4, tooth=4, color=color, vein='media', pairs=0, petiole=0, sw=1)
    p = at((0, -10), x, y, a, s)
    out += circle(p[0], p[1], 15 * s, fill=color, stroke='none')
    for an, L in lobes:
        e = at((0, -L * 0.9), x, y, a + an, s)
        out += line(x, y, e[0], e[1], stroke=dark(color, 0.4), sw=1 * s)
    rnd = random.Random(6)
    for _ in range(26):
        q = at((rnd.uniform(-26, 26), rnd.uniform(-42, 0)), x, y, a, s)
        out += circle(q[0], q[1], 0.9 * s, fill='#dce8c0', stroke='none')
    return out


def bry_vine(x, y, s=1):
    out = curve([(x - 40 * s, y), (x + 10 * s, y - 70 * s), (x - 16 * s, y - 140 * s), (x + 20 * s, y - 210 * s)], '#7a9a4a', 2.6 * s)
    for (dx, h, a, k) in ((-24, 26, -0.9, 0.62), (6, 72, 1.0, 0.62), (-14, 128, -1.0, 0.58), (4, 180, 0.95, 0.48)):
        out += bry_leaf(*at((0, -22), x + dx * s, y - h * s, a, s), a, k * s)
        out += tendril(x + dx * s, y - h * s, 0.9 * s, -1 if a > 0 else 1)
    for (cx, cy) in ((x - 22 * s, y - 88 * s), (x + 26 * s, y - 150 * s)):
        for k in range(5):
            q = (cx + (k - 2) * 8 * s, cy + (5 - 3 * abs(k - 2)) * s)
            out += circle(q[0], q[1], 5 * s, fill='#d8301e', stroke=INK, sw=0.7)
    return out


def wild_asparagus(x, y, s=1):
    out = ''
    for (dx, L, a) in ((-24, 190, -0.06), (0, 215, 0.02), (26, 170, 0.08)):
        t = at((0, -L), x + dx * s, y, a, s)
        out += line(x + dx * s, y, t[0], t[1], stroke='#5a7a3a', sw=6 * s)
        for k in range(9):
            p = at(((-1) ** k * 2, -20 - k * (L - 50) / 9), x + dx * s, y, a, s)
            out += path(poly(tf([(-3, 0), (0, -9), (3, 0)], p[0], p[1], a + (-1) ** k * 0.3, s)), fill='#8a6a7a', stroke=INK, sw=0.4)
        out += leaf(t[0], t[1] + 16 * s, a, s, 34, 6, 'lanceolada', color='#7a6a7a', vein='media', pairs=0, petiole=0, sw=0.7)
    return out


def carbassina():
    fl = line(150, 290, 150, 200, stroke='#7a9a4a', sw=2.4)
    for (cx, cy, r) in ((95, 150, 34), (205, 140, 34), (150, 90, 26)):
        fl += line(150, 206, cx, cy, stroke='#7a9a4a', sw=1.6) + radial_flower(cx, cy, r, 5, '#e4ecc0', 'ancho', center='#d8c860', cr=5, sw=0.8)
        for k in range(5):
            a = 2 * math.pi * k / 5
            for u in (-0.2, 0, 0.2):
                p, q = at((0, -8), cx, cy, a + u, r / 34), at((0, -28), cx, cy, a + u, r / 34)
                fl += line(p[0], p[1], q[0], q[1], stroke='#5a7a3a', sw=0.9)
    fr = ''
    for k, (dx, dy, c) in enumerate(((-34, 6, '#d8301e'), (-12, 22, '#d8301e'), (14, 20, '#d8301e'), (36, 4, '#e8801e'), (2, 48, '#d8301e'), (-28, 40, '#7aa050'))):
        fr += line(150, 110, 150 + dx, 160 + dy, stroke='#7a9a4a', sw=1.5) + circle(150 + dx, 164 + dy, 13, fill=c, stroke=INK, sw=0.9) + circle(146 + dx, 160 + dy, 2.6, fill='#ffffff', stroke='none')
    rz = soil(96) + path(smooth([(124, 100), (104, 150), (108, 210), (136, 262), (150, 286), (164, 262), (194, 212), (196, 150), (176, 100)]), fill='#e4d8b8', stroke=INK, sw=1.2)
    for k in range(8):
        rz += path(f'M{f(112 + k * 1.2)} {f(126 + k * 17)} q38 9 {f(74 - k * 5)} 0', stroke='#a8986a', sw=0.8)
    rz += shoot_base(150, 100, '#7a9a4a', 40) + callout(190, 180, 246, 262, 'como un NABO', 'middle')
    return pack(
        hoja=(bry_leaf(150, 200, 0, 1.75) + callout(200, 160, 250, 84, 'ÁSPERA', 'middle') + T(290, '5 lóbulos, como de calabacera'), 'Hoja', 'Áspera, en forma de mano', 'Hojas en forma de mano con 5 lóbulos, ásperas por los dos lados, como de calabacera pequeña.'),
        flor=(fl + T(262, 'verdosa,', 10.5, 226) + T(278, 'con venas', 10.5, 226), 'Flor', 'Verdosa con venas', 'Flores verdosas o blanquecinas con venas más oscuras, en ramilletes. Hay plantas macho y plantas hembra.'),
        tallo=(curve([(60, 286), (110, 210), (90, 140), (130, 66)], '#7a9a4a', 6) + tendril(104, 206, 3.0, 1) + tendril(94, 128, 2.6, 1) + callout(132, 180, 226, 220, 'ZARCILLOS como muelles', 'middle') + T(262, 'peludo y blando', 10.5, 214), 'Tallo', 'Trepa con zarcillos', 'Tallo blando y peludo que trepa agarrándose con zarcillos enrollados como muelles.'),
        raiz=(rz, 'Raíz', 'Enorme: muy tóxica', 'Raíz enorme y carnosa, como un nabo. Muy tóxica: su jugo hace ampollas. Se vendía como falsa mandrágora.'),
        fruto=(fr + T(250, 'bolitas ROJAS de 5–8 mm', 10.5, 150, True, DANG) + T(268, 'mayo–septiembre', 10), 'Fruto', 'Bayas rojas en grupitos', 'Bayas redondas en grupitos, de verde a rojo vivo. Atraen a los niños porque parecen grosellas.'),
        evitar=(ev(wild_asparagus(150, 290, 1.0), 'con ESCAMAS; sin hojas', 'Espárrago silvestre', 'Asparagus acutifolius', bryony_shoot(150, 288, 1.25), 'PELUDO, con zarcillos', 'Nueza', 'Bryonia dioica', 'Qué evitar: brotes de nueza'),
                ['PELIGRO: en primavera sus brotes se cogen por espárragos silvestres o por lúpulo. Tira cualquier brote peludo o con zarcillos.', 'Vómitos y diarrea con sangre. Si un niño ha comido bayas: 112, aunque esté bien.']))


SPECS = {'morella': morella, 'matapoll': matapoll, 'carbassina': carbassina}
