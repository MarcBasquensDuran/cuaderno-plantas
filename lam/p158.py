from h6 import *
from p156 import wood
from p14 import yew_twig


def pin_twig(x, y, s=1, L=44, col='#2e4a38', bark='#6a6058'):
    out = line(x, y, x, y - 190 * s, stroke=bark, sw=7 * s)
    for k in range(15):
        yy = y - (14 + k * 12) * s
        for sd in (-1, 1):
            out += needles(x, yy, sd * (0.95 - 0.03 * k), s, 2, L, col, True, sw=1.1)
    return out + needles(x, y - 188 * s, 0, s, 2, L, col, True, sw=1.1) + ellipse(x, y - 194 * s, 5 * s, 10 * s, 0, fill='#a8683a', stroke=INK, sw=0.7)


def pin_cone(x, y, s=1, hooks=False, col='#9a7346', a=0):
    out = ellipse(x, y, 32 * s, 46 * s, a, fill=dark(col, 0.12), stroke=INK, sw=1.1)
    for r in range(7):
        w = 30 * math.cos((r - 3.2) * 0.42)
        n = 5 if r in (2, 3, 4) else 4
        for k in range(n):
            u = (k - (n - 1) / 2) * 2 * w / n
            px, py = at((u, (r - 3) * 12.4), x, y, a, s)
            out += path(smooth(tf([(-7.6, 5), (0, 8), (7.6, 5), (6.6, -4), (0, -7), (-6.6, -4)], px, py, a, s)), fill=light(col, 0.1), stroke=INK, sw=0.7)
            if hooks and u < 6:
                out += path(smooth(tf([(-3, 0), (-9, 1), (-14, 7), (-8, 6), (0, 4)], px, py, a, s)), fill=dark(col, 0.25), stroke=INK, sw=0.6)
            else:
                out += circle(px, py, 1.7 * s, fill=dark(col, 0.35), stroke='none')
    return out


def pin_tree(x, y, s=1, col='#3a5a40', bark='#6a6058', top=None, wide=False, H=220):
    out = path(poly([(x - 9 * s, y), (x - 3 * s, y - (H - 20) * s), (x + 3 * s, y - (H - 20) * s), (x + 9 * s, y)]), fill=bark, stroke=INK, sw=1)
    if top:
        out += path(poly([(x - 6 * s, y - H * 0.45 * s), (x - 3 * s, y - (H - 20) * s), (x + 3 * s, y - (H - 20) * s), (x + 6 * s, y - H * 0.45 * s)]), fill=top, stroke='none')
    n = 7
    for k in range(n):
        yy = y - (H * 0.34 + k * H * 0.105) * s
        w = ((72 if wide else 54) * (1 - k / (n + 0.6)) + 8) * s
        for sd in (-1, 1):
            out += ellipse(x + sd * w * 0.52, yy - 4 * s, w * 0.56, 12 * s, sd * -0.16, fill=(col, light(col, 0.08))[k % 2], stroke=INK, sw=0.6)
    return out + ellipse(x, y - (H - 4) * s, 13 * s, 15 * s, 0, fill=col, stroke=INK, sw=0.6)


def bark_(col, plates, seed=3, w=88):
    rnd = random.Random(seed)
    out = path(poly([(150 - w, 60), (150 + w, 60), (150 + w, 292), (150 - w, 292)]), fill=dark(col, 0.35), stroke=INK, sw=1.4)
    for r in range(7):
        for c in range(4):
            px, py = 150 - w + (c + 0.5) * w / 2, 60 + (r + 0.5) * 33
            k = rnd.uniform(-3, 3)
            out += path(smooth([(px - 20 + k, py - 13), (px + 18, py - 14 + k), (px + 20, py + 12), (px - 18, py + 14 - k)]), fill=plates[(r + c) % len(plates)], stroke=dark(col, 0.45), sw=0.8)
    return out


