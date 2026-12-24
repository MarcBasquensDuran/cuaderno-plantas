from h6 import *
from p70 import privet, sloe
from p71 import myrtle_branch
from p07 import rosehip


def tro_panicle(x, y, s=1, L=120):
    out = line(x, y, x, y - L * s, stroke='#7a9a5a', sw=2.4 * s)
    for k in range(9):
        t = k / 8
        w = (44 * (1 - t) + 8) * s
        yy = y - L * s * (0.1 + 0.88 * t)
        for sd in (-1, 1):
            out += line(x, yy + 6 * s, x + sd * w, yy - 6 * s, stroke='#7a9a5a', sw=1 * s)
            for j in ((1.0, 0.55) if t < 0.7 else (1.0,)):
                out += radial_flower(x + sd * w * j, yy - 6 * s * j, 9.5 * s, 4, '#fdfcf4', 'oval', center='#e8dc9a', cr=2.2 * s, sw=0.6)
    return out


def troana():
    leaves = line(150, 274, 150, 70, stroke='#8a7a5a', sw=5) + ''.join(leaf(150, 254 - k * 62, sd * 0.95, 1.25, 84, 20, 'eliptica', color='#4a7a42', pairs=5, petiole=5, waxy=True) for k in range(3) for sd in (-1, 1))
    fr = line(150, 268, 150, 90, stroke='#6a5a3a', sw=4)
    for k in range(17):
        sd = (-1) ** k
        w = 58 - k * 2.6
        yy = 244 - k * 9.4
        fr += line(150, yy + 12, 150 + sd * w, yy, stroke='#6a5a3a', sw=1.6) + circle(150 + sd * w, yy, 11.5, fill='#1c1a26', stroke=INK, sw=0.9) + circle(147 + sd * w, yy - 4, 2.8, fill='#ffffff', stroke='none')
    hedge = path(poly([(46, 262), (46, 130), (254, 130), (254, 262)]), fill='#4a7a42', stroke=INK, sw=1.3)
    rnd = random.Random(4)
    for k in range(120):
        hedge += leaf(rnd.uniform(56, 244), rnd.uniform(146, 256), rnd.uniform(-1.4, 1.4), 0.42, 40, 13, 'eliptica', color=('#5a8a4c', '#3f6c38', '#6a9a58')[k % 3], sw=0.5, petiole=1)
    return pack(
        hoja=(leaves + T(290, 'de dos en dos, sin dientes, sin olor', 10.5), 'Hoja', 'Opuesta y lisa', 'Hojas lisas de dos en dos, sin dientes. Al romperlas no huelen.'),
        flor=(tro_panicle(150, 262, 1.35) + T(284, '4 puntas; olor empalagoso', 10.5), 'Flor', 'Racimitos blancos', 'Racimitos de flores blancas de cuatro puntas, de mayo a julio.'),
        tallo=stem('redondo', '#8a7a5a', 'opuestas', 'varas flexibles', False, 'Tallo', 'De 1 a 4 m', 'Arbusto de varas finas y flexibles, de 1 a 4 metros.', woody=True, sec='Corte: leñoso'),
        raiz=(hedge + T(284, 'recórtalo tras la flor: sin bayas', 11, 150, True), 'Seto', 'Recortado, sin bayas', 'En patios con niños, recorta el seto al acabar la flor: así no da bayas.'),
        fruto=(fr + T(284, 'NEGRAS, en RACIMO: vómitos', 11, 150, True, DANG), 'Fruto', 'Racimo negro', 'Bayas negras y brillantes, en racimo, que duran todo el invierno. Dan vómitos y diarrea.'),
        evitar=(ev(myrtle_branch(150, 285, 1.0), 'HUELE; baya con coronita', 'Mirto (murta)', 'Myrtus communis', privet(150, 280, 1.1), 'NO huele; en RACIMO', 'Aligustre', 'TÓXICO', 'Qué evitar: aligustre por mirto'),
                ['Rompe una hoja: el mirto huele; el aligustre, no.', 'Niño que ha comido bayas: 91 562 04 20. Vómitos que no paran o mucho sueño: 112.']))


