from h6 import *
from p03 import malva_leaf
from p76 import foxglove_spike
from p82 import oleander_twig


def mal_flower(x, y, r=40, col='#a02a5a', eye=None, col_len=0.5):
    out = radial_flower(x, y, r, 5, col, 'ancho', center=eye or dark(col, 0.35), cr=r * 0.2, veins=True, sw=0.9)
    if eye:
        for k in range(5):
            a = k * 1.2566
            for v in (-0.2, 0, 0.2):
                out += line(x, y, x + r * 0.55 * math.sin(a + v), y - r * 0.55 * math.cos(a + v), stroke=eye, sw=max(1, r * 0.04))
        out += circle(x, y, r * 0.22, fill=eye, stroke='none')
    L = r * col_len
    out += line(x, y, x, y - L, stroke='#f4ecd0', sw=r * 0.11)
    for k in range(12):
        out += circle(x + (-1) ** k * r * 0.09, y - L * (0.25 + 0.75 * k / 12), r * 0.05, fill='#f4dc60', stroke='#a88a30', sw=0.3)
    return out


def alc_plant(x, y, s=1):
    out = ''
    for a in (-1.2, 1.2):
        b = at((0, -26), x, y, a, s)
        out += malva_leaf(b[0], b[1], a * 0.6, 0.55 * s)
    out += line(x, y, x, y - 210 * s, stroke='#7a9a5a', sw=4.5 * s)
    for k in range(5):
        sd = (-1) ** k
        out += malva_leaf(x + sd * 22 * s, y - (50 + k * 26) * s, sd * 0.7, 0.24 * s)
    for k in range(6):
        out += mal_flower(x + (-1) ** k * 13 * s, y - (74 + k * 23) * s, (19 - k * 1.6) * s, ('#a02a5a', '#e07a9a')[k % 2])
    return out + ''.join(circle(x + (-1) ** k * 3 * s, y - (208 + k * 6) * s, 5 * s, fill='#8aa860', stroke=INK, sw=0.5) for k in range(3))


def cheese(x, y, r=34):
    out = ''
    for k in range(18):
        a = 2 * math.pi * k / 18
        out += path(poly([(x, y), (x + r * math.sin(a), y - r * math.cos(a)), (x + r * math.sin(a + 0.33), y - r * math.cos(a + 0.33))]), fill=('#c8b480', '#b8a470')[k % 2], stroke=INK, sw=0.7)
    return out + circle(x, y, r * 0.2, fill='#8a7a4a', stroke=INK, sw=0.7)


def malva_real():
    return pack(
        hoja=(malva_leaf(150, 216, 0, 1.45) + T(284, 'GRANDE, redonda y rugosa', 10.5), 'Hoja', 'Como malva gigante', 'Hojas de hasta 20 cm, redondas y rugosas, con lóbulos suaves.'),
        flor=(mal_flower(150, 166, 88, '#7a1a42') + T(284, 'de 6–10 cm, pegada a la vara', 10.5), 'Flor', 'Grande', 'Flores de 6 a 10 cm, del blanco al granate casi negro.'),
        tallo=(alc_plant(150, 290, 1.02), 'Planta', 'Vara altísima', 'Vara derecha de 1,5 a 3 metros, con flores de abajo arriba.'),
        raiz=(root_panel('pivotante', '#d8c8a0', W=18, base=malva_leaf(150, 104, -0.7, 0.4) + malva_leaf(150, 104, 0.7, 0.4), labels=((150, 175, 206, 256, 'muy profunda'),)), 'Raíz', 'Profunda', 'Raíz gruesa y profunda: no se trasplanta de mayor.'),
        fruto=(cheese(150, 160, 58) + T(250, 'QUESITO, como en las malvas'), 'Fruto', 'Un quesito', 'Fruto redondo partido en porciones, como un quesito.'),
        evitar=(ev(alc_plant(150, 290, 0.98), 'flor ABIERTA; hoja redonda', 'Malva real', 'Alcea rosea', foxglove_spike(150, 288, 1.0), 'CAMPANAS que cuelgan', 'Dedalera', 'Digitalis: MORTAL', 'Qué evitar: dedalera, MORTAL'),
                ['Las dos hacen varas altas de flores en los jardines. La dedalera para el corazón.', 'Tos con fiebre, ahogo o sangre: al médico.']))


