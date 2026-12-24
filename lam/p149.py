from h6 import *
from p27 import passi_leaf


def co_leaf(x, y, a=0, s=1):
    return passi_leaf(x, y, a, s, 5, False, '#5a8f45', 34)


def boll(x, y, s=1, opened=True):
    if not opened:
        return ellipse(x, y, 16 * s, 21 * s, 0, fill='#7aa050', stroke=INK, sw=1) + path(poly(tf([(-16, 12), (-22, -10), (-8, 2), (0, -14), (8, 2), (22, -10), (16, 12), (0, 24)], x, y + 4 * s, 0, s)), fill='#5a8f45', stroke=INK, sw=0.9)
    out = ''
    for a in (-1.9, -0.95, 0.95, 1.9, 3.14):
        out += path(smooth(tf([(0, 0), (-9, -18), (0, -42), (9, -18)], x, y + 6 * s, a, s)), fill='#a8784a', stroke=INK, sw=0.9)
    for (dx, dy, r) in ((-15, -4, 16), (15, -4, 16), (0, -17, 17), (-8, 10, 14), (9, 10, 14), (0, -2, 15)):
        out += circle(x + dx * s, y + dy * s, r * s, fill='#ffffff', stroke='#b8b8b0', sw=0.8)
    return out + circle(x, y - 2 * s, 14 * s, fill='#ffffff', stroke='none')


def co_plant(x, y, s=1):
    out = line(x, y, x, y - 176 * s, stroke='#8a6a4a', sw=4.4 * s)
    pts = ((-52, 76, 40), (54, 92, 56), (-46, 140, 104), (46, 158, 122), (0, 196, 172))
    for (dx, h, b) in pts:
        out += line(x, y - b * s, x + dx * s, y - h * s, stroke='#8a6a4a', sw=2.4 * s)
    for (h, a) in ((26, -1.3), (40, 1.3), (70, -1.0), (92, 1.1), (118, -1.1), (140, 1.0), (162, -0.6), (166, 0.6)):
        out += co_leaf(x, y - h * s, a, 0.8 * s)
    for (dx, h, b) in pts:
        out += boll(x + dx * s, y - h * s, 0.62 * s)
    return out


def co_seed(x, y, s=1, a=0):
    return path(smooth(tf([(0, -14), (9, -4), (9, 8), (0, 13), (-9, 8), (-9, -4)], x, y, a, s)), fill='#3a2e26', stroke=INK, sw=1) + ''.join(line(*at((-7 + k * 2.6, 6), x, y, a, s), *at((-13 + k * 4.4, 18), x, y, a, s), stroke='#e8e4d8', sw=1.1 * s) for k in range(6))


def milkweed(x, y, s=1):
    out = line(x, y, x, y - 170 * s, stroke='#7a9a5a', sw=4 * s)
    for h in (40, 80, 120):
        for sd in (-1, 1):
            out += leaf(x, y - h * s, sd * 1.0, 0.6 * s, 110, 22, 'lanceolada', 'entero', color='#6a9a50', pairs=6, petiole=4, sw=0.8)
    px, py = x + 6 * s, y - 176 * s
    out += path(smooth([(px - 14 * s, py + 14 * s), (px - 12 * s, py - 30 * s), (px, py - 64 * s), (px + 12 * s, py - 30 * s), (px + 12 * s, py + 12 * s)]), fill='#9ab060', stroke=INK, sw=1)
    for k in range(9):
        a = -1.0 + k * 0.25
        ex, ey = px + 54 * s * math.sin(a), py - 20 * s - 44 * s * math.cos(a)
        out += line(px, py - 18 * s, ex, ey, stroke='#d0d0c8', sw=1.4) + circle(ex, ey, 6 * s, fill='#ffffff', stroke='#b8b8b0', sw=0.6) + ellipse(px, py - 18 * s, 4 * s, 7 * s, a, fill='#6a4a2a', stroke='none')
    return out


def drop_spindle(x, y, s=1):
    return line(x, y - 90 * s, x, y + 60 * s, stroke='#a8784a', sw=5 * s) + ellipse(x, y + 36 * s, 34 * s, 9 * s, 0, fill='#c89a62', stroke=INK, sw=1.1) + path(smooth(tf([(-3, -30), (-15, 10), (-15, 30), (15, 30), (15, 10), (3, -30)], x, y, 0, s)), fill='#fbf8f0', stroke=INK, sw=1) + ''.join(line(x - 13 * s, y + (2 + k * 5) * s, x + 13 * s, y + (6 + k * 5) * s, stroke='#c8c0a8', sw=0.8) for k in range(5))


