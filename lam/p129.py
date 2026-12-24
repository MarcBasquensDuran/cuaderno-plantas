from h6 import *
from p31 import bryonia_vine
from p88 import wild_asparagus


def needles(x, y, s=1, a=0, L=110):
    out = line(x, y, *at((0, -L), x, y, a, s), stroke='#7a8a6a', sw=2 * s)
    for k in range(int(L / 11)):
        p = at((0, -8 - k * 11), x, y, a, s)
        for j in range(-4, 5):
            q = at((13 * math.sin(j * 0.42), -13 * math.cos(j * 0.42)), p[0], p[1], a, s)
            out += line(*p, *q, stroke=('#5a7a4a', '#7a946a')[j % 2], sw=1.1 * s)
    return out


def esp_bush(x, y, s=1, fruit=True):
    out = ''
    for (a, L) in ((-0.8, 125), (-0.4, 165), (0.02, 185), (0.42, 160), (0.82, 120)):
        out += needles(x, y, s, a, L)
    if fruit:
        for (dx, dy) in ((-40, 110), (24, 130), (52, 86), (-14, 76), (6, 160)):
            out += circle(x + dx * s, y - dy * s, 5 * s, fill='#22242a', stroke=INK, sw=0.6)
    return out


def esparreguera_bosc():
    snap = wild_asparagus(150, 290, 0.86)
    return pack(
        hoja=(needles(110, 284, 1.5, -0.1, 126) + needles(196, 284, 1.5, 0.1, 120) + T(74, 'agujas que PINCHAN', 11, 150, True), 'Hoja', 'Agujas duras', 'Manojitos de agujas cortas, duras y verde gris, todo el año.'),
        flor=(line(150, 290, 150, 84, stroke='#7a8a6a', sw=3) + ''.join(radial_flower(150 + (-1) ** k * 30, 252 - k * 25, 13, 6, '#f0f0b0', 'oval', center='#d8d880', cr=3) + line(150, 256 - k * 25, 150 + (-1) ** k * 18, 252 - k * 25, stroke='#7a8a6a', sw=1.2) for k in range(7)), 'Flor', 'Diminuta y tardía', 'Florecitas amarillo verdoso, olorosas, a final de verano.'),
        tallo=(snap + T(76, 'recto, con ESCAMAS', 10.5, 150, True), 'Brote', 'Lo que se come', 'Brote fino, verde o morado, recto y con escamas. Sale al lado de la mata.'),
        raiz=(root_panel('fibrosa', '#c8b890', L=140, base=esp_bush(150, 112, 0.32, False)) + T(284, 'garra: no se arranca', 10.5), 'Raíz', 'Una garra', 'Raíces carnosas en forma de garra. Vive muchos años.'),
        fruto=(esp_bush(150, 284, 1.05) + T(76, 'bayas negras: TÓXICAS', 11, 150, True, DANG), 'Fruto', 'Bayas negras', 'Bayas verdes y luego negras, en invierno. No se comen: dan vómitos.'),
        evitar=(ev(wild_asparagus(150, 288, 0.88), 'RECTO, con escamas', 'Espárrago', 'con su mata al lado', bryonia_vine(150, 285, 1.0), 'ZARCILLOS y hojas', 'Nueza', 'Bryonia: MUY TÓXICA', 'Qué evitar: nueza, muy tóxica'),
                ['Busca siempre la mata que pincha al lado del brote. Zarcillos o tallo que se enrosca: fuera.', 'Vómitos y diarrea fuertes después de comer brotes: 112.']))


def gm_leaf(x, y, a=0, s=1):
    out = line(*at((0, 0), x, y, a, s), *at((0, 24), x, y, a, s), stroke='#7a9a4a', sw=1.8 * s)
    out += path(smooth(tf([(0, 0), (-12, 12), (-28, 10), (-34, -8), (-26, -34), (-10, -58), (0, -76), (10, -58), (26, -34), (34, -8), (28, 10), (12, 12)], x, y, a, s)), fill='#3f8a3a', stroke=INK, sw=1)
    for k in (-0.7, -0.35, 0, 0.35, 0.7):
        out += path(smooth([at((0, 0), x, y, a, s), at((k * 34, -26), x, y, a, s), at((k * 8, -66), x, y, a, s)], False), stroke='#1f5a22', sw=1)
    return out + path(smooth(tf([(-20, -6), (-18, -24), (-10, -40)], x, y, a, s), False), stroke='#9ad088', sw=2.4 * s)