def evo_fruit(x, y, s=1, opened=True):
    out = line(x, y - 58 * s, x, y - 30 * s, stroke='#8a9a5a', sw=2 * s)
    if opened:
        for (dx, dy) in ((-17, 21), (17, 21), (-6, 27), (8, 26)):
            out += ellipse(x + dx * s, y + dy * s, 9 * s, 12 * s, 0, fill='#f08a1e', stroke=INK, sw=0.9)
    for (cx, cy) in ((-19, -13), (19, -13), (-15, 10), (15, 10)):
        out += ellipse(x + cx * s, y + cy * s, 19 * s, 17 * s, 0, fill='#e0508a', stroke=INK, sw=1.1)
    out += circle(x, y - 4 * s, 13 * s, fill='#e0508a', stroke='none') + line(x, y - 26 * s, x, y + 20 * s, stroke='#a82a5e', sw=1.4 * s) + line(x - 30 * s, y - 2 * s, x + 30 * s, y - 2 * s, stroke='#a82a5e', sw=1.4 * s)
    return out


def evo_leaf(x, y, a=0, s=1, col='#5f9448'):
    return leaf(x, y, a, s, 84, 24, 'eliptica', 'aserrado', teeth=16, tooth=1.6, color=col, pairs=6, petiole=7, sw=0.9)


def evo_twig(x, y, s=1, col='#5f9448'):
    out = curve([(x, y), (x + 4 * s, y - 110 * s), (x - 4 * s, y - 210 * s)], '#6a8a4a', 5 * s)
    for h in (50, 110, 170):
        for sd in (-1, 1):
            out += evo_leaf(x, y - h * s, sd * 1.05, 0.72 * s, col)
    for (dx, h) in ((-34, 62), (36, 72), (-30, 128), (32, 134)):
        out += line(x, y - (h + 34) * s, x + dx * s, y - (h + 14) * s, stroke='#8a9a5a', sw=1.3) + evo_fruit(x + dx * s, y - (h - 14) * s, 0.42 * s)
    return out


