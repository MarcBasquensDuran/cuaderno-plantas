from h6 import *
from p05 import cicuta_specimen


# ------------------------------------------------------------ CERFULL
def lace_leaf(x, y, a=0, s=1, color='#8ac45a'):
    return parsley_leaf(x, y, a, s, 120, color, 0.8) + ''.join(parsley_leaf(*at((sd * 34, -46), x, y, a, s), a + sd * 0.8, 0.4 * s, 110, color, 0.7) for sd in (-1, 1))


def chervil(x, y, s=1):
    out = line(x, y, x, y - 170 * s, stroke='#9ac06a', sw=3 * s)
    for (h, a, k) in ((20, -1.0, 0.75), (46, 1.0, 0.72), (84, -0.85, 0.56), (112, 0.85, 0.5)):
        out += lace_leaf(x, y - h * s, a, k * s)
    for (dx, h) in ((-34, 176), (0, 200), (34, 172)):
        out += line(x, y - 150 * s, x + dx * s, y - h * s, stroke='#9ac06a', sw=1.4 * s)
        for k in range(4):
            a = -0.7 + k * 0.47
            ex, ey = x + (dx + 13 * math.sin(a)) * s, y - (h + 11 * math.cos(a)) * s
            out += line(x + dx * s, y - h * s, ex, ey, stroke='#9ac06a', sw=0.7) + ''.join(circle(ex + (j - 1) * 3.4 * s, ey - (j % 2) * 2.4 * s, 2.2 * s, fill='#ffffff', stroke='#7a8a6a', sw=0.4) for j in range(3))
    return out


def cerfull():
    fl = line(150, 290, 150, 190, stroke='#9ac06a', sw=4)
    for k in range(4):
        a = -0.9 + k * 0.6
        ex, ey = 150 + 100 * math.sin(a), 190 - 84 * math.cos(a)
        fl += line(150, 190, ex, ey, stroke='#9ac06a', sw=2)
        for j in range(5):
            b = a - 0.9 + j * 0.45
            fx, fy = ex + 24 * math.sin(b), ey - 24 * math.cos(b)
            fl += line(ex, ey, fx, fy, stroke='#9ac06a', sw=1) + radial_flower(fx, fy, 8, 5, '#ffffff', 'ancho', center='#d8e0b0', cr=1.6, sw=0.5)
    fr = ''.join(path(smooth(tf([(0, 60), (-7, 34), (-6, -10), (-3, -46), (0, -62), (3, -46), (6, -10), (7, 34)], cx, 160, a)), fill=c, stroke=INK, sw=1) + line(*at((0, 50), cx, 160, a), *at((0, -44), cx, 160, a), stroke=dark(c, 0.3), sw=0.8) for (cx, a, c) in ((100, -0.12, '#5a4a34'), (150, 0, '#6a5a3a'), (200, 0.12, '#5a4a34'))) + T(256, 'largos como AGUJAS, lisos')
    return pack(
        hoja=(lace_leaf(150, 262, 0, 1.4) + T(76, 'huele a ANÍS', 11, 232, True), 'Hoja', 'De encaje', 'Hojas muy finas y blandas, verde claro, recortadas como un encaje. Huelen a anís suave.'),
        flor=(fl, 'Flor', 'Sombrilla pobre', 'Sombrillas pequeñas con solo 2 a 6 radios, de florecitas blancas.'),
        tallo=stem('estriado', '#9ac06a', 'alternas', 'rayas; SIN manchas', True, 'Tallo', 'Fino, con rayas', 'Tallo fino, hueco y con rayas, sin manchas granates, de 30 a 60 cm.', ribs=10),
        raiz=(root_panel('pivotante', '#e4d8b8', W=7, base=lace_leaf(150, 104, 0, 0.45), labels=((150, 165, 206, 256, 'no se trasplanta'),)), 'Raíz', 'Fina', 'Raíz fina: siémbralo donde vaya a crecer, porque no aguanta el trasplante.'),
        fruto=(fr, 'Fruto', 'Agujas', 'Frutos largos y finos como agujas, lisos y casi negros. Los de la cicuta son bolitas con costillas.'),
        evitar=(ev(chervil(150, 285, 1.0), 'verde CLARO; huele a anís', 'Perifollo', 'solo sembrado', cicuta_specimen(), 'MANCHAS granates en el tallo', 'Cicuta', 'Conium: MORTAL', 'Qué evitar: cicuta, MORTAL'),
                ['NUNCA lo recojas silvestre. Siembra semilla comprada en maceta o en línea marcada.', 'Arranca cualquier «perejil» que salga fuera de la línea. Debilidad o mala respiración: 112.']))


# ------------------------------------------------------------ SHISO
def shi_leaf(x, y, a=0, s=1, color='#5fa04a'):
    return leaf(x, y, a, s, 86, 36, 'aovada-ancha', 'aserrado', teeth=10, tooth=7, color=color, pairs=6, petiole=22, sw=0.9)


