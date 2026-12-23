from h6 import *
from p29 import teucrium_polium
from p31 import thyme_mat
from p94 import germander, veronica


def th_leaf(x, y, a=0, s=1, edge=True):
    out = ellipse(*at((0, -9), x, y, a, s), 5.4 * s, 9 * s, a, fill='#f0e8a0' if edge else '#6a9a4a', stroke=INK, sw=0.7)
    return out + (ellipse(*at((0, -9), x, y, a, s), 3.2 * s, 7 * s, a, fill='#6a9a4a', stroke='none') if edge else '')


def lem_sprig(x, y, a=0, s=1, L=150, fl=True):
    out = line(x, y, *at((0, -L), x, y, a, s), stroke='#9a7a5a', sw=2 * s)
    for k in range(int(L / 17)):
        p = at((0, -10 - k * 16), x, y, a, s)
        for sd in (-1, 1):
            out += th_leaf(p[0], p[1], a + sd * 1.0, s * (1 - 0.04 * k))
    if fl:
        for k in range(10):
            q = at((9 * math.cos(k * 2.4) * (k / 10), -L - 6 + 7 * math.sin(k * 2.4) * (k / 10)), x, y, a, s)
            out += circle(q[0], q[1], 4 * s, fill='#e0b8e0', stroke=INK, sw=0.4)
    return out


def lem_plant(x, y, s=1):
    return ''.join(lem_sprig(x + (k - 3) * 5 * s, y, (k - 3) * 0.24, 0.72 * s, 150 - abs(k - 3) * 12) for k in range(7))


def one_lip(x, y, s=1, color='#e8a0c4', dots=False):
    out = path(smooth(tf([(-7, 0), (-7, -26), (0, -32), (7, -26), (7, 0)], x, y, 0, s)), fill='#8a9a6a', stroke=INK, sw=1)
    out += path(smooth(tf([(-5, -26), (-5, -44), (5, -44), (5, -26)], x, y, 0, s)), fill=color, stroke=INK, sw=1)
    for (px, py, rx, ry, a) in ((-13, -46, 5, 9, -0.7), (13, -46, 5, 9, 0.7), (-15, -36, 5, 9, -1.3), (15, -36, 5, 9, 1.3), (0, -28, 9, 14, 0)):
        c = at((px, py), x, y, 0, s)
        out += ellipse(c[0], c[1] + (12 * s if px == 0 else 0), rx * s, ry * s, a, fill=light(color, 0.12), stroke=INK, sw=0.9)
    for d in (-4, 4):
        out += path(smooth([at((d * 0.5, -44), x, y, 0, s), at((d, -62), x, y, 0, s), at((d * 2.4, -70), x, y, 0, s)], False), stroke='#8a5a7a', sw=1.2 * s ** 0.5) + circle(*at((d * 2.4, -70), x, y, 0, s), 2 * s, fill='#5a3a4a', stroke='none')
    return out


def farigola_llimonera():
    lemon = ellipse(222, 110, 32, 24, 0.3, fill='#f4dc40', stroke=INK, sw=1.1) + path(smooth([(250, 118), (260, 120), (252, 126)]), fill='#f4dc40', stroke=INK, sw=1)
    return pack(
        hoja=(lem_sprig(110, 285, 0, 1.5, 135, False) + lemon + T(160, 'huele a LIMÓN', 11, 222, True), 'Hoja', 'Diminuta, con limón', 'Hojitas de menos de 1 cm, a menudo con el borde amarillo. Frotadas huelen a limón.'),
        flor=(lem_sprig(150, 290, 0, 1.2, 110) + ''.join(labiate_flower(150 + dx, 150 - dy, 0.8, '#e0b0e0', a) for (dx, dy, a) in ((-26, 6, -0.9), (24, 6, 0.6), (-14, 26, -0.4), (12, 28, 0.2))), 'Flor', 'Rosa claro', 'Florecitas rosa claro en cabecitas, en junio y julio.'),
        tallo=(lem_plant(150, 280, 1.25), 'Planta', 'Matita baja', 'Matita de 10 a 30 cm, leñosa en la base.'),
        raiz=(root_panel('fibrosa', '#a88a60', L=110, base=lem_plant(150, 112, 0.38)) + T(284, 'fina: teme el agua parada', 10.5), 'Raíz', 'Fina', 'Raíces finas. Se pudren en tierra encharcada.'),
        fruto=(rect_pot(150, 270) + lem_plant(150, 196, 0.85), 'Dónde', 'Siempre de maceta', 'Se compra en maceta. No es silvestre aquí.'),
        evitar=(ev(lem_plant(150, 285, 1.0), 'VERDE; huele a limón', 'Tomillo limón', 'de cocina', teucrium_polium(150, 285, 1.0), 'BLANCA, de algodón', 'Zamarrilla', 'daña el HÍGADO', 'Qué evitar: zamarrilla, tóxica'),
                ['En el monte crecen juntos tomillo y zamarrilla. Lo blanco y algodonoso no se coge.', 'Piel u ojos amarillos tras una infusión de hierbas: a urgencias.']))


def rect_pot(x, y):
    return path(poly([(x - 46, y - 74), (x + 46, y - 74), (x + 36, y + 10), (x - 36, y + 10)]), fill='#c87a50', stroke=INK, sw=1.2) + path(poly([(x - 52, y - 84), (x + 52, y - 84), (x + 52, y - 68), (x - 52, y - 68)]), fill='#d88a60', stroke=INK, sw=1.2)


