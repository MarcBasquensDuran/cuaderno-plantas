from h6 import *
from p34 import mint_plant


def aq_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 80, 27, 'ovada', 'aserrado', teeth=9, tooth=2.6, color='#4f8a4a', pairs=5, petiole=12, hairs=True, sw=0.9)


def aq_ball(x, y, r=20):
    out = circle(x, y, r * 0.8, fill='#9a7ab8', stroke=INK, sw=0.7)
    for k in range(34):
        a = k * 2.39996
        rr = r * math.sqrt((k + 0.5) / 34)
        out += mini_flower(x + rr * math.cos(a), y + rr * math.sin(a), max(2.4, r * 0.2), '#c8a8e4', '#7a4a9a', 4)
    return out


def aq_plant(x, y, s=1):
    out = ''
    for (dx, h) in ((-40, 135), (2, 180), (42, 128)):
        out += curve([(x, y), (x + dx * 0.5 * s, y - h * 0.5 * s), (x + dx * s, y - h * s)], '#9a4a5a', 2.8 * s)
        for k in range(4):
            t = 0.2 + k * 0.2
            for sd in (-1, 1):
                out += aq_leaf(x + dx * t ** 1.1 * s, y - h * t * s, sd * 1.0, (0.44 - 0.05 * k) * s)
        out += aq_ball(x + dx * s, y - (h + 8) * s, 15 * s)
    return out


def water(y=250):
    return path(poly([(12, y), (288, y), (288, 288), (12, 288)]), fill='#cfe4ee', stroke='none') + ''.join(path(smooth([(20 + k * 44, y + 8 + (k % 2) * 14), (34 + k * 44, y + 4 + (k % 2) * 14), (48 + k * 44, y + 8 + (k % 2) * 14)], False), stroke='#7aa8c0', sw=1.1) for k in range(6))


def fluke(x, y, s=1):
    return path(smooth(tf([(0, -44), (9, -36), (24, -22), (26, 6), (10, 36), (0, 44), (-10, 36), (-26, 6), (-24, -22), (-9, -36)], x, y, 0.5, s)), fill='#c8a07a', stroke=INK, sw=1.2) + ''.join(line(*at((0, -24 + k * 11), x, y, 0.5, s), *at((sd * 17, -18 + k * 11), x, y, 0.5, s), stroke='#8a5a3a', sw=1) for k in range(5) for sd in (-1, 1))


def menta_aigua():
    danger = aq_leaf(96, 230, -0.15, 1.6) + ''.join(circle(xx, yy, 3.4, fill='#f4f0d0', stroke=DANG, sw=1.3) for (xx, yy) in ((82, 170), (104, 152), (98, 198), (74, 194), (116, 180))) + fluke(214, 160, 1.0) + T(228, 'gusano de la DUELA', 10.5, 214) + T(262, 'lavar NO basta', 11, 150, True, DANG) + T(280, 'hervir, SÍ', 11, 150, True, OK)
    return pack(
        hoja=(aq_leaf(100, 240, -0.1, 1.75) + aq_leaf(204, 240, 0.1, 1.75) + T(284, 'ovalada, dentada; huele a MENTA', 10.5), 'Hoja', 'Huele a menta', 'Hojas ovaladas y dentadas, de dos en dos, con olor fuerte a menta.'),
        flor=(line(150, 292, 150, 210, stroke='#9a4a5a', sw=6) + aq_ball(150, 156, 62) + T(82, 'una BOLA en la punta', 10.5), 'Flor', 'En bola', 'Flores lila en una bola en la punta del tallo.'),
        tallo=stem('cuadrado', '#9a4a5a', 'opuestas', 'a menudo ROJO', False, 'Tallo', 'Cuadrado', 'Tallo cuadrado, a menudo rojizo. La cicuta lo tiene redondo.', hairs=True),
        raiz=(water(236) + aq_plant(150, 250, 0.9), 'Dónde vive', 'Con los pies en el agua', 'Orillas, acequias y fuentes. Ahí viven también la cicuta y el nabo del diablo.'),
        fruto=(danger, 'Peligro', 'Nunca cruda', 'Puede llevar larvas de duela, un gusano del hígado. Lavarla no basta: hiérvela.'),
        evitar=(ev(aq_plant(150, 288, 0.98), 'BOLA en la punta', 'Menta de agua', 'siempre hervida', mint_plant(150, 285, 1.0, True), 'hojas diminutas; PISOS', 'Poleo', 'tóxico en cantidad', 'Qué evitar: poleo en exceso'),
                ['Coge tallo a tallo y huele cada uno: entre las mentas puede haber cicuta.', 'Fiebre y dolor en el costado derecho semanas después de comer planta de orilla cruda: al médico.']))


