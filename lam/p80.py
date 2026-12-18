from gen import *
from p03 import palm_leaf
from p55 import pome, blossom, woody_root
from p56 import bark_panel
import math, random

OK = '#4f7a3a'
DANG = '#b3261e'
WARN = '#a07a20'


# ------------------------------------------------------------ MORERA
MG = '#5f8a45'


def mulberry(x, y, s=1, color='#3a1a3a', a=0):
    out = line(*at((0, -6), x, y, a, s), *at((0, -16), x, y, a, s), stroke='#6a7a3a', sw=1.2 * s)
    for r in range(6):
        for c in range(3):
            q = at(((c - 1) * 4.2 + (r % 2) * 2 - 1, r * 5), x, y, a, s)
            w = 3.4 if 0 < r < 5 else 2.8
            out += circle(q[0], q[1], w * s, fill=color, stroke=dark(color, 0.4), sw=0.4)
            out += circle(q[0] - 1 * s, q[1] - 1 * s, 0.9 * s, fill=light(color, 0.5), stroke='none')
    return out


def morera():
    hoja = frame(heart_leaf(90, 235, 0.05, 1.25, 3.4, MG, 'aserrado', 30, teeth=22)
                 + palm_leaf(228, 215, -0.05, 1.1, 60, 3, 0.5, MG, 10, 3, 30)
                 + text(90, 80, 'entera', 10.5, 'middle', weight='bold') + text(228, 80, 'lobulada', 10.5, 'middle', weight='bold')
                 + text(160, 98, '(en el mismo árbol)', 10, 'middle'), 'Hoja', 'Acorazonada, dentada')
    fl = path('M60 290 Q150 220 250 120', stroke='#8a7a5a', sw=3)
    for k, (t, hang) in enumerate(((0.3, True), (0.55, True), (0.8, False))):
        px, py = 60 + 190 * t, 290 - 170 * t
        fl += catkin(px, py, 1.2, 40, 9, '#c8d08a' if hang else '#9ab070', hang=hang)
    flor = frame(fl + callout(130, 250, 200, 270, 'amentos verdosos', 'start'), 'Flor', 'Poco vistosa')
    tallo = frame(bark_panel(False, '#8a7a5a') + text(222, 185, 'al cortar: savia', 10, 'middle') + text(222, 198, 'BLANCA (látex)', 10, 'middle', weight='bold'),
                  'Tronco', 'Látex blanco')
    raiz = frame(root_panel('lenosa', base=shoot_base(150, 110, woody=True, h=60), labels=((150, 165, 210, 250, 'raíz fuerte y extendida'),)), 'Raíz', 'Leñosa')
    fruto = frame(mulberry(90, 120, 3.0, '#e8e0d0') + mulberry(165, 120, 3.0, '#a83a6a') + mulberry(240, 120, 3.0, '#2a1028')
                  + text(90, 230, 'blanca', 10.5, 'middle') + text(165, 230, 'rosada', 10.5, 'middle') + text(240, 230, 'NEGRA', 10.5, 'middle', weight='bold')
                  + text(165, 260, 'M. alba', 10, 'middle', italic=True) + text(240, 260, 'M. nigra', 10, 'middle', italic=True), 'Fruto', 'Mora de árbol')
    left = mulberry(100, 130, 3.2, '#2a1028') + mulberry(200, 130, 3.2, '#3a1a3a') + text(150, 45, 'MADURA: blanda, oscura', 11.5, 'middle', fill=OK, weight='bold')
    right = mulberry(100, 130, 3.2, '#a8c070') + mulberry(200, 130, 3.2, '#c8d898') + text(150, 45, 'VERDE: dura', 11.5, 'middle', fill=WARN, weight='bold')
    evitar = evitar_plate(left, right, 'Madura', 'Verde', 'Solo las moras maduras', danger=False,
                          left_sub='blanda, color uniforme', right_sub='molestias de estómago')
    return {
        'hoja': (hoja, 'Hojas acorazonadas y dentadas; en el mismo árbol unas enteras y otras con lóbulos profundos.'),
        'flor': (flor, 'Amentos cortos y verdosos en primavera, poco vistosos.'),
        'tallo': (tallo, 'Al cortar una hoja o una ramita sale savia blanca (látex), que irrita la piel.'),
        'raiz': (raiz, 'Raíz leñosa, fuerte y extendida.'),
        'fruto': (fruto, 'La mora de morera, formada por muchas bolitas: blanca, rosada o morada (M. alba) o negra y muy jugosa (M. nigra).'),
        'evitar': (evitar, ['Las moras verdes pueden dar molestias de estómago y diarrea: come solo las maduras.', 'Las de zarza salen de un arbusto espinoso, no de un árbol.']),
    }


