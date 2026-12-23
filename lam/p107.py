from h6 import *
from p25 import sorghum_plant
from p39 import corn_plant
from p51 import wheat_spike, cereal_plant
from p54 import black_seed

GR = '#8aa860'


def mil_leaf(x, y, a=0, s=1, hairy=False, mid='#c8dca8', col='#7aa850'):
    pts = [(-5, 0), (-10, -50), (-8, -120), (0, -170), (8, -120), (10, -50), (5, 0)]
    out = path(smooth(tf(pts, x, y, a, s)), fill=col, stroke=INK, sw=1) + line(*at((0, 0), x, y, a, s), *at((0, -164), x, y, a, s), stroke=mid, sw=3 * s)
    if hairy:
        for k in range(16):
            for sd in (-1, 1):
                w = 9.5 * math.sin(math.pi * min(1, 0.25 + k / 22))
                p, q = at((sd * w, -10 - k * 9), x, y, a, s), at((sd * (w + 7), -14 - k * 9), x, y, a, s)
                out += line(p[0], p[1], q[0], q[1], stroke='#a8a890', sw=0.7)
    return out


def mil_panicle(x, y, s=1, color='#e8c850'):
    out = ''
    for k in range(11):
        a = 0.15 + k * 0.17
        L = (74 - abs(k - 5) * 3) * s
        pts = [(x, y), (x + L * 0.5 * math.sin(a * 0.6), y - L * 0.55 * math.cos(a * 0.6)), (x + L * math.sin(a), y - L * 0.62 * math.cos(a) + 12 * s), (x + (L + 14 * s) * math.sin(a), y - L * 0.3 * math.cos(a) + 40 * s)]
        out += curve(pts, '#a8a060', 1.1 * s)
        for j in range(5):
            t = 0.45 + j * 0.13
            i = min(2, int(t * 3))
            f_ = t * 3 - i
            px, py = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f_, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f_
            out += circle(px + (-1) ** j * 3 * s, py + 3 * s, 3.4 * s, fill=color, stroke=INK, sw=0.4)
    return out


def mil_plant(x, y, s=1):
    out = ''
    for (dx, h) in ((-26, 130), (4, 160), (30, 126)):
        out += curve([(x, y), (x + dx * 0.4 * s, y - h * 0.5 * s), (x + dx * s, y - h * s)], GR, 2.6 * s) + mil_leaf(x + dx * 0.3 * s, y - h * 0.32 * s, -0.8 if dx < 5 else 0.8, 0.46 * s) + mil_leaf(x + dx * 0.5 * s, y - h * 0.55 * s, 0.7 if dx < 5 else -0.7, 0.4 * s)
        out += mil_panicle(x + dx * s, y - h * s, 0.62 * s)
    return out


