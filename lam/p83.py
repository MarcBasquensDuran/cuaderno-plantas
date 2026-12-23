from h6 import *
from p76 import foxglove_spike
from p16 import foxglove_rosette
from p66 import senecio_plant


# ------------------------------------------------------------ ERÍSIM
def eri_leaf(x, y, a=0, s=1, L=120, W=40):
    return leaf(x, y, a, s, L, W, 'obovada', 'dentado', teeth=10, tooth=3, color='#6f9a55', pairs=5, petiole=10, lobes=4, lobe_depth=0.62, runcinate=True, sw=0.9)


def eri_branch(x, y, a, s=1, L=110, pods=8):
    out = path(poly([(x, y), at((0, -L), x, y, a, s)], False), stroke='#6a8a4a', sw=1.8 * s)
    for k in range(pods):
        for sd in (-1, 1):
            p = at((sd * 2.2, -14 - k * (L - 30) / pods), x, y, a, s)
            q = at((sd * 3.4, -14 - k * (L - 30) / pods - 15), x, y, a, s)
            out += line(p[0], p[1], q[0], q[1], stroke='#4f7a3a', sw=1.8 * s)
    t = at((0, -L), x, y, a, s)
    for k in range(5):
        an = k * 1.2566
        out += cross_flower(t[0] + 5 * s * math.cos(an), t[1] + 4 * s * math.sin(an), 4.2 * s, '#f4e060')
    return out


def eri_plant(x, y, s=1):
    out = line(x, y, x, y - 150 * s, stroke='#6a8a4a', sw=3 * s)
    for a in (-1.0, 1.0):
        out += eri_leaf(x, y - 8 * s, a, 0.65 * s)
    out += eri_leaf(x, y - 45 * s, -1.2, 0.45 * s)
    for (h, a, L) in ((70, 1.25, 80), (95, -1.25, 80), (120, 1.1, 66)):
        out += eri_branch(x, y - h * s, a, s, L, 6)
    return out + eri_branch(x, y - 148 * s, 0, s, 66, 5)


def erisim():
    fl = eri_branch(110, 290, 0, 1.6, 120, 7)
    fl += cross_flower(226, 150, 42, '#f4e060') + ''.join(circle(226 + 9 * math.cos(k * 1.047), 150 + 9 * math.sin(k * 1.047), 2.4, fill='#e0b820', stroke='none') for k in range(6))
    fr = line(110, 285, 110, 70, stroke='#6a8a4a', sw=4)
    for k in range(7):
        for sd in (-1, 1):
            fr += path(smooth([(110 + sd * 3, 270 - k * 28), (110 + sd * 8, 262 - k * 28), (110 + sd * 7, 234 - k * 28)], False), stroke='#4f7a3a', sw=4)
    return pack(
        hoja=(eri_leaf(150, 254, 0.05, 1.6) + callout(154, 80, 232, 64, 'lóbulo final mayor', 'middle') + T(290, 'las de abajo, muy recortadas', 10), 'Hoja', 'Recortada',
              'Hojas de abajo muy recortadas, con el lóbulo de la punta más grande; las de arriba, más pequeñas y en punta de flecha.'),
        flor=(fl + T(214, '4 pétalos en CRUZ', 10.5, 226, True) + T(230, 'solo 3–4 mm', 10, 226), 'Flor', 'Amarillo pálido, diminuta',
              'Florecitas amarillo pálido de cuatro pétalos en cruz, de 3 a 4 mm, agrupadas en la punta de las ramas.'),
        tallo=(eri_plant(140, 288, 1.15) + callout(196, 196, 246, 236, 'ramas a 90°', 'middle'), 'Tallo', 'Tieso, ramas abiertas',
               'Tallo tieso de 30 a 80 cm, con ramas que salen casi en ángulo recto, como un candelabro.'),
        raiz=(root_panel('pivotante', '#e0d4b8', W=9, base=eri_leaf(150, 112, -0.9, 0.5) + eri_leaf(150, 112, 0.9, 0.5) + shoot_base(150, 110, '#6a8a4a', 40), labels=((150, 175, 208, 250, 'fina; planta anual'),)), 'Raíz', 'Pivotante, fina',
              'Raíz pivotante fina. La planta vive una sola temporada.'),
        fruto=(fr + callout(118, 180, 196, 150, 'vainitas PEGADAS', 'start') + T(170, 'al tallo', 10.5, 236), 'Fruto', 'Como agujas',
               'Vainitas de 1 a 2 cm, finas como agujas y apretadas contra el tallo. Es la mejor clave para reconocerlo.'),
        evitar=(ev(eri_plant(150, 288, 1.0), 'flor en CRUZ; vainas pegadas', 'Erísimo', 'Sisymbrium officinale', senecio_plant(150, 285, 1.0), 'botones amarillos y vilanos', 'Senecio común', 'daña el hígado', 'Qué evitar: senecio, tóxico'),
                ['El senecio común crece en los mismos sitios y daña el hígado: sus flores son botones amarillos sin pétalos en cruz y luego hacen pelusa blanca.',
                 'CUIDADO con el nombre: las plantas del género Erysimum (alhelíes) tienen flores grandes y sustancias tóxicas para el corazón.']))


