from h6 import *
from p66 import mustard_plant


def yarn(x, y, s=1, col='#c83a2a'):
    out = ''
    for k in range(9):
        d = (k - 4) * 3.4
        out += path(smooth([(x + (d - 16) * s, y - 44 * s), (x + (d * 1.5 - 26) * s, y), (x + (d - 14) * s, y + 44 * s)], False), stroke=(col, dark(col, 0.14), light(col, 0.14))[k % 3], sw=3.4 * s)
        out += path(smooth([(x + (d + 16) * s, y - 44 * s), (x + (d * 1.5 + 26) * s, y), (x + (d + 14) * s, y + 44 * s)], False), stroke=(light(col, 0.14), col, dark(col, 0.14))[k % 3], sw=3.4 * s)
    return out + ellipse(x, y - 46 * s, 33 * s, 9 * s, 0, fill=dark(col, 0.08), stroke=INK, sw=0.8) + ellipse(x, y + 46 * s, 31 * s, 9 * s, 0, fill=dark(col, 0.08), stroke=INK, sw=0.8) + ellipse(x, y, 40 * s, 6 * s, 0, fill=dark(col, 0.25), stroke=INK, sw=0.8)


def dyepot(x, y, s=1, col='#a83020', steam=True):
    out = path(smooth([(x - 66 * s, y - 40 * s), (x - 62 * s, y + 26 * s), (x - 50 * s, y + 42 * s), (x + 50 * s, y + 42 * s), (x + 62 * s, y + 26 * s), (x + 66 * s, y - 40 * s)]), fill='#c8ccd0', stroke=INK, sw=1.3) + ellipse(x, y - 40 * s, 67 * s, 14 * s, 0, fill=col, stroke=INK, sw=1.2)
    out += path(smooth([(x - 66 * s, y - 20 * s), (x - 82 * s, y - 14 * s), (x - 64 * s, y)], False), stroke='#8a8e94', sw=5 * s) + path(smooth([(x + 66 * s, y - 20 * s), (x + 82 * s, y - 14 * s), (x + 64 * s, y)], False), stroke='#8a8e94', sw=5 * s)
    if steam:
        out += ''.join(curve([(x + (k - 1) * 30 * s, y - 58 * s), (x + ((k - 1) * 30 - 6) * s, y - 72 * s), (x + ((k - 1) * 30 + 4) * s, y - 86 * s), (x + ((k - 1) * 30 - 2) * s, y - 98 * s)], '#b8b8b0', 2) for k in range(3))
    return out


def cup(x, y, s=1, col='#c8502a'):
    return path(smooth([(x + 38 * s, y - 20 * s), (x + 66 * s, y - 12 * s), (x + 62 * s, y + 16 * s), (x + 34 * s, y + 20 * s)], False), stroke='#8a9aa8', sw=7 * s) + path(poly([(x - 42 * s, y - 36 * s), (x + 42 * s, y - 36 * s), (x + 32 * s, y + 38 * s), (x - 32 * s, y + 38 * s)]), fill='#f4f6f8', stroke=INK, sw=1.3) + ellipse(x, y - 36 * s, 42 * s, 10 * s, 0, fill=col, stroke=INK, sw=1.2) + ''.join(curve([(x + (k - 1) * 18 * s, y - 52 * s), (x + ((k - 1) * 18 - 5) * s, y - 66 * s), (x + ((k - 1) * 18 + 3) * s, y - 80 * s)], '#b8b8b0', 2) for k in range(3))


def nope(x0=70, y0=240, x1=230, y1=92):
    return line(x0, y0, x1, y1, stroke=DANG, sw=8)


def ro_whorl(x, y, s=1, a=0, n=6, L=58, col='#5f9a45'):
    return ''.join(leaf(x, y, a + k * 2 * math.pi / n, s, L, 16, 'lanceolada', 'espinoso', teeth=8, tooth=1.4, color=col, pairs=4, petiole=2, sw=0.8) for k in range(n))