def grains(cols, y=160, r=11):
    return ''.join(circle(70 + (k % 6) * 32, y + (k // 6) * 32, r, fill=cols[k % len(cols)], stroke=INK, sw=0.9) + circle(66 + (k % 6) * 32, y - 4 + (k // 6) * 32, r * 0.25, fill='#ffffff', stroke='none') for k in range(12))


def mill():
    return pack(
        hoja=(mil_leaf(150, 285, 0, 1.25, True) + T(180, 'PELUDA', 10.5, 226), 'Hoja', 'Ancha y peluda', 'Hojas anchas con pelos largos, sobre todo en la vaina que abraza el tallo.'),
        flor=(curve([(100, 292), (104, 200), (110, 140)], GR, 5) + mil_panicle(110, 146, 1.5), 'Espiga', 'Cuelga hacia un lado', 'Panícula abierta que cuelga hacia un lado por el peso del grano.'),
        tallo=(mil_plant(150, 288, 1.1), 'Planta', 'De 60 a 120 cm', 'Crece en solo tres meses. Es el cereal más rápido.'),
        raiz=(root_panel('fibrosa', '#d8c8a0', base=shoot_base(150, 110, GR, 50), L=100), 'Raíz', 'Superficial', 'Raíces finas. Necesita poca agua, pero no hierbas a su lado el primer mes.'),
        fruto=(grains(['#ecca50', '#f4e8c0', '#c86a40']) + T(240, 'REDONDOS, de 2–3 mm') + T(260, 'hay que pelarlos', 10), 'Grano', 'Bolitas brillantes', 'Granos redondos y brillantes, amarillos, blancos o rojos. Cómpralo pelado.'),
        evitar=(ev(grains(['#ecca50'], 120, 13) + T(222, 'bolitas lisas', 13), 'bolitas AMARILLAS', 'Mijo', 'Panicum miliaceum', ''.join(black_seed(70 + (k % 6) * 32, 120 + (k // 6) * 32, 2.4, k) for k in range(12)) + T(222, 'en forma de riñón', 13), 'NEGRAS: fuera', 'Estramonio', 'Datura: MORTAL', 'Qué evitar: semillas negras'),
                ['En la cosecha puede colarse estramonio. Criba siempre y quita cualquier semilla negra.', 'Sin gluten, pero con celiaquía cómpralo solo si pone «sin gluten».']))


def sor_head(x, y, s=1, color='#b86a40'):
    out = ''
    for r in range(13):
        w = 34 * math.sin(math.pi * (0.12 + 0.82 * r / 12)) ** 0.7
        n = max(3, int(w / 5))
        for k in range(n):
            dx = -w + 2 * w * k / (n - 1)
            out += circle(x + dx * s, y - r * 8.5 * s - (k % 2) * 3 * s, 5.4 * s, fill=(color, light(color, 0.25), dark(color, 0.12))[(r + k) % 3], stroke=INK, sw=0.5)
    return out


def sor_plant(x, y, s=1):
    out = line(x, y, x, y - 170 * s, stroke='#9ab878', sw=5 * s)
    for k in range(5):
        sd = (-1) ** k
        out += mil_leaf(x, y - (20 + k * 28) * s, sd * 0.85, 0.62 * s, False, '#ffffff')
    return out + sor_head(x, y - 166 * s, 0.52 * s)


def melca():
    br = line(20, 236, 280, 236, stroke='#b8a070', sw=2)
    for k in range(6):
        br += line(50 + k * 40, 236, 50 + k * 40, 200, stroke='#9ab878', sw=3) + mil_leaf(50 + k * 40, 210, -0.3, 0.26, False, '#ffffff') + mil_leaf(50 + k * 40, 210, 0.35, 0.26, False, '#ffffff')
    br += T(110, 'BROTES y hojas jóvenes:', 11.5, 150, True, DANG) + T(130, 'CIANURO', 14, 150, True, DANG) + T(262, 'ni germinados ni pasto', 10.5) + T(278, 'con menos de 60 cm', 10.5)
    return pack(
        hoja=(mil_leaf(150, 288, 0, 1.3, False, '#ffffff') + T(180, 'nervio BLANCO', 10.5, 232), 'Hoja', 'Con el nervio blanco', 'Hojas como de maíz, con el nervio central blanco y cera azulada en el tallo.'),
        flor=(line(150, 292, 150, 200, stroke='#9ab878', sw=7) + sor_head(150, 214, 1.35), 'Espiga', 'Apretada en la punta', 'Panícula apretada en la punta con miles de granos.'),
        tallo=(sor_plant(150, 290, 1.1), 'Planta', 'Maíz sin mazorcas', 'Planta de 1 a 3 metros. Necesita la mitad de agua que el maíz.'),
        raiz=(root_panel('fibrosa', '#c8a878', base=shoot_base(150, 110, '#9ab878', 55), L=130), 'Raíz', 'Honda', 'Raíz muy extensa que aguanta la sequía. Deja la tierra cansada: después, legumbres.'),
        fruto=(br, 'Aviso', 'Los brotes matan', 'Los brotes, las hojas jóvenes y los rebrotes tras sequía o helada sueltan cianuro.'),
        evitar=(ev(sor_plant(150, 290, 0.95), 'grano MADURO y apretado', 'Sorgo', 'Sorghum bicolor', sorghum_plant(150, 290, 0.82), 'espiga ABIERTA; rizomas', 'Cañota', 'Sorghum halepense: tóxica', 'Qué evitar: cañota y brotes'),
                ['La cañota, mala hierba del maíz, suelta tanto o más cianuro. No la des al ganado.', 'Mareo, ahogo o vómitos tras comer germinados de sorgo: 112.']))


def spelt_spike(x, y, s=1, H=130, ergot=False, a=0):
    top = at((0, -H), x, y, a, s)
    out = line(x, y + 40 * s, top[0], top[1], stroke='#b89a50', sw=2 * s)
    for k in range(9):
        for sd in (-1, 1):
            p = at((sd * 5, -8 - k * (H - 12) / 9 - (6 if sd > 0 else 0)), x, y, a, s)
            out += path(smooth(tf([(0, 6), (-6, -2), (-5, -14), (0, -21), (5, -14), (6, -2)], p[0], p[1], a + sd * 0.3, s)), fill='#d8b468', stroke=INK, sw=0.7)
            if ergot and (k, sd) in ((2, 1), (5, -1), (7, 1)):
                out += path(smooth(tf([(-3, 4), (-5, -14), (0, -32), (4, -30), (5, -12), (3, 4)], p[0], p[1], a + sd * 0.7, s)), fill='#2a1a2a', stroke=INK, sw=0.7)
    return out


def espelta():
    gr = ''
    for k in range(3):
        gr += path(smooth([(74 + k * 34, 200), (62 + k * 34, 170), (66 + k * 34, 136), (76 + k * 34, 118), (86 + k * 34, 136), (88 + k * 34, 170)]), fill='#d8b468', stroke=INK, sw=1)
    gr += ''.join(ellipse(200 + k * 26, 162, 8, 19, 0, fill='#c88a48', stroke=INK, sw=1) + line(200 + k * 26, 146, 200 + k * 26, 178, stroke='#8a5a28', sw=1) for k in range(3)) + T(226, 'VESTIDO', 10.5, 108, True) + T(226, 'pelado', 10.5, 226) + T(262, 'lleva GLUTEN', 12, 150, True, DANG)
    return pack(
        hoja=(mil_leaf(150, 288, 0.04, 1.2, False, '#c8dca8', '#8ab068'), 'Hoja', 'De cereal', 'Hojas estrechas y largas, verde azuladas de joven.'),
        flor=(spelt_spike(150, 250, 1.35), 'Espiga', 'Larga y floja', 'Espiga larga, delgada y floja, que al madurar se parte en trozos.'),
        tallo=(cereal_plant(150, 288, 1.1), 'Planta', 'Alta, de 1 a 1,5 m', 'Más alta que el trigo común: se tumba si la tierra lleva mucho abono.'),
        raiz=(root_panel('fibrosa', '#d8c8a0', base=shoot_base(150, 110, '#c8b060', 55), L=120), 'Raíz', 'Fuerte', 'Raíz extensa: aguanta suelos pobres y fríos.'),
        fruto=(gr, 'Grano', 'Vestido', 'El grano queda dentro de la cáscara al trillar: hay que descascararlo en un molino.'),
        evitar=(ev(spelt_spike(150, 230, 1.2), 'espiga limpia', 'Espelta sana', 'con gluten: no celiacos', spelt_spike(150, 230, 1.2, 130, True), 'CUERNOS negros', 'Cornezuelo', 'Claviceps: MUY tóxico', 'Qué evitar: cornezuelo'),
                ['Quema las espigas con cuernos negros y no comas ese grano. Calambres, hormigueo o alucinaciones: 112.', 'Es un TRIGO: no es apta para celiacos ni alérgicos al trigo.']))


SPECS = {'mill': mill, 'melca': melca, 'espelta': espelta}
