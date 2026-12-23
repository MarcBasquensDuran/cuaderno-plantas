from h6 import *
from p03 import palm_leaf
from p84 import oenanthe
from p103 import but_plant


def five_leaf(x, y, a=0, s=1, P=44):
    out = line(*at((0, 0), x, y, a, s), *at((0, P), x, y, a, s), stroke='#a07a4a', sw=1.7 * s)
    for k in range(5):
        out += leaf(x, y, a + (k - 2) * 0.86, s, 50 - abs(k - 2) * 5, 12, 'obovada', 'aserrado', teeth=7, tooth=3.4, color='#5f9a4a', vein='media', pairs=0, petiole=0, sw=0.8)
    return out


def pot_flower(x, y, r=20):
    out = ''
    for k in range(5):
        out += path(smooth(tf(petal_shape(r * 0.8, r * 0.17, 'oval'), x, y, 0.628 + k * 1.2566)), fill='#6f9a4a', stroke=INK, sw=0.6)
    return out + radial_flower(x, y, r, 5, '#f4dc50', 'escotado', center='#e0b830', cr=r * 0.2, stamens=12, stamen_color='#b88a20', sw=0.8)


def rep_plant(x, y, s=1, w=62):
    out = curve([(x - w * s, y - 4 * s), (x - 20 * s, y - 14 * s), (x + 20 * s, y - 6 * s), (x + w * s, y - 12 * s)], '#b86a4a', 2.6 * s)
    for (dx, h, k) in ((-46, 62, 0.6), (0, 82, 0.72), (46, 66, 0.6)):
        out += line(x + dx * s, y - 8 * s, x + dx * s, y - h * s, stroke='#a07a4a', sw=1.6 * s) + five_leaf(x + dx * s, y - h * s, 0, k * s, 0)
        for j in (-1, 0, 1):
            out += line(x + dx * s, y - 6 * s, x + (dx + j * 5) * s, y + 5 * s, stroke='#8a6a4a', sw=0.8)
    for (dx, h) in ((-24, 140), (26, 150)):
        out += line(x + dx * s, y - 9 * s, x + dx * s, y - h * s, stroke='#a07a4a', sw=1.4 * s) + pot_flower(x + dx * s, y - h * s, 16 * s)
    return out


def cinc_en_rama():
    back = ''.join(path(smooth(tf(petal_shape(74, 40, 'escotado'), 150, 160, k * 1.2566)), fill='#f0dc80', stroke=INK, sw=0.8) for k in range(5))
    back += ''.join(path(smooth(tf(petal_shape(46, 8, 'oval'), 150, 160, 0.628 + k * 1.2566)), fill='#8ab05a', stroke=INK, sw=0.8) for k in range(5))
    back += ''.join(path(smooth(tf(petal_shape(42, 9, 'oval'), 150, 160, k * 1.2566)), fill='#5f8a3a', stroke=INK, sw=0.8) for k in range(5)) + circle(150, 160, 9, fill='#7a9a4a', stroke=INK, sw=0.8)
    return pack(
        hoja=(five_leaf(150, 190, 0, 1.75, 44) + T(290, 'CINCO dedos desde un punto', 10.5), 'Hoja', 'Cinco dedos', 'Cinco folíolos dentados que salen de un mismo punto, como los dedos de una mano.'),
        flor=(pot_flower(150, 165, 74) + T(270, 'pétalos con MUESCA, sin barniz', 10.5), 'Flor', 'Amarilla con muescas', 'Flores amarillas de 5 pétalos con una muesca en la punta, de una en una.'),
        tallo=(rep_plant(150, 250, 1.1, 100) + T(284, 'rastrero: enraíza en cada nudo', 10.5), 'Tallo', 'Rastrero', 'Tallos rojizos que se arrastran y enraízan en cada nudo, hasta un metro.'),
        raiz=(root_panel('pivotante', '#7a4a38', W=9, branches=7, base=five_leaf(150, 72, 0, 0.62, 58), labels=((150, 175, 206, 256, 'larga y oscura'),)), 'Raíz', 'Larga y oscura', 'Raíz fina, larga y oscura, muy áspera.'),
        fruto=(back + T(264, 'la flor por DETRÁS: 10 piezas', 10.5), 'Clave', 'Contar por detrás', 'Por detrás de la flor hay diez hojitas verdes, en dos coronas. El ranúnculo tiene cinco.'),
        evitar=(ev(rep_plant(150, 280, 1.0), 'CINCO dedos; 10 piezas', 'Cincoenrama', 'Potentilla reptans', but_plant(150, 288, 1.0), 'pétalos BARNIZADOS; 5 piezas', 'Ranúnculo', 'TÓXICO: quema la boca', 'Qué evitar: ranúnculo, tóxico'),
                ['Los dos se arrastran y dan flor amarilla. Cuenta los dedos de la hoja y dale la vuelta a la flor.', 'Diarrea de más de 3 días, con fiebre o con sangre: al médico.']))


