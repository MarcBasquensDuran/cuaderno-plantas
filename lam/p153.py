from h6 import *


def ta_leaf(x, y, a=0, s=1):
    return leaflet_set(x, y, a, s, 11, 120, 6, 34, '#4f8a42', margin='aserrado')


def ta_head(x, y, s=1, col='#e87a1a'):
    out = ''
    for (r, n, c) in ((44, 11, '#a8341a'), (34, 10, col), (23, 8, '#f0a030'), (12, 6, '#f4c040')):
        for k in range(n):
            a = k * 2 * math.pi / n + r
            out += path(smooth(tf([(-3, 0), (-11 * r / 44, -r * 0.7), (-7 * r / 44, -r), (0, -r * 0.92), (7 * r / 44, -r), (11 * r / 44, -r * 0.7), (3, 0)], x, y, a, s)), fill=c, stroke=INK, sw=0.6)
    return out


def ta_plant(x, y, s=1):
    out = line(x, y, x, y - 90 * s, stroke='#6a8a4a', sw=4.4 * s)
    pts = ((-62, 118), (-26, 146), (18, 136), (58, 112))
    for (dx, h) in pts:
        out += curve([(x, y - 40 * s), (x + dx * 0.6 * s, y - h * 0.7 * s), (x + dx * s, y - h * s)], '#6a8a4a', 2.6 * s)
    for (h, a) in ((10, -1.3), (14, 1.3), (36, -1.0), (40, 1.0), (62, -0.7), (66, 0.7), (84, 0)):
        out += ta_leaf(x, y - h * s, a, 0.6 * s)
    return out + ''.join(ta_head(x + dx * s, y - h * s, 0.52 * s) for (dx, h) in pts)


def knots(x, y, s=1, bad=True):
    out = ''
    for (d, L) in ((-46, 84), (-20, 104), (6, 112), (32, 100), (54, 78)):
        out += curve([(x, y), (x + d * 0.6 * s, y + L * 0.5 * s), (x + d * s, y + L * s)], '#e0cca0', 4 * s)
        if bad:
            for t in (0.4, 0.65, 0.88):
                out += ellipse(x + d * t * s, y + L * t * s, 8 * s, 6 * s, 0.4, fill='#d8b880', stroke=INK, sw=0.8)
    return out


def bed(x, y, w, h, n, sc, tom=False):
    out = path(poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)]), fill='#a87a4c', stroke=INK, sw=1.2)
    cols, rows = n
    for r in range(rows):
        for c in range(cols):
            px, py = x + (c + 0.5) * w / cols, y + (r + 0.5) * h / rows
            if tom and (r * cols + c) % 4 != 1:
                out += circle(px, py, 12 * sc, fill='#5f9a45', stroke=INK, sw=0.8) + circle(px + 4 * sc, py + 3 * sc, 4.6 * sc, fill='#d83a2a', stroke=INK, sw=0.5)
            else:
                out += circle(px, py, 9 * sc, fill='#4f8a42', stroke=INK, sw=0.6) + circle(px, py, 5.4 * sc, fill='#e87a1a', stroke=INK, sw=0.5)
    return out


