from h6 import *
from p54 import arrow_leaf
from p73 import spurge_plant


def sal_stem(x, y, a=0, s=1, n=7, col='#7ab050', w=9):
    out = ''
    for k in range(n):
        c = at((0, -10 - k * 17), x, y, a, s)
        ww = w * (1 - 0.05 * k)
        out += path(smooth(tf([(-ww * 0.7, 9), (-ww, -6), (-ww * 0.5, -10), (ww * 0.5, -10), (ww, -6), (ww * 0.7, 9)], c[0], c[1], a, s), k=0.4), fill=col, stroke=INK, sw=0.8)
    c = at((0, -10 - n * 17), x, y, a, s)
    return out + ellipse(c[0], c[1] + 3 * s, w * 0.55 * s, 8 * s, a, fill=col, stroke=INK, sw=0.8)


def sal_plant(x, y, s=1, red=False):
    col = '#7ab050' if not red else '#c04a4a'
    out = ''
    for (h, sd, n) in ((20, -1, 5), (20, 1, 5), (54, -1, 4), (54, 1, 4), (88, -1, 3), (88, 1, 3)):
        out += sal_stem(x + sd * 6 * s, y - h * s, sd * 0.62, 0.8 * s, n, col, 8)
    return out + sal_stem(x, y, 0, s, 9, col, 9)


def salicornia():
    salt = ''.join(path(poly(tf([(-7, -7), (7, -7), (7, 7), (-7, 7)], 90 + (k * 37) % 130, 120 + (k * 53) % 90, k * 0.5)), fill='#ffffff', stroke='#8a9aa8', sw=1) for k in range(12))
    return pack(
        hoja=(sal_stem(110, 262, 0, 1.45, 6) + sal_stem(200, 262, 0.12, 1.3, 6) + T(290, 'trozos CARNOSOS, sin hojas', 10.5), 'Tallo', 'Como cuentas', 'Tallos carnosos por trozos, sin hojas a la vista. Crujen y saben a sal.'),
        flor=(sal_stem(150, 285, 0, 1.55, 6) + ''.join(circle(150 + sd * 9, 254 - k * 26.4, 3, fill='#f4e070', stroke='#a88a30', sw=0.6) for k in range(5) for sd in (-1, 1)) + T(84, 'flor DIMINUTA, casi no se ve', 10.5), 'Flor', 'Casi invisible', 'Florecitas diminutas hundidas en los nudos, a final de verano.'),
        tallo=(sal_plant(86, 250, 0.98) + sal_plant(214, 250, 0.98, True) + T(280, 'verano', 10.5, 86) + T(280, 'otoño: ROJA', 10.5, 214), 'Planta', 'Verde y luego roja', 'Como un arbolito de 10 a 40 cm. En otoño tiñe de rojo la marisma.'),
        raiz=(path(poly([(12, 220), (288, 220), (288, 288), (12, 288)]), fill='#b8a890', stroke='none') + path(smooth([(12, 222), (90, 214), (180, 224), (288, 216)], False), stroke='#7aa8c0', sw=5) + ''.join(sal_plant(60 + k * 45, 226, 0.45 + 0.08 * (k % 2)) for k in range(5)) + T(270, 'marisma: suele ser zona PROTEGIDA', 10.5, 150, True), 'Dónde vive', 'Marisma salada', 'Vive en marismas y salinas, que suelen estar protegidas. Se compra cultivada.'),
        fruto=(salt + T(256, 'MUCHA SAL', 13, 150, True, DANG) + T(276, 'tensión, corazón o riñón: NO', 10.5), 'Cuidado', 'Mucha sal', 'Lleva mucha sal. No para quien tiene la tensión alta o el corazón o el riñón delicados.'),
        evitar=(ev(sal_plant(150, 285, 1.0), 'CUENTAS; sin leche', 'Salicornia', 'comprada', spurge_plant(150, 285, 1.0), 'LECHE blanca que quema', 'Lechetrezna', 'TÓXICA: ojos', 'Qué evitar: lechetrezna, tóxica'),
                ['En la costa, todo lo que suelte leche blanca se deja. En los ojos: lava 15 minutos y a urgencias.', 'Con piernas hinchadas o ahogo y enfermedad del corazón: 112.']))


