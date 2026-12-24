from h6 import *
from p39 import bean_trifol, bean_plant


def pois(body_, s=1):
    return body_


def fes_seed(x, y, s=1, a=0):
    out = path(smooth(tf([(-24, 0), (-18, -14), (0, -17), (18, -14), (24, 0), (17, 13), (0, 11), (-17, 13)], x, y, a, s)), fill='#f6eed8', stroke=INK, sw=1.1)
    return out + ellipse(*at((0, 7), x, y, a, s), 9.5 * s, 6.5 * s, a, fill='#1e1a1e', stroke='none') + ellipse(*at((0, 8), x, y, a, s), 3.6 * s, 1.8 * s, a, fill='#ffffff', stroke='none')


def abrus_seed(x, y, s=1, a=0):
    out = ellipse(x, y, 17 * s, 20 * s, a, fill='#e02020', stroke=INK, sw=1.1)
    return out + path(smooth(tf([(-15, 7), (-8, 3), (0, 5), (8, 3), (15, 7), (9, 17), (0, 20), (-9, 17)], x, y, a, s)), fill='#1a1416', stroke='none') + ellipse(*at((-6, -9), x, y, a, s), 3 * s, 4.6 * s, a, fill='#ffb0a8', stroke='none')


def long_pod(x, y, s=1, a=0, L=150, col='#7aa84a', W=5, hairy=False):
    out = path(smooth(tf([(-3, 0), (-W, L * 0.15), (-W, L * 0.85), (0, L), (W, L * 0.85), (W, L * 0.15), (3, 0)], x, y, a, s)), fill=col, stroke=INK, sw=0.9)
    for k in range(int(L / 12) - 1):
        out += ellipse(*at((0, 12 + k * 12), x, y, a, s), W * 0.6 * s, 4 * s, a, fill=light(col, 0.22), stroke='none')
    if hairy:
        for k in range(int(L / 7)):
            for sd in (-1, 1):
                out += line(*at((sd * W, 5 + k * 7), x, y, a, s), *at((sd * (W + 4), 3 + k * 7), x, y, a, s), stroke='#8a7a5a', sw=0.7)
    return out


def bean_fl(x, y, s=1, col='#e8dcf0', a=0):
    return pea_flower(x, y, s, col, a)


def fes_plant(x, y, s=1):
    out = curve([(x, y), (x + 4 * s, y - 90 * s), (x, y - 170 * s)], '#7a9a4a', 4 * s)
    for (h, a) in ((44, -1.05), (72, 1.05), (108, -0.85), (134, 0.85), (166, 0)):
        out += bean_trifol(x, y - h * s, a, 0.5 * s, '#4f8a42')
    for (h, sd) in ((90, 1), (122, -1)):
        out += line(x, y - h * s, x + sd * 40 * s, y - (h + 44) * s, stroke='#7a9a4a', sw=2 * s)
        out += long_pod(x + sd * 40 * s, y - (h + 44) * s, 0.72 * s, sd * -0.25, 120) + long_pod(x + sd * 40 * s, y - (h + 44) * s, 0.72 * s, sd * -0.55, 112)
    return out


def bracelet(x, y, s=1):
    out = circle(x, y, 60 * s, stroke='#6a4a2a', sw=2)
    return out + ''.join(abrus_seed(x + 60 * s * math.cos(k * 0.5236), y + 60 * s * math.sin(k * 0.5236), 0.72 * s, k * 0.5236 + 1.57) for k in range(12))


