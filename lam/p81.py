from gen import *
from p61 import holm_leaf, acorn
from p62 import wood_root
import math, random

OK = '#4f7a3a'
DANG = '#b3261e'
WARN = '#a07a20'


# ------------------------------------------------------------ SURERA
def cork_bark(x, y, w, h, s=1, stripped_from=None):
    """Tronco con corcho; si stripped_from, la parte baja (desde esa altura) está pelada y rojiza."""
    out = path(f'M{f(x - w)} {f(y)} L{f(x - w)} {f(y - h)} L{f(x + w)} {f(y - h)} L{f(x + w)} {f(y)} Z', fill='#a8a296', stroke=INK, sw=1.2)
    rnd = random.Random(int(x + h))
    for _ in range(int(h / 9)):
        yy = y - rnd.uniform(0, h)
        xx = x + rnd.uniform(-w * 0.8, w * 0.8)
        out += path(smooth([(xx, yy), (xx + rnd.uniform(-4, 4), yy - 10), (xx + rnd.uniform(-3, 3), yy - 22)], False), stroke='#6a6456', sw=1.6)
        out += line(xx - 6, yy - 10, xx + 6, yy - 12, stroke='#7a7466', sw=0.8)
    if stripped_from is not None:
        out += path(f'M{f(x - w)} {f(y)} L{f(x - w)} {f(y - stripped_from)} L{f(x + w)} {f(y - stripped_from)} L{f(x + w)} {f(y)} Z', fill='#b8562e', stroke=INK, sw=1.2)
        for k in range(6):
            xx = x - w + (k + 0.5) * (2 * w / 6)
            out += line(xx, y - 4, xx + 2, y - stripped_from + 6, stroke='#9a4626', sw=0.8)
        out += path(f'M{f(x - w)} {f(y - stripped_from)} L{f(x + w)} {f(y - stripped_from)}', stroke=INK, sw=2.4)
    return out


def holm_bark(x, y, w, h):
    out = path(f'M{f(x - w)} {f(y)} L{f(x - w)} {f(y - h)} L{f(x + w)} {f(y - h)} L{f(x + w)} {f(y)} Z', fill='#5a5048', stroke=INK, sw=1.2)
    for r in range(int(h / 14)):
        yy = y - r * 14
        off = (r % 2) * 7
        for c in range(-3, 4):
            xx = x + c * 14 + off
            if abs(xx - x) < w - 3:
                out += path(f'M{f(xx - 6)} {f(yy - 2)} L{f(xx + 6)} {f(yy - 2)} L{f(xx + 6)} {f(yy - 12)} L{f(xx - 6)} {f(yy - 12)} Z', fill='#6a6058', stroke='#3a342e', sw=0.6)
    return out