def arg_leaf(x, y, a=0, s=1, under=False, n=8):
    c = '#6a9a58' if not under else '#dfe3e6'
    out = line(*at((0, 34), x, y, a, s), *at((0, -n * 14), x, y, a, s), stroke='#a8604a', sw=1.8 * s)
    for k in range(n):
        L = 13 + 20 * math.sin(math.pi * (k + 1.4) / (n + 1.4))
        for sd in (-1, 1):
            p = at((0, -k * 14), x, y, a, s)
            out += leaf(p[0], p[1], a + sd * 1.15, s, L, L * 0.24, 'oblonga', 'aserrado', teeth=6, tooth=2, color=c, vein='media', pairs=0, petiole=0, sw=0.6)
            q = at((0, -k * 14 - 7), x, y, a, s)
            out += leaf(q[0], q[1], a + sd * 1.2, s, 6, 2, 'oblonga', 'entero', color=c, vein='media', pairs=0, petiole=0, sw=0.4)
    t = at((0, -n * 14), x, y, a, s)
    return out + leaf(t[0], t[1], a, s, 20, 6, 'oblonga', 'aserrado', teeth=5, tooth=2, color=c, vein='media', pairs=0, petiole=0, sw=0.6)


def arg_plant(x, y, s=1):
    out = curve([(x - 66 * s, y), (x, y - 6 * s), (x + 66 * s, y)], '#c0503a', 2.4 * s)
    for (a, u) in ((-1.05, False), (-0.5, True), (0.5, False), (1.05, True)):
        b = at((0, -26), x, y, a, s)
        out += arg_leaf(b[0], b[1], a, 0.72 * s, u, 7)
    return out + line(x, y - 4 * s, x, y - 130 * s, stroke='#a8604a', sw=1.6 * s) + pot_flower(x, y - 134 * s, 17 * s)


def tansy(x, y, s=1):
    out = line(x, y, x, y - 180 * s, stroke='#7a7a4a', sw=3 * s)
    for (h, sd, k) in ((20, -1, 0.75), (44, 1, 0.75), (78, -1, 0.6), (104, 1, 0.5)):
        b = at((0, -20), x, y - h * s, sd * 1.0, k * s)
        L = 82
        out += line(x, y - h * s, *at((0, -L), b[0], b[1], sd * 0.95, k * s), stroke='#4f7a3a', sw=1.6 * s)
        for j in range(7):
            p = at((0, -j * 12), b[0], b[1], sd * 0.95, k * s)
            for q in (-1, 1):
                out += leaf(p[0], p[1], sd * 0.95 + q * 1.0, k * s, 28 - j * 2.4, 5, 'lanceolada', 'aserrado', teeth=5, tooth=3, color='#4f7a3a', vein='media', pairs=0, petiole=0, sw=0.5)
    for (dx, dy) in ((-40, 182), (-22, 196), (-4, 202), (14, 198), (32, 186), (-30, 172), (6, 184), (24, 174), (-12, 184)):
        out += line(x, y - 160 * s, x + dx * s, y - dy * s, stroke='#7a7a4a', sw=1 * s)
    for (dx, dy) in ((-40, 182), (-22, 196), (-4, 202), (14, 198), (32, 186), (-30, 172), (6, 184), (24, 174), (-12, 184)):
        out += circle(x + dx * s, y - dy * s, 8 * s, fill='#e8b820', stroke=INK, sw=0.7) + circle(x + dx * s, y - dy * s, 4 * s, fill='#d09a18', stroke='none')
    return out


