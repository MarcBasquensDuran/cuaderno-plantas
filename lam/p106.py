from h6 import *
from p48 import lathyrus_plant, lentil_plant
from p25 import tendril
from p39 import bean_plant, bean_trifol, bean_seed
from p31 import bryonia_vine


def gu_seed(x, y, s=1, a=0, c='#d8ccb0'):
    return path(poly(tf([(-14, -8), (2, -13), (14, -4), (11, 10), (-8, 12)], x, y, a, s)), fill=c, stroke=INK, sw=1, extra="stroke-linejoin='round'") + line(*at((-4, -2), x, y, a, s), *at((6, 3), x, y, a, s), stroke=dark(c, 0.25), sw=1)


def guixa():
    st = path(poly([(128, 290), (128, 70), (172, 70), (172, 290)]), fill='#b4d49a', stroke=INK, sw=1) + line(144, 290, 144, 70, stroke='#5a8a3a', sw=2) + line(156, 290, 156, 70, stroke='#5a8a3a', sw=2) + callout(168, 170, 226, 120, 'ALAS', 'start')
    pod_ = path(smooth([(70, 190), (76, 150), (130, 140), (200, 146), (230, 172), (200, 206), (130, 212), (86, 208)]), fill='#c8c08a', stroke=INK, sw=1.1) + curve([(80, 150), (140, 134), (214, 148)], '#8a7a4a', 2) + curve([(82, 144), (140, 127), (216, 141)], '#8a7a4a', 2)
    pod_ += ''.join(gu_seed(104 + k * 32, 178, 0.95, k * 0.5) for k in range(4)) + T(100, 'dos CRESTAS en el lomo', 10.5) + T(246, 'semilla ANGULOSA, como un diente', 10.5) + T(272, 'a diario PARALIZA las piernas', 11, 150, True, DANG)
    return pack(
        hoja=(line(150, 290, 150, 190, stroke='#6a8a4a', sw=4) + leaf(150, 192, -0.6, 1.5, 100, 9, 'lineal', color='#7aa05a', vein='paralela', pairs=2, petiole=2) + leaf(150, 192, 0.6, 1.5, 100, 9, 'lineal', color='#7aa05a', vein='paralela', pairs=2, petiole=2) + tendril(150, 190, 3.4, 1) + T(280, 'solo DOS folíolos', 10.5, 222), 'Hoja', 'Dos folíolos y zarcillo', 'Hojas de solo dos folíolos largos y estrechos, con un zarcillo en medio.'),
        flor=(pea_flower(150, 190, 3.6, '#a8bcec') + T(280, 'azul, blanca o rosada', 10.5), 'Flor', 'Sueltas', 'Flores sueltas azules, blancas o rosadas, de abril a mayo.'),
        tallo=(st, 'Tallo', 'Con alas', 'Tallo con dos alas planas a los lados. Se tumba o trepa por lo que encuentra.'),
        raiz=(root_panel('fibrosa', '#d8c8a0', base=shoot_base(150, 110, '#7aa05a', 45), L=100, labels=((150, 150, 210, 256, 'abona la tierra'),)), 'Raíz', 'Con nódulos', 'Raíz con nódulos que fijan nitrógeno. Aguanta la sequía mejor que ninguna legumbre.'),
        fruto=(pod_, 'Fruto', 'Semilla como un diente', 'Vaina corta con dos crestas y semillas con aristas, como un diente o un hacha.'),
        evitar=(ev(lentil_plant(150, 285, 0.95), 'MUCHAS hojitas; cada semana', 'Lenteja', 'Lens culinaris', lathyrus_plant(150, 285, 0.95), 'DOS folíolos; tallo con ALAS', 'Almorta', 'solo muy de vez en cuando', 'Qué evitar: almortas a diario'),
                ['LATIRISMO: comida a diario paraliza las piernas y no se cura. Como mucho 25 g de harina y de forma esporádica.', 'NO niños, embarazadas, lactancia ni enfermedades neurológicas. El guisante de olor del jardín no se come nunca.']))


def cha_leaf(x, y, a=0, s=1):
    out = line(x, y, *at((0, 40), x, y, a, s), stroke='#8aa85a', sw=2.4 * s)
    pts = [(0, 0), (-16, 10), (-34, 2), (-46, -16), (-34, -30), (-38, -50), (-18, -52), (0, -80), (18, -52), (38, -50), (34, -30), (46, -16), (34, 2), (16, 10)]
    out += path(poly(tf(pts, x, y, a, s)), fill='#6aa84a', stroke=INK, sw=1, extra="stroke-linejoin='round'")
    for q in ((0, -70), (-32, -44), (32, -44), (-38, -14), (38, -14)):
        e = at(q, x, y, a, s)
        out += line(x, y, e[0], e[1], stroke='#3f7a2a', sw=0.9 * s)
    return out


