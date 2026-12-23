from h6 import *
from p16 import foxglove_rosette
from p31 import lavender_plant
from p76 import aconite_plant


def stoe_head(x, y, s=1, a=0):
    out = ''
    for r in range(8):
        for k in (-1.5, -0.5, 0.5, 1.5):
            c = at((k * 8, -r * 7.5), x, y, a, s)
            out += path(poly(tf([(-5, 4), (0, -6), (5, 4)], c[0], c[1], a, s)), fill=('#6a4a5a', '#7a5a68')[r % 2], stroke=INK, sw=0.5)
        if r % 2 == 0:
            for k in (-1, 1):
                c = at((k * 8, -r * 7.5 - 3), x, y, a, s)
                out += circle(c[0], c[1], 2.8 * s, fill='#3a1a5a', stroke='none')
    t = at((0, -60), x, y, a, s)
    for d in (-0.6, -0.2, 0.2, 0.6):
        out += path(smooth(tf([(-3, 0), (-9, -18), (-5, -38), (3, -40), (9, -20), (3, 0)], t[0], t[1], a + d, s)), fill='#a45ac8', stroke=INK, sw=0.8)
    return out


def stoe_plant(x, y, s=1):
    out = ''
    for k in range(5):
        a = (k - 2) * 0.27
        L = 128 - abs(k - 2) * 12
        out += line(x, y, *at((0, -L), x, y, a, s), stroke='#9aa08a', sw=2 * s)
        for j in range(5):
            p = at((0, -12 - j * 17), x, y, a, s)
            for sd in (-1, 1):
                out += leaf(p[0], p[1], a + sd * 0.7, s, 30, 3.4, 'lineal', color='#a4ae98', vein='media', pairs=0, petiole=0, sw=0.6)
        t = at((0, -L), x, y, a, s)
        out += stoe_head(t[0], t[1], 0.5 * s, a)
    return out


def cap_ase():
    return pack(
        hoja=(''.join(leaf(150, 270, a, 1.3, 120, 9, 'lineal', color='#a4ae98', vein='media', pairs=0, petiole=0, sw=0.9) for a in (-0.7, -0.35, 0, 0.35, 0.7)) + T(290, 'estrechas y GRISES', 10.5), 'Hoja', 'Estrecha y gris', 'Hojas estrechas, grises, con el borde enrollado.'),
        flor=(line(150, 292, 150, 230, stroke='#9aa08a', sw=5) + stoe_head(150, 226, 1.75) + T(104, 'PENACHO', 11.5, 244, True), 'Flor', 'Con penacho', 'Espiga gruesa granate, con flores casi negras y un penacho de orejas violeta.'),
        tallo=stem('cuadrado', '#9aa08a', 'opuestas', 'leñoso abajo', False, 'Tallo', 'Gris y cuadrado', 'Ramitas grises y cuadradas; mata leñosa de 30 a 60 cm.'),
        raiz=(root_panel('lenosa', base=stoe_plant(150, 112, 0.42)) + T(284, 'solo en suelo ÁCIDO', 10.5, 150, True), 'Raíz', 'Suelo ácido', 'Raíz leñosa. Donde crece, la tierra es ácida: granito, pizarra o arena.'),
        fruto=(bottle(150, 252, 1.0) + T(284, 'ALCANFOR: convulsiones en niños', 10.5, 150, True, DANG), 'Peligro', 'El aceite esencial', 'Su esencia lleva alcanfor. Tragada puede dar convulsiones en minutos.'),
        evitar=(ev(stoe_plant(150, 285, 1.0), 'PENACHO; alcanfor', 'Cantueso', 'solo aroma', lavender_plant(150, 290, 0.95), 'sin penacho; olor dulce', 'Lavanda', 'esta, para infusión', 'Cantueso y lavanda', False, True, True),
                ['Para dormir se usa la lavanda (Lavandula angustifolia), no el cantueso.', 'Un niño ha tragado aceite: 91 562 04 20 ya. Convulsión o mucho sueño: 112.']))


