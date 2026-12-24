from h6 import *
from p61 import wood_block
from p65 import celtis_leaf, celtis_fruit
from p100 import lab_branch
from p154 import cat_


def me_leaf(x, y, a=0, s=1):
    out = line(x, y, *at((0, -150), x, y, a, s), stroke='#5a7a3a', sw=2.4 * s)
    for (h, L) in ((40, 74), (78, 62), (112, 44)):
        for sd in (-1, 1):
            px, py = at((0, -h), x, y, a, s)
            out += leaflet_set(px, py, a + sd * 0.95, s * L / 74, 7, 72, 8, 26, '#4f8a42', margin='aserrado', sw=0.7)
    return out + leaflet_set(*at((0, -136), x, y, a, s), a, 0.55 * s, 7, 60, 8, 26, '#4f8a42', margin='aserrado', sw=0.7)


def me_flower(x, y, s=1):
    return radial_flower(x, y, 30 * s, 5, '#c0a8e8', 'lanceolado', center='#4a1a5a', cr=5 * s, sw=0.8) + path(poly([(x - 4 * s, y - 2 * s), (x + 4 * s, y - 2 * s), (x + 3 * s, y - 18 * s), (x - 3 * s, y - 18 * s)]), fill='#4a1a5a', stroke=INK, sw=0.6)


def me_berries(x, y, s=1, n=13):
    out = line(x, y, x, y + 40 * s, stroke='#8a7a5a', sw=3 * s)
    rnd = random.Random(8)
    pts = [(rnd.uniform(-46, 46), 44 + rnd.uniform(0, 74)) for _ in range(n)]
    for (dx, dy) in pts:
        out += curve([(x, y + 16 * s), (x + dx * 0.6 * s, y + dy * 0.6 * s), (x + dx * s, y + dy * s)], '#8a7a5a', 1.2 * s)
    return out + ''.join(circle(x + dx * s, y + (dy + 6) * s, 9.5 * s, fill='#e8c850', stroke=INK, sw=0.9) + ellipse(x + (dx - 3) * s, y + (dy + 2) * s, 2.4 * s, 3.4 * s, 0.4, fill='#f8eab0', stroke='none') for (dx, dy) in pts)


def bare_tree(x, y, s=1, berries=True):
    out = path(poly([(x - 11 * s, y), (x - 7 * s, y - 96 * s), (x + 7 * s, y - 96 * s), (x + 11 * s, y)]), fill='#8a7a68', stroke=INK, sw=1)
    ends = ((-84, 166), (-48, 206), (-6, 222), (40, 208), (82, 168))
    for (dx, h) in ends:
        out += curve([(x, y - 90 * s), (x + dx * 0.5 * s, y - (h * 0.76) * s), (x + dx * s, y - h * s)], '#8a7a68', 5 * s)
    return out + (''.join(me_berries(x + dx * s, y - (h - 2) * s, 0.42 * s, 10) for (dx, h) in ends) if berries else '')


def dog_(x, y, s=1):
    return path(smooth([(x - 80 * s, y - 4 * s), (x - 86 * s, y - 54 * s), (x - 58 * s, y - 72 * s), (x + 20 * s, y - 68 * s), (x + 46 * s, y - 80 * s), (x + 56 * s, y - 104 * s), (x + 86 * s, y - 102 * s), (x + 106 * s, y - 84 * s), (x + 96 * s, y - 70 * s), (x + 72 * s, y - 64 * s), (x + 64 * s, y - 30 * s), (x + 58 * s, y - 4 * s), (x + 46 * s, y - 4 * s), (x + 42 * s, y - 34 * s), (x - 40 * s, y - 26 * s), (x - 46 * s, y), (x - 76 * s, y + 4 * s)]), fill='#c89a62', stroke=INK, sw=1.3) + path(smooth([(x + 56 * s, y - 102 * s), (x + 46 * s, y - 84 * s), (x + 52 * s, y - 68 * s), (x + 64 * s, y - 82 * s)]), fill='#9a6a3a', stroke=INK, sw=1) + circle(x + 80 * s, y - 90 * s, 3 * s, fill=INK, stroke='none') + circle(x + 104 * s, y - 84 * s, 4 * s, fill=INK, stroke='none')


