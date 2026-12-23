from h6 import *
from p14 import yew_twig
from p100 import bay_twig


def tuft(x, y, a=0, s=1, color='#6a8f8f', n=17, L=40):
    out = path(poly(tf([(-4, 4), (4, 4), (4, -6), (-4, -6)], x, y, a, s)), fill='#8a7058', stroke=INK, sw=0.6)
    for k in range(n):
        an = -1.25 + 2.5 * k / (n - 1)
        p, q = at((0, -5), x, y, a, s), at((L * math.sin(an), -5 - L * math.cos(an)), x, y, a, s)
        out += line(p[0], p[1], q[0], q[1], stroke=color if k % 2 else dark(color, 0.2), sw=1.8 * s)
    return out


def ced_cone(x, y, s=1):
    out = path(smooth([(x - 18 * s, y), (x + 18 * s, y), (x + 23 * s, y - 28 * s), (x + 16 * s, y - 56 * s), (x, y - 62 * s), (x - 16 * s, y - 56 * s), (x - 23 * s, y - 28 * s)]), fill='#a88a5a', stroke=INK, sw=1.1)
    for k in range(9):
        out += curve([(x - 21 * s, y - (5 + k * 6) * s), (x, y - (2 + k * 6) * s), (x + 21 * s, y - (5 + k * 6) * s)], '#7a5f38', 1)
    return out


def ced_twig(x, y, s=1):
    out = curve([(x - 90 * s, y - 60 * s), (x, y - 100 * s), (x + 90 * s, y - 80 * s)], '#8a7058', 6 * s)
    for k in range(8):
        t = k / 7
        bx = x + (-84 + 168 * t) * s
        by = y - (62 + 38 * math.sin(math.pi * min(1, t * 1.05)) + 16 * t) * s
        out += tuft(bx, by, -0.1 + (t - 0.5) * 0.5, 0.72 * s) + (tuft(bx + 8 * s, by + 8 * s, math.pi, 0.55 * s) if k % 2 else '')
    return out + ced_cone(x - 20 * s, y - 108 * s, 0.8 * s) + ced_cone(x + 38 * s, y - 106 * s, 0.8 * s)


def ced_tree(x, y, s=1):
    out = path(poly([(x - 9 * s, y), (x + 9 * s, y), (x + 4 * s, y - 200 * s), (x - 4 * s, y - 200 * s)]), fill='#8a7058', stroke=INK, sw=1)
    for k, (h, w) in enumerate(((60, 100), (95, 92), (130, 78), (162, 62), (190, 40))):
        out += path(smooth([(x - w * s, y - (h - 4) * s), (x - w * 0.5 * s, y - (h + 14) * s), (x, y - (h + 18) * s), (x + w * 0.5 * s, y - (h + 14) * s), (x + w * s, y - (h - 4) * s), (x + w * 0.4 * s, y - (h - 8) * s), (x - w * 0.4 * s, y - (h - 8) * s)]), fill='#5f8585' if k % 2 else '#6f9595', stroke='#3f5f5f', sw=1)
    return out


def plank(x, y, w, h, base, grain, n=7, wavy=6, seed=2):
    out = path(poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)]), fill=base, stroke=INK, sw=1.2)
    rnd = random.Random(seed)
    for k in range(n):
        yy = y + h * (k + 0.5) / n
        out += curve([(x + 1, yy), (x + w * 0.3, yy + rnd.uniform(-wavy, wavy)), (x + w * 0.65, yy + rnd.uniform(-wavy, wavy)), (x + w - 1, yy)], grain, 1.4)
    return out


