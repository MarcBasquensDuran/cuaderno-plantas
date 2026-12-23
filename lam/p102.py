from h6 import *
from p66 import senecio_plant
from p46 import rocket_leaf, rocket_plant
from p67 import purslane_mat
from p47 import parsnip_plant
from p84 import oenanthe


def gro_head(x, y, s=1, a=0, open_=False):
    out = path(poly(tf([(-13, 0), (13, 0), (15, -40), (-15, -40)], x, y, a, s)), fill='#7aa04a', stroke=INK, sw=1)
    for k in range(5):
        out += line(*at((-10 + k * 5, -2), x, y, a, s), *at((-12 + k * 6, -38), x, y, a, s), stroke='#4a6a2a', sw=0.8 * s)
        out += path(poly(tf([(-12 + k * 5, 0), (-9 + k * 5, -11), (-6 + k * 5, 0)], x, y, a, s)), fill='#1e1a1e', stroke='none')
    for k in range(9):
        p, q = at((-12 + k * 3, -40), x, y, a, s), at((-15 + k * 3.8, -56 - (k % 2) * 4), x, y, a, s)
        out += line(p[0], p[1], q[0], q[1], stroke='#e0b818', sw=3 * s)
    return out


def seneci():
    puff = pappus_clock(110, 150, 52, 46) + line(110, 205, 110, 290, stroke='#7a9a5a', sw=4) + achene_pappus(228, 170, 1.8) + T(250, 'se la lleva el viento', 10.5, 224)
    return pack(
        hoja=(leaf(150, 275, 0.03, 1.7, 118, 28, 'oblanceolada', 'dentado', teeth=12, tooth=5, color='#5f8a45', pairs=5, petiole=4, lobes=5, lobe_depth=0.55) + T(66, 'NO pica ni huele a rúcula', 10.5), 'Hoja', 'Recortada y dentada', 'Hojas blandas con lóbulos dentados e irregulares, que abrazan el tallo. No pican ni huelen a rúcula.'),
        flor=(gro_head(105, 220, 2.6) + gro_head(222, 230, 1.6, 0.2) + T(262, 'sin pétalos; puntitas NEGRAS abajo', 10.5), 'Flor', 'Pincel amarillo', 'Cabezuelas amarillas como pinceles, sin pétalos alrededor y con puntitas negras en la base. Todo el año.'),
        tallo=stem('estriado', '#7a9a5a', 'alternas', 'blando, jugoso', True, 'Tallo', 'De 10 a 40 cm', 'Tallo blando y jugoso, a veces rojizo, de 10 a 40 cm.', ribs=8),
        raiz=(root_panel('fibrosa', '#d8c8a0', base=shoot_base(150, 110, '#7a9a5a', 45), L=80), 'Raíz', 'Se arranca fácil', 'Raíz corta: se arranca de un tirón. Hazlo antes de que suelte la pelusa.'),
        fruto=(puff, 'Fruto', 'Como canas', 'Bolitas de pelusa blanca, como canas: de ahí el nombre. Cada planta suelta miles de semillas.'),
        evitar=(ev(rocket_plant(150, 285, 1.0), 'PICA y huele fuerte', 'Rúcula', 'Eruca, Diplotaxis', senecio_plant(150, 285, 1.0), 'NO pica; pinceles amarillos', 'Hierba cana', 'Senecio: daña el hígado', 'Qué evitar: en tu ensalada'),
                ['Revisa hoja a hoja lo que cosechas. Si ha entrado en la ensalada, tírala entera y llama al 91 562 04 20.', 'El daño no avisa: aparece días o semanas después. Hervirla no quita el veneno.']))


# ------------------------------------------------------------ LLETERA
def cyath(x, y, r=40, dark_eye=False):
    out = ''
    for sd in (-1, 1):
        out += path(smooth([(x, y + r * 0.3), (x + sd * r * 0.8, y + r * 0.35), (x + sd * r * 1.25, y - r * 0.2), (x + sd * r * 0.7, y - r * 0.65), (x, y - r * 0.35)]), fill='#c8d850', stroke=INK, sw=1)
    out += path(poly([(x - r * 0.28, y + r * 0.2), (x + r * 0.28, y + r * 0.2), (x + r * 0.34, y - r * 0.22), (x - r * 0.34, y - r * 0.22)]), fill='#a8c040', stroke=INK, sw=0.9)
    for k in range(4):
        out += ellipse(x + (k - 1.5) * r * 0.22, y - r * 0.24, r * 0.1, r * 0.07, 0, fill='#5a1a2a' if dark_eye else '#e8b020', stroke=INK, sw=0.5)
    out += line(x, y - r * 0.2, x + r * 0.25, y - r * 0.55, stroke='#8aa040', sw=2)
    for k in range(3):
        out += circle(x + r * (0.18 + k * 0.1), y - r * (0.62 + (k % 2) * 0.1), r * 0.11, fill='#9ab850', stroke=INK, sw=0.6)
    return out


