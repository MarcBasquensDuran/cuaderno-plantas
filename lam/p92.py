from h6 import *
from p34 import winged_leaf


# ------------------------------------------------------------ GINKGO
def gk_leaf(x, y, a=0, s=1, color='#8ab84a', R=70, cut=True):
    pts = [(0, 0)]
    n = 22
    for k in range(n + 1):
        t = -1.12 + 2.24 * k / n
        r = R * (1 + 0.04 * math.sin(k * 2.1))
        if cut and abs(t) < 0.12:
            r = R * 0.55
        pts.append((r * math.sin(t), -r * math.cos(t)))
    out = line(x, y, *at((0, R * 0.75), x, y, a, s), stroke='#7a8a3a', sw=2.2 * s)
    out += path(poly(tf(pts, x, y, a, s)), fill=color, stroke=INK, sw=1, extra="stroke-linejoin='round'")
    for k in range(17):
        t = -1.02 + 2.04 * k / 16
        if cut and abs(t) < 0.1:
            continue
        e = at((R * 0.92 * math.sin(t), -R * 0.92 * math.cos(t)), x, y, a, s)
        out += line(x, y, e[0], e[1], stroke=dark(color, 0.28), sw=0.6 * s)
    return out


def gk_branch(x, y, s=1, color='#8ab84a', fruit=False):
    out = curve([(x - 70 * s, y), (x, y - 90 * s), (x + 60 * s, y - 200 * s)], '#8a7a64', 5 * s)
    for (t, sd) in ((0.2, -1), (0.42, 1), (0.64, -1), (0.86, 1)):
        px, py = x + (-62 + 116 * t) * s, y - (16 + 180 * t) * s
        out += line(px, py, px + sd * 8 * s, py - 6 * s, stroke='#8a7a64', sw=6 * s)
        for k in (-0.7, 0.1, 0.8):
            b = at((0, -34), px + sd * 8 * s, py - 6 * s, sd * 1.0 + k, s)
            out += gk_leaf(b[0], b[1], sd * 1.0 + k, 0.5 * s, color)
    if fruit:
        for (dx, dy) in ((-4, -58), (14, -48)):
            out += line(x + dx * s, y + dy * s - 26 * s, x + dx * s, y + dy * s, stroke='#8a8a4a', sw=1.6) + ellipse(x + dx * s, y + dy * s + 8 * s, 10 * s, 11 * s, 0, fill='#e8b85a', stroke=INK, sw=0.8)
    return out