def gm_vine(x, y, s=1, fruit=True):
    pole = line(x + 4 * s, y, x + 4 * s, y - 225 * s, stroke='#a88a60', sw=6 * s)
    pts = [(x + (4 + 9 * math.sin(k * 0.9)) * s, y - k * 9 * s) for k in range(25)]
    out = pole + path(smooth(pts, False), stroke='#7a9a4a', sw=2.4 * s)
    for (h, sd) in ((40, -1), (78, 1), (116, -1), (152, 1), (190, -1)):
        b = (x + sd * 24 * s, y - h * s)
        out += line(x + 4 * s, y - h * s, *b, stroke='#7a9a4a', sw=1.4 * s) + gm_leaf(b[0], b[1], sd * 1.5, 0.5 * s)
    if fruit:
        for (bx, by) in ((x + 34 * s, y - 112 * s), (x - 30 * s, y - 78 * s), (x + 32 * s, y - 34 * s)):
            for k in range(7):
                out += circle(bx + (-1) ** k * 4.5 * s, by + k * 5.5 * s, 4.6 * s, fill='#d42a20', stroke=INK, sw=0.6)
    return out


def gatmaimo():
    tuber = path(smooth([(142, 112), (126, 140), (112, 190), (124, 240), (152, 262), (182, 244), (190, 196), (176, 142), (158, 112)]), fill='#2e2620', stroke=INK, sw=1.2) + ''.join(line(120 + k * 9, 150 + (k % 3) * 34, 100 + k * 12 - (40 if k < 4 else -26), 164 + (k % 3) * 36, stroke='#5a4a38', sw=1) for k in range(8))
    return pack(
        hoja=(gm_leaf(150, 226, 0, 1.75) + T(290, 'CORAZÓN muy brillante', 10.5, 226), 'Hoja', 'Corazón brillante', 'Hojas de corazón, muy brillantes, con nervios curvos.'),
        flor=(path(smooth([(150, 70), (156, 160), (148, 290)], False), stroke='#7a9a4a', sw=3) + ''.join(radial_flower(150 + (-1) ** k * 24, 96 + k * 22, 11, 6, '#d8e4a0', 'oval', center='#a8b860', cr=3) for k in range(9)), 'Flor', 'Verde y pequeña', 'Florecitas verdosas de 6 puntas en racimos finos.'),
        tallo=(gm_vine(150, 288, 0.92, False) + T(74, 'se ENROSCA, sin zarcillos', 10.5, 150, True), 'Tallo', 'Se enrosca', 'Trepa enroscándose. No tiene zarcillos ni pinchos.'),
        raiz=(root_panel('ninguna', '#2e2620', base=gm_leaf(150, 88, -0.5, 0.45) + gm_leaf(150, 88, 0.5, 0.45)) + tuber + T(280, 'quema la piel', 10.5, 150, True, DANG), 'Raíz', 'Negra y enorme', 'Tubérculo negro y grande. Su jugo irrita y hace ampollas.'),
        fruto=(line(150, 72, 150, 250, stroke='#7a9a4a', sw=3) + ''.join(circle(150 + (-1) ** k * 14, 96 + k * 15, 13, fill='#d42a20', stroke=INK, sw=1) + ellipse(146 + (-1) ** k * 14, 92 + k * 15, 3, 4, 0, fill='#f08a7a', stroke='none') for k in range(11)) + T(284, 'bayas ROJAS: tóxicas', 11, 150, True, DANG), 'Fruto', 'Bayas rojas', 'Racimos colgantes de bayas rojas en otoño. Queman la boca y dan vómitos.'),
        evitar=(ev(gm_vine(150, 288, 0.92), 'se ENROSCA; hoja CORAZÓN', 'Nueza negra', 'TÓXICA', wild_asparagus(150, 288, 0.88), 'RECTO, con escamas', 'Espárrago', 'este sí', 'No la confundas', False, True, True),
                ['Hay quien vende los brotes hervidos: es cosa de expertos. No la cojas.', 'Niño que ha comido bayas: 91 562 04 20 ya. Ahogo o lengua hinchada: 112.']))


def bit_leaf(x, y, a=0, s=1, P=40):
    out = line(*at((0, 0), x, y, a, s), *at((0, P), x, y, a, s), stroke='#7a8a5a', sw=2 * s)
    for (k, L) in ((-1.05, 50), (1.05, 50), (0, 62)):
        out += leaf(x, y, a + k, s, L, 13, 'lanceolada', 'entero', color='#5a8a50', pairs=5, petiole=6, sw=0.9)
    return out


def bit_head(x, y, r=20):
    out = ''
    for k in range(15):
        a = -1.7 + k * 0.243
        out += path(smooth(tf([(-r * 0.12, -r * 0.2), (-r * 0.17, -r * 0.75), (0, -r), (r * 0.17, -r * 0.75), (r * 0.12, -r * 0.2)], x, y, a)), fill=('#8a70c8', '#a890dc')[k % 2], stroke=INK, sw=0.6)
    return out + ellipse(x, y, r * 0.42, r * 0.36, 0, fill='#6a7a5a', stroke=INK, sw=0.8)


