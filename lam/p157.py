from h6 import *
from p156 import dome, wood
from p62 import beech_leaf, beech_cupule
from p32 import ash_leaf, ailanthus_branch
from p63 import poplar_leaf
from p17 import birch_bark


def ff_plume(x, y, s=1, n=90):
    out = ''
    rnd = random.Random(int(x))
    for k in range(7):
        a = (k - 3) * 0.36
        out += line(x, y, *at((0, -78), x, y, a, s), stroke='#8aa060', sw=1.6 * s)
    for k in range(n):
        q = math.sqrt((k + 0.5) / n)
        px, py = x + 54 * q * math.cos(k * 2.4) * s, y - (52 + 40 * q * math.sin(k * 2.4)) * s
        a = rnd.random() * 6.28
        for j in range(4):
            out += line(px, py, px + 10 * s * math.cos(a + j * 1.57), py + 10 * s * math.sin(a + j * 1.57), stroke='#fdfcf2', sw=2.4 * s)
        out += circle(px, py, 1.6 * s, fill='#c8c060', stroke='none')
    return out


def freixe_flor():
    dark_ = path(poly([(30, 90), (270, 90), (270, 250), (30, 250)]), fill='#4a6a44', stroke='none')
    buds = line(92, 266, 92, 120, stroke='#9a9a90', sw=11) + ellipse(92, 108, 15, 20, 0, fill='#a8a8a0', stroke=INK, sw=1.1) + ''.join(ellipse(92 + sd * 15, 132, 8, 11, sd * 0.4, fill='#a8a8a0', stroke=INK, sw=1) for sd in (-1, 1)) + line(212, 266, 212, 120, stroke='#8a8a7a', sw=11) + ellipse(212, 108, 15, 20, 0, fill='#1e1c1c', stroke=INK, sw=1.1) + ''.join(ellipse(212 + sd * 15, 132, 8, 11, sd * 0.4, fill='#1e1c1c', stroke=INK, sw=1) for sd in (-1, 1)) + T(76, 'GRIS', 12, 92, True, OK) + T(76, 'NEGRA', 12, 212, True) + T(288, 'de flor', 10.5, 92) + T(288, 'común', 10.5, 212)
    sam = ''.join(line(70 + k * 32, 74, 70 + k * 32, 104, stroke='#8a9a5a', sw=1.4) + path(smooth(tf([(-3, 0), (-9, 40), (-7, 84), (0, 92), (7, 84), (9, 40), (3, 0)], 70 + k * 32, 104 + (k % 2) * 10, 0.05 * (k - 2.5), 1)), fill='#b8a060', stroke=INK, sw=0.9) + ellipse(70 + k * 32, 124 + (k % 2) * 10, 4.4, 14, 0, fill='#8a7038', stroke='none') for k in range(6))
    mano = path(poly([(112, 60), (188, 60), (192, 292), (108, 292)]), fill='#a8a89a', stroke=INK, sw=1.3) + ''.join(line(126, 96 + k * 34, 174, 92 + k * 34, stroke='#5a4a3a', sw=3.4) + path(smooth([(140 + (k % 2) * 16, 96 + k * 34), (135 + (k % 2) * 16, 114 + k * 34), (141 + (k % 2) * 16, 122 + k * 34), (147 + (k % 2) * 16, 114 + k * 34)]), fill='#fdf6dc', stroke=INK, sw=0.8) for k in range(5)) + line(78, 230, 222, 96, stroke=DANG, sw=8)
    left = line(150, 290, 150, 110, stroke='#9a9a90', sw=5) + ''.join(ash_leaf(150, 262 - k * 62, sd * 1.0, 0.5, 7, 130) for k in range(2) for sd in (-1, 1)) + path(poly([(96, 60), (204, 60), (204, 142), (96, 142)]), fill='#5a7a54', stroke='none') + ff_plume(150, 148, 0.82, 60)
    return pack(
        hoja=(ash_leaf(150, 280, 0, 1.35, 7, 150), 'Hoja', 'De 5 a 9 hojuelas', 'Hojas en pluma de cinco a nueve hojuelas, de dos en dos.'),
        flor=(dark_ + ff_plume(150, 250, 1.6, 100) + T(282, 'perfumada, en abril y mayo', 11, 150, True), 'Flor', 'Plumero blanco', 'Plumeros blancos y perfumados en abril y mayo.'),
        tallo=(buds, 'Yema', 'Gris, no negra', 'La yema del fresno de flor es gris. La del común, negra.'),
        raiz=(wood('#e4d4a8', '#d4c498', '#a8945a', 'ELÁSTICA: mangos, bastones, arcos', 'con nudo o grieta, no sirve'), 'Madera', 'Dura y elástica', 'Madera dura y elástica para mangos, bastones y arcos.'),
        fruto=(sam + T(250, 'llaves que vuelan con el viento', 11, 150, True), 'Fruto', 'Lengüetas con ala', 'Semillas con ala que cuelgan en racimos.'),
        evitar=(ev(left, 'flor BLANCA', 'Fresno de flor', 'para mirar y para mangos', mano, 'MANÁ: savia laxante', 'Sangrar el árbol', 'baja el POTASIO', 'Qué evitar: tomar maná por tu cuenta'),
                ['No con Sintrom, digoxina, diuréticos ni en el embarazo.', 'Diarrea fuerte con debilidad o calambres: médico. Urgencias: 112.']))


