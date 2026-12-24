from h6 import *
from p38 import datura_plant
from p72 import borage_plant


def bru_flower(x, y, s=1, a=0, col='#f8d8a0'):
    """Trompeta colgante. (x,y) = rabillo, arriba."""
    A = a + math.pi
    out = path(smooth(tf([(-6, 0), (-9, -26), (-8, -48), (8, -48), (9, -26), (6, 0)], x, y, A, s)), fill='#9ab868', stroke=INK, sw=1)
    pts = [(-6, -44), (-9, -80), (-20, -112), (-42, -134), (-50, -146), (-30, -138), (-20, -148), (0, -140), (20, -148), (30, -138), (50, -146), (42, -134), (20, -112), (9, -80), (6, -44)]
    out += path(smooth(tf(pts, x, y, A, s), k=0.4), fill=col, stroke=INK, sw=1.1)
    for u in (-14, -5, 5, 14):
        out += line(*at((u * 0.35, -50), x, y, A, s), *at((u * 1.5, -134), x, y, A, s), stroke=dark(col, 0.18), sw=1)
    return out


def bru_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 110, 32, 'eliptica', 'entero', color='#5f9448', pairs=7, petiole=16, sw=0.9)


def bru_plant(x, y, s=1):
    out = line(x, y, x, y - 110 * s, stroke='#9a8060', sw=8 * s)
    for (dx, h) in ((-52, 168), (0, 190), (52, 168)):
        out += curve([(x, y - 100 * s), (x + dx * 0.5 * s, y - (h - 14) * s), (x + dx * s, y - h * s)], '#9a8060', 4 * s)
    for (dx, h, a) in ((-60, 172, -1.2), (-34, 180, -0.5), (0, 196, 0.1), (34, 180, 0.6), (60, 172, 1.2), (-20, 160, -1.0), (22, 160, 1.0)):
        out += bru_leaf(x + dx * s, y - h * s, a, 0.42 * s)
    for (dx, h, c) in ((-46, 158, '#f8d8a0'), (0, 172, '#f8d8a0'), (46, 158, '#f8d8a0')):
        out += bru_flower(x + dx * s, y - h * s, 0.56 * s, 0, c)
    return out


def eye(x, y, r, pupil):
    out = path(smooth([(x - r * 1.9, y), (x - r, y - r * 0.95), (x + r, y - r * 0.95), (x + r * 1.9, y), (x + r, y + r * 0.95), (x - r, y + r * 0.95)]), fill='#ffffff', stroke=INK, sw=1.4)
    return out + circle(x, y, r * 0.86, fill='#7a9a6a', stroke=INK, sw=1) + circle(x, y, r * pupil, fill='#141414', stroke='none') + circle(x - r * 0.25, y - r * 0.28, r * 0.12, fill='#ffffff', stroke='none')


def anti_panel(first):
    return (eye(84, 130, 25, 0.3) + eye(214, 130, 25, 0.74) + T(176, 'normal', 10.5, 84) + T(176, 'PUPILA enorme', 10.5, 214, True, DANG) + T(208, 'boca seca · cara roja', 10.5) + T(226, 'confusión · pulso rápido', 10.5) + T(254, '112 YA', 15, 150, True, DANG), 'Señales', first, 'Pupilas enormes, boca seca, cara roja y confusión: 112. No dejes sola a la persona.')


def brugmansia():
    return pack(
        hoja=(bru_leaf(150, 268, 0, 1.75) + T(290, 'grande y suave, SIN dientes', 10.5, 220), 'Hoja', 'Grande y suave', 'Hojas grandes, ovaladas y suaves, de 15 a 30 cm.'),
        flor=(bru_flower(150, 74, 1.4), 'Flor', 'Trompeta que cuelga', 'Trompeta enorme, de 20 a 30 cm, que cuelga. Huele mucho al atardecer.'),
        tallo=(bru_plant(150, 290, 1.05), 'Planta', 'Arbusto de patio', 'Arbusto o arbolito de 2 a 4 metros, en patios y jardines.'),
        raiz=(path(poly([(112, 170), (188, 170), (178, 270), (122, 270)]), fill='#d8e8f0', stroke=INK, sw=1.2) + path(poly([(115, 196), (185, 196), (177, 268), (123, 268)]), fill='#b8d4e0', stroke='none') + ''.join(bru_flower(xx, 100, 0.55, a) for (xx, a) in ((126, 0.55), (174, -0.55))) + T(288, 'el agua del jarrón también es TÓXICA', 10, 150, True, DANG), 'Peligro', 'Ni en un jarrón', 'También es tóxica el agua del jarrón. No la cortes para casa.'),
        fruto=anti_panel('Qué provoca'),
        evitar=(ev(bru_plant(150, 290, 0.92), 'trompeta que CUELGA', 'Trompeta de ángel', 'MORTAL', datura_plant(150, 285, 1.0), 'trompeta hacia ARRIBA', 'Estramonio', 'Datura: MORTAL', 'Las dos son MORTALES', True, False, True),
                ['Ni infusión, ni fumada, ni rebozada como flor de calabacín. No existe una dosis segura.', 'Confusión, pupilas grandes o fiebre: 112 YA. No lo dejes solo.']))