def petty_spurge(x, y, s=1):
    out = line(x, y, x, y - 110 * s, stroke='#b86a5a', sw=3 * s)
    for k in range(5):
        for sd in (-1, 1):
            out += leaf(x, y - (20 + k * 18) * s, sd * 1.05, 0.5 * s, 50, 14, 'obovada', color='#6aa84a', pairs=2, petiole=6, sw=0.8)
    for a in (-0.75, 0, 0.75):
        e = (x + 66 * s * math.sin(a), y - 110 * s - 66 * s * math.cos(a))
        out += line(x, y - 110 * s, e[0], e[1], stroke='#9ab050', sw=2 * s)
        for t in (0.55, 1.0):
            out += cyath(x + (e[0] - x) * t, y - 110 * s + (e[1] - y + 110 * s) * t, 17 * s)
    return out


def lletera():
    cut = line(104, 290, 104, 170, stroke='#b86a5a', sw=20) + ellipse(104, 170, 10, 4, 0, fill='#fdfdf8', stroke=INK, sw=1)
    for (dx, dy, r) in ((0, -4, 8), (12, 8, 6), (15, 26, 7), (13, 50, 5)):
        cut += ellipse(104 + dx, 172 + dy, r, r * 1.2, 0, fill='#ffffff', stroke='#a8a49a', sw=1)
    cut += T(110, 'LECHE BLANCA', 12, 104, True, DANG)
    cut += path('M176 196 Q216 156 258 196 Q216 230 176 196Z', fill='#fdf4f0', stroke=INK, sw=1.3) + circle(217, 196, 16, fill='#7a9a6a', stroke=INK, sw=1) + circle(217, 196, 7, fill='#1a1a1a', stroke='none') + ''.join(curve([(190 + k * 9, 178 + k), (192 + k * 11, 190)], '#d84a3a', 1) for k in range(5)) + T(250, 'en el OJO:', 11, 217, True, DANG) + T(264, 'agua y urgencias', 10.5, 217, True, DANG)
    fr = ''.join(circle(150 + 26 * math.sin(a), 160 - 26 * math.cos(a), 25, fill='#a8c060', stroke=INK, sw=1) for a in (0, 2.09, 4.19)) + T(224, '3 bolitas juntas') + T(244, 'estallan y lanzan la semilla', 10)
    return pack(
        hoja=(leaf(92, 240, -0.06, 1.7, 74, 22, 'obovada', color='#6aa84a', pairs=4, petiole=8) + leaf(214, 262, 0.05, 1.7, 100, 9, 'lineal', color='#8aa8a0', pairs=4, petiole=2) + T(284, 'de huerto', 10.5, 92) + T(284, 'de monte', 10.5, 214), 'Hoja', 'Muchas formas', 'En las de huerto, pequeñas y ovaladas; en la grande del monte, largas y gris azuladas.'),
        flor=(cyath(150, 180, 78, True) + T(276, 'copitas verde amarillentas'), 'Flor', 'Copitas', 'Flores en copitas verde amarillentas dentro de dos hojas unidas. En E. characias, el centro es casi negro.'),
        tallo=(cut, 'La prueba', 'Leche blanca', 'Al cortar cualquier parte sale leche blanca espesa. Guantes y gafas.'),
        raiz=(root_panel('fibrosa', '#d8c8a0', base=shoot_base(150, 110, '#b86a5a', 45), L=80), 'Raíz', 'Fina', 'En las anuales, raíz fina que se arranca bien; hazlo con guantes.'),
        fruto=(fr, 'Fruto', 'De tres en tres', 'Cápsula de tres bolitas que estalla al secarse.'),
        evitar=(ev(purslane_mat(150, 260, 1.0), 'CARNOSA; jugo transparente', 'Verdolaga', 'Portulaca oleracea', petty_spurge(150, 285, 1.0), 'suelta LECHE blanca', 'Lechetrezna', 'Euphorbia: quema', 'Qué evitar: hierbas con leche'),
                ['Rompe un tallo antes de echar nada a la ensalada: si sale leche blanca, fuera.', 'Leche en el OJO: 15–30 minutos de agua y a URGENCIAS, aunque mejore. Tragada: 91 562 04 20.']))