def chayote(x, y, s=1, a=0, cut=False):
    pts = [(0, -44), (12, -40), (18, -22), (30, 4), (32, 28), (18, 44), (4, 40), (-4, 40), (-18, 44), (-32, 28), (-30, 4), (-18, -22), (-12, -40)]
    out = path(smooth(tf(pts, x, y, a, s)), fill='#b8dc88', stroke=INK, sw=1.1)
    if cut:
        out += path(smooth(tf([(q[0] * 0.86, q[1] * 0.88) for q in pts], x, y, a, s)), fill='#f0f6dc', stroke='none') + ellipse(*at((0, 14), x, y, a, s), 9 * s, 19 * s, a, fill='#f8f4e4', stroke='#a8a888', sw=1.2)
        return out
    for u in (-14, 0, 14):
        out += curve(tf([(u * 0.3, -36), (u, 0), (u * 0.9, 36)], x, y, a, s), '#7aa850', 1.4 * s)
    for (dx, dy) in ((-20, 12), (-8, -8), (8, 6), (20, 18), (-10, 26), (6, -22)):
        p, q = at((dx, dy), x, y, a, s), at((dx * 1.12, dy - 6), x, y, a, s)
        out += line(p[0], p[1], q[0], q[1], stroke='#5a8a3a', sw=1.2 * s)
    return out


def cha_vine(x, y, s=1):
    out = curve([(x - 90 * s, y - 196 * s), (x, y - 210 * s), (x + 90 * s, y - 194 * s)], '#8aa85a', 4 * s) + line(x - 60 * s, y, x - 60 * s, y - 202 * s, stroke='#a8865a', sw=4 * s) + line(x + 60 * s, y, x + 60 * s, y - 200 * s, stroke='#a8865a', sw=4 * s)
    for (dx, a) in ((-70, 2.6), (-20, -0.3), (30, 0.35), (76, -2.6)):
        out += cha_leaf(x + dx * s, y - (170 if abs(a) > 1 else 224) * s, a, 0.55 * s)
    for (dx, L) in ((-34, 60), (6, 84), (40, 54)):
        out += line(x + dx * s, y - 204 * s, x + dx * s, y - (192 - L) * s, stroke='#8aa85a', sw=1.6) + chayote(x + dx * s, y - (170 - L) * s, 0.56 * s) + tendril(x + (dx + 14) * s, y - 200 * s, 0.7 * s, 1)
    return out


def xaiota():
    return pack(
        hoja=(cha_leaf(150, 216, 0, 1.7) + T(286, '3–5 puntas; áspera', 10.5, 222), 'Hoja', 'Como de pepino', 'Hojas ásperas con tres a cinco puntas, parecidas a las del pepino.'),
        flor=(radial_flower(150, 165, 60, 5, '#dce8a8', 'lanceolada' if False else 'oval', center='#a8c050', cr=12) + T(260, 'pequeñas, VERDOSAS; en otoño', 10.5), 'Flor', 'Verdosa y pequeña', 'Florecitas verdosas que salen cuando se acortan los días, desde septiembre.'),
        tallo=(cha_vine(150, 290, 1.0), 'Planta', 'Cubre una pérgola', 'Trepadora con zarcillos que crece más de 10 metros. Una sola planta basta.'),
        raiz=(root_panel('fibrosa', '#d8b890', base=chayote(150, 84, 0.6), L=100, labels=((150, 150, 210, 256, 'planta el FRUTO entero'),)), 'Siembra', 'El fruto entero', 'No se siembra la semilla: se planta el chayote entero cuando brota.'),
        fruto=(chayote(95, 165, 1.35) + chayote(210, 165, 1.35, 0, True) + T(258, 'UNA sola semilla dentro', 10.5), 'Fruto', 'Pera verde arrugada', 'Fruto como una pera verde arrugada, a veces con pinchos blandos, con una sola semilla.'),
        evitar=(ev(cha_vine(150, 292, 0.8), 'fruto como PERA verde', 'Chayote', 'plantado por ti', bryonia_vine(150, 285, 1.0), 'BOLITAS rojas; en setos', 'Nueza', 'Bryonia: muy tóxica', 'Qué evitar: nueza, tóxica'),
                ['Las dos trepan con zarcillos. El chayote no crece silvestre: lo que veas en un seto no lo es.', 'Como cualquier calabaza, si AMARGA, escúpelo y tíralo.']))


