from h6 import *
from p48 import colchicum


def fan(x, y, a=0, s=1, color='#7ab86a', sori=False):
    pts = [(0, 0), (-13, -10), (-16, -18), (-10, -23), (-7, -21), (-4, -25), (0, -23), (4, -25), (7, -21), (10, -23), (16, -18), (13, -10)]
    out = path(smooth(tf(pts, x, y, a, s), k=0.35), fill=color, stroke=INK, sw=0.7)
    for k in (-0.55, -0.27, 0, 0.27, 0.55):
        out += line(*at((0, -3), x, y, a, s), *at((26 * math.sin(k) * 0.8, -26 * math.cos(k) * 0.75), x, y, a, s), stroke=dark(color, 0.3), sw=0.5)
    if sori:
        for (px, py) in ((-12, -19), (-5, -22), (2, -22.5), (9, -21)):
            c = at((px, py), x, y, a, s)
            out += ellipse(c[0], c[1], 3.4 * s, 1.8 * s, a + px * 0.03, fill='#8a5a2a', stroke=INK, sw=0.4)
    return out


def adi_frond(x, y, a=0, s=1, L=170):
    tip = at((14, -L), x, y, a, s)
    out = curve([(x, y), at((2, -L * 0.5), x, y, a, s), tip], '#1c1414', 2 * s)
    for k in range(7):
        t = 0.32 + 0.62 * k / 6
        b = at((2 + 12 * max(0, t - 0.5) * 2, -L * t), x, y, a, s)
        w = 48 * (1 - (k / 7) ** 1.3) + 4
        for sd in (-1, 1):
            m = max(1, int(w / 15))
            e = at((sd * w, -w * 0.45), b[0], b[1], a, s)
            out += line(*b, *e, stroke='#1c1414', sw=1 * s)
            for j in range(m + 1):
                u = (j + 0.6) / (m + 0.6)
                c = (b[0] + (e[0] - b[0]) * u, b[1] + (e[1] - b[1]) * u)
                out += fan(c[0], c[1], a + sd * (1.1 if j < m and j % 2 else 0.4), 0.62 * s, ('#7ab86a', '#8ac47a')[(j + k) % 2])
    return out + fan(*tip, a, 0.7 * s)


def adi_plant(x, y, s=1):
    out = ''
    for a in (-0.95, -0.45, 0.4, 0.9):
        out += adi_frond(x, y, a, 0.72 * s)
    return out


def trich(x, y, s=1):
    out = ''
    for a in (-0.9, -0.45, 0, 0.45, 0.9):
        out += line(x, y, *at((0, -150), x, y, a, s), stroke='#3a2418', sw=1.6 * s)
        for k in range(13):
            p = at((0, -22 - k * 10), x, y, a, s)
            for sd in (-1, 1):
                q = at((sd * 6, 0), p[0], p[1], a, s)
                out += ellipse(q[0], q[1], (6 - k * 0.25) * s, 3.6 * s, a, fill='#4f8a4a', stroke=INK, sw=0.5)
    return out