# ------------------------------------------------------------ EPILOBI
def ep_flower(x, y, r=26, color='#d868a8'):
    out = ''
    for a in (0.78, 2.35, 3.93, 5.5):
        out += path(smooth(tf(petal_shape(r * 0.95, r * 0.11, 'oval'), x, y, a)), fill='#9a3a6a', stroke=INK, sw=0.5)
    out += radial_flower(x, y, r, 4, color, 'escotado', center='#f4e8d0', cr=r * 0.12, stamens=8, stamen_color='#7a2a4a')
    return out


def ep_leaf(x, y, a=0, s=1, L=130, W=13):
    return leaf(x, y, a, s, L, W, 'lanceolada', 'entero', color='#5f8f55', vein='pinnada', pairs=9, petiole=2, sw=0.8)


def ep_plant(x, y, s=1):
    out = line(x, y, x, y - 215 * s, stroke='#9a5a5a', sw=2.8 * s)
    for k in range(9):
        out += ep_leaf(x, y - (12 + k * 13) * s, (-1) ** k * 1.0, 0.55 * s)
    for k in range(7):
        sd = (-1) ** k
        h = 132 + k * 11
        ex, ey = x + sd * (32 - k * 3) * s, y - (h + 10) * s
        out += line(x, y - h * s, ex, ey, stroke='#a84a6a', sw=2 * s)
        if k < 5:
            out += ep_flower(ex + sd * 6 * s, ey - 3 * s, 10 * s)
        else:
            out += ellipse(ex, ey, 3 * s, 6 * s, sd * 0.6, fill='#b84a7a', stroke=INK, sw=0.5)
    return out


def epilobi():
    hj = ep_leaf(110, 280, -0.05, 1.7, 125, 15)
    p = [at((13 * math.sin(math.pi * t) * 0.8, -125 * t), 110, 280, -0.05, 1.7) for t in (0.1, 0.3, 0.5, 0.7, 0.9)]
    hj += curve(p, '#c8dcb8', 1.6) + callout(p[2][0], p[2][1], 158, 130, 'nervio junto al borde', 'start') + T(286, 'estrecha, sin dientes', 10.5, 216)
    fl = line(150, 190, 110, 285, stroke='#a84a6a', sw=6) + ep_flower(156, 150, 66) + callout(124, 250, 206, 268, 'el «rabillo» es el FRUTO', 'middle')
    fr = ''
    for a in (-0.55, -0.2, 0.2, 0.55):
        fr += curve([(120, 280), at((0, -90), 120, 280, a * 0.6, 1), at((a * 20, -170), 120, 280, a, 1)], '#a8785a', 3)
    rnd = random.Random(4)
    for _ in range(16):
        cx, cy = 60 + rnd.uniform(0, 190), 80 + rnd.uniform(0, 110)
        for j in range(7):
            fr += line(cx, cy, cx + 8 * math.cos(j * 0.45 + 3.3), cy + 8 * math.sin(j * 0.45 + 3.3), stroke='#b8b8b0', sw=0.6)
        fr += ellipse(cx, cy + 2, 1.4, 2.6, 0, fill='#6a4a2a', stroke='none')
    fox = foxglove_rosette(150, 280, 0.75) + foxglove_spike(150, 275, 1.0, 185, 7)
    return pack(
        hoja=(hj, 'Hoja', 'Larga y estrecha', 'Hojas largas y estrechas, alternas, con un nervio que corre junto al borde. En el epilobio pequeño son peludas y suaves.'),
        flor=(fl, 'Flor', 'Rosa, de 4 pétalos', 'Flores rosas de cuatro pétalos sobre un «rabillo» largo y rojizo, que en realidad es el fruto.'),
        tallo=(ep_plant(150, 290, 1.05) + T(66, 'recto, hasta 1,5 m', 10.5, 236), 'Tallo', 'Recto, con una espiga', 'Tallo recto y rojizo de hasta 1,5 m, con una espiga larga que florece de abajo arriba.'),
        raiz=(root_panel('rizoma', '#c8a888', base=shoot_base(150, 135, '#9a5a5a', 70), labels=((150, 142, 208, 256, 'corre bajo tierra'),)), 'Raíz', 'Rizoma que se extiende', 'Raíces que corren bajo tierra y sacan plantas nuevas: puede cubrir un claro entero.'),
        fruto=(fr + T(60, 'se abre en 4 tiras', 10.5) + callout(150, 118, 222, 226, 'semillas con PELUSA', 'middle'), 'Fruto', 'Aguja que se abre', 'Cápsula de 3 a 8 cm, fina como una aguja, que se abre en cuatro tiras y suelta semillas con pelusa blanca.'),
        evitar=(ev(ep_plant(150, 290, 1.0), '4 pétalos; hoja ESTRECHA', 'Epilobio', 'E. angustifolium', fox, 'DEDALES; hoja ancha y gris', 'Dedalera', 'Digitalis purpurea', 'Qué evitar: dedalera, MORTAL'),
                ['PELIGRO MORTAL: la dedalera crece en los mismos claros y también da espigas rosas. Sus flores son dedales colgantes y sus hojas, anchas, arrugadas y con pelo gris por debajo.',
                 'Recoge el epilobio solo en FLOR. Y solo sirve si el médico ya ha dicho que la próstata está aumentada de forma benigna.']))