def tagetes():
    return pack(
        hoja=(ta_leaf(150, 284, 0, 1.6), 'Hoja', 'En pluma, dentada', 'Hojas en pluma, muy recortadas, de olor fuerte.'),
        flor=(ta_head(150, 170, 2.0), 'Flor', 'Naranja y granate', 'Flores rizadas naranjas, amarillas o granate.'),
        tallo=(ta_plant(150, 288, 1.15), 'Planta', 'Mata baja', 'Mata baja, de 20 a 40 cm.'),
        raiz=(soil(100) + knots(88, 102, 1.1) + knots(214, 102, 1.0, False) + T(88, 'con nematodos', 11, 88, True, DANG) + T(88, 'raíz sana', 11, 214, True, OK) + T(276, 'raíz con BULTOS: hay nematodos', 11.5, 150, True, '#2a1a0a'), 'El problema', 'Raíces con bultos', 'Si arrancas un tomate y la raíz tiene bultos, hay nematodos.'),
        fruto=(''.join(path(smooth(tf([(-2, 0), (-3, 34), (0, 40), (3, 34), (2, 0)], 74 + k * 30, 150 + (k % 2) * 12, 0.1 * (k - 3), 1.6)), fill='#2a2420', stroke=INK, sw=0.8) + ''.join(line(*at((0, 0), 74 + k * 30, 150 + (k % 2) * 12, 0.1 * (k - 3), 1.6), *at((d, -20), 74 + k * 30, 150 + (k % 2) * 12, 0.1 * (k - 3), 1.6), stroke='#d8c8a0', sw=1.4) for d in (-4, 0, 4)) for k in range(6)) + T(262, 'guarda semilla en octubre', 11.5, 150, True), 'Semilla', 'Palitos negros', 'Semillas negras y largas con un penacho claro.'),
        evitar=(ev(bed(56, 74, 188, 158, (7, 6), 1.15), 'bancal LLENO, 2 meses antes', 'Así funciona', 'y luego, el tomate', bed(56, 74, 188, 158, (5, 4), 1.3, True), 'matas SUELTAS entre tomates', 'Así no quita nada', 'solo adorna', 'Tagetes contra nematodos', danger=False),
                ['Las matas sueltas sirven por la flor, no contra los nematodos.', 'Si te da ampollas al sol tras arrancarla: lava, sombra y médico. Urgencias: 112.']))


def al_ball(x, y, r=26, s=1, col='#ffffff'):
    return ''.join(cross_flower(x + r * math.sqrt((k + 0.5) / 22) * math.cos(k * 2.4), y + r * 0.8 * math.sqrt((k + 0.5) / 22) * math.sin(k * 2.4), r * 0.25, col) for k in range(22))


def al_plant(x, y, s=1):
    out = ''
    pts = ((-92, 26), (-62, 56), (-28, 78), (12, 86), (48, 66), (84, 34), (-44, 28), (30, 38), (-8, 48))
    for (dx, h) in pts:
        out += curve([(x, y), (x + dx * 0.6 * s, y - h * 0.8 * s), (x + dx * s, y - h * s)], '#8aa070', 2 * s)
        for t in (0.35, 0.55, 0.75):
            for sd in (-1, 1):
                out += leaf(x + dx * t * s, y - h * (t + 0.12) * s, dx * 0.01 + sd * 0.9, 0.34 * s, 60, 7, 'lineal', color='#8aa884', vein='media', petiole=0, sw=0.6)
    return out + ''.join(al_ball(x + dx * s, y - h * s, 19 * s) for (dx, h) in pts)


def hoverfly(x, y, s=1, a=0):
    return ''.join(ellipse(*at((d * 15, -7), x, y, a, s), 6 * s, 17 * s, a + d * 1.1, fill='#e4eef4', stroke=INK, sw=0.7) for d in (-1, 1)) + ellipse(*at((0, 9), x, y, a, s), 7 * s, 17 * s, a, fill='#f0c030', stroke=INK, sw=1) + ''.join(line(*at((-6, k), x, y, a, s), *at((6, k), x, y, a, s), stroke='#2a2018', sw=2.6 * s) for k in (3, 9, 15)) + circle(*at((0, -10), x, y, a, s), 8 * s, fill='#8a2a1a', stroke=INK, sw=0.9)


def lettuce(x, y, r=20):
    return ''.join(circle(x + r * 0.5 * math.cos(k * 0.785), y + r * 0.5 * math.sin(k * 0.785), r * 0.55, fill=('#8ac05a', '#a8d070')[k % 2], stroke='#4a7a30', sw=0.8) for k in range(8)) + circle(x, y, r * 0.5, fill='#c8e08a', stroke='#4a7a30', sw=0.8)


