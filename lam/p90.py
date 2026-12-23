from h6 import *
from p05 import cicuta_specimen
from p37 import solanum_flower
from p38 import pepper_fruit
from p42 import lupin_plant
from p39 import bean_plant


# ------------------------------------------------------------ FONOLL DE BULB
def fen_bulb(x, y, s=1, fronds=True):
    out = ''
    for (dx, a, L) in ((-20, -0.32, 120), (18, 0.3, 125), (-4, -0.05, 140), (30, 0.6, 90), (-32, -0.62, 88)):
        t = at((0, -L), x + dx * 0.6 * s, y - 60 * s, a, s)
        out += line(x + dx * 0.6 * s, y - 56 * s, t[0], t[1], stroke='#b8d088', sw=8 * s)
        if fronds:
            out += feathery(t[0], t[1], a, 0.55 * s, 100, 3, 0.45, '#5f9a4a', 0.8, int(abs(dx) + 3))
    out += path(smooth(tf([(-18, -72), (-44, -40), (-44, -10), (-20, 6), (20, 6), (44, -10), (44, -40), (18, -72)], x, y, 0, s)), fill='#eef2dc', stroke=INK, sw=1.1)
    for sd in (-1, 1):
        for k in range(3):
            out += curve(tf([(sd * (4 + k * 5), -72), (sd * (12 + k * 12), -36), (sd * (4 + k * 8), 4)], x, y, 0, s), '#a8b888', 1.1)
    for k in range(7):
        out += line(x + (-9 + k * 3) * s, y + 5 * s, x + (-14 + k * 4.6) * s, y + 18 * s, stroke='#c8b898', sw=1)
    return out


def fonoll_dolc():
    fr = ''
    for k in range(4):
        cx = 75 + k * 50
        fr += ellipse(cx, 165, 13, 30, 0, fill='#b8b070', stroke=INK, sw=1)
        for d in (-7, 0, 7):
            fr += curve([(cx + d * 0.4, 137), (cx + d, 165), (cx + d * 0.4, 193)], '#6a6a30', 1.5)
    return pack(
        hoja=(feathery(150, 282, 0, 1.15, 145, 4, 0.45, '#5f9a4a', 1.0, 7) + callout(170, 150, 238, 84, 'HILOS finísimos', 'middle') + T(286, 'huele a ANÍS', 11, 236, True), 'Hoja', 'Como una pluma', 'Hojas divididas en hilos finísimos, como plumas, con olor claro a anís.'),
        flor=(line(150, 290, 150, 170, stroke='#8ab060', sw=4) + umbel(150, 170, 92, 15, '#e8c830', 8, 2.2) + callout(196, 128, 236, 226, 'AMARILLA', 'middle') + T(270, 'si se espiga', 10, 84), 'Flor', 'Sombrillas amarillas', 'Sombrillas de flores amarillas en verano. Si florece antes de tiempo, el bulbo se queda duro.'),
        tallo=(fen_bulb(135, 270, 0.92) + callout(172, 246, 240, 262, 'bases ABRAZADAS', 'middle'), 'Bulbo', 'Es lo que se come', 'El «bulbo» son las bases de las hojas, gruesas y abrazadas en capas, a ras de suelo. Crujiente y anisado.'),
        raiz=(root_panel('pivotante', '#e8dcc0', W=11, base=fen_bulb(150, 108, 0.36, True), labels=((150, 175, 208, 250, 'no le gusta el trasplante'),)), 'Raíz', 'Pivotante', 'Raíz pivotante delicada: siémbralo directo o trasplanta con el cepellón entero.'),
        fruto=(fr + T(224, 'granos con costillas y olor a anís') + T(242, 'solo para sembrar o condimentar', 10), 'Fruto', 'Granos anisados', 'Granos alargados con costillas, como los del hinojo silvestre.'),
        evitar=(ev(fen_bulb(150, 278, 0.84), 'BULBO blanco; hojas en HILOS', 'Hinojo de bulbo', 'Foeniculum vulgare', cicuta_specimen(), 'manchas PÚRPURA; hoja plana', 'Cicuta', 'Conium maculatum', 'Qué evitar: cicuta, MORTAL'),
                ['PELIGRO MORTAL: la cicuta puede nacer sola en el huerto. Tiene manchas púrpura en el tallo, flor blanca y hojas en trocitos planos.', 'Siembra en líneas marcadas y no cojas umbelíferas que no sembraste. El olor ayuda, pero no basta.']))