def bm_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 92, 33, 'ovada', 'ondulado', teeth=5, tooth=4, color='#3f8a3a', pairs=5, petiole=44, sw=1, waxy=True) + line(*at((0, 44), x, y, a, s), *at((0, -10), x, y, a, s), stroke='#c05a6a', sw=2.6 * s)


def bm_plant(x, y, s=1):
    out = ''
    for a in (-1.35, -0.9, 0.9, 1.35):
        b = at((0, -26), x, y, a, s)
        out += bm_leaf(b[0], b[1], a, 0.6 * s)
    for (dx, h) in ((-36, 150), (4, 185), (42, 145)):
        out += curve([(x, y), (x + dx * 0.4 * s, y - h * 0.5 * s), (x + dx * s, y - h * s)], '#a85a5a', 2.4 * s)
        for k in range(12):
            t = 0.35 + k * 0.055
            out += circle(x + dx * t ** 1.2 * s + (-1) ** k * 4 * s, y - h * t * s, 3.6 * s, fill='#a8c070', stroke=INK, sw=0.5)
    return out


def bleda_mar():
    fam = bm_leaf(66, 190, 0, 0.72) + T(250, 'acelga', 10.5, 66) + ellipse(150, 176, 25, 27, 0, fill='#8a1a3a', stroke=INK, sw=1.1) + path(smooth([(142, 200), (150, 230), (158, 200)]), fill='#8a1a3a', stroke=INK, sw=1) + bm_leaf(150, 128, 0, 0.35) + T(250, 'remolacha', 10.5, 150) + path(smooth([(210, 140), (208, 176), (234, 232), (260, 176), (258, 140), (234, 130)]), fill='#f0ead8', stroke=INK, sw=1.1) + bm_leaf(234, 112, 0, 0.35) + T(250, 'de azúcar', 10.5, 234)
    return pack(
        hoja=(bm_leaf(150, 220, 0, 1.55) + T(290, 'BRILLANTE y gruesa', 10.5, 226), 'Hoja', 'Brillante', 'Hojas brillantes y gruesas, como una acelga pequeña, a menudo con el rabillo rojo.'),
        flor=(line(150, 292, 150, 76, stroke='#a85a5a', sw=5) + ''.join(circle(150 + (-1) ** k * 13 + ((k // 2) % 2) * (-1) ** k * 7, 270 - k * 9.4, 7.5, fill='#a8c070', stroke=INK, sw=0.8) for k in range(20)) + T(284, 'bolitas VERDES', 10.5, 226), 'Flor', 'Espiga verde', 'Espigas largas de florecitas verdes, en verano.'),
        tallo=(bm_plant(150, 285, 1.12), 'Planta', 'Medio tumbada', 'Mata medio tumbada de 30 a 80 cm, en playas de piedra y acantilados.'),
        raiz=(root_panel('pivotante', '#d8c0a8', W=14, base=bm_leaf(150, 88, -0.7, 0.45) + bm_leaf(150, 88, 0.7, 0.45), labels=((150, 175, 206, 256, 'dura, fibrosa'),)), 'Raíz', 'Dura', 'Raíz dura y fibrosa. Los agricultores la engordaron hasta hacer la remolacha.'),
        fruto=(fam + T(276, 'sus tres hijas cultivadas', 10.5), 'Familia', 'La abuela', 'De ella vienen la acelga, la remolacha roja y la de azúcar.'),
        evitar=(ev(bm_plant(150, 288, 1.0), 'BRILLANTE; base recta', 'Acelga marina', 'hervida', ''.join(arrow_leaf(150 + dx, 210 + dy, a, 0.95) for (dx, dy, a) in ((-34, 6, -0.45), (0, 0, 0), (34, 6, 0.45))), 'punta de FLECHA', 'Aro', 'QUEMA la boca', 'Qué evitar: aro, tóxico'),
                ['El aro tiene dos orejas hacia atrás, como una flecha. Un bocado quema la boca como agujas.', 'Lengua hinchada o ahogo: 112. Piedras en el riñón: poca o ninguna.']))


def ck_leaf(x, y, a=0, s=1):
    out = line(*at((0, 14), x, y, a, s), *at((0, -84), x, y, a, s), stroke='#7aa088', sw=9 * s)
    for (h, sd, L) in ((22, -1, 26), (30, 1, 28), (46, -1, 24), (54, 1, 24), (68, -1, 16), (74, 1, 14)):
        b = at((0, -h), x, y, a, s)
        e = at((0, -L), b[0], b[1], a + sd * 0.95, s)
        out += line(*b, *e, stroke='#7aa088', sw=7.5 * s)
    return out


def ck_fruit(x, y, s=1, a=0):
    out = path(smooth(tf([(-9, 0), (-14, -18), (-20, -24), (-10, -30), (10, -30), (20, -24), (14, -18), (9, 0)], x, y, a, s)), fill='#a8b878', stroke=INK, sw=1)
    return out + path(smooth(tf([(-11, -31), (-13, -46), (-6, -62), (0, -70), (6, -62), (13, -46), (11, -31)], x, y, a, s)), fill='#b8c888', stroke=INK, sw=1)


def ck_plant(x, y, s=1):
    out = ''
    for (dx, h) in ((-56, 95), (-20, 140), (22, 145), (58, 92)):
        out += curve([(x, y), (x + dx * 0.6 * s, y - h * 0.45 * s), (x + dx * s, y - h * s)], '#8a9a78', 3 * s)
        for k in range(3):
            t = 0.3 + k * 0.2
            out += ck_leaf(x + dx * t ** 0.9 * s, y - h * t * s, (-1) ** k * 0.9, 0.36 * s)
        for k in range(4):
            out += cross_flower(x + (dx + (k - 1.5) * 9) * s, y - (h + 4 + (k % 2) * 8) * s, 7 * s, '#d8b0e4')
    return out


def ravec_mar():
    sea = path(poly([(12, 150), (288, 150), (288, 196), (12, 208)]), fill='#a8d0e4', stroke='none') + path(poly([(12, 208), (288, 196), (288, 288), (12, 288)]), fill='#ecdcb0', stroke='none') + ck_plant(150, 262, 0.62) + ''.join(ck_fruit(xx, yy, 0.4, 1.4) for (xx, yy) in ((60, 178), (230, 172)))
    return pack(
        hoja=(ck_leaf(150, 240, 0, 1.8) + T(292, 'CARNOSA, recortada, azulada', 10.5), 'Hoja', 'Carnosa', 'Hojas carnosas y recortadas, verde azulado, con sabor a rúcula picante.'),
        flor=(cross_flower(150, 164, 66, '#d8b0e4') + T(262, '4 pétalos en CRUZ, lila', 10.5), 'Flor', 'Lila, en cruz', 'Flores lila claro de 4 pétalos, con olor dulce.'),
        tallo=(ck_plant(150, 276, 1.2), 'Planta', 'Tumbada en la arena', 'Mata carnosa de 15 a 40 cm que sujeta la primera arena.'),
        raiz=(sea + T(100, 'primera línea de PLAYA', 11, 150, True) + T(118, 'no la arranques: sujeta la duna', 10.5), 'Dónde vive', 'La primera de la playa', 'Es la primera planta de la playa y ayuda a formar la duna.'),
        fruto=(ck_fruit(150, 240, 2.3) + T(116, 'esta mitad VIAJA', 10.5, 236) + T(206, 'esta se QUEDA', 10.5, 236), 'Fruto', 'Cohete de dos piezas', 'Fruto en dos piezas: la de arriba flota y viaja por el mar; la de abajo se queda.'),
        evitar=(ev(ck_plant(150, 275, 1.0), 'flor en CRUZ; sin leche', 'Oruga de mar', 'solo unas hojas', spurge_plant(150, 285, 1.0), 'LECHE blanca que quema', 'Lechetrezna', 'TÓXICA: ojos', 'Qué evitar: lechetrezna, tóxica'),
                ['Rompe una hojita: si sale leche blanca, déjala y lávate las manos.', 'Leche en un ojo: agua 15 minutos y a urgencias.']))


SPECS = {'salicornia': salicornia, 'bleda-mar': bleda_mar, 'ravec-mar': ravec_mar}