def ro_stem(x, y, s=1, H=200, lean=0, berries=True, col='#5f9a45'):
    out = curve([(x, y), (x + lean * 0.5 * s, y - H * 0.5 * s), (x + lean * s, y - H * s)], '#8aa85a', 3.2 * s)
    n = int(H / 34)
    for k in range(1, n + 1):
        t = k / n
        px, py = x + lean * t * s, y - H * t * s
        for (a, q) in ((-1.45, 1), (1.45, 1), (-0.75, 0.7), (0.75, 0.7)):
            out += leaf(px, py, a, 0.72 * s * q * (1.1 - 0.35 * t), 58, 18, 'lanceolada', 'entero', color=col, pairs=4, petiole=2, sw=0.7)
        if berries and k > n / 2:
            for sd in (-1, 1):
                out += line(px, py, px + sd * 14 * s, py - 14 * s, stroke='#8aa85a', sw=1) + circle(px + sd * 14 * s, py - 16 * s, 4.4 * s, fill='#1e1a22', stroke=INK, sw=0.6) + circle(px + sd * 20 * s, py - 9 * s, 3.6 * s, fill='#f0e060', stroke=INK, sw=0.5)
    return out


def ro_root(x, y, s=1, col='#b84a22'):
    out = ''
    for (dx, L) in ((-60, 84), (-26, 112), (8, 126), (40, 104), (68, 76)):
        out += curve([(x, y), (x + dx * 0.6 * s, y + L * 0.45 * s), (x + dx * s, y + L * s)], dark(col, 0.25), 9 * s) + curve([(x, y), (x + dx * 0.6 * s, y + L * 0.45 * s), (x + dx * s, y + L * s)], col, 6.4 * s)
    return out


def roja():
    st = ''.join(curve([(150, 262 - 8 * i), ((150 + px) / 2, (238 + py) / 2), (px, py)], '#8aa85a', 2.4) for i, (px, py) in enumerate(((150, 212), (116, 166), (182, 168), (96, 112), (206, 116), (150, 92)))) + line(150, 290, 150, 220, stroke='#8aa85a', sw=3.4) + ''.join(radial_flower(px, py, 19, 5, '#f0e060', 'lanceolado', center='#b8a030', cr=4, sw=0.8) for (px, py) in ((96, 112), (150, 92), (206, 116), (116, 166), (182, 168), (150, 212)))
    return pack(
        hoja=(line(150, 290, 150, 76, stroke='#8aa85a', sw=7) + ro_whorl(150, 176, 1.5) + T(284, 'se agarra a la ropa', 11, 222, True), 'Hoja', 'En estrella', 'Hojas en estrella, de cuatro a seis por nudo, ásperas.'),
        flor=(st, 'Flor', 'Estrellitas amarillas', 'Flores amarillas muy pequeñas, en junio y julio.'),
        tallo=(ro_stem(150, 288, 1.0, 196, -10) + ro_stem(140, 288, 0.85, 200, -78) + ro_stem(160, 288, 0.85, 200, 76), 'Planta', 'Se enreda y trepa', 'Tallos cuadrados y ásperos que se enredan.'),
        raiz=(soil(96) + ro_stem(150, 98, 0.45, 100, 0, False) + ro_root(150, 98, 1.3), 'Raíz', 'Roja por dentro', 'Raíz larga, naranja rojiza por dentro: es la parte que tiñe.'),
        fruto=(yarn(92, 160, 1.2, '#b8301e') + yarn(214, 160, 1.2, '#e08a5a') + T(240, 'menos de 70 °C', 11, 92, True) + T(240, '2.º baño', 11, 214, True) + T(270, 'si hierve, sale marrón', 10.5), 'Color', 'Rojo teja y coral', 'Da rojos teja. No pases de 70 grados: si hierve, sale marrón.'),
        evitar=(ev(dyepot(150, 200, 0.95, '#a83020'), 'olla SOLO para teñir', 'Para teñir', 'con guantes', cup(146, 184, 1.2) + nope(), 'en INFUSIÓN', 'Tomarla', 'daña el ADN: NUNCA', 'Qué evitar: tomar rubia'),
                ['Se vendió «para las piedras del riñón». No la tomes: en ratas dio tumores.', 'Si alguien bebe el baño: 91 562 04 20. Urgencias: 112.']))


def pa_leaf(x, y, a=0, s=1, col='#6a9a88'):
    return leaf(x, y, a, s, 150, 27, 'oblanceolada', 'entero', color=col, pairs=7, petiole=18, sw=0.9)


