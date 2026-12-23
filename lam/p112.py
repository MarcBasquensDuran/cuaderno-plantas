from h6 import *
from p05 import cicuta_specimen
from p16 import foxglove_rosette
from p86 import pim_leaf, pim_head


def ang_leaf(x, y, a=0, s=1, color='#6fa84a'):
    out = line(*at((0, 34), x, y, a, s), *at((0, -96), x, y, a, s), stroke='#8ab868', sw=4 * s)
    out += path(smooth(tf([(-3, 34), (-14, 22), (-15, 4), (-4, -10), (4, -10), (15, 4), (14, 22), (3, 34)], x, y, a, s)), fill='#c4dc9a', stroke=INK, sw=1)
    for (h, sd, L) in ((34, -1, 46), (34, 1, 46), (68, -1, 36), (68, 1, 36)):
        b = at((0, -h), x, y, a, s)
        e = at((0, -L), b[0], b[1], a + sd * 1.0, s)
        out += line(b[0], b[1], e[0], e[1], stroke='#8ab868', sw=2 * s)
        for (t, sd2) in ((0.35, -1), (0.35, 1), (0.7, -1), (0.7, 1), (1, 0)):
            c = (b[0] + (e[0] - b[0]) * t, b[1] + (e[1] - b[1]) * t)
            out += leaf(c[0], c[1], a + sd * 1.0 + sd2 * 0.9, s, 30, 11, 'ovada', 'aserrado', teeth=7, tooth=2, color=color, pairs=3, petiole=0, sw=0.7)
    t = at((0, -96), x, y, a, s)
    for an in (-0.8, 0, 0.8):
        out += leaf(t[0], t[1], a + an, s, 38, 14, 'ovada', 'aserrado', teeth=7, tooth=2, color=color, pairs=3, petiole=0, sw=0.7)
    return out


def ang_ball(x, y, r=60, n=22):
    out = ''
    for k in range(n):
        a = -math.pi / 2 + (k - (n - 1) / 2) * (5.0 / (n - 1))
        e = (x + r * math.cos(a), y + r * math.sin(a))
        out += line(x, y, e[0], e[1], stroke='#8ab868', sw=max(0.8, r * 0.018))
        for j in range(7):
            out += circle(e[0] + r * 0.1 * math.cos(j * 0.9), e[1] + r * 0.1 * math.sin(j * 0.9), r * 0.045, fill='#d8e8a0', stroke=INK, sw=0.3)
    return out


def ang_plant(x, y, s=1):
    out = line(x, y, x, y - 160 * s, stroke='#8ab868', sw=9 * s)
    for (h, a, k) in ((26, -1.05, 0.62), (52, 1.05, 0.62), (92, -0.95, 0.46), (112, 0.95, 0.44)):
        b = at((0, -20), x, y - h * s, a, s)
        out += ang_leaf(b[0], b[1], a, k * s)
    out += ang_ball(x, y - 172 * s, 34 * s, 16)
    for sd in (-1, 1):
        out += line(x, y - 126 * s, x + sd * 46 * s, y - 158 * s, stroke='#8ab868', sw=3 * s) + ang_ball(x + sd * 46 * s, y - 160 * s, 20 * s, 12)
    return out


