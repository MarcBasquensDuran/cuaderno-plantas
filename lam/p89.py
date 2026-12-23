from h6 import *
from p60 import mand_leaf, lemon_flower
from p34 import winged_leaf, orange_flower
from p24 import bilberry_twig
from p77 import belladonna_plant


def orange(x, y, r=40, color='#f0921e', rough=False):
    out = circle(x, y, r, fill=color, stroke=INK, sw=1)
    rnd = random.Random(int(x + r))
    for _ in range(26 if not rough else 60):
        a, q = rnd.uniform(0, 6.28), r * 0.9 * math.sqrt(rnd.random())
        out += circle(x + q * math.cos(a), y + q * math.sin(a), 0.9 if not rough else 1.7, fill=dark(color, 0.18), stroke='none')
    return out + path(poly([(x + r * 0.12 * math.cos(k * 1.2566), y - r * 0.93 + r * 0.06 * math.sin(k * 1.2566)) for k in range(5)]), fill='#5a7a3a', stroke=INK, sw=0.6)


def orange_cut(x, y, r=40):
    out = circle(x, y, r, fill='#f0921e', stroke=INK, sw=1) + circle(x, y, r * 0.93, fill='#fdf0d0', stroke='none')
    for k in range(10):
        a = 2 * math.pi * k / 10
        out += path(smooth([(x + r * 0.1 * math.cos(a), y + r * 0.1 * math.sin(a)), (x + r * 0.84 * math.cos(a - 0.26), y + r * 0.84 * math.sin(a - 0.26)), (x + r * 0.86 * math.cos(a + 0.26), y + r * 0.86 * math.sin(a + 0.26))], k=0.25), fill='#f8a83a', stroke='#f0c070', sw=0.6)
    return out


def big_mand(x, y, s, wing):
    if wing:
        return winged_leaf(x, y, 0, s)
    return mand_leaf(x, y, 0, s)


def orange_tree(x, y, s=1):
    out = path(f'M{f(x - 8 * s)} {f(y)} L{f(x - 6 * s)} {f(y - 80 * s)} L{f(x + 6 * s)} {f(y - 80 * s)} L{f(x + 8 * s)} {f(y)}Z', fill='#8a6b48', stroke=INK, sw=1)
    for (dx, dy, r) in ((-42, -120, 46), (42, -120, 46), (0, -160, 54), (0, -108, 44)):
        out += circle(x + dx * s, y + dy * s, r * s, fill='#3f7a32', stroke='#2a5a22', sw=1)
    for (dx, dy) in ((-52, -118), (-20, -140), (18, -116), (50, -132), (-6, -186), (30, -168), (-34, -164), (0, -92)):
        out += orange(x + dx * s, y + dy * s, 10 * s)
    return out


def taronger_dolc():
    return pack(
        hoja=(mand_leaf(150, 262, 0, 1.9) + callout(158, 246, 222, 214, 'ala pequeña', 'start') + T(290, 'brillante; huele a naranja', 10.5, 150), 'Hoja', 'Siempre verde', 'Hojas brillantes, siempre verdes, con el rabillo apenas alado. Al estrujarlas huelen a naranja.'),
        flor=(orange_flower(110, 150, 48) + orange_flower(222, 130, 26) + ellipse(214, 220, 12, 18, 0.2, fill='#fdfaf0', stroke=INK, sw=0.9) + T(262, 'AZAHAR; abril y mayo') + T(178, '', 10), 'Flor', 'Blanca y perfumada', 'Flores blancas muy perfumadas, el azahar, en abril y mayo.'),
        tallo=(stem_panel('redondo', color='#6a6a3a', woody=True, nodes='alternas', label_sec='Corte: leñoso', labels=((112, 226, 172, 262, 'corta los brotes de ABAJO'),)) + path('M88 214 q-8 -6 -2 -16 M122 214 q8 -6 2 -16', stroke=INK, sw=1.4) + text(60, 196, 'injerto', 10, 'middle'), 'Tronco', 'Injertado', 'Árbol injertado de 3 a 6 metros. Los brotes que salen por debajo del injerto son de otra planta: córtalos.'),
        raiz=(root_panel('lenosa', base=shoot_base(150, 110, woody=True, h=60), labels=((150, 165, 206, 258, 'raíz del patrón'),)), 'Raíz', 'La del patrón', 'La raíz es la del patrón, resistente a enfermedades del suelo. No soporta el agua encharcada.'),
        fruto=(orange(95, 165, 50) + orange_cut(215, 165, 46) + T(240, 'piel fina', 10.5, 95) + T(240, 'pulpa DULCE', 10.5, 215), 'Fruto', 'Naranja; noviembre–junio', 'Naranja redonda de piel poco rugosa y pulpa dulce. Según la variedad, de noviembre a junio.'),
        evitar=(ev(mand_leaf(110, 250, -0.1, 1.25) + orange(200, 200, 40), 'ala PEQUEÑA; dulce', 'Naranjo dulce', 'Citrus sinensis', winged_leaf(110, 250, -0.1, 1.15) + orange(200, 200, 40, '#e8761a', True), 'ala ANCHA; amarga', 'Naranjo amargo', 'de las calles y patrón', 'Naranjo dulce y amargo', False, True),
                ['El naranjo amargo de las calles tiene el rabillo con un ala ancha y el fruto rugoso y amargo. No es tóxico: sirve para mermelada.', 'Las naranjas compradas suelen llevar ceras y fungicidas en la piel: no la uses si no pone «sin tratamiento».']))