def bit_plant(x, y, s=1):
    out = ''
    for (dx, h) in ((-48, 150), (0, 200), (46, 145)):
        out += curve([(x, y), (x + dx * 0.4 * s, y - h * 0.5 * s), (x + dx * s, y - h * s)], '#7a8a5a', 2.2 * s) + bit_head(x + dx * s, y - h * s, 17 * s)
        for k in range(3):
            t = 0.2 + k * 0.2
            b = at((0, -20), x + dx * t ** 1.3 * s, y - h * t * s, (-1) ** k * 0.9, s)
            out += bit_leaf(b[0], b[1], (-1) ** k * 0.8, 0.5 * s)
    return out


def trevol_pudent():
    arm = path(poly([(60, 150), (240, 140), (240, 206), (60, 216)]), fill='#f0c8a8', stroke=INK, sw=1.2) + path(smooth([(110, 160), (150, 154), (170, 176), (150, 200), (118, 194)]), fill='#c8553f', stroke='none') + ''.join(circle(px, py, r, fill='#f8dcc8', stroke='#a83a2a', sw=0.8) for (px, py, r) in ((128, 172, 8), (146, 184, 6), (150, 166, 5))) + circle(236, 96, 17, fill='#f8c830', stroke=INK, sw=1) + ''.join(line(236 + 21 * math.sin(k * 0.785), 96 - 21 * math.cos(k * 0.785), 236 + 30 * math.sin(k * 0.785), 96 - 30 * math.cos(k * 0.785), stroke='#e0a820', sw=2.4) for k in range(8))
    return pack(
        hoja=(bit_leaf(150, 220, 0, 1.85, 30) + T(290, 'TRES hojitas largas', 10.5, 226), 'Hoja', 'Tres folíolos', 'Hojas de tres folíolos alargados, sobre un rabillo largo.'),
        flor=(line(150, 292, 150, 190, stroke='#7a8a5a', sw=5) + bit_head(150, 184, 86), 'Flor', 'Violeta', 'Cabezuelas violeta azuladas, sobre rabillos mucho más largos que las hojas.'),
        tallo=(bit_plant(150, 288, 1.08), 'Planta', 'De talud', 'Mata de 50 a 100 cm en taludes y caminos secos.'),
        raiz=(root_panel('pivotante', '#a88a60', W=13, base=bit_leaf(150, 96, -0.6, 0.5) + bit_leaf(150, 96, 0.6, 0.5), labels=((150, 175, 206, 256, 'sujeta taludes'),)), 'Raíz', 'Muy honda', 'Raíz muy honda: sujeta taludes y aguanta la sequía.'),
        fruto=(arm + T(246, 'jugo + SOL = quemadura', 11.5, 150, True, DANG) + T(266, 'sale 1 o 2 días después', 10.5), 'Peligro', 'Quema con el sol', 'Su jugo en la piel, con sol, puede quemar y dejar manchas durante meses.'),
        evitar=(ev(bit_plant(150, 288, 0.98), 'huele a ALQUITRÁN', 'Trébol hediondo', 'no se usa', clover(150, 288, 1.0), 'sin olor', 'Trébol de prado', 'otra planta', 'Dos tréboles', True, True, True),
                ['Frota una hoja: el olor a alquitrán no engaña.', 'Si te mancha: agua, jabón y sin sol 48 horas. Ampollas grandes: médico.']))


def clover(x, y, s=1):
    out = ''
    for (dx, h, fl) in ((-46, 110, 0), (-10, 150, 1), (36, 120, 0), (54, 150, 1)):
        px, py = x + dx * s, y - h * s
        out += curve([(x, y), (x + dx * 0.4 * s, y - h * 0.5 * s), (px, py)], '#7aa05a', 2 * s)
        if fl:
            out += bit_head(px, py, 20 * s).replace('#8a70c8', '#d868a0').replace('#a890dc', '#e890bc')
        else:
            for k in (-1.25, 0, 1.25):
                out += leaf(px, py, k, s, 34, 14, 'obovada', color='#5a9a4a', pairs=4, petiole=0, sw=0.8) + path(smooth(tf([(-8, -14), (0, -22), (8, -14)], px, py, k, s), False), stroke='#d8ecc8', sw=2 * s)
    return out


SPECS = {'esparreguera-bosc': esparreguera_bosc, 'gatmaimo': gatmaimo, 'trevol-pudent': trevol_pudent}