def pa_fruit(x, y, s=1, a=0):
    return line(x, y, *at((0, 12), x, y, a, s), stroke='#5a4a3a', sw=1.4 * s) + path(smooth(tf([(-2, 12), (-8, 28), (-9, 48), (0, 60), (9, 48), (8, 28), (2, 12)], x, y, a, s)), fill='#2e2430', stroke=INK, sw=0.9) + line(*at((0, 16), x, y, a, s), *at((0, 54), x, y, a, s), stroke='#6a5a6a', sw=1.2 * s)


def pa_plant(x, y, s=1, fruit=True):
    out = ''.join(pa_leaf(x, y, a, 0.5 * s) for a in (-1.45, -1.0, 1.0, 1.45)) + line(x, y, x, y - 176 * s, stroke='#8aa070', sw=3.6 * s)
    for (h, a) in ((44, -0.7), (62, 0.7), (86, -0.6), (104, 0.6)):
        out += pa_leaf(x, y - h * s, a, 0.32 * s)
    for (dx, h, b) in ((-60, 172, 108), (60, 172, 116), (-36, 206, 132), (36, 206, 140), (0, 224, 170)):
        px, py = x + dx * s, y - h * s
        out += line(x, y - b * s, px, py, stroke='#8aa070', sw=1.8 * s)
        for k in range(11):
            out += cross_flower(px + 17 * s * math.sqrt((k + 0.5) / 11) * math.cos(k * 2.4), py + 13 * s * math.sqrt((k + 0.5) / 11) * math.sin(k * 2.4), 5 * s, '#f0dc30')
        if fruit and abs(dx) > 30:
            for k in range(3):
                out += pa_fruit(px - (dx * 0.16 * (k + 1)) * s, py + 12 * s * (k + 1), 0.34 * s, 0.1 * (k - 1))
    return out


def pastell():
    ros = ''.join(pa_leaf(150, 178, k * 0.628, 0.66 - 0.08 * (k % 2)) for k in range(10)) + circle(150, 178, 9, fill='#8ab0a0', stroke=INK, sw=0.8)
    beat = path(smooth([(70, 150), (76, 236), (96, 254), (204, 254), (224, 236), (230, 150)]), fill='#c8ccd0', stroke=INK, sw=1.3) + ellipse(150, 150, 80, 16, 0, fill='#3a5ab8', stroke=INK, sw=1.1) + ''.join(circle(150 + 66 * math.sin(k * 2.4), 148 + 9 * math.cos(k * 1.7), 6 + k % 4, fill='#b8c8f0', stroke='#3a5ab8', sw=0.8) for k in range(16)) + line(150, 60, 150, 150, stroke='#8a8e94', sw=6) + ''.join(ellipse(150, 150, r, 8 + r * 0.2, 0, stroke='#8a8e94', sw=2) for r in (10, 18)) + T(278, 'bate: la espuma se vuelve AZUL', 11.5, 150, True)
    return pack(
        hoja=(ros, 'Hoja', 'Roseta del primer año', 'El primer año, roseta de hojas verde azuladas. Son las que tiñen.'),
        flor=(''.join(cross_flower(150 + 92 * math.sqrt((k + 0.5) / 22) * math.cos(k * 2.4), 160 + 66 * math.sqrt((k + 0.5) / 22) * math.sin(k * 2.4), 17, '#f0dc30') for k in range(22)) + T(268, 'ya en flor, no da azul', 11, 150, True), 'Flor', 'Nube amarilla', 'Nube de flores amarillas de cuatro pétalos, el segundo año.'),
        tallo=(pa_plant(150, 288, 0.98), 'Planta', 'Segundo año: 1 m', 'El segundo año sube un tallo de un metro.'),
        raiz=(beat, 'Cómo sale el azul', 'Hay que batir', 'El agua de las hojas, con carbonato, se bate hasta que se vuelve azul.'),
        fruto=(''.join(pa_fruit(58 + k * 46, 84 + (k % 2) * 20, 2.0, 0.05 * (k - 2)) for k in range(5)) + T(268, 'cuelgan como lenguas negras', 11.5, 150, True), 'Fruto', 'Plano y negro', 'Frutos planos y negros que cuelgan como lenguas.'),
        evitar=(ev(pa_plant(150, 286, 0.86), 'frutos PLANOS que cuelgan', 'Hierba pastel', 'Isatis tinctoria', mustard_plant(150, 286, 0.98), 'vainas FINAS', 'Mostaza', 'no da azul', 'Pastel y mostaza', danger=False, neutral=True),
                ['Cal y carbonato queman los ojos: gafas y guantes.', 'Salpicadura en el ojo: agua corriente 15 minutos y urgencias. 91 562 04 20.']))


