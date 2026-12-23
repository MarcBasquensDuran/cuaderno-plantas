from h6 import *
from p03 import palm_leaf
from p05 import cicuta_specimen
from p76 import aconite_plant
from p103 import but_plant


def san_leaf(x, y, a=0, s=1, P=60):
    out = line(*at((0, 0), x, y, a, s), *at((0, P), x, y, a, s), stroke='#8a9a5a', sw=2 * s)
    for (k, L) in ((-2, 44), (2, 44), (-1, 56), (1, 56), (0, 62)):
        out += leaf(x, y, a + k * 0.72, s, L, 19, 'obovada', 'aserrado', teeth=8, tooth=3, color='#3f7a3a', vein='media', pairs=0, petiole=0, sw=0.8)
    return out


def san_ball(x, y, r=8, col='#f4ecec'):
    out = ''
    for k in range(12):
        an = k * 0.5236
        out += circle(x + r * 0.7 * math.cos(an), y + r * 0.7 * math.sin(an), r * 0.32, fill=col, stroke=INK, sw=0.4)
    return out + circle(x, y, r * 0.6, fill='#d8e0b0', stroke=INK, sw=0.4)


def san_plant(x, y, s=1):
    out = ''
    for a in (-1.15, -0.6, 0.6, 1.15):
        b = at((0, -62), x, y, a, s)
        out += san_leaf(b[0], b[1], a, 0.75 * s, 82)
    out += line(x, y, x, y - 140 * s, stroke='#8a9a5a', sw=2.4 * s)
    for a in (-0.85, 0, 0.85):
        m = at((0, -36), x, y - 138 * s, a, s)
        out += line(x, y - 138 * s, *m, stroke='#8a9a5a', sw=1.5 * s)
        for b in (-0.6, 0, 0.6):
            e = at((0, -18), m[0], m[1], a + b, s)
            out += line(*m, *e, stroke='#8a9a5a', sw=1 * s) + san_ball(*e, 5.5 * s)
    return out


def hook_ball(x, y, r=40, col='#9a8a5a', n=26):
    out = ''
    for k in range(n):
        a = 2 * math.pi * k / n
        e = (x + r * math.sin(a), y - r * math.cos(a))
        out += line(x, y, *e, stroke=dark(col, 0.2), sw=max(0.7, r * 0.035))
        out += path(smooth([e, (e[0] + r * 0.12 * math.sin(a + 0.6), e[1] - r * 0.12 * math.cos(a + 0.6)), (e[0] + r * 0.12 * math.sin(a + 1.6), e[1] - r * 0.12 * math.cos(a + 1.6))], False), stroke=dark(col, 0.2), sw=max(0.7, r * 0.03))
    return out + circle(x, y, r * 0.5, fill=col, stroke=INK, sw=0.9)


def sanicula():
    big = line(150, 290, 150, 210, stroke='#8a9a5a', sw=4)
    for a in (-0.8, 0, 0.8):
        e = at((0, -78), 150, 210, a, 1)
        big += line(150, 210, *e, stroke='#8a9a5a', sw=3) + san_ball(*e, 24)
    return pack(
        hoja=(san_leaf(150, 196, 0, 1.6, 40) + T(290, 'mano de 5 dedos, brillante', 10.5), 'Hoja', 'Como una mano', 'Hojas brillantes de tres a cinco dedos anchos y dentados, sobre un rabillo largo.'),
        flor=(big + T(84, 'pocos radios, BOLITAS', 10.5), 'Flor', 'En bolitas', 'Flores blancas o rosadas en bolitas, sobre solo tres a cinco radios.'),
        tallo=stem('redondo', '#8a9a5a', 'ninguna', 'casi SIN hojas', False, 'Tallo', 'Desnudo', 'Tallo de 20 a 50 cm casi sin hojas. El del acónito va lleno de hojas.', ribs=10),
        raiz=(root_panel('fibrosa', '#6a5038', L=120, base=san_leaf(150, 84, 0, 0.6, 40), labels=()) + T(284, 'corta, con raicillas oscuras', 10.5), 'Raíz', 'Corta y oscura', 'Raíz corta con raicillas. No se arranca: crece despacio.'),
        fruto=(hook_ball(100, 168, 40) + hook_ball(210, 160, 30) + T(246, 'GANCHOS que se pegan a la ropa'), 'Fruto', 'Con ganchos', 'Frutitos redondos con ganchos.'),
        evitar=(ev(san_plant(150, 288, 0.9), 'BOLITAS; tallo SIN hojas', 'Sanícula', 'solo con flor', aconite_plant(150, 288, 1.0), 'hojas en TODO el tallo; casco', 'Acónito', 'Aconitum: MORTAL', 'Qué evitar: acónito, MORTAL', left_warn=True),
                ['Sin flor, la hoja sola NO basta para reconocerla: déjala.', 'Hormigueo en la boca, vómitos o latidos raros: 112 YA. El acónito mata en horas.']))


