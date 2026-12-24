from h6 import *
from p61 import holly_twig
from p101 import nar_bulb
from p103 import hel_leaf, hel_plant


def vis_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 62, 12, 'obovada', 'entero', color='#9ab058', vein='paralela', pairs=1, petiole=0, sw=0.9)


def vis_fork(x, y, a, s, depth, berries=True):
    e = at((0, -34), x, y, a, s)
    out = line(x, y, *e, stroke='#8aa050', sw=(1.4 + depth) * s) + circle(*e, (1.6 + depth * 0.7) * s, fill='#8aa050', stroke='none')
    if depth == 0:
        out += vis_leaf(e[0], e[1], a - 0.5, 0.55 * s) + vis_leaf(e[0], e[1], a + 0.5, 0.55 * s)
        if berries:
            for (dx, dy) in ((-3, -2), (4, -4)):
                q = at((dx, dy), e[0], e[1], a, s)
                out += circle(q[0], q[1], 4.6 * s, fill='#fcfcf2', stroke=INK, sw=0.7)
        return out
    return out + vis_fork(e[0], e[1], a - 0.55, s * 0.9, depth - 1, berries) + vis_fork(e[0], e[1], a + 0.55, s * 0.9, depth - 1, berries)


def vesc():
    ball = path(smooth([(30, 212), (120, 186), (200, 194), (284, 164)], False), stroke='#8a7050', sw=15) + ''.join(vis_fork(150, 188, k * 0.785, 0.78, 1, False) for k in range(8))
    berry = circle(150, 164, 60, fill='#fbfbf0', stroke=INK, sw=1.4) + ellipse(130, 142, 12, 17, 0.6, fill='#ffffff', stroke='none') + ellipse(152, 170, 18, 24, 0, fill='#dfe4c0', stroke='#a8b080', sw=1) + path(smooth([(196, 204), (222, 226), (244, 252)], False), stroke='#dfe4c8', sw=6)
    house = line(20, 78, 280, 78, stroke='#8a7050', sw=9) + line(150, 78, 150, 104, stroke='#c03028', sw=4) + f'<g transform="translate(0 {f(212)}) scale(1 -1)">' + vis_fork(150, 106, 0, 0.8, 2) + '</g>'
    return pack(
        hoja=(line(150, 288, 150, 236, stroke='#8aa050', sw=8) + vis_leaf(150, 238, -0.62, 2.1) + vis_leaf(150, 238, 0.62, 2.1) + T(74, 'de DOS en dos, como hélice', 10.5), 'Hoja', 'Como una hélice', 'Hojas gruesas, verde amarillento, de dos en dos.'),
        flor=(line(150, 288, 150, 210, stroke='#8aa050', sw=8) + ''.join(radial_flower(150 + dx, 196 - dy, 20, 4, '#d8dc80', 'punta', center='#b8b050', cr=5) for (dx, dy) in ((-26, 0), (26, 0), (0, 24))) + T(262, 'casi no se ve', 10.5, 226), 'Flor', 'Casi invisible', 'Florecitas amarillentas entre las hojas, a final de invierno.'),
        tallo=(ball + T(74, 'bola VERDE en invierno', 10.5), 'Planta', 'Bola en la rama', 'Bola verde que vive sobre la rama de un árbol, también en invierno.'),
        raiz=(house + T(236, 'cuélgalo ALTO', 12, 150, True) + T(256, 'y barre las bayas que caigan', 10.5), 'En casa', 'Bien alto', 'Cuélgalo donde no lleguen niños ni mascotas y barre las bayas caídas.'),
        fruto=(berry + T(284, 'baya BLANCA y pegajosa: atraganta', 10.5, 150, True, DANG), 'Fruto', 'Baya blanca', 'Baya blanca y muy pegajosa. Un niño se puede atragantar con ella.'),
        evitar=(ev(vis_fork(150, 288, 0, 1.12, 2), 'bayas BLANCAS', 'Muérdago', 'TÓXICO', holly_twig(150, 285, 1.0), 'bayas ROJAS; pinchos', 'Acebo', 'TÓXICO también', 'Dos adornos tóxicos', True, False, True),
                ['No cura el cáncer: no dejes nunca un tratamiento por él.', 'Niño con bayas u hojas: 91 562 04 20. Se ahoga, pulso lento o mucho sueño: 112.']))


