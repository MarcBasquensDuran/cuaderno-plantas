from h6 import *
from p76 import foxglove_spike
from p16 import foxglove_rosette
from p54 import black_seed
from p87 import rol_branch


# ------------------------------------------------------------ SÈSAM
def ses_cap(x, y, a=0, s=1, open_=False, color='#9ab06a'):
    out = path(smooth(tf([(-8, 0), (8, 0), (10, -26), (7, -50), (0, -56), (-7, -50), (-10, -26)], x, y, a, s)), fill=color, stroke=INK, sw=0.9)
    out += line(*at((-3, -4), x, y, a, s), *at((-3, -48), x, y, a, s), stroke=dark(color, 0.25), sw=0.8) + line(*at((3, -4), x, y, a, s), *at((3, -48), x, y, a, s), stroke=dark(color, 0.25), sw=0.8)
    if open_:
        out += path(poly(tf([(-7, -48), (-12, -66), (0, -50), (12, -66), (7, -48), (0, -36)], x, y, a, s)), fill='#c8a86a', stroke=INK, sw=0.8)
    return out


def ses_seed(x, y, s=1, a=0, color='#f0e0bc'):
    return path(smooth(tf([(0, -9), (6, 0), (5, 7), (0, 9), (-5, 7), (-6, 0)], x, y, a, s)), fill=color, stroke=INK, sw=0.7)


def ses_plant(x, y, s=1):
    out = line(x, y, x, y - 200 * s, stroke='#8aa860', sw=4 * s)
    for k, h in enumerate((22, 50, 78)):
        for sd in (-1, 1):
            out += leaf(x, y - h * s, sd * 1.05, (0.9 - k * 0.12) * s, 84, (22, 16, 11)[k], 'lanceolada', 'dentado' if k == 0 else 'entero', teeth=5, tooth=5, color='#6a9a4a', pairs=4, petiole=10, sw=0.8)
    for k in range(4):
        for sd in (-1, 1):
            out += leaf(x, y - (104 + k * 24) * s, sd * 0.95, 0.5 * s, 80, 7, 'lanceolada', color='#7aa85a', vein='media', pairs=0, petiole=6, sw=0.7)
            out += ses_cap(x + sd * 3 * s, y - (100 + k * 18) * s, sd * 0.35, 0.36 * s) if k < 2 else tubular_flower(x + sd * 3 * s, y - (102 + k * 24) * s, 0.8 * s, '#f6e8f0', sd * 1.7, 22, 5, 7, 5, bell=True)
    return out


