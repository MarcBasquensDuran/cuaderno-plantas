from h6 import *


def ev_leaf(x, y, a=0, s=1):
    out = leaf(x, y, a, s, 62, 34, 'ovada', 'aserrado', teeth=16, tooth=1.2, color='#6aa04a', pairs=0, petiole=8, sw=0.9)
    return out + ''.join(curve([at((0, 0), x, y, a, s), at((d, -26), x, y, a, s), at((d * 0.7, -48), x, y, a, s)], '#3f6a2a', 1 * s) for d in (-14, 14))


def ev_spine(x, y, s=1, sd=1):
    out = path(poly([(x - 2 * s, y + 3 * s), (x + sd * 30 * s, y - 26 * s), (x + 2 * s, y - 3 * s)]), fill='#8a4a3a', stroke=INK, sw=0.8)
    return out + path(smooth([(x - 3 * s, y + 1 * s), (x + sd * 10 * s, y + 8 * s), (x + sd * 14 * s, y + 20 * s), (x + sd * 7 * s, y + 13 * s), (x + 2 * s, y + 6 * s)]), fill='#a85a48', stroke=INK, sw=0.8)


def ev_hat(x, y, s=1, col='#c8a050'):
    return ellipse(x, y, 34 * s, 12 * s, 0, fill=col, stroke=INK, sw=1.1) + ''.join(line(x + 13 * s * math.cos(k * 0.4488), y + 5 * s * math.sin(k * 0.4488), x + 32 * s * math.cos(k * 0.4488), y + 11 * s * math.sin(k * 0.4488), stroke=dark(col, 0.25), sw=0.8) for k in range(14)) + path(smooth([(x - 13 * s, y - 1 * s), (x - 10 * s, y - 18 * s), (x, y - 24 * s), (x + 10 * s, y - 18 * s), (x + 13 * s, y - 1 * s)]), fill=light(col, 0.12), stroke=INK, sw=1)


def ev_twig(x, y, s=1, fruit=True, n=6):
    pts = [(x + (16 if k % 2 else -16) * s, y - k * 36 * s) for k in range(n)]
    out = path(poly([(x, y + 8 * s)] + pts, False), stroke='#8a5a44', sw=5 * s)
    for k, (px, py) in enumerate(pts[1:]):
        sd = 1 if k % 2 == 0 else -1
        out += ev_leaf(px + sd * 4 * s, py - 4 * s, sd * 0.8, 0.62 * s) + ev_spine(px, py, 1.15 * s, sd) + ev_spine(px, py, 0.9 * s, -sd)
        if fruit and k % 2 == 1:
            out += ev_hat(px + 30 * s, py + 6 * s, 0.52 * s)
    return out


def jujube(x, y, s=1):
    return line(x, y - 34 * s, x, y - 20 * s, stroke='#7a8a4a', sw=2) + ellipse(x, y, 13 * s, 20 * s, 0, fill='#a84a2a', stroke=INK, sw=1) + ellipse(x - 4 * s, y - 7 * s, 3 * s, 5 * s, 0.3, fill='#d8906a', stroke='none')


