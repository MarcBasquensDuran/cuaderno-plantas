from gen import *
from p56 import bark_panel
import math, random

OK = '#4f7a3a'
DANG = '#b3261e'
WARN = '#a07a20'


# ------------------------------------------------------------ ALVOCAT
AV = '#2f6a3a'


def avocado(x, y, s=1, a=0, color='#3a4a2a', rough=True):
    pts = [(0, -40), (12, -34), (18, -16), (26, 6), (28, 24), (18, 40), (0, 46), (-18, 40), (-28, 24), (-26, 6), (-18, -16), (-12, -34)]
    out = path(smooth(tf(pts, x, y, a, s)), fill=color, stroke=INK, sw=1)
    if rough:
        rnd = random.Random(int(x * 3 + y))
        for _ in range(24):
            px, py = rnd.uniform(-20, 20), rnd.uniform(-30, 38)
            if abs(px) < 22 - abs(py) * 0.15:
                q = at((px, py), x, y, a, s)
                out += circle(q[0], q[1], 1.1 * s, fill=light(color, 0.25), stroke='none')
    st = at((0, -40), x, y, a, s)
    out += line(st[0], st[1], *at((0, -52), x, y, a, s), stroke='#6a5a3a', sw=2 * s)
    return out


def avocado_half(x, y, s=1):
    pts = [(0, -40), (12, -34), (18, -16), (26, 6), (28, 24), (18, 40), (0, 46), (-18, 40), (-28, 24), (-26, 6), (-18, -16), (-12, -34)]
    out = path(smooth(tf(pts, x, y, 0, s)), fill='#3a4a2a', stroke=INK, sw=1)
    out += path(smooth(tf([(px * 0.88, py * 0.92 + 2) for px, py in pts], x, y, 0, s)), fill='#d8e48a', stroke='none')
    out += path(smooth(tf([(px * 0.7, py * 0.72 + 6) for px, py in pts], x, y, 0, s)), fill='#ecefa8', stroke='none')
    out += ellipse(x, y + 16 * s, 14 * s, 16 * s, 0, fill='#8a5a32', stroke=INK, sw=0.9)
    out += ellipse(x - 4 * s, y + 10 * s, 4 * s, 5 * s, 0, fill='#b07a4a', stroke='none')
    return out


def av_twig(x, y, s=1):
    out = path(f'M{f(x)} {f(y)} L{f(x)} {f(y - 160 * s)}', stroke='#6a5a3a', sw=3 * s)
    for (h, a) in ((30, -0.9), (60, 0.9), (95, -0.7), (125, 0.7), (160, 0)):
        out += leaf(x, y - h * s, a, s * 0.8, 110, 40, 'eliptica', color=AV, pairs=7, petiole=14)
    return out


