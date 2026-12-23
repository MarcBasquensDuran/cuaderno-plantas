from h6 import *
from p23 import silver_leaf, absinth_panicle


# ------------------------------------------------------------ VERÒNICA
def ver_fl(x, y, r=40, color='#b0b4e8'):
    out = ''
    for a, w, L in ((0, 0.62, 1.0), (1.6, 0.52, 0.95), (-1.6, 0.52, 0.95), (math.pi, 0.34, 0.8)):
        out += path(smooth(tf(petal_shape(r * L, r * w, 'ancho'), x, y, a)), fill=color, stroke=INK, sw=0.8)
        for u in (-0.3, 0, 0.3):
            p, q = at((0, -r * 0.2), x, y, a + u * 0.4), at((0, -r * L * 0.85), x, y, a + u)
            out += line(p[0], p[1], q[0], q[1], stroke='#6a5ab8', sw=max(0.5, r * 0.025))
    for a in (-0.8, 0.8):
        q = at((0, -r * 0.85), x, y, a)
        out += line(x, y, q[0], q[1], stroke='#e8e8f8', sw=max(1, r * 0.05)) + ellipse(q[0], q[1], r * 0.07, r * 0.12, a, fill='#7a5ab0', stroke=INK, sw=0.5)
    return out + circle(x, y, r * 0.12, fill='#f8f8e0', stroke=INK, sw=0.5)


def ver_lf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 62, 21, 'eliptica', 'aserrado', teeth=9, tooth=2.6, color='#7a9f6a', pairs=4, petiole=5, hairs=True, sw=0.9)


def ver_plant(x, y, s=1):
    out = curve([(x - 100 * s, y), (x - 30 * s, y - 4 * s), (x + 60 * s, y - 2 * s), (x + 100 * s, y - 16 * s)], '#8a9a6a', 3.4 * s)
    for (dx, h) in ((-60, 120), (0, 165), (56, 135)):
        out += line(x + dx * s, y, x + dx * s, y - h * s, stroke='#8a9a6a', sw=2.4 * s)
        for k in range(3):
            for sd in (-1, 1):
                out += ver_lf(x + dx * s, y - (8 + k * 20) * s, sd * 1.05, (0.62 - k * 0.1) * s)
        n = int((h - 70) / 9)
        for k in range(n):
            out += ver_fl(x + dx * s + (-1) ** k * 7 * s, y - (70 + k * 9) * s, 6.5 * s)
        for k in range(8):
            out += line(x + (dx - 80 + k * 22) * s, y, x + (dx - 80 + k * 22) * s, y + 7 * s, stroke='#c8b088', sw=0.8) if dx == 0 else ''
    return out


def germander(x, y, s=1):
    out = ''
    for (dx, h) in ((-34, 140), (6, 175), (42, 130)):
        out += curve([(x, y), (x + dx * 0.6 * s, y - h * 0.4 * s), (x + dx * s, y - h * s)], '#8a5a4a', 2.8 * s)
        for k in range(6):
            t = 0.25 + k * 0.13
            px, py = x + dx * t ** 0.8 * s, y - h * t * s
            for sd in (-1, 1):
                out += leaf(px, py, sd * 1.0, 0.62 * s, 44, 14, 'obovada', 'festoneado', teeth=4, tooth=5, color='#3f7a3a', pairs=3, petiole=4, sw=0.8, waxy=True)
        for k in range(3):
            out += tubular_flower(x + dx * s + (-1) ** k * 5 * s, y - (h - 4 - k * 12) * s, 0.7 * s, '#d8689a', (-1) ** k * 1.1, 14, 3, 6, 3)
    return out