def man_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 125, 34, 'aovada', 'ondulado', teeth=7, tooth=4, color='#4f7f40', pairs=7, petiole=10, sw=0.9) + wrinkle(x, y, a, s, 125, 34, 'aovada', '#4f7f40', 30, 8)


def man_flower(x, y, r=18):
    return radial_flower(x, y, r, 5, '#8a6ac0', 'punta' if False else 'oval', center='#d8d0a0', cr=r * 0.22, veins=True, sw=0.8)


def man_plant(x, y, s=1, fruit=False):
    out = ''.join(man_leaf(x, y, a, 0.72 * s) for a in (-1.6, 1.6, -1.15, 1.15, -0.7, 0.7, -0.25, 0.25))
    for (dx, dy) in ((-18, 14), (18, 14), (0, 28), (-6, 4), (12, -4)):
        out += circle(x + dx * s, y - dy * s, 10 * s, fill='#f0a030', stroke=INK, sw=0.9) if fruit else man_flower(x + dx * s, y - dy * s, 15 * s)
    return out


def mandragora():
    root = path(smooth([(136, 110), (164, 110), (170, 150), (172, 178), (186, 226), (190, 262), (176, 262), (160, 216), (150, 190), (140, 216), (122, 262), (108, 260), (116, 222), (128, 176), (130, 150)]), fill='#a8845a', stroke=INK, sw=1.2) + ''.join(line(132 + k, 134 + k * 14, 152 + k * 2, 136 + k * 14, stroke='#6a4a2a', sw=0.8) for k in range(5))
    return pack(
        hoja=(man_leaf(150, 272, 0, 1.5) + T(290, 'arrugada, SIN pelos ásperos', 10.5, 220), 'Hoja', 'Grande y arrugada', 'Hojas de hasta 30 cm, arrugadas y onduladas, con el rabillo corto. No raspan.'),
        flor=(man_flower(150, 166, 70) + T(268, 'VIOLETA, en otoño e invierno', 10.5), 'Flor', 'Violeta', 'Flores violeta en el centro de la roseta, en otoño e invierno.'),
        tallo=(man_plant(150, 236, 1.1) + T(278, 'SIN tallo, pegada al suelo', 11, 150, True), 'Planta', 'Una roseta', 'Roseta grande pegada al suelo, sin tallo.'),
        raiz=(root_panel('ninguna', '#a8845a', base=man_leaf(150, 108, -0.8, 0.5) + man_leaf(150, 108, 0.8, 0.5)) + root, 'Raíz', 'Con piernas', 'Raíz gruesa, a veces partida en dos como unas piernas. Muy tóxica.'),
        fruto=anti_panel('Qué provoca'),
        evitar=(ev(man_plant(150, 250, 0.92), 'NO raspa; violeta', 'Mandrágora', 'MUY TÓXICA', borage_plant(150, 285, 1.0), 'RASPA; estrella azul', 'Borraja', 'otra ficha', 'El error clásico', False, True, True),
                ['Pasa la mano: la borraja raspa con pelos blancos. Si no raspa, no la cojas.', 'Boca seca, pupilas grandes o confusión tras comer verdura silvestre: 112 YA, para todos los del plato.']))


def ces_flower(x, y, s=1, a=0):
    out = path(smooth(tf([(-3, 0), (-3.4, -34), (-6, -48), (6, -48), (3.4, -34), (3, 0)], x, y, a, s)), fill='#dce4a8', stroke=INK, sw=0.8)
    for d in (-0.9, -0.45, 0, 0.45, 0.9):
        b = at((d * 5, -47), x, y, a, s)
        out += path(smooth(tf([(-2.4, 0), (0, -11), (2.4, 0)], b[0], b[1], a + d, s)), fill='#eef0c8', stroke=INK, sw=0.6)
    return out


def ces_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 100, 17, 'lanceolada', 'entero', color='#4a8a3e', pairs=6, petiole=10, sw=0.9, waxy=True)