def melia():
    return pack(
        hoja=(me_leaf(150, 288, 0, 1.32), 'Hoja', 'Dos veces en pluma', 'Hojas grandes, dos veces divididas en pluma.'),
        flor=(''.join(me_flower(150 + dx, 160 + dy, 0.95) for (dx, dy) in ((-74, -34), (-22, -62), (40, -52), (84, -12), (-50, 28), (8, 4), (58, 48), (-4, 70))) + T(278, 'tubo MORADO oscuro', 11.5, 150, True), 'Flor', 'Lila y perfumada', 'Flores lila con un tubo morado oscuro en el centro.'),
        tallo=(bare_tree(150, 288, 1.0) + T(284, 'en INVIERNO', 11, 232, True), 'Árbol', 'Bolitas todo el invierno', 'En invierno, sin hojas, sigue lleno de bolitas amarillas.'),
        raiz=(wood_block(76, 130, 120, 96, '#c88a5a', '#b87848', grain='#8a4a2a') + T(256, 'buena para muebles y torno', 11.5, 150, True) + T(276, 'NO para cucharas ni juguetes', 11.5, 150, True, DANG), 'Madera', 'Rojiza', 'Madera rojiza y vistosa. No la uses para cucharas ni juguetes.'),
        fruto=(me_berries(118, 58, 1.42, 12) + ellipse(238, 150, 16, 22, 0, fill='#d8c0a0', stroke=INK, sw=1.1) + ''.join(line(238 + d, 131, 238 + d, 169, stroke='#8a6a4a', sw=1.2) for d in (-8, 0, 8)) + T(196, 'hueso con surcos', 10.5, 238) + T(284, 'maduras, las MÁS TÓXICAS', 12, 150, True, DANG), 'Fruto', 'Bola amarilla', 'Bolitas amarillas en racimo. Maduras son lo más tóxico.'),
        evitar=(ev(curve([(40, 92), (150, 72), (260, 92)], '#6a6a5a', 3) + celtis_leaf(84, 92, 2.8, 0.9) + celtis_leaf(214, 92, 3.4, 0.9) + ''.join(celtis_fruit(110 + k * 40, 84, 74, '#2a1e2a', 0.12 - k * 0.12) for k in range(3)), 'NEGRUZCAS, de una en una', 'Almez (lledó)', 'se come', me_berries(150, 66, 1.5, 12), 'AMARILLAS, en racimo', 'Melia', 'TÓXICA', 'Qué evitar: bolitas de melia'),
                ['Niño que ha comido bolitas: 91 562 04 20, y di cuántas. Muy dormido, débil o con convulsiones: 112.', 'Perro que vomita o tiembla: veterinario ya.']))


def mi_leaf(x, y, a=0, s=1):
    out = line(x, y, *at((0, -140), x, y, a, s), stroke='#8aa89a', sw=2.4 * s)
    for k in range(13):
        L = 46 * math.sin(math.pi * (0.2 + 0.72 * k / 13))
        for sd in (-1, 1):
            px, py = at((0, -16 - k * 9.6), x, y, a, s)
            ex, ey = at((sd * L, -16 - k * 9.6 - L * 0.34), x, y, a, s)
            out += line(px, py, ex, ey, stroke='#9ab8aa', sw=5 * s) + line(px, py, ex, ey, stroke='#7a9a8a', sw=0.8 * s)
    return out


def mi_balls(x, y, s=1, a=0, n=16, L=110):
    out = curve([(x, y), at((8, -L * 0.5), x, y, a, s), at((0, -L), x, y, a, s)], '#8aa07a', 2 * s)
    for k in range(n):
        px, py = at(((-1) ** k * (15 + (k * 7) % 10), -10 - k * (L - 12) / n), x, y, a, s)
        r = 9 * s
        out += line(*at((4 * math.sin(k * 0.2), -4 - k * (L - 12) / n), x, y, a, s), px, py, stroke='#8aa07a', sw=1.1 * s)
        out += ''.join(line(px, py, px + r * math.cos(j * 0.7), py + r * math.sin(j * 0.7), stroke='#f8e060', sw=1.1 * s) for j in range(9)) + circle(px, py, r * 0.74, fill='#f4d428', stroke='#c8a018', sw=0.7)
    return out


def mi_tree(x, y, s=1):
    out = path(poly([(x - 10 * s, y), (x - 6 * s, y - 100 * s), (x + 6 * s, y - 100 * s), (x + 10 * s, y)]), fill='#a8a8a0', stroke=INK, sw=1)
    rnd = random.Random(2)
    for k in range(60):
        q = math.sqrt((k + 0.5) / 60)
        px, py = x + 84 * s * q * math.cos(k * 2.4), y - 160 * s + 62 * s * q * math.sin(k * 2.4)
        out += circle(px, py, rnd.uniform(9, 14) * s, fill='#8aaa9a' if k % 3 == 0 else ('#f4d428', '#eccb20')[k % 2], stroke='none')
    return out