def sab_calyx(x, y, s=1, col='#b0142a'):
    out = line(x, y, x, y + 26 * s, stroke='#8a2a2a', sw=4 * s)
    for a in (-0.62, 0.62, -0.32, 0.32, 0):
        out += path(smooth(tf([(-9, 2), (-17, -28), (-10, -60), (0, -82), (10, -60), (17, -28), (9, 2)], x, y, a, s)), fill=mix(col, '#ffffff', 0.06 if a else 0.14), stroke=INK, sw=1)
    for k in range(-3, 4):
        out += path(smooth(tf([(k * 5, 4), (k * 9, -6), (k * 10, -16)], x, y, 0, s), False), stroke='#8a1a2a', sw=3 * s)
    return out


def sab_leaf(x, y, a=0, s=1):
    out = line(*at((0, 0), x, y, a, s), *at((0, 34), x, y, a, s), stroke='#a83a3a', sw=2 * s)
    for (k, L) in ((-1.0, 66), (1.0, 66), (0, 92)):
        out += leaf(x, y, a + k * 0.8, s, L, 13, 'lanceolada', 'aserrado', teeth=10, tooth=2.4, color='#4f8a42', vein='media', pairs=0, petiole=0, sw=0.9)
    return out


def sab_plant(x, y, s=1):
    out = line(x, y, x, y - 195 * s, stroke='#a83a3a', sw=4 * s)
    for k in range(6):
        sd = (-1) ** k
        h = 34 + k * 27
        b = (x + sd * 16 * s, y - (h + 12) * s)
        out += sab_leaf(b[0], b[1], sd * 0.75, 0.42 * s)
        if k > 0:
            out += sab_calyx(x - sd * 13 * s, y - h * s, 0.27 * s)
    return out + mal_flower(x, y - 204 * s, 21 * s, '#f8ecc8', '#7a1430')


def karkade():
    glass = path(poly([(112, 96), (188, 96), (178, 236), (122, 236)]), fill='#e8f0f4', stroke=INK, sw=1.3) + path(poly([(115, 128), (185, 128), (177.5, 233), (122.5, 233)]), fill='#c0183a', stroke='none') + ''.join(path(poly(tf([(-10, -10), (10, -10), (10, 10), (-10, 10)], xx, yy, a)), fill='#f4d0d8', stroke='#ffffff', sw=1) for (xx, yy, a) in ((136, 146, 0.3), (160, 156, -0.4)))
    return pack(
        hoja=(sab_leaf(150, 206, 0, 1.6) + T(290, 'rabillo ROJO', 10.5, 226), 'Hoja', 'De tres dedos', 'Hojas de 3 a 5 dedos con el rabillo rojo.'),
        flor=(mal_flower(150, 166, 86, '#f8ecc8', '#7a1430') + T(284, 'crema con ojo GRANATE; un día', 10.5), 'Flor', 'Dura un día', 'Flor crema con el centro granate. No es la parte que se usa.'),
        tallo=(sab_plant(150, 290, 1.02), 'Planta', 'Tallos rojos', 'Planta de 1 a 2 metros con tallos rojos. Necesita mucho calor.'),
        raiz=(sab_calyx(150, 218, 1.7) + T(288, 'esto es la «flor» de Jamaica', 10.5, 150, True), 'Cáliz', 'La parte que se usa', 'El cáliz rojo y carnoso que envuelve el fruto. Es ácido, como la grosella.'),
        fruto=(glass + T(262, 'baja un poco la TENSIÓN', 11, 150, True) + T(280, 'embarazo: NO', 11, 150, True, DANG), 'Bebida', 'Refresco rojo', 'Baja un poco la tensión. Con pastillas para la tensión, consulta. En el embarazo, no.'),
        evitar=(ev(sab_calyx(150, 210, 1.25), 'CÁLIZ rojo y ácido', 'Flor de Jamaica', 'H. sabdariffa', mal_flower(150, 180, 58, '#c8a0e0', '#8a1a42'), 'flor de SETO', 'Hibisco de jardín', 'H. syriacus', 'Dos hibiscos', False, True),
                ['Solo el primero hace el refresco rojo y baja la tensión.', 'NO dejes nunca las pastillas de la tensión. Desmayo o dolor de pecho: 112.']))


