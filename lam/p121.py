from h6 import *
from p16 import foxglove_rosette
from p22 import atractylis


def enu_leaf(x, y, a=0, s=1, under=False):
    return leaf(x, y, a, s, 150, 40, 'eliptica', 'dentado', teeth=18, tooth=2.4, color='#6a9a48' if not under else '#dfe4d8', pairs=9, petiole=24, sw=0.9)


def enu_head(x, y, r=30):
    return composite_head(x, y, r, 40, '#f8cc28', '#d89018', r * 0.36, ligule_w=r * 0.045)


def enu_plant(x, y, s=1):
    out = ''
    for a in (-1.2, -0.7, 0.7, 1.2):
        out += enu_leaf(x, y, a, 0.62 * s)
    for (dx, h) in ((-34, 178), (6, 212), (42, 172)):
        out += curve([(x, y), (x + dx * 0.3 * s, y - h * 0.6 * s), (x + dx * s, y - h * s)], '#7a9a5a', 3 * s) + enu_leaf(x + dx * 0.4 * s, y - h * 0.62 * s, (1 if dx > 0 else -1) * 1.0, 0.24 * s) + enu_head(x + dx * s, y - h * s, 23 * s)
    return out


def enula():
    return pack(
        hoja=(enu_leaf(98, 252, -0.08, 1.12) + enu_leaf(206, 252, 0.08, 1.12, True) + T(290, 'verde', 10.5, 70) + T(290, 'terciopelo BLANCO', 10.5, 214), 'Hoja', 'Enorme', 'Hojas de hasta 60 cm, con terciopelo blanco por debajo.'),
        flor=(line(150, 292, 150, 170, stroke='#7a9a5a', sw=6) + enu_head(150, 160, 86), 'Flor', 'Pétalos como hilos', 'Flores amarillas de 6 a 8 cm con muchísimos pétalos finos.'),
        tallo=stem('redondo', '#7a9a5a', 'alternas', 'hasta 2 METROS', False, 'Tallo', 'Muy alto', 'Tallo grueso y peludo, de 1 a 2 metros.', hairs=True, ribs=10),
        raiz=(root_panel('tuberosa', '#a8805a', base=shoot_base(150, 118, '#7a9a5a', 50)) + T(284, 'de aquí se sacó la INULINA', 10.5), 'Raíz', 'Gruesa, con inulina', 'Raíz gruesa que huele a violeta. No se recomienda usarla: da alergias.'),
        fruto=(''.join(achene_pappus(84 + (k % 3) * 66, 150 + (k // 3) * 74, 1.4) for k in range(6)) + T(270, 'semillas con pelusa'), 'Fruto', 'Con pelusa', 'Semillas con una pelusa parda para volar.'),
        evitar=(ev(enu_plant(150, 288, 0.98), 'GIGANTE; no se recoge', 'Helenio', 'desaconsejado', foxglove_rosette(150, 285, 1.0), 'hojas parecidas, SIN flor', 'Dedalera', 'Digitalis: MORTAL', 'Qué evitar: dedalera, MORTAL', left_warn=True),
                ['Para la tos hay plantas mejores: tomillo o llantén.', 'Con alergia a la manzanilla o a las margaritas, ni tocarlo. Ahogo: 112.']))


def ben_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 96, 26, 'oblonga', 'espinoso', teeth=10, tooth=6, color='#7a9f58', pairs=6, petiole=0, lobes=6, lobe_depth=0.45, hairs=True, sw=0.9)


def feather_spine(x, y, a=0, s=1, L=70, col='#b87a3a'):
    out = line(x, y, *at((0, -L), x, y, a, s), stroke=col, sw=2.4 * s)
    for k in range(5):
        for sd in (-1, 1):
            p = at((0, -L * (0.25 + k * 0.13)), x, y, a, s)
            q = at((sd * (17 - k * 2.5), -L * (0.25 + k * 0.13) - 9), x, y, a, s)
            out += line(*p, *q, stroke=col, sw=1.2 * s)
    return out


def ben_head(x, y, s=1):
    out = ''
    for a in (-1.5, -1.0, -0.5, 0.5, 1.0, 1.5):
        out += leaf(x, y + 6 * s, a, s * 0.62, 90, 22, 'lanceolada', 'espinoso', teeth=7, tooth=6, color='#8ab068', vein='media', pairs=0, petiole=0, sw=0.8)
    for k in range(18):
        a = -0.75 + k * 0.088
        out += line(x, y - 14 * s, *at((0, -48 - (k % 3) * 4), x, y, a, s), stroke='#f0c828', sw=2.2 * s)
    out += ellipse(x, y - 2 * s, 21 * s, 24 * s, 0, fill='#a8b888', stroke=INK, sw=1)
    for a in (-1.1, -0.6, -0.15, 0.3, 0.75, 1.2):
        out += feather_spine(*at((0, -14), x, y - 2 * s, a, s), a, 0.42 * s, 60)
    return out


def ben_plant(x, y, s=1):
    out = ''
    for a in (-1.35, 1.35):
        out += ben_leaf(x, y, a, 0.72 * s)
    for (dx, h) in ((-44, 105), (2, 140), (46, 100)):
        out += curve([(x, y), (x + dx * 0.6 * s, y - h * 0.45 * s), (x + dx * s, y - h * s)], '#a86a6a', 3 * s)
        out += ben_leaf(x + dx * 0.55 * s, y - h * 0.45 * s, (1 if dx > 0 else -1) * 0.9, 0.42 * s) + ben_head(x + dx * s, y - h * s, 0.56 * s)
    return out


def card_beneit():
    return pack(
        hoja=(ben_leaf(150, 268, 0, 1.85) + T(290, 'peluda, con TELARAÑA', 10.5), 'Hoja', 'Espinosa y peluda', 'Hojas partidas en dientes espinosos, peludas y con telaraña blanca.'),
        flor=(line(150, 292, 150, 200, stroke='#a86a6a', sw=5) + ben_head(150, 180, 1.45) + T(82, 'AMARILLA, escondida entre hojas', 10.5), 'Flor', 'Amarilla y escondida', 'Flor amarilla rodeada de hojas espinosas que casi la tapan.'),
        tallo=stem('redondo', '#a86a6a', 'alternas', 'rojizo, con PELOS', False, 'Tallo', 'Bajo y rojizo', 'Tallo rojizo y peludo, de 10 a 50 cm.', hairs=True, ribs=5),
        raiz=(root_panel('pivotante', '#d0b888', W=10, base=ben_leaf(150, 112, -0.8, 0.55) + ben_leaf(150, 112, 0.8, 0.55), labels=((150, 175, 206, 256, 'planta de un año'),)), 'Raíz', 'Fina', 'Raíz fina. Vive un solo año.'),
        fruto=(feather_spine(150, 262, 0, 2.3, 74) + T(284, 'espina con RAMITAS: la clave', 10.5, 150, True), 'Clave', 'Espina como pluma', 'Las espinas que rodean la flor llevan ramitas a los lados, como una pluma.'),
        evitar=(ev(ben_plant(150, 285, 1.0), 'con TALLO; flor AMARILLA', 'Cardo santo', 'solo adultos', atractylis(150, 262, 0.95), 'SIN tallo; flor ROSA', 'Cardo de liga', 'Atractylis: MORTAL', 'Qué evitar: cardo de liga, MORTAL'),
                ['Otro «cardo santo», Argemone, da savia AMARILLA y es tóxico. Mejor comprado.', 'NO en embarazo, menores de 18 años ni alergia a las margaritas.']))


def carl_leaf(x, y, a=0, s=1):
    out = leaf(x, y, a, s, 112, 27, 'oblanceolada', 'espinoso', teeth=12, tooth=8, color='#8a9f70', pairs=8, petiole=0, lobes=8, lobe_depth=0.6, sw=0.9)
    return out


def carl_flower(x, y, r=40):
    out = ''
    for layer in range(2):
        n = 34
        for k in range(n):
            a = 2 * math.pi * (k + layer * 0.5) / n
            out += path(poly(tf([(-r * 0.045, -r * 0.4), (-r * 0.05, -r * 0.85), (0, -r * (1.0 - layer * 0.1)), (r * 0.05, -r * 0.85), (r * 0.045, -r * 0.4)], x, y, a)), fill=('#ecd070', '#f4e098')[layer], stroke='#a88a30', sw=0.5)
    out += circle(x, y, r * 0.5, fill='#c89a50', stroke=INK, sw=0.9)
    for k in range(60):
        a = k * 2.39996
        rr = r * 0.47 * math.sqrt((k + 0.5) / 60)
        out += circle(x + rr * math.cos(a), y + rr * math.sin(a), r * 0.035, fill='#7a4a30', stroke='none')
    return out


def carl_plant(x, y, s=1):
    out = ''
    for k in range(11):
        out += carl_leaf(x, y, k * 2 * math.pi / 11 + 0.15, 0.62 * s)
    return out + carl_flower(x, y, 36 * s)


def carl_side(x, y, s=1, closed=False):
    out = ''
    for a in (-1.5, -1.25, -1.0, 1.0, 1.25, 1.5):
        out += carl_leaf(x, y, a, 0.62 * s)
    for k in range(13):
        a = (-1.2 + k * 0.2) * (1 if not closed else 0.28)
        out += path(poly(tf([(-3, -12), (-3.4, -40), (0, -52), (3.4, -40), (3, -12)], x, y - 6 * s, a, s)), fill='#ecd070', stroke='#a88a30', sw=0.6)
    return out + ellipse(x, y - 8 * s, 24 * s, 11 * s, 0, fill='#a88a50', stroke=INK, sw=0.9)


def carlina():
    return pack(
        hoja=(carl_leaf(150, 270, 0, 1.75) + T(290, 'ESPINOSA; blanca por debajo', 10.5), 'Hoja', 'Muy espinosa', 'Hojas largas, partidas y espinosas, con pelo blanco por debajo.'),
        flor=(carl_flower(150, 166, 88) + T(280, 'rayos DORADOS, de papel', 10.5), 'Flor', 'Como un sol', 'Una sola flor de 10 a 15 cm, con rayos dorados que parecen de papel.'),
        tallo=(carl_plant(150, 176, 1.32) + T(292, 'SIN tallo, pegada al suelo', 10.5), 'Planta', 'Sin tallo', 'Roseta espinosa de hasta 50 cm con la flor en el centro, sin tallo.'),
        raiz=(root_panel('pivotante', '#8a6848', W=16, base=carl_side(150, 108, 0.7), labels=((150, 175, 206, 256, 'NO se come'),)), 'Raíz', 'No se come', 'Raíz gruesa. No la arranques: la planta muere al florecer y solo vuelve por semilla.'),
        fruto=(carl_side(84, 190, 0.82) + carl_side(216, 190, 0.82, True) + T(224, 'aire SECO', 10.5, 84, True) + T(224, 'puede LLOVER', 10.5, 216, True), 'Barómetro', 'Anuncia la lluvia', 'Con aire seco abre los rayos; con humedad los cierra.'),
        evitar=(ev(carl_plant(150, 200, 0.98), 'rayos DORADOS; solo foto', 'Carlina', 'NO se come', atractylis(150, 245, 1.0), 'flor ROSA; goma en la raíz', 'Cardo de liga', 'Atractylis: MORTAL', 'Qué evitar: cardo de liga, MORTAL', left_warn=True),
                ['Regla de oro: un cardo SIN TALLO no se come nunca, ni el centro ni la raíz.', 'Alguien lo ha comido: 112 YA, aunque esté bien. Los síntomas tardan de 6 a 36 horas.']))


SPECS = {'enula': enula, 'card-beneit': card_beneit, 'carlina': carlina}