def alvocat():
    hoja = frame(leaf(120, 280, 0, 1.6, 120, 46, 'eliptica', color=AV, pairs=8, petiole=16)
                 + callout(170, 160, 205, 110, 'dura y brillante', 'start') + callout(120, 290, 190, 292, '10–25 cm', 'start'),
                 'Hoja', 'Entera, perenne')
    fl = path('M150 290 L150 170', stroke='#6a7a3a', sw=2)
    rnd = random.Random(3)
    for k in range(22):
        a = rnd.uniform(-1.4, 1.4)
        r = rnd.uniform(20, 70)
        fx, fy = 150 + r * math.sin(a), 170 - r * math.cos(a) * 0.9
        fl += line(150, 170 + (70 - r) * 0.5, fx, fy, stroke='#8a9a4a', sw=0.6) + radial_flower(fx, fy, 6, 6, '#d8e090', 'oval', center='#b0a040', cr=1.8)
    fl += radial_flower(245, 230, 24, 6, '#d8e090', 'oval', center='#b0a040', cr=6, stamens=9)
    flor = frame(fl + callout(245, 256, 230, 290, 'flor (aumentada)', 'middle'), 'Flor', 'Diminutas, verde amarillentas')
    tallo = frame(bark_panel(False, '#6a5a4a') + text(222, 185, 'tronco de', 10, 'middle') + text(222, 198, 'corteza pardo grisácea', 10, 'middle'),
                  'Tronco', 'Ramas frágiles')
    raiz = frame(root_panel('fibrosa', '#c9a46a', W=12, base=shoot_base(150, 110, '#6a5a3a', 30, woody=True),
                            labels=((150, 140, 190, 85, 'raíces SUPERFICIALES: no encharcar'),)), 'Raíz', 'Superficial y delicada')
    fruto = frame(avocado(95, 180, 1.4) + avocado_half(215, 180, 1.4)
                  + text(95, 270, 'Hass', 11, 'middle', weight='bold') + text(215, 270, 'un solo hueso', 11, 'middle'),
                  'Fruto', 'Madura fuera del árbol')
    left = avocado_half(110, 180, 1.2) + avocado_half(195, 190, 1.0) + text(150, 45, 'pulpa: para personas', 12, 'middle', fill=OK, weight='bold')
    right = ellipse(100, 190, 22, 26, 0, fill='#8a5a32', stroke=INK, sw=1) + leaf(190, 270, -0.15, 0.8, 110, 40, 'eliptica', color=AV, pairs=7)
    right += path(smooth([(70, 240), (100, 230), (130, 250), (110, 270), (80, 268)]), fill='#3a4a2a', stroke=INK, sw=0.8)
    right += text(150, 45, 'hueso, piel y hojas', 12, 'middle', fill=DANG, weight='bold') + text(150, 62, 'pájaros, conejos, caballos', 10.5, 'middle', fill=DANG)
    evitar = evitar_plate(left, right, 'Aguacate', 'Para animales', 'Aguacate y mascotas', danger=True,
                          left_sub='alergia cruzada con látex', right_sub='persina; hueso obstruye')
    return {
        'hoja': (hoja, 'Hojas elípticas, duras y brillantes, de 10–25 cm, que no se caen en invierno.'),
        'flor': (flor, 'Racimos de flores diminutas verde amarillentas en primavera.'),
        'tallo': (tallo, 'Tronco de corteza pardo grisácea; las ramas son frágiles con el viento.'),
        'raiz': (raiz, 'Raíces superficiales y delicadas: se pudren si se encharcan.'),
        'fruto': (fruto, 'El aguacate, en forma de pera, con un solo hueso grande. Se cosecha duro y madura en casa.'),
        'evitar': (evitar, ['Hueso, piel y hojas tienen persina: peligrosos para loros y otros pájaros, conejos, caballos y ganado.', 'A los perros el hueso les puede obstruir el intestino. Si eres alérgico al látex, cuidado con el aguacate.']),
    }


# ------------------------------------------------------------ PISTATXER
PG = '#5f8a45'


def pist_leaf(x, y, a=0, s=1):
    out = line(*at((0, 20), x, y, a, s), *at((0, -100), x, y, a, s), stroke=INK, sw=1.3)
    for (t, side) in ((-40, -1), (-40, 1)):
        out += leaf(*at((0, t), x, y, a, s), a + side * 1.0, s * 0.75, 80, 40, 'ovada', color=PG, pairs=5, petiole=2)
    out += leaf(*at((0, -100), x, y, a, s), a, s * 0.8, 85, 42, 'ovada', color=PG, pairs=5, petiole=2)
    return out


def pist_drupe(x, y, s=1, color='#e8a0a0'):
    return ellipse(x, y, 7 * s, 10 * s, 0, fill=color, stroke=INK, sw=0.6) + ellipse(x - 2 * s, y - 3 * s, 2 * s, 3 * s, 0, fill=light(color, 0.4), stroke='none')


def pist_nut(x, y, s=1, mold=False):
    shell = '#e8dcc0' if not mold else '#c8c0a0'
    out = path(smooth(tf([(0, -22), (14, -10), (16, 10), (0, 22), (-16, 10), (-14, -10)], x, y, 0, s)), fill=shell, stroke=INK, sw=0.9)
    out += path(smooth(tf([(0, -16), (6, -6), (6, 10), (0, 16), (-6, 10), (-6, -6)], x, y, 0, s)), fill='#8ab050' if not mold else '#7a6a40', stroke=INK, sw=0.7)
    if mold:
        rnd = random.Random(int(x + y))
        for _ in range(7):
            out += circle(x + rnd.uniform(-12, 12) * s, y + rnd.uniform(-16, 16) * s, rnd.uniform(1.5, 3.5) * s, fill=rnd.choice(['#5a6a3a', '#3a3a2a', '#9aa060']), stroke='none')
    return out