def male_cones_(x, y, s=1, col='#e0c050'):
    out = pin_twig(x, y, s, 60)
    for k in range(14):
        out += ellipse(x + (-1) ** k * (9 + k % 3 * 3) * s, y - (120 + k * 5) * s, 6 * s, 11 * s, (-1) ** k * 0.6, fill=col, stroke=INK, sw=0.7)
    return out


def nest(x, y, s=1):
    return path(smooth([(x - 30 * s, y), (x - 22 * s, y - 34 * s), (x + 6 * s, y - 42 * s), (x + 30 * s, y - 20 * s), (x + 24 * s, y + 18 * s), (x - 10 * s, y + 26 * s)]), fill='#f4f4ee', stroke='#8a8a80', sw=1.2) + ''.join(curve([(x - 24 * s, y - (k * 9 - 14) * s), (x, y - (k * 10 - 8) * s), (x + 24 * s, y - (k * 8 - 10) * s)], '#c8c8be', 1) for k in range(5))


def cater(x, y, s=1, n=6):
    out = ''
    for c in range(n):
        for j in range(5):
            px, py = x + (c * 40 + j * 7) * s, y + 4 * s * math.sin((c * 40 + j * 7) * 0.09)
            out += circle(px, py, 6 * s, fill='#6a4a2a' if j else '#1e1410', stroke=INK, sw=0.5) + ''.join(line(px, py, px + d * s, py - 11 * s, stroke='#e8a040', sw=0.8) for d in (-3, 0, 3))
    return out


def pi_negre():
    mount = path(poly([(8, 292), (8, 210), (70, 120), (112, 168), (176, 70), (238, 158), (292, 110), (292, 292)]), fill='#b8b8b4', stroke=INK, sw=1) + path(poly([(176, 70), (150, 110), (168, 118), (180, 106), (194, 122), (204, 110)]), fill='#ffffff', stroke='none') + ''.join(pin_tree(42 + k * 36, 288 - (k % 3) * 16, 0.4, '#2e4a38') for k in range(7)) + T(64, 'de 1.600 a 2.400 m', 11, 226, True)
    return pack(
        hoja=(needles(120, 276, -0.12, 1.5, 2, 92, '#2e4a38', True, sw=2) + needles(200, 276, 0.12, 1.5, 2, 92, '#2e4a38', True, sw=2) + T(74, 'cortas y RÍGIDAS', 11.5, 150, True), 'Hoja', 'De 2 en 2, cortas', 'Agujas de dos en dos, cortas, rígidas y verde oscuro.'),
        flor=(male_cones_(150, 290, 1.05), 'Polen', 'No tiene flores', 'No tiene flores: conos amarillos que sueltan polen en junio.'),
        tallo=(mount, 'Dónde vive', 'El último bosque', 'Forma el último bosque antes de la roca.'),
        raiz=(wood('#e8d0a0', '#d8c090', '#b89050', 'anillos APRETADOS: crece despacio', 'muebles, instrumentos y talla'), 'Madera', 'Clara y fina', 'Madera clara de anillos muy apretados, porque crece despacio.'),
        fruto=(pin_cone(150, 166, 1.75, True) + T(284, 'escamas en GANCHO', 12, 150, True), 'Piña', 'Con ganchos', 'Piña torcida, con las escamas en gancho.'),
        evitar=(ev(pin_tree(150, 290, 1.0), 'corteza GRIS hasta arriba', 'Pino negro', 'Pinus uncinata', pin_tree(150, 290, 1.0, '#5f8a7a', '#7a6a5a', '#d8783a'), 'arriba, NARANJA', 'Pino rojo', 'Pinus sylvestris', 'Pino negro y pino rojo', danger=False, neutral=True),
                ['En parques y reservas no se corta ni se recoge nada.', 'Bolsas blancas u orugas en fila: no las toques.']))