def ginkgo():
    fr = line(100, 80, 100, 130, stroke='#8a8a4a', sw=3) + ellipse(100, 165, 34, 38, 0, fill='#e8b85a', stroke=INK, sw=1.1) + ellipse(88, 150, 7, 10, 0.4, fill='#f8dca0', stroke='none')
    fr += ellipse(215, 165, 20, 27, 0, fill='#f4eedc', stroke=INK, sw=1.1) + line(215, 138, 215, 192, stroke='#c8b890', sw=1.4)
    fr += T(228, 'huele a RANCIO', 10.5, 100) + T(228, 'semilla: TÓXICA', 10.5, 215, True, DANG) + T(262, 'pulpa: hace ampollas en la piel', 10.5)
    fl = curve([(70, 270), (110, 170), (150, 90)], '#8a7a64', 5)
    for (dx, dy) in ((-6, 0), (8, 4), (22, 0)):
        fl += catkin(118 + dx, 160 + dy, 1.2, 50, 6, '#d8d070')
    fl += line(220, 190, 220, 110, stroke='#8ab060', sw=2.4) + line(220, 110, 206, 96, stroke='#8ab060', sw=2) + line(220, 110, 234, 96, stroke='#8ab060', sw=2) + circle(205, 92, 7, fill='#b8c870', stroke=INK, sw=0.8) + circle(235, 92, 7, fill='#b8c870', stroke=INK, sw=0.8)
    fl += T(246, 'macho', 10.5, 150) + T(214, 'hembra', 10.5, 220)
    return pack(
        hoja=(gk_leaf(95, 210, -0.05, 1.25) + gk_leaf(218, 200, 0.08, 1.0, '#e8c83a') + T(284, 'verano', 10.5, 95) + T(284, 'otoño: AMARILLA', 10.5, 218), 'Hoja', 'En abanico', 'Hoja en forma de abanico, a menudo con un corte en el centro y nervios que se abren en dos. En otoño, amarillo vivo.'),
        flor=(fl, 'Flor', 'Árboles macho y hembra', 'Hay árboles macho, con amentos amarillentos, y hembra, con dos bolitas en la punta de un rabillo. Para casa, macho.'),
        tallo=(gk_branch(150, 285, 1.0) + T(74, 'manojos en', 10.5, 80) + T(88, 'ramillas CORTAS', 10.5, 80), 'Rama', 'Hojas en manojos', 'Las hojas salen en manojos de ramillas cortas y gruesas, a lo largo de ramas largas.'),
        raiz=(root_panel('lenosa', base=shoot_base(150, 110, woody=True, h=60), labels=((150, 165, 206, 258, 'honda y resistente'),)), 'Raíz', 'Profunda', 'Raíz profunda y muy resistente: algunos rebrotaron después de la bomba de Hiroshima.'),
        fruto=(fr, 'Semilla', 'Tóxica', 'Parecen ciruelas amarillas y huelen a mantequilla rancia. La pulpa hace ampollas y la semilla provoca convulsiones.'),
        evitar=(ev(gk_leaf(112, 180, -0.1, 0.95) + T(268, 'medicamento de farmacia', 12, 150, True, OK) + path('M190 130 L236 130 L236 210 L190 210Z', fill='#f4f8f4', stroke=INK, sw=1.4) + path('M206 162 L220 162 M213 155 L213 169', stroke=OK, sw=5), 'solo PURIFICADO', 'De farmacia', 'con consejo médico', gk_branch(150, 270, 0.85, '#8ab84a', True), 'hoja cruda y semillas: NO', 'Del parque', 'alergia y convulsiones', 'Qué evitar: ginkgo del parque'),
                ['No hagas infusión con hojas del parque ni comas las semillas: llevan sustancias que dan alergia y convulsiones.', 'NO con anticoagulantes, epilepsia ni embarazo, tampoco el de farmacia.']))


# ------------------------------------------------------------ HERBA GAT
def cat_leaf(x, y, a=0, s=1, color='#8aa884'):
    return leaf(x, y, a, s, 78, 32, 'aovada-ancha', 'festoneado', teeth=9, tooth=4, color=color, pairs=5, petiole=16, sw=0.9)


def cat_plant(x, y, s=1, fl='#f6f2fa', leafc='#8aa884'):
    out = line(x, y, x, y - 200 * s, stroke='#8a9a7a', sw=3.4 * s)
    for k, h in enumerate((22, 62, 100, 134)):
        for sd in (-1, 1):
            out += cat_leaf(x, y - h * s, sd * 1.1, (0.72 - k * 0.11) * s, leafc)
    for k in range(6):
        for j in range(5):
            out += ellipse(x + (j - 2) * 6.4 * s, y - (156 + k * 10 + (j % 2) * 3) * s, 4.4 * s, 5.4 * s, 0, fill=fl, stroke='#7a7a8a', sw=0.6) + circle(x + (j - 2) * 6.4 * s, y - (155 + k * 10 + (j % 2) * 3) * s, 1 * s, fill='#8a4a9a', stroke='none')
    return out


def lemon_balm(x, y, s=1):
    out = line(x, y, x, y - 195 * s, stroke='#6a9a4a', sw=3.2 * s)
    for k, h in enumerate((22, 62, 102, 140, 172)):
        for sd in (-1, 1):
            out += leaf(x, y - h * s, sd * 1.05, (0.82 - k * 0.1) * s, 76, 27, 'ovada', 'festoneado', teeth=9, tooth=4, color='#6fae4a', pairs=5, petiole=14, sw=0.9)
        if k > 1:
            out += whorl(x, y - h * s, 8 * s, '#fbf6e4', 7)
    return out