def surera():
    hoja = frame(holm_leaf(95, 270, -0.1, 2.2, spiny=True) + holm_leaf(205, 270, 0.1, 2.2, spiny=True, under=True)
                 + text(95, 90, 'por encima', 10.5, 'middle', weight='bold') + text(205, 90, 'por debajo', 10.5, 'middle', weight='bold')
                 + text(205, 106, 'gris y peluda', 10, 'middle'), 'Hoja', 'Perenne, dentada')
    fl = path('M60 290 Q150 220 250 130', stroke='#6a5a4a', sw=3)
    for t in (0.25, 0.45, 0.65):
        px, py = 60 + 190 * t, 290 - 160 * t
        fl += catkin(px, py, 1.1, 46, 7, '#d8c870', hang=True)
    fl += circle(232, 150, 4, fill='#9ab070', stroke=INK, sw=0.6)
    flor = frame(fl + callout(140, 270, 200, 290, 'amentos macho', 'start') + callout(234, 146, 250, 100, 'flor hembra', 'middle'), 'Flor', 'Primavera')
    tallo = frame(cork_bark(120, 290, 42, 235, stripped_from=110) + callout(150, 120, 215, 80, 'CORCHO grueso', 'start')
                  + callout(150, 230, 210, 260, 'recién pelado: ROJIZO', 'start'), 'Tronco', 'Con corcho')
    raiz = wood_root('raíz profunda', 'Leñosa; rebrota tras el fuego')
    fruto = frame(acorn(90, 170, 2.6) + acorn(190, 175, 2.2) + text(150, 270, 'bellotas; cúpula de escamas sueltas', 10.5, 'middle'), 'Fruto', 'Otoño')
    left = cork_bark(150, 290, 40, 220) + text(150, 45, 'corteza de CORCHO, blanda', 11.5, 'middle', fill=OK, weight='bold')
    right = holm_bark(150, 290, 40, 220) + text(150, 45, 'corteza dura, en cuadritos', 11.5, 'middle', fill=WARN, weight='bold')
    evitar = evitar_plate(left, right, 'Alcornoque', 'Encina', 'Alcornoque y encina: mira la corteza', danger=False, neutral=True,
                          left_sub='Quercus suber', right_sub='Quercus ilex; sin corcho')
    return {
        'hoja': (hoja, 'Hojas duras y dentadas, verde oscuro por encima y grises y peludas por debajo, como las de la encina.'),
        'flor': (flor, 'Amentos colgantes amarillentos (macho) y florecillas hembra discretas.'),
        'tallo': (tallo, 'Corteza de corcho gruesa, gris y blanda. Donde se ha pelado, el tronco queda rojizo y el corcho vuelve a crecer.'),
        'raiz': (raiz, 'Raíz leñosa y profunda; el árbol rebrota después de los incendios.'),
        'fruto': (fruto, 'Bellotas con una cúpula de escamas algo sueltas.'),
        'evitar': (evitar, ['La encina tiene hojas casi iguales, pero su corteza es dura y cuarteada, sin corcho.', 'El corcho solo lo pelan profesionales, con permiso y en verano.']),
    }


# ------------------------------------------------------------ AILANT
AIL = '#6f9a4e'


def ail_leaf(x, y, a=0, s=1, n=13, glands=True, color=AIL, L=230, lw=11, ll=34):
    out = line(*at((0, 14), x, y, a, s), *at((0, -L), x, y, a, s), stroke=INK, sw=1.3)
    pairs = n // 2
    for i in range(pairs):
        t = 0.08 + 0.85 * i / max(1, pairs - 1)
        bx, by = at((0, -L * t), x, y, a, s)
        for side in (-1, 1):
            out += leaf(bx, by, a + side * 1.25, s * 0.9, ll, lw, 'lanceolada', color=color, pairs=3, petiole=2, sw=0.8)
            if glands:
                g = at((side * 9, -L * t - 4), x, y, a, s)
                out += circle(g[0], g[1], 1.8 * s, fill='#e8c850', stroke=INK, sw=0.4)
    out += leaf(*at((0, -L), x, y, a, s), a, s * 0.9, ll, lw, 'lanceolada', color=color, pairs=3, petiole=2, sw=0.8)
    return out


def samara_tw(x, y, s=1, a=0, color='#c86a3a'):
    pts = [(-4, -18), (4, -16), (6, 0), (3, 18), (-4, 16), (-6, 0)]
    out = path(smooth(tf(pts, x, y, a, s)), fill=color, stroke=INK, sw=0.6)
    out += path(smooth(tf([(-3, -16), (3, 0), (-3, 16)], x, y, a, s), False), stroke=dark(color, 0.3), sw=0.5)
    c = at((0, 0), x, y, a, s)
    out += ellipse(c[0], c[1], 2.4 * s, 3.4 * s, a, fill='#7a4a2a', stroke='none')
    return out


