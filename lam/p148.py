from h6 import *
from p51 import wheat_spike
from p38 import datura_plant
from p136 import pok_plant


def tf_pan(x, y, s=1, H=130, col='#c8a860', a=0):
    out = path(smooth([(x, y), at((3, -H * 0.5), x, y, a, s), at((14, -H), x, y, a, s)], False), stroke='#a8a050', sw=1.6 * s)
    rnd = random.Random(int(H))
    for k in range(13):
        t = k / 13
        w = (52 - 44 * t) * s
        for sd in (-1, 1):
            bx, by = at((3 + 11 * t * t, -H * (0.16 + 0.82 * t)), x, y, a, s)
            ex, ey = bx + sd * w, by - (14 + 8 * t) * s
            out += curve([(bx, by), ((bx + ex) / 2, by - 13 * s), (ex, ey + 6 * s)], '#a8a050', 0.8 * s)
            for j in range(4):
                q = 0.4 + j * 0.2
                out += ellipse(bx + sd * w * q, by - (15 * q) * s + rnd.uniform(-2, 4) * s, 1.7 * s, 4.4 * s, sd * 0.7, fill=col, stroke=dark(col, 0.3), sw=0.4)
    return out


def tf_plant(x, y, s=1):
    out = ''
    for (dx, a) in ((-30, -0.55), (-14, -0.25), (0, 0), (16, 0.28), (32, 0.55)):
        tx, ty = x + dx * 2.0 * s, y - (100 - abs(dx) * 0.6) * s
        out += curve([(x, y), (x + dx * 0.9 * s, y - 54 * s), (tx, ty)], '#8aa050', 2 * s) + tf_pan(tx, ty, 0.62 * s, 128, a=a)
    for (dx, h) in ((-70, 40), (-46, 74), (48, 72), (72, 38), (-20, 88), (22, 84)):
        out += path(smooth([(x - 2 * s, y), (x + dx * 0.5 * s, y - h * s), (x + dx * s, y - h * 0.8 * s), (x + dx * 0.5 * s, y - (h - 7) * s), (x + 2 * s, y)]), fill='#8ab060', stroke=INK, sw=0.6)
    return out


def ear_ergot(x, y, s=1, bad=False):
    return line(x, y, x, y - 80 * s, stroke='#b8a050', sw=2.4 * s) + wheat_spike(x, y - 60 * s, 1.35 * s, 90, ergot=bad)


def teff():
    seeds = ''.join(ellipse(74 + (k * 37) % 66, 142 + (k * 23) % 60, 2.1, 1.5, k, fill='#a8783a', stroke='none') for k in range(80)) + ellipse(214, 170, 30, 14, 0.3, fill='#e0b860', stroke=INK, sw=1.1) + line(188, 162, 240, 178, stroke='#a8782a', sw=1.4)
    pan = ellipse(150, 176, 100, 38, 0, fill='#b88a5a', stroke=INK, sw=1.4) + ellipse(150, 168, 98, 34, 0, fill='#d8b080', stroke=INK, sw=1) + ''.join(circle(150 + 86 * math.sqrt((k + 0.5) / 70) * math.cos(k * 2.4), 168 + 28 * math.sqrt((k + 0.5) / 70) * math.sin(k * 2.4), 2.2, fill='#8a5a30', stroke='none') for k in range(70)) + T(250, 'injera: pan con ojos', 11.5, 150, True) + T(270, 'sin gluten', 10.5)
    return pack(
        hoja=(''.join(path(smooth([(147 + k * 3, 290), (150 + dx * 0.5, 190), (150 + dx, h), (150 + dx * 0.5 + 9, 190), (152 + k * 3, 290)]), fill='#8ab060', stroke=INK, sw=0.9) for k, (dx, h) in enumerate(((-96, 116), (-46, 84), (10, 70), (62, 88), (104, 124)))), 'Hoja', 'Hierba muy fina', 'Hojas de hierba, muy estrechas.'),
        flor=(tf_pan(142, 292, 1.75, 122), 'Flor', 'Como una pluma', 'Panoja abierta y ligera como una pluma.'),
        tallo=(tf_plant(150, 290, 1.0), 'Planta', 'Se tumba fácil', 'Mata fina de medio metro a un metro, que se tumba.'),
        raiz=(pan, 'En la cocina', 'El pan de Etiopía', 'Con su harina se hace la injera, un pan plano sin gluten.'),
        fruto=(seeds + T(222, 'teff', 11, 106, True) + T(222, 'trigo', 11, 214, True) + T(262, 'el grano más pequeño del huerto', 10.5), 'Grano', 'Diminuto', 'Grano muy pequeño, menor que una semilla de amapola.'),
        evitar=(ev(ear_ergot(150, 280, 1.0), 'espiga SANA', 'Grano limpio', 'se come', ear_ergot(150, 280, 1.0, True), 'CUERNOS NEGROS', 'Cornezuelo (en trigo)', 'TÓXICO', 'Qué evitar: granos con cuernos'),
                ['En cualquier cereal: si ves cuernos negros, tira el lote.', 'Si se ha comido: 91 562 04 20. Urgencias: 112.']))