def ros_nad(x, y, r=50, col='#ffffff'):
    out = radial_flower(x, y, r, 5, col, 'ancho', center='#c8d890', cr=r * 0.12, sw=1)
    for k in range(30):
        a = k * 2.39996
        rr = r * (0.18 + 0.22 * ((k * 7) % 10) / 10)
        ex, ey = x + rr * math.cos(a), y + rr * math.sin(a)
        out += line(x, y, ex, ey, stroke='#d8dca0', sw=0.7) + circle(ex, ey, max(1.2, r * 0.045), fill='#f0c830', stroke='#8a6a10', sw=0.3)
    return out


def nad_plant(x, y, s=1):
    out = ''
    for a in (-1.15, 1.15, -0.55, 0.55):
        b = at((0, -52), x, y, a, s)
        out += hel_leaf(b[0], b[1], a, 0.6 * s)
    for (dx, h) in ((-36, 130), (4, 165), (42, 126)):
        out += curve([(x, y), (x + dx * 0.4 * s, y - h * 0.5 * s), (x + dx * s, y - h * s)], '#b88a7a', 4 * s) + ros_nad(x + dx * s, y - h * s, 25 * s)
    return out


def hellebor_nadal():
    return pack(
        hoja=(hel_leaf(150, 214, 0, 1.12) + T(290, 'de 7–9 dedos, dura y oscura', 10.5), 'Hoja', 'Dedos duros', 'Hojas oscuras y duras, abiertas en 7 a 9 dedos, todo el año.'),
        flor=(line(150, 292, 150, 180, stroke='#b88a7a', sw=7) + ros_nad(150, 162, 80), 'Flor', 'Blanca en invierno', 'Flor blanca grande con muchos estambres amarillos, de diciembre a marzo.'),
        tallo=(nad_plant(150, 268, 1.0), 'Planta', 'Maceta de Navidad', 'Mata baja de 20 a 30 cm que florece en Navidad.'),
        raiz=(root_panel('fibrosa', '#1e1a18', L=120, base=nad_plant(150, 112, 0.36)) + ellipse(150, 124, 34, 14, 0, fill='#1e1a18', stroke=INK, sw=1) + T(284, 'NEGRA: lo más tóxico', 10.5, 150, True, DANG), 'Raíz', 'Negra', 'Raíz negra, lo más tóxico de la planta.'),
        fruto=(''.join(path(smooth(tf([(-13, 0), (-17, -34), (-6, -72), (2, -92), (6, -70), (14, -34), (12, 0)], 110 + k * 40, 236, (k - 1) * 0.28, 1)), fill='#a8c070', stroke=INK, sw=1.1) for k in range(3)) + T(268, 'vainas con semillas negras'), 'Fruto', 'Vainas en punta', 'Vainas hinchadas y en punta, con semillas negras.'),
        evitar=(ev(nad_plant(150, 286, 0.95), 'flor BLANCA', 'Rosa de Navidad', 'MUY TÓXICA', hel_plant(150, 286, 1.0), 'campanitas VERDES', 'Eléboro fétido', 'MUY TÓXICO', 'Dos eléboros tóxicos', True, False, True),
                ['No adornes con ella platos ni pasteles. Guantes para podar.', 'Ha comido un trozo: 91 562 04 20. Pulso raro o desmayo: 112.']))


def ama_flower(x, y, s=1, a=0, col='#d8242c'):
    out = ''
    for k in range(6):
        out += path(smooth(tf([(-4, 0), (-17, -30), (-15, -58), (0, -76), (15, -58), (17, -30), (4, 0)], x, y, a + k * 1.0472, s)), fill=(col, light(col, 0.14))[k % 2], stroke=INK, sw=1) + line(x, y, *at((0, -62), x, y, a + k * 1.0472, s), stroke='#f8d8c8', sw=2 * s)
    out += circle(x, y, 9 * s, fill='#8ab050', stroke='none')
    for k in range(6):
        e = at((4 * k - 10, 40 + (k % 2) * 6), x, y, 0, s)
        out += line(x, y, *e, stroke='#f8e0d8', sw=1.4 * s) + ellipse(*e, 2.2 * s, 4.4 * s, 0.4, fill='#f0d040', stroke=INK, sw=0.5)
    return out