def falzia():
    drops = ''.join(path(smooth(tf([(0, -9), (5, 1), (0, 6), (-5, 1)], xx, yy)), fill='#a8d4f0', stroke='#4a7a9a', sw=0.8) for (xx, yy) in ((70, 250), (118, 270), (180, 256), (236, 272)))
    return pack(
        hoja=(adi_frond(140, 278, 0, 1.22), 'Hoja', 'Abanicos en hilos negros', 'Hojitas en forma de abanico, verde claro, sobre rabillos negros y finos como pelo.'),
        flor=(fan(150, 250, 0, 5.6, '#a8c890', True) + T(284, 'esporas en el borde DOBLADO', 10.5), 'Envés', 'Sin flor: esporas', 'No tiene flores. Por debajo, las esporas están en el borde doblado de cada abanico.'),
        tallo=(line(120, 285, 120, 80, stroke='#1c1414', sw=4) + line(123, 285, 123, 80, stroke='#6a5a5a', sw=0.8) + ''.join(line(120, 240 - k * 44, 120 + sd * 40, 222 - k * 44, stroke='#1c1414', sw=1.6) + fan(120 + sd * 40, 222 - k * 44, sd * 0.5, 0.9) for k in range(3) for sd in (-1, 1)) + T(180, 'NEGRO', 11.5, 226, True) + T(196, 'y brillante', 10.5, 226), 'Rabillo', 'Negro, como un pelo', 'Rabillo negro, brillante y sin pelos. De ahí «cabellos de Venus».'),
        raiz=(''.join(line(20 + k * 13, 96, 14 + k * 13, 86, stroke='#8a8274', sw=0.8) for k in range(21)) + line(16, 96, 284, 96, stroke='#8a8274', sw=2) + ''.join(path(smooth([(60 + k * 45, 96), (64 + k * 45, 130 + (k % 2) * 20), (58 + k * 45, 168 + (k % 3) * 14)], False), stroke='#1c1414', sw=1.5) + ''.join(fan((63, 64, 62, 60)[j] + k * 45, 116 + j * 20, sd * 1.9, 0.72) for j in range(4) for sd in (-1, 1)) for k in range(5)) + drops, 'Dónde vive', 'Cuelga donde gotea', 'Cuelga de rocas, fuentes y pozos que gotean. No la arranques: corta unas pocas hojas.'),
        fruto=(fan(150, 232, 0, 4.6) + ''.join(circle(xx, yy, r, fill='#c8e4f6', stroke='#5a8aa8', sw=0.8) + circle(xx - r * 0.3, yy - r * 0.3, r * 0.25, fill='#ffffff', stroke='none') for (xx, yy, r) in ((124, 162, 8), (152, 146, 10), (180, 168, 7), (148, 186, 6))) + T(270, 'el agua RESBALA sin mojarla'), 'Truco', 'No se moja', 'Mójala: el agua hace bolitas y resbala.'),
        evitar=(ev(adi_plant(150, 282, 0.78), 'ABANICOS; rabillo NEGRO', 'Culantrillo', 'Adiantum', fern_frond(100, 250, -0.35, 0.95, 170, 11, 34, '#4f7a3f', False, True) + fern_frond(150, 250, 0.05, 1.05, 175, 11, 34, '#5f8f45', False, True) + fern_frond(200, 250, 0.4, 0.95, 170, 11, 34, '#4f7a3f', False, True), 'GRANDE; en el SUELO', 'Helecho macho', 'TÓXICO', 'Qué evitar: helecho macho, tóxico'),
                ['Si no tiene rabillos negros y abanicos, no es culantrillo. Otros helechos pueden dañar la vista.', 'NO en el embarazo. Visión borrosa o convulsiones: 112.']))


def cet_frond(x, y, a=0, s=1, under=False, L=130):
    c = '#5f8a4a' if not under else '#b8803a'
    out = line(*at((0, 20), x, y, a, s), *at((0, -L), x, y, a, s), stroke='#5a3a20', sw=2 * s)
    n = 9
    for k in range(n):
        for sd in (-1, 1):
            t = (k + (0.5 if sd > 0 else 0)) / n
            w = 23 * math.sin(math.pi * (0.2 + 0.72 * t))
            p = at((sd * w * 0.5, -L * t * 0.95), x, y, a, s)
            out += ellipse(p[0], p[1], w * 0.62 * s, 8.4 * s, a, fill=c, stroke=INK, sw=0.7)
            if under:
                for j in range(4):
                    q = at((sd * w * (0.2 + 0.2 * j), -L * t * 0.95 + (j % 2 * 5 - 2)), x, y, a, s)
                    out += path(poly(tf([(-3, 1), (0, -4), (3, 1)], q[0], q[1], a + sd * 0.6, s), True), fill='#e0b060', stroke='#7a4a1a', sw=0.4)
    out += line(*at((0, 0), x, y, a, s), *at((0, -L * 0.96), x, y, a, s), stroke=dark(c, 0.3), sw=1.2 * s)
    return out + ellipse(*at((0, -L), x, y, a, s), 5 * s, 7 * s, a, fill=c, stroke=INK, sw=0.7)