def am_leaf(x, y, a=0, s=1, col='#6a9a3f'):
    return leaf(x, y, a, s, 120, 56, 'ovada', 'entero', color=col, pairs=8, petiole=26, sw=0.9)


def am_tail(x, y, s=1, L=150, sd=1, col='#b8204a'):
    out = ''
    rnd = random.Random(int(L * 3))
    n = int(L / 5)
    for k in range(n):
        t = k / n
        px, py = x + sd * 9 * s * math.sin(t * 3), y + L * t * s
        r = (9.5 - 6 * t) * s
        for j in range(5):
            out += circle(px + rnd.uniform(-r, r) * 0.8, py + rnd.uniform(-4, 4) * s, r * 0.5, fill=rnd.choice((col, light(col, 0.18), dark(col, 0.18))), stroke='none')
    return out


def am_plant(x, y, s=1):
    out = line(x, y, x, y - 172 * s, stroke='#a83a4a', sw=5 * s)
    for (h, a) in ((30, -1.2), (52, 1.2), (82, -1.0), (106, 1.0), (134, -0.8), (152, 0.8)):
        out += am_leaf(x, y - h * s, a, 0.46 * s)
    for (dx, h, L) in ((0, 182, 110), (-26, 166, 84), (28, 168, 90), (-48, 134, 62), (50, 136, 60)):
        out += curve([(x, y - (h - 26) * s), (x + dx * 0.6 * s, y - (h + 6) * s), (x + dx * s, y - h * s)], '#a83a4a', 2.6 * s) + am_tail(x + dx * s, y - h * s, s, L, 1 if dx >= 0 else -1)
    return out


def amarant():
    pan = path(poly([(62, 170), (210, 170), (200, 214), (72, 214)]), fill='#5a5a60', stroke=INK, sw=1.3) + line(208, 184, 274, 172, stroke='#3a3a40', sw=9) + ''.join(circle(136 + 58 * math.sin(k * 2.4), 162 - 44 * ((k * 0.618) % 1) * (1 - abs(math.sin(k * 2.4)) * 0.5), 4 + k % 3, fill='#fbf8ec', stroke=INK, sw=0.6) for k in range(30)) + T(246, 'inflado en sartén, con tapa', 11.5, 150, True) + T(266, 'o 20 minutos hirviendo', 10.5) + T(284, 'nunca crudo', 10.5, 150, True, DANG)
    seeds = ''.join(circle(150 + 74 * math.sqrt((k + 0.5) / 150) * math.cos(k * 2.4), 160 + 50 * math.sqrt((k + 0.5) / 150) * math.sin(k * 2.4), 3.6, fill='#f0e0b0' if k % 4 else '#e0c888', stroke='#8a7040', sw=0.5) for k in range(150))
    return pack(
        hoja=(am_leaf(150, 262, 0, 1.4), 'Hoja', 'Ovalada, con nervios', 'Hojas ovaladas con nervios marcados, a veces rojizas.'),
        flor=(line(110, 60, 110, 74, stroke='#a83a4a', sw=4) + am_tail(110, 72, 1.6, 122) + am_tail(190, 84, 1.4, 118, -1), 'Flor', 'Colas que cuelgan', 'Colas rojas y suaves que cuelgan hasta medio metro.'),
        tallo=(am_plant(150, 290, 1.02), 'Planta', 'De 1 a 2 m', 'Mata de uno a dos metros con colas rojas.'),
        raiz=(pan, 'En la cocina', 'Siempre cocido', 'El grano se come hervido o inflado, nunca crudo.'),
        fruto=(seeds + T(242, 'para comer, semilla CLARA', 11.5, 150, True) + T(262, 'de huerto, no de jardinería', 10.5), 'Grano', 'Menudo y claro', 'Granos menudos, redondos y claros.'),
        evitar=(ev(am_plant(150, 290, 0.98), 'colas SECAS y suaves', 'Amaranto', 'grano cocido', pok_plant(150, 288, 0.98), 'BOLITAS jugosas', 'Hierba carmín', 'MUY TÓXICA', 'Qué evitar: hierba carmín'),
                ['La hierba carmín también tiene el tallo rojo, pero da bolitas negras con jugo.', 'Ha comido bolitas: 91 562 04 20 ya. Urgencias: 112.']))


def ch_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 96, 46, 'ovada', 'aserrado', teeth=16, tooth=3, color='#6a9a5a', pairs=6, petiole=22, sw=0.9)