def fesolet():
    plate = ellipse(150, 196, 104, 40, 0, fill='#ffffff', stroke=INK, sw=1.3) + ellipse(150, 192, 82, 28, 0, fill='#f0e8d4', stroke='none') + ''.join(fes_seed(92 + (k % 6) * 23, 178 + (k // 6) * 14, 0.42, k) for k in range(12)) + path(smooth([(96, 150), (126, 128), (176, 128), (208, 152), (198, 166), (170, 148), (130, 148), (106, 166)]), fill='#b8604a', stroke=INK, sw=1.2) + T(262, 'con butifarra', 11.5, 150, True) + T(282, 'remojo de 4–8 h y 40 min', 10.5)
    return pack(
        hoja=(bean_trifol(150, 214, 0, 1.2, '#4f8a42', 50), 'Hoja', 'Tres folíolos lisos', 'Hojas de tres folíolos lisos y brillantes.'),
        flor=(line(150, 292, 150, 180, stroke='#7a9a4a', sw=5) + pea_flower(150, 176, 3.6, '#d8c8ec', 0), 'Flor', 'Blanca o lila', 'Flores blancas o lila, que se abren por la mañana.'),
        tallo=(fes_plant(150, 288, 1.05), 'Planta', 'Aguanta la sequía', 'Mata o enredadera que aguanta el calor y la sequía.'),
        raiz=(plate, 'En la cocina', 'Del Empordà', 'Clásico con butifarra. Remojo de 4 a 8 horas y 40 minutos de cocción.'),
        fruto=(long_pod(60, 74, 1.35, -0.1, 146) + fes_seed(176, 122, 1.9) + fes_seed(222, 190, 1.9, 0.5) + fes_seed(150, 216, 1.9, -0.4) + T(284, 'OJO NEGRO en semilla crema', 11, 180, True), 'Fruto', 'Ojo negro', 'Vaina fina y larga con semillas crema de ojo negro.'),
        evitar=(ev(fes_seed(150, 160, 2.7), 'CREMA con ojo negro', 'Carilla', 'se come cocida', bracelet(150, 164, 1.0), 'ROJA con ojo negro', 'Regaliz americano', 'MORTAL: pulseras', 'Qué evitar: semillas de pulsera'),
                ['Las semillas rojas y negras de pulseras y collares matan si se mastican. No las tengas con niños.', 'Ha masticado una: 112 ya.']))


def mun_seed(x, y, s=1, a=0):
    return ellipse(x, y, 13 * s, 11 * s, a, fill='#7a9a34', stroke=INK, sw=1) + ellipse(*at((0, -4), x, y, a, s), 6 * s, 1.8 * s, a, fill='#f8f8ec', stroke='none')


def sprout(x, y, s=1, a=0):
    out = path(smooth(tf([(0, 0), (4, 34), (-4, 72), (2, 104), (-2, 128)], x, y, a, s), False), stroke=INK, sw=8 * s) + path(smooth(tf([(0, 0), (4, 34), (-4, 72), (2, 104), (-2, 128)], x, y, a, s), False), stroke='#fbfaf0', sw=6 * s)
    return out + ellipse(*at((-5, -3), x, y, a, s), 6 * s, 9 * s, a - 0.4, fill='#e8e088', stroke=INK, sw=0.8) + ellipse(*at((5, -3), x, y, a, s), 6 * s, 9 * s, a + 0.4, fill='#f0e8a0', stroke=INK, sw=0.8)


def mun_plant(x, y, s=1):
    out = line(x, y, x, y - 140 * s, stroke='#8aa84a', sw=4 * s)
    for (h, a) in ((34, -1.05), (56, 1.05), (88, -0.85), (110, 0.85), (138, 0)):
        out += bean_trifol(x, y - h * s, a, 0.48 * s, '#6a9a4a')
    for (h, sd) in ((74, 1), (98, -1)):
        px, py = x + sd * 34 * s, y - (h + 16) * s
        out += line(x, y - h * s, px, py, stroke='#8aa84a', sw=2 * s)
        for da in (-0.5, 0, 0.5):
            out += long_pod(px, py, 0.62 * s, da, 74, '#2e2620', 4, True)
    return out


def bowl(x, y, s=1, steam=False):
    out = path(smooth([(x - 62 * s, y), (x - 50 * s, y + 36 * s), (x - 22 * s, y + 52 * s), (x + 22 * s, y + 52 * s), (x + 50 * s, y + 36 * s), (x + 62 * s, y)]), fill='#8ab0c8', stroke=INK, sw=1.2)
    out = ''.join(sprout(x + (k - 4) * 12 * s, y - (16 + (k % 3) * 9) * s, 0.36 * s, (k - 4) * 0.16) for k in range(9)) + out
    if steam:
        out += ''.join(curve([(x + (k - 1) * 26 * s, y - 46 * s), (x + (k - 1) * 26 * s - 7, y - 64 * s), (x + (k - 1) * 26 * s + 5, y - 80 * s), (x + (k - 1) * 26 * s - 3, y - 98 * s)], '#a8a8a0', 2.4) for k in range(3))
    return out


def mungo():
    jar = path(poly([(96, 108), (204, 108), (204, 246), (96, 246)]), fill='#eaf4f8', stroke=INK, sw=1.4) + path(poly([(90, 92), (210, 92), (210, 110), (90, 110)]), fill='#f8f8f0', stroke=INK, sw=1.2) + ''.join(line(94 + k * 11, 94, 94 + k * 11, 108, stroke='#c8c8b8', sw=0.8) for k in range(11)) + ''.join(sprout(110 + (k % 7) * 14, 150 + (k // 7) * 44, 0.36, ((k * 7) % 5 - 2) * 0.25) for k in range(14)) + T(270, 'aclara 3 veces al día', 11, 150, True) + T(287, 'a los 4–5 días, a la nevera', 10.5)
    return pack(
        hoja=(bean_trifol(150, 214, 0, 1.2, '#6a9a4a', 50) + T(66, 'con pelitos', 10.5, 232), 'Hoja', 'De tres folíolos', 'Hojas de tres folíolos con pelitos.'),
        flor=(line(150, 292, 150, 180, stroke='#8aa84a', sw=5) + pea_flower(150, 176, 3.4, '#e0dc50', 0), 'Flor', 'Amarillo verdosa', 'Flores amarillo verdosas en ramillete.'),
        tallo=(mun_plant(150, 288, 1.15), 'Planta', 'Mata baja', 'Mata baja de 40 a 80 cm con vainas negras y peludas.'),
        raiz=(jar, 'En casa', 'Brotes en tarro', 'Remojo 8 horas y tarro boca abajo con gasa. Aclara tres veces al día.'),
        fruto=(long_pod(70, 84, 1.6, -0.12, 110, '#2e2620', 5, True) + mun_seed(170, 120, 1.7) + mun_seed(222, 150, 1.7, 0.6) + mun_seed(176, 186, 1.7, -0.5) + mun_seed(228, 214, 1.7) + T(284, 'semilla VERDE con rayita blanca', 10.5, 170), 'Fruto', 'Semilla verde', 'Vaina negra y fina con semillas verdes y pequeñas.'),
        evitar=(ev(bowl(150, 186, 1.0, True), 'cocinados 2 min, HUMEANDO', 'Brotes cocinados', 'así, sí', bowl(150, 186, 1.0) + line(84, 256, 216, 110, stroke=DANG, sw=8), 'CRUDOS', 'Brotes crudos', 'Salmonella y E. coli', 'Qué evitar: brotes crudos'),
                ['Embarazadas, niños pequeños, mayores y personas con defensas bajas: nunca crudos.', 'Diarrea con sangre, o un niño que orina poco: 112. Dudas: 91 562 04 20.']))


def pin_seed(x, y, s=1, a=0):
    out = path(smooth(tf([(-30, 0), (-24, -17), (0, -21), (24, -17), (30, 0), (20, 15), (0, 11), (-20, 15)], x, y, a, s)), fill='#c878b8', stroke=INK, sw=1.2)
    for (u, v, r1, r2) in ((-20, -4, 6, 4), (-8, -13, 7, 4), (8, -10, 6, 5), (20, -5, 5, 6), (-14, 6, 5, 3), (2, -2, 5, 3), (14, 6, 6, 3), (24, 3, 3, 3), (-25, 4, 3, 2)):
        out += ellipse(*at((u, v), x, y, a, s), r1 * s, r2 * s, a + 0.3, fill='#241a2a', stroke='none')
    return out + ellipse(*at((0, 10), x, y, a, s), 5 * s, 2 * s, a, fill='#f8f0e8', stroke=INK, sw=0.5)


def run_plant(x, y, s=1):
    out = line(x + 6 * s, y, x + 6 * s, y - 226 * s, stroke='#a8865a', sw=3.4 * s) + path(smooth([(x + (6 + 9 * math.sin(k * 0.9)) * s, y - k * 9 * s) for k in range(25)], False), stroke='#6a8a3a', sw=2.4 * s)
    for (h, a) in ((44, -1.05), (92, 1.05), (140, -1.0), (186, 0.9)):
        out += bean_trifol(x + 6 * s, y - h * s, a, 0.5 * s, '#4f8a3f')
    for (h, sd) in ((64, 1), (116, -1), (166, 1)):
        out += line(x + 6 * s, y - h * s, x + (6 + sd * 34) * s, y - (h + 34) * s, stroke='#6a8a3a', sw=1.8 * s)
        for k in range(4):
            out += pea_flower(x + (6 + sd * (18 + k * 7)) * s, y - (h + 14 + k * 9) * s, 0.5 * s, '#e8302a', sd * 0.6)
    return out + long_pod(x + 40 * s, y - 128 * s, 0.6 * s, -0.1, 108, '#6a9a3a', 7) + long_pod(x - 30 * s, y - 96 * s, 0.6 * s, 0.1, 108, '#6a9a3a', 7)


def mongeta_pintada():
    boil = path('M80 170 L88 244 Q90 256 102 256 L198 256 Q210 256 212 244 L220 170Z', fill='#c8ccd0', stroke=INK, sw=1.3) + ellipse(150, 170, 70, 14, 0, fill='#e4d8c8', stroke=INK, sw=1.1) + ''.join(pin_seed(114 + k * 36, 168, 0.42, k) for k in range(3)) + ''.join(circle(104 + k * 18, 160 - (k % 2) * 8, 5 + k % 3, stroke='#8aa8c0', sw=1.4) for k in range(6)) + ''.join(curve([(120 + k * 30, 140), (114 + k * 30, 124), (122 + k * 30, 110), (116 + k * 30, 96)], '#b8b8b0', 2) for k in range(3)) + T(74, '30 minutos a BORBOTONES', 12, 150, True, DANG) + T(278, 'antes de la olla lenta', 11, 150, True)
    return pack(
        hoja=(bean_trifol(150, 214, 0, 1.25, '#4f8a3f', 50), 'Hoja', 'De tres folíolos', 'Hojas grandes de tres folíolos en punta.'),
        flor=(line(150, 292, 150, 76, stroke='#6a8a3a', sw=4) + ''.join(pea_flower(150 + (-1) ** k * 22, 262 - k * 25, 1.5, '#e8302a', (-1) ** k * 0.6) for k in range(8)), 'Flor', 'Rojo vivo', 'Racimos de flores rojo vivo, que atraen a abejorros.'),
        tallo=(run_plant(150, 290, 1.05), 'Planta', 'De 3 a 4 m', 'Enredadera de 3 a 4 metros, para cañas altas.'),
        raiz=(boil, 'Cómo se cuece', 'Primero, a borbotones', 'Hierve 30 minutos a borbotones. La olla lenta sola no quita el tóxico.'),
        fruto=(long_pod(62, 74, 1.5, -0.08, 136, '#6a9a3a', 8) + pin_seed(180, 116, 1.45) + pin_seed(214, 174, 1.45, 0.4) + pin_seed(170, 226, 1.45, -0.3) + T(286, 'morada con manchas', 10.5, 186), 'Fruto', 'Semilla pintada', 'Vaina grande y áspera con semillas moradas y manchas negras.'),
        evitar=(ev(pin_seed(150, 150, 2.1) + T(222, 'remojo 12 h', 13) + T(242, '30 min fuerte + 1–2 h', 13), 'bien HERVIDA', 'Cocida', 'como los judiones', pin_seed(150, 150, 2.1) + line(82, 212, 218, 88, stroke=DANG, sw=8) + T(236, 'ni poco hecha', 13), 'CRUDA', 'Cruda', 'TÓXICA', 'Qué evitar: judía cruda'),
                ['Los niños juegan con sus semillas de colores: guárdalas.', 'Ha comido semillas crudas: 91 562 04 20 ya. Vómitos que no paran o mucha debilidad: 112.']))


SPECS = {'fesolet': fesolet, 'mungo': mungo, 'mongeta-pintada': mongeta_pintada}