def cat_leaf(x, y, a, s, L=200, W=6):
    p = [(-W, 0), (-W, -L * 0.8), (0, -L), (W, -L * 0.8), (W, 0)]
    return path(smooth(tf(p, x, y, a, s), k=0.25), fill='#7aa860', stroke=INK, sw=0.9)


def puro(x, y, s=1):
    out = line(x, y + 60 * s, x, y - 74 * s, stroke='#9aa860', sw=3 * s)
    out += path(smooth(tf([(-10, 28), (-11, -20), (0, -30), (11, -20), (10, 28), (0, 34)], x, y, 0, s), k=0.35), fill='#6a3a1e', stroke=INK, sw=1)
    return out + path(smooth(tf([(-4, -31), (-5, -60), (0, -74), (5, -60), (4, -31)], x, y, 0, s)), fill='#d8b83a', stroke=INK, sw=0.8)


def cat_plant(x, y, s=1):
    out = ''.join(cat_leaf(x + (k - 2.5) * 5 * s, y, (k - 2.5) * 0.115, s, 205 - abs(k - 2.5) * 14, 5.4) for k in range(6))
    return out + puro(x - 18 * s, y - 128 * s, 0.85 * s) + puro(x + 24 * s, y - 118 * s, 0.85 * s)


def iris_fan(x, y, s=1, flower=True):
    out = ''
    for k in range(6):
        a = (k - 2.5) * 0.2
        L = 170 - abs(k - 2.5) * 16
        out += path(smooth(tf([(-8, 0), (-10, -L * 0.6), (0, -L), (10, -L * 0.6), (8, 0)], x + (k - 2.5) * 9 * s, y, a, s), k=0.35), fill='#6a9a68', stroke=INK, sw=0.9) + line(x + (k - 2.5) * 9 * s, y, *at((0, -L * 0.9), x + (k - 2.5) * 9 * s, y, a, s), stroke='#3a6a3a', sw=2 * s)
    if flower:
        out += line(x, y, x, y - 178 * s, stroke='#6a8a4a', sw=3 * s) + iris_flower(x, y - 188 * s, 0.5 * s)
    return out


def iris_flower(x, y, s=1):
    out = ''
    for a in (2.0, -2.0, math.pi):
        out += path(smooth(tf([(-6, 0), (-13, -26), (-27, -52), (-18, -74), (0, -80), (18, -74), (27, -52), (13, -26), (6, 0)], x, y, a, s)), fill='#f8dc30', stroke=INK, sw=0.9)
        out += path(smooth(tf([(-8, -26), (-10, -40), (0, -50), (10, -40), (8, -26)], x, y, a, s), False), stroke='#8a5a20', sw=1.5 * s)
    for a in (0, 1.05, -1.05):
        out += path(smooth(tf([(-4, 0), (-8, -20), (-9, -40), (0, -46), (9, -40), (8, -20), (4, 0)], x, y, a, s)), fill='#fbe870', stroke=INK, sw=0.8)
    return out


