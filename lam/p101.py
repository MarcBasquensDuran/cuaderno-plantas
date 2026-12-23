from h6 import *
from p37 import onion_bulb
from p52 import pot
from p72 import borage_flower
from p15 import violet_flower


# ------------------------------------------------------------ NARCÍS
def nar_flower(x, y, r=40, color='#fbe878', cup='#f0a820'):
    out = radial_flower(x, y, r, 6, color, 'oval', center=cup, cr=2, sw=0.9)
    pts = []
    for k in range(36):
        a = 2 * math.pi * k / 36
        q = r * (0.4 + (0.035 if k % 3 == 0 else 0))
        pts.append((x + q * math.cos(a), y + q * math.sin(a)))
    return out + path(smooth(pts), fill=cup, stroke=INK, sw=0.9) + circle(x, y, r * 0.25, fill=dark(cup, 0.2), stroke='none') + ''.join(circle(x + r * 0.12 * math.cos(k), y + r * 0.12 * math.sin(k), max(1, r * 0.04), fill='#fbe878', stroke='none') for k in range(6))


def nar_bulb(x, y, s=1, cut=False):
    out = path(smooth([(x, y - 44 * s), (x - 12 * s, y - 30 * s), (x - 30 * s, y), (x - 24 * s, y + 26 * s), (x, y + 34 * s), (x + 24 * s, y + 26 * s), (x + 30 * s, y), (x + 12 * s, y - 30 * s)]), fill='#8a5a34' if not cut else '#f4ecd8', stroke=INK, sw=1.1)
    for k in (-0.6, -0.2, 0.2, 0.6):
        out += curve([(x + k * 8 * s, y - 38 * s), (x + k * 36 * s, y), (x + k * 14 * s, y + 32 * s)], '#5a3820' if not cut else '#c8b890', 1)
    for k in range(9):
        out += line(x + (k - 4) * 4 * s, y + 33 * s, x + (k - 4) * 7 * s, y + 54 * s, stroke='#c8a878', sw=1)
    return out


def nar_plant(x, y, s=1, bulb=True):
    out = ''
    for a in (-0.42, -0.2, 0.22, 0.44):
        out += leaf(x, y, a, s, 150, 7, 'lineal', color='#5f9a7a', vein='paralela', pairs=2, petiole=0, sw=0.8)
    out += line(x, y, x + 4 * s, y - 158 * s, stroke='#7aa05a', sw=3 * s) + nar_flower(x + 4 * s, y - 162 * s, 34 * s)
    return out + (nar_bulb(x, y + 34 * s, 0.78 * s) if bulb else '')