def pist_cluster(x, y, s=1, n=16):
    out = ''
    rnd = random.Random(int(x))
    for k in range(n):
        dx, dy = rnd.uniform(-30, 30) * s, rnd.uniform(0, 70) * s * (1 - abs(rnd.uniform(-0.3, 0.3)))
        out += line(x, y, x + dx, y + dy, stroke='#8a6a4a', sw=0.6)
    for k in range(n):
        rnd2 = random.Random(int(x) + k)
        dx, dy = rnd2.uniform(-30, 30) * s, rnd2.uniform(10, 75) * s
        out += pist_drupe(x + dx, y + dy, s, rnd2.choice(['#e8a0a0', '#d88a90', '#f0c0b0']))
    return out


def pistatxer():
    hoja = frame(pist_leaf(150, 280, 0, 1.2) + callout(190, 215, 225, 150, '3–5 folíolos', 'start')
                 + callout(150, 280, 200, 292, 'huele a resina', 'start'), 'Hoja', 'Compuesta, caduca')
    m = line(90, 290, 90, 130, stroke='#8a6a4a', sw=2)
    rnd = random.Random(5)
    for k in range(40):
        m += circle(90 + rnd.uniform(-18, 18), 130 + rnd.uniform(-60, 30), rnd.uniform(2.5, 4), fill=rnd.choice(['#a83a3a', '#c86a4a', '#e0c050']), stroke=INK, sw=0.3)
    h = line(215, 290, 215, 120, stroke='#8a6a4a', sw=2)
    for k in range(14):
        h += line(215, 140 + k * 5, 215 + rnd.uniform(-34, 34), 90 + k * 9, stroke='#8a6a4a', sw=0.5)
        h += circle(215 + rnd.uniform(-34, 34), 90 + k * 9, 3, fill='#c84a4a', stroke=INK, sw=0.3)
    flor = frame(m + h + text(90, 275, 'MACHO', 11, 'middle', weight='bold') + text(90, 288, 'polen', 10, 'middle')
                 + text(215, 275, 'HEMBRA', 11, 'middle', weight='bold') + text(215, 288, 'da fruto', 10, 'middle'), 'Flor', 'Sin pétalos; árboles distintos')
    tallo = frame(bark_panel(False, '#9a8a7a') + text(222, 185, 'corteza gris,', 10, 'middle') + text(222, 198, 'rugosa con los años', 10, 'middle'),
                  'Tronco', 'Gris')
    raiz = frame(root_panel('pivotante', '#c9a46a', W=12, L=170, base=shoot_base(150, 110, '#8a7a6a', 30, woody=True),
                            labels=((150, 200, 205, 250, 'raíz MUY profunda'),)), 'Raíz', 'Aguanta la sequía')
    fruto = frame(line(110, 60, 110, 90, stroke='#8a6a4a', sw=2) + pist_cluster(110, 90, 1.2) + pist_nut(240, 140, 1.7)
                  + callout(240, 100, 250, 66, 'cáscara ABIERTA') + text(240, 200, 'pistacho', 10.5, 'middle') + text(110, 290, 'racimo de drupas rosadas', 10.5, 'middle'),
                  'Fruto', 'Septiembre')
    left = ''.join(pist_nut(90 + (k % 3) * 60, 140 + (k // 3) * 80, 1.15) for k in range(6)) + text(150, 45, 'cáscara clara, abierta', 11.5, 'middle', fill=OK, weight='bold')
    right = ''.join(pist_nut(90 + (k % 3) * 60, 140 + (k // 3) * 80, 1.15, mold=True) for k in range(6)) + text(150, 45, 'MOHO, manchas, arrugas', 11.5, 'middle', fill=DANG, weight='bold')
    evitar = evitar_plate(left, right, 'Sano', 'Mohoso', 'Qué evitar: pistachos mohosos', danger=True,
                          left_sub='pelado y secado el mismo día', right_sub='aflatoxinas: a la basura')
    return {
        'hoja': (hoja, 'Hojas compuestas con 3–5 folíolos grandes, ovalados y duros, que huelen a resina. Se caen en otoño.'),
        'flor': (flor, 'Flores sin pétalos, en racimos rojizos. Unos árboles son macho (dan polen) y otros hembra (dan fruto): hacen falta los dos.'),
        'tallo': (tallo, 'Tronco de corteza gris que se vuelve rugosa con los años.'),
        'raiz': (raiz, 'Raíz pivotante muy profunda: por eso aguanta la sequía.'),
        'fruto': (fruto, 'Racimos de drupas rosadas; dentro, la cáscara se abre sola y deja ver el pistacho verde.'),
        'evitar': (evitar, ['Los pistachos mohosos, manchados o arrugados pueden llevar aflatoxinas, que dañan el hígado y causan cáncer: tíralos, también para los animales.', 'Pela y seca la cosecha el mismo día.']),
    }


# ------------------------------------------------------------ DATILER
def frond(x, y, a=0, s=1, L=200, color='#7a9a7a', spines=True):
    out = line(*at((0, 0), x, y, a, s), *at((0, -L), x, y, a, s), stroke=dark(color, 0.4), sw=2 * s)
    n = 20
    for k in range(n):
        t = k / n
        ln = (14 if t < 0.15 else 46 * math.sin(math.pi * (0.25 + 0.7 * t))) * s
        for side in (-1, 1):
            bx, by = at((0, -L * (0.05 + 0.92 * t)), x, y, a, s)
            ang = a + side * (0.9 - 0.3 * t)
            ex, ey = bx + ln * math.sin(ang), by - ln * math.cos(ang)
            if t < 0.15 and spines:
                out += line(bx, by, ex, ey, stroke='#8a6a3a', sw=1.6 * s)
            else:
                out += line(bx, by, ex, ey, stroke=color, sw=3.2 * s) + line(bx, by, ex, ey, stroke=dark(color, 0.3), sw=0.5 * s)
    return out


def trunk(x, y, w=28, h=200, s=1, color='#a08060'):
    out = path(f'M{f(x - w * s)} {f(y)} L{f(x - w * s)} {f(y - h * s)} L{f(x + w * s)} {f(y - h * s)} L{f(x + w * s)} {f(y)} Z', fill=color, stroke=INK, sw=1)
    rows = int(h / 16)
    for r in range(rows):
        yy = y - r * 16 * s
        off = (r % 2) * 0.5
        for c in range(-2, 3):
            cx = x + (c + off) * w * 0.5 * s
            if abs(cx - x) < w * s:
                out += path(f'M{f(cx - 7 * s)} {f(yy)} L{f(cx)} {f(yy - 12 * s)} L{f(cx + 7 * s)} {f(yy)}', stroke=dark(color, 0.35), sw=0.8)
    return out


def date_cluster(x, y, s=1, color='#a8582a', n=26):
    out = ''
    rnd = random.Random(int(x * 7))
    for k in range(9):
        out += path(smooth([(x, y), (x + (k - 4) * 8 * s, y + 30 * s), (x + (k - 4) * 12 * s, y + 70 * s)], False), stroke='#d8a040', sw=1.4 * s)
    for k in range(n):
        j = k % 9
        t = 0.35 + 0.65 * rnd.random()
        dx = (j - 4) * 12 * s * t + rnd.uniform(-3, 3) * s
        dy = 70 * s * t + rnd.uniform(-4, 4) * s
        out += ellipse(x + dx, y + dy, 5 * s, 9 * s, rnd.uniform(-0.3, 0.3), fill=color, stroke=INK, sw=0.5)
    return out


def palm(x, y, s=1, thick=False, suckers=True):
    w = 44 if thick else 18
    h = 150 if thick else 190
    color = '#7a9a3a' if thick else '#8aa090'
    out = trunk(x, y, w, h, s, '#9a7a5a' if thick else '#a08868')
    top = y - h * s
    n = 16 if thick else 10
    for k in range(n):
        a = -1.6 + 3.2 * k / (n - 1)
        out += frond(x, top, a, s * (0.55 if thick else 0.6), 150, color, spines=False)
    if suckers:
        for dx in (-34, 30):
            for a in (-0.6, 0, 0.6):
                out += frond(x + dx * s, y, a + (0.3 if dx > 0 else -0.3), s * 0.25, 120, color, spines=False)
    return out


def datiler():
    hoja = frame(frond(150, 292, 0.25, 1.2, 205) + callout(160, 270, 210, 290, 'ESPINAS en la base', 'start')
                 + callout(185, 120, 235, 70, 'verde grisáceo', 'start'), 'Hoja', 'Como una pluma, de 3–6 m')
    m = path('M90 290 L90 170', stroke='#c8a050', sw=3) + path('M80 175 Q90 90 100 175 Z', fill='#c8a86a', stroke=INK, sw=0.8)
    for k in range(9):
        m += path(smooth([(90, 160), (90 + (k - 4) * 6, 130), (90 + (k - 4) * 10, 95)], False), stroke='#f0e4b0', sw=4)
    h = path('M215 290 L215 170', stroke='#c8a050', sw=3)
    for k in range(9):
        h += path(smooth([(215, 170), (215 + (k - 4) * 9, 135), (215 + (k - 4) * 14, 100)], False), stroke='#e8c060', sw=1.2)
        for j in range(4):
            h += circle(215 + (k - 4) * (9 + j * 1.5), 160 - j * 16, 2.4, fill='#f0e8c0', stroke=INK, sw=0.3)
    flor = frame(m + h + text(90, 275, 'MACHO', 11, 'middle', weight='bold') + text(90, 288, 'flores apretadas', 10, 'middle')
                 + text(215, 275, 'HEMBRA', 11, 'middle', weight='bold') + text(215, 288, 'da dátiles', 10, 'middle'), 'Flor', 'Palmeras distintas')
    tallo = frame(trunk(130, 290, 26, 230) + frond(185, 290, 0.5, 0.35, 120, '#8aa090', spines=False) + frond(185, 290, 0.05, 0.35, 120, '#8aa090', spines=False)
                  + callout(190, 255, 240, 200, 'HIJUELO', 'start') + callout(150, 120, 230, 90, 'bases de las hojas', 'start'), 'Tronco', 'Delgado, con hijuelos')
    raiz = frame(root_panel('fibrosa', '#c9a46a', W=10, base=shoot_base(150, 110, '#a08868', 30, woody=True),
                            labels=((150, 150, 210, 250, 'muchas raíces finas'),)), 'Raíz', 'Fasciculada, profunda')
    fruto = frame(path('M150 70 L150 110', stroke='#d8a040', sw=3) + date_cluster(150, 110, 1.8) + text(150, 290, 'racimo de dátiles', 10.5, 'middle'),
                  'Fruto', 'Otoño')
    left = palm(150, 290, 0.9, thick=False, suckers=True) + text(150, 45, 'tronco DELGADO, hijuelos', 11.5, 'middle', fill=OK, weight='bold')
    right = palm(150, 290, 0.9, thick=True, suckers=False) + text(150, 45, 'tronco GRUESO, copa densa', 11.5, 'middle', fill=WARN, weight='bold')
    evitar = evitar_plate(left, right, 'Datilera', 'Palmera canaria', 'Cómo distinguirla de la canaria', danger=False, neutral=True,
                          left_sub='Phoenix dactylifera', right_sub='dátiles pequeños, sin carne')
    return {
        'hoja': (hoja, 'Hojas como plumas, de 3–6 m, verde grisáceo, con espinas muy duras en la base.'),
        'flor': (flor, 'Hay palmeras macho y hembra. Las flores salen en racimos de una vaina; las hembras se polinizan a mano.'),
        'tallo': (tallo, 'Tronco delgado cubierto de las bases de las hojas viejas, con hijuelos al pie.'),
        'raiz': (raiz, 'Muchas raíces finas que bajan hasta el agua.'),
        'fruto': (fruto, 'Dátiles en grandes racimos, que maduran en otoño.'),
        'evitar': (evitar, ['La palmera canaria tiene el tronco mucho más grueso, la copa más densa y verde oscuro, no echa hijuelos y da dátiles pequeños y casi sin carne.', 'Cuidado con las espinas: guantes y gafas.']),
    }


SPECS = {'alvocat': alvocat, 'pistatxer': pistatxer, 'datiler': datiler}