def bottle(x, y, s=1):
    out = path(smooth(tf([(-34, 0), (-36, -70), (-30, -92), (-13, -104), (-13, -122), (13, -122), (13, -104), (30, -92), (36, -70), (34, 0)], x, y, 0, s), k=0.2), fill='#7a4a20', stroke=INK, sw=1.3)
    out += path(poly(tf([(-16, -122), (-16, -146), (16, -146), (16, -122)], x, y, 0, s)), fill='#2a2a2a', stroke=INK, sw=1)
    out += path(poly(tf([(-32, -20), (-32, -72), (32, -72), (32, -20)], x, y, 0, s)), fill='#fbf6e4', stroke=INK, sw=0.8)
    return out + path(poly(tf([(0, -66), (20, -30), (-20, -30)], x, y, 0, s)), fill='#f4c820', stroke=INK, sw=1) + text(x, y - 35 * s, '!', 20 * s, 'middle', fill=INK, weight='bold')


def scl_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 96, 40, 'ovada', 'festoneado', teeth=12, tooth=3, color='#8fa878', pairs=7, petiole=22, hairs=True, sw=0.9) + wrinkle(x, y, a, s, 96, 40, 'ovada', '#8fa878', 36, 5)


def scl_plant(x, y, s=1):
    out = ''
    for a in (-1.35, -0.85, 0.85, 1.35):
        b = at((0, -14), x, y, a, s)
        out += scl_leaf(b[0], b[1], a, 0.62 * s)
    out += line(x, y, x, y - 200 * s, stroke='#9aa078', sw=4 * s)
    for (h, L) in ((90, 52), (118, 42), (146, 30)):
        for sd in (-1, 1):
            e = (x + sd * L * s, y - (h + 34) * s)
            out += curve([(x, y - h * s), (x + sd * L * 0.7 * s, y - (h + 8) * s), e], '#9aa078', 2 * s)
            for t in (0.55, 1):
                fx, fy = x + sd * L * t * s, y - (h + 34 * t ** 1.5) * s
                out += path(smooth(tf([(0, 5), (-9, -2), (0, -10), (9, -2)], fx, fy, 0, s)), fill='#e8a8c0', stroke=INK, sw=0.5) + labiate_flower(fx, fy, 0.4 * s, '#c0b0e0', sd * 0.5)
    for h in (168, 184, 200):
        out += path(smooth(tf([(0, 5), (-9, -2), (0, -10), (9, -2)], x, y - h * s, 0, s)), fill='#e8a8c0', stroke=INK, sw=0.5) + labiate_flower(x, y - h * s, 0.4 * s, '#c0b0e0', 0.4)
    return out


def salvia_romana():
    fl = line(150, 292, 150, 80, stroke='#9aa078', sw=5)
    for k in range(3):
        yy = 236 - k * 66
        for sd in (-1, 1):
            fl += path(smooth(tf([(0, 8), (-26, -6), (-6, -40), (20, -10)], 150 + sd * 16, yy, sd * 0.9, 1)), fill='#e8a8c0', stroke=INK, sw=0.9) + labiate_flower(150 + sd * 20, yy - 4, 1.05, '#c0b0e0', sd * 0.7)
    return pack(
        hoja=(scl_leaf(150, 256, 0, 1.6) + T(292, 'arrugada; huele MUCHO', 10.5, 226), 'Hoja', 'Grande y arrugada', 'Hojas de hasta 20 cm, arrugadas y peludas, de olor fuerte y agradable.'),
        flor=(fl + T(290, 'hojitas ROSAS', 10.5, 226), 'Flor', 'Entre hojitas rosas', 'Flores lila y crema entre hojitas rosadas como de papel.'),
        tallo=stem('cuadrado', '#9aa078', 'opuestas', 'hojas de DOS en dos', False, 'Tallo', 'Cuadrado', 'Tallo cuadrado y pegajoso, de hasta 1 metro. El de la dedalera es redondo.', hairs=True),
        raiz=(root_panel('pivotante', '#a88a68', W=12, base=scl_leaf(150, 106, -0.8, 0.5) + scl_leaf(150, 106, 0.8, 0.5), labels=((150, 175, 206, 256, 'vive 2 años'),)), 'Raíz', 'Gruesa', 'El primer año hace hojas; el segundo florece, da semilla y muere.'),
        fruto=(''.join(ellipse(80 + k * 48, 170, 17, 22, 0, fill='#dfeaf0', stroke='#8aa0b0', sw=0.8) + ellipse(80 + k * 48, 170, 7, 10, 0, fill='#6a4a34', stroke=INK, sw=0.8) for k in range(4)) + T(222, 'semilla mojada: hace GELATINA', 10.5) + T(240, 'no se pone en el ojo', 10.5, 150, True, DANG), 'Semilla', 'Con gelatina', 'La semilla mojada suelta gelatina. Antes se usaba en los ojos: hoy, solo agua limpia o suero.'),
        evitar=(ev(scl_plant(150, 288, 0.98), 'hojas de DOS en dos; HUELE', 'Salvia romana', 'sembrada por ti', foxglove_rosette(150, 285, 1.0), 'roseta; NO huele', 'Dedalera', 'Digitalis: MORTAL', 'Qué evitar: dedalera, MORTAL'),
                ['No la recojas del campo sin flor: usa solo la que has sembrado.', 'Náuseas, pulso raro o ves amarillo tras comer hojas: 112 YA.']))