def coto():
    fl = radial_flower(98, 160, 58, 5, '#fbf4d0', 'ancho', center='#e8c840', cr=12, sw=1) + radial_flower(216, 170, 46, 5, '#e890a8', 'ancho', center='#d8a840', cr=9, sw=1) + T(246, 'día 1', 11, 98, True) + T(246, 'día 2: ROSA', 11, 216, True)
    spin = drop_spindle(104, 168, 1.1) + curve([(104, 70), (150, 58), (196, 96)], '#f0ecdc', 5) + curve([(104, 70), (150, 58), (196, 96)], '#b8b0a0', 0.9) + boll(214, 124, 1.0) + T(272, 'huso: mucha torsión, tira poco', 11, 150, True)
    return pack(
        hoja=(co_leaf(150, 212, 0, 2.3), 'Hoja', 'De 3 a 5 puntas', 'Hojas grandes de tres a cinco puntas.'),
        flor=(fl, 'Flor', 'Cambia de color', 'La flor es crema el primer día y rosa el segundo.'),
        tallo=(co_plant(150, 276, 0.98), 'Planta', 'Pide 6 meses de calor', 'Mata de un metro que necesita seis meses sin frío.'),
        raiz=(spin, 'Cómo se hila', 'Con huso ligero', 'Se carda y se hila con un huso ligero, con mucha torsión.'),
        fruto=(boll(92, 160, 1.5, False) + boll(204, 150, 1.6) + T(254, 'verde', 11, 92, True) + T(254, 'abierta: recoge', 11, 204, True), 'Cápsula', 'Se abre sola', 'La cápsula se abre y enseña la borra blanca.'),
        evitar=(ev(boll(150, 150, 1.7), 'la BORRA', 'Fibra', 'se hila', ''.join(co_seed(104 + (k % 3) * 46, 116 + (k // 3) * 56, 1.3, k * 0.4) for k in range(6)) + line(70, 222, 230, 90, stroke=DANG, sw=8), 'la SEMILLA', 'Semilla de algodón', 'TÓXICA: no se come', 'Qué evitar: la semilla'),
                ['Lleva gosipol. Ni para personas ni para perros, gallinas o cerdos.', 'Si se ha comido: 91 562 04 20. Urgencias: 112. El perro, al veterinario.']))


def es_plant(x, y, s=1, col='#9aa86a', spikes=True):
    out = ''
    rnd = random.Random(4)
    if spikes:
        for (dx, h) in ((-34, 196), (-8, 214), (22, 204), (46, 182)):
            out += curve([(x, y), (x + dx * 0.5 * s, y - h * 0.6 * s), (x + dx * s, y - h * 0.78 * s)], '#c8b060', 1.8 * s)
            for k in range(12):
                px, py = x + (dx + dx * 0.012 * k * 5) * s, y - (h * 0.78 + k * 4) * s
                for sd in (-1, 1):
                    out += line(px, py, px + sd * 9 * s, py - 12 * s, stroke='#d8c078', sw=1.6 * s)
    for k in range(54):
        a = -1.35 + 2.7 * ((k * 17) % 54) / 53
        L = 150 * (0.82 + rnd.random() * 0.3) * s
        out += curve([(x + a * 12 * s, y), (x + L * 0.55 * math.sin(a * 0.75), y - L * 0.62 * math.cos(a * 0.75)), (x + L * 0.98 * math.sin(a), y - L * 0.86 * math.cos(a) + 10 * s * abs(a))], (col, light(col, 0.15), dark(col, 0.12))[k % 3], 2 * s)
    return out


def albardi(x, y, s=1):
    out = ''
    for k in range(24):
        a = -0.8 + 1.6 * ((k * 7) % 24) / 23
        out += curve([(x + a * 10 * s, y), (x + 50 * a * s, y - 70 * s), (x + 86 * a * s, y - 118 * s * math.cos(a * 0.6))], ('#8a9a6a', '#9aa87a')[k % 2], 2 * s)
    for (dx, h) in ((-26, 128), (4, 146), (34, 126)):
        px, py = x + dx * s, y - h * s
        out += line(x + dx * 0.3 * s, y, px, py, stroke='#8a9a5a', sw=2 * s) + path(smooth([(px - 5 * s, py + 6 * s), (px - 9 * s, py - 18 * s), (px + 2 * s, py - 48 * s), (px + 9 * s, py - 16 * s), (px + 4 * s, py + 6 * s)]), fill='#faf6ea', stroke=INK, sw=0.9)
    return out


def pleita(x, y, s=1, n=6, col='#c8b078'):
    out = ''
    for r in range(n):
        for c in range(4):
            px, py = x + (c - 1.5) * 24 * s, y + r * 24 * s
            a = 0.785 if (r + c) % 2 else -0.785
            cc = col if (r + c) % 2 else light(col, 0.2)
            out += path(poly(tf([(-8, -17), (8, -17), (8, 17), (-8, 17)], px, py, a, s)), fill=cc, stroke=INK, sw=0.9) + line(*at((0, -15), px, py, a, s), *at((0, 15), px, py, a, s), stroke=dark(cc, 0.2), sw=0.8)
    return out


def basket(x, y, s=1, mold=False, col='#c8b078'):
    out = path(smooth([(x - 36 * s, y - 62 * s), (x - 24 * s, y - 104 * s), (x + 24 * s, y - 104 * s), (x + 36 * s, y - 62 * s)], False), stroke=dark(col, 0.2), sw=6 * s)
    out += path(smooth([(x - 62 * s, y - 60 * s), (x - 54 * s, y - 10 * s), (x - 40 * s, y + 24 * s), (x + 40 * s, y + 24 * s), (x + 54 * s, y - 10 * s), (x + 62 * s, y - 60 * s)]), fill=col, stroke=INK, sw=1.3)
    for r in range(5):
        w = (60 - r * 4) * s
        yy = y - (50 - r * 16) * s
        out += ''.join(line(x - w + k * w / 6, yy, x - w + (k + 0.7) * w / 6, yy + (12 if k % 2 else -4) * s, stroke=dark(col, 0.3), sw=1) for k in range(12))
    if mold:
        rnd = random.Random(9)
        out += ''.join(circle(x + rnd.uniform(-44, 44) * s, y - rnd.uniform(-14, 48) * s, rnd.uniform(2, 6.5) * s, fill='#3a4438', stroke='none') for k in range(28))
        out += ''.join(circle(x + rnd.uniform(-66, 66) * s, y - rnd.uniform(68, 112) * s, rnd.uniform(1, 2.2) * s, fill='#6a7468', stroke='none') for k in range(26))
    return out


def espart():
    roll = ''.join(curve([(60 + k * 44, 286), (64 + k * 44, 180), (58 + k * 48, 80)], '#9aa86a', 7) for k in range(3)) + path('M214 150 m-40 0 a40 40 0 1 1 26 37 a26 26 0 1 1 12 -40 a14 14 0 1 1 -14 8', stroke='#6a7a40', sw=6) + T(214, 'corte: ENROLLADA', 11, 218, True)
    pick = curve([(150, 262), (146, 190), (152, 130)], '#9aa86a', 5) + ''.join(curve([(150, 262), (150 + d, 200), (158 + d * 0.6, 138)], '#9aa86a', 4) for d in (-16, -8, 8, 16)) + line(86, 128, 226, 128, stroke='#a8784a', sw=11) + ''.join(curve([(140 + k * 7, 112), (146 + k * 7, 128), (140 + k * 7, 144)], '#8a9a5a', 4) for k in range(5)) + path('M240 176 L240 90 M226 106 L240 88 L254 106', stroke=OK, sw=5) + T(284, 'enrolla y TIRA: no cortes la mata', 11.5, 150, True)
    return pack(
        hoja=(roll, 'Hoja', 'Enrollada y dura', 'Hojas muy largas y duras, enrolladas como un junco.'),
        flor=(''.join(line(150, 290 - k * 9, 150 + sd * (34 - k * 1.2), 262 - k * 9, stroke='#d8c078', sw=3.4) + line(150 + sd * (34 - k * 1.2), 262 - k * 9, 150 + sd * (44 - k * 1.2), 236 - k * 9, stroke='#e8d8a0', sw=1.2) for k in range(18) for sd in (-1, 1)) + line(150, 294, 150, 100, stroke='#c8b060', sw=4), 'Flor', 'Espiga dorada', 'Espigas doradas y plumosas en primavera.'),
        tallo=(es_plant(150, 288, 0.98), 'Planta', 'Mata redonda', 'Mata redonda y densa de laderas muy secas.'),
        raiz=(pick, 'Cómo se coge', 'Se arranca', 'Se enrollan las hojas en un palillo y se tira. No se corta la mata.'),
        fruto=(pleita(96, 86, 1.0, 7) + basket(222, 200, 0.95) + T(284, 'pleita de 9 ramales, y se cose', 11, 150, True), 'Trenza', 'La pleita', 'Con la trenza plana, cosida en espiral, se hacen las cestas.'),
        evitar=(ev(basket(150, 206, 1.1), 'SECO y limpio', 'Esparto sano', 'se trabaja húmedo', basket(150, 206, 1.1, True), 'MANCHAS NEGRAS; polvo', 'Esparto con moho', 'daña el PULMÓN', 'Qué evitar: esparto mohoso'),
                ['El moho del esparto causa espartosis. No lo sacudas: a la basura.', 'Tos, fiebre o ahogo horas después: médico. Si no puede respirar: 112.']))


def fan(x, y, a=0, s=1, col='#7a9a4a', spines=True, L=78):
    out = line(x, y, *at((0, -90), x, y, a, s), stroke='#8aa050', sw=4 * s)
    if spines:
        for k in range(8):
            for sd in (-1, 1):
                out += line(*at((0, -10 - k * 9), x, y, a, s), *at((sd * 9, -16 - k * 9), x, y, a, s), stroke='#6a4a2a', sw=1.6 * s)
    px, py = at((0, -88), x, y, a, s)
    for k in range(15):
        b = -1.45 + 2.9 * k / 14
        out += path(poly(tf([(0, 0), (-5, -L * 0.6), (0, -L), (5, -L * 0.6)], px, py, a + b, s)), fill=col if k % 2 else light(col, 0.14), stroke=INK, sw=0.7)
    return out


def mg_plant(x, y, s=1):
    out = ''
    for (dx, h) in ((-34, 40), (30, 34), (0, 66)):
        out += path(poly([(x + (dx - 14) * s, y), (x + (dx - 12) * s, y - h * s), (x + (dx + 12) * s, y - h * s), (x + (dx + 14) * s, y)]), fill='#7a5a3a', stroke=INK, sw=1) + ''.join(line(x + (dx - 12) * s, y - (6 + k * 9) * s, x + (dx + 12) * s, y - (2 + k * 9) * s, stroke='#4a3420', sw=0.9) for k in range(int(h / 10)))
        for a in (-1.35, -0.8, -0.3, 0.3, 0.8, 1.35):
            out += fan(x + dx * s, y - h * s, a, 0.52 * s)
    return out


def tr_plant(x, y, s=1):
    out = path(poly([(x - 11 * s, y), (x - 13 * s, y - 158 * s), (x + 13 * s, y - 158 * s), (x + 11 * s, y)]), fill='#6a4a30', stroke=INK, sw=1) + ''.join(line(x - 12 * s, y - (8 + k * 8) * s, x - 18 * s, y - (2 + k * 8) * s, stroke='#8a6a4a', sw=1) + line(x + 12 * s, y - (8 + k * 8) * s, x + 18 * s, y - (2 + k * 8) * s, stroke='#8a6a4a', sw=1) for k in range(19))
    return out + ''.join(fan(x, y - 154 * s, a, 0.5 * s, spines=False) for a in (-1.7, -1.1, -0.5, 0, 0.5, 1.1, 1.7))


def margallo():
    stop = mg_plant(118, 250, 0.95) + circle(228, 116, 40, fill='#ffffff', stroke=DANG, sw=9) + line(200, 88, 256, 144, stroke=DANG, sw=9) + T(276, 'SILVESTRE: no se toca', 12.5, 150, True, DANG)
    fr = ''.join(ellipse(96 + (k * 31) % 112, 110 + (k * 23) % 96, 13, 16, k * 0.3, fill=('#b8782a', '#8a4a1a', '#c89040')[k % 3], stroke=INK, sw=1) for k in range(16)) + T(258, 'huelen a queso: no se comen', 11.5, 150, True)
    return pack(
        hoja=(fan(150, 292, 0, 1.45), 'Hoja', 'Abanico con ESPINAS', 'Hojas en abanico, con espinas en el rabillo.'),
        flor=(line(150, 290, 150, 210, stroke='#a8a050', sw=6) + ''.join(curve([(150, 236), (150 + d * 0.6, 170), (150 + d, 104)], '#c8b040', 3) + ''.join(circle(150 + d * (0.35 + 0.65 * j / 9) + (j % 2) * 5, 200 - j * 10.5, 4, fill='#f0d040', stroke='#a88a20', sw=0.5) for j in range(10)) for d in (-74, -50, -26, 0, 26, 50, 74)), 'Flor', 'Ramo amarillo', 'Ramilletes amarillos y densos entre las hojas, en primavera.'),
        tallo=(mg_plant(150, 286, 1.18), 'Planta', 'Baja, varios troncos', 'Palmera baja, con varios troncos.'),
        raiz=(stop, 'Protegida', 'En Cataluña', 'La planta silvestre está protegida: su recolección está prohibida.'),
        fruto=(fr, 'Fruto', 'Como dátiles pequeños', 'Frutos marrones, como dátiles pequeños, de olor fuerte.'),
        evitar=(ev(mg_plant(150, 280, 0.8), 'BAJA; rabillo con espinas', 'Margalló', 'silvestre: protegido', tr_plant(150, 284, 0.92), 'ALTA; un tronco con pelo', 'Palmito elevado', 'de jardín: se puede usar', 'Margalló y palmito de jardín', danger=False, neutral=True, left_warn=True),
                ['Para cestería, usa podas de jardín o hoja comprada.', 'Espina clavada que se hincha o sigue doliendo: médico.']))


SPECS = {'coto': coto, 'espart': espart, 'margallo': margallo}
