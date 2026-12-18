from gen import *
from p44 import celery_leaf, hemlock_rosette
from p43 import silique
import math, random

OK = '#4f7a3a'
DANG = '#b3261e'
WARN = '#a07a20'


# ------------------------------------------------------------ API RAVE
def celeriac_bulb(x, y, s=1, leaves=True):
    out = ''
    if leaves:
        for a in (-0.6, -0.25, 0.1, 0.45):
            out += celery_leaf(x, y - 30 * s, a, 0.55 * s, stalk='#b8d098', ls=0.5)
    pts = [(-44, -30), (-50, 0), (-40, 30), (-14, 44), (14, 44), (40, 30), (50, 0), (44, -30), (20, -40), (-20, -40)]
    out += path(smooth(tf(pts, x, y, 0, s)), fill='#d8ccaa', stroke=INK, sw=1)
    rnd = random.Random(int(x))
    for _ in range(18):
        a = rnd.uniform(0.2, math.pi - 0.2)
        px, py = x + 46 * s * math.cos(a), y + 30 * s * math.sin(a)
        out += path(smooth([(px, py), (px + rnd.uniform(-14, 14) * s, py + rnd.uniform(10, 26) * s), (px + rnd.uniform(-20, 20) * s, py + rnd.uniform(26, 46) * s)], False), stroke='#b8a888', sw=0.8)
    for k in range(5):
        out += path(f'M{f(x - 36 * s)} {f(y - 20 * s + k * 12 * s)} q{f(36 * s)} {f(6 * s)} {f(72 * s)} 0', stroke='#b8a888', sw=0.6)
    return out


