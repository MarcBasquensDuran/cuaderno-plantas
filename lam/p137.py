from h6 import *
from p26 import aethusa_specimen
from p05 import cicuta_specimen


def scaled(body, s, cx=150, cy=288):
    return f'<g transform="translate({f(cx)} {f(cy)}) scale({s}) translate({f(-cx)} {f(-cy)})">{body}</g>'


def beard(x, y, s=1):
    """Umbelita con 3 brácteas colgantes."""
    out = ''
    for k in range(9):
        a = -1.25 + k * 0.3125
        ex, ey = x + 44 * s * math.sin(a), y - 34 * s * math.cos(a) - 6 * s
        out += line(x, y, ex, ey, stroke='#6a8a5a', sw=1.6 * s) + radial_flower(ex, ey, 11 * s, 5, '#ffffff', 'escotado', center='#d8e0a0', cr=2 * s, sw=0.7)
    for dx in (-17, -8, 14):
        out += path(smooth([(x + dx * 0.4 * s, y), (x + dx * 1.5 * s, y + 30 * s), (x + dx * 1.7 * s, y + 66 * s)], False), stroke='#3f6a32', sw=3.4 * s)
    return out


def pars_plant(x, y, s=1):
    out = ''
    for a in (-0.95, 0.95, -0.4, 0.4):
        out += parsley_leaf(x, y - 20 * s, a, 0.72 * s, 110, '#4f8a3a')
    return out + line(x, y, x, y - 170 * s, stroke='#6a9a4a', sw=4 * s) + umbel(x, y - 160 * s, 46 * s, 9, '#c8d060', 6, 1.8 * s)


def julivert_gos():
    return pack(
        hoja=(parsley_leaf(150, 284, 0, 1.65, 110, '#2f5a2a') + T(66, 'huele MAL', 11, 236, True), 'Hoja', 'Perejil oscuro', 'Hojas como las del perejil, más oscuras y brillantes por debajo. Huelen mal.'),
        flor=(line(150, 292, 150, 190, stroke='#6a8a5a', sw=4) + beard(150, 186, 1.5) + T(66, 'la BARBA: 3 tiras que cuelgan', 11.5, 150, True, DANG), 'Flor', 'La barba', 'Flores blancas con tres tiras verdes largas que cuelgan debajo, como una barba.'),
        tallo=stem('redondo', '#6a8a5a', 'alternas', 'liso, hueco', True, 'Tallo', 'De 10 a 80 cm', 'Tallo liso y hueco, de 10 a 80 cm, a veces con rayas rojizas.'),
        raiz=(root_panel('pivotante', '#e8e0cc', L=110, W=7, base=pars_plant(80, 112, 0.36) + scaled(aethusa_specimen(), 0.32, 150, 292).replace('translate(150 292)', 'translate(158 112)') + pars_plant(232, 112, 0.36)) + T(284, 'nace ENTRE el perejil', 11.5, 150, True, DANG), 'En el huerto', 'Mezclado', 'Mala hierba que nace entre el perejil sembrado.'),
        fruto=(line(150, 288, 150, 226, stroke='#6a8a5a', sw=3) + ''.join(line(150, 228, 60 + k * 45, 164, stroke='#6a8a5a', sw=1.6) + ellipse(60 + k * 45, 146, 15, 20, 0, fill='#c8c890', stroke=INK, sw=1) + ''.join(curve([(60 + k * 45 + d, 128), (60 + k * 45 + d * 1.5, 146), (60 + k * 45 + d, 164)], '#7a7a3a', 1.8) for d in (-7, 0, 7)) for k in range(5)), 'Fruto', 'Bolita con costillas', 'Frutos redondeados con costillas gruesas.'),
        evitar=(ev(pars_plant(150, 288, 1.05), 'huele a PEREJIL', 'Perejil', 'Petroselinum crispum', aethusa_specimen(), 'BARBA; flor blanca', 'Perejil de perro', 'TÓXICO', 'Qué evitar: perejil de perro'),
                ['Puede ser también CICUTA de joven. Si una mata no huele a perejil, tira todo el manojo.', 'Ha comido: 91 562 04 20 ya. Debilidad, temblor o ahogo: 112.']))


def ferula_plant(x, y, s=1):
    out = line(x, y, x, y - 190 * s, stroke='#8aa060', sw=9 * s)
    for (a, k) in ((-1.25, 3), (1.25, 5), (-0.85, 7), (0.85, 9)):
        out += feathery(x, y - 6 * s, a, 0.86 * s, 100, 3, 0.5, '#5f9a4a', 1.0, k)
    for (h, sd) in ((86, -1), (118, 1), (146, -1), (160, 1)):
        out += path(smooth([(x, y - (h - 16) * s), (x + sd * 13 * s, y - h * s), (x + sd * 8 * s, y - (h + 18) * s), (x, y - (h + 10) * s)]), fill='#a8c080', stroke=INK, sw=0.8)
        ex, ey = x + sd * 40 * s, y - (h + 34) * s
        out += line(x, y - (h + 6) * s, ex, ey, stroke='#8aa060', sw=2.4 * s) + ball(ex, ey, 17 * s)
    return out + ball(x, y - 204 * s, 27 * s)


