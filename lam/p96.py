from h6 import *
from p24 import ramsons_leaf
from p77 import ramsons_plant, lily_of_valley
from p48 import colchicum
from p66 import senecio_plant


def all_ursi():
    base = ''
    # tres maneras de salir del suelo
    base += line(20, 262, 280, 262, stroke='#b8a070', sw=2)
    base += ramsons_leaf(40, 236, -0.18, 0.62) + ramsons_leaf(78, 236, 0.18, 0.62) + line(40, 236, 42, 262, stroke='#7a9a5a', sw=2.4) + line(78, 236, 76, 262, stroke='#7a9a5a', sw=2.4)
    base += lily_of_valley(150, 254, 0.5) + colchicum(240, 262, 0.62)
    base += T(278, 'AJO', 10.5, 58, True, OK) + T(291, 'hoja a hoja', 9.6, 58) + T(278, 'LIRIO', 10.5, 150, True, DANG) + T(291, 'dos abrazadas', 9.6, 150) + T(278, 'CÓLQUICO', 10.5, 240, True, DANG) + T(291, 'juntas en vaina', 9.6, 240)
    fl = line(150, 290, 150, 180, stroke='#7a9a5a', sw=4)
    for k in range(13):
        a = -math.pi / 2 + (k - 6) * 0.34
        r = 78 if k % 2 else 54
        ex, ey = 150 + r * math.cos(a), 176 + r * math.sin(a)
        fl += line(150, 178, ex, ey, stroke='#7a9a5a', sw=1.2) + radial_flower(ex, ey, 17, 6, '#ffffff', 'oval', center='#e8e8c0', cr=3, sw=0.8)
    fr = ''
    for cx in (100, 200):
        fr += line(cx, 230, cx, 190, stroke='#7a9a5a', sw=2)
        for (dx, dy) in ((-14, 0), (14, 0), (0, -16)):
            fr += circle(cx + dx, 172 + dy, 15, fill='#a8c070', stroke=INK, sw=0.9)
        fr += circle(cx, 168, 5, fill='#1e1a1e', stroke='none') if cx == 200 else ''
    return pack(
        hoja=(ramsons_leaf(150, 250, 0, 1.28) + callout(150, 270, 222, 284, 'rabillo PROPIO', 'middle') + T(70, 'blanda y mate por debajo', 10.5), 'Hoja', 'Una hoja, un rabillo', 'Hoja ancha en forma de lanza, blanda, con su propio rabillo que sale solo del suelo. Huele a ajo al romperla.'),
        flor=(fl + T(292, 'estrellas de 6 puntas', 10.5, 226), 'Flor', 'Bola de estrellas', 'Bola suelta de flores blancas en estrella de seis puntas, de abril a junio.'),
        tallo=(base, 'Cómo sale del suelo', 'La clave', 'Ajo de oso: cada hoja, sola con su rabillo. Lirio: dos hojas abrazadas en un tallo. Cólquico: varias juntas de una vaina, sin rabillo.'),
        raiz=(root_panel('fibrosa', '#d8c8a0', base=ramsons_leaf(150, 100, 0, 0.5), L=80) + ellipse(150, 128, 10, 24, 0, fill='#f8f4e8', stroke=INK, sw=1) + callout(158, 130, 222, 256, 'bulbo fino y blanco'), 'Raíz', 'Bulbo estrecho', 'Bulbo blanco, estrecho y alargado. Déjalo en la tierra para que rebrote.'),
        fruto=(fr + T(254, 'cápsula de 3 bolitas; semillas negras', 10.5), 'Fruto', 'Tres bolitas', 'Cápsulas de tres bolitas con semillas negras. En junio la planta desaparece.'),
        evitar=(ev(ramsons_plant(150, 280, 1.0), 'BLANDA; cada hoja, su rabillo', 'Ajo de oso', 'Allium ursinum', colchicum(150, 280, 1.0), 'TIESA y brillante; en vaina', 'Cólquico', 'Colchicum: MORTAL', 'Qué evitar: cólquico, MORTAL'),
                ['El OLOR no basta: tras la primera hoja, tus dedos huelen a ajo. Mira el rabillo de CADA hoja. Cocinarlo no quita el veneno.', 'También se confunde con el lirio de los valles y el vedegambre. Vómitos tras comerlo: 112, y di «cólquico».']))


# ------------------------------------------------------------ BARRETETS
def navel_leaf(x, y, R=40, tilt=1.0, color='#8abf6a'):
    pts = []
    for k in range(48):
        a = 2 * math.pi * k / 48
        r = R * (1 + 0.035 * math.cos(a * 11))
        pts.append((x + r * math.cos(a), y + r * tilt * math.sin(a)))
    out = path(smooth(pts), fill=color, stroke=INK, sw=1)
    for k in range(9):
        a = 2 * math.pi * k / 9
        out += line(x + R * 0.2 * math.cos(a), y + R * 0.2 * tilt * math.sin(a), x + R * 0.8 * math.cos(a), y + R * 0.8 * tilt * math.sin(a), stroke=light(color, 0.45), sw=max(0.6, R * 0.03))
    return out + ellipse(x, y, R * 0.17, R * 0.15 * tilt, 0, fill=dark(color, 0.3), stroke=INK, sw=0.6)