def hip_twig(x, y, s=1):
    out = curve([(x, y), (x - 6 * s, y - 110 * s), (x + 8 * s, y - 200 * s)], '#6a8a4a', 5 * s)
    for h in (30, 70, 120, 160):
        sd = 1 if (h // 10) % 2 else -1
        out += path(poly([(x - 2 * s, y - h * s - 6 * s), (x + sd * 14 * s, y - h * s + 4 * s), (x - 2 * s, y - h * s + 6 * s)]), fill='#a86a4a', stroke=INK, sw=0.7)
    out += leaflet_set(x, y - 60 * s, -1.0, 0.7 * s, 5, 90, 13, 32, '#5f9448', 'aserrado') + leaflet_set(x, y - 105 * s, 1.0, 0.7 * s, 5, 90, 13, 32, '#5f9448', 'aserrado')
    for (dx, h, a) in ((-24, 196, -0.4), (30, 206, 0.4), (4, 214, 0)):
        out += line(x, y - 176 * s, x + dx * s, y - h * s, stroke='#6a8a4a', sw=1.5) + rosehip(x + dx * s, y - h * s, 0.85 * s, a=a)
    return out


def evonim():
    fl = curve([(150, 290), (150, 190), (150, 120)], '#6a8a4a', 4)
    for (dx, dy) in ((-62, 104), (62, 104), (0, 84), (-34, 168), (36, 168)):
        fl += line(150, 190 if dy > 150 else 140, 150 + dx, dy, stroke='#8aa060', sw=1.6) + radial_flower(150 + dx, dy, 26, 4, '#e8eccc', 'oval', center='#a8b868', cr=7, stamens=4, stamen_color='#8a3a4a', sw=0.9)
    return pack(
        hoja=(evo_leaf(105, 258, -0.12, 2.0) + evo_leaf(205, 258, 0.12, 2.0, '#b8344a') + T(66, 'verde', 10.5, 92) + T(66, 'ROJA en otoño', 10.5, 214, True), 'Hoja', 'Con dientecitos', 'Hojas de dos en dos con dientecitos finos. En otoño se ponen rojas.'),
        flor=(fl + T(262, '4 pétalos', 10.5, 226), 'Flor', 'Verdosa y pequeña', 'Florecitas verdosas de cuatro pétalos, de abril a junio.'),
        tallo=stem('cuadrado', '#6a8a4a', 'opuestas', 'verde, casi CUADRADO', False, 'Tallo', 'Ramita cuadrada', 'Ramitas verdes con cuatro aristas. Arbusto de 2 a 6 metros.', sec='Corte: cuadrado'),
        raiz=(circle(150, 160, 76, fill='#fbfaf2', stroke='#8a7a5a', sw=2) + line(150, 160, 150, 106, stroke=INK, sw=5) + line(150, 160, 114, 181, stroke=INK, sw=5) + circle(150, 160, 6, fill=INK, stroke='none') + ''.join(line(150 + 66 * math.sin(k * 0.5236), 160 - 66 * math.cos(k * 0.5236), 150 + 74 * math.sin(k * 0.5236), 160 - 74 * math.cos(k * 0.5236), stroke='#8a7a5a', sw=2) for k in range(12)) + T(260, 'TARDA de 8 a 16 horas', 13, 150, True, DANG) + T(278, 'llama aunque esté bien', 10.5), 'Aviso', 'Síntomas tardíos', 'Los síntomas tardan de 8 a 16 horas. No esperes: llama enseguida.'),
        fruto=(evo_fruit(150, 156, 2.1) + T(262, 'ROSA con 4 gajos', 12, 150, True) + T(280, 'semillas NARANJAS: lo más tóxico', 10.5, 150, True, DANG), 'Fruto', 'Bonete rosa', 'Fruto rosa de cuatro gajos que se abre y enseña semillas naranjas.'),
        evitar=(ev(hip_twig(150, 288, 0.9), 'ROJO, entero; pincha', 'Escaramujo', 'Rosa canina', evo_twig(150, 288, 1.0), 'ROSA, de 4 gajos', 'Bonetero', 'MUY TÓXICO', 'Qué evitar: el bonetero'),
                ['Un fruto rosa que se abre en cuatro no se come nunca.', 'Ha comido frutos: 91 562 04 20 ya, sin esperar. Pulso raro, desmayo o convulsiones: 112.']))


def arc_leaf(x, y, a=0, s=1, col='#5f8f48'):
    """Hoja de cornejo: nervios que se curvan hacia la punta."""
    out = leaf(x, y, a, s, 92, 32, 'ovada', color=col, vein='none', petiole=10, sw=1)
    vc = dark(col, 0.4)
    out += line(*at((0, 0), x, y, a, s), *at((0, -88), x, y, a, s), stroke=vc, sw=1.1)
    for k in range(4):
        y0 = -8 - k * 13
        w = (25, 25, 20, 12)[k]
        for sd in (-1, 1):
            out += path(smooth(tf([(0, y0), (sd * w * 0.8, y0 - 14), (sd * w * 0.88, y0 - 32), (sd * w * 0.35, min(y0 - 48, -58) if k < 2 else y0 - 40)], x, y, a, s), False), stroke=vc, sw=0.8)
    return out


def cor_twig(x, y, s=1, fruit=True):
    out = curve([(x, y), (x + 5 * s, y - 100 * s), (x, y - 180 * s)], '#a83a2a', 5.5 * s)
    for h in (40, 95, 145):
        for sd in (-1, 1):
            out += arc_leaf(x + 2 * s, y - h * s, sd * 1.05, 0.72 * s)
    for k in range(11):
        a = -1.25 + k * 0.25
        r = (44 + (k % 3) * 8) * s
        ex, ey = x + r * math.sin(a), y - 176 * s - r * 0.62 * math.cos(a)
        out += line(x, y - 176 * s, ex, ey, stroke='#a85a4a', sw=1.1)
        out += circle(ex, ey, 6.2 * s, fill='#22202e', stroke=INK, sw=0.6) + circle(ex - 2 * s, ey - 2 * s, 1.4 * s, fill='#ffffff', stroke='none') if fruit else radial_flower(ex, ey, 9 * s, 4, '#fdfaf0', 'lanceolada', center='#d8d08a', cr=2 * s, sw=0.5)
    return out


def sloe_twig(x, y, s=1):
    out = curve([(x, y), (x - 5 * s, y - 100 * s), (x + 4 * s, y - 210 * s)], '#4a4038', 5.5 * s)
    for (h, sd) in ((36, 1), (84, -1), (132, 1), (178, -1)):
        out += path(poly([(x, y - (h + 4) * s), (x + sd * 46 * s, y - (h + 22) * s), (x, y - (h - 4) * s)]), fill='#4a4038', stroke=INK, sw=0.7)
    for (h, sd) in ((56, -1), (106, 1), (152, -1), (200, 1)):
        out += leaf(x, y - h * s, sd * 0.9, 0.62 * s, 62, 17, 'obovada', 'aserrado', teeth=10, tooth=1.4, color='#5a8448', pairs=4, petiole=4, sw=0.8)
        out += line(x, y - (h - 8) * s, x + sd * 22 * s, y - (h - 14) * s, stroke='#6a5a3a', sw=1.2) + sloe(x + sd * 30 * s, y - (h - 20) * s, 10 * s)
    return out


def sanguinyol():
    fl = curve([(150, 292), (150, 200)], '#a83a2a', 5)
    rnd = random.Random(8)
    for k in range(26):
        a, q = k * 2.4, 92 * math.sqrt((k + 0.5) / 26)
        px, py = 150 + q * math.cos(a), 150 + q * math.sin(a) * 0.62
        fl += line(150, 214, px, py, stroke='#b8c898', sw=0.8)
    for k in range(26):
        a, q = k * 2.4, 92 * math.sqrt((k + 0.5) / 26)
        fl += radial_flower(150 + q * math.cos(a), 150 + q * math.sin(a) * 0.62, 17, 4, '#fdfaf0', 'lanceolada', center='#d8d08a', cr=3.4, a0=rnd.uniform(0, 1), sw=0.7)
    a = arc_leaf(150, 262, 0, 1.75)
    halves = (f'<g transform="translate(0 0)">' + path(smooth([(150, 262), (96, 232), (92, 186), (120, 178), (150, 184), (182, 176), (208, 186), (204, 232)]), fill='#5f8f48', stroke=INK, sw=1.1)
              + path(smooth([(94, 146), (122, 138), (150, 144), (180, 136), (204, 146), (184, 100), (150, 74), (112, 104)]), fill='#5f8f48', stroke=INK, sw=1.1)
              + ''.join(line(x0, 182 - abs(k % 2) * 2, x0 + 2, 142, stroke='#c8c8c0', sw=1.4) for k, x0 in enumerate((112, 128, 150, 170, 190))) + '</g>')
    win = ''.join(curve([(150 + (k - 3) * 9, 288), (150 + (k - 3) * 20, 180), (150 + (k - 3) * 32, 84 + abs(k - 3) * 10)], '#b8301e', 5) for k in range(7))
    return pack(
        hoja=(arc_leaf(150, 248, 0, 1.85) + T(286, 'nervios que se CURVAN hacia la punta', 10.5), 'Hoja', 'Nervios curvos', 'Hojas de dos en dos, con los nervios curvados hacia la punta.'),
        flor=(fl + T(262, '4 pétalos en punta', 10.5, 224), 'Flor', 'Ramillete blanco', 'Ramilletes planos de flores blancas de cuatro pétalos, en mayo y junio.'),
        tallo=(win + T(66, 'ROJAS en invierno', 11.5, 226, True), 'Ramas', 'Rojas en invierno', 'Ramas rojas en invierno, sobre todo por el lado del sol.'),
        raiz=(halves + T(286, 'al partirla, quedan HILITOS', 11, 150, True), 'Prueba', 'Los hilitos', 'Parte la hoja despacio: entre los dos trozos quedan hilitos blancos.'),
        fruto=(line(150, 288, 150, 226, stroke='#a83a2a', sw=5) + ''.join(line(150, 228, 78 + (k % 5) * 36, 190 - (k // 5) * 44 - (k % 2) * 12, stroke='#a85a4a', sw=1.4) for k in range(10)) + ''.join(circle(78 + (k % 5) * 36, 190 - (k // 5) * 44 - (k % 2) * 12, 15, fill='#22202e', stroke=INK, sw=1) + circle(73 + (k % 5) * 36, 184 - (k // 5) * 44 - (k % 2) * 12, 3.4, fill='#ffffff', stroke='none') for k in range(10)) + T(284, 'no se come', 11, 226, True, WARN), 'Fruto', 'Bolitas negras', 'Ramilletes de bolitas negras amargas. Crudas sientan mal.'),
        evitar=(ev(sloe_twig(150, 288, 1.0), 'azulado, suelto; ESPINAS', 'Endrino', 'Prunus spinosa', cor_twig(150, 282, 0.98), 'en RAMILLETE; sin espinas', 'Cornejo rojo', 'no se come', 'Endrino y cornejo rojo', False),
                ['Sus pelillos dan picor: guantes para podar.', 'Si no sabes qué bolita negra ha comido un niño, trátala como tóxica: 91 562 04 20.']))


SPECS = {'troana': troana, 'evonim': evonim, 'sanguinyol': sanguinyol}