def ailant():
    hoja = frame(ail_leaf(150, 292, 0, 0.98) + callout(160, 255, 215, 285, 'dientes con GLÁNDULA', 'start')
                 + callout(185, 150, 230, 100, '11–41 folíolos', 'start') + text(60, 100, '40–90 cm', 10.5, 'middle', weight='bold'), 'Hoja', 'Compuesta, enorme; huele mal')
    fl = path('M150 290 L150 180', stroke='#7a8a4a', sw=2)
    rnd = random.Random(7)
    for k in range(60):
        a = rnd.uniform(-1.3, 1.3)
        r = rnd.uniform(15, 85)
        fx, fy = 150 + r * math.sin(a), 180 - r * math.cos(a) * 0.9
        fl += circle(fx, fy, 2.6, fill='#d8d870', stroke=INK, sw=0.3)
    flor = frame(fl + callout(200, 140, 235, 80, 'panícula verde amarillenta', 'middle'), 'Flor', 'Principios de verano')
    bark = path('M80 290 L80 55 L140 55 L140 290 Z', fill='#b8b4a8', stroke=INK, sw=1.2)
    for k in range(9):
        yy = 70 + k * 25
        bark += path(f'M84 {yy} q12 4 26 0 q12 -4 26 0', stroke='#e8e4d8', sw=1.4)
    tallo = frame(bark + callout(140, 120, 205, 90, 'gris claro, lisa', 'start') + callout(140, 200, 205, 230, 'rayas claras', 'start'),
                  'Tronco', 'Crece muy rápido')
    raiz = frame(root_panel('lenosa', base=shoot_base(110, 110, woody=True, h=60), x=110, stolon=True,
                            labels=((210, 140, 215, 250, 'REBROTES de raíz'),))
                 + shoot_base(230, 110, '#7a8a4a', h=40), 'Raíz', 'Echa rebrotes')
    fr = path('M150 60 L150 100', stroke='#7a6a4a', sw=2)
    for k in range(18):
        a = -1.2 + 2.4 * (k % 6) / 5
        fr += samara_tw(150 + math.sin(a) * (40 + (k // 6) * 30), 120 + (k // 6) * 55, 1.6, a * 0.4, rnd.choice(['#c86a3a', '#d8904a', '#b8a050']))
    fruto = frame(fr + text(150, 292, 'sámaras retorcidas', 10.5, 'middle'), 'Fruto', 'Racimos colgantes')
    left = ail_leaf(150, 295, 0, 0.95) + text(150, 45, 'muchos folíolos; GLÁNDULA en la base', 10.5, 'middle', fill=OK, weight='bold')
    right = leaflet_set(150, 290, 0, 1.05, 7, 150, 22, 52, '#5a8a3a', 'entero', shape='eliptica') + text(150, 45, '5–9 folíolos grandes, sin glándula', 10.5, 'middle', fill=WARN, weight='bold')
    evitar = evitar_plate(left, right, 'Ailanto', 'Nogal', 'Cómo reconocer el ailanto', danger=False, neutral=True,
                          left_sub='invasor; savia irritante', right_sub='Juglans regia; huele a nuez')
    return {
        'hoja': (hoja, 'Hojas compuestas enormes, de 40–90 cm, con 11–41 folíolos; cada uno tiene en la base 1–2 dientes con una glándula. Huelen mal al estrujarlas.'),
        'flor': (flor, 'Grandes racimos de flores pequeñas verde amarillentas a principios de verano.'),
        'tallo': (tallo, 'Tronco de corteza gris clara y lisa, con rayas claras. Crece muy deprisa.'),
        'raiz': (raiz, 'Raíces extendidas que echan muchos rebrotes, sobre todo si se tala el árbol.'),
        'fruto': (fruto, 'Racimos colgantes de sámaras retorcidas, rojizas o pardas.'),
        'evitar': (evitar, ['El nogal tiene menos folíolos, más grandes, sin dientes con glándula, y huele a nuez.', 'Ailanto: guantes y gafas al cortarlo; la savia irrita.']),
    }


# ------------------------------------------------------------ TAMARIU
def scale_twig(x, y, a=0, s=1, L=120, color='#6f9a6a', stem='#a8584a'):
    out = path(smooth(tf([(0, 0), (4, -L * 0.5), (0, -L)], x, y, a, s), False), stroke=stem, sw=1.6 * s)
    for k in range(int(L / 6)):
        p = at((2 * math.sin(k), -k * 6), x, y, a, s)
        side = 1 if k % 2 else -1
        q = at((side * 4 + 2 * math.sin(k), -k * 6 - 5), x, y, a, s)
        out += path(f'M{f(p[0])} {f(p[1])} L{f(q[0])} {f(q[1])}', stroke=color, sw=2.2 * s)
    return out


def pink_spike(x, y, a=0, s=1, L=50, color='#e8a0c0'):
    out = line(*at((0, 0), x, y, a, s), *at((0, -L), x, y, a, s), stroke='#a8584a', sw=1 * s)
    for k in range(int(L / 3)):
        p = at(((k % 2) * 3 - 1.5, -k * 3), x, y, a, s)
        out += circle(p[0], p[1], 2.2 * s, fill=color, stroke=dark(color, 0.3), sw=0.3)
    return out


def cypress_twig(x, y, s=1):
    out = path(f'M{f(x)} {f(y)} L{f(x)} {f(y - 200 * s)}', stroke='#6a5a3a', sw=2 * s)
    for k in range(9):
        yy = y - 20 * s - k * 20 * s
        for side in (-1, 1):
            ln = (60 - k * 4) * s
            out += path(smooth([(x, yy), (x + side * ln * 0.5, yy - 10 * s), (x + side * ln, yy - 14 * s)], False), stroke='#2f5a3a', sw=5 * s)
    out += circle(x + 30 * s, y - 60 * s, 10 * s, fill='#8a8a6a', stroke=INK, sw=0.8) + circle(x - 34 * s, y - 100 * s, 10 * s, fill='#8a8a6a', stroke=INK, sw=0.8)
    return out


def tamariu():
    hoja = frame(scale_twig(150, 290, 0, 1.9, 120) + circle(220, 120, 42, fill='#fffdf6', stroke='#d9ceb2', sw=1)
                 + scale_twig(220, 160, 0, 3.0, 26) + text(220, 180, 'escamas de 1–3 mm', 10, 'middle'), 'Hoja', 'Escamas diminutas')
    fl = path('M150 290 Q140 200 150 120', stroke='#a8584a', sw=2.5)
    for (dx, dy, a) in ((-6, 200, -0.7), (-4, 170, 0.6), (-2, 140, -0.5), (0, 120, 0.2), (-8, 230, 0.8)):
        fl += pink_spike(150 + dx, dy, a, 1.6, 50)
    flor = frame(fl + callout(200, 130, 235, 85, 'espigas ROSADAS', 'start'), 'Flor', 'Primavera y verano')
    tallo = frame(path('M150 290 Q140 180 120 70', stroke='#8a4a3a', sw=10) + path('M148 200 Q190 150 230 120', stroke='#a8584a', sw=5)
                  + path('M138 140 Q100 110 70 100', stroke='#a8584a', sw=4) + callout(225, 124, 230, 200, 'ramas ROJIZAS', 'middle'), 'Tallo', 'Ramas finas')
    raiz = wood_root('raíces profundas; aguanta la sal', 'Fija orillas y dunas')
    fr = ''
    for k in range(5):
        cx = 70 + k * 42
        fr += ellipse(cx, 150, 5, 10, 0, fill='#b88a6a', stroke=INK, sw=0.6)
        for j in range(5):
            fr += line(cx, 140, cx - 10 + j * 5, 110, stroke='#c8c0b0', sw=0.6)
    fruto = frame(fr + text(150, 220, 'cápsulas diminutas;', 10.5, 'middle') + text(150, 236, 'semillas con pelos', 10.5, 'middle'), 'Fruto', 'Verano')
    left = scale_twig(120, 290, -0.1, 1.7, 120) + pink_spike(170, 200, 0.3, 1.5, 60) + text(150, 45, 'flores rosadas en espiga', 11.5, 'middle', fill=OK, weight='bold')
    right = cypress_twig(150, 290, 1.0) + text(150, 45, 'piñas redondas, sin flor rosa', 11.5, 'middle', fill=WARN, weight='bold')
    evitar = evitar_plate(left, right, 'Taray', 'Ciprés', 'Taray y ciprés', danger=False, neutral=True,
                          left_sub='riberas y marismas', right_sub='Cupressus; piñas pequeñas')
    return {
        'hoja': (hoja, 'Hojas diminutas como escamas, de 1–3 mm, pegadas a las ramitas; a veces con cristalitos de sal.'),
        'flor': (flor, 'Espigas finas y apretadas de florecillas rosadas o blancas.'),
        'tallo': (tallo, 'Ramas finas, largas, colgantes y rojizas.'),
        'raiz': (raiz, 'Raíces profundas que fijan orillas y dunas y aguantan el agua salada.'),
        'fruto': (fruto, 'Cápsulas diminutas con semillas de pelos blancos.'),
        'evitar': (evitar, ['El ciprés tiene ramitas parecidas, pero da piñas redondas y no flores rosadas en espiga.']),
    }


SPECS = {'surera': surera, 'ailant': ailant, 'tamariu': tamariu}