def navel_spike(x, y, L=150, s=1):
    out = line(x, y, x, y - L * s, stroke='#a8a070', sw=3 * s)
    n = int(L / 9)
    for k in range(n):
        out += tubular_flower(x + (-1) ** k * 4 * s, y - (24 + k * (L - 24) / n) * s, 0.62 * s, '#dfe4b0', math.pi - (-1) ** k * 0.75, 15, 4, 2, bell=True)
    return out


def navel_plant(x, y, s=1, spike=True):
    out = navel_spike(x, y, 185, s) if spike else ''
    for (dx, dy, r) in ((-58, -36, 26), (54, -44, 28), (-26, -74, 20), (26, -84, 18), (-4, -20, 30), (-72, -6, 20), (70, -8, 22)):
        out += curve([(x, y), (x + dx * 0.5 * s, y + dy * 0.3 * s), (x + dx * s, y + dy * s)], '#a8b878', 2.2 * s) + navel_leaf(x + dx * s, y + dy * s, r * s, 0.8)
    return out


def penny(x, y, s=1):
    out = curve([(x - 100 * s, y), (x, y - 6 * s), (x + 100 * s, y)], '#8a9a5a', 2.4 * s)
    for (dx, h, r) in ((-70, 80, 24), (-24, 120, 28), (28, 90, 26), (74, 60, 20)):
        out += line(x + dx * s, y - 4 * s, x + dx * s, y - h * s, stroke='#8a9a5a', sw=1.6 * s) + ellipse(x + dx * s, y - h * s, r * s, r * 0.55 * s, 0, fill='#5fa04a', stroke=INK, sw=0.9)
        for k in range(8):
            a = 2 * math.pi * k / 8
            out += line(x + dx * s, y - h * s, x + (dx + r * 0.9 * math.cos(a)) * s, y - (h - r * 0.5 * math.sin(a)) * s, stroke='#3f7a2a', sw=0.6)
    out += ''.join(curve([(x - 110 * s + k * 74 * s, y + 10 * s), (x - 92 * s + k * 74 * s, y + 4 * s), (x - 74 * s + k * 74 * s, y + 10 * s)], '#7ab0c8', 1.6) for k in range(3))
    return out


def barretets():
    side = path(smooth([(84, 150), (110, 136), (140, 148), (150, 154), (160, 148), (190, 136), (216, 150), (190, 162), (150, 168), (110, 162)]), fill='#8abf6a', stroke=INK, sw=1.1) + line(150, 168, 150, 262, stroke='#a8b878', sw=5)
    side += callout(150, 154, 220, 92, 'hoyito', 'start') + callout(152, 220, 206, 236, 'rabillo en el CENTRO', 'middle')
    fl = line(110, 290, 110, 70, stroke='#a8a070', sw=4) + ''.join(tubular_flower(110 + (-1) ** k * 6, 90 + k * 20, 1.0, '#dfe4b0', math.pi + (-1) ** k * 0.75, 17, 5, 3, bell=True) for k in range(9))
    fl += tubular_flower(216, 130, 3.0, '#dfe4b0', math.pi, 24, 6, 3, bell=True) + T(246, 'campanitas que CUELGAN', 10.5, 208)
    fr = ''.join(ellipse(150 + 18 * math.sin(a), 160 - 18 * math.cos(a), 9, 20, a, fill='#b89a6a', stroke=INK, sw=0.9) for a in [2 * math.pi * k / 5 for k in range(5)]) + T(226, 'semillas como POLVO') + T(246, 'se siembran sin tapar', 10)
    return pack(
        hoja=(navel_leaf(150, 176, 76) + T(276, 'redonda, carnosa, con OMBLIGO'), 'Hoja', 'Como una moneda', 'Hoja redonda y carnosa, con un hoyito en el centro como un ombligo.'),
        flor=(fl, 'Flor', 'Espiga de campanitas', 'Espiga larga de campanitas verdosas o amarillentas que cuelgan, de abril a junio.'),
        tallo=(side, 'Hoja de lado', 'Como un sombrerito', 'De lado parece un embudo o un sombrero: el rabillo sale del centro, por debajo.'),
        raiz=(rock_wall(190) + navel_plant(150, 192, 0.62, False) + T(280, 'vive en las grietas', 10.5), 'Raíz', 'En los muros', 'Bulbito escondido en las grietas de muros y rocas. En verano se seca y en otoño rebrota.'),
        fruto=(fr, 'Fruto', 'Cinco vainitas', 'Cinco vainitas juntas llenas de semillas finas como polvo.'),
        evitar=(ev(navel_plant(150, 285, 0.95), 'CARNOSA; en muros', 'Ombligo de Venus', 'Umbilicus rupestris', penny(150, 270, 1.0), 'FINA; en barro y charcas', 'Sombrerillo de agua', 'Hydrocotyle: no se come', 'Ombligo y sombrerillo', False),
                ['Come solo la carnosa que sale de muros y rocas, con el hoyito en el centro.', 'Las crasas de jardín (kalanchoe, Cotyledon) son tóxicas para el corazón: el rabillo les sale del borde.']))