# ------------------------------------------------------------ BITXO
def chili(x, y, s=1, color='#d8281e', a=0, L=70, W=8):
    pts = [(-W, 0), (-W * 1.1, L * 0.3), (-W * 0.7, L * 0.68), (W * 0.6, L), (W * 0.7, L * 0.98), (W * 0.45, L * 0.66), (W * 1.05, L * 0.3), (W, 0)]
    out = path(smooth(tf(pts, x, y, a, s)), fill=color, stroke=INK, sw=0.9)
    out += path(smooth(tf([(-W * 0.5, 5), (-W * 0.55, L * 0.4)], x, y, a, s), False), stroke='#ffffff', sw=1.6 * s, extra="opacity='0.6'")
    out += path(smooth(tf([(-W - 1, 2), (0, -5), (W + 1, 2), (0, 5)], x, y, a, s)), fill='#5f8a3a', stroke=INK, sw=0.7)
    return out + curve(tf([(0, -4), (1, -13), (5, -20)], x, y, a, s), '#5f8a3a', 2.6 * s)


def chili_plant(x, y, s=1):
    out = curve([(x, y), (x + 2 * s, y - 80 * s)], '#6a8a3a', 3.4 * s)
    for sd in (-1, 1):
        out += curve([(x + 2 * s, y - 80 * s), (x + sd * 28 * s, y - 130 * s), (x + sd * 42 * s, y - 190 * s)], '#6a8a3a', 2.2 * s)
    for (dx, h, a) in ((-8, 60, -1.0), (10, 78, 1.0), (-22, 118, -1.0), (22, 122, 1.0), (-36, 160, -0.9), (36, 164, 0.9), (-40, 190, 0.1), (42, 190, -0.1), (2, 96, 0)):
        out += leaf(x + dx * s, y - h * s, a, 0.55 * s, 86, 26, 'ovada', color='#3f7a3a', pairs=5, petiole=12, sw=0.8, waxy=True)
    for (dx, h, c, a) in ((-18, 108, '#d8281e', 0.1), (18, 112, '#d8281e', -0.1), (-38, 150, '#4f8a3a', 0.15), (38, 152, '#e8701e', -0.15), (0, 84, '#d8281e', 0)):
        out += chili(x + dx * s, y - h * s, 0.62 * s, c, a)
    return out


def jerusalem(x, y, s=1):
    out = curve([(x, y), (x, y - 90 * s)], '#6a6a3a', 4 * s)
    for sd in (-1, 1):
        out += curve([(x, y - 90 * s), (x + sd * 30 * s, y - 130 * s), (x + sd * 44 * s, y - 180 * s)], '#6a6a3a', 2.4 * s)
    for k in range(16):
        a = -1.5 + k * 0.2
        p = at((0, -40 - (k * 37 % 60)), x, y - 92 * s, a, s)
        out += leaf(p[0], p[1], a, 0.7 * s, 56, 9, 'lanceolada', color='#3f6a32', vein='media', pairs=0, petiole=3, sw=0.7)
    for (dx, h, c) in ((-40, 150, '#e8501e'), (-14, 120, '#e8501e'), (22, 134, '#e8501e'), (46, 160, '#f0a020'), (-26, 178, '#f0a020'), (8, 172, '#e8501e')):
        out += circle(x + dx * s, y - h * s, 10 * s, fill=c, stroke=INK, sw=0.8) + circle(x + (dx - 3) * s, y - (h + 3) * s, 2.4 * s, fill='#ffffff', stroke='none')
    return out