def ama_plant(x, y, s=1):
    out = ''
    for a in (-0.55, -0.3, 0.55):
        out += leaf(x, y - 34 * s, a, s, 115, 11, 'lineal', color='#4f8f42', vein='paralela', pairs=1, petiole=0, sw=0.9)
    out += line(x + 5 * s, y - 36 * s, x + 5 * s, y - 158 * s, stroke='#8ab060', sw=10 * s)
    out += nar_bulb(x, y - 24 * s, 0.98 * s)
    return out + ama_flower(x - 24 * s, y - 170 * s, 0.52 * s) + ama_flower(x + 34 * s, y - 166 * s, 0.52 * s)


def pot(x, y, s=1):
    return path(poly([(x - 40 * s, y - 50 * s), (x + 40 * s, y - 50 * s), (x + 31 * s, y), (x - 31 * s, y)]), fill='#c87a50', stroke=INK, sw=1.2) + path(poly([(x - 45 * s, y - 60 * s), (x + 45 * s, y - 60 * s), (x + 45 * s, y - 47 * s), (x - 45 * s, y - 47 * s)]), fill='#d88a60', stroke=INK, sw=1.2)


def onion(x, y, s=1):
    out = path(smooth([(x, y - 60 * s), (x - 9 * s, y - 38 * s), (x - 40 * s, y - 14 * s), (x - 40 * s, y + 18 * s), (x - 14 * s, y + 38 * s), (x + 14 * s, y + 38 * s), (x + 40 * s, y + 18 * s), (x + 40 * s, y - 14 * s), (x + 9 * s, y - 38 * s)]), fill='#d89a50', stroke=INK, sw=1.2)
    for k in (-26, -12, 0, 12, 26):
        out += curve([(x + k * 0.15 * s, y - 42 * s), (x + k * s, y), (x + k * 0.4 * s, y + 36 * s)], '#a86a28', 1.1)
    return out + ''.join(line(x + k * 3 * s, y + 37 * s, x + k * 6 * s, y + 52 * s, stroke='#c8b088', sw=1) for k in range(-3, 4))


def amaryllis():
    return pack(
        hoja=(''.join(leaf(150, 272, a, 1.35, 135, 14, 'lineal', color='#4f8f42', vein='paralela', pairs=2, petiole=0) for a in (-0.5, 0, 0.5)) + T(290, 'cintas anchas', 10.5), 'Hoja', 'Cintas anchas', 'Hojas como cintas anchas, que salen después de la flor o con ella.'),
        flor=(ama_flower(150, 164, 1.12), 'Flor', 'Trompeta de 15 cm', 'Trompetas rojas, blancas o rosas, de 2 a 6 en cada tallo.'),
        tallo=(line(150, 270, 150, 96, stroke='#8ab060', sw=30) + ellipse(150, 96, 15, 6, 0, fill='#5a7a34', stroke=INK, sw=1.1) + T(160, 'HUECO', 12, 226, True), 'Tallo', 'Hueco', 'Tallo grueso, hueco y sin hojas.'),
        raiz=(ama_plant(150, 266, 0.92) + pot(150, 292, 1.0), 'Maceta', 'Bulbo medio fuera', 'Se regala en Navidad con el bulbo medio fuera de la tierra.'),
        fruto=(nar_bulb(150, 164, 1.75) + T(284, 'lo MÁS TÓXICO', 11.5, 150, True, DANG), 'Bulbo', 'Lo más tóxico', 'Bulbo del tamaño de una cebolla grande. Vómitos fuertes si se come.'),
        evitar=(ev(nar_bulb(150, 200, 1.4), 'NO huele a cebolla', 'Amarilis', 'TÓXICA', onion(150, 200, 1.25), 'huele a CEBOLLA', 'Cebolla', 'la de cocina', 'No lo guardes en la despensa', False, True, True),
                ['Etiqueta el bulbo y guárdalo lejos de patatas y cebollas.', 'Perro o niño que ha mordido el bulbo: veterinario o 91 562 04 20. Temblor o desmayo: 112.']))


SPECS = {'vesc': vesc, 'hellebor-nadal': hellebor_nadal, 'amaryllis': amaryllis}