# ------------------------------------------------------------ NAP DEL DIABLE
def tubers(x, y, s=1, cut=False):
    out = ''
    for k in range(6):
        a = math.pi + (k - 2.5) * 0.4
        out += path(smooth(tf([(-7, 0), (-15, -34), (-14, -76), (0, -104), (14, -76), (15, -34), (7, 0)], x, y, a, s)), fill='#f0e8d0', stroke=INK, sw=1)
    if cut:
        for k in range(3):
            out += ellipse(x + (-30 + k * 30) * s, y + (52 + (k % 2) * 14) * s, 5 * s, 8 * s, 0, fill='#f0b010', stroke='#a87a08', sw=0.7)
    return out


def nap_diable():
    from p44 import celery_leaf
    wat = ''.join(curve([(14 + k * 46, 250 + r * 16), (28 + k * 46, 243 + r * 16), (42 + k * 46, 250 + r * 16), (58 + k * 46, 250 + r * 16)], '#6aa0c0', 2) for k in range(6) for r in range(3))
    hab = path('M12 236 L288 236 L288 288 L12 288Z', fill='#c8dfe8', stroke='none') + oenanthe(150, 262, 0.92) + wat
    fr = ''.join(ellipse(70 + k * 40, 160, 9, 21, 0, fill='#b8a068', stroke=INK, sw=1) + line(70 + k * 40, 142, 70 + k * 40, 178, stroke='#7a6438', sw=1) + line(67 + k * 40, 139, 63 + k * 40, 122, stroke='#7a6438', sw=1.4) + line(73 + k * 40, 139, 77 + k * 40, 122, stroke='#7a6438', sw=1.4) for k in range(5)) + T(214, 'cilíndricos, con dos CUERNECITOS')
    return pack(
        hoja=(parsley_leaf(150, 266, 0, 1.55, 118, '#4a8a3a') + T(290, 'huele BIEN: el olor no avisa', 10.5, 150, True, DANG), 'Hoja', 'Como apio gigante', 'Hojas brillantes divididas en trozos anchos, como apio o perejil gigante. Huelen bien: no te fíes.'),
        flor=(line(150, 290, 150, 180, stroke='#8aa060', sw=5) + umbel(150, 180, 100, 15, '#ffffff', 8, 2.4), 'Flor', 'Sombrillas blancas', 'Sombrillas grandes de florecitas blancas, de abril a julio.'),
        tallo=(hab, 'Dónde vive', 'Con los pies en el agua', 'Siempre en arroyos, acequias y suelos encharcados. Tallo hueco, con surcos, de hasta metro y medio.'),
        raiz=(tubers(150, 96, 1.25, True) + T(262, 'jugo AMARILLO azafrán', 11, 150, True, DANG) + T(284, 'un trozo puede MATAR', 11, 150, True, DANG), 'Raíz', 'Racimo de nabos', 'Racimo de 5 a 10 nabos blancos y gordos. Al cortarlos sale un jugo que se vuelve amarillo. Es lo más tóxico.'),
        fruto=(fr, 'Fruto', 'Con dos cuernecitos', 'Frutos cilíndricos con surcos y dos cuernecitos arriba.'),
        evitar=(ev(parsnip_plant(150, 160, 0.72), 'UNA raíz; de huerto seco', 'Chirivía', 'comprada o sembrada', oenanthe(150, 268, 0.82), 'RACIMO; en el agua', 'Nabo del diablo', 'Oenanthe: MORTAL', 'Qué evitar: nabo del diablo'),
                ['No comas NINGUNA raíz ni hoja de umbelífera que crezca en el agua, aunque huela a apio.', '112 YA aunque no haya síntomas, y di «enante». No provoques el vómito: puede convulsionar de golpe.']))


SPECS = {'seneci': seneci, 'lletera': lletera, 'nap-diable': nap_diable}