def ch_spike(x, y, s=1, H=90, a=0):
    out = line(x, y, *at((0, -H), x, y, a, s), stroke='#7a8a5a', sw=2.4 * s)
    for k in range(int(H / 9)):
        w = 12 - 8 * k / (H / 9)
        for sd in (-1, 0, 1):
            px, py = at((sd * w, -6 - k * 9), x, y, a, s)
            out += ellipse(px, py, 4.4 * s, 5 * s, sd * 0.5, fill='#8a9a7a', stroke=INK, sw=0.5) + ellipse(*at((sd * (w + 4), -10 - k * 9), x, y, a, s), 3.8 * s, 2.8 * s, a + sd * 0.6, fill='#5a6ae0', stroke=INK, sw=0.5)
    return out


def ch_plant(x, y, s=1):
    out = line(x, y, x, y - 160 * s, stroke='#7a9a5a', sw=4 * s)
    for h in (36, 74, 110, 140):
        for sd in (-1, 1):
            out += ch_leaf(x, y - h * s, sd * 1.0, 0.5 * s * (1.1 - h / 400))
    for (dx, h, a) in ((-44, 126, -0.18), (44, 126, 0.18)):
        out += curve([(x, y - 92 * s), (x + dx * 0.7 * s, y - 104 * s), (x + dx * s, y - h * s)], '#7a9a5a', 2.4 * s) + ch_spike(x + dx * s, y - h * s, 0.75 * s, 72, a)
    return out + ch_spike(x, y - 156 * s, 0.85 * s, 80)


def ch_seed(x, y, s=1, a=0, gel=False):
    out = ellipse(x, y, 17 * s, 14 * s, a, fill='#dce8e8', stroke='#9ab0b0', sw=0.8) if gel else ''
    out += ellipse(x, y, 10 * s, 7 * s, a, fill='#8a8078', stroke=INK, sw=0.8)
    return out + ''.join(curve([at((-6 + k * 5, -3), x, y, a, s), at((-3 + k * 4, 1), x, y, a, s), at((-5 + k * 5, 3), x, y, a, s)], '#3a3430', 0.9 * s) for k in range(3))


def glass(x, y, s=1, gel=True):
    out = path(poly([(x - 40 * s, y - 60 * s), (x + 40 * s, y - 60 * s), (x + 32 * s, y + 52 * s), (x - 32 * s, y + 52 * s)]), fill='#eaf2f6', stroke=INK, sw=1.3)
    rnd = random.Random(5)
    return out + ''.join(ch_seed(x + rnd.uniform(-24, 24) * s, y + rnd.uniform(-42, 42) * s, 0.42 * s, k, gel) for k in range(30))


def spoon(x, y, s=1):
    out = line(x + 20 * s, y, x + 92 * s, y - 34 * s, stroke='#8a8a90', sw=6 * s) + ellipse(x, y + 4 * s, 34 * s, 18 * s, -0.2, fill='#c8c8d0', stroke=INK, sw=1.2)
    return out + ''.join(ch_seed(x + ((k * 19) % 44 - 22) * s, y - ((k * 7) % 16) * s, 0.4 * s, k) for k in range(20))


def chia():
    return pack(
        hoja=(ch_leaf(150, 250, 0, 1.6), 'Hoja', 'Dentada, de dos en dos', 'Hojas ovaladas, dentadas y enfrentadas.'),
        flor=(line(150, 292, 150, 262, stroke='#7a8a5a', sw=5) + ch_spike(150, 264, 2.0, 96), 'Flor', 'Espiga azul, en OTOÑO', 'Espigas de flores azules que se abren en octubre.'),
        tallo=(ch_plant(150, 290, 1.02), 'Planta', 'Tallo cuadrado', 'Mata de más de un metro con tallo cuadrado.'),
        raiz=(glass(150, 150, 1.25) + T(244, '30 MINUTOS en remojo', 12, 150, True) + T(264, '1 cucharada en medio vaso', 10.5), 'Truco', 'Siempre remojada', 'Remójala media hora: se hincha y hace gelatina.'),
        fruto=(ch_seed(92, 150, 2.6) + ch_seed(208, 150, 2.6, 0.3, True) + T(214, 'seca', 11, 92, True) + T(214, 'mojada: GELATINA', 11, 208, True), 'Semilla', 'Gris jaspeada', 'Semilla gris jaspeada. Mojada, se rodea de gelatina.'),
        evitar=(ev(glass(150, 160, 1.15), 'REMOJADA', 'Chía en remojo', 'se come', spoon(120, 176, 1.15) + line(66, 236, 234, 92, stroke=DANG, sw=8), 'SECA, a cucharadas', 'Chía seca', 'ATASCA la garganta', 'Qué evitar: chía seca'),
                ['Se hincha con la saliva y puede taponar el esófago.', 'No puedes tragar ni la saliva: 112.']))


SPECS = {'teff': teff, 'amarant': amarant, 'chia': chia}
