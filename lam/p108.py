from h6 import *
from p28 import comfrey_plant
from p48 import colchicum


def sal_head(x, y, r=40, color='#8a5a9a', bracts=8):
    out = ''
    for k in range(bracts):
        out += path(smooth(tf([(0, 0), (-r * 0.12, -r * 0.6), (0, -r * 1.3), (r * 0.12, -r * 0.6)], x, y, 2 * math.pi * k / bracts)), fill='#7aa060', stroke=INK, sw=0.7)
    for n, q in ((16, 1.0), (12, 0.68), (8, 0.4)):
        for k in range(n):
            a = 2 * math.pi * k / n + q
            out += path(poly(tf([(-r * 0.07, 0), (-r * 0.12, -r * q), (r * 0.12, -r * q), (r * 0.07, 0)], x, y, a)), fill=light(color, 0.18 if q > 0.6 else 0), stroke=dark(color, 0.3), sw=0.5)
    return out + ''.join(circle(x + r * 0.16 * math.cos(k), y + r * 0.16 * math.sin(k), max(1, r * 0.04), fill='#f0d850', stroke='none') for k in range(7))


def long_root(x, y, s=1, color='#e8d8b8', L=130, w=9):
    out = path(smooth([(x - w * s, y), (x + w * s, y), (x + w * 0.9 * s, y + L * 0.5 * s), (x + w * 0.3 * s, y + L * s), (x - w * 0.3 * s, y + L * s), (x - w * 0.9 * s, y + L * 0.5 * s)]), fill=color, stroke=INK, sw=1)
    for k in range(7):
        out += line(x + (-1) ** k * w * 0.8 * s, y + (20 + k * 15) * s, x + (-1) ** k * (w + 12) * s, y + (28 + k * 15) * s, stroke=dark(color, 0.25), sw=0.8)
    return out


def sal_plant(x, y, s=1, root='#e8d8b8', fl='#8a5a9a', wide=False):
    out = long_root(x, y, 0.62 * s, root)
    for a in (-0.75, -0.4, -0.12, 0.2, 0.5, 0.8):
        out += leaf(x, y, a, s, 120, 14 if wide else 5.5, 'lanceolada' if wide else 'lineal', color='#7aa868', vein='media' if wide else 'paralela', pairs=0 if wide else 2, petiole=0, sw=0.8)
    return out + line(x, y, x + 6 * s, y - 150 * s, stroke='#7aa060', sw=2.4 * s) + sal_head(x + 6 * s, y - 152 * s, 22 * s, fl)


def barballa():
    return pack(
        hoja=(''.join(leaf(150 + dx, 288, a, 1.5, 145, w, 'lineal', color='#7aa868', vein='paralela', pairs=2, petiole=0) for (dx, a, w) in ((-40, -0.18, 7), (0, 0, 9), (42, 0.18, 7))) + T(66, 'como PUERRO, pero con leche', 10.5), 'Hoja', 'Como de puerro', 'Hojas largas y estrechas como de puerro, con la base ancha. Al romperlas sale leche blanca.'),
        flor=(sal_head(150, 170, 70) + T(290, 'se CIERRA a mediodía', 10.5), 'Flor', 'Estrella morada', 'Flor morada en estrella, con puntas verdes más largas que los pétalos. Se cierra a mediodía.'),
        tallo=(line(150, 290, 150, 170, stroke='#7aa060', sw=5) + pappus_clock(150, 150, 84, 40), 'Semillas', 'Pelusa gigante', 'Bola de pelusa grande como una naranja, el segundo año.'),
        raiz=(root_panel('pivotante', '#e8d8b8', W=1, L=20, base='') + long_root(150, 112, 1.2, '#e8d8b8') + ''.join(leaf(150, 112, a, 0.6, 110, 6, 'lineal', color='#7aa868', vein='media', pairs=0, petiole=0) for a in (-0.6, -0.2, 0.2, 0.6)) + callout(158, 190, 220, 256, 'CLARA, con leche'), 'Raíz', 'Lo que se come', 'Raíz larga, delgada y clara. Suelta leche blanca que mancha: pélala bajo el agua y con guantes.'),
        fruto=(achene_pappus(100, 150, 2.6) + achene_pappus(200, 160, 2.2) + T(262, 'usa semilla del AÑO', 11, 150, True), 'Semilla', 'Dura poco', 'La semilla vieja no nace: cómprala cada año.'),
        evitar=(ev(sal_plant(150, 200, 0.8), 'suelta LECHE; raíz larga', 'Salsifí', 'Tragopogon porrifolius', colchicum(150, 275, 1.0), 'sin leche; sale de BULBO', 'Cólquico', 'Colchicum: MORTAL', 'Qué evitar: hojas sin leche'),
                ['Sin flor, las hojas se parecen a las del cólquico y el narciso, tóxicos. El salsifí suelta leche y no tiene bulbo.', 'La primera vez, poca cantidad: la inulina da gases.']))