# ------------------------------------------------------------ CERVERINA
def horn_leaf(x, y, a=0, s=1, L=110, color='#7aa05a'):
    out = leaf(x, y, a, s, L, 6, 'lineal', color=color, vein='media', pairs=0, petiole=0, sw=0.9)
    for k in range(4):
        t = 0.42 + k * 0.14
        for sd in (-1, 1):
            b = at((sd * 3, -L * t), x, y, a, s)
            out += leaf(b[0], b[1], a + sd * 0.75, s, L * (0.2 - 0.025 * k), 2.6, 'lineal', color=color, vein='media', pairs=0, petiole=0, sw=0.7)
    return out


def horn_plant(x, y, s=1, spikes=True):
    out = ''
    if spikes:
        for (dx, h) in ((-54, 120), (-16, 160), (24, 150), (60, 112)):
            out += curve([(x, y), (x + dx * 0.9 * s, y - h * 0.35 * s), (x + dx * s, y - h * s)], '#9aa060', 1.8 * s) + ''.join(ellipse(x + (dx + (-1) ** k * 2) * s, y - (h + k * 3.6) * s, 3.6 * s, 2.6 * s, 0, fill='#c8c090', stroke=INK, sw=0.4) for k in range(11))
    for a in (-1.45, -1.1, -0.75, -0.4, 0.4, 0.75, 1.1, 1.45, 0.05):
        out += horn_leaf(x, y, a, 0.92 * s)
    return out


def cerverina():
    top = ''.join(horn_leaf(150, 176, 2 * math.pi * k / 11, 0.98) for k in range(11)) + circle(150, 176, 9, fill='#c8d8a0', stroke=INK, sw=0.8)
    fl = line(150, 290, 150, 210, stroke='#9aa060', sw=4) + ''.join(ellipse(150 + ((k % 4) - 1.5) * 9, 208 - (k // 4) * 13, 7, 8, 0, fill='#c8c090', stroke=INK, sw=0.6) for k in range(36))
    fl += ''.join(line(150 + sd * 16, 190 - k * 24, 150 + sd * 40, 184 - k * 24, stroke='#d8d0a0', sw=1.2) + ellipse(150 + sd * 43, 183 - k * 24, 5, 3.4, 0, fill='#f0e070', stroke=INK, sw=0.5) for k in range(4) for sd in (-1, 1))
    br = line(110, 270, 128, 190, stroke='#7aa05a', sw=11) + line(172, 150, 190, 74, stroke='#7aa05a', sw=11)
    for k in range(3):
        br += curve([(124 + k * 4, 190), (146 + k * 2, 176 - k * 3), (169 + k * 4, 150)], '#e0dcc0', 1.4)
    br += callout(150, 170, 220, 210, 'HILITOS de los nervios', 'middle')
    return pack(
        hoja=(horn_leaf(150, 280, 0, 1.9) + T(66, 'como un CUERNO de ciervo', 10.5), 'Hoja', 'Con puntas a los lados', 'Hoja estrecha con dientes o tiras a los lados, como un cuerno de ciervo.'),
        flor=(fl, 'Flor', 'Espiga fina', 'Espigas finas y densas de florecitas verdosas, con estambres amarillos que asoman.'),
        tallo=(br, 'La prueba', 'Rompe la hoja', 'Al partir la hoja despacio, salen hilitos: son los nervios paralelos de todos los llantenes.'),
        raiz=(root_panel('pivotante', '#c8a878', W=7, base=horn_plant(150, 110, 0.42, False), labels=((150, 170, 206, 256, 'fina y honda'),)), 'Raíz', 'Fina', 'Raíz fina y honda que aguanta suelos pisados y algo salados.'),
        fruto=(top, 'Planta', 'Una estrella en el suelo', 'Vista desde arriba es una estrella pegada al suelo.'),
        evitar=(ev(horn_plant(150, 285, 1.0), 'espigas VERDES; nervios rectos', 'Hierba estrella', 'Plantago coronopus', senecio_plant(150, 285, 1.0), 'flor AMARILLA; hoja blanda', 'Hierba cana', 'Senecio: daña el hígado', 'Qué evitar: hierba cana, tóxica'),
                ['Rompe una hoja: si no salen hilitos, no es llantén. El senecio de joven también hace una roseta recortada.', 'No la recojas al borde de caminos con perros ni en cunetas con mucho tráfico.']))


SPECS = {'all-ursi': all_ursi, 'barretets': barretets, 'cerverina': cerverina}