# ------------------------------------------------------------ FIGUERA DE MORO
PAD = '#7aa07a'


def pad(x, y, a=0, s=1, L=60, W=38, color=PAD, spines=True):
    pts = [(0, 0), (W * 0.7, -L * 0.2), (W, -L * 0.55), (W * 0.8, -L * 0.9), (0, -L), (-W * 0.8, -L * 0.9), (-W, -L * 0.55), (-W * 0.7, -L * 0.2)]
    out = path(smooth(tf(pts, x, y, a, s)), fill=color, stroke=INK, sw=1)
    for r in range(5):
        for c in range(-2, 3):
            px, py = c * W * 0.33 + (r % 2) * W * 0.16, -L * (0.15 + r * 0.17)
            if abs(px) < W * 0.85 * math.sin(math.pi * (0.1 + 0.85 * (-py / L))):
                q = at((px, py), x, y, a, s)
                out += circle(q[0], q[1], 1.6 * s, fill='#e8d890', stroke='#8a7a3a', sw=0.3)
                if spines and (r + c) % 3 == 0:
                    out += line(q[0], q[1], q[0] + 5 * s, q[1] - 4 * s, stroke='#f0e8c8', sw=0.8)
    return out


def prickly_fruit(x, y, s=1, color='#e89030', a=0):
    pts = [(0, -24), (9, -21), (14, -10), (15, 4), (11, 16), (0, 22), (-11, 16), (-15, 4), (-14, -10), (-9, -21)]
    out = path(smooth(tf(pts, x, y, a, s)), fill=color, stroke=INK, sw=0.9)
    for r in range(4):
        for c in range(-1, 2):
            q = at((c * 7 + (r % 2) * 3, -12 + r * 8), x, y, a, s)
            out += circle(q[0], q[1], 1.2 * s, fill='#f8e8b0', stroke=dark(color, 0.4), sw=0.3)
    q = at((0, -24), x, y, a, s)
    out += ellipse(q[0], q[1], 6 * s, 2 * s, a, fill=dark(color, 0.2), stroke=INK, sw=0.5)
    return out


def opuntia(x, y, s=1):
    out = pad(x, y, 0, s, 70, 40)
    out += pad(x - 22 * s, y - 62 * s, -0.5, s * 0.85, 70, 40) + pad(x + 22 * s, y - 64 * s, 0.45, s * 0.85, 70, 40)
    out += pad(x - 52 * s, y - 115 * s, -0.2, s * 0.7, 70, 40)
    for (dx, dy, a) in ((-8, -110, 0.0), (18, -118, 0.3), (50, -100, 0.7)):
        out += prickly_fruit(x + (dx + 40) * s, y + dy * s, s * 0.6, '#e89030', a)
    return out