def argentina():
    return pack(
        hoja=(arg_leaf(100, 226, 0, 1.25) + arg_leaf(204, 226, 0, 1.25, True) + T(290, 'verde', 10.5, 72) + T(290, 'PLATA por debajo', 10.5, 214), 'Hoja', 'Plateada por debajo', 'Hojas de muchos folíolos dentados, verdes por encima y plateadas por debajo.'),
        flor=(line(150, 292, 150, 170, stroke='#a8604a', sw=4) + pot_flower(150, 160, 66), 'Flor', 'Amarilla, sola', 'Flores amarillas de 5 pétalos, de una en una sobre un rabillo largo.'),
        tallo=(curve([(20, 236), (110, 218), (190, 232), (282, 214)], '#c0503a', 5) + ''.join(arg_leaf(xx, 196, a, 0.62, u, 7) for (xx, a, u) in ((60, -0.25, False), (84, 0.3, True), (216, -0.25, False), (240, 0.3, True))) + ''.join(line(xx + j * 4, 228, xx + j * 9, 252, stroke='#8a6a4a', sw=1.2) for xx in (72, 228) for j in (-1, 0, 1)) + T(282, 'tallos ROJOS que enraízan', 10.5), 'Tallo', 'Rojo y rastrero', 'Tallos rojos y finos que corren por el suelo y hacen plantas nuevas, como la fresa.'),
        raiz=(root_panel('pivotante', '#8a6048', W=11, branches=6, base=arg_leaf(150, 92, -0.7, 0.55, False, 6) + arg_leaf(150, 92, 0.7, 0.55, True, 6), labels=((150, 175, 206, 256, 'no se arranca'),)), 'Raíz', 'Parda', 'Raíz parda y algo gruesa. Aquí la planta no es abundante: déjala.'),
        fruto=(''.join(ellipse(150 + 24 * math.cos(k * 1.047) * (1 if k else 0), 160 + 24 * math.sin(k * 1.047) * (1 if k else 0), 13, 16, k * 1.047, fill='#9a7a50', stroke=INK, sw=0.9) for k in range(7)) + ''.join(path(smooth(tf(petal_shape(74, 13, 'oval'), 150, 160, k * 0.628)), fill='#7a9a5a', stroke=INK, sw=0.7) for k in range(0)) + T(232, 'grupito de semillas secas'), 'Fruto', 'Seco', 'Un grupito de frutitos secos en el centro de la flor.'),
        evitar=(ev(arg_plant(150, 280, 0.92), 'PLATA por debajo; sin olor', 'Argentina', 'Potentilla anserina', tansy(150, 288, 1.0), 'BOTONES; huele fuerte', 'Tanaceto', 'tóxico en cantidad', 'Qué evitar: tanaceto, tóxico'),
                ['Dale la vuelta a la hoja: si no es de plata, no es argentina.', 'NO en el embarazo. Dolor de vientre fuerte con posible embarazo: 112.']))


def fil_leaf(x, y, a=0, s=1, n=13):
    out = line(*at((0, 20), x, y, a, s), *at((0, -n * 9.5), x, y, a, s), stroke='#6a8a4a', sw=1.5 * s)
    for k in range(n):
        L = 7 + 14 * math.sin(math.pi * (k + 1.5) / (n + 1.5))
        for sd in (-1, 1):
            p = at((0, -k * 9.5), x, y, a, s)
            out += leaf(p[0], p[1], a + sd * 1.25, s, L if k % 2 == 0 else L * 0.55, 3.6 if k % 2 == 0 else 2, 'oblonga', 'aserrado', teeth=5, tooth=2, color='#4f8a42', vein='media', pairs=0, petiole=0, sw=0.45)
    t = at((0, -n * 9.5), x, y, a, s)
    return out + leaf(t[0], t[1], a, s, 11, 4, 'oblonga', 'aserrado', teeth=4, tooth=2, color='#4f8a42', vein='media', pairs=0, petiole=0, sw=0.45)