def geu_leaf(x, y, a=0, s=1):
    out = line(*at((0, 40), x, y, a, s), *at((0, -70), x, y, a, s), stroke='#7a8a4a', sw=2 * s)
    for (h, L) in ((4, 14), (20, 22), (38, 12), (52, 30)):
        for sd in (-1, 1):
            p = at((0, -h), x, y, a, s)
            out += leaf(p[0], p[1], a + sd * 1.1, s, L, L * 0.36, 'ovada', 'aserrado', teeth=5, tooth=2, color='#5a8f48', vein='media', pairs=0, petiole=0, sw=0.7)
    t = at((0, -66), x, y, a, s)
    for (d, L) in ((-0.75, 40), (0.75, 40), (0, 50)):
        out += leaf(t[0], t[1], a + d, s, L, 18, 'obovada', 'aserrado', teeth=7, tooth=3, color='#5a8f48', vein='media', pairs=0, petiole=0, sw=0.8)
    return out


def geu_flower(x, y, r=20):
    out = ''
    for k in range(5):
        out += path(smooth(tf(petal_shape(r * 0.95, r * 0.2, 'oval'), x, y, 0.628 + k * 1.2566)), fill='#7a9a4a', stroke=INK, sw=0.6)
    return out + radial_flower(x, y, r * 0.95, 5, '#f4d840', 'oval', center='#c8c040', cr=r * 0.24, stamens=12, stamen_color='#b88a20', sw=0.7)


def geu_plant(x, y, s=1):
    out = ''
    for a in (-1.15, 1.15, -0.65, 0.65):
        b = at((0, -26), x, y, a, s)
        out += geu_leaf(b[0], b[1], a, 0.6 * s)
    for (dx, h, fr) in ((-34, 165, 0), (8, 200, 0), (44, 160, 1)):
        e = (x + dx * s, y - h * s)
        out += curve([(x, y), (x + dx * 0.35 * s, y - h * 0.6 * s), e], '#7a8a4a', 1.8 * s)
        out += hook_ball(e[0], e[1], 14 * s, n=18) if fr else geu_flower(e[0], e[1], 17 * s)
    return out


def herba_sant_benet():
    ear = line(150, 290, 150, 70, stroke='#7a8a4a', sw=5) + ''.join(leaf(150, 190, sd * 1.0, 1, 62, 26, 'ovada', 'aserrado', teeth=6, tooth=5, color='#5a8f48', pairs=4, petiole=0, sw=0.9) for sd in (-1, 1)) + geu_leaf(150, 122, 0.75, 0.62) + T(250, 'dos «OREJAS»', 10.5, 220) + T(264, 'en cada nudo', 10.5, 220)
    return pack(
        hoja=(geu_leaf(150, 214, 0, 1.4) + T(290, 'folíolo final GRANDE', 10.5), 'Hoja', 'Desigual', 'Hojas con folíolos pequeños y desiguales y uno final grande de tres lóbulos.'),
        flor=(geu_flower(150, 168, 72) + T(270, 'pétalos SEPARADOS, poco brillo', 10.5), 'Flor', 'Amarilla y pequeña', 'Flores amarillas de 5 pétalos separados, de 1 a 1,5 cm.'),
        tallo=(ear, 'Tallo', 'Con orejas', 'En la base de cada hoja hay dos orejas verdes, como hojitas. Los ranúnculos no las tienen.'),
        raiz=(root_panel('fibrosa', '#9a6a50', L=120, base=shoot_base(150, 110, '#7a8a4a', 44)) + ellipse(150, 126, 26, 15, 0, fill='#8a5040', stroke=INK, sw=1.1) + ellipse(150, 126, 14, 8, 0, fill='#d8a0a0', stroke=INK, sw=0.7) + T(284, 'al cortarla huele a CLAVO', 11, 150, True), 'Raíz', 'Huele a clavo', 'Raíz corta, rosada por dentro, con olor a clavo. Es la prueba definitiva.'),
        fruto=(line(150, 290, 150, 190, stroke='#7a8a4a', sw=4) + hook_ball(150, 158, 58, '#8a5a3a', 34) + T(84, 'bola de GANCHOS', 10.5), 'Fruto', 'Bola con ganchos', 'Bola de frutitos con gancho que se pegan a la ropa y al perro.'),
        evitar=(ev(geu_plant(150, 288, 1.0), 'orejas; raíz con olor a CLAVO', 'San Benito', 'Geum urbanum', but_plant(150, 288, 1.0), 'pétalos BARNIZADOS, sin olor', 'Ranúnculo', 'TÓXICO: quema la boca', 'Qué evitar: ranúnculo, tóxico'),
                ['Huele la raíz recién cortada: si no huele a clavo, tírala y lávate las manos.', 'Ampollas o ardor fuerte en la boca: enjuaga y llama al 91 562 04 20.']))