def ces_twig(x, y, s=1, fruit=False):
    out = ''
    for (dx, h) in ((-44, 160), (0, 205), (46, 155)):
        out += curve([(x, y), (x + dx * 0.4 * s, y - h * 0.5 * s), (x + dx * s, y - h * s)], '#8a8a5a', 2.6 * s)
        for k in range(4):
            t = 0.2 + k * 0.2
            px, py = x + dx * t ** 1.2 * s, y - h * t * s
            sd = (-1) ** k
            out += ces_leaf(px, py, sd * 1.0, 0.52 * s)
            if k > 1:
                for j in range(4):
                    if fruit:
                        out += circle(px - sd * (8 + j * 6) * s, py - (4 + (j % 2) * 7) * s, 4.4 * s, fill='#fbfbf4', stroke=INK, sw=0.7)
                    else:
                        out += ces_flower(px, py, 0.55 * s, -sd * (0.5 + j * 0.28))
        if not fruit:
            for j in (-0.5, 0, 0.5):
                out += ces_flower(x + dx * s, y - h * s, 0.55 * s, j)
    return out


def jas_twig(x, y, s=1):
    out = curve([(x - 20 * s, y), (x + 10 * s, y - 100 * s), (x - 4 * s, y - 200 * s)], '#6a8a4a', 2.6 * s)
    for (h, sd) in ((46, -1), (90, 1), (134, -1)):
        b = (x + (h * 0.12 - 10) * s, y - h * s)
        e = at((0, -46), b[0], b[1], sd * 1.1, s)
        out += line(*b, *e, stroke='#6a8a4a', sw=1.4 * s)
        for t in (0.35, 0.65):
            p = (b[0] + (e[0] - b[0]) * t, b[1] + (e[1] - b[1]) * t)
            for q in (-1, 1):
                out += leaf(p[0], p[1], sd * 1.1 + q * 1.1, s, 19, 6, 'lanceolada', color='#4f8a45', vein='media', pairs=0, petiole=0, sw=0.7)
        out += leaf(e[0], e[1], sd * 1.1, s, 25, 7, 'lanceolada', color='#4f8a45', vein='media', pairs=0, petiole=0, sw=0.7)
    for (dx, h) in ((-20, 205), (6, 220), (24, 196), (-2, 188)):
        out += radial_flower(x + dx * s, y - h * s, 14 * s, 5, '#ffffff', 'punta', center='#f0e8b0', cr=3 * s, sw=0.8)
    return out


def galan_nit():
    moon = circle(232, 92, 21, fill='#f4ecc0', stroke=INK, sw=1) + circle(241, 86, 18, fill='#fbf8ee', stroke='none')
    return pack(
        hoja=(ces_leaf(108, 272, -0.12, 1.75) + ces_leaf(196, 272, 0.12, 1.75) + T(74, 'huele MAL al romperla', 10.5), 'Hoja', 'Larga y brillante', 'Hojas largas y brillantes que huelen mal al romperlas.'),
        flor=(line(150, 292, 150, 250, stroke='#8a8a5a', sw=4) + ''.join(ces_flower(150, 252, 2.4, a) for a in (-0.8, -0.4, 0, 0.4, 0.8)) + moon + T(284, 'huele solo de NOCHE', 10.5, 226), 'Flor', 'Tubitos de noche', 'Tubitos finos verde crema que solo huelen de noche.'),
        tallo=(ces_twig(150, 290, 1.0), 'Planta', 'Arbusto de patio', 'Arbusto de 1,5 a 3 metros, de ramas largas y arqueadas.'),
        raiz=(root_panel('lenosa', base=ces_twig(150, 112, 0.34)), 'Raíz', 'Leñosa', 'Raíz leñosa. Rebrota si se hiela.'),
        fruto=(ces_twig(150, 290, 1.0, True) + T(76, 'bayas BLANCAS: tóxicas', 11, 150, True, DANG), 'Fruto', 'Bayas blancas', 'Bayas blancas pequeñas, muy tóxicas. Corta los racimos antes de que salgan.'),
        evitar=(ev(ces_twig(150, 288, 0.95), 'tubitos VERDES; de noche', 'Galán de noche', 'TÓXICA', jas_twig(150, 288, 1.0), 'ESTRELLA blanca', 'Jazmín', 'otra planta', 'No los confundas', False, True, True),
                ['Lejos de ventanas de dormitorio, sobre todo con asma.', 'Niño que ha comido bayas: 91 562 04 20 ya. Confusión, fiebre o convulsiones: 112.']))


SPECS = {'brugmansia': brugmansia, 'mandragora': mandragora, 'galan-nit': galan_nit}