def pinassa():
    forest = ''.join(pin_tree(62 + k * 58, 290 - (k % 2) * 8, 0.88, '#3f5f42', '#9a9a92', H=236) for k in range(4))
    dog = path(smooth([(40, 262), (36, 214), (64, 196), (134, 200), (158, 188), (168, 164), (198, 166), (218, 184), (208, 198), (184, 204), (178, 236), (174, 264), (162, 264), (158, 234), (78, 242), (74, 266), (46, 270)]), fill='#c89a62', stroke=INK, sw=1.3) + circle(192, 178, 3, fill=INK, stroke='none')
    return pack(
        hoja=(needles(150, 290, 0, 1.7, 2, 128, '#33553a', True, sw=1.8) + T(250, 'LARGAS: 8–16 cm', 11.5, 226, True), 'Hoja', 'De 2 en 2, largas', 'Agujas de dos en dos, largas, de ocho a dieciséis centímetros.'),
        flor=(bark_('#a8a8a0', ('#b8b8b0', '#a0a098', '#c4c4bc')), 'Corteza', 'Gris PLATEADA', 'Corteza gris plateada en grandes placas.'),
        tallo=(forest, 'Bosque', 'Troncos muy rectos', 'Troncos muy rectos. No rebrota después de un incendio.'),
        raiz=(wood('#d8a878', '#c89868', '#9a6238', 'vigas, tarimas y barcos', 'la resina embota el filo'), 'Madera', 'Corazón rojizo', 'Corazón rojo pálido. La resina embota las herramientas.'),
        fruto=(pin_cone(100, 170, 1.15) + pin_cone(204, 170, 1.15, False, '#b08a58', 0.2) + T(262, 'pequeña, SIN rabillo', 11.5, 150, True), 'Piña', 'Pequeña', 'Piña pequeña, de cuatro a ocho centímetros, sin rabillo.'),
        evitar=(ev(pin_twig(150, 286, 0.88, 56, '#33553a'), 'copa LIMPIA', 'Pino sano', 'pasea tranquilo', pin_twig(150, 230, 0.68, 56, '#33553a') + nest(178, 126, 0.95) + cater(46, 262, 1.0, 5), 'BOLSAS u orugas en FILA', 'Procesionaria', 'puede MATAR a un perro', 'Qué evitar: procesionaria'),
                ['Perro con babas o la lengua hinchada: agua templada SIN frotar y veterinario YA.', 'Persona: ducha y ropa a lavar. Ojos, cara hinchada o ahogo: 112.']))


def la_tuft(x, y, s=1, a=0, col='#8ab060', n=17, L=40):
    return ''.join(line(x, y, *at((0, -L * (0.82 + 0.09 * (k % 3))), x, y, a - 1.45 + 2.9 * k / (n - 1), s), stroke=(col, light(col, 0.15))[k % 2], sw=2.1 * s) for k in range(n)) + ellipse(x, y, 6 * s, 4.6 * s, a, fill='#7a5a3a', stroke=INK, sw=0.7)


def la_twig(x, y, s=1, col='#8ab060', cones=True, hard=False):
    out = line(x, y, x, y - 196 * s, stroke='#a8885a', sw=6 * s)
    for k in range(9):
        out += la_tuft(x + (-1) ** k * 5 * s, y - (18 + k * 21) * s, s, (-1) ** k * 1.25, col, 17, 38)
    if cones:
        for (dx, h) in ((22, 60), (-22, 124)):
            out += la_cone(x + dx * s, y - h * s, 0.62 * s)
    return out + la_tuft(x, y - 196 * s, s, 0, col)


def la_cone(x, y, s=1, col='#a8805a'):
    out = ellipse(x, y - 26 * s, 20 * s, 28 * s, 0, fill=dark(col, 0.1), stroke=INK, sw=1)
    for r in range(5):
        for k in range(3):
            out += path(smooth(tf([(-7, 5), (0, 7), (7, 5), (6, -4), (0, -6), (-6, -4)], x + (k - 1) * 11 * s + (r % 2) * 4 * s - 2 * s, y - (8 + r * 9) * s, 0, s)), fill=light(col, 0.12), stroke=INK, sw=0.6)
    return out