def shi_plant(x, y, s=1, color='#7a3a5a', flowers=True):
    out = line(x, y, x, y - 185 * s, stroke=dark(color, 0.1), sw=4 * s)
    for k, h in enumerate((24, 66, 106, 140)):
        for sd in (-1, 1):
            b = at((0, -16), x, y - h * s, sd * 1.15, s)
            out += shi_leaf(b[0], b[1], sd * 1.15, (0.76 - k * 0.1) * s, color)
    if flowers:
        for (dx, h) in ((-18, 176), (0, 196), (18, 176)):
            out += line(x, y - 150 * s, x + dx * s, y - h * s, stroke=color, sw=1.4 * s) + ''.join(circle(x + (dx + (-1) ** k * 3) * s, y - (h - 14 + k * 5) * s, 2.8 * s, fill='#f4e0ec', stroke=INK, sw=0.4) for k in range(6))
    return out


def coleus(x, y, s=1):
    out = line(x, y, x, y - 180 * s, stroke='#8a9a5a', sw=4 * s)
    for k, h in enumerate((24, 64, 102, 136, 164)):
        for sd in (-1, 1):
            b = at((0, -14), x, y - h * s, sd * 1.15, s)
            q = (0.8 - k * 0.1) * s
            out += leaf(b[0], b[1], sd * 1.15, q, 82, 29, 'aovada-ancha', 'festoneado', teeth=9, tooth=4, color='#d8d84a', pairs=0, vein='media', petiole=18, sw=0.9)
            c = at((0, -9 * 1), b[0], b[1], sd * 1.15, q)
            out += leaf(c[0], c[1], sd * 1.15, q * 0.7, 82, 27, 'aovada-ancha', color='#b8284a', vein='media', pairs=0, petiole=0, sw=0.5)
    return out


def shiso():
    fl = line(150, 290, 150, 70, stroke='#8a5a7a', sw=4)
    for k in range(8):
        for sd in (-1, 1):
            fl += tubular_flower(150 + sd * 8, 262 - k * 25, 0.9, '#f8e8f2', sd * 1.25, 16, 4, 7, 5)
    cow = path(smooth([(92, 250), (86, 206), (92, 160), (120, 146), (176, 148), (196, 128), (226, 120), (246, 140), (240, 162), (214, 172), (206, 200), (208, 250), (194, 250), (190, 212), (126, 214), (118, 250)], k=0.35), fill='#f4ece0', stroke=INK, sw=1.4) + ellipse(140, 176, 20, 14, 0.3, fill='#8a5a3a', stroke='none') + circle(226, 138, 2.6, fill='#1e1a1e', stroke='none') + path('M206 126 q-4 -14 6 -20 M222 118 q2 -14 12 -14', stroke='#a89878', sw=3.4) + line(92, 162, 76, 214, stroke=INK, sw=1.6)
    cow += line(70, 264, 252, 96, stroke=DANG, sw=6) + T(284, 'tóxica para el GANADO y los caballos', 10.5, 150, True, DANG)
    return pack(
        hoja=(shi_leaf(88, 244, -0.06, 1.55) + shi_leaf(214, 244, 0.06, 1.55, '#7a3a5a') + T(294, 'verde o MORADA, con dientes grandes', 10.5), 'Hoja', 'Dientes grandes', 'Hojas anchas, arrugadas, con dientes grandes; verdes o moradas. Huelen a menta, comino y anís.'),
        flor=(fl, 'Flor', 'Espiga fina', 'Espigas finas de florecitas blancas o rosadas, en septiembre y octubre.'),
        tallo=stem('cuadrado', '#8a5a7a', 'opuestas', 'CUADRADO, con pelo', False, 'Tallo', 'Cuadrado', 'Tallo cuadrado y peludo, de 40 a 100 cm.', hairs=True),
        raiz=(root_panel('fibrosa', '#d0b890', base=shoot_base(150, 110, '#8a5a7a', 50), L=105), 'Raíz', 'Fibrosa', 'Raíces finas y superficiales: necesita riego seguido.'),
        fruto=(cow, 'Aviso', 'Lejos de los animales', 'No la des ni tires los restos donde coman vacas, ovejas, cabras o caballos: les daña los pulmones.'),
        evitar=(ev(shi_plant(150, 285, 1.0), 'un color; huele MUCHO', 'Shiso', 'Perilla frutescens', coleus(150, 285, 1.0), 'dibujos de colores; no huele', 'Coleo', 'ornamental: no se come', 'Shiso y coleo', False),
                ['El coleo de jardín se le parece y no se come. Compra shiso con etiqueta y comprueba el olor.', 'Hay personas alérgicas: la primera vez, prueba media hoja.']))