def gu_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 120, 15, 'lineal', 'ondulado', color='#7aa04a', pairs=0, petiole=2, sw=0.9)


def gu_spike(x, y, s=1, H=150, a=0):
    out = line(x, y, *at((0, -H), x, y, a, s), stroke='#8aa050', sw=2.6 * s)
    n = int(H / 7)
    for k in range(n):
        w = 11 - 8 * k / n
        for sd in (-1, 0, 1):
            px, py = at((sd * w, -6 - k * 7), x, y, a, s)
            out += circle(px, py, (4.2 - 1.8 * k / n) * s, fill=('#dcd83a', '#c8cc50')[k % 2], stroke='#8a8a20', sw=0.5)
    return out


def gu_plant(x, y, s=1, split=False):
    out = line(x, y, x, y - 120 * s, stroke='#8aa050', sw=4 * s)
    for k in range(12):
        sd = -1 if k % 2 else 1
        yy = y - (8 + k * 9) * s
        if split:
            for d in (-0.45, 0, 0.45):
                out += gu_leaf(x + sd * 20 * s, yy - 12 * s, sd * 1.0 + d, 0.24 * s)
            out += line(x, yy, x + sd * 20 * s, yy - 12 * s, stroke='#7aa04a', sw=2 * s)
        else:
            out += gu_leaf(x, yy, sd * 1.0, 0.52 * s * (1.1 - k * 0.03))
    if split:
        return out + ''.join(gu_spike(x + dx * s, y - 112 * s, 0.7 * s, 90, dx * 0.02) for dx in (-16, 0, 16))
    return out + gu_spike(x, y - 116 * s, 0.9 * s, 122)


def gualda():
    return pack(
        hoja=(''.join(gu_leaf(150, 172, k * 0.4488, 0.76) for k in range(14)) + circle(150, 172, 8, fill='#a8c070', stroke=INK, sw=0.8) + T(284, 'enteras, onduladas', 11, 150, True), 'Hoja', 'Cintas onduladas', 'Hojas estrechas y enteras, de borde ondulado.'),
        flor=(gu_spike(150, 294, 1.9, 112), 'Flor', 'Espiga larguísima', 'Espiga muy larga de florecitas amarillo verdosas.'),
        tallo=(gu_plant(150, 290, 1.0), 'Planta', 'Una vara recta', 'El segundo año, vara recta de más de un metro.'),
        raiz=(dyepot(150, 190, 1.15, '#e0d420') + T(262, '45 minutos, sin hervir fuerte', 11.5, 150, True) + T(282, 'y una pizca de tiza', 10.5), 'Cómo se tiñe', 'Con alumbre', 'Se cuece suave. Una pizca de tiza aviva el amarillo.'),
        fruto=(yarn(56, 150, 0.74, '#ecd820') + yarn(150, 150, 0.74, '#2a4aa8') + yarn(244, 150, 0.74, '#3a8a3a') + T(157, '+', 22, 103, True) + T(157, '=', 22, 197, True) + T(224, 'gualda', 11, 56, True) + T(224, 'pastel', 11, 150, True) + T(224, 'VERDE', 11, 244, True) + T(262, 'primero azul, después amarillo', 10.5), 'Color', 'Amarillo y verde', 'Da amarillo limón. Encima de azul, verde.'),
        evitar=(ev(gu_plant(150, 288, 0.92), 'hojas ENTERAS', 'Gualda', 'Reseda luteola', gu_plant(150, 288, 0.92, True), 'hojas PARTIDAS en 3', 'Reseda amarilla', 'tiñe mucho menos', 'Gualda y reseda amarilla', danger=False, neutral=True),
                ['Ninguna de las dos se come.', 'Si alguien bebe el baño de tinte: 91 562 04 20. Urgencias: 112.']))


SPECS = {'roja': roja, 'pastell': pastell, 'gualda': gualda}