def veronica():
    fr = heart_leaf(150, 200, 0, 1.0, 3.4, '#b8a870', petiole=30, vein=False) + line(150, 200, 150, 150, stroke='#7a6a3a', sw=1.4) + T(252, 'aplanado, en forma de CORAZÓN')
    return pack(
        hoja=(ver_lf(150, 252, 0.03, 2.7) + callout(196, 160, 242, 78, 'blanda y con PELO', 'middle') + T(292, 'de dos en dos'), 'Hoja', 'Ovalada, dentada', 'Hojas ovaladas, dentadas, blandas y peludas, de dos en dos.'),
        flor=(ver_fl(150, 170, 84) + T(276, '4 pétalos (uno menor), 2 estambres', 10.5), 'Flor', 'Lila con rayas', 'Flores lila pálido con rayas, de cuatro pétalos, uno más pequeño, y solo dos estambres.'),
        tallo=(ver_plant(150, 268, 1.1) + T(292, 'RASTRERO; enraíza al tocar tierra', 10.5), 'Tallo', 'Rastrero y peludo', 'Tallo rastrero y peludo, que echa raíces y levanta espigas de 10 a 25 cm.'),
        raiz=(root_panel('estolon', '#b8a078', W=7, base=shoot_base(150, 136, '#8a9a6a', 60), labels=((180, 142, 210, 250, 'raíces en cada nudo'),)), 'Raíz', 'En los nudos', 'Raicillas finas en cada nudo del tallo: así tapiza el suelo.'),
        fruto=(fr, 'Fruto', 'Corazón plano', 'Capsulitas aplanadas en forma de corazón, peludas.'),
        evitar=(ev(ver_plant(150, 284, 0.95), '4 pétalos planos, LILA', 'Verónica', 'Veronica officinalis', germander(150, 288, 1.05), 'flor ROSA con un solo labio', 'Camedrio', 'Teucrium: daña el hígado', 'Qué evitar: camedrio, tóxico'),
                ['El camedrio (Teucrium chamaedrys) daña el HÍGADO: hojas brillantes como de roble pequeño, tallo leñoso y flores rosas con un solo labio.', 'Si la flor no tiene cuatro pétalos planos, no es verónica.']))


# ------------------------------------------------------------ ARTEMISA
def art_leaf(x, y, a=0, s=1, color='#3f6a3a', L=120):
    out = line(*at((0, 20), x, y, a, s), *at((0, -L), x, y, a, s), stroke=dark(color, 0.2), sw=2.4 * s)
    for k, (h, l, w) in enumerate(((16, 48, 7), (44, 54, 8), (74, 44, 7))):
        for sd in (-1, 1):
            b = at((0, -h), x, y, a, s)
            out += leaf(b[0], b[1], a + sd * 0.85, s, l, w, 'lanceolada', color=color, vein='media', pairs=0, petiole=0, sw=0.8)
            c = at((0, -l * 0.45), b[0], b[1], a + sd * 0.85, s)
            out += leaf(c[0], c[1], a + sd * 1.45, s, l * 0.5, w * 0.7, 'lanceolada', color=color, vein='media', pairs=0, petiole=0, sw=0.7)
    t = at((0, -98), x, y, a, s)
    return out + leaf(t[0], t[1], a, s, 44, 9, 'lanceolada', color=color, vein='media', pairs=0, petiole=0, sw=0.8)


def art_plant(x, y, s=1, under='#e4e8e0', top='#3f6a3a', stemc='#8a4a4a', fl='#b8987a'):
    out = line(x, y, x, y - 205 * s, stroke=stemc, sw=3.6 * s)
    for k, h in enumerate((16, 44, 72, 100)):
        sd = (-1) ** k
        out += art_leaf(*at((0, -8), x, y - h * s, sd * 1.0, s), sd * 1.0, (0.62 - k * 0.06) * s, top)
        out += art_leaf(*at((0, -8), x, y - (h + 8) * s, -sd * 1.05, s), -sd * 1.05, (0.5 - k * 0.05) * s, under)
    for k in range(7):
        sd = (-1) ** k
        yy = y - (124 + k * 12) * s
        ex, ey = x + sd * (36 - k * 4) * s, yy - 16 * s
        out += line(x, yy, ex, ey, stroke=stemc, sw=1.2 * s)
        for j in range(5):
            t = 0.3 + j * 0.17
            out += ellipse(x + (ex - x) * t, yy + (ey - yy) * t - 3 * s, 2.8 * s, 3.8 * s, 0, fill=fl, stroke=INK, sw=0.4)
    return out