def bitxo():
    corte = path(smooth(tf([(-26, 0), (-30, 40), (-20, 100), (14, 160), (18, 158), (14, 100), (28, 40), (26, 0)], 205, 96, 0, 1)), fill='#d8281e', stroke=INK, sw=1.1)
    corte += path(smooth(tf([(-20, 6), (-23, 40), (-14, 98), (11, 146), (8, 98), (21, 40), (20, 6)], 205, 96, 0, 1)), fill='#f4a898', stroke='none')
    corte += path(smooth(tf([(-7, 2), (-8, 40), (-2, 84), (4, 84), (8, 40), (7, 2)], 205, 96, 0, 1)), fill='#fdf6ec', stroke='#e0c8b8', sw=0.8)
    for k in range(9):
        corte += ellipse(205 + (-1) ** k * 11, 108 + k * 8.5, 4, 3, 0.3, fill='#f0dca0', stroke=INK, sw=0.5)
    return pack(
        hoja=(leaf(150, 246, 0, 1.6, 110, 36, 'ovada', color='#3f7a3a', pairs=6, petiole=22, waxy=True) + T(294, 'lisa y brillante, sin olor', 10.5, 215), 'Hoja', 'Ovalada y lisa', 'Hojas ovaladas, lisas y brillantes, como las del pimiento. Crudas no se comen.'),
        flor=(line(150, 62, 150, 108, stroke='#6a8a3a', sw=4) + radial_flower(150, 170, 62, 6, '#fdfdf8', 'oval', center='#d8d8a0', cr=11, a0=0.2) + ''.join(ellipse(150 + 19 * math.cos(k * 1.047), 170 + 19 * math.sin(k * 1.047), 4, 8, k * 1.047 + 1.57, fill='#7a80b0', stroke=INK, sw=0.5) for k in range(6)) + T(268, 'blanca, 5–6 puntas'), 'Flor', 'Pequeña y colgante', 'Florecitas blancas de 5 o 6 puntas, colgantes, con anteras azuladas.'),
        tallo=(chili_plant(150, 288, 1.05), 'Tallo', 'Mata de 40–80 cm', 'Mata ramificada de 40 a 80 cm. Ponle una caña: cargada de frutos, se parte.'),
        raiz=(root_panel('fibrosa', '#d0b890', base=shoot_base(150, 110, '#6a8a3a', 45), L=110), 'Raíz', 'Fina y poco honda', 'Raíces finas y poco profundas: riega poco y a menudo, y acolcha.'),
        fruto=(chili(70, 110, 1.7, '#d8281e') + chili(118, 118, 1.1, '#4f8a3a') + corte + T(276, 'lo BLANCO es lo que más pica', 10.5, 200, True, DANG), 'Fruto', 'Pica por dentro', 'Frutos alargados o en farolillo, de verde a rojo. Lo más picante es la parte blanca de dentro, no las semillas.'),
        evitar=(ev(chili_plant(150, 288, 0.95), 'frutos ALARGADOS', 'Guindilla', 'Capsicum annuum', jerusalem(150, 288, 1.0), 'BOLITAS redondas', 'Cerecita de Jerusalén', 'Solanum: tóxica', 'Qué evitar: ornamentales'),
                ['La cerecita de Jerusalén (Solanum pseudocapsicum), de maceta, da bolitas rojas y naranjas y es TÓXICA. No es una guindilla.', 'Usa guantes con las guindillas y no te toques los ojos. No las guardes en aceite a temperatura ambiente: riesgo de botulismo.']))


# ------------------------------------------------------------ TRAMÚS
def lup_leaf(x, y, a=0, s=1, n=7):
    out = line(x, y, *at((0, 70), x, y, a, s), stroke='#7a9a5a', sw=2.6 * s)
    for k in range(n):
        an = a + (k - (n - 1) / 2) * 0.62
        out += leaf(x, y, an, s, 74, 15, 'oblanceolada', color='#7aa06a', pairs=0, vein='media', petiole=0, sw=0.9)
    return out + circle(x, y, 3 * s, fill='#c8d8a0', stroke=INK, sw=0.5)


def lup_plant(x, y, s=1):
    out = line(x, y, x, y - 190 * s, stroke='#7a9a5a', sw=4 * s)
    for (h, a, k) in ((30, -1.0, 0.6), (50, 1.0, 0.6), (88, -0.9, 0.55), (108, 0.9, 0.52)):
        p = at((0, -46), x, y - h * s, a, s)
        out += lup_leaf(p[0], p[1], a, k * s)
    for k in range(12):
        out += pea_flower(x + (k % 2 * 2 - 1) * 7 * s, y - (136 + k * 6.6) * s, 0.62 * s, '#f8f8ff' if k % 4 else '#c8d0f0', (-1) ** (k + 1) * 0.5)
    return out


def lup_seed(x, y, r=18, color='#f0e2c0'):
    pts = [(-1, -0.86), (0.8, -0.9), (1, 0.1), (0.75, 0.9), (-0.8, 0.86), (-1, 0)]
    return path(smooth([(x + px * r, y + py * r) for px, py in pts]), fill=color, stroke=INK, sw=1) + ellipse(x + r * 0.1, y + r * 0.1, r * 0.4, r * 0.32, 0, fill=dark(color, 0.08), stroke='none') + circle(x - r * 0.72, y - r * 0.5, r * 0.12, fill='#8a6a3a', stroke='none')