# ------------------------------------------------------------ POLIPODI
def polipodi():
    un = fern_frond(130, 238, -0.03, 0.95, 185, 11, 62, '#8ab060', True)
    rz = rock_wall(214) + curve([(30, 206), (100, 200), (180, 208), (272, 200)], '#6a4a2a', 17) + curve([(30, 206), (100, 200), (180, 208), (272, 200)], '#a87a4a', 13)
    for k in range(22):
        rz += line(36 + k * 11, 200 + 4 * math.sin(k), 41 + k * 11, 193 + 4 * math.sin(k), stroke='#7a4a1a', sw=1.6)
    for x in (70, 150, 226):
        rz += fern_frond(x, 180, (x - 150) * 0.002, 0.6, 150, 9, 38)
    wall = rock_wall(222) + ''.join(fern_frond(x, 214, a, 0.72, 160, 9, 34) for x, a in ((90, -0.35), (150, 0.0), (212, 0.35)))
    left = rock_wall(232) + ''.join(fern_frond(x, 226, a, 0.8, 160, 9, 36) for x, a in ((118, -0.3), (156, 0.02), (190, 0.32)))
    right = line(30, 284, 270, 284, stroke='#8a6a44', sw=3) + ''.join(fern_frond(150, 268, a, 0.9, 205, 12, 40, '#4f8a3a', False, True) for a in (-0.42, 0.42, 0.0))
    return pack(
        hoja=(fern_frond(150, 238, 0, 0.98, 185, 11, 62) + T(294, 'partida UNA vez, en lóbulos lisos', 10.5), 'Hoja', 'Fronde de 15–40 cm', 'Hoja de helecho pequeña, partida una sola vez en lóbulos de borde casi liso.'),
        flor=(un + callout(164, 176, 246, 108, 'bolitas AMARILLAS', 'middle') + T(294, 'los helechos no tienen flores', 10.5), 'Por debajo', 'Esporas, no flores', 'No tiene flores. Por debajo de la hoja, bolitas amarillas o anaranjadas en dos filas en cada lóbulo: son los sacos de esporas.'),
        tallo=(wall, 'Dónde crece', 'En rocas, muros y troncos', 'Crece agarrado a rocas con musgo, muros viejos y troncos, no en la tierra. Es una clave importante.'),
        raiz=(rz + callout(120, 198, 150, 290, 'rizoma con escamas PARDAS', 'middle'), 'Rizoma', 'Es la parte que se usa', 'Rizoma rastrero, grueso como un lápiz, con escamas pardas, a ras de la roca. Es la parte que se usa.'),
        fruto=(''.join(circle(90 + (k % 4) * 40, 130 + (k // 4) * 40, 14, fill='#e8a020', stroke='#8a5a10', sw=1) + ''.join(circle(90 + (k % 4) * 40 + 7 * math.cos(j), 130 + (k // 4) * 40 + 7 * math.sin(j), 2.2, fill='#f4c860', stroke='none') for j in range(6)) for k in range(12)) + T(262, 'sin velo que las tape', 10.5), 'Soros', 'Vistos con lupa', 'Los montoncitos de esporas son redondos y están al aire, sin una telilla que los cubra. Salen de primavera a otoño.'),
        evitar=(ev(left, 'en ROCA; partida 1 vez', 'Polipodio', 'Polypodium vulgare', right, 'en TIERRA; partida 2 veces', 'Helecho macho', 'Dryopteris: tóxico', 'Qué evitar: otros helechos'),
                ['El helecho macho es TÓXICO: sale de la tierra en forma de embudo, con hojas grandes partidas dos veces. Su rizoma puede dañar la vista.',
                 'El helecho común (Pteridium), de hojas triangulares de más de un metro, puede provocar cáncer. No uses ninguno.']))


SPECS = {'erisim': erisim, 'epilobi': epilobi, 'polipodi': polipodi}