def cedre():
    return pack(
        hoja=(tuft(110, 210, -0.05, 2.2) + tuft(222, 200, 0.05, 1.4, '#5f8a5a') + T(262, 'RAMILLETES como pinceles', 10.5) + T(280, 'agujas de 2–4 cm, tiesas', 10), 'Hoja', 'En ramilletes', 'Agujas cortas y tiesas en ramilletes como pinceles, verdes o azuladas. No se caen en otoño.'),
        flor=(''.join(ellipse(90 + k * 60, 160, 11, 40, 0, fill='#d8c878', stroke=INK, sw=1) + ''.join(curve([(80 + k * 60, 126 + j * 9), (90 + k * 60, 130 + j * 9), (100 + k * 60, 126 + j * 9)], '#a8944a', 0.8) for j in range(8)) for k in range(3)) + T(230, 'conos con polen, en OTOÑO', 10.5), 'Flor', 'Suelta polen en otoño', 'Conos amarillentos de pie que sueltan mucho polen en septiembre y octubre.'),
        tallo=(ced_tree(150, 288, 1.0), 'Árbol', 'En pisos', 'Árbol enorme con ramas en pisos horizontales y la copa plana de viejo.'),
        raiz=(plank(40, 110, 220, 110, '#d8a868', '#a87840') + T(250, 'amarilla, con anillos marcados') + T(268, 'huele muy bien; ahuyenta la polilla', 10), 'Madera', 'Aromática y duradera', 'Madera blanda a media, de olor fuerte. Buena para armarios, cajas y exterior.'),
        fruto=(line(40, 236, 260, 236, stroke='#8a7058', sw=8) + ced_cone(105, 234, 1.9) + ced_cone(205, 234, 1.5) + T(270, 'BARRIL de pie; se deshace', 10.5), 'Piña', 'De pie, como un barril', 'Piñas en forma de barril, de pie sobre la rama, que se deshacen en el árbol.'),
        evitar=(ev(ced_twig(150, 250, 1.0), 'agujas en RAMILLETE', 'Cedro', 'Cedrus', yew_twig(150, 285, 1.0), 'agujas PLANAS; fruto rojo', 'Tejo', 'Taxus: MORTAL', 'Qué evitar: tejo, MORTAL'),
                ['El tejo, muy usado en parques y setos, tiene agujas planas en dos filas y frutos rojos. No lo trabajes ni lo quemes en casa.', 'El polvo de cedro irrita: mascarilla FFP2. No sirve para cucharas ni tablas: da sabor.']))


def ala_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 62, 18, 'eliptica', 'aserrado', teeth=8, tooth=1.8, color='#4f8a42', pairs=4, petiole=6, sw=0.9, waxy=True)