def pra_flower(x, y, s=1, a=0, col='#4848c0'):
    out = path(smooth(tf([(-4, 4), (-6, -10), (0, -16), (7, -10), (4, 4)], x, y, a, s)), fill='#7a7a5a', stroke=INK, sw=0.7)
    out += path(smooth(tf([(0, -12), (-4, -30), (4, -52), (26, -58), (38, -46), (24, -48), (12, -38), (10, -18)], x, y, a, s)), fill=col, stroke=INK, sw=0.9)
    out += path(smooth(tf([(6, -16), (18, -26), (32, -20), (34, -8), (22, -6), (10, -8)], x, y, a, s)), fill=light(col, 0.18), stroke=INK, sw=0.8)
    return out + line(*at((30, -52), x, y, a, s), *at((44, -56), x, y, a, s), stroke=dark(col, 0.2), sw=1.1 * s)


def pra_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 92, 27, 'ovada', 'festoneado', teeth=11, tooth=3, color='#5f8f45', pairs=7, petiole=26, sw=0.9) + wrinkle(x, y, a, s, 92, 27, 'ovada', '#5f8f45', 26, 3)


def pra_plant(x, y, s=1):
    out = ''
    for a in (-1.4, -0.95, 0.95, 1.4):
        out += pra_leaf(*at((0, -16), x, y, a, s), a, 0.68 * s)
    out += line(x, y, x, y - 205 * s, stroke='#7a6a6a', sw=3 * s)
    for k in range(6):
        for sd in (-1, 1):
            if sd > 0:
                out += pra_flower(x + 2 * s, y - (92 + k * 20) * s, 0.42 * s)
            else:
                out += f'<g transform="translate({f(2 * x)} 0) scale(-1 1)">' + pra_flower(x + 2 * s, y - (100 + k * 20) * s, 0.42 * s) + '</g>'
    return out


def salvia_prats():
    return pack(
        hoja=(pra_leaf(150, 238, 0, 1.6) + T(290, 'arrugada, con poco olor', 10.5, 226), 'Hoja', 'En roseta', 'Hojas arrugadas y verdes, casi todas en el suelo.'),
        flor=(pra_flower(108, 252, 3.0) + T(284, 'casco CURVADO, azul intenso', 10.5), 'Flor', 'Azul con casco', 'Flores azul intenso de 2 cm con un casco muy curvado, de mayo a julio.'),
        tallo=stem('cuadrado', '#7a6a6a', 'opuestas', 'casi SIN hojas', False, 'Tallo', 'Cuadrado', 'Tallo cuadrado con muy pocas hojas, algo pegajoso arriba.', hairs=True),
        raiz=(root_panel('pivotante', '#8a6048', W=12, base=pra_leaf(150, 104, -0.8, 0.55) + pra_leaf(150, 104, 0.8, 0.55), labels=((150, 175, 206, 256, 'vive muchos años'),)), 'Raíz', 'Profunda', 'Raíz leñosa y profunda. No se arranca.'),
        fruto=(nutlets(150, 170, 3.0, '#5a4030', '#7a6a5a') + T(250, 'cuatro semillas en el cáliz', 10.5), 'Fruto', 'Cuatro semillas', 'Cuatro semillitas pardas en el fondo del cáliz seco.'),
        evitar=(ev(pra_plant(150, 288, 1.0), 'tallo CUADRADO; hoja ENTERA', 'Salvia de prado', 'Salvia pratensis', aconite_plant(150, 288, 1.0), 'hoja CORTADA; tallo redondo', 'Acónito', 'Aconitum: MORTAL', 'Qué evitar: acónito, MORTAL'),
                ['Las dos son azules y con casco. Toca el tallo y mira la hoja antes de poner una flor en un plato.', 'Hormigueo en la boca: 112 YA.']))


SPECS = {'cap-ase': cap_ase, 'salvia-romana': salvia_romana, 'salvia-prats': salvia_prats}