def mimosa():
    stump = path(poly([(8, 200), (292, 200), (292, 292), (8, 292)]), fill='#b89468', stroke='none') + line(8, 200, 292, 200, stroke='#7a5a34', sw=2) + path(poly([(124, 202), (128, 150), (176, 150), (180, 202)]), fill='#a8a8a0', stroke=INK, sw=1.2) + ellipse(152, 150, 24, 8, 0, fill='#d8b098', stroke=INK, sw=1.1) + ''.join(mi_leaf(150 + dx, 198, a, 0.55) for (dx, a) in ((-94, -0.2), (-66, 0.1), (-34, -0.3), (36, 0.3), (66, -0.1), (96, 0.2))) + curve([(150, 210), (90, 232), (52, 208)], '#8a6a44', 6) + curve([(150, 210), (212, 234), (250, 208)], '#8a6a44', 6) + T(262, 'cortada, REBROTA por todas partes', 11.5, 150, True, '#2a1a0a') + T(281, 'hay que arrancar la cepa', 11, 150, False, '#2a1a0a')
    left = path(poly([(141, 280), (145, 184), (155, 184), (159, 280)]), fill='#8a7a68', stroke=INK, sw=1) + circle(150, 138, 68, fill='#4f7a4a', stroke=INK, sw=1.1) + ''.join(circle(150 + 58 * math.sqrt((k + 0.5) / 30) * math.cos(k * 2.4), 138 + 58 * math.sqrt((k + 0.5) / 30) * math.sin(k * 2.4), 6, fill='#fbf6e4', stroke='#a8a080', sw=0.5) for k in range(30))
    return pack(
        hoja=(mi_leaf(150, 288, 0, 1.55), 'Hoja', 'Pluma plateada', 'Hojas como plumas muy finas, verde plateadas.'),
        flor=(mi_balls(150, 292, 1.75, 0, 16, 112), 'Flor', 'Pompones en INVIERNO', 'Pompones amarillos y perfumados de enero a marzo.'),
        tallo=(mi_tree(150, 290, 1.08), 'Árbol', 'Amarillo en febrero', 'Árbol de 10 a 20 metros, todo amarillo en febrero.'),
        raiz=(stump, 'Por qué invade', 'Rebrota de raíz', 'Si se corta, rebrota de la cepa y de las raíces. Hay que arrancarla.'),
        fruto=(''.join(path(smooth(tf([(-3, 0), (-9, 14), (-9, 90), (0, 108), (9, 90), (9, 14), (3, 0)], 74 + k * 50, 74 + (k % 2) * 16, 0.12 * (k - 1.5), 1.25)), fill='#8a6a6a', stroke=INK, sw=1) + ''.join(ellipse(*at((0, 24 + j * 14), 74 + k * 50, 74 + (k % 2) * 16, 0.12 * (k - 1.5), 1.25), 5, 7, 0, fill='#5a3e3e', stroke='none') for j in range(5)) for k in range(4)) + T(258, 'no lleves ramas con vainas:', 11.5, 150, True, DANG) + T(276, 'siembran', 11.5, 150, True, DANG), 'Fruto', 'Vaina con semillas', 'Las semillas aguantan muchos años en el suelo.'),
        evitar=(ev(left, 'DE AQUÍ, en flor en febrero', 'Durillo (marfull)', 'planta este', mi_tree(150, 288, 1.0), 'INVASORA', 'Mimosa', 'PROHIBIDO plantarla', 'Qué evitar: plantar mimosa'),
                ['En la península no se puede vender, llevar ni plantar.', 'Si tienes una, corta las flores antes de que hagan vaina.']))


def ar_leaf(x, y, a=0, s=1):
    out = line(x, y, *at((0, 34), x, y, a, s), stroke='#7a9a5a', sw=2.6 * s)
    out += path(smooth(tf([(0, -4), (-22, 6), (-48, -10), (-54, -42), (-34, -76), (0, -88), (34, -76), (54, -42), (48, -10), (22, 6)], x, y, a, s)), fill='#6aa05a', stroke=INK, sw=1)
    return out + ''.join(curve([(x, y - 4 * s), at((d * 0.55, -40), x, y, a, s), at((d, -66 + abs(d) * 0.55), x, y, a, s)], '#4a7a3a', 1.1 * s) for d in (-40, -20, 0, 20, 40))