def escurconera():
    return pack(
        hoja=(leaf(150, 278, 0, 1.6, 122, 22, 'lanceolada', color='#6aa058', pairs=6, petiole=8) + T(66, 'ancha y LISA, no raspa', 10.5), 'Hoja', 'En forma de lanza', 'Hojas anchas en forma de lanza, casi lisas. No raspan como las de la consuelda.'),
        flor=(sal_head(150, 170, 68, '#e8c820', 0) + T(280, 'huele a VAINILLA', 10.5), 'Flor', 'Amarilla', 'Flores amarillas como un diente de león que huelen a vainilla. Se comen en ensalada.'),
        tallo=stem('redondo', '#7aa060', 'alternas', 'suelta LECHE', True, 'Tallo', 'Ramoso', 'Tallo ramificado de 40 a 100 cm. Corta las flores para que engorde la raíz.'),
        raiz=(root_panel('pivotante', '#3a2e28', W=1, L=20, base='') + long_root(150, 112, 1.25, '#3a2e28', 130, 8) + ''.join(leaf(150, 112, a, 0.6, 110, 16, 'lanceolada', color='#6aa058', vein='media', pairs=0, petiole=0) for a in (-0.7, -0.25, 0.25, 0.7)) + callout(158, 190, 220, 256, 'NEGRA por fuera'), 'Raíz', 'Negra y blanca', 'Raíz larga y cilíndrica, negra por fuera y blanca por dentro. Se parte: cava al lado.'),
        fruto=(''.join(achene_pappus(80 + k * 70, 150 + (k % 2) * 16, 2.0) for k in range(3)) + T(250, 'semillas blancas y largas') + T(268, 'siembra en su sitio', 10), 'Semilla', 'Larga y blanca', 'Semillas largas y blancas. No se trasplanta.'),
        evitar=(ev(sal_plant(150, 200, 0.8, '#3a2e28', '#e8c820', True), 'LECHE; hoja lisa; amarilla', 'Escorzonera', 'Scorzonera hispanica', comfrey_plant(150, 285, 1.0), 'BABA; hoja que RASPA', 'Consuelda', 'Symphytum: daña el hígado', 'Qué evitar: consuelda, tóxica'),
                ['La consuelda también tiene la raíz negra por fuera. No suelta leche, sino baba, y sus hojas raspan como lija.', 'No cura mordeduras de víbora, aunque lo diga su nombre: con una mordedura, 112.']))


def cro_tuber(x, y, s=1, a=0):
    out = ''
    w = (6, 10, 13, 15, 14, 12, 9, 6)
    for k, r in enumerate(w):
        p = at(((k - 3.5) * 11, 0), x, y, a, s)
        out += ellipse(p[0], p[1], 7.4 * s, r * s, a, fill='#f8f2e6', stroke=INK, sw=0.9)
    return out


def cro_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 84, 26, 'aovada-ancha', 'festoneado', teeth=9, tooth=3, color='#6a9a50', pairs=6, petiole=18, sw=0.9, hairs=True)


def cro_plant(x, y, s=1, tub=True, col='#6a9a50', fl=False):
    out = line(x, y, x, y - 130 * s, stroke='#7a9a5a', sw=3.4 * s)
    for k, h in enumerate((20, 50, 80, 106)):
        for sd in (-1, 1):
            b = at((0, -14), x, y - h * s, sd * 1.05, s)
            out += cro_leaf(b[0], b[1], sd * 1.05, (0.72 - k * 0.09) * s)
    if tub:
        for (dx, dy, a) in ((-42, 26, 0.3), (6, 40, -0.1), (48, 24, -0.35)):
            out += line(x, y, x + dx * s, y + dy * s, stroke='#d8c8a0', sw=1.4) + cro_tuber(x + dx * s, y + dy * s, 0.5 * s, a)
    if fl:
        for k in range(5):
            for sd in (-1, 1):
                out += labiate_flower(x + sd * 7 * s, y - (134 + k * 13) * s, 0.42 * s, '#8a3a6a', sd * 0.5)
    return out


def crosne():
    return pack(
        hoja=(cro_leaf(150, 252, 0, 1.95) + T(66, 'arrugada; NO huele a menta', 10.5), 'Hoja', 'Áspera y arrugada', 'Hojas ásperas y arrugadas, de dos en dos, como una menta sin olor.'),
        flor=(line(150, 290, 150, 80, stroke='#7a9a5a', sw=4) + ''.join(labiate_flower(150 + sd * 16, 250 - k * 34, 1.0, '#c890c0', sd * 0.5) for k in range(5) for sd in (-1, 1)), 'Flor', 'Rara vez florece', 'Florecitas rosadas o lilas en verano, aunque aquí casi nunca florece.'),
        tallo=stem('cuadrado', '#7a9a5a', 'opuestas', 'CUADRADO', False, 'Tallo', 'Cuadrado', 'Tallo cuadrado y peludo de 30 a 40 cm.', hairs=True),
        raiz=(root_panel('fibrosa', '#d8c8a0', base=cro_plant(150, 112, 0.55, False), L=60) + cro_tuber(86, 176, 0.9, 0.25) + cro_tuber(158, 206, 0.9, -0.1) + cro_tuber(228, 172, 0.9, -0.3) + T(262, 'se cosecha al secarse la mata', 10.5), 'Raíz', 'Tubérculos en la punta', 'Tubérculos en la punta de rizomas finos. Cosecha desde noviembre, según comas.'),
        fruto=(cro_tuber(150, 140, 2.3) + T(214, 'con ANILLOS, como una oruga') + T(236, 'lava con sal gorda; no se pela', 10.5) + T(258, 'empieza con pocos: da gases', 10.5), 'Tubérculo', 'Con anillos', 'Blanco y con anillos, como una oruga. Crujiente, entre alcachofa y nuez.'),
        evitar=(ev(cro_plant(150, 200, 1.0), 'tubérculos con ANILLOS', 'Crosne', 'Stachys affinis', cro_plant(150, 262, 0.95, False, '#5a8a48', True), 'huele MAL; sin tubérculos', 'Ortiga hedionda', 'Stachys sylvatica', 'Crosne y ortiga hedionda', False, True),
                ['La ortiga hedionda, silvestre, no es tóxica, pero apesta y no da tubérculos.', 'Se extiende: ponlo en maceta o en un rincón fijo.']))


SPECS = {'barballa': barballa, 'escurconera': escurconera, 'crosne': crosne}