def cp_leaf(x, y, a=0, s=1, col='#5f9a45'):
    return leaf(x, y, a, s, 96, 38, 'ovada', 'aserrado', teeth=30, tooth=3.2, color=col, pairs=12, petiole=10, sw=1)


def cp_fruit(x, y, s=1, n=5):
    out = line(x, y, x, y + (n * 24 + 10) * s, stroke='#7a9a5a', sw=1.8 * s)
    for k in range(n):
        for sd in (-1, 1):
            px, py = x + sd * 7 * s, y + (14 + k * 24) * s
            for (da, L, w) in ((0, 44, 8), (-0.75, 22, 6), (0.75, 22, 6)):
                out += path(smooth(tf([(-2, 0), (-w, -L * 0.5), (0, -L), (w, -L * 0.5), (2, 0)], px, py, 3.14 - sd * 0.55 + da, s)), fill='#b8c878', stroke=INK, sw=0.7)
            out += ellipse(px, py + 3 * s, 4.4 * s, 5.4 * s, 0, fill='#7a6a3a', stroke=INK, sw=0.7)
    return out


def carpi():
    trunk_ = path(smooth([(96, 292), (108, 220), (92, 150), (110, 58), (190, 58), (206, 140), (190, 214), (208, 292)]), fill='#a0a098', stroke=INK, sw=1.4) + ''.join(curve([(x0, 60), (x0 + d, 150), (x0 - d, 220), (x0 + d, 290)], '#74746c', 3) for (x0, d) in ((126, -8), (144, 8), (160, -6), (178, 9)))
    left = line(150, 60, 150, 284, stroke='#8a7a5a', sw=4) + cp_leaf(150, 150, -0.8, 1.0) + cp_leaf(150, 200, 0.8, 1.0) + cp_fruit(112, 176, 0.7, 4)
    right = line(150, 60, 150, 284, stroke='#8a7a5a', sw=4) + beech_leaf(150, 150, -0.8, 1.15) + beech_leaf(150, 200, 0.8, 1.15) + beech_cupule(108, 246, 0.9)
    return pack(
        hoja=(cp_leaf(150, 258, 0, 1.8), 'Hoja', 'Nervios muy marcados', 'Hojas con nervios muy marcados y borde con doble diente.'),
        flor=(line(60, 74, 240, 74, stroke='#8a7a5a', sw=5) + ''.join(ellipse(90 + (k // 9) * 60 + 2 * math.sin(k), 86 + (k % 9) * 15, 12, 8, 0, fill=('#b8b858', '#a8a84a')[k % 2], stroke=INK, sw=0.6) for k in range(27)) + T(270, 'cuelgan en marzo', 11, 150, True), 'Flor', 'Colas que cuelgan', 'Amentos verdosos que cuelgan en marzo y abril.'),
        tallo=(trunk_, 'Tronco', 'Con «músculos»', 'Tronco gris y liso que parece tener músculos.'),
        raiz=(wood('#f0ead8', '#e0dac8', '#c8c0a8', 'DURÍSIMA: mazos y mangos', 'la mejor leña'), 'Madera', 'Blanca y durísima', 'Madera blanca y durísima. La mejor para mazos, y gran leña.'),
        fruto=(cp_fruit(150, 66, 1.35, 5) + T(290, 'hoja de TRES puntas', 11.5, 226, True), 'Fruto', 'Con hoja de 3 puntas', 'Frutitos con una hoja de tres puntas, en racimos que cuelgan.'),
        evitar=(ev(left, 'borde DENTADO', 'Carpe', 'Carpinus betulus', right, 'borde LISO, con pelitos', 'Haya', 'Fagus sylvatica', 'Carpe y haya', danger=False, neutral=True),
                ['Los dos guardan la hoja seca en invierno: mira el borde.', 'Seca despacio la madera de carpe: se raja con facilidad.']))


def tr_leaf(x, y, a=0, s=1, col='#7aa85a'):
    pts = []
    for k in range(48):
        t = k / 48 * 2 * math.pi
        r = 46 + 3.2 * math.cos(t * 12)
        pts.append((r * math.sin(t), -46 - r * math.cos(t) * 0.94))
    out = line(x, y, *at((0, 66), x, y, a, s), stroke='#a8a860', sw=3 * s) + path(smooth(tf(pts, x, y, a, s)), fill=col, stroke=INK, sw=1)
    return out + line(x, y - 2 * s, *at((0, -84), x, y, a, s), stroke=dark(col, 0.25), sw=1.2 * s) + ''.join(curve([at((0, -4 - k * 16), x, y, a, s), at((sd * 20, -22 - k * 17), x, y, a, s), at((sd * (36 - k * 5), -44 - k * 15), x, y, a, s)], dark(col, 0.25), 0.9 * s) for k in range(3) for sd in (-1, 1))


def tremol():
    shake = tr_leaf(150, 176, 0, 1.3) + ''.join(curve([(150 + sd * (76 + j * 12), 74), (150 + sd * (86 + j * 12), 110), (150 + sd * (76 + j * 12), 148)], '#a8a8a0', 2.4) for sd in (-1, 1) for j in range(2)) + T(284, 'rabillo APLANADO: tiembla', 11.5, 150, True)
    clon = path(poly([(8, 208), (292, 208), (292, 292), (8, 292)]), fill='#b89468', stroke='none') + line(8, 208, 292, 208, stroke='#7a5a34', sw=2) + ''.join(dome(50 + k * 50, 208, 0.5 + 0.1 * (k == 2), ('#e8c840', '#f0d860', '#d8b430'), 210, 40, '#a8b09a') for k in range(5)) + curve([(50, 214), (100, 232), (150, 222), (200, 234), (250, 214)], '#8a6a44', 6) + T(262, 'todos de la MISMA raíz', 12, 150, True, '#2a1a0a') + T(281, 'brota a metros de distancia', 10.5, 150, False, '#2a1a0a')
    spoon = ellipse(92, 116, 30, 40, 0, fill='#f0e6c8', stroke=INK, sw=1.2) + ellipse(92, 114, 21, 30, 0, fill='#e0d4b0', stroke='#b8a878', sw=1) + path(poly([(86, 154), (98, 154), (101, 262), (83, 262)]), fill='#f0e6c8', stroke=INK, sw=1.2) + ellipse(206, 150, 60, 16, 0, fill='#e0d4b0', stroke=INK, sw=1.2) + path(smooth([(146, 150), (156, 194), (184, 216), (228, 216), (256, 194), (266, 150)], False), stroke=INK, sw=1.3) + T(286, 'sin olor ni sabor: cucharas y cuencos', 11, 150, True)
    return pack(
        hoja=(shake, 'Hoja', 'Redonda, y tiembla', 'Hojas casi redondas que tiemblan con la menor brisa.'),
        flor=(line(60, 74, 240, 74, stroke='#8a7a5a', sw=5) + ''.join(ellipse(92 + (k // 11) * 58 + 2 * math.sin(k), 84 + (k % 11) * 13, 13, 8, 0, fill=('#a8909a', '#b8a0a4')[k % 2], stroke='#7a6a70', sw=0.6) for k in range(33)) + T(270, 'peludas, en febrero', 11, 150, True), 'Flor', 'Colas grises', 'Amentos grises y peludos en febrero, antes que las hojas.'),
        tallo=(clon, 'Bosque', 'Un solo árbol', 'Todos los troncos salen de la misma raíz.'),
        raiz=(spoon, 'Madera', 'Para la cocina', 'Madera casi blanca, sin olor ni sabor: cucharas y cuencos.'),
        fruto=(path(poly([(110, 60), (190, 60), (194, 292), (106, 292)]), fill='#a8b09a', stroke=INK, sw=1.3) + ''.join(path(poly([(128 + (k * 29) % 48, 92 + k * 30), (138 + (k * 29) % 48, 84 + k * 30), (148 + (k * 29) % 48, 92 + k * 30), (138 + (k * 29) % 48, 100 + k * 30)]), fill='#4a4a40', stroke='none') for k in range(7)), 'Corteza', 'Lisa, con rombos', 'Corteza verde grisácea y lisa, con marcas en rombo.'),
        evitar=(ev(tr_leaf(150, 190, 0, 1.25), 'REDONDA', 'Álamo temblón', 'Populus tremula', poplar_leaf(150, 210, 0, 1.75), 'en TRIÁNGULO', 'Chopo', 'Populus nigra', 'Álamo temblón y chopo', danger=False, neutral=True),
                ['No lo plantes cerca de casa ni de tuberías.', 'Con alergia a la aspirina, no tomes corteza ni yemas de ningún álamo.']))


SPECS = {'freixe-flor': freixe_flor, 'carpi': carpi, 'tremol': tremol}