def boga():
    base_r = ellipse(94, 190, 40, 40, 0, fill='#e8f0d0', stroke=INK, sw=1.4) + ''.join(ellipse(94, 190, 40 - k * 8, 40 - k * 8, 0, stroke='#7aa860', sw=1.4) for k in range(1, 5)) + T(256, 'base REDONDA', 10.5, 94, True, OK)
    base_f = ellipse(214, 190, 54, 15, 0, fill='#dcecd0', stroke=INK, sw=1.4) + ''.join(line(170 + k * 14, 184 + abs(k - 3) * 0.4, 170 + k * 14, 197, stroke='#6a9a68', sw=1.6) for k in range(7)) + T(256, 'PLANA: lirio, TÓXICO', 10.5, 214, True, DANG)
    chair = line(104, 90, 104, 270, stroke='#8a5a34', sw=7) + line(196, 90, 196, 270, stroke='#8a5a34', sw=7) + line(104, 110, 196, 110, stroke='#8a5a34', sw=6) + line(104, 140, 196, 140, stroke='#8a5a34', sw=6) + path(poly([(96, 180), (204, 180), (218, 210), (82, 210)]), fill='#d8c88a', stroke=INK, sw=1.2) + ''.join(line(100 + k * 11, 181, 88 + k * 13.6, 209, stroke='#a8945a', sw=1.2) for k in range(10)) + line(84, 210, 84, 278, stroke='#8a5a34', sw=7) + line(216, 210, 216, 278, stroke='#8a5a34', sw=7)
    return pack(
        hoja=(''.join(cat_leaf(110 + k * 27, 282, (k - 1.5) * 0.06, 1.0, 205, 9) for k in range(4)), 'Hoja', 'Cintas de 1–3 m', 'Hojas como cintas, muy largas, esponjosas por dentro y sin nervio en relieve.'),
        flor=(puro(150, 190, 1.45) + T(120, 'POLEN', 10.5, 214) + T(196, 'PURO', 11.5, 214, True), 'Flor', 'El puro', 'Un puro marrón de terciopelo con una espiga de polen encima. Es la seña segura.'),
        tallo=(base_r + base_f + T(118, 'corta el brote y MIRA la base', 10.5), 'Brote', 'La prueba de la base', 'La base de la enea es redonda. La del lirio amarillo, tóxico, es plana como un abanico.'),
        raiz=(root_panel('rizoma', '#c8a878', W=16, base=cat_plant(150, 130, 0.36), labels=((150, 142, 206, 256, 'guarda METALES'),)), 'Raíz', 'Guarda metales', 'Rizoma grueso que acumula plomo, cadmio y otros metales del agua sucia.'),
        fruto=(chair, 'Uso', 'Asientos de enea', 'Las hojas secas, retorcidas y mojadas, hacen asientos de silla y cestas.'),
        evitar=(ev(cat_plant(150, 290, 1.0), 'PURO; base REDONDA', 'Enea', 'agua limpia y hervida', iris_fan(150, 290, 1.0), 'ABANICO plano; flor amarilla', 'Lirio amarillo', 'TÓXICO', 'Qué evitar: lirio amarillo, tóxico', left_warn=True),
                ['Sin el puro a la vista, no cojas brotes de orilla.', 'Nunca de desagües, carreteras o campos tratados. Vómitos fuertes: 91 562 04 20.']))


def lliri_groc():
    sword = path(smooth(tf([(-15, 0), (-18, -130), (0, -205), (18, -130), (15, 0)], 150, 280, 0, 1), k=0.35), fill='#6a9a68', stroke=INK, sw=1.2) + line(150, 280, 150, 92, stroke='#3a6a3a', sw=5) + callout(152, 170, 210, 150, 'nervio en RELIEVE', 'start')
    pod = path(smooth([(96, 90), (116, 96), (124, 160), (112, 226), (96, 236), (80, 226), (68, 160), (76, 96)]), fill='#8aa850', stroke=INK, sw=1.2) + line(96, 92, 96, 234, stroke='#5a7a34', sw=1.4) + ''.join(ellipse(190 + (k % 3) * 32, 130 + (k // 3) * 34, 13, 11, 0, fill='#a86a34', stroke=INK, sw=0.9) for k in range(9))
    return pack(
        hoja=(sword, 'Hoja', 'Como una espada', 'Hojas como espadas, con un nervio en relieve, en abanico plano.'),
        flor=(iris_flower(150, 164, 1.35) + T(290, 'flor de LIRIO, amarilla', 10.5), 'Flor', 'Amarilla, de lirio', 'Flor amarilla grande con tres pétalos que caen, de abril a junio.'),
        tallo=(water(258) + iris_fan(150, 270, 1.02), 'Planta', 'Abanico en la orilla', 'Mata de 50 a 150 cm en orillas y estanques.'),
        raiz=(root_panel('rizoma', '#a86a5a', W=20, base=iris_fan(150, 130, 0.36, False), labels=((150, 142, 206, 256, 'la más TÓXICA'),)), 'Raíz', 'Lo más tóxico', 'Rizoma grueso, rosado por dentro. Comerlo da vómitos y diarrea fuertes.'),
        fruto=(pod + T(262, 'vaina de tres lados y semillas como MONEDAS', 10), 'Fruto', 'Vaina de tres lados', 'Vaina verde con semillas pardas y planas, que flotan.'),
        evitar=(ev(iris_fan(150, 290, 1.0), 'ABANICO plano; nervio', 'Lirio amarillo', 'TÓXICO', cat_plant(150, 290, 1.0), 'PURO; base redonda', 'Enea', 'la de las sillas', 'No lo confundas', False, True, True),
                ['El error típico: comer su brote o su rizoma creyéndolo de enea.', 'Ha comido un trozo: 91 562 04 20. Vómitos con sangre o desmayo: 112.']))


SPECS = {'menta-aigua': menta_aigua, 'boga': boga, 'lliri-groc': lliri_groc}