def figuera_de_moro():
    hoja = frame(pad(150, 285, 0, 2.6, 80, 44) + callout(165, 180, 225, 100, 'PALA (tallo plano)', 'start')
                 + callout(175, 210, 235, 270, 'areolas con gloquidios', 'start'), 'Pala', 'Hace de hoja')
    fl = pad(150, 290, 0, 2.0, 80, 44)
    for dx in (-36, 0, 36):
        fl += prickly_fruit(150 + dx, 125, 0.75, '#b8c870') + radial_flower(150 + dx, 100, 22, 9, '#f2c818', 'oval', center='#c8d860', cr=7, stamens=12)
    flor = frame(fl + callout(186, 92, 240, 64, 'flor AMARILLA', 'start'), 'Flor', 'En el borde de la pala')
    tallo = frame(opuntia(140, 290, 1.1) + callout(140, 250, 220, 285, 'palas unidas', 'start'), 'Planta', 'Cactus de 2–5 m')
    raiz = frame(root_panel('fibrosa', '#c9a46a', W=10, L=90, base=pad(150, 110, 0, 0.6, 70, 40),
                            labels=((150, 140, 210, 250, 'raíces poco profundas'),)), 'Raíz', 'Superficial')
    fr = prickly_fruit(80, 160, 1.6, '#e89030') + prickly_fruit(150, 160, 1.6, '#c83a3a') + prickly_fruit(220, 160, 1.6, '#e8d050')
    fr += ellipse(150, 250, 30, 16, 0, fill='#e86a5a', stroke=INK, sw=0.8)
    rnd = random.Random(2)
    for _ in range(18):
        fr += circle(150 + rnd.uniform(-22, 22), 250 + rnd.uniform(-9, 9), 1.4, fill='#3a2a1a', stroke='none')
    fruto = frame(fr + callout(180, 250, 225, 285, 'muchas semillas duras', 'start'), 'Fruto', 'Higo chumbo')
    # evitar
    left = prickly_fruit(150, 150, 2.0, '#e89030') + line(110, 70, 140, 150, stroke='#8a8a8a', sw=3) + line(200, 230, 162, 160, stroke='#8a8a8a', sw=3)
    for d in (-4, 0, 4):
        left += line(110 + d, 70, 104 + d, 52, stroke='#8a8a8a', sw=1.5)
    left += text(150, 45, 'TENEDOR + CUCHILLO + guantes', 10.5, 'middle', fill=OK, weight='bold')
    right = circle(150, 160, 70, fill='#fffdf6', stroke='#d9ceb2', sw=1) + prickly_fruit(150, 160, 2.6, '#e89030')
    rnd = random.Random(9)
    for _ in range(60):
        px, py = 150 + rnd.uniform(-36, 36), 160 + rnd.uniform(-55, 55)
        right += line(px, py, px + rnd.uniform(-6, 6), py + rnd.uniform(-6, 6), stroke='#f8f0c0', sw=0.8)
    right += text(150, 45, 'GLOQUIDIOS: nunca a mano', 11, 'middle', fill=DANG, weight='bold') + text(150, 252, 'pelillos que se clavan', 10, 'middle', fill=DANG)
    evitar = evitar_plate(left, right, 'Así sí', 'Así no', 'Cómo pelar un higo chumbo', danger=True,
                          left_sub='sin tocarlo con la mano', right_sub='quítalos con cinta adhesiva')
    return {
        'hoja': (hoja, 'Lo que parecen hojas son palas: tallos planos llenos de areolas con espinas y gloquidios, pelillos espinosos diminutos.'),
        'flor': (flor, 'Flores grandes, amarillas, en el borde de las palas; debajo se forma el fruto.'),
        'tallo': (tallo, 'Cactus de 2–5 m de palas unidas unas a otras. Cualquier pala caída echa raíces.'),
        'raiz': (raiz, 'Raíces poco profundas y extendidas.'),
        'fruto': (fruto, 'Higo chumbo amarillo, naranja o rojo, cubierto de gloquidios; pulpa con muchas semillas duras.'),
        'evitar': (evitar, ['Nunca lo cojas ni lo peles a mano: guantes, tenedor y cuchillo. Gloquidios en la piel: cinta adhesiva.', 'Es invasora: no la plantes ni traslades palas.']),
    }


# ------------------------------------------------------------ ATZEROLER
AG = '#6a9050'


def az_leaf(x, y, a=0, s=1, small=False):
    if small:
        return leaf(x, y, a, s, 50, 30, 'obovada', 'dentado', teeth=8, tooth=2, color='#4f7a3a', lobes=3, lobe_depth=0.7, pairs=3, petiole=10)
    return leaf(x, y, a, s, 90, 60, 'obovada', 'dentado', teeth=12, tooth=2.5, color=AG, lobes=3, lobe_depth=0.55, pairs=4, petiole=14, hairs=True)