def pol_leaf(x, y, a=0, s=1):
    out = leaf(x, y, a, s, 110, 15, 'oblonga', 'festoneado', teeth=8, tooth=4, color='#d4d8cc', vein='media', pairs=0, petiole=6, sw=1)
    rnd = random.Random(4)
    for k in range(46):
        p = at((rnd.uniform(-15, 15), -rnd.uniform(5, 105)), x, y, a, s)
        out += line(p[0], p[1], p[0] + rnd.uniform(-7, 7), p[1] + rnd.uniform(-7, 7), stroke='#ffffff', sw=0.9)
    return out


def liver(x, y, s=1):
    return path(smooth(tf([(-70, -10), (-56, -38), (-10, -46), (40, -34), (74, -22), (50, -4), (10, 10), (-20, 34), (-52, 36), (-70, 14)], x, y, 0, s)), fill='#a84a3a', stroke=INK, sw=1.3) + path(smooth(tf([(-46, -22), (-20, -32), (14, -30)], x, y, 0, s), False), stroke='#d88a78', sw=3)


def liver_panel():
    return (liver(150, 140, 1.15) + T(214, '1. semanas de infusión', 10.5) + T(232, '2. cansancio y náuseas', 10.5) + T(250, '3. ORINA OSCURA', 11, 150, True, DANG) + T(268, '4. piel y ojos AMARILLOS', 11, 150, True, DANG), 'Qué hace', 'Daña el hígado', 'Tras semanas de tomarla puede causar una hepatitis. Orina oscura o piel amarilla: a urgencias.')


def timo_mascle():
    return pack(
        hoja=(pol_leaf(105, 240, -0.1, 1.45) + pol_leaf(205, 240, 0.1, 1.45) + T(284, 'de ALGODÓN; borde festoneado', 10.5), 'Hoja', 'Blanca, de algodón', 'Hojas estrechas y blancas, con ondas en el borde enrollado.'),
        flor=(one_lip(150, 250, 2.3, '#f4f0dc') + T(284, 'SOLO labio de abajo', 11, 150, True), 'Flor', 'Un solo labio', 'Florecitas blancas o crema en bolitas. Solo tienen el labio de abajo, como todos los teucrios.'),
        tallo=(teucrium_polium(150, 280, 1.15), 'Planta', 'Matita blanca', 'Matita baja y blanquecina, de 10 a 35 cm, entre tomillos.'),
        raiz=(root_panel('lenosa', base=teucrium_polium(150, 112, 0.42)), 'Raíz', 'Leñosa', 'Raíz leñosa y profunda.'),
        fruto=liver_panel(),
        evitar=(ev(teucrium_polium(150, 285, 1.0), 'BLANCA, de algodón', 'Zamarrilla', 'NO se toma', thyme_mat(150, 285, 1.0, True), 'hojas DIMINUTAS; a tomillo', 'Tomillo', 'este sí', 'No la confundas', False, True, True),
                ['Crece mezclada con el tomillo. Todo lo blanco y algodonoso, fuera del ramo.', 'La has tomado durante semanas: para hoy y pide un análisis del hígado. Dudas: 91 562 04 20.']))


def oak_mini(x, y, a=0, s=1):
    return leaf(x, y, a, s, 72, 20, 'obovada', 'festoneado', teeth=5, tooth=8, color='#3f7a3a', pairs=5, petiole=8, sw=1, waxy=True)


def camedris():
    return pack(
        hoja=(oak_mini(104, 236, -0.12, 1.95) + oak_mini(200, 236, 0.12, 1.95) + T(284, 'como de ROBLE, de 1–2 cm', 10.5), 'Hoja', 'Roble en miniatura', 'Hojitas brillantes con ondas, como una hoja de roble de 1 a 2 cm.'),
        flor=(one_lip(150, 250, 2.3, '#e080b0') + T(284, 'SOLO labio de abajo', 11, 150, True), 'Flor', 'Rosa, de un labio', 'Flores rosas con el labio de abajo grande y sin labio de arriba.'),
        tallo=stem('cuadrado', '#9a6a5a', 'opuestas', 'con pelitos', False, 'Tallo', 'Cuadrado', 'Tallo cuadrado con pelitos, que se tumba y enraíza.', hairs=True),
        raiz=(root_panel('rizoma', '#a8845a', W=7, base=germander(150, 126, 0.36)), 'Raíz', 'Rastrera', 'Rizomas finos: hace alfombras.'),
        fruto=liver_panel(),
        evitar=(ev(germander(150, 285, 1.0), 'flor ROSA; hoja de ROBLE', 'Camedrio', 'NO se toma', lem_plant(150, 285, 1.0), 'hojas DIMINUTAS; aroma', 'Tomillos', 'estos sí', 'No la confundas', False, True, True),
                ['Fuera de infusiones, licores caseros y mezclas «para adelgazar».', 'Orina oscura u ojos amarillos: a urgencias. Confusión o mucho sueño: 112.']))


SPECS = {'farigola-llimonera': farigola_llimonera, 'timo-mascle': timo_mascle, 'camedris': camedris}