def api_rave():
    hoja = frame(celery_leaf(150, 292, 0, 1.6, stalk='#b8d098', ls=0.45) + callout(110, 120, 30, 60, 'hoja de APIO', 'start')
                 + callout(150, 250, 200, 292, 'rabillo hueco, fino'), 'Hoja', 'Compuesta, brillante')
    flor = frame(path('M100 290 L100 150', stroke='#8aa07a', sw=3) + umbel(100, 150, 46, 9, '#f0f0dc', 6, 1.4)
                 + radial_flower(225, 170, 26, 5, '#f0f0dc', 'oval', center='#c8d8a0', cr=5)
                 + callout(225, 200, 262, 270, 'florecilla (aumentada)') + callout(100, 140, 40, 60, 'umbelas blanco verdosas', 'start'),
                 'Flor', 'Solo el 2.º año')
    tallo = frame(stem_panel('redondo', color='#9ab07a', nodes='ninguno', hollow=True, ribs=6, label_sec='Corte: hueco',
                             labels=((112, 200, 172, 250, 'rabillos huecos'),)), 'Tallo', 'Muy corto')
    raiz = frame(soil(170) + celeriac_bulb(150, 190, 1.3, leaves=False) + callout(150, 150, 210, 70, 'BOLA rugosa, medio enterrada', 'start')
                 + callout(170, 250, 220, 285, 'raicillas', 'start'), 'Raíz', 'Engrosada')
    fr = ''
    for k in range(6):
        cx, cy = 80 + (k % 3) * 60, 150 + (k // 3) * 80
        fr += ellipse(cx, cy, 8, 10, 0, fill='#a89a6a', stroke=INK, sw=0.6)
        for d in (-3, 0, 3):
            fr += line(cx + d, cy - 9, cx + d, cy + 9, stroke='#d8d0a8', sw=0.6)
    fruto = frame(fr + callout(200, 230, 230, 280, 'frutitos con costillas'), 'Fruto', 'Frutitos diminutos')
    left = soil(200) + celeriac_bulb(150, 215, 1.0) + text(150, 45, 'SEMBRADO; bola; huele a apio', 11, 'middle', fill=OK, weight='bold')
    right = hemlock_rosette(150, 285, 1.2) + text(150, 45, 'muy DIVIDIDA; manchas PÚRPURA', 11, 'middle', fill=DANG, weight='bold')
    evitar = evitar_plate(left, right, 'Apionabo', 'Cicuta', 'Qué evitar: cicuta, MORTAL', danger=True,
                          left_sub='solo el del huerto', right_sub='Conium; huele a ratón')
    return {
        'hoja': (hoja, 'Hojas de apio, divididas en folíolos dentados y brillantes, con rabillos huecos y finos.'),
        'flor': (flor, 'Si se espiga el segundo año, sombrillas de florecillas blanco verdosas.'),
        'tallo': (tallo, 'El tallo es muy corto: las hojas salen de lo alto de la bola.'),
        'raiz': (raiz, 'Bola de 10–15 cm, rugosa y llena de raicillas, medio enterrada: es lo que se come.'),
        'fruto': (fruto, 'Frutitos diminutos con costillas.'),
        'evitar': (evitar, ['PELIGRO MORTAL: la cicuta puede nacer en el huerto; tiene las hojas muy divididas, como de perejil fino, y manchas púrpura.', 'Come solo apionabos que hayas sembrado. Alérgeno como el apio.']),
    }


# ------------------------------------------------------------ COL XINESA
def napa(x, y, s=1):
    out = ''
    for k, (dx, w) in enumerate(((-26, 30), (26, 30), (-14, 32), (14, 32), (0, 30))):
        pts = [(dx - w * 0.5, 0), (dx - w, -60), (dx - w * 0.9, -120), (dx - w * 0.4, -160), (dx + w * 0.4, -160), (dx + w * 0.9, -120), (dx + w, -60), (dx + w * 0.5, 0)]
        out += path(smooth(tf(pts, x, y, 0, s)), fill='#d8e8b0' if k < 4 else '#c8e098', stroke=INK, sw=0.8)
        out += path(poly(tf([(dx - 5, 0), (dx - 6, -110), (dx + 6, -110), (dx + 5, 0)], x, y, 0, s)), fill='#f4f4ea', stroke='none')
        for j in range(5):
            out += path(f'M{f(x + (dx - w * 0.7) * s)} {f(y - (40 + j * 22) * s)} q{f(w * 0.3 * s)} {f(-6 * s)} {f(w * 0.7 * s)} 0', stroke='#a8c080', sw=0.6)
    return out


def pakchoi(x, y, s=1):
    out = ''
    for a in (-0.55, -0.3, -0.1, 0.1, 0.3, 0.55):
        st = at((0, -60), x, y, a, s)
        out += path(poly(tf([(-6, 0), (-8, -60), (8, -60), (6, 0)], x, y, a, s)), fill='#f0f4e6', stroke=INK, sw=0.7)
        out += leaf(st[0], st[1], a, 0.8 * s, 90, 50, 'ovada', 'entero', color='#3f7a3a', pairs=5, petiole=0, sw=0.8)
    return out


def col_xinesa():
    hoja = frame(napa(95, 290, 0.75) + pakchoi(220, 290, 0.75) + text(95, 70, 'col china', 10.5, 'middle', weight='bold')
                 + text(220, 70, 'pak choi', 10.5, 'middle', weight='bold'), 'Hoja', 'Dos tipos')
    fl = line(150, 290, 150, 80, stroke='#7aa05a', sw=2.5)
    for k in range(8):
        fl += radial_flower(150 + (k % 2 * 2 - 1) * 14, 90 + k * 12, 8, 4, '#f2d21a', 'ancho', center='#c8b030', cr=2)
    for k in range(3):
        fl += silique(150 + (k - 1) * 26, 290, (k - 1) * 0.4, 0.5)
    flor = frame(fl + callout(166, 100, 220, 64, '4 pétalos EN CRUZ', 'start'), 'Flor', 'Si se espiga')
    tallo = frame(napa(150, 275, 1.0) + text(150, 294, 'nervio central ANCHO y blanco', 10.5, 'middle'), 'Cogollo', 'Alargado y apretado')
    raiz = frame(root_panel('pivotante', '#e0d4b8', W=8, base=shoot_base(150, 110, '#c8e098', 30), labels=((150, 175, 210, 250, 'raíz fina, delicada'),)),
                 'Raíz', 'No le gusta el trasplante')
    fruto = frame(silique(100, 260, -0.2, 1.2) + silique(150, 260, 0, 1.2) + silique(200, 260, 0.2, 1.2)
                  + callout(150, 160, 210, 90, 'silicuas', 'start'), 'Fruto', 'Silicuas')
    left = napa(150, 285, 0.95) + text(150, 45, 'OTOÑO: cogollo firme', 12, 'middle', fill=OK, weight='bold')
    right = line(150, 285, 150, 80, stroke='#7aa05a', sw=3) + pakchoi(150, 285, 0.6)
    for k in range(8):
        right += radial_flower(150 + (k % 2 * 2 - 1) * 12, 90 + k * 10, 7, 4, '#f2d21a', 'ancho', center='#c8b030', cr=2)
    right += text(150, 45, 'PRIMAVERA: se espiga', 12, 'middle', fill=WARN, weight='bold')
    evitar = evitar_plate(left, right, 'A punto', 'Espigada', 'Siémbrala en otoño', danger=False,
                          left_sub='siembra en ago.–sep.', right_sub='dura y amarga')
    return {
        'hoja': (hoja, 'Col china: cogollo alargado de hojas verde claro y arrugadas con nervio blanco ancho. Pak choi: roseta abierta de hojas lisas con pencas gruesas.'),
        'flor': (flor, 'Si se espiga, flores amarillas de 4 pétalos en cruz.'),
        'tallo': (tallo, 'El cogollo de la col china: alargado y apretado, con el nervio central ancho y blanco.'),
        'raiz': (raiz, 'Raíz pivotante fina: trasplántala con cuidado.'),
        'fruto': (fruto, 'Silicuas con semillas redondas.'),
        'evitar': (evitar, ['Sembrada en primavera, con días largos y calor, se espiga enseguida y amarga.', 'Siémbrala en agosto–septiembre.']),
    }


# ------------------------------------------------------------ FAJOL
def heart_arrow(x, y, a=0, s=1, color='#5f8a45'):
    pts = [(0, 0), (10, 4), (24, 6), (20, -20), (10, -50), (0, -70), (-10, -50), (-20, -20), (-24, 6), (-10, 4)]
    out = line(*at((0, 0), x, y, a, s), *at((0, 24), x, y, a, s), stroke='#b0504a', sw=1.2 * s)
    out += path(smooth(tf(pts, x, y, a, s)), fill=color, stroke=INK, sw=0.8)
    out += line(*at((0, 0), x, y, a, s), *at((0, -64), x, y, a, s), stroke=dark(color, 0.35), sw=0.6)
    return out


def buck_cluster(x, y, s=1):
    out = ''
    for k in range(9):
        a = k * 0.7
        out += radial_flower(x + 9 * s * math.cos(a) * (k % 3) / 2, y + 9 * s * math.sin(a) * (k % 3) / 2, 4 * s, 5, '#f8eef0', 'oval', center='#e8b8c0', cr=1.2 * s)
    return out


def buck_seed(x, y, s=1, color='#4a3a2a'):
    return path(poly(tf([(0, -12), (7, 6), (-7, 6)], x, y, 0, s)), fill=color, stroke=INK, sw=0.6) + line(x, y - 12 * s, x, y + 6 * s, stroke=light(color, 0.3), sw=0.5)


def buck_plant(x, y, s=1):
    out = path(smooth([(x, y), (x + 4 * s, y - 90 * s), (x - 2 * s, y - 180 * s)], False), stroke='#b0504a', sw=3 * s)
    for k, (h, a) in enumerate(((40, -1.0), (80, 1.0), (120, -0.9))):
        out += heart_arrow(x, y - h * s, a, 0.7 * s)
    for (dx, dy) in ((-20, -180), (14, -190), (0, -150)):
        out += buck_cluster(x + dx * s, y + dy * s, s)
    return out


def bindweed(x, y, s=1):
    out = path(smooth([(x - 40 * s, y), (x + 20 * s, y - 60 * s), (x - 20 * s, y - 120 * s), (x + 20 * s, y - 180 * s)], False), stroke='#7a8a5a', sw=2 * s)
    for k, (dx, h, a) in enumerate(((10, 50, 1.2), (-12, 100, -1.2), (12, 150, 1.0))):
        out += heart_arrow(x + dx * s, y - h * s, a, 0.55 * s, '#6a9a5a')
    for k in range(5):
        out += buck_seed(x + (k - 2) * 12 * s, y - 20 * s, 0.6 * s, '#1e1e1e')
    return out


def fajol():
    hoja = frame(heart_arrow(150, 260, 0, 2.6) + callout(150, 140, 220, 80, 'en CORAZÓN o flecha', 'start'), 'Hoja', 'Alterna')
    flor = frame(line(150, 290, 150, 160, stroke='#b0504a', sw=2) + buck_cluster(150, 130, 4.0) + callout(170, 120, 220, 64, 'ramilletes blancos o rosados', 'start')
                 + text(150, 250, 'muy visitada por las abejas', 10, 'middle'), 'Flor', 'Verano')
    tallo = frame(stem_panel('redondo', color='#b0504a', nodes='alternas', hollow=True, label_sec='Corte: hueco',
                             labels=((112, 200, 172, 250, 'ROJIZO y ramoso'),)), 'Tallo', 'Rojizo')
    raiz = frame(root_panel('pivotante', '#e0d4b8', W=8, base=shoot_base(150, 110, '#b0504a', 30), labels=((150, 175, 210, 250, 'raíz pivotante'),)),
                 'Raíz', 'Pivotante')
    fruto = frame(''.join(buck_seed(70 + k * 40, 170, 2.0) for k in range(5)) + callout(150, 180, 150, 260, 'semillas TRIANGULARES', 'start'),
                  'Fruto', 'Como pequeños hayucos')
    left = buck_plant(150, 285, 1.0) + text(150, 45, 'erguida; flores en ramillete', 11.5, 'middle', fill=OK, weight='bold')
    right = bindweed(150, 285, 1.0) + text(150, 45, 'trepadora; semillas pequeñas', 11.5, 'middle', fill=WARN, weight='bold')
    evitar = evitar_plate(left, right, 'Alforfón', 'Correhuela negra', 'Cómo distinguirlo de la correhuela negra', danger=False, neutral=True,
                          left_sub='Fagopyrum esculentum', right_sub='Fallopia convolvulus')
    return {
        'hoja': (hoja, 'Hojas alternas en forma de corazón o de flecha.'),
        'flor': (flor, 'Ramilletes de flores pequeñas blancas o rosadas, muy visitadas por las abejas.'),
        'tallo': (tallo, 'Tallo rojizo, hueco y ramoso.'),
        'raiz': (raiz, 'Raíz pivotante.'),
        'fruto': (fruto, 'Semillas triangulares pardo oscuras, como pequeños hayucos.'),
        'evitar': (evitar, ['La correhuela negra, mala hierba trepadora, tiene hojas parecidas y semillas negras triangulares más pequeñas.', 'Criba siempre el grano: en los campos puede haber estramonio, muy tóxico.']),
    }


SPECS = {'api-rave': api_rave, 'col-xinesa': col_xinesa, 'fajol': fajol}