def azarole(x, y, s=1, color='#f0a030'):
    out = pome(x, y, s * 0.55, 'apple', color)
    return out


def az_branch(x, y, s=1, fruits=True, small=False):
    out = path(f'M{f(x)} {f(y)} L{f(x + 10 * s)} {f(y - 170 * s)}', stroke='#6a5a3a', sw=3 * s)
    for (h, a) in ((40, -1.0), (80, 1.0), (125, -0.8), (165, 0.4)):
        out += az_leaf(x + h * 0.06 * s, y - h * s, a, s * (0.75 if not small else 1.0), small)
    if fruits:
        for (dx, dy) in ((14, -100), (26, -92), (20, -80)):
            if small:
                out += circle(x + dx * s, y + dy * s, 5 * s, fill='#c82a2a', stroke=INK, sw=0.6)
            else:
                out += azarole(x + dx * s, y + dy * s, s * 0.45)
    return out


def atzeroler():
    hoja = frame(az_leaf(150, 280, 0, 2.3) + callout(150, 140, 215, 80, '3–5 LÓBULOS', 'start') + callout(190, 200, 240, 250, 'algo peluda', 'start'),
                 'Hoja', 'Lobulada, grande')
    fl = path('M150 290 L150 190', stroke='#6a5a3a', sw=3)
    for (dx, dy) in ((-50, 130), (-20, 105), (20, 110), (50, 135), (0, 150), (-35, 165), (35, 168)):
        fl += line(150, 190, 150 + dx, dy, stroke='#7a8a4a', sw=1) + blossom(150 + dx, dy, 15, '#ffffff', anther='#c83a6a')
    flor = frame(fl + callout(200, 135, 240, 80, 'blancas, en ramillete', 'start'), 'Flor', 'Primavera')
    tallo = frame(bark_panel(False, '#8a7a6a') + line(140, 150, 152, 140, stroke='#5a4a3a', sw=2) + callout(150, 142, 225, 200, 'a veces, espinas', 'middle'),
                  'Tronco', 'Gris, agrietado')
    raiz = woody_root('raíz del patrón (espino)')
    fruto = frame(azarole(85, 150, 1.4, '#e8c040') + azarole(160, 150, 1.4, '#f08a30') + azarole(235, 150, 1.4, '#c83a2a')
                  + text(160, 240, 'manzanitas de 2–2,5 cm', 10.5, 'middle') + text(160, 256, 'dulce y ácida; 1–3 huesecillos', 10, 'middle'), 'Fruto', 'Otoño')
    left = az_branch(130, 295, 0.95) + text(150, 45, 'hoja y fruto GRANDES', 11.5, 'middle', fill=OK, weight='bold')
    right = az_branch(130, 295, 0.95, small=True) + text(150, 45, 'pequeños; espinas', 11.5, 'middle', fill=WARN, weight='bold')
    evitar = evitar_plate(left, right, 'Acerolo', 'Espino albar', 'Acerolo y espino albar', danger=False, neutral=True,
                          left_sub='Crataegus azarolus', right_sub='C. monogyna; frutos de 1 cm')
    return {
        'hoja': (hoja, 'Hojas con 3–5 lóbulos profundos, más grandes y peludas que las del espino albar.'),
        'flor': (flor, 'Ramilletes de flores blancas en primavera.'),
        'tallo': (tallo, 'Tronco gris y agrietado; algunas ramas tienen espinas.'),
        'raiz': (raiz, 'Raíz leñosa, a menudo del patrón de espino albar sobre el que se injerta.'),
        'fruto': (fruto, 'Acerolas: manzanitas de 2–2,5 cm, amarillas, naranjas o rojas, de sabor dulce y ácido.'),
        'evitar': (evitar, ['El espino albar, su pariente silvestre, tiene hojas y frutos mucho más pequeños (de 1 cm) y más espinas.', 'No la confundas con la «acerola» tropical (Malpighia).']),
    }


SPECS = {'morera': morera, 'figuera-de-moro': figuera_de_moro, 'atzeroler': atzeroler}