def herba_gat():
    fl = labiate_flower(135, 190, 2.7, '#f6f2fa', 0.1, spots='#8a4a9a', calyx='#8aa884') + T(262, 'blanca con puntitos MORADOS')
    fr = ''.join(ellipse(90 + k * 40, 160, 11, 15, 0, fill='#6a4a34', stroke=INK, sw=1) + ellipse(86 + k * 40, 153, 3, 4, 0, fill='#a88a70', stroke='none') for k in range(4)) + T(210, '4 semillitas por flor') + T(228, 'pardas y lisas', 10)
    return pack(
        hoja=(cat_leaf(100, 216, -0.05, 1.75) + cat_leaf(218, 212, 0.05, 1.35, '#c4cfc0') + T(284, 'por encima', 10.5, 100) + T(284, 'por debajo: GRIS', 10.5, 218), 'Hoja', 'En forma de corazón', 'Hojas en forma de corazón, dentadas, suaves y grises por debajo.'),
        flor=(fl, 'Flor', 'Junio–septiembre', 'Flores blancas con puntitos morados, en espigas densas en la punta.'),
        tallo=stem('cuadrado', '#8a9a7a', 'opuestas', 'CUADRADO y peludo', True, 'Tallo', 'Cuadrado, gris', 'Tallo cuadrado, cubierto de pelo suave y gris, de 40 a 100 cm.'),
        raiz=(root_panel('fibrosa', '#c8a878', base=shoot_base(150, 110, '#8a9a7a', 45), L=115), 'Raíz', 'Fibrosa', 'Raíz con muchas raicillas. La mata se puede dividir en primavera.'),
        fruto=(fr, 'Fruto', 'Semillitas pardas', 'Cada flor da cuatro semillitas pardas y lisas. Se siembran en primavera.'),
        evitar=(ev(cat_plant(150, 290, 1.0), 'GRIS; espiga blanca', 'Hierba gatera', 'Nepeta cataria', lemon_balm(150, 290, 1.0), 'VERDE; huele a LIMÓN', 'Melisa', 'Melissa officinalis', 'Hierba gatera y melisa', False, True),
                ['La melisa es verde y huele a limón. Las dos sirven para los nervios leves; ninguna es tóxica.', 'La hierba gatera, NO en el embarazo.']))


# ------------------------------------------------------------ ISPAGULA
def isp_plant(x, y, s=1):
    out = ''
    for a in (-1.15, -0.8, -0.45, 0.45, 0.8, 1.15, -0.15, 0.2):
        out += leaf(x, y, a, s, 120, 5.5, 'lineal', color='#a8b88a', vein='paralela', pairs=1, petiole=0, hairs=True, sw=0.7)
    for (a, L) in ((-0.35, 150), (0.0, 175), (0.32, 145)):
        t = at((0, -L), x, y, a, s)
        out += line(x, y, t[0], t[1], stroke='#9aa870', sw=1.8 * s) + isp_spike(t[0], t[1], 0.55 * s, a)
    return out


def isp_spike(x, y, s=1, a=0):
    out = ellipse(x, y, 17 * s, 30 * s, a, fill='#e4dcc0', stroke=INK, sw=0.9)
    for r in range(6):
        for k in range(4):
            q = at(((k - 1.5) * 8 + (r % 2) * 3, -22 + r * 9), x, y, a, s)
            out += path(smooth(tf([(-4, 3), (0, -5), (4, 3)], q[0], q[1], a, s), False), stroke='#a89868', sw=1 * s)
    for k in range(8):
        q = at((-16 + k * 4.6, 10 - (k % 3) * 9), x, y, a, s)
        out += line(q[0], q[1], q[0] + (k - 3.5) * 3 * s, q[1] - 7 * s, stroke='#c8c090', sw=0.7) + circle(q[0] + (k - 3.5) * 3 * s, q[1] - 7 * s, 1.6 * s, fill='#e8d878', stroke='none')
    return out


def plantain_l(x, y, s=1):
    out = ''
    for a in (-1.0, -0.6, 0.6, 1.0, -0.2, 0.22):
        out += leaf(x, y, a, s, 135, 13, 'lanceolada', color='#5f9a4a', vein='paralela', pairs=5, petiole=6, sw=0.8)
    for (a, L) in ((-0.3, 165), (0.05, 190), (0.36, 160)):
        t = at((0, -L), x, y, a, s)
        out += line(x, y, t[0], t[1], stroke='#7a9a5a', sw=2 * s) + ellipse(t[0], t[1], 7 * s, 15 * s, a, fill='#6a5038', stroke=INK, sw=0.8)
        for k in range(8):
            an = k * 0.785
            out += circle(t[0] + 12 * s * math.cos(an), t[1] + 4 * s * math.sin(an), 1.6 * s, fill='#f4ecc0', stroke='none')
    return out