def cet_plant(x, y, s=1):
    out = ''
    for (a, u, k) in ((-1.15, False, 0.8), (-0.7, True, 0.9), (-0.22, False, 1), (0.25, False, 1), (0.72, True, 0.9), (1.15, False, 0.8)):
        out += cet_frond(x, y, a, 0.78 * s * k, u)
    return out


def curl(x, y, s=1):
    out = path(smooth([(x, y), (x + 6 * s, y - 34 * s), (x + 30 * s, y - 46 * s), (x + 42 * s, y - 26 * s), (x + 26 * s, y - 14 * s), (x + 20 * s, y - 26 * s)], False), stroke='#6a4418', sw=15 * s)
    return out + path(smooth([(x, y), (x + 6 * s, y - 34 * s), (x + 30 * s, y - 46 * s), (x + 42 * s, y - 26 * s), (x + 26 * s, y - 14 * s), (x + 20 * s, y - 26 * s)], False), stroke='#c8903f', sw=12 * s)


def dauradella():
    return pack(
        hoja=(cet_frond(100, 244, 0, 1.25) + cet_frond(205, 244, 0, 1.25, True) + T(290, 'verde y mate', 10.5, 96) + T(290, 'ORO por debajo', 10.5, 208), 'Hoja', 'Verde y oro', 'Lóbulos redondos y alternos. Por debajo, forrada de escamas doradas.'),
        flor=(''.join(path(smooth(tf([(-20, 14), (-14, -10), (0, -30), (14, -10), (20, 14), (0, 20)], 70 + (k % 5) * 40 + (k // 5 % 2) * 14, 112 + (k // 5) * 34, 0, 1.05)), fill=('#e0b060', '#c8904a')[k % 2], stroke='#7a4a1a', sw=0.9) for k in range(20)) + T(284, 'ESCAMAS como tejas (con lupa)', 10.5), 'Envés', 'Sin flor: escamas', 'No tiene flores. Las esporas se esconden bajo las escamas.'),
        tallo=(rock_wall(228) + cet_plant(150, 236, 1.05), 'Planta', 'En la grieta', 'Mata pequeña en grietas de muros y rocas, incluso a pleno sol.'),
        raiz=(rock_wall(228) + curl(84, 234, 0.9) + curl(130, 236, 1.05) + curl(180, 234, 0.9) + T(110, 'SECA: enrollada, enseña el oro', 10.5) + T(128, 'con agua se abre en horas', 10.5), 'Resucita', 'Enrollada en verano', 'En verano se enrolla y parece muerta. Con agua se abre y reverdece.'),
        fruto=(cet_frond(110, 236, 0, 1.15) + line(206, 246, 206, 96, stroke='#6a5a4a', sw=1.4) + line(200, 246, 212, 246, stroke='#6a5a4a', sw=1.4) + line(200, 96, 212, 96, stroke='#6a5a4a', sw=1.4) + T(174, '5–15 cm', 11.5, 244, True) + T(284, 'cabe en la palma de la mano', 10.5), 'Tamaño', 'Pequeña', 'Cada hoja mide entre 5 y 15 centímetros.'),
        evitar=(ev(cet_plant(150, 280, 1.0), 'lóbulo REDONDO; envés de ORO', 'Doradilla', 'Asplenium ceterach', ''.join(fern_frond(xx, 252, a, 0.95, 160, 10, 32, '#5f8f45', True) for (xx, a) in ((112, -0.4), (150, 0), (188, 0.4))), 'lóbulo LARGO; bolitas', 'Polipodio', 'Polypodium', 'Doradilla y polipodio', False, True),
                ['Ninguno de los dos es peligroso. Un helecho grande que sale del suelo sí puede serlo.', 'Dolor de riñón con fiebre o sin poder orinar: 112. La infusión no deshace piedras.']))


def hart(x, y, a=0, s=1, under=False, L=170, W=19):
    c = '#4f9a4a' if not under else '#7ab070'
    pts = [(-3, 0), (-12, 8), (-W, 0), (-W * 1.02, -18), (-W * 0.92, -L * 0.5), (-W * 0.7, -L * 0.85), (0, -L), (W * 0.7, -L * 0.85), (W * 0.92, -L * 0.5), (W * 1.02, -18), (W, 0), (12, 8), (3, 0)]
    out = line(*at((0, 34), x, y, a, s), *at((0, 0), x, y, a, s), stroke='#6a4a30', sw=3 * s)
    out += path(smooth(tf(pts, x, y, a, s)), fill=c, stroke=INK, sw=1)
    out += line(*at((0, 0), x, y, a, s), *at((0, -L * 0.95), x, y, a, s), stroke=dark(c, 0.3), sw=1.6 * s)
    if under:
        for k in range(14):
            yy = -10 - k * (L - 34) / 14
            for sd in (-1, 1):
                out += line(*at((sd * 3.5, yy), x, y, a, s), *at((sd * W * 0.72, yy - 6), x, y, a, s), stroke='#7a4a20', sw=2.6 * s)
    return out


def hart_plant(x, y, s=1):
    out = ''
    for (a, u, k) in ((-1.0, False, 0.82), (1.0, False, 0.82), (-0.5, True, 0.95), (0.55, False, 0.95), (0.02, False, 1.0)):
        b = at((0, -24), x, y, a, s)
        out += hart(b[0], b[1], a, 0.86 * s * k, u)
    return out


def llengua_cervol():
    crook = path(smooth([(150, 285), (150, 190), (162, 130), (196, 118), (206, 146), (184, 158), (178, 142)], False), stroke='#3f7a3a', sw=15) + path(smooth([(150, 285), (150, 190), (162, 130), (196, 118), (206, 146), (184, 158), (178, 142)], False), stroke='#7ac070', sw=11)
    return pack(
        hoja=(hart(150, 250, 0, 1.12, False, 160, 24) + T(290, 'ENTERA; base de corazón', 10.5, 226), 'Hoja', 'Una cinta entera', 'Hoja entera y brillante, como una cinta de 20 a 50 cm, con la base en forma de corazón.'),
        flor=(hart(150, 250, 0, 1.12, True, 160, 26) + T(268, 'RAYAS pardas', 10.5, 238, True), 'Envés', 'Rayas en espiga', 'No tiene flores. Por debajo, rayas pardas en espiga: son las esporas.'),
        tallo=(crook + T(190, 'hoja nueva', 10.5, 80) + T(206, 'ENROLLADA', 10.5, 80), 'Brote', 'Como un báculo', 'Las hojas nuevas salen enrolladas. El cólquico y el lirio de los valles no hacen eso.'),
        raiz=(root_panel('fibrosa', '#4a3628', L=100, base=hart(150, 88, -0.35, 0.42) + hart(150, 88, 0.35, 0.42) + hart(150, 88, 0, 0.46)) + T(284, 'corta y negra; no se arranca', 10.5), 'Raíz', 'Corta y negra', 'Rizoma corto con escamas pardas. En el monte es escasa: no la arranques.'),
        fruto=(rock_wall(238) + hart_plant(150, 246, 0.85), 'Dónde vive', 'Barranco y pozo', 'En barrancos, pozos y bosques muy húmedos, siempre en sombra.'),
        evitar=(ev(hart_plant(150, 285, 0.86), 'RAYAS pardas por debajo', 'Lengua de ciervo', 'cultivada o comprada', colchicum(150, 285, 1.1), 'lisa, SIN rayas; fruto dentro', 'Cólquico', 'Colchicum: MORTAL', 'Qué evitar: cólquico, MORTAL', left_warn=True),
                ['Dale la vuelta: sin rayas pardas no la cojas. El lirio de los valles también tiene hojas lisas y para el corazón.', 'Dudas de cólquico: 112 aunque estés bien. Los síntomas tardan horas.']))


SPECS = {'falzia': falzia, 'dauradella': dauradella, 'llengua-cervol': llengua_cervol}