# ------------------------------------------------------------ AGASTACHE
def aga_leaf(x, y, a=0, s=1, color='#6aa04a'):
    return leaf(x, y, a, s, 82, 27, 'ovada', 'aserrado', teeth=10, tooth=3.4, color=color, pairs=5, petiole=14, sw=0.9)


def aga_spike(x, y, s=1, L=80):
    out = ''
    n = int(L / 7)
    for k in range(n):
        w = 15 if k < n - 2 else 9
        for j in range(5):
            out += ellipse(x + (j - 2) * w * 0.42 * s, y - (k * 7 + (j % 2) * 2.6) * s, 4 * s, 5 * s, 0, fill=('#a890d8', '#8a70c0')[(j + k) % 2], stroke=INK, sw=0.4)
    return out


def aga_plant(x, y, s=1):
    out = ''
    for (dx, h) in ((-42, 130), (0, 165), (42, 135)):
        out += curve([(x, y), (x + dx * 0.6 * s, y - h * 0.5 * s), (x + dx * s, y - h * s)], '#7a8a5a', 2.6 * s)
        for k in range(3):
            t = 0.3 + k * 0.22
            for sd in (-1, 1):
                out += aga_leaf(x + dx * t ** 0.9 * s, y - h * t * s, sd * 1.0, (0.52 - k * 0.07) * s)
        out += aga_spike(x + dx * s, y - h * s, 0.75 * s, 62)
    return out


def hyssop(x, y, s=1):
    out = ''
    for (dx, h) in ((-44, 160), (-14, 190), (18, 185), (46, 155)):
        out += curve([(x, y), (x + dx * 0.6 * s, y - h * 0.5 * s), (x + dx * s, y - h * s)], '#7a7a5a', 2.2 * s)
        for k in range(6):
            t = 0.2 + k * 0.1
            for sd in (-1, 1):
                out += leaf(x + dx * t * s, y - h * t * s, sd * 0.95, 0.5 * s, 50, 5, 'lineal', color='#4f7a4a', vein='media', pairs=0, petiole=0, sw=0.6)
        for k in range(6):
            out += labiate_flower(x + (dx * (0.78 + k * 0.04) + 5) * s, y - h * (0.76 + k * 0.045) * s, 0.36 * s, '#5a6ad0', 0.4)
    return out


def agastache():
    cup = path('M96 130 L104 252 Q106 264 118 264 L182 264 Q194 264 196 252 L204 130Z', fill='#e8f0e0', stroke=INK, sw=1.3) + path('M99 160 L105 252 Q107 262 118 262 L182 262 Q193 262 195 252 L201 160Z', fill='#e4d890', stroke='none') + aga_leaf(140, 230, 0.5, 0.6) + aga_leaf(166, 244, -0.5, 0.55) + path('M168 90 L150 190', stroke='#d8685a', sw=5) + T(78, '1–2 tazas, NO a diario', 11, 150, True, WARN) + T(288, 'su aroma es sobre todo estragol', 10)
    return pack(
        hoja=(aga_leaf(95, 246, -0.06, 1.75) + aga_leaf(212, 246, 0.06, 1.55, '#c8d8c0') + T(290, 'huele a ANÍS; envés blanquecino', 10.5), 'Hoja', 'Huele a anís', 'Hojas ovaladas, dentadas, blanquecinas por debajo. Huelen a anís y regaliz.'),
        flor=(line(150, 290, 150, 240, stroke='#7a8a5a', sw=4) + aga_spike(150, 240, 2.1, 84) + T(290, 'lila; junio–septiembre', 10.5, 226), 'Flor', 'Espiga densa lila', 'Espigas densas de flores lila azuladas, muy visitadas por abejas.'),
        tallo=stem('cuadrado', '#7a8a5a', 'opuestas', 'CUADRADO', False, 'Tallo', 'Cuadrado', 'Tallo cuadrado, de 60 a 100 cm.'),
        raiz=(root_panel('fibrosa', '#c8a878', base=shoot_base(150, 110, '#7a8a5a', 50), L=110), 'Raíz', 'Fibrosa', 'Mata que se puede dividir cada tres años. Muere si se encharca en invierno.'),
        fruto=(cup, 'Cómo se usa', 'De vez en cuando', 'Como condimento o infusión de vez en cuando. No a diario, ni como remedio en el embarazo o en niños pequeños.'),
        evitar=(ev(aga_plant(150, 285, 1.0), 'hoja ANCHA; olor a anís', 'Agastache', 'Agastache foeniculum', hyssop(150, 285, 1.0), 'hoja ESTRECHA; amargo', 'Hisopo', 'Hyssopus: no con epilepsia', 'Agastache e hisopo', False),
                ['El hisopo de verdad tiene hojas estrechas y flores azules a un lado. Su esencia puede dar convulsiones.', 'Si no huele a anís, no es agastache.']))


SPECS = {'cerfull': cerfull, 'shiso': shiso, 'agastache': agastache}