def sesam():
    sd = ''.join(ses_seed(150 + (k % 5 - 2) * 34 + (k // 5) * 8 - 8, 140 + (k // 5) * 34, 1.3, k * 0.7, ('#f4e8cc', '#c89a5a', '#2a221e')[k // 5]) for k in range(15))
    return pack(
        hoja=(leaf(90, 250, -0.08, 1.4, 100, 26, 'lanceolada', 'dentado', teeth=5, tooth=7, color='#6a9a4a', pairs=5, petiole=14) + leaf(212, 250, 0.06, 1.4, 104, 9, 'lanceolada', color='#7aa85a', pairs=5, petiole=10) + T(286, 'abajo: ancha', 10.5, 92) + T(286, 'arriba: estrecha', 10.5, 212), 'Hoja', 'Cambia con la altura', 'Hojas de abajo anchas y con dientes; las de arriba, estrechas y lisas.'),
        flor=(tubular_flower(150, 86, 3.4, '#f6e8f0', math.pi - 0.25, 34, 8, 9, 5, bell=True) + T(270, 'CAMPANA blanca o rosada', 10.5), 'Flor', 'Campanas que cuelgan', 'Campanas blancas o rosadas, de dos en dos o sueltas, junto a cada hoja.'),
        tallo=stem('cuadrado', '#8aa860', 'opuestas', 'con surcos y pelo', False, 'Tallo', 'Tieso', 'Tallo tieso, con surcos y pelo, de 60 a 150 cm.', hairs=True),
        raiz=(root_panel('pivotante', '#d8c098', W=9, base=shoot_base(150, 110, '#8aa860', 50), labels=((150, 175, 206, 256, 'aguanta la sequía'),)), 'Raíz', 'Honda', 'Raíz honda que aguanta la sequía, pero no el suelo encharcado.'),
        fruto=(ses_cap(80, 226, -0.05, 1.9) + ses_cap(150, 226, 0.05, 1.9, True) + ''.join(ses_seed(212 + (k % 3) * 22, 130 + (k // 3) * 26, 0.95, k) for k in range(9)) + T(258, 'madura: se ABRE por arriba', 10.5, 130) + T(280, 'ALÉRGENO: puede ser grave', 11, 150, True, DANG), 'Fruto', '«Ábrete, sésamo»', 'Cápsula con surcos que se abre por arriba y suelta la semilla. Es uno de los alérgenos que hay que declarar.'),
        evitar=(ev(ses_plant(150, 290, 1.0), 'tallo con hojas; campana', 'Sésamo', 'Sesamum indicum', foxglove_rosette(150, 285, 0.8) + foxglove_spike(150, 285, 1.0), 'ROSETA gris; flores a un lado', 'Dedalera', 'Digitalis: MORTAL', 'Qué evitar: dedalera, MORTAL'),
                ['No nace sésamo silvestre: siembra en líneas y arranca lo demás. El estramonio, de semilla negra en forma de riñón, también se cuela.', 'ALERGIA al sésamo: ahogo, voz ronca o mareo, 112 y adrenalina.']))


# ------------------------------------------------------------ NIGELLA
def nig_leaf(x, y, a=0, s=1, color='#7aa05a'):
    out = line(x, y, *at((0, -60), x, y, a, s), stroke=color, sw=1.8 * s)
    for k in range(4):
        for sd in (-1, 1):
            b = at((0, -10 - k * 13), x, y, a, s)
            e = at((sd * (24 - k * 3), -26 - k * 14), x, y, a, s)
            m = at((sd * 12, -18 - k * 13.5), x, y, a, s)
            f2 = at((sd * (24 - k * 3), -14 - k * 13), x, y, a, s)
            out += line(b[0], b[1], e[0], e[1], stroke=color, sw=1.5 * s) + line(m[0], m[1], f2[0], f2[1], stroke=color, sw=1.3 * s)
    return out


def nig_flower(x, y, r=40, collar=False, color='#e4ecf8'):
    out = ''
    if collar:
        for k in range(20):
            a = 2 * math.pi * k / 20
            e = (x + r * 1.5 * math.sin(a), y - r * 1.5 * math.cos(a))
            out += line(x, y, e[0], e[1], stroke='#6a9a4a', sw=max(0.8, r * 0.04))
            m = (x + r * 1.15 * math.sin(a), y - r * 1.15 * math.cos(a))
            for d in (-0.16, 0.16):
                out += line(m[0], m[1], x + r * 1.42 * math.sin(a + d), y - r * 1.42 * math.cos(a + d), stroke='#6a9a4a', sw=max(0.6, r * 0.03))
    out += radial_flower(x, y, r, 5, color, 'ancho', center='#8a9a5a', cr=r * 0.16, sw=0.9)
    for k in range(18):
        a = 2 * math.pi * k / 18
        out += line(x + r * 0.16 * math.sin(a), y - r * 0.16 * math.cos(a), x + r * 0.4 * math.sin(a), y - r * 0.4 * math.cos(a), stroke='#5a6a8a', sw=max(0.6, r * 0.025)) + circle(x + r * 0.42 * math.sin(a), y - r * 0.42 * math.cos(a), max(1, r * 0.035), fill='#3a4a7a', stroke='none')
    return out


def nig_plant(x, y, s=1, collar=False, color='#e4ecf8'):
    out = ''
    for (dx, h) in ((-44, 150), (4, 190), (46, 155)):
        out += curve([(x, y), (x + dx * 0.4 * s, y - h * 0.5 * s), (x + dx * s, y - h * s)], '#8aa860', 2.2 * s)
        for k in range(3):
            t = 0.25 + k * 0.22
            out += nig_leaf(x + dx * t ** 1.3 * s, y - h * t * s, (-1) ** k * 0.9, 0.62 * s) + nig_leaf(x + dx * t ** 1.3 * s, y - h * t * s, -(-1) ** k * 0.9, 0.55 * s)
        out += nig_flower(x + dx * s, y - h * s, 21 * s, collar, color)
    return out


def nig_seed(x, y, s=1, a=0):
    return path(poly(tf([(0, -11), (6, 8), (-6, 8)], x, y, a, s)), fill='#26222a', stroke='#0e0c10', sw=1, extra="stroke-linejoin='round'")


def nigella():
    cap = path(smooth([(150, 236), (112, 214), (104, 170), (118, 128), (150, 116), (182, 128), (196, 170), (188, 214)]), fill='#c8b88a', stroke=INK, sw=1.2)
    for k in range(-2, 3):
        cap += curve([(150 + k * 6, 234), (150 + k * 19, 176), (150 + k * 9, 118)], '#9a885a', 1.2) + curve([(150 + k * 9, 118), (150 + k * 15, 96), (150 + k * 22, 82)], '#9a885a', 2.6)
    return pack(
        hoja=(nig_leaf(150, 276, 0, 2.9) + T(66, 'HILOS cortos', 10.5, 226), 'Hoja', 'En hilos cortos', 'Hojas partidas en hilos cortos, verde grisáceo.'),
        flor=(nig_flower(150, 170, 74) + T(276, 'SIN collar de hilos debajo', 11, 150, True, OK), 'Flor', 'Blanco azulada', 'Flor blanco azulada de cinco piezas, sin collar de hilos verdes debajo.'),
        tallo=stem('redondo', '#8aa860', 'alternas', 'fino, con pelitos', False, 'Tallo', 'De 20 a 40 cm', 'Tallo fino y ramificado de 20 a 40 cm.', hairs=True),
        raiz=(root_panel('pivotante', '#d8c8a0', W=6, base=nig_leaf(150, 110, -0.4, 0.8) + nig_leaf(150, 110, 0.4, 0.8), labels=((150, 165, 206, 256, 'no se trasplanta'),)), 'Raíz', 'Fina', 'Raíz fina: siembra directa, porque no aguanta el trasplante.'),
        fruto=(cap + T(266, 'cápsula rugosa con CUERNECITOS', 10.5) + ''.join(nig_seed(238 + (k % 2) * 24, 120 + (k // 2) * 28, 0.9, k * 0.8) for k in range(6)), 'Fruto', 'Con cuernecitos', 'Cápsula hinchada y rugosa con cuernecitos. Semillas negras de tres esquinas que huelen a orégano.'),
        evitar=(ev(nig_plant(150, 290, 0.95), 'flor SIN collar', 'Ajenuz', 'Nigella sativa', nig_plant(150, 290, 0.95, True, '#6a8ae0'), 'COLLAR de hilos verdes', 'Arañuela', 'N. damascena: no se come', 'Ajenuz y arañuela', False),
                ['La arañuela de jardín tiene la flor metida en un collar de hilos verdes. No se usa como especia.', 'Semillas negras en forma de riñón y sin olor a especia: estramonio, MORTAL.']))


# ------------------------------------------------------------ SUMAC
def sum_leaf(x, y, a=0, s=1, color='#5f8f45'):
    return leaflet_set(x, y, a, s, 11, 130, 10, 36, color, margin='dentado')


def sum_fruit(x, y, s=1, a=0):
    out = ''
    for k in range(11):
        w = 17 * math.sin(math.pi * (0.16 + 0.8 * k / 11)) ** 0.8
        for j in range(5):
            p = at(((j - 2) / 2 * w, -k * 8 - (j % 2) * 3), x, y, a, s)
            out += circle(p[0], p[1], 5.2 * s, fill=('#a83232', '#8a2428', '#c04a40')[(j + k) % 3], stroke='#5a1a1a', sw=0.5)
    return out


def sum_branch(x, y, s=1):
    out = curve([(x - 10 * s, y), (x + 6 * s, y - 100 * s), (x, y - 180 * s)], '#8a6a50', 5 * s)
    for (h, a, k) in ((30, -1.15, 0.8), (62, 1.15, 0.8), (100, -1.0, 0.72), (130, 1.0, 0.66)):
        out += sum_leaf(x, y - h * s, a, k * s)
    return out + sum_fruit(x, y - 164 * s, 0.75 * s)


def sumac():
    fr = line(110, 290, 110, 240, stroke='#8a6a50', sw=5) + sum_fruit(110, 246, 1.9)
    fr += circle(222, 150, 26, fill='#a83232', stroke=INK, sw=1) + ''.join(line(222 + 26 * math.cos(k * 0.45), 150 + 26 * math.sin(k * 0.45), 222 + 33 * math.cos(k * 0.45), 150 + 33 * math.sin(k * 0.45), stroke='#8a2428', sw=1.2) for k in range(14)) + T(206, 'PELUDO y ácido', 10.5, 222)
    fl = line(150, 290, 150, 230, stroke='#8a6a50', sw=4)
    rnd = random.Random(3)
    for k in range(60):
        t = k / 60
        w = 44 * (1 - t * 0.75)
        fl += circle(150 + rnd.uniform(-w, w), 236 - t * 150, 5, fill=('#d8dca0', '#c4cc80')[k % 2], stroke=INK, sw=0.5)
    return pack(
        hoja=(sum_leaf(150, 270, 0, 1.45) + T(290, '9–15 folíolos DENTADOS', 10.5, 224), 'Hoja', 'Compuesta y dentada', 'Hojas de 9 a 15 folíolos dentados y vellosos. En otoño se ponen rojas.'),
        flor=(fl, 'Flor', 'Piña verdosa', 'Piñas apretadas de florecitas verdosas, de mayo a julio.'),
        tallo=stem('redondo', '#8a6a50', 'alternas', 'ramas PELUDAS', False, 'Tallo', 'Arbusto de 1–3 m', 'Arbusto con ramas jóvenes cubiertas de pelo. Suelta látex que puede irritar: guantes.', hairs=True, woody=True, sec='Corte: leñoso'),
        raiz=(root_panel('rizoma', '#a07a58', base=shoot_base(150, 135, woody=True, h=70), labels=((150, 142, 206, 256, 'saca rebrotes lejos'),)), 'Raíz', 'Con rebrotes', 'Raíz que saca rebrotes lejos de la planta. Sujeta muy bien los taludes.'),
        fruto=(fr, 'Fruto', 'Rojo y peludo', 'Racimos apretados de frutos rojos y peludos, muy ácidos. Molidos son la especia.'),
        evitar=(ev(sum_branch(150, 285, 1.0), 'hoja COMPUESTA; rojo, peludo', 'Zumaque', 'Rhus coriaria', rol_branch(150, 285, 1.0), 'hoja SENCILLA; fruto NEGRO', 'Roldor', 'Coriaria: MORTAL', 'Qué evitar: roldor, MORTAL'),
                ['Al roldor también lo llaman zumaque en algunos sitios. Sus frutos negros provocan CONVULSIONES. Para cocinar, compra el zumaque molido.', 'NO con alergia al anacardo, al pistacho o al mango: es la misma familia.']))


SPECS = {'sesam': sesam, 'nigella': nigella, 'sumac': sumac}