def narcis():
    vase = path('M100 170 L108 262 Q110 272 120 272 L180 272 Q190 272 192 262 L200 170Z', fill='#dcecf4', stroke=INK, sw=1.3) + path('M103 200 L108 262 Q110 271 120 271 L180 271 Q190 271 192 262 L197 200Z', fill='#a8ccdc', stroke='none')
    vase += line(136, 262, 116, 100, stroke='#7aa05a', sw=4) + line(150, 262, 154, 90, stroke='#7aa05a', sw=4) + line(164, 262, 190, 104, stroke='#7aa05a', sw=4) + nar_flower(116, 100, 28) + nar_flower(154, 86, 28, '#fdfaf0') + nar_flower(192, 104, 28) + T(290, 'el AGUA del jarrón también es tóxica', 10.5, 150, True, DANG)
    return pack(
        hoja=(''.join(leaf(150 + dx, 290, a, 1.5, 145, 7.5, 'lineal', color='#5f9a7a', vein='paralela', pairs=2, petiole=0) for (dx, a) in ((-46, -0.16), (0, 0), (46, 0.16))) + T(66, 'PLANA, no hueca; no huele', 10.5), 'Hoja', 'Cinta plana', 'Hojas planas como cintas, verde azuladas. No son huecas como las de la cebolla y no huelen.'),
        flor=(nar_flower(150, 170, 88) + T(284, '6 puntas y una COPA', 10.5), 'Flor', 'Con una copa', 'Flor de seis puntas con una copa o trompeta en el centro, amarilla, blanca o de los dos colores.'),
        tallo=(vase, 'En el jarrón', 'Cuidado con el agua', 'El agua del jarrón también es tóxica: que no la beban niños ni gatos.'),
        raiz=(nar_bulb(95, 176, 1.6) + nar_bulb(210, 176, 1.6, True) + T(284, 'capas como la cebolla, SIN olor', 10.5, 150, True, DANG), 'Bulbo', 'Lo más tóxico', 'Bulbo marrón con capas, como una cebolla pequeña. Es lo más tóxico y no huele a cebolla.'),
        fruto=(ellipse(105, 165, 24, 36, 0, fill='#9ab070', stroke=INK, sw=1.1) + line(105, 201, 105, 260, stroke='#7aa05a', sw=4) + line(105, 130, 105, 200, stroke='#6a8a4a', sw=1) + ''.join(circle(196 + (k % 3) * 22, 150 + (k // 3) * 24, 7, fill='#1e1a1e', stroke=INK, sw=0.6) for k in range(6)) + T(284, 'cápsula y semillas negras'), 'Fruto', 'Cápsula', 'Cápsula verde con semillas negras y redondas.'),
        evitar=(ev(onion_bulb(150, 215, 0.95), 'HUELE; hojas huecas', 'Cebolla', 'Allium cepa', nar_plant(150, 226, 0.84), 'NO huele; hojas planas', 'Narciso', 'Narcissus: tóxico', 'Qué evitar: bulbo de narciso'),
                ['Si no huele a cebolla al cortarlo, no se come. Guarda los bulbos con etiqueta y fuera de la cocina.', 'Vómitos al poco de comer un guiso con «cebolla» rara: 91 562 04 20. Si no paran: 112.']))


# ------------------------------------------------------------ HORTENSIA
def hyd_floret(x, y, r=10, color='#8ab0e8', a0=0):
    return radial_flower(x, y, r, 4, color, 'ancho', center='#f0f4fc', cr=r * 0.16, a0=a0, sw=0.6)


def hyd_ball(x, y, R=60, color='#8ab0e8', r=13):
    out = circle(x, y, R * 0.95, fill=dark(color, 0.25), stroke='none')
    k = 0
    while True:
        q = R * math.sqrt((k + 0.5) / 34)
        if k >= 34:
            break
        a = k * 2.4
        out += hyd_floret(x + q * math.cos(a), y + q * math.sin(a), r * R / 60, mix(color, '#ffffff', 0.25 * (k % 3) / 2), k)
        k += 1
    return out


def hyd_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 96, 36, 'aovada-ancha', 'aserrado', teeth=12, tooth=4.5, color='#4f8f4a', pairs=6, petiole=14, sw=0.9)


def hyd_plant(x, y, s=1):
    out = ''
    for (dx, h) in ((-46, 120), (44, 128), (0, 168)):
        out += line(x + dx * 0.3 * s, y, x + dx * s, y - h * s, stroke='#8a9a6a', sw=3 * s)
        for k in range(2):
            for sd in (-1, 1):
                out += hyd_leaf(x + dx * (0.55 + k * 0.25) * s, y - h * (0.35 + k * 0.32) * s, sd * 1.15, 0.52 * s)
    for (dx, h, c) in ((-46, 122, '#d898c8'), (44, 130, '#8ab0e8'), (0, 172, '#a8a0e0')):
        out += hyd_ball(x + dx * s, y - h * s, 32 * s, c)
    return out


def dish(x, y, s=1, flowers=True):
    out = ellipse(x, y, 100 * s, 34 * s, 0, fill='#fdfdfb', stroke=INK, sw=1.3) + ellipse(x, y - 2 * s, 74 * s, 23 * s, 0, fill='#f4f2ec', stroke='#c8c4b8', sw=0.8)
    out += path(smooth([(x - 40 * s, y - 4 * s), (x - 30 * s, y - 38 * s), (x + 30 * s, y - 38 * s), (x + 40 * s, y - 4 * s)]), fill='#f0dcb0', stroke=INK, sw=1)
    return out


def hortensia():
    good = dish(150, 235, 1.0) + borage_flower(128, 190, 22) + violet_flower(172, 194, 0.9) + borage_flower(150, 172, 15)
    bad = dish(150, 235, 1.0) + hyd_leaf(96, 232, -0.9, 0.62) + hyd_leaf(204, 232, 0.9, 0.62) + hyd_ball(150, 180, 34, '#8ab0e8')
    return pack(
        hoja=(hyd_leaf(150, 246, 0, 1.8) + T(290, 'grande, con dientes gruesos'), 'Hoja', 'Grande y dentada', 'Hojas de dos en dos, grandes, ovaladas, con dientes gruesos. Comerlas da vómitos.'),
        flor=(hyd_ball(110, 170, 74) + hyd_floret(236, 130, 28) + T(178, 'esto son', 10, 238) + T(191, 'SÉPALOS', 10.5, 238, True) + T(286, 'azul: tierra ácida; rosa: con cal', 10.5), 'Flor', 'Bola de color', 'Bolas de flores azules, rosas o blancas. El color depende de la tierra.'),
        tallo=stem('redondo', '#8a9a6a', 'opuestas', 'yemas gordas de dos en dos', False, 'Tallo', 'De 1 a 2 m', 'Tallos gruesos. En febrero se corta la flor seca justo encima de las primeras yemas gordas.', woody=True, sec='Corte: con médula'),
        raiz=(root_panel('fibrosa', '#a87a58', base=shoot_base(150, 110, '#8a9a6a', 55), L=100, labels=((150, 150, 210, 256, 'siempre fresca'),)), 'Raíz', 'Superficial', 'Raíces finas y superficiales: tapa la tierra con corteza y riega a menudo.'),
        fruto=(hyd_ball(150, 160, 72, '#c8b898') + T(270, 'la bola seca aguanta todo el invierno', 10.5), 'Flor seca', 'Para ramos', 'La bola seca aguanta en la planta y protege las yemas del frío. Sirve para ramos.'),
        evitar=(ev(good, 'borraja, violeta, capuchina', 'Flores que se comen', 'cultivadas sin tratar', bad, 'ni hojas ni flores', 'Hortensia en el plato', 'da vómitos', 'Qué evitar: adornar con ella'),
                ['No la pongas en platos, tartas ni bebidas: en Japón hubo intoxicaciones por comer las hojas del adorno.', 'Si alguien la ha comido: 91 562 04 20. Mucho sueño, confusión o ahogo: 112.']))


# ------------------------------------------------------------ CICLAMEN
def cyc_leaf(x, y, a=0, s=1):
    out = heart_leaf(x, y, a, s, 3.0, '#3f7a44', petiole=44, vein=False)
    pts = tf([(0, -8), (-18, -3), (-31, -8), (-20, -32), (0, -58), (20, -32), (31, -8), (18, -3)], x, y, a, s)
    return out + path(smooth(pts), fill='none', stroke='#c8dcc8', sw=4 * s) + ''.join(line(*at((0, -2), x, y, a, s), *at((dx, dy), x, y, a, s), stroke='#8ab88a', sw=0.9 * s) for (dx, dy) in ((0, -70), (-20, -40), (20, -40), (-36, -10), (36, -10)))


def cyc_flower(x, y, s=1, color='#e85a9a'):
    out = ''
    for a, L in ((-0.75, 0.9), (0.75, 0.9), (-0.38, 1.0), (0.38, 1.0), (0, 1.05)):
        out += path(smooth(tf([(-5, 0), (-13, -22), (-12, -46), (0, -60), (12, -46), (13, -22), (5, 0)], x, y, a, s * L)), fill=color, stroke=INK, sw=0.9)
    return out + ellipse(x, y + 3 * s, 11 * s, 6 * s, 0, fill=dark(color, 0.35), stroke=INK, sw=0.8)


def cyc_tuber(x, y, s=1):
    out = path(smooth([(x - 60 * s, y), (x - 44 * s, y - 20 * s), (x, y - 25 * s), (x + 44 * s, y - 20 * s), (x + 60 * s, y), (x + 40 * s, y + 20 * s), (x, y + 26 * s), (x - 40 * s, y + 20 * s)]), fill='#7a5a40', stroke=INK, sw=1.2)
    return out + ''.join(line(x + (k - 4) * 9 * s, y + 21 * s, x + (k - 4) * 13 * s, y + 46 * s, stroke='#b8906a', sw=1) for k in range(9)) + ellipse(x - 14 * s, y - 8 * s, 14 * s, 4 * s, 0, fill='#a08060', stroke='none')


def cyc_plant(x, y, s=1, tuber=False):
    out = ''
    for (dx, h) in ((-26, 150), (4, 178), (32, 154)):
        out += curve([(x, y), (x + dx * 0.6 * s, y - h * 0.6 * s), (x + dx * s, y - h * s)], '#a85a5a', 2.4 * s) + cyc_flower(x + dx * s, y - h * s, 0.62 * s)
    for (dx, dy, a) in ((-56, -26, -1.0), (56, -26, 1.0), (-32, -50, -0.55), (32, -50, 0.55), (0, -44, 0)):
        out += cyc_leaf(x + dx * s, y + dy * s, a, 0.5 * s)
    return out + (cyc_tuber(x, y + 22 * s, 0.8 * s) if tuber else '')


def ciclamen():
    from p37 import potato_plant_soil
    spring = ''
    pts = [(150 + (8 + 1.7 * k * 0.5) * math.cos(k * 0.6), 190 + (8 + 1.7 * k * 0.5) * math.sin(k * 0.6) * 0.8) for k in range(34)]
    spring = path(smooth(pts, False), stroke='#a85a5a', sw=4) + circle(150, 188, 17, fill='#b8a070', stroke=INK, sw=1) + T(262, 'el rabillo se enrolla como un MUELLE', 10.5)
    dog = pot(150, 230, 90, 60) if False else ''
    good = ''.join(path(smooth([(150 + dx - 40, y0), (150 + dx - 28, y0 - 24), (150 + dx + 8, y0 - 28), (150 + dx + 38, y0 - 8), (150 + dx + 30, y0 + 20), (150 + dx - 12, y0 + 24)]), fill='#d8b078', stroke=INK, sw=1.1) + ''.join(ellipse(150 + dx + ex, y0 + ey, 3, 1.6, 0.3, fill='#8a6a40', stroke='none') for (ex, ey) in ((-18, -6), (4, -12), (16, 6), (-4, 10))) for (dx, y0) in ((-24, 150), (26, 200), (-20, 240)))
    return pack(
        hoja=(cyc_leaf(150, 212, 0, 1.6) + T(66, 'dibujos PLATEADOS', 10.5, 226), 'Hoja', 'Corazón con dibujos', 'Hojas en forma de corazón con dibujos plateados y rabillos rojizos.'),
        flor=(line(150, 292, 150, 190, stroke='#a85a5a', sw=5) + cyc_flower(150, 188, 1.9) + T(286, 'pétalos hacia ATRÁS', 10.5, 226), 'Flor', 'Como una mariposa', 'Flores con los pétalos vueltos hacia atrás, rosas, rojas o blancas, de otoño a primavera.'),
        tallo=(cyc_plant(150, 282, 1.15), 'Planta', 'Maceta de invierno', 'Planta de 15 a 30 cm. Le gusta el fresco, entre 10 y 16 °C.'),
        raiz=(cyc_tuber(150, 165, 1.6) + T(250, 'disco pardo APLASTADO') + T(272, 'es lo tóxico', 11.5, 150, True, DANG), 'Tubérculo', 'Lo tóxico', 'Tubérculo pardo, redondo y aplastado como un disco. Lleva saponinas muy irritantes.'),
        fruto=(spring, 'Fruto', 'Muelle', 'Al madurar, el rabillo del fruto se enrolla como un muelle y lo acerca al suelo.'),
        evitar=(ev(good, 'irregular, con ojos', 'Patata', 'Solanum tuberosum', cyc_plant(150, 200, 0.62) + cyc_tuber(150, 226, 1.1), 'DISCO, con hojas de corazón', 'Ciclamen', 'Cyclamen: irritante', 'Qué evitar: tubérculo de ciclamen'),
                ['Un pétalo o un trocito de hoja casi nunca da problemas; el tubérculo sí: 91 562 04 20.', 'Con perros y gatos, maceta en alto. Vómitos y babeo: al veterinario.']))


SPECS = {'narcis': narcis, 'hortensia': hortensia, 'ciclamen': ciclamen}