def ball(x, y, r, col='#ecc820'):
    out = ''
    for k in range(34):
        q = r * math.sqrt((k + 0.5) / 34)
        px, py = x + q * math.cos(k * 2.4), y + q * math.sin(k * 2.4)
        out += line(x, y, px, py, stroke='#a8a840', sw=0.5) + circle(px, py, r * 0.16, fill=col, stroke='#9a7a10', sw=0.5)
    return out


def fenn_plant(x, y, s=1):
    out = line(x, y, x, y - 170 * s, stroke='#8fae8a', sw=4 * s)
    for (h, a, k) in ((14, -0.9, 4), (40, 0.9, 6), (84, -0.8, 8), (104, 0.8, 3)):
        out += feathery(x, y - h * s, a, 0.62 * s, 95, 3, 0.45, '#5f8a45', 0.9, k)
    return out + umbel(x, y - 160 * s, 46 * s, 12, '#e3c934', 6, 1.8 * s)


def canyaferla():
    person = circle(76, 162, 11, fill='#c8a888', stroke=INK, sw=1) + path(smooth([(62, 178), (90, 178), (94, 224), (88, 286), (64, 286), (58, 224)], k=0.25), fill='#5a7a9a', stroke=INK, sw=1)
    drop = path('M150 84 C118 142 100 172 100 200 A50 50 0 0 0 200 200 C200 172 182 142 150 84 Z', fill='#c8202a', stroke=INK, sw=1.3) + ellipse(130, 196, 8, 18, 0.3, fill='#f0a0a0', stroke='none')
    return pack(
        hoja=(feathery(150, 266, 0, 1.6, 104, 4, 0.5, '#5f9a4a', 1.2, 4) + T(290, 'hilos blandos; NO huele a anís', 10.5), 'Hoja', 'En hilos largos', 'Hojas divididas en hilos largos y blandos. No huelen a anís.'),
        flor=(line(150, 292, 150, 200, stroke='#8aa060', sw=9) + ball(150, 164, 62) + ball(70, 206, 30) + ball(230, 206, 30) + line(150, 262, 74, 226, stroke='#8aa060', sw=4) + line(150, 262, 226, 226, stroke='#8aa060', sw=4), 'Flor', 'Bolas amarillas', 'Grandes bolas de flores amarillas, de abril a junio.'),
        tallo=(person + ferula_plant(194, 286, 0.88) + T(66, 'de 2 a 3 METROS', 11, 82, True), 'Planta', 'Más alta que tú', 'Planta gigante de 2 a 3 metros.'),
        raiz=(line(110, 290, 110, 76, stroke='#8aa060', sw=34) + path(smooth([(127, 250), (176, 214), (168, 150), (127, 132)]), fill='#b8cc90', stroke=INK, sw=1.2) + ''.join(curve([(127, 246 - k * 6), (150 + k * 5, 206 - k * 6), (130, 140 + k * 4)], '#7a9a5a', 0.9) for k in range(4)) + circle(226, 170, 30, fill='#8aa060', stroke=INK, sw=1.2) + circle(226, 170, 24, fill='#fbf8ea', stroke='#c8c0a0', sw=1) + T(222, 'médula blanca', 10.5, 226) + T(270, 'VAINA enorme', 11, 190, True), 'Tallo', 'Vainas y médula', 'Vainas enormes en cada hoja y médula blanca y ligera dentro del tallo.'),
        fruto=(drop + T(272, 'la sangre NO coagula', 12.5, 150, True, DANG) + T(290, 'tarda DÍAS en notarse', 10.5), 'Peligro', 'Hemorragias', 'Su veneno actúa como el matarratas: la sangre no coagula. Tarda días.'),
        evitar=(ev(fenn_plant(150, 288, 1.0), 'huele a ANÍS; fino', 'Hinojo', 'Foeniculum vulgare', ferula_plant(150, 288, 0.74), 'NO huele; tallo grueso', 'Cañaheja', 'TÓXICA', 'Qué evitar: cañaheja por hinojo'),
                ['Frota la hoja: si no huele a anís, no es hinojo.', 'Ha comido: 91 562 04 20 aunque esté bien. Sangra y no para: 112. Con Sintrom, urgencias.']))


def tap_leaf(x, y, a=0, s=1):
    out = line(*at((0, 26), x, y, a, s), *at((0, -96), x, y, a, s), stroke='#8aa870', sw=4 * s)
    for (h, l) in ((14, 62), (46, 56), (76, 40)):
        for sd in (-1, 1):
            b = at((0, -h), x, y, a, s)
            out += leaf(b[0], b[1], a + sd * 0.95, s, l, l * 0.34, 'eliptica', 'dentado', teeth=5, tooth=6, color='#7a9a68', pairs=4, petiole=2, sw=0.9, hairs=True)
    t = at((0, -92), x, y, a, s)
    return out + leaf(t[0], t[1], a, s, 46, 17, 'eliptica', 'dentado', teeth=5, tooth=5, color='#7a9a68', pairs=4, petiole=2, sw=0.9, hairs=True)