# ------------------------------------------------------------ XIRIMOIER
def cheri(x, y, s=1, cut=False):
    pts = [(0, -40), (24, -46), (42, -30), (44, 0), (28, 32), (0, 52), (-28, 32), (-44, 0), (-42, -30), (-24, -46)]
    out = path(smooth(tf(pts, x, y, 0, s)), fill='#a8c078', stroke=INK, sw=1.1)
    if cut:
        out += path(smooth(tf([(px * 0.88, py * 0.88) for px, py in pts], x, y, 0, s)), fill='#fdfaee', stroke='#c8d0a8', sw=1)
        for (dx, dy, a) in ((-20, -18, 0.6), (20, -18, -0.6), (-22, 6, 0.3), (22, 6, -0.3), (-10, 26, 0.2), (11, 26, -0.2), (0, 4, 0)):
            out += ellipse(x + dx * s, y + dy * s, 4.4 * s, 8 * s, a, fill='#2a1e1a', stroke=INK, sw=0.6)
    else:
        for r in range(5):
            for k in range(5):
                cx, cy = (k - 2) * 17 + (r % 2) * 8 - 4, -30 + r * 16
                if (cx / 40) ** 2 + (cy / 46) ** 2 < 0.78 and cy < 36 - abs(cx) * 0.6:
                    out += path(smooth(tf([(cx - 7, cy + 2), (cx, cy + 9), (cx + 7, cy + 2)], x, y, 0, s), False), stroke='#6a8a48', sw=1.6 * s)
    return out + line(x, y - 40 * s, x, y - 62 * s, stroke='#7a5a3a', sw=4 * s)


def soursop(x, y, s=1):
    pts = [(0, -48), (26, -46), (40, -20), (38, 20), (18, 52), (-8, 58), (-32, 36), (-40, 0), (-28, -40)]
    out = path(smooth(tf(pts, x, y, 0, s)), fill='#5f8f45', stroke=INK, sw=1.1)
    rnd = random.Random(3)
    for r in range(7):
        for k in range(5):
            cx, cy = (k - 2) * 15 + (r % 2) * 7 - 3, -36 + r * 14
            if (cx / 38) ** 2 + (cy / 56) ** 2 < 0.85:
                out += path(smooth(tf([(cx - 3, cy), (cx + 1, cy + 3), (cx + 4, cy + 9)], x, y, 0, s), False), stroke='#2f5a24', sw=2 * s)
    return out + line(x, y - 46 * s, x, y - 68 * s, stroke='#7a5a3a', sw=4 * s)