def rob_leaf(x, y, a=0, s=1, color='#5f8a48', P=26):
    out = line(*at((0, 0), x, y, a, s), *at((0, P), x, y, a, s), stroke='#a84a48', sw=1.6 * s)
    for k in (-2, -1, 0, 1, 2):
        ang = a + k * 0.85
        L = 54 - abs(k) * 7
        out += line(x, y, *at((0, -L), x, y, ang, s), stroke=dark(color, 0.1), sw=1.4 * s)
        for (t, sz) in ((0.34, 17), (0.58, 19), (0.8, 13)):
            p = at((0, -L * t), x, y, ang, s)
            for sd in (-1, 1):
                out += leaf(p[0], p[1], ang + sd * 0.75, s, sz, 4.4, 'oblonga', 'entero', color=color, vein='media', pairs=0, petiole=0, sw=0.5)
        p = at((0, -L * 0.85), x, y, ang, s)
        out += leaf(p[0], p[1], ang, s, 15, 4.6, 'oblonga', 'entero', color=color, vein='media', pairs=0, petiole=0, sw=0.5)
    return out


def beak(x, y, s=1, a=0):
    out = path(poly(tf([(-3, 0), (-1.2, -44), (1.2, -44), (3, 0)], x, y, a, s)), fill='#b86a5a', stroke=INK, sw=0.8)
    for d in (-6, 0, 6):
        p = at((d, 2), x, y, a, s)
        out += ellipse(p[0], p[1], 4 * s, 6 * s, a, fill='#8a5a44', stroke=INK, sw=0.6)
    return out


def rob_plant(x, y, s=1):
    out = ''
    for (dx, h, b) in ((-52, 128, 0), (-6, 176, 0), (48, 140, 1)):
        m = (x + dx * 0.5 * s, y - h * 0.5 * s)
        e = (x + dx * s, y - h * s)
        out += line(x, y, *m, stroke='#b84a48', sw=3 * s) + line(*m, *e, stroke='#b84a48', sw=2 * s) + circle(*m, 3.4 * s, fill='#b84a48', stroke=INK, sw=0.5)
        for k in range(10):
            t = k / 10
            px, py = x + (m[0] - x) * t, y + (m[1] - y) * t
            out += line(px, py, px + (4 if k % 2 else -4) * s, py - 1.5 * s, stroke='#c88a88', sw=0.6)
        for sd in (-1, 1):
            c = at((0, -22), m[0], m[1], sd * 1.0, s)
            out += rob_leaf(c[0], c[1], sd * 0.8, 0.52 * s, ('#5f8a48', '#a86a4a')[(sd + 1) // 2 if dx > 0 else 0], 26)
        out += beak(e[0], e[1], 0.7 * s) if b else radial_flower(e[0], e[1], 14 * s, 5, '#e880b0', 'ancho', center='#f0d0a0', cr=3 * s, sw=0.6)
    return out


def herba_sant_robert():
    st = line(150, 290, 150, 70, stroke='#b84a48', sw=13) + ellipse(150, 178, 15, 11, 0, fill='#b84a48', stroke=INK, sw=1)
    for k in range(24):
        yy = 84 + k * 8.6
        st += line(150 + 6, yy, 150 + 17, yy - 3, stroke='#8a3a38', sw=0.9) + line(150 - 6, yy + 4, 150 - 17, yy + 1, stroke='#8a3a38', sw=0.9)
    return pack(
        hoja=(rob_leaf(150, 206, 0, 1.75) + T(290, 'encaje; se vuelve ROJA', 10.5), 'Hoja', 'Muy recortada', 'Hojas muy recortadas, en forma de mano, que enrojecen y huelen mal al frotarlas.'),
        flor=(radial_flower(150, 160, 66, 5, '#e880b0', 'ancho', center='#f0d0a0', cr=12, veins=True, stamens=8) + T(262, 'ROSA con rayas, 1–2 cm', 10.5), 'Flor', 'Rosa', 'Flores rosas de 5 pétalos, con rayas claras. La cicuta las tiene blancas, en sombrilla.'),
        tallo=(st + callout(158, 126, 216, 104, 'PELOS', 'start') + callout(160, 178, 216, 192, 'nudo hinchado', 'start'), 'Tallo', 'Rojo y con pelos', 'Tallo rojo, frágil y CON PELOS. El de la cicuta es liso, con manchas.'),
        raiz=(root_panel('fibrosa', '#c0a880', L=90, base=rob_leaf(150, 84, -0.5, 0.5) + rob_leaf(150, 84, 0.5, 0.5)) + T(284, 'floja; sale entera de un tirón', 10.5), 'Raíz', 'Muy floja', 'Raíz pequeña y floja. Vive uno o dos años.'),
        fruto=(beak(110, 236, 2.7) + beak(200, 226, 2.2, 0.25) + T(280, 'PICO de cigüeña', 11, 150, True), 'Fruto', 'Un pico', 'Fruto como un pico de cigüeña, de unos 2 cm: el signo de los geranios silvestres.'),
        evitar=(ev(rob_plant(150, 285, 1.0), 'tallo con PELO; flor ROSA', 'San Roberto', 'Geranium robertianum', cicuta_specimen(), 'tallo LISO con MANCHAS', 'Cicuta', 'Conium: MORTAL', 'Qué evitar: cicuta, MORTAL'),
                ['Espera a la flor rosa. Una hoja recortada, sola, puede ser cicuta.', 'No cura el cáncer. No dejes nunca un tratamiento por una planta.']))


SPECS = {'sanicula': sanicula, 'herba-sant-benet': herba_sant_benet, 'herba-sant-robert': herba_sant_robert}