def ar_branch(x0, y0, x1, y1, n=7, s=1):
    out = line(x0, y0, x1, y1, stroke='#5a4a40', sw=9 * s)
    for k in range(n):
        t = (k + 0.5) / n
        px, py = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        for j, sd in enumerate((-1, 1, -1)):
            ang = math.atan2(y1 - y0, x1 - x0)
            nx, ny = -math.sin(ang) * sd, math.cos(ang) * sd
            q = 13 + j * 7
            out += line(px, py, px + nx * q * s, py + ny * q * s, stroke='#a83a6a', sw=1.3 * s) + pea_flower(px + nx * q * s + (j - 1) * 6 * s, py + ny * q * s, 0.72 * s, ('#d84a9a', '#e06aac')[j % 2], math.atan2(nx, -ny))
    return out


def ar_tree(x, y, s=1):
    out = curve([(x, y), (x - 6 * s, y - 60 * s), (x + 2 * s, y - 104 * s)], '#5a4a40', 13 * s)
    ends = ((-86, 150), (-56, 196), (-8, 212), (44, 200), (86, 156))
    for (dx, h) in ends:
        out += curve([(x, y - 92 * s), (x + dx * 0.5 * s, y - h * 0.78 * s), (x + dx * s, y - h * s)], '#5a4a40', 5 * s)
    rnd = random.Random(4)
    for (dx, h) in ends:
        for k in range(20):
            t = 0.2 + 0.8 * k / 19
            px, py = x + dx * t * s, y - (92 + (h - 92) * t + 12 * math.sin(math.pi * t)) * s
            out += circle(px + rnd.uniform(-11, 11) * s, py + rnd.uniform(-11, 11) * s, 5.6 * s, fill=('#d84a9a', '#e678b4', '#c83a88')[k % 3], stroke='none')
    return out + ''.join(circle(x + rnd.uniform(-9, 8) * s, y - rnd.uniform(36, 96) * s, 5 * s, fill='#d84a9a', stroke='none') for _ in range(12))


def ar_pod(x, y, s=1, a=0):
    return path(smooth(tf([(0, 0), (-13, 16), (-13, 74), (0, 96), (13, 74), (13, 16)], x, y, a, s)), fill='#a84a3a', stroke=INK, sw=1) + ''.join(ellipse(*at((0, 24 + k * 13), x, y, a, s), 5 * s, 4 * s, a, fill='#7a3024', stroke='none') for k in range(4))


def arbre_amor():
    return pack(
        hoja=(ar_leaf(150, 226, 0, 1.75), 'Hoja', 'CORAZÓN', 'Hojas redondas en forma de corazón.'),
        flor=(ar_branch(40, 250, 262, 116, 7, 1.15), 'Flor', 'Pegada a la rama', 'Flores rosas pegadas a la rama y al tronco, antes que las hojas.'),
        tallo=(ar_tree(150, 290, 1.02), 'Árbol', 'Todo rosa en marzo', 'Árbol pequeño que se pone todo rosa en marzo y abril.'),
        raiz=(wood_block(76, 130, 120, 96, '#c8a05a', '#b88c48', grain='#6a4420') + T(256, 'vetas oscuras; pule muy bien', 11.5, 150, True) + T(276, 'torno, chapa y cajitas', 10.5), 'Madera', 'Dura y vistosa', 'Madera dura, de vetas oscuras, buena para torno y chapa.'),
        fruto=(''.join(ar_pod(72 + k * 52, 78 + (k % 2) * 16, 1.45, 0.08 * (k - 1.5)) for k in range(4)) + T(256, 'cuelgan todo el invierno', 11.5, 150, True) + T(276, 'vainas y semillas: no se comen', 10.5), 'Fruto', 'Vaina plana y rojiza', 'Vainas planas y rojizas que cuelgan todo el invierno.'),
        evitar=(ev(ar_branch(66, 262, 226, 96, 5, 1.1), 'flor ROSA en la rama', 'Árbol del amor', 'solo la FLOR', lab_branch(150, 300, 0.86), 'racimos AMARILLOS', 'Lluvia de oro', 'MORTAL', 'Qué evitar: lluvia de oro'),
                ['Del árbol del amor se come solo la flor, y pocas.', 'Ha masticado vainas de lluvia de oro: 91 562 04 20 ya. Vómitos fuertes, sueño o convulsiones: 112.']))


SPECS = {'melia': melia, 'mimosa': mimosa, 'arbre-amor': arbre_amor}