def la_tree(x, y, s=1, mode='oro'):
    out = path(poly([(x - 7 * s, y), (x - 2 * s, y - 214 * s), (x + 2 * s, y - 214 * s), (x + 7 * s, y)]), fill='#8a6a50', stroke=INK, sw=1)
    for k in range(11):
        yy = y - (40 + k * 16) * s
        w = (58 * (1 - k / 11.6) + 4) * s
        for sd in (-1, 1):
            out += curve([(x, yy), (x + sd * w * 0.6, yy + 3 * s), (x + sd * w, yy + 12 * s)], '#8a6a50', 2 * s)
            if mode != 'pelado':
                c = '#e0a830' if mode == 'oro' else '#8ab060'
                out += ''.join(ellipse(x + sd * w * t, yy + (3 + 9 * t) * s, 10 * s, 7 * s, 0, fill=(c, light(c, 0.14))[j % 2], stroke='none') for j, t in enumerate((0.3, 0.55, 0.8, 1.0)))
    return out


def larix():
    fem = line(40, 200, 262, 150, stroke='#a8885a', sw=8)
    for k, (px, py) in enumerate(((84, 188), (150, 174), (214, 160))):
        fem += la_tuft(px - 22, py + 4, 0.75, -0.2)
        for r in range(5):
            for j in range(4):
                fem += path(smooth(tf([(-7, 0), (0, -16), (7, 0)], px + (j - 1.5) * 9, py - 6 - r * 12, (j - 1.5) * 0.3, 1)), fill=('#e0608a', '#d04a78')[(r + j) % 2], stroke=INK, sw=0.6)
    return pack(
        hoja=(la_tuft(150, 210, 2.7, 0, '#8ab060', 25) + T(272, 'de 20 a 40, BLANDAS', 11.5, 150, True), 'Hoja', 'En ramillete', 'Agujas blandas en ramilletes de veinte a cuarenta.'),
        flor=(fem + T(272, 'conos hembra, en abril', 11, 150, True), 'Cono', 'Rosa, como una flor', 'Los conos hembra son rosas en primavera y parecen florecitas.'),
        tallo=(la_tree(80, 266, 0.9) + la_tree(218, 266, 0.9, 'pelado') + T(286, 'otoño', 11, 80, True) + T(286, 'invierno', 11, 218, True), 'Árbol', 'Pierde las agujas', 'Se pone dorado en otoño y se queda pelado en invierno. No está muerto.'),
        raiz=(wood('#c87a4a', '#b86a3a', '#8a4424', 'aguanta FUERA sin tratar', 'fachadas, tejas y barcos'), 'Madera', 'Rojiza y duradera', 'Madera rojiza que aguanta a la intemperie. Usa guantes: se astilla.'),
        fruto=(line(50, 196, 256, 176, stroke='#a8885a', sw=8) + ''.join(la_cone(84 + k * 64, 188 - k * 6, 1.5) for k in range(3)) + T(262, 'pequeñas y derechas', 11.5, 150, True), 'Piña', 'Dura años', 'Piñas pequeñas y derechas que se quedan años en la rama.'),
        evitar=(ev(la_twig(150, 288, 1.0), 'en RAMILLETES; piñas', 'Alerce', 'Larix decidua', yew_twig(150, 288, 1.15), 'en DOS FILAS; bolas rojas', 'Tejo', 'MORTAL', 'Qué evitar: tejo'),
                ['Ninguna infusión con agujas que no conozcas: el tejo mata en horas.', 'Ha comido o bebido tejo: 112 ya.']))


SPECS = {'pi-negre': pi_negre, 'pinassa': pinassa, 'larix': larix}