def alis():
    row = path(poly([(20, 92), (280, 92), (280, 236), (20, 236)]), fill='#a87a4c', stroke=INK, sw=1.2) + ''.join(lettuce(48 + (k % 5) * 51, 124 + (k // 5) * 78, 21) for k in range(10) if k not in (2, 8)) + al_ball(150, 124, 22) + al_ball(201, 202, 22) + T(262, '1 mata cada 1–2 metros', 12, 150, True) + T(281, 'más matas: lechugas más pequeñas', 10.5)
    aphid = lambda x, y: ellipse(x, y, 7, 5, 0.3, fill='#8ab050', stroke=INK, sw=0.7) + line(x + 5, y - 3, x + 10, y - 7, stroke=INK, sw=0.8)
    help_ = hoverfly(92, 128, 1.9, 0.2) + path(smooth([(178, 150), (196, 132), (226, 136), (248, 152), (238, 166), (206, 168)]), fill='#a8c878', stroke=INK, sw=1.2) + ''.join(aphid(px, py) for (px, py) in ((178, 200), (204, 212), (232, 200), (256, 214), (218, 226))) + T(196, 'el sírfido come néctar', 10.5, 92) + T(118, 'su larva come PULGÓN', 10.5, 212) + T(268, 'no es una avispa: no pica', 11.5, 150, True)
    return pack(
        hoja=(leaf(150, 262, 0, 1.6, 110, 13, 'oblanceolada', color='#8aa884', pairs=4, petiole=2, sw=0.9, hairs=True), 'Hoja', 'Pequeña y grisácea', 'Hojas pequeñas, estrechas y grisáceas.'),
        flor=(al_ball(150, 160, 84) + T(276, 'huele a MIEL', 11.5, 150, True), 'Flor', 'Bola blanca', 'Bolas de florecitas blancas de cuatro pétalos que huelen a miel.'),
        tallo=(al_plant(150, 270, 1.25), 'Planta', 'Alfombra baja', 'Mata baja y ancha que tapa el suelo.'),
        raiz=(row, 'Dónde ponerla', 'Entre las lechugas', 'Una mata cada uno o dos metros, entre las lechugas o las coles.'),
        fruto=(help_, 'Para qué', 'Contra el pulgón', 'Da néctar a los sírfidos. Sus larvas se comen el pulgón.'),
        evitar=(ev(al_plant(150, 260, 0.8) + hoverfly(210, 116, 1.0, 0.4) + hoverfly(98, 128, 0.9, -0.3), 'con FLORES', 'Deja a los sírfidos', 'gratis', al_plant(150, 260, 0.8) + path(poly([(196, 92), (228, 92), (228, 150), (196, 150)]), fill='#d8dce0', stroke=INK, sw=1.1) + path(poly([(200, 78), (218, 78), (218, 92), (206, 92)]), fill='#b3261e', stroke=INK, sw=1) + ''.join(circle(186 - k * 13, 84 + (k * 7) % 30, 2.6, fill='#8a9aa8', stroke='none') for k in range(8)), 'con INSECTICIDA', 'Los matas a todos', 'y vuelve el pulgón', 'Qué evitar: insecticida', danger=True),
                ['Mira las flores un rato al sol: verás moscas a rayas, quietas en el aire.', 'No la cojas de la playa: siémbrala.']))


def cs_leaf(x, y, a=0, s=1):
    out = line(x, y, *at((0, -120), x, y, a, s), stroke='#6a9a5a', sw=1.8 * s)
    for k in range(6):
        px, py = at((0, -16 - k * 17), x, y, a, s)
        for sd in (-1, 1):
            ex, ey = at((sd * (40 - k * 3), -44 - k * 17), x, y, a, s)
            mx, my = (px + ex) / 2, (py + ey) / 2
            out += line(px, py, ex, ey, stroke='#6a9a5a', sw=1.5 * s) + line(mx, my, *at((sd * (32 - k * 3), -24 - k * 17), x, y, a, s), stroke='#6a9a5a', sw=1.2 * s)
    return out


def cs_head(x, y, s=1, col='#e88ac0'):
    out = ''
    for k in range(8):
        out += path(smooth(tf([(-3, -6), (-15, -36), (-13, -56), (-7, -52), (-4, -58), (0, -53), (4, -58), (7, -52), (13, -56), (15, -36), (3, -6)], x, y, k * 0.7854, s)), fill=col if k % 2 else light(col, 0.12), stroke=INK, sw=0.8) + line(*at((0, -12), x, y, k * 0.7854, s), *at((0, -46), x, y, k * 0.7854, s), stroke=dark(col, 0.15), sw=0.8)
    return out + circle(x, y, 11 * s, fill='#f0c030', stroke=INK, sw=0.9) + ''.join(circle(x + 7 * s * math.cos(k), y + 7 * s * math.sin(k), 1.5 * s, fill='#a8701a', stroke='none') for k in range(7))


def cs_plant(x, y, s=1):
    out = line(x, y, x, y - 130 * s, stroke='#7a9a5a', sw=3.4 * s)
    pts = ((-58, 168, '#e88ac0'), (4, 206, '#ffffff'), (58, 176, '#c83a7a'))
    for (dx, h, c) in pts:
        out += curve([(x, y - 70 * s), (x + dx * 0.6 * s, y - h * 0.72 * s), (x + dx * s, y - h * s)], '#7a9a5a', 2 * s)
    for (h, a) in ((10, -1.1), (16, 1.1), (44, -0.95), (52, 0.95), (84, -0.7), (92, 0.7)):
        out += cs_leaf(x, y - h * s, a, 0.62 * s)
    return out + ''.join(cs_head(x + dx * s, y - h * s, 0.52 * s, c) for (dx, h, c) in pts)


def fennel_plant(x, y, s=1):
    out = path(smooth([(x - 14 * s, y), (x - 12 * s, y - 40 * s), (x, y - 60 * s), (x + 12 * s, y - 40 * s), (x + 14 * s, y)]), fill='#dce8c0', stroke=INK, sw=1)
    for (h, a) in ((40, -0.9), (46, 0.9), (56, -0.4), (58, 0.4), (60, 0)):
        out += cs_leaf(x, y - h * s, a, 0.86 * s)
    return out


def cosmos():
    vase = path(smooth([(126, 176), (118, 214), (124, 256), (176, 256), (182, 214), (174, 176)]), fill='#cfe0ea', stroke=INK, sw=1.3) + line(140, 178, 104, 108, stroke='#7a9a5a', sw=2.4) + line(150, 178, 150, 92, stroke='#7a9a5a', sw=2.4) + line(160, 178, 198, 112, stroke='#7a9a5a', sw=2.4) + cs_head(102, 104, 0.62) + cs_head(150, 90, 0.62, '#ffffff') + cs_head(202, 108, 0.62, '#c83a7a') + T(278, 'cuanto más cortas, más da', 11.5, 150, True)
    return pack(
        hoja=(cs_leaf(150, 286, 0, 1.75), 'Hoja', 'Como hilos', 'Hojas finas como hilos.'),
        flor=(cs_head(150, 170, 1.75), 'Flor', 'Ocho pétalos', 'Ocho pétalos anchos con la punta dentada y el centro amarillo.'),
        tallo=(cs_plant(150, 290, 0.98), 'Planta', 'Ligera, hasta 1,2 m', 'Mata ligera, de hasta algo más de un metro.'),
        raiz=(vase, 'Truco', 'Corta flores', 'Cuantas más flores cortas, más salen.'),
        fruto=(''.join(path(smooth(tf([(-3, 0), (-5, 22), (-2, 48), (0, 58), (2, 48), (5, 22), (3, 0)], 78 + k * 36, 108 + (k % 2) * 14, 0.14 * (k - 2), 1.5)), fill='#4a3a2a', stroke=INK, sw=0.9) for k in range(5)) + T(258, 'deja algunas: las comen los jilgueros', 11, 150, True), 'Semilla', 'Palito curvo', 'Semillas oscuras, largas y curvas. Gustan a los jilgueros.'),
        evitar=(ev(fennel_plant(150, 280, 1.15), 'huele a ANÍS; con bulbo', 'Hinojo', 'se come', cs_plant(150, 290, 0.94), 'NO huele a anís', 'Cosmos', 'no es comida', 'Hinojo y cosmos', danger=False),
                ['De joven, sin flor, sus hojas parecen hinojo. Frótalas: si no huele a anís, no es.', 'Dudas: 91 562 04 20. Urgencias: 112.']))


SPECS = {'tagetes': tagetes, 'alis': alis, 'cosmos': cosmos}