def xirimoier():
    fl = line(110, 60, 110, 100, stroke='#7a6a4a', sw=4)
    for a in (math.pi - 0.42, math.pi + 0.42, math.pi):
        fl += path(smooth(tf(petal_shape(120, 20, 'oval'), 110, 98, a)), fill='#a8b878' if a != math.pi else '#c0cc90', stroke=INK, sw=1)
    fl += T(250, '3 pétalos carnosos', 10.5, 110)
    fl += circle(222, 120, 24, fill='#f0ead0', stroke=INK, sw=1) + T(166, '1.º: HEMBRA', 10.5, 222, True) + circle(222, 210, 24, fill='#e8d880', stroke=INK, sw=1) + ''.join(circle(222 + 14 * math.cos(k * 0.8), 210 + 14 * math.sin(k * 0.8), 3, fill='#c8a840', stroke='none') for k in range(8)) + T(256, '2.º: macho', 10.5, 222)
    return pack(
        hoja=(leaf(95, 256, -0.05, 1.25, 145, 48, 'ovada', color='#4f8a3f', pairs=8, petiole=14) + leaf(215, 246, 0.05, 1.0, 145, 48, 'ovada', color='#4f8a3f', underside='#b8c8a0', pairs=8, petiole=14) + T(290, 'por encima', 10.5, 95) + T(290, 'por debajo: TERCIOPELO', 10.5, 215), 'Hoja', 'Grande y blanda', 'Hojas grandes, ovaladas y blandas, aterciopeladas por debajo. Caen en primavera, justo antes de brotar.'),
        flor=(fl, 'Flor', 'Primero hembra, luego macho', 'Flores colgantes de 3 pétalos carnosos verdosos. Cada una es primero hembra y después macho: por eso se poliniza a mano.'),
        tallo=stem('redondo', '#8a7a5a', 'alternas', 'ramas caídas', False, 'Tronco', 'Árbol de 4–7 m', 'Árbol pequeño, de ramas largas y caídas. Se abre la copa con la poda para que entre luz.', woody=True, sec='Corte: leñoso'),
        raiz=(root_panel('lenosa', base=shoot_base(150, 110, woody=True, h=60), labels=((150, 165, 206, 258, 'poco profunda'),)), 'Raíz', 'Superficial', 'Raíces poco profundas, que se pudren si el suelo se encharca. Agradecen una capa de hojas encima.'),
        fruto=(cheri(88, 160, 1.25) + cheri(218, 164, 1.15, True) + T(250, 'marcas como DEDOS', 10.5, 88) + T(250, 'SEMILLAS tóxicas', 10.5, 218, True, DANG), 'Fruto', 'Pulpa sí, semillas NO', 'Fruto verde en forma de corazón, con marcas como huellas de dedos. Se come la pulpa blanca; las semillas negras y la piel, no.'),
        evitar=(ev(cheri(150, 180, 1.6), 'marcas LISAS', 'Chirimoya', 'Annona cherimola', soursop(150, 180, 1.55), 'pinchos BLANDOS', 'Guanábana', 'Annona muricata', 'Chirimoya y guanábana', False, True),
                ['Las SEMILLAS de las dos son TÓXICAS si se muelen o mastican, y su polvo daña los ojos. No las tritures en batidos.', 'NO tomes infusiones de hojas de chirimoyo ni de guanábana: llevan annonacina, que daña los nervios. No curan el cáncer.']))


# ------------------------------------------------------------ NABIU AMERICÀ
def blueb(x, y, r=14, color='#5a6aa8'):
    out = circle(x, y, r, fill=color, stroke=INK, sw=0.9) + ellipse(x - r * 0.35, y + r * 0.3, r * 0.3, r * 0.2, 0.5, fill='#a8b4d8', stroke='none')
    pts = []
    for k in range(10):
        a = 2 * math.pi * k / 10
        q = r * (0.46 if k % 2 == 0 else 0.24)
        pts.append((x + q * math.cos(a), y - r * 0.42 + q * 0.75 * math.sin(a)))
    return out + path(poly(pts), fill='#3a4478', stroke=INK, sw=0.6)


def blue_branch(x, y, s=1):
    out = curve([(x, y), (x - 6 * s, y - 100 * s), (x + 10 * s, y - 205 * s)], '#8a6a4a', 3.4 * s)
    for (h, a) in ((60, -1.0), (90, 1.0), (125, -0.9), (155, 0.95), (190, -0.6), (204, 0.3)):
        out += leaf(x + (h - 100) * 0.05 * s, y - h * s, a, 0.75 * s, 72, 20, 'eliptica', color='#5f8f55', pairs=5, petiole=3, sw=0.8)
    for (cx, cy) in ((x + 28 * s, y - 72 * s), (x - 30 * s, y - 108 * s)):
        for (dx, dy, c) in ((-11, 0, '#5a6aa8'), (9, -3, '#5a6aa8'), (-2, 14, '#5a6aa8'), (16, 13, '#c88aa8'), (4, -14, '#5a6aa8')):
            out += blueb(cx + dx * s, cy + dy * s, 9 * s, c)
    return out