def tramus():
    vaina = path(smooth([(60, 150), (110, 128), (190, 126), (240, 146), (190, 172), (110, 174)]), fill='#b8b078', stroke=INK, sw=1.1)
    for k in range(4):
        vaina += ellipse(98 + k * 34, 150, 13, 16, 0, fill='#c8c088', stroke='#8a8250', sw=0.8)
    rnd = random.Random(8)
    for _ in range(46):
        xx = rnd.uniform(72, 228)
        up = rnd.random() < 0.5
        yy = 150 + (-1 if up else 1) * (23 - abs(xx - 150) * 0.12)
        vaina += line(xx, yy, xx + rnd.uniform(-2, 2), yy + (-7 if up else 7), stroke='#e8e0c0', sw=1)
    fr = vaina + ''.join(lup_seed(90 + k * 40, 224, 16) for k in range(4)) + T(100, 'vaina PELUDA') + T(264, 'CRUDOS: tóxicos', 11, 150, True, DANG)
    jar = path('M108 120 L108 262 Q108 272 118 272 L182 272 Q192 272 192 262 L192 120', fill='#e4eef0', stroke=INK, sw=1.2) + ellipse(150, 120, 42, 9, 0, fill='#d4e6ea', stroke=INK, sw=1)
    for (cx, cy) in ((128, 256), (150, 258), (172, 254), (138, 240), (162, 238), (124, 230), (176, 226), (150, 222)):
        jar += lup_seed(cx, cy, 10)
    jar += T(84, '5–7 DÍAS en agua,', 11.5, 150, True) + T(100, 'cambiándola 2–3 veces al día', 10.5) + callout(186, 150, 236, 178, 'el agua', 'start') + T(196, 'se TIRA', 10.5, 256, True, DANG)
    wild = lupin_plant(150, 288, 1.0)
    return pack(
        hoja=(lup_leaf(150, 176, 0, 1.45) + T(294, 'en forma de MANO, 5–9 folíolos', 10.5, 150), 'Hoja', 'Como una mano abierta', 'Hojas en forma de mano, con 5 a 9 folíolos ovalados, sedosos por debajo.'),
        flor=(line(110, 290, 110, 70, stroke='#7a9a5a', sw=4) + ''.join(pea_flower(110 + (k % 2 * 2 - 1) * 14, 232 - k * 15, 1.1, '#f8f8ff' if k % 4 else '#c8d0f0', (-1) ** (k + 1) * 0.5) for k in range(11)) + pea_flower(216, 196, 2.8, '#f8f8ff') + T(250, 'BLANCA, a veces', 10.5, 224) + T(266, 'azulada', 10.5, 224), 'Flor', 'Espiga blanca', 'Espigas de flores blancas, a veces azuladas, con forma de flor de guisante, de marzo a mayo.'),
        tallo=(jar, 'Desamargar', 'Lo más importante', 'Remojo de un día, hervir y después 5 a 7 días o más en agua, cambiándola 2 o 3 veces al día, hasta que no amarguen nada.'),
        raiz=(root_panel('pivotante', '#d8c8a0', W=10, base=shoot_base(150, 110, '#7a9a5a', 45), labels=((150, 175, 208, 258, 'nódulos: abona la tierra'),)) + ''.join(circle(150 + dx, 150 + k * 16, 4.4, fill='#d8a890', stroke=INK, sw=0.6) for k, dx in enumerate((-22, 24, -26, 20, -16, 14))), 'Raíz', 'Con nódulos', 'Raíz honda con nódulos de bacterias que fijan nitrógeno del aire: deja la tierra mejor de lo que estaba.'),
        fruto=(fr, 'Fruto', 'Vaina y semillas', 'Vainas gruesas y peludas con semillas grandes, planas y casi cuadradas. Crudas son amargas y tóxicas.'),
        evitar=(ev(lup_plant(150, 288, 1.0), 'flor BLANCA; de cultivo', 'Altramuz blanco', 'solo desamargado', wild, 'flor AZUL: aún más tóxico', 'Altramuz silvestre', 'Lupinus angustifolius', 'Qué evitar: altramuces silvestres'),
                ['Los altramuces silvestres y los de jardín son más tóxicos: no comas NUNCA sus semillas, ni remojadas.', 'NUNCA bebas el agua del remojo o de cocerlos: boca seca, vista borrosa y corazón rápido. 112. Si eres alérgico al cacahuete, no los pruebes.']))


SPECS = {'fonoll-dolc': fonoll_dolc, 'bitxo': bitxo, 'tramus': tramus}