def angelica():
    candy = ''.join(path(poly(tf([(-34, -8), (34, -8), (34, 8), (-34, 8)], 90 + (k % 2) * 110, 130 + (k // 2) * 42, 0.2 * (-1) ** k)), fill='#7ac04a', stroke=INK, sw=1) + ''.join(circle(66 + (k % 2) * 110 + j * 9, 126 + (k // 2) * 42 + (j % 2) * 7, 1.3, fill='#ffffff', stroke='none') for j in range(6)) for k in range(6)) + T(82, 'tallos CONFITADOS', 11.5, 150, True) + T(270, 'solo de planta cultivada por ti', 10.5) + T(286, 'o comprada', 10.5)
    return pack(
        hoja=(ang_leaf(150, 224, 0, 1.4) + T(290, 'vaina HINCHADA que abraza el tallo', 10.5), 'Hoja', 'Gigante, con vaina', 'Hojas enormes, divididas y dentadas, con una vaina hinchada que abraza el tallo.'),
        flor=(line(150, 292, 150, 180, stroke='#8ab868', sw=8) + ang_ball(150, 178, 92, 26), 'Flor', 'Como una bola', 'Sombrillas redondas como bolas, de flores verdosas. Las de la cicuta son planas y blancas.'),
        tallo=stem('redondo', '#8ab868', 'alternas', 'VERDE, SIN manchas', True, 'Tallo', 'Grueso y hueco', 'Tallo muy grueso, hueco y verde, de 1 a 2 metros. Su savia con sol quema la piel.', ribs=12),
        raiz=(root_panel('pivotante', '#b89468', W=20, branches=9, base=shoot_base(150, 110, '#8ab868', 50), labels=((150, 175, 206, 256, 'UNA raíz gruesa'),)), 'Raíz', 'Gruesa y aromática', 'Una raíz gruesa con ramas, que huele a almizcle. La del nabo del diablo es un racimo.'),
        fruto=(candy, 'Cómo se usa', 'En repostería', 'Los tallos tiernos confitados adornan roscones y pasteles.'),
        evitar=(ev(ang_plant(150, 290, 1.0), 'BOLA verdosa; CULTIVADA', 'Angélica', 'solo sembrada o comprada', cicuta_specimen(), 'plana y BLANCA; MANCHAS', 'Cicuta', 'Conium: MORTAL', 'Qué evitar: cicuta, MORTAL'),
                ['NUNCA recojas umbelíferas gigantes junto al agua. También hay nabo del diablo, que mata con un trozo de raíz.', 'Era silvestre y te encuentras mal: 112 YA. Aunque estés bien: 91 562 04 20.']))


def bet_leaf(x, y, a=0, s=1, P=40):
    return leaf(x, y, a, s, 88, 20, 'oblonga', 'festoneado', teeth=12, tooth=3.4, color='#4f8a3f', pairs=7, petiole=P, sw=0.9)


def bet_plant(x, y, s=1):
    out = ''
    for a in (-1.4, -1.0, 1.0, 1.4, -0.6, 0.6):
        b = at((0, -34), x, y, a, s)
        out += bet_leaf(b[0], b[1], a, 0.72 * s, 46)
    for (dx, h) in ((-22, 150), (18, 172)):
        out += curve([(x, y), (x + dx * 0.4 * s, y - h * 0.5 * s), (x + dx * s, y - h * s)], '#7a9a5a', 3 * s)
        for sd in (-1, 1):
            out += bet_leaf(x + dx * 0.55 * s, y - h * 0.58 * s, sd * 0.9, 0.4 * s, 6)
        for k in range(4):
            for sd in (-1, 1):
                out += labiate_flower(x + (dx + sd * 6) * s, y - (h - 4 + k * 9) * s, 0.42 * s, '#c84a8a', sd * 0.6)
    return out


def betonica():
    return pack(
        hoja=(bet_leaf(150, 232, 0, 1.75, 34) + T(66, 'borde FESTONEADO muy regular', 10.5), 'Hoja', 'Festón regular', 'Hojas alargadas con el borde festoneado muy regular, sobre un rabillo largo.'),
        flor=(line(150, 292, 150, 90, stroke='#7a9a5a', sw=5) + ''.join(labiate_flower(150 + sd * 18, 230 - k * 34, 1.1, '#c84a8a', sd * 0.55) for k in range(4) for sd in (-1, 1)), 'Flor', 'Espiga rosa', 'Espiga corta y densa de flores rosa púrpura, de junio a agosto.'),
        tallo=stem('cuadrado', '#7a9a5a', 'opuestas', 'casi SIN hojas', False, 'Tallo', 'Cuadrado', 'Tallo cuadrado de 30 a 70 cm, con solo dos o tres pares de hojas.'),
        raiz=(root_panel('rizoma', '#a88868', base=bet_leaf(150, 100, -0.3, 0.6, 20) + bet_leaf(150, 100, 0.3, 0.6, 20), labels=((150, 142, 206, 256, 'corto; no se arranca'),)), 'Raíz', 'Rizoma corto', 'Rizoma corto. No la arranques: por boca da vómitos.'),
        fruto=(''.join(ellipse(90 + k * 40, 160, 11, 16, 0, fill='#6a4a34', stroke=INK, sw=1) + ellipse(86 + k * 40, 153, 3, 4, 0, fill='#a88a70', stroke='none') for k in range(4)) + T(220, '4 semillitas pardas'), 'Fruto', 'Cuatro semillas', 'Cada flor da cuatro semillitas pardas.'),
        evitar=(ev(bet_plant(150, 285, 1.0), 'FESTÓN; tallo CUADRADO', 'Betónica', 'Betonica officinalis', foxglove_rosette(150, 285, 1.0), 'GRANDE, gris, de terciopelo', 'Dedalera', 'Digitalis: MORTAL', 'Qué evitar: dedalera, MORTAL'),
                ['Recógela solo en flor y con tallo cuadrado. En roseta no te fíes: la dedalera PARA EL CORAZÓN.', 'Un dolor de cabeza muy fuerte y de golpe, o con fiebre y cuello rígido: 112.']))


def bur_head(x, y, s=1, col='#7a1a2a'):
    out = ''
    for r in range(9):
        w = 17 * math.sin(math.pi * (0.14 + 0.76 * r / 8))
        for k in range(5):
            out += circle(x + (k - 2) / 2 * w * s, y - r * 6.4 * s - (k % 2) * 2 * s, 4.4 * s, fill=(col, light(col, 0.18))[(r + k) % 2], stroke='#3a0a14', sw=0.4)
    return out


def bur_plant(x, y, s=1, small=False):
    out = ''
    for a in (-1.2, -0.7, 0.7, 1.2):
        out += pim_leaf(x, y, a, (0.75 if not small else 0.6) * s, 6 if not small else 9)
    for (dx, h) in ((-46, 150), (-8, 190), (30, 165), (56, 130)) if not small else ((-26, 80), (2, 100), (28, 84)):
        out += curve([(x, y), (x + dx * 0.4 * s, y - h * 0.5 * s), (x + dx * s, y - h * s)], '#7a9a5a' if not small else '#a86a5a', 2 * s)
        out += bur_head(x + dx * s, y - h * s, 0.6 * s) if not small else pim_head(x + dx * s, y - (h + 8) * s, 13 * s)
    return out


def pimpinella_gran():
    return pack(
        hoja=(pim_leaf(150, 268, 0, 1.2, 6) + T(100, 'folíolos', 10.5, 236) + T(114, 'con RABILLO', 10.5, 236), 'Hoja', 'Folíolos con rabillo', 'Hojas de 7 a 15 folíolos dentados, cada uno con su rabillo; azuladas por debajo.'),
        flor=(line(150, 292, 150, 230, stroke='#7a9a5a', sw=4) + bur_head(150, 236, 2.6), 'Flor', 'Mora granate', 'Cabezuelas ovaladas granate oscuro, como moras, en verano.'),
        tallo=(bur_plant(150, 285, 1.0), 'Planta', 'Alta, de prado húmedo', 'Tallos finos de 50 a 120 cm que se mueven con el viento.'),
        raiz=(root_panel('rizoma', '#8a5a40', base=shoot_base(150, 135, '#7a9a5a', 70), labels=((150, 142, 206, 256, 'muchos TANINOS'),)), 'Raíz', 'Áspera', 'Rizoma pardo y grueso, muy áspero. Es la parte del uso popular.'),
        fruto=(''.join(ellipse(80 + (k % 5) * 35, 150 + (k // 5) * 36, 7, 11, 0.2, fill='#8a6a4a', stroke=INK, sw=0.8) for k in range(10)) + T(226, 'frutitos con cuatro aristas'), 'Fruto', 'Con aristas', 'Frutitos secos con cuatro aristas.'),
        evitar=(ev(bur_plant(150, 288, 1.0), 'ALTA; mora GRANATE', 'Pimpinela mayor', 'Sanguisorba officinalis', bur_plant(150, 280, 1.15, True), 'BAJA; bolita verde y rosa', 'Pimpinela menor', 'Sanguisorba minor', 'Las dos pimpinelas', False, True),
                ['Las dos se comen en ensalada. Deja la mayoría: de la mayor depende una mariposa protegida.', 'Para una hemorragia, nada de plantas: aprieta 10 minutos y, si no para, 112.']))


SPECS = {'angelica': angelica, 'betonica': betonica, 'pimpinella-gran': pimpinella_gran}