def espinavessa():
    hedge = ''.join(ev_twig(52 + k * 50, 222, 0.62, False, 5) for k in range(5)) + line(16, 228, 284, 228, stroke='#7a5a34', sw=3) + T(256, 'cerca viva: no la cruza nadie', 11.5, 150, True) + T(276, 'gafas y guantes de cuero', 11.5, 150, True, DANG)
    return pack(
        hoja=(ev_leaf(150, 262, 0, 3.0), 'Hoja', 'Tres nervios', 'Hojas ovaladas con tres nervios desde la base.'),
        flor=(line(150, 292, 150, 200, stroke='#7a9a4a', sw=4) + ''.join(line(150, 214, 150 + 70 * math.cos(k * 0.785 + 0.3), 150 + 56 * math.sin(k * 0.785 + 0.3), stroke='#7a9a4a', sw=1.6) + radial_flower(150 + 70 * math.cos(k * 0.785 + 0.3), 150 + 56 * math.sin(k * 0.785 + 0.3), 19, 5, '#e0d838', 'lanceolado', center='#a8b040', cr=6, sw=0.7) for k in range(8)), 'Flor', 'Amarillo verdosa', 'Ramilletes de florecitas amarillo verdosas, en mayo y junio.'),
        tallo=(ev_twig(150, 284, 1.05), 'Rama', 'En ZIGZAG', 'Ramas en zigzag con espinas de dos en dos.'),
        raiz=(hedge, 'Uso', 'La cerca viva', 'Cerca viva que no cruza nadie. Pódala con gafas y guantes.'),
        fruto=(ev_hat(96, 190, 1.9) + ev_hat(210, 150, 1.9) + T(260, 'como un SOMBRERO', 12, 150, True) + T(280, 'no se come', 10.5), 'Fruto', 'Sombrero mexicano', 'Fruto con forma de sombrero. No se come.'),
        evitar=(ev(line(90, 70, 200, 60, stroke='#8a6a4a', sw=5) + ''.join(jujube(104 + k * 42, 124 + (k % 2) * 30, 1.5) for k in range(3)), 'como una ACEITUNA', 'Azufaifo (gínjol)', 'se come', line(90, 70, 200, 60, stroke='#8a5a44', sw=5) + ev_hat(124, 140, 1.2) + ev_hat(176, 196, 1.2), 'como un SOMBRERO', 'Espina santa', 'no se come', 'Azufaifo y espina santa', danger=False),
                ['Las dos pinchan igual: mira el fruto.', 'Herida honda: lava, y mira la vacuna del tétanos. Dudas: 91 562 04 20. Urgencias: 112.']))


def bu_stem(x, y, s=1, H=150, a=0, droop=0.0, fl=True):
    out = ''
    pts = []
    n = int(H / 7)
    px, py, an = x, y, a
    for k in range(n):
        pts.append((px, py, an))
        px += 7 * s * math.sin(an)
        py -= 7 * s * math.cos(an)
        an += droop / n
    out += path(poly([(p[0], p[1]) for p in pts], False), stroke='#f0ece0', sw=5.4 * s)
    for k, (qx, qy, qa) in enumerate(pts):
        for sd in (-1, 1):
            out += path(smooth(tf([(0, 0), (sd * 6, -3), (sd * 6.4, -9), (sd * 1.4, -12)], qx, qy, qa, s)), fill='#6a8a4a', stroke=INK, sw=0.45)
    if fl:
        for (qx, qy, qa) in pts[-5:]:
            for sd in (-1, 1):
                out += radial_flower(*at((sd * 7, -5), qx, qy, qa, s), 4.4 * s, 4, '#e8d860', 'ancho', center='#c8a830', cr=1.2 * s, sw=0.4)
    return out


def bu_plant(x, y, s=1):
    out = line(x, y, x, y - 40 * s, stroke='#8a7a5a', sw=7 * s)
    for (a, H, d) in ((-0.8, 130, -2.0), (0.8, 130, 2.0), (-0.45, 170, -2.2), (0.45, 170, 2.2), (-0.15, 200, -1.9), (0.15, 200, 1.9), (0, 176, 0.5), (0, 176, -0.5)):
        out += bu_stem(x, y - 34 * s, s, H, a, d)
    return out


def sal_seg(x, y, s=1, H=120, a=0):
    return ''.join(ellipse(*at((0, -8 - k * 15), x, y, a, s), 6.4 * s, 9 * s, a, fill=('#6aa05a', '#7ab068')[k % 2], stroke=INK, sw=0.7) for k in range(int(H / 15)))


def sal_plant_(x, y, s=1):
    return ''.join(sal_seg(x, y, s, H, a) for (a, H) in ((0, 180), (-0.4, 150), (0.4, 150), (-0.8, 120), (0.8, 120)))