def ala_twig(x, y, s=1, opp=False, blue=False):
    out = curve([(x, y), (x + 6 * s, y - 100 * s), (x - 2 * s, y - 200 * s)], '#8a7a5a' if not opp else '#8a6a4a', 3.4 * s)
    for k in range(8 if not opp else 6):
        h = 18 + k * (23 if not opp else 30)
        for sd in ((-1) ** k,) if not opp else (-1, 1):
            if opp:
                out += leaf(x + 3 * s, y - h * s, sd * 1.0, 0.82 * s, 72, 20, 'eliptica', color='#3f6f3a', pairs=5, petiole=7, sw=0.9)
            else:
                out += ala_leaf(x + 3 * s, y - h * s, sd * 0.95, 0.9 * s)
    if not opp:
        for (dx, h) in ((-11, 60), (-15, 68), (13, 84), (17, 92), (-10, 108), (12, 132), (16, 140)):
            out += circle(x + dx * s, y - h * s, 5.4 * s, fill=('#c02a2a', '#2a1a1e')[(h // 4) % 2], stroke=INK, sw=0.6)
    if blue:
        for k in range(9):
            a = -1.2 + k * 0.3
            out += line(x, y - 196 * s, x + 34 * s * math.sin(a), y - (196 + 22 * math.cos(a)) * s, stroke='#a85a4a', sw=1) + ellipse(x + 34 * s * math.sin(a), y - (198 + 22 * math.cos(a)) * s, 5.4 * s, 6.6 * s, 0, fill='#2a3a7a', stroke=INK, sw=0.6) + circle(x + (34 * math.sin(a) - 2) * s, y - (200 + 22 * math.cos(a)) * s, 1.5 * s, fill='#a8b8e8', stroke='none')
    return out


def aladern():
    fl = curve([(110, 290), (112, 180), (108, 80)], '#8a7a5a', 4)
    for k in range(6):
        for j in range(5):
            fl += radial_flower(110 + (-1) ** k * (12 + j * 5), 256 - k * 30 - (j % 2) * 9, 6, 5, '#d8e08a', 'lanceolada' if False else 'oval', center='#b8c050', cr=1.4, sw=0.4)
    fl += T(170, 'verdosas,', 10.5, 226) + T(186, 'sin pétalos', 10.5, 226)
    return pack(
        hoja=(ala_leaf(150, 254, 0, 2.6) + T(66, 'ALTERNA; dientecitos', 10.5), 'Hoja', 'Brillante, alterna', 'Hojas brillantes, de una en una, con dientecitos y el borde transparente.'),
        flor=(fl, 'Flor', 'Sin importancia', 'Racimitos de florecitas verdosas, de febrero a abril. Hay plantas macho y plantas hembra.'),
        tallo=stem('redondo', '#8a7a5a', 'alternas', 'verde rojizo de joven', False, 'Tallo', 'De 1 a 5 m', 'Arbusto siempre verde de 1 a 5 metros, muy ramoso.', woody=True, sec='Corte: amarillento'),
        raiz=(plank(40, 110, 220, 110, '#c8a050', '#8a6428', 8, 9) + T(250, 'dura, amarillo parduzca, muy fina', 10.5) + T(268, 'mangos, cucharas, taracea', 10), 'Madera', 'Dura y fina', 'Madera dura de grano fino que pule muy bien. Se raja en rollo: parte las piezas y sella las testas.'),
        fruto=(''.join(circle(80 + (k % 5) * 35, 140 + (k // 5) * 36, 14, fill=('#c02a2a', '#2a1a1e', '#8a1a22')[k % 3], stroke=INK, sw=0.9) + circle(76 + (k % 5) * 35, 135 + (k // 5) * 36, 3, fill='#ffffff', stroke='none') for k in range(10)) + T(226, 'de ROJO a NEGRO') + T(250, 'TÓXICAS: purgan', 12, 150, True, DANG), 'Fruto', 'Bolitas tóxicas', 'Bolitas de 4 a 6 mm, de rojo a negro. Dan vómitos, cólicos y diarrea.'),
        evitar=(ev(ala_twig(150, 290, 1.0), 'hoja ALTERNA, con dientes', 'Aladierno', 'Rhamnus alaternus', ala_twig(150, 290, 1.0, True), 'hoja OPUESTA', 'Labiérnago', 'Phillyrea: otra madera', 'Aladierno y labiérnago', True, True, True),
                ['Sus bayas y su corteza son purgantes fuertes: no se usan en casa. Niño que ha comido varias: 91 562 04 20.', 'No uses ramas verdes con hojas cerca de la comida.']))


def marfull():
    fl = ''
    rnd = random.Random(6)
    for k in range(44):
        a, q = k * 2.4, 96 * math.sqrt((k + 0.5) / 44)
        px, py = 150 + q * math.cos(a), 165 + q * math.sin(a) * 0.62
        fl += radial_flower(px, py, 12, 5, '#fdf8f6', 'ancho', center='#f0e8b0', cr=2.4, sw=0.6) if k % 4 else ellipse(px, py, 5, 7, a, fill='#e090a8', stroke=INK, sw=0.6)
    fr = ''
    for k in range(13):
        a = -1.35 + k * 0.225
        r = 86 + (k % 3) * 14
        cx, cy = 150 + r * math.sin(a), 230 - r * math.cos(a)
        fr += line(150, 232, cx, cy, stroke='#a85a4a', sw=1.6) + ellipse(cx, cy, 11, 14, 0, fill='#2a3a7a', stroke=INK, sw=0.9) + ellipse(cx - 4, cy - 5, 2.6, 4, 0.4, fill='#a8b8f0', stroke='none')
    return pack(
        hoja=(leaf(150, 256, 0, 1.9, 92, 30, 'eliptica', color='#3f6f3a', pairs=6, petiole=10) + T(290, 'OPUESTA; pelillos en el envés', 10.5), 'Hoja', 'Opuesta y oscura', 'Hojas de dos en dos, ovaladas, verde oscuro, con pelillos en el envés.'),
        flor=(fl + T(272, 'capullo ROSA, flor BLANCA; en invierno', 10.5), 'Flor', 'Florece en enero', 'Ramilletes planos de flores blancas con capullos rosados, de diciembre a abril.'),
        tallo=stem('redondo', '#8a6a4a', 'opuestas', 'varas RECTAS', False, 'Tallo', 'De 1 a 4 m', 'Varas rectas y duras: bastones, mangos y cestería gruesa. Sécalas atadas en haz.', woody=True, sec='Corte: rosado'),
        raiz=(plank(40, 110, 220, 110, '#d8a88a', '#b07a5a', 8, 4) + T(250, 'dura, rosada, sin apenas dibujo', 10.5) + T(268, 'solo piezas pequeñas', 10), 'Madera', 'Dura y rosada', 'Madera dura y fina, solo en piezas pequeñas. Se tuerce si se seca deprisa.'),
        fruto=(fr + T(270, 'AZUL metálico: TÓXICAS', 12, 150, True, DANG), 'Fruto', 'Azul metálico', 'Bayas azul metálico, casi negras y brillantes. Dan vómitos y diarrea fuertes.'),
        evitar=(ev(bay_twig(150, 288, 1.0), 'huele a LAUREL; alterna', 'Laurel', 'Laurus nobilis', ala_twig(150, 280, 0.88, True, True), 'no huele; OPUESTA; azul', 'Durillo', 'Viburnum: bayas tóxicas', 'Qué evitar: durillo por laurel'),
                ['En los setos se plantan juntos. Rompe la hoja: si no huele a laurel, no va al guiso.', 'Niño que ha comido bayas azules: 91 562 04 20. Vómitos que no paran o mucho sueño: 112.']))


SPECS = {'cedre': cedre, 'aladern': aladern, 'marfull': marfull}