def fil_top(x, y, s=1, w=80):
    return branch_tree(x, y, y - 62 * s, w * s, 3, 3, lambda px, py: (mini_flower(px, py, 6 * s, '#fffaf2', '#e8dca0', 6) if int(px * 7) % 3 else circle(px, py, 3 * s, fill='#f0b0b8', stroke=INK, sw=0.4)), '#8a9a5a', 1.6 * s)


def fil_root(x, y, s=1):
    out = ''
    for (a, L, t) in ((-0.95, 86, 0.6), (-0.45, 108, 0.72), (0.05, 96, 0.55), (0.5, 112, 0.74), (1.0, 82, 0.6)):
        e = at((0, L), x, y, -a, s)
        m = at((0, L * t), x, y, -a, s)
        out += line(x, y, *e, stroke='#7a5a40', sw=1.5 * s) + ellipse(m[0], m[1], 7.5 * s, 13 * s, -a, fill='#8a6448', stroke=INK, sw=0.9)
    return out


def fil_plant(x, y, s=1):
    out = fil_root(x, y - 48 * s, 0.5 * s)
    for a in (-1.2, -0.75, 0.75, 1.2):
        b = at((0, -10), x, y - 50 * s, a, s)
        out += fil_leaf(b[0], b[1], a, 0.6 * s, 11)
    return out + line(x, y - 50 * s, x, y - 160 * s, stroke='#8a9a5a', sw=2.2 * s) + fil_top(x, y - 156 * s, 0.75 * s, 92)


def filipendula():
    petals = radial_flower(150, 165, 66, 6, '#fffaf2', 'oval', center='#d8e0a0', cr=12, stamens=18, stamen_color='#c8b060', sw=1)
    return pack(
        hoja=(fil_leaf(150, 244, 0, 1.45) + T(290, 'como un helecho FINO', 10.5), 'Hoja', 'Parece un helecho', 'Hojas largas con muchos folíolos diminutos, casi todas en el suelo.'),
        flor=(petals + T(262, '6 pétalos; capullos ROSADOS', 10.5), 'Flor', 'Seis pétalos', 'Flores blancas de 6 pétalos, con capullos rosados. Las umbelíferas tienen 5.'),
        tallo=(line(150, 292, 150, 170, stroke='#8a9a5a', sw=4) + fil_top(150, 178, 1.4, 100) + T(250, 'ramas a DISTINTA altura', 10.5, 226), 'Ramillete', 'No es sombrilla', 'Las ramas salen a distinta altura. En una sombrilla, todos los radios salen de un punto.'),
        raiz=(root_panel('ninguna', '#8a6448', base=fil_leaf(150, 92, -0.7, 0.5, 9) + fil_leaf(150, 92, 0.7, 0.5, 9), under='') + fil_root(150, 112, 1.25) + T(284, 'cuentas en HILOS: no se tocan', 10.5, 150, True), 'Raíz', 'Bultos en hilos', 'Raíces finas con bultos como cuentas. No se comen: hay nabos mortales parecidos.'),
        fruto=(''.join(path(smooth(tf([(-6, 14), (-10, 0), (-4, -16), (4, -14), (9, 0), (6, 14)], 84 + (k % 4) * 44, 142 + (k // 4) * 46, 0.2 * (-1) ** k, 1)), fill='#a89a60', stroke=INK, sw=0.9) for k in range(8)) + T(242, 'frutitos rectos, peludos'), 'Fruto', 'Seco', 'Frutitos secos, rectos y peludos. Los de la reina de los prados están retorcidos.'),
        evitar=(ev(fil_plant(150, 285, 1.0), 'prado SECO; cuentas en hilos', 'Filipéndula', 'solo la flor', oenanthe(150, 288, 0.88), 'AGUA; racimo de NABOS', 'Nabo del diablo', 'Oenanthe: MORTAL', 'Qué evitar: nabo del diablo, MORTAL', left_warn=True),
                ['NUNCA pruebes raíces con bultos. Un bocado de nabo del diablo mata.', 'Convulsiones o vómitos tras comer una raíz: 112 YA. Alérgicos a la aspirina: esta planta no.']))


SPECS = {'cinc-en-rama': cinc_en_rama, 'argentina': argentina, 'filipendula': filipendula}