def ispagula():
    boat = ''
    for k in range(3):
        cx = 75 + k * 42
        boat += path(smooth([(cx - 14, 130), (cx, 100), (cx + 14, 130), (cx, 160)]), fill='#d8b890', stroke=INK, sw=1) + ellipse(cx, 130, 4, 18, 0, fill='#8a6040', stroke='none')
    boat += T(186, 'como BARQUITAS', 10.5, 117)
    boat += path('M206 100 L214 230 L272 230 L280 100', fill='#e8f2f4', stroke=INK, sw=1.2)
    for k in range(9):
        boat += circle(224 + (k % 3) * 19, 218 - (k // 3) * 20, 10, fill='#f4eedc', stroke='#b8a888', sw=0.7) + ellipse(224 + (k % 3) * 19, 218 - (k // 3) * 20, 2, 4, 0, fill='#8a6040', stroke='none')
    boat += T(250, 'con agua: GEL', 10.5, 243) + T(280, 'SIEMPRE con mucha agua', 11, 150, True, DANG)
    vaso = path('M70 110 L82 262 L142 262 L154 110', fill='#dcecf2', stroke=INK, sw=1.4) + ellipse(112, 110, 42, 8, 0, fill='#ecf6f8', stroke=INK, sw=1) + T(284, '300 ml y otro vaso', 11, 112, True, OK)
    vaso += path('M190 200 L196 262 L236 262 L242 200', fill='#dcecf2', stroke=INK, sw=1.2) + T(284, 'poca: se ATASCA', 11, 220, True, DANG)
    return pack(
        hoja=(leaf(150, 280, 0.02, 1.35, 150, 8, 'lineal', color='#a8b88a', vein='paralela', pairs=1, petiole=0, hairs=True) + leaf(150, 280, -0.35, 1.2, 150, 8, 'lineal', color='#a8b88a', vein='paralela', pairs=1, petiole=0, hairs=True) + callout(162, 150, 232, 90, 'pelos SEDOSOS', 'middle'), 'Hoja', 'Cinta estrecha', 'Hojas estrechas como cintas, con pelos blancos sedosos, todas en roseta.'),
        flor=(line(150, 290, 150, 215, stroke='#9aa870', sw=3) + isp_spike(150, 150, 2.1) + T(66, 'espiga corta y blancuzca', 10.5, 200), 'Flor', 'Espiga ovalada', 'Espigas cortas y ovaladas, blancuzcas, con estambres amarillentos.'),
        tallo=(isp_plant(150, 285, 1.1), 'Planta', 'Roseta de 5–25 cm', 'Hierba pequeña en roseta. Los tallos de la flor no llevan hojas.'),
        raiz=(root_panel('pivotante', '#d8c8a0', W=6, base=isp_plant(150, 112, 0.42), labels=((150, 170, 206, 250, 'fina; anual'),)), 'Raíz', 'Fina', 'Raíz fina. La planta vive unos 4 meses.'),
        fruto=(boat, 'Semilla', 'Es lo que se usa', 'Semillas de 2 a 3 mm en forma de barquita. En el agua sueltan un gel que ablanda las heces.'),
        evitar=((evitar_plate(isp_plant(150, 285, 1.1) + text(150, 45, 'pelos SEDOSOS; espiga clara', 11.5, 'middle', fill=OK, weight='bold'), plantain_l(150, 285, 1.1) + text(150, 45, 'más ancha; espiga PARDA', 11.5, 'middle', fill=WARN, weight='bold'), 'Ispágula', 'Llantén menor', 'Ispágula y llantén', danger=False, left_sub='Plantago ovata', right_sub='Plantago lanceolata', neutral=True)),
                ['El llantén menor, de cualquier prado, se usa por la hoja para la tos; sus semillas dan mucho menos gel. No es tóxico.', 'El peligro es tomar la ispágula con POCA agua: puede atascar la garganta o el intestino. Un vaso grande y luego otro.']))


SPECS = {'ginkgo': ginkgo, 'herba-gat': herba_gat, 'ispagula': ispagula}