def tap_plant(x, y, s=1):
    out = line(x, y, x, y - 176 * s, stroke='#8aa870', sw=5 * s)
    for (h, a, k) in ((10, -1.15, 0.62), (14, 1.15, 0.62), (24, -0.6, 0.6), (28, 0.6, 0.6)):
        out += tap_leaf(*at((0, -18), x, y - h * s, a, s), a, k * s)
    for (h, sd) in ((112, -1), (134, 1)):
        out += path(smooth([(x, y - (h - 14) * s), (x + sd * 11 * s, y - h * s), (x, y - (h + 14) * s)]), fill='#b8cc98', stroke=INK, sw=0.8)
        out += line(x, y - (h + 8) * s, x + sd * 34 * s, y - (h + 32) * s, stroke='#8aa870', sw=2 * s) + ball(x + sd * 34 * s, y - (h + 36) * s, 13 * s, '#e8d030')
    return out + ball(x, y - 192 * s, 25 * s, '#e8d030')


def tap_fruit(x, y, s=1, a=0):
    out = ''
    for sd in (-1, 1):
        out += path(smooth(tf([(sd * 3, -46), (sd * 26, -40), (sd * 32, 0), (sd * 26, 40), (sd * 3, 46)], x, y, a, s)), fill='#e8d8a0', stroke=INK, sw=1)
        out += path(smooth(tf([(sd * 2, -42), (sd * 13, -36), (sd * 15, 0), (sd * 13, 36), (sd * 2, 42)], x, y, a, s)), fill='#d8c480', stroke=INK, sw=0.8)
    return out + ellipse(x, y, 5 * s, 40 * s, a, fill='#a88848', stroke=INK, sw=1)


def wcar_plant(x, y, s=1):
    out = line(x, y, x, y - 165 * s, stroke='#6a9a4a', sw=4 * s)
    for (h, a, k) in ((8, -1.0, 2), (12, 1.0, 5), (40, -0.8, 7), (60, 0.8, 9)):
        out += feathery(x, y - h * s, a, 0.66 * s, 95, 3, 0.6, '#5f8a45', 1.1, k)
    return out + umbel(x, y - 158 * s, 52 * s, 13, '#ffffff', 7, 1.9 * s) + circle(x, y - 206 * s, 3 * s, fill='#6a1a3a', stroke='none')


def tapsia():
    arm = path(smooth([(24, 212), (120, 168), (208, 150), (268, 126), (282, 158), (220, 204), (130, 236), (30, 262)]), fill='#e8b890', stroke=INK, sw=1.2)
    for (px, py, r) in ((112, 206, 13), (142, 190, 16), (176, 186, 12), (204, 172, 15), (88, 220, 9)):
        arm += circle(px, py, r + 6, fill='#e07a6a', stroke='none') + circle(px, py, r, fill='#f6e0b8', stroke='#a84a3a', sw=1.1)
    return pack(
        hoja=(tap_leaf(150, 252, 0, 1.6), 'Hoja', 'Peluda y arrugada', 'Hojas grandes de trozos anchos, arrugadas y muy peludas.'),
        flor=(line(150, 292, 150, 200, stroke='#8aa870', sw=6) + ''.join(line(150, 226, 150 + 96 * math.sin(a), 226 - 124 * math.cos(a), stroke='#8aa870', sw=2) + ball(150 + 96 * math.sin(a), 226 - 124 * math.cos(a), 17, '#e8d030') for a in (-1.2, -0.8, -0.4, 0, 0.4, 0.8, 1.2)), 'Flor', 'Bolitas amarillas', 'Umbela redonda de bolitas de flores amarillas, de mayo a julio.'),
        tallo=(tap_plant(150, 286, 1.05), 'Planta', 'De 1 a 2 m', 'Mata de 1 a 2 metros con vainas hinchadas en el tallo.'),
        raiz=(arm + T(84, 'la savia de la RAÍZ', 12, 150, True) + T(284, 'hace AMPOLLAS', 13, 150, True, DANG), 'Piel', 'Ampollas', 'La savia de la raíz quema la piel. Lava 15 minutos con agua y jabón.'),
        fruto=(tap_fruit(96, 160, 1.35, -0.2) + tap_fruit(208, 160, 1.35, 0.2) + T(266, '4 ALAS, como hélices', 11.5, 150, True), 'Fruto', 'Con cuatro alas', 'Frutos planos con cuatro alas de papel. Es la mejor pista.'),
        evitar=(ev(wcar_plant(150, 288, 1.0), 'flor BLANCA; hoja fina', 'Zanahoria silvestre', 'se parece a la CICUTA', tap_plant(150, 288, 0.98), 'AMARILLA; hoja peluda', 'Tapsia', 'TÓXICA', 'Zanahoria silvestre y tapsia', True, False, True),
                ['Tampoco recojas zanahoria silvestre si no eres experto: se parece a la cicuta.', 'Ha tragado raíz: 91 562 04 20 ya. Ampollas grandes o en la cara: urgencias.']))


SPECS = {'julivert-gos': julivert_gos, 'canyaferla': canyaferla, 'tapsia': tapsia}