def artemisa():
    fl = curve([(110, 290), (118, 180), (112, 70)], '#8a4a4a', 3)
    for k in range(10):
        sd = (-1) ** k
        fl += line(116, 270 - k * 20, 116 + sd * 34, 258 - k * 20, stroke='#8a4a4a', sw=1.4)
        for j in range(4):
            fl += ellipse(116 + sd * (12 + j * 8), 264 - k * 20 - j * 3, 4.4, 6, 0, fill='#b8987a', stroke=INK, sw=0.5)
    fl += ellipse(224, 160, 26, 36, 0, fill='#d4d4c4', stroke=INK, sw=1) + ''.join(ellipse(210 + (k % 3) * 14, 126 + (k // 3) * 8, 5, 8, 0, fill='#c8885a', stroke=INK, sw=0.5) for k in range(6)) + T(220, 'botoncito', 10.5, 224) + T(236, 'SIN pétalos', 10.5, 224)
    return pack(
        hoja=(art_leaf(92, 232, -0.06, 1.35) + art_leaf(214, 232, 0.06, 1.35, '#e4e8e0') + T(284, 'por encima: VERDE', 10.5, 90) + T(284, 'por debajo: BLANCA', 10.5, 214), 'Hoja', 'Verde y blanca', 'Hojas recortadas, verde oscuro por encima y blancas y algodonosas por debajo. Es la clave para reconocerla.'),
        flor=(fl, 'Flor', 'Botoncitos pardos', 'Racimos de botoncitos pardos o rojizos sin pétalos. Su polen da mucha alergia, de julio a septiembre.'),
        tallo=stem('estriado', '#8a4a4a', 'alternas', 'ROJIZO, con rayas', False, 'Tallo', 'Alto y rojizo', 'Tallo de 60 a 180 cm, rojizo, con rayas.', ribs=10),
        raiz=(root_panel('rizoma', '#a88860', base=shoot_base(150, 135, '#8a4a4a', 70), labels=((150, 142, 206, 256, 'se extiende mucho'),)), 'Raíz', 'Rizoma invasivo', 'Rizoma ramificado que se extiende y rebrota: cuesta quitarla.'),
        fruto=(''.join(ellipse(80 + (k % 5) * 35, 140 + (k // 5) * 36, 5, 11, 0.2, fill='#8a7050', stroke=INK, sw=0.7) for k in range(10)) + T(222, 'diminutos, de 1–1,5 mm') + T(240, 'el viento los reparte', 10), 'Fruto', 'Semillas diminutas', 'Frutitos diminutos que reparte el viento y el agua.'),
        evitar=(ev(art_plant(150, 290, 1.0), 'envés BLANCO', 'Artemisa', 'no en el embarazo', art_plant(150, 290, 0.95, '#7aa860', '#5f9a4a', '#8a9a5a', '#c8d070'), 'VERDE por las dos caras', 'Ambrosía', 'Ambrosia: alergia fuerte', 'Artemisa y ambrosía', True, False, True),
                ['Las dos dan alergia al polen. La ambrosía es invasora y mucho peor: avisa al ayuntamiento si la encuentras.', 'La artemisa NO se toma en el embarazo: puede provocar un aborto. El ajenjo es gris por las dos caras.']))


# ------------------------------------------------------------ EUFRASIA
def eu_flower(x, y, s=1):
    out = path(smooth(tf([(-10, 0), (10, 0), (14, -26), (-14, -26)], x, y, 0, s)), fill='#8aa070', stroke=INK, sw=0.9)
    out += path(smooth(tf([(-18, -26), (-26, -48), (-14, -62), (0, -56), (14, -62), (26, -48), (18, -26)], x, y, 0, s)), fill='#f0eaf6', stroke=INK, sw=1)
    for (dx, a) in ((-24, -0.5), (0, 0), (24, 0.5)):
        out += path(smooth(tf([(0, 0), (-12, 14), (-11, 34), (-4, 30), (0, 38), (4, 30), (11, 34), (12, 14)], x + dx * s, y - 28 * s, -a, s)), fill='#fbf8fd', stroke=INK, sw=0.9)
        for u in (-4, 0, 4):
            p, q = at((u, 6), x + dx * s, y - 28 * s, -a, s), at((u * 1.6, 27), x + dx * s, y - 28 * s, -a, s)
            out += line(p[0], p[1], q[0], q[1], stroke='#8a5ab0', sw=1.1 * s)
    out += ellipse(x, y - 22 * s, 9 * s, 7 * s, 0, fill='#f4d020', stroke='#c89a10', sw=0.6)
    return out


def eu_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 48, 21, 'aovada-ancha', 'aserrado', teeth=5, tooth=7, color='#5f9a50', pairs=3, petiole=1, sw=0.9)


def eu_plant(x, y, s=1):
    out = line(x, y, x, y - 170 * s, stroke='#8a5a4a', sw=2.6 * s)
    for sd in (-1, 1):
        out += curve([(x, y - 50 * s), (x + sd * 26 * s, y - 84 * s), (x + sd * 36 * s, y - 136 * s)], '#8a5a4a', 1.8 * s)
        for (dx, h) in ((20, 80), (32, 110)):
            for u in (-1, 1):
                out += eu_leaf(x + sd * dx * s, y - h * s, u * 1.0, 0.4 * s)
        out += eu_flower(x + sd * 36 * s, y - 134 * s, 0.34 * s)
    for k in range(5):
        for sd in (-1, 1):
            out += eu_leaf(x, y - (24 + k * 28) * s, sd * 1.0, 0.5 * s)
    return out + eu_flower(x, y - 164 * s, 0.4 * s) + eu_flower(x - 14 * s, y - 130 * s, 0.32 * s) + eu_flower(x + 14 * s, y - 104 * s, 0.32 * s)


def eufrasia():
    rz = root_panel('fibrosa', '#c8a070', base=eu_plant(100, 112, 0.3) + ''.join(line(200 + d, 110, 200 + d * 3, 40, stroke='#7aa050', sw=2) for d in (-10, -4, 2, 8)), x=100, L=90)
    for k in range(7):
        rz += line(200 + (k - 3) * 6, 112, 176 + k * 14, 214, stroke='#d8c8a0', sw=1.4)
    rz += circle(160, 172, 7, fill='#e8a050', stroke=INK, sw=0.8) + callout(160, 172, 160, 256, 'se ENGANCHA a otras raíces', 'middle')
    drop = path('M96 96 q-26 40 0 58 q26 -18 0 -58Z', fill='#8ab8d8', stroke=INK, sw=1) + path('M60 206 Q96 168 134 206 Q96 238 60 206Z', fill='#fdfcf8', stroke=INK, sw=1.3) + circle(97, 206, 15, fill='#6a8a5a', stroke=INK, sw=1) + circle(97, 206, 7, fill='#1a1a1a', stroke='none')
    drop += T(258, 'infusión casera: NO', 10.5, 96, True, DANG) + path('M200 100 L232 100 L232 118 L240 128 L240 206 L192 206 L192 128 L200 118Z', fill='#e4f0f4', stroke=INK, sw=1.3) + text(216, 166, 'suero', 10, 'middle') + T(230, 'suero estéril: SÍ', 10.5, 218, True, OK) + T(290, 'dolor, pus o mala visión: al médico', 10.5)
    left = drop
    return pack(
        hoja=(line(150, 290, 150, 70, stroke='#8a5a4a', sw=3) + ''.join(eu_leaf(150, yy, sd * 1.05, 1.5) for yy in (240, 150) for sd in (-1, 1)) + T(66, 'dientes PUNTIAGUDOS', 10.5, 214), 'Hoja', 'Pequeña, muy dentada', 'Hojas pequeñas, ovaladas, sin rabillo y con dientes puntiagudos.'),
        flor=(eu_flower(150, 226, 2.2) + T(282, 'rayas LILAS y mancha AMARILLA', 10.5), 'Flor', 'Parece un ojo', 'Flores blancas con rayas lilas y una mancha amarilla en el centro. Como parece un ojo, se creyó que lo curaba.'),
        tallo=(eu_plant(150, 285, 1.2), 'Planta', 'De 5 a 25 cm', 'Plantita ramosa de 5 a 25 cm, de prados y pastos de montaña.'),
        raiz=(rz, 'Raíz', 'Medio parásita', 'Se engancha a las raíces de las hierbas vecinas y les quita agua y sales. Por eso no se puede cultivar en maceta.'),
        fruto=(ellipse(105, 160, 24, 40, 0, fill='#a89868', stroke=INK, sw=1) + line(105, 122, 105, 198, stroke='#6a5a34', sw=1) + ''.join(ellipse(190 + (k % 3) * 24, 140 + (k // 3) * 32, 5, 10, 0.3, fill='#d8c8a0', stroke=INK, sw=0.6) for k in range(6)) + T(232, 'cápsula con semillas estriadas'), 'Fruto', 'Cápsula pequeña', 'Capsulitas alargadas con semillas estriadas.'),
        evitar=(frame(drop, 'Nunca en los ojos', None),
                ['NUNCA en los ojos: una infusión casera no es estéril y puede infectarlos. La Agencia Europea del Medicamento no aceptó ese uso.', 'Para una motita, suero fisiológico en monodosis. Ojo rojo con dolor, pus o peor visión: médico el mismo día.']))


SPECS = {'veronica': veronica, 'artemisa': artemisa, 'eufrasia': eufrasia}