def lima_pod(x, y, s=1, a=0, opened=False):
    pts = [(0, 0), (-16, 12), (-24, 40), (-20, 72), (-2, 96), (4, 90), (6, 60), (8, 28), (6, 6)]
    out = path(smooth(tf(pts, x, y, a, s)), fill='#a8c070' if not opened else '#e0e4b8', stroke=INK, sw=1.1)
    for h in (24, 48, 72):
        p = at((-8, h), x, y, a, s)
        out += ellipse(p[0], p[1], 9 * s, 7 * s, a + 0.5, fill='#f8f4e4' if opened else light('#a8c070', 0.3), stroke=INK if opened else '#7a9a4a', sw=0.8)
    return out


def lima_seed(x, y, s=1, a=0, spotted=False):
    out = path(smooth(tf([(-24, 0), (-20, -16), (0, -20), (22, -14), (26, 2), (16, 15), (2, 11), (-12, 15)], x, y, a, s)), fill='#f8f4e6', stroke=INK, sw=1.1)
    for u in (-0.9, -0.45, 0, 0.45, 0.9):
        p, q = at((2, 9), x, y, a, s), at((2 + 20 * math.sin(u), 9 - 23 * math.cos(u)), x, y, a, s)
        out += line(p[0], p[1], q[0], q[1], stroke='#c8bc98', sw=1)
    if spotted:
        out += path(smooth(tf([(-22, -2), (-18, -15), (0, -19), (4, -6), (-8, 6)], x, y, a, s)), fill='#4a2a2a', stroke='none')
    return out


def garrofo():
    pot = path('M80 176 L88 250 Q90 262 102 262 L198 262 Q210 262 212 250 L220 176Z', fill='#c8ccd0', stroke=INK, sw=1.3) + ellipse(150, 176, 70, 14, 0, fill='#e8e4d0', stroke=INK, sw=1.1) + ''.join(lima_seed(116 + k * 34, 174, 0.42, k) for k in range(3)) + ''.join(curve([(120 + k * 30, 154), (114 + k * 30, 138), (122 + k * 30, 124), (116 + k * 30, 108)], '#b8b8b0', 1.8) for k in range(3)) + T(82, 'a borbotones y SIN TAPA', 11, 150, True) + T(286, 'y tira el agua', 11.5, 150, True, DANG)
    return pack(
        hoja=(bean_trifol(150, 214, 0, 1.15, '#5f8a45', 50) + T(288, 'TRES folíolos en punta', 10.5), 'Hoja', 'De tres folíolos', 'Hojas de tres folíolos acabados en punta, algo más estrechos que los de la judía.'),
        flor=(line(150, 290, 150, 80, stroke='#7a9a5a', sw=3) + ''.join(pea_flower(150 + (-1) ** k * 14, 260 - k * 24, 1.0, '#e8ecc8', (-1) ** k * 0.7) for k in range(8)), 'Flor', 'Pequeña, verdosa', 'Racimos de florecitas verdosas o blancas. Con más de 35 °C se caen.'),
        tallo=(pot, 'Cómo se cuece', 'Nunca crudo', 'Hierve a borbotones, sin tapa: el cianuro se va con el vapor y el agua. Tira el agua.'),
        raiz=(root_panel('fibrosa', '#d8c8a0', base=shoot_base(150, 110, '#6a8a3a', 45), L=100, labels=((150, 150, 210, 256, 'tierra a más de 18 °C'),)), 'Raíz', 'Quiere calor', 'En tierra fría la semilla se pudre: siembra en mayo o junio.'),
        fruto=(lima_pod(90, 84, 1.6, 0) + lima_pod(166, 84, 1.6, 0, True) + lima_seed(236, 130, 0.9) + lima_seed(236, 186, 0.9, 0, True) + T(276, 'vaina en MEDIA LUNA; semilla plana', 10.5), 'Fruto', 'Media luna', 'Vaina ancha y curva como una media luna, con semillas grandes, planas y con rayas.'),
        evitar=(ev(lima_seed(150, 150, 2.2) + T(222, '15–20 min tierno', 13) + T(242, '1 hora seco, con remojo', 13), 'HERVIDO, sin tapa', 'Bien cocido', 'como en la paella', lima_seed(150, 150, 2.2, 0, True) + line(86, 210, 214, 90, stroke=DANG, sw=7) + T(222, 'ni germinado ni harina', 13), 'CRUDO: cianuro', 'Crudo', 'tóxico', 'Qué evitar: garrofón crudo'),
                ['Crudo suelta CIANURO y lleva lectinas. Los de color oscuro o silvestres tienen mucho más.', 'Mareo, dolor de cabeza o ahogo tras comerlo crudo: 112. Vómitos: 91 562 04 20.']))


SPECS = {'guixa': guixa, 'xaiota': xaiota, 'garrofo': garrofo}