def syr_leaf(x, y, a=0, s=1):
    out = line(*at((0, 0), x, y, a, s), *at((0, 18), x, y, a, s), stroke='#7a8a4a', sw=1.6 * s)
    return out + path(poly(tf([(0, 0), (-16, -6), (-22, -18), (-30, -34), (-20, -36), (-24, -46), (-13, -46), (-12, -58), (-6, -62), (0, -78), (6, -62), (12, -58), (13, -46), (24, -46), (20, -36), (30, -34), (22, -18), (16, -6)], x, y, a, s)), fill='#5a8f48', stroke=INK, sw=0.9) + ''.join(line(*at((0, 0), x, y, a, s), *at(p, x, y, a, s), stroke='#2f5a2a', sw=0.8) for p in ((0, -70), (-24, -32), (24, -32)))


def syr_shrub(x, y, s=1):
    out = ''
    for (dx, h) in ((-48, 170), (-16, 205), (20, 200), (50, 165)):
        out += curve([(x, y), (x + dx * 0.4 * s, y - h * 0.5 * s), (x + dx * s, y - h * s)], '#8a7a5a', 3 * s)
        for k in range(4):
            t = 0.35 + k * 0.17
            out += syr_leaf(x + dx * t ** 1.2 * s + (-1) ** k * 6 * s, y - h * t * s, (-1) ** k * 0.9, 0.36 * s)
    for (dx, h) in ((-46, 150), (-14, 196), (24, 186), (50, 144), (4, 138), (-26, 112)):
        out += mal_flower(x + dx * s, y - h * s, 18 * s, '#c8a0e0', '#8a1a42')
    return out


def hibisc():
    return pack(
        hoja=(syr_leaf(150, 236, 0, 2.1) + T(290, 'TRES puntas, con dientes', 10.5), 'Hoja', 'Tres puntas', 'Hojas de tres puntas con dientes. Caen en invierno.'),
        flor=(mal_flower(150, 166, 88, '#c8a0e0', '#8a1a42') + T(284, 'COLUMNA en el centro', 11, 150, True), 'Flor', 'Con columna', 'Flores de 6 a 10 cm con el centro granate y una columna de estambres.'),
        tallo=(syr_shrub(150, 290, 1.02), 'Planta', 'Arbusto de seto', 'Arbusto de 2 a 3 metros que florece todo el verano.'),
        raiz=(root_panel('lenosa', base=syr_shrub(150, 112, 0.34)), 'Raíz', 'Leñosa', 'Raíz leñosa.'),
        fruto=(path(smooth([(116, 214), (112, 168), (130, 124), (150, 112), (170, 124), (188, 168), (184, 214), (150, 226)]), fill='#b89a68', stroke=INK, sw=1.2) + ''.join(line(150, 114, 124 + k * 26, 220, stroke='#7a5a34', sw=1.2) for k in range(3)) + T(256, 'cápsula seca de CINCO partes', 10.5), 'Fruto', 'Cápsula seca', 'Cápsula parda que queda en la rama todo el invierno.'),
        evitar=(ev(syr_shrub(150, 288, 0.98), 'COLUMNA central; hoja de 3', 'Hibisco', 'Hibiscus syriacus', oleander_twig(150, 285, 1.0), 'hoja LARGA y dura', 'Adelfa', 'Nerium: MORTAL', 'Qué evitar: adelfa, MORTAL'),
                ['Crecen en los mismos setos. La adelfa para el corazón: una hoja basta para enfermar.', 'Solo flores de tu jardín, sin tratar. Vómitos o pulso raro: 112.']))


SPECS = {'malva-real': malva_real, 'karkade': karkade, 'hibisc': hibisc}