def bufalaga():
    close = path(poly([(140, 292), (140, 70), (160, 70), (160, 292)]), fill='#f4f0e6', stroke='#a8a090', sw=1) + ''.join(line(136 + (k * 13) % 28, 78 + k * 7, 144 + (k * 17) % 24, 72 + k * 7, stroke='#ffffff', sw=2) for k in range(30)) + ''.join(path(smooth(tf([(0, 6), (sd * 22, 0), (sd * 26, -26), (sd * 6, -34)], 150 + sd * 9, 268 - k * 34, 0, 1)), fill='#6a8a4a', stroke=INK, sw=1.1) for k in range(6) for sd in (-1, 1))
    rope = ''.join(curve([(60 + 180 * t / 20, 150 + 10 * math.sin(t + p)) for t in range(21)], ('#d8c8a0', '#b8a478', '#c8b68c')[i], 7) for i, p in enumerate((0, 2.1, 4.2))) + T(210, 'antiguas cuerdas de su corteza', 11, 150, True) + T(250, 'al arrancarla: GUANTES y GAFAS', 11.5, 150, True, DANG)
    return pack(
        hoja=(close, 'Hoja', 'Escamas gruesas', 'Hojitas gruesas como escamas, pegadas a un tallo con pelusa blanca.'),
        flor=(''.join(radial_flower(96 + (k % 3) * 56, 116 + (k // 3) * 66, 24, 4, '#e8d860', 'ancho', center='#c8a830', cr=7, sw=0.9) for k in range(6)) + T(262, 'pequeñas, en INVIERNO', 11.5, 150, True), 'Flor', 'Cuatro puntas', 'Florecitas amarillas de cuatro puntas, en invierno.'),
        tallo=(bu_plant(150, 290, 0.86), 'Planta', 'Ramas que cuelgan', 'Mata de ramas blandas que cuelgan.'),
        raiz=(rope, 'Historia', 'Fibra muy fuerte', 'Con su corteza se hacían cuerdas. Hoy no se toca sin guantes.'),
        fruto=(''.join(ellipse(80 + k * 36, 160 + (k % 2) * 16, 9, 12, 0, fill='#7a9a4a', stroke=INK, sw=1) for k in range(5)) + T(226, 'secos y diminutos', 11, 150, True) + T(252, 'TODA la planta es tóxica', 12.5, 150, True, DANG), 'Fruto', 'Seco y diminuto', 'Frutos secos muy pequeños. Toda la planta es tóxica.'),
        evitar=(ev(sal_plant_(150, 280, 0.85), 'JUGOSA, sin pelusa', 'Salicornia', 'se come', bu_plant(150, 276, 0.56), 'SECA, con pelusa blanca', 'Bolaga', 'TÓXICA', 'Qué evitar: bolaga por salicornia'),
                ['Las dos viven junto al mar. Aprieta una ramita: si no suelta agua, no es salicornia.', 'La ha comido: 91 562 04 20. Sangre o mucha debilidad: 112.']))


def fo_leaf(x, y, a=0, s=1, three=False):
    pts = [(0, 0), (-5, -14), (-13, -40), (-12, -56), (-13, -68), (-5, -62), (0, -76), (5, -62), (13, -68), (12, -56), (13, -40), (5, -14)] if three else [(0, 0), (-5, -14), (-13, -40), (-9, -60), (0, -74), (9, -60), (13, -40), (5, -14)]
    return path(smooth(tf(pts, x, y, a, s)) if not three else poly(tf(pts, x, y, a, s)), fill='#6a9a8a', stroke=INK, sw=0.9) + line(x, y, *at((0, -64), x, y, a, s), stroke='#4a7a6a', sw=0.9 * s)


def fo_head(x, y, r=26, s=1):
    out = circle(x, y, r * 0.95, fill='#6a80d0', stroke='none')
    for k in range(60):
        q = math.sqrt((k + 0.5) / 60)
        px, py = x + r * q * math.cos(k * 2.4), y + r * q * math.sin(k * 2.4)
        a = math.atan2(px - x, -(py - y)) if k > 3 else 0
        out += path(smooth(tf([(-2, 0), (-3.4, -9), (0, -14), (3.4, -9), (2, 0)], px, py, a, r / 26)), fill=('#7a90e0', '#8aa0ec', '#6a80d0')[k % 3], stroke=INK, sw=0.35)
    return out


def fo_plant(x, y, s=1):
    out = ''
    for (a, H) in ((-0.8, 120), (0.8, 120), (-0.42, 156), (0.42, 156), (0, 176)):
        tx, ty = at((0, -H), x, y, a, s)
        out += line(x, y, tx, ty, stroke='#8a6a4a', sw=3.4 * s)
        for k in range(int(H / 17)):
            out += fo_leaf(*at((0, -18 - k * 16), x, y, a, s), a + (-1) ** k * 0.8, 0.34 * s, k % 3 == 0)
        out += fo_head(tx, ty - 4 * s, 15 * s)
    return out


def ro_plant(x, y, s=1):
    out = ''
    for (a, H) in ((-0.7, 140), (0.7, 140), (-0.32, 176), (0.32, 176), (0, 190)):
        tx, ty = at((0, -H), x, y, a, s)
        out += line(x, y, tx, ty, stroke='#8a7a5a', sw=3.4 * s)
        for k in range(int(H / 9)):
            for sd in (-1, 1):
                out += leaf(*at((0, -14 - k * 9), x, y, a, s), a + sd * 0.75, 0.42 * s, 62, 5, 'lineal', color='#4f7a5a', vein='media', petiole=0, sw=0.5)
        out += ''.join(pea_flower(*at(((-1) ** k * 6, -H * 0.55 - k * 12), x, y, a, s), 0.4 * s, '#a8b0f0', a + (-1) ** k * 0.8) for k in range(5))
    return out


def foixarda():
    sugar = path(poly([(100, 80), (200, 80), (200, 214), (100, 214)]), fill='#e4e8ec', stroke=INK, sw=1.3) + path(poly([(112, 94), (188, 94), (188, 146), (112, 146)]), fill='#c8dcc0', stroke=INK, sw=1) + text(150, 130, '48', 30, 'middle', weight='bold', fill=DANG) + circle(150, 182, 13, fill='#6a90b8', stroke=INK, sw=1) + T(244, 'con tus pastillas, el azúcar', 11.5, 150, True) + T(262, 'puede bajar DE MÁS', 12, 150, True, DANG)
    return pack(
        hoja=(fo_leaf(100, 250, 0, 2.3) + fo_leaf(202, 250, 0, 2.3, True) + T(284, 'con 1 punta, o con 3', 11.5, 150, True), 'Hoja', 'Dura y azulada', 'Hojas pequeñas, duras y azuladas, con una o tres puntas.'),
        flor=(line(150, 292, 150, 200, stroke='#8a6a4a', sw=6) + fo_head(150, 160, 66), 'Flor', 'Bola AZUL en invierno', 'Bolas de flores azules en pleno invierno.'),
        tallo=(fo_plant(150, 290, 1.08), 'Planta', 'Mata dura', 'Mata dura de 30 a 80 centímetros.'),
        raiz=(sugar, 'Peligro', 'Con diabetes', 'Puede bajar el azúcar de más si ya tomas pastillas.'),
        fruto=(fo_head(150, 150, 0.01) + ''.join(path(smooth(tf([(-3, 0), (-7, -16), (0, -30), (7, -16), (3, 0)], 150 + 44 * math.sqrt((k + 0.5) / 26) * math.cos(k * 2.4), 156 + 36 * math.sqrt((k + 0.5) / 26) * math.sin(k * 2.4), 0.2 * math.cos(k), 1)), fill=('#b89a6a', '#a8885a')[k % 2], stroke=INK, sw=0.7) for k in range(26)) + T(246, 'bola seca y parda', 11, 150, True) + T(268, 'es PURGANTE: no se toma', 12, 150, True, DANG), 'Fruto', 'Bola seca', 'La bola se queda seca y parda. No se toma.'),
        evitar=(ev(ro_plant(150, 284, 0.72), 'AGUJAS; huele mucho', 'Romero', 'se usa', fo_plant(150, 284, 0.74), 'BOLAS azules; sin olor', 'Coronilla de fraile', 'PURGANTE', 'Qué evitar: foixarda por romero'),
                ['Las dos dan flor azul en invierno. Frota una hoja: el romero huele; la foixarda, no.', 'Diarrea fuerte: agua a sorbos y 91 562 04 20. Desmayo o confusión: 112.']))


SPECS = {'espinavessa': espinavessa, 'bufalaga': bufalaga, 'foixarda': foixarda}