def nabiu_america():
    fl = curve([(60, 90), (150, 70), (240, 96)], '#8a6a4a', 4)
    for k in range(6):
        x = 78 + k * 29
        y = 118 + 8 * math.sin(k * 1.3)
        fl += line(x, 84, x, y, stroke='#8ab060', sw=1.6)
        fl += path(smooth([(x - 7, y), (x - 15, y + 22), (x - 11, y + 46), (x - 8, y + 50), (x + 8, y + 50), (x + 11, y + 46), (x + 15, y + 22), (x + 7, y)]), fill='#fbeef0', stroke=INK, sw=0.9) + path(poly([(x - 7, y), (x - 3, y + 9), (x, y + 2), (x + 3, y + 9), (x + 7, y)]), fill='#8ab060', stroke=INK, sw=0.6)
    fr = blueb(90, 165, 44) + circle(215, 165, 40, fill='#5a6aa8', stroke=INK, sw=1) + circle(215, 165, 35, fill='#eef2d8', stroke='none') + ''.join(ellipse(215 + 15 * math.cos(k * 0.9), 165 + 15 * math.sin(k * 0.9), 2.4, 4, k * 0.9, fill='#a8783a', stroke='none') for k in range(7))
    return pack(
        hoja=(leaf(95, 262, -0.05, 1.6, 100, 28, 'eliptica', color='#5f8f55', pairs=6, petiole=5) + leaf(215, 254, 0.05, 1.4, 100, 28, 'eliptica', color='#c8402a', pairs=6, petiole=5) + T(286, 'verano', 10.5, 95) + T(286, 'otoño: ROJA', 10.5, 215), 'Hoja', 'Se pone roja en otoño', 'Hojas ovaladas y lisas que en otoño se ponen rojas y caen.'),
        flor=(fl + T(220, 'campanitas blancas o rosadas') + T(238, 'abril–mayo', 10), 'Flor', 'Campanitas en racimo', 'Racimos de campanitas blancas o rosadas que cuelgan, en abril y mayo. Las polinizan los abejorros.'),
        tallo=stem('redondo', '#8a6a4a', 'alternas', 'arbusto de 1–2 m', False, 'Tallo', 'Arbusto con muchas ramas', 'Arbusto de 1 a 2 metros con muchas ramas desde el suelo. Cada invierno se cortan las más viejas.', woody=True, sec='Corte: leñoso'),
        raiz=(root_panel('fibrosa', '#a8805a', base=shoot_base(150, 110, woody=True, h=55), L=85) + T(262, 'pide tierra MUY ÁCIDA', 11, 150, True), 'Raíz', 'Fina y superficial', 'Raíces finas y superficiales, sin pelillos: se secan enseguida y necesitan tierra muy ácida y acolchado.'),
        fruto=(fr + callout(90, 146, 56, 82, 'CORONITA', 'middle') + T(232, 'azul con polvillo', 10.5, 90) + T(232, 'BLANCO por dentro', 10.5, 215), 'Fruto', 'Con coronita', 'Bayas azules con polvillo y una coronita en la punta. Por dentro son blancas; las del arándano silvestre, moradas.'),
        evitar=(ev(blue_branch(150, 290, 0.88), 'CORONITA y polvillo azul', 'Arándano americano', 'Vaccinium corymbosum', belladonna_plant(150, 288, 1.0), 'BRILLANTE sobre una estrella', 'Belladona', 'Atropa: MORTAL', 'Qué evitar: belladona, MORTAL'),
                ['PELIGRO MORTAL: la belladona da bayas negras brillantes, sueltas, sobre una estrella verde de 5 puntas.', 'El arándano siempre tiene coronita y polvillo azul. No comas bayas silvestres sin identificar: 112 ante la duda.']))


SPECS = {'taronger-dolc': taronger_dolc, 'xirimoier': xirimoier, 'nabiu-america': nabiu_america}
