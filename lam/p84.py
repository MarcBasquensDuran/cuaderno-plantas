from h6 import *
from p76 import aconite_plant
from p05 import cicuta_specimen
from p44 import celery_leaf


# ------------------------------------------------------------ ROSER
def rose(x, y, r=40, color='#d86a94'):
    out = ''
    rnd = random.Random(int(r * 7))
    for ring, (rr, n) in enumerate(((1.0, 8), (0.82, 8), (0.63, 7), (0.45, 6), (0.28, 5))):
        for k in range(n):
            a = 2 * math.pi * k / n + ring * 0.4 + rnd.uniform(-0.08, 0.08)
            out += path(smooth(tf(petal_shape(r * rr, r * rr * 0.46, 'escotado'), x, y, a)), fill=mix(color, '#ffffff', 0.12 * (ring % 2)) if ring < 4 else dark(color, 0.12), stroke=dark(color, 0.45), sw=0.8)
    return out + circle(x, y, r * 0.09, fill='#e8c040', stroke=INK, sw=0.5)


def rose_leaf(x, y, a=0, s=1, n=5):
    return leaflet_set(x, y, a, s, n, 90, 17, 44, '#5a8a4a', 'aserrado', shape='ovada')


def rose_bush(x, y, s=1):
    out = ''
    for a in (-0.4, 0, 0.4):
        t = at((0, -170), x, y, a, s)
        out += line(x, y, t[0], t[1], stroke='#6a7a44', sw=3 * s)
        for k in range(7):
            p = at((0, -20 - k * 20), x, y, a, s)
            q = at(((-1) ** k * 7, -16 - k * 20), x, y, a, s)
            out += line(p[0], p[1], q[0], q[1], stroke='#a8604a', sw=1.4 * s)
        for h, sd in ((60, -1), (100, 1), (130, -1)):
            p = at((0, -h), x, y, a, s)
            out += rose_leaf(p[0], p[1], a + sd * 1.0, 0.42 * s)
        out += rose(t[0], t[1], 24 * s)
    return out


def dog_rose(x, y, s=1):
    out = curve([(x, y), (x + 10 * s, y - 100 * s), (x + 50 * s, y - 190 * s)], '#6a7a44', 3 * s)
    for h, sd in ((50, -1), (90, 1), (130, -1)):
        out += rose_leaf(x + h * 0.12 * s, y - h * s, sd * 1.0, 0.5 * s)
    out += radial_flower(x - 6 * s, y - 180 * s, 32 * s, 5, '#f6d8e0', 'escotado', center='#e8c840', stamens=20, stamen_color='#d8a820')
    for dx, dy in ((56, -170), (40, -148)):
        out += ellipse(x + dx * s, y + dy * s, 7 * s, 11 * s, 0, fill='#d83a2a', stroke=INK, sw=0.7)
    return out


def roser():
    pet = ''
    for (x, y, a) in ((90, 150, -0.3), (150, 200, 0.2), (205, 140, 0.5), (110, 230, 1.2), (215, 225, -0.8)):
        pet += path(smooth(tf(petal_shape(46, 24, 'escotado'), x, y, a)), fill='#d86a94', stroke='#8a3a5a', sw=0.9)
        p = tf([(0, -4)], x, y, a)[0]
        pet += circle(p[0], p[1], 3.4, fill='#f6eee0', stroke='none')
    return pack(
        hoja=(rose_leaf(125, 266, 0, 1.65, 5) + callout(170, 210, 214, 160, '5–7 folíolos,', 'start') + text(214, 174, 'dentados', 10.5), 'Hoja', 'Compuesta', 'Hojas de 5 a 7 folíolos ovalados y dentados, algo ásperos.'),
        flor=(rose(150, 165, 84) + T(276, 'MUCHOS pétalos; mayo–junio'), 'Flor', 'Muy olorosa', 'Flores rosas o rojo púrpura, con muchos pétalos y perfume fuerte. Salen una sola vez al año, en mayo y junio.'),
        tallo=(stem_panel('redondo', color='#6a7a44', nodes='alternas', spines=True, hairs=True, woody=False, label_sec='Corte: macizo', labels=((112, 200, 172, 250, 'aguijones y cerdas'),)), 'Tallo', 'Con aguijones', 'Tallos verdes con aguijones y cerdas finas: guantes para cortarlos.'),
        raiz=(root_panel('lenosa', base=shoot_base(150, 110, woody=True, h=55), labels=((150, 165, 208, 258, 'echa hijuelos'),)), 'Raíz', 'Leñosa', 'Raíz leñosa que echa hijuelos alrededor: sirven para tener más plantas.'),
        fruto=(pet + callout(150, 196, 226, 270, 'uña blanca: se quita', 'middle') + T(84, 'lo que se usa: PÉTALOS', 11, 150, True), 'Pétalos', 'Se usan los pétalos', 'Se recogen los pétalos el día que se abre la flor y se secan a oscuras. La uña blanca de la base amarga.'),
        evitar=(ev(rose_bush(150, 288, 1.0), 'muchos pétalos; muy olorosa', 'Rosa medicinal', 'R. gallica, R. damascena', dog_rose(130, 288, 1.0), '5 pétalos; se usa el FRUTO', 'Rosal silvestre', 'Rosa canina', 'Dos rosales distintos', False, True),
                ['El rosal silvestre tiene 5 pétalos y se usa por el escaramujo. Ninguno de los dos es tóxico.', 'El peligro son los TRATAMIENTOS: nunca uses rosas de floristería ni de rosales tratados con insecticidas.']))


# ------------------------------------------------------------ AGRIPALMA
def leo_leaf(x, y, a=0, s=1, R=60, lobes=5):
    out = line(*at((0, 0), x, y, a, s), *at((0, 44), x, y, a, s), stroke='#7a8a4a', sw=2 * s)
    for k in range(lobes):
        an = a + (k - (lobes - 1) / 2) * (0.62 if lobes > 3 else 0.55)
        L = R * (1.25 - 0.16 * abs(k - (lobes - 1) / 2))
        out += leaf(x, y, an, s, L, L * 0.24, 'eliptica', 'dentado', teeth=5, tooth=3.4, color='#5f8a4e', pairs=3, petiole=0, sw=0.8)
    return out


def leo_whorl(x, y, s=1):
    out = ''
    for k in range(9):
        a = -1.35 + k * 0.34
        out += path(poly(tf([(-3, 0), (0, -17), (3, 0)], x, y, a, s)), fill='#7a9a5a', stroke=INK, sw=0.5)
    for a in (-1.2, -0.7, 0.7, 1.2):
        p = tf([(0, -13)], x, y, a, s)[0]
        out += labiate_flower(p[0], p[1], 0.36 * s, '#e0a8c4', a * 0.6, spots='#8a3a5a', calyx='#7a9a5a', sw=0.7)
    return out


def leo_plant(x, y, s=1):
    out = line(x, y, x, y - 205 * s, stroke='#8a5a5a', sw=4 * s) + line(x + 1.4 * s, y, x + 1.4 * s, y - 205 * s, stroke='#b08a80', sw=1)
    for sd in (-1, 1):
        out += leo_leaf(x + sd * 34 * s, y - 44 * s, sd * 0.75, 0.62 * s)
    for k, h in enumerate((90, 125, 158, 188)):
        for sd in (-1, 1):
            out += leo_leaf(x + sd * 17 * s, y - (h + 6) * s, sd * 1.0, (0.42 - k * 0.05) * s, 60, 3)
        out += leo_whorl(x, y - h * s, (0.95 - k * 0.1) * s)
    return out


def agripalma():
    fl = labiate_flower(130, 190, 2.6, '#e0a8c4', 0.1, spots='#8a3a5a', calyx='#7a9a5a')
    for k in range(9):
        fl += line(140 + k * 4, 72 + abs(k - 3) * 1.5, 138 + k * 4.4, 60 + abs(k - 3) * 1.5, stroke='#c8a0b4', sw=1)
    fr = leo_whorl(150, 180, 3.2) + callout(196, 142, 246, 90, 'PINCHAN', 'middle')
    return pack(
        hoja=(leo_leaf(105, 196, 0, 1.35) + leo_leaf(226, 210, 0, 0.95, 60, 3) + T(280, 'de abajo: en PALMA', 10.5, 105) + T(280, 'de arriba: 3 puntas', 10.5, 226), 'Hoja', 'Dos tipos de hoja', 'Las de abajo, en forma de palma con 5 a 7 lóbulos dentados; las de arriba, más estrechas y con 3 puntas.'),
        flor=(fl + callout(156, 66, 236, 92, 'PELUDA por arriba', 'middle') + T(250, 'rosa pálido, junio–septiembre'), 'Flor', 'Rosa y peluda', 'Flores rosa pálido, pequeñas y muy peludas por arriba, en anillos alrededor del tallo.'),
        tallo=stem('cuadrado', '#8a6a5a', 'opuestas', 'CUADRADO, rojizo', True, 'Tallo', 'Cuadrado', 'Tallo cuadrado, a menudo rojizo, tieso, de 60 a 120 cm. Es la clave frente al acónito, que lo tiene redondo.'),
        raiz=(root_panel('fibrosa', '#c0a070', base=shoot_base(150, 110, '#8a6a5a', 50), L=120), 'Raíz', 'Corta, con muchas raicillas', 'Cepa corta con muchas raicillas. Rebrota varios años.'),
        fruto=(fr + T(270, 'cálices secos: usa guantes'), 'Fruto', 'Cálices con pinchos', 'Al madurar, los cálices se secan y pinchan. Dentro hay 4 semillitas de tres caras.'),
        evitar=(ev(leo_plant(150, 290, 1.0), 'tallo CUADRADO; anillos rosas', 'Agripalma', 'Leonurus cardiaca', aconite_plant(150, 290, 1.05), 'tallo REDONDO; cascos AZULES', 'Acónito', 'Aconitum napellus', 'Qué evitar: acónito, MORTAL'),
                ['PELIGRO MORTAL: el acónito, de montaña, también tiene hojas en forma de mano. Su tallo es redondo y sus flores, cascos azules.', 'La agripalma, NUNCA en el embarazo. Con palpitaciones, primero al médico.']))


# ------------------------------------------------------------ LEVISTIC
def lov_leaf(x, y, a=0, s=1, color='#4f8a3a'):
    out = line(*at((0, 40), x, y, a, s), *at((0, -120), x, y, a, s), stroke='#7a9a4a', sw=2.4 * s)
    for (h, L, W) in ((20, 58, 26), (68, 46, 21)):
        for sd in (-1, 1):
            b = at((0, -h), x, y, a, s)
            e = at((sd * 34, -h - 18), x, y, a, s)
            out += line(b[0], b[1], e[0], e[1], stroke='#7a9a4a', sw=1.6 * s)
            for (dx, an) in ((0, 1.0), (0, 0.2), (0, 1.75)):
                out += leaf(e[0], e[1], a + sd * an, s * (0.8 if an != 1.0 else 1), L, W * 0.72, 'obovada', 'dentado', teeth=5, tooth=5, color=color, pairs=3, petiole=2, sw=0.8, waxy=True)
    for an in (-0.75, 0, 0.75):
        p = at((0, -118), x, y, a, s)
        out += leaf(p[0], p[1], a + an, s, 50, 17, 'obovada', 'dentado', teeth=5, tooth=5, color=color, pairs=3, petiole=2, sw=0.8, waxy=True)
    return out


def lov_plant(x, y, s=1):
    out = line(x, y, x, y - 190 * s, stroke='#7a9a4a', sw=4.5 * s)
    for a, h, k in ((-0.95, 14, 0.72), (0.95, 20, 0.72), (-0.9, 85, 0.5), (0.9, 100, 0.48)):
        out += lov_leaf(*at((0, -24), x, y - h * s, a, s), a, k * s)
    return out + umbel(x, y - 180 * s, 46 * s, 11, '#dcd860', 7, 1.8)


def oenanthe(x, y, s=1):
    out = line(x, y - 50 * s, x, y - 210 * s, stroke='#8aa060', sw=4 * s)
    for k in range(5):
        a = math.pi + (k - 2) * 0.38
        out += path(smooth(tf([(-4, 0), (-8, -20), (-7, -40), (0, -54), (7, -40), (8, -20), (4, 0)], x, y - 52 * s, a, s)), fill='#efe6cc', stroke=INK, sw=0.8)
    out += ellipse(x + 20 * s, y - 16 * s, 4 * s, 6 * s, 0, fill='#e8b820', stroke=INK, sw=0.5)
    for a, h in ((-0.9, 80), (0.9, 100)):
        out += lov_leaf(*at((0, -20), x, y - h * s, a, s), a, 0.5 * s, '#5a9040')
    return out + umbel(x, y - 200 * s, 44 * s, 11, '#ffffff', 7, 2)


def levistic():
    fr = ''
    for k in range(4):
        cx = 75 + k * 50
        fr += ellipse(cx, 160, 14, 24, 0, fill='#c8b060', stroke=INK, sw=0.9)
        for d in (-7, 0, 7):
            fr += curve([(cx + d * 0.5, 138), (cx + d, 160), (cx + d * 0.5, 182)], '#8a7030', 1.4)
    return pack(
        hoja=(lov_leaf(150, 240, 0, 1.15) + callout(196, 148, 246, 72, 'rombos anchos', 'middle') + T(292, 'olor a caldo de sobre', 10.5, 226), 'Hoja', 'Como apio gigante', 'Hojas grandes y brillantes, divididas en segmentos anchos con forma de rombo y dientes en la punta. Huelen muy fuerte a caldo.'),
        flor=(line(150, 290, 150, 169, stroke='#7a9a4a', sw=4) + umbel(150, 170, 92, 15, '#dcd860', 8, 2.2) + callout(200, 128, 240, 226, 'AMARILLO verdosas', 'middle'), 'Flor', 'Sombrillas amarillentas', 'Sombrillas de florecitas amarillo verdosas, de junio a agosto. Las umbelíferas mortales de aquí las tienen blancas.'),
        tallo=stem('redondo', '#7a9a4a', 'alternas', 'grueso, SIN manchas', True, 'Tallo', 'Hueco y estriado', 'Tallo grueso, hueco y con rayas, de 1 a 2 m, siempre sin manchas púrpura.', ribs=9),
        raiz=(root_panel('pivotante', '#b89460', W=20, branches=9, base=shoot_base(150, 110, '#7a9a4a', 45), labels=((150, 175, 214, 256, 'gruesa, parda'),)), 'Raíz', 'Es la parte del remedio', 'Raíz gruesa, parda por fuera y clara por dentro, con olor a apio. Se cosecha en otoño del tercer año.'),
        fruto=(fr + T(220, 'ovalados, con costillas en ala') + T(238, 'agosto–septiembre', 10), 'Fruto', 'Amarillento', 'Frutos ovalados, amarillo pardos, con costillas como pequeñas alas.'),
        evitar=(ev(lov_plant(150, 290, 1.0), 'flor AMARILLA; plantado por ti', 'Levístico', 'Levisticum officinale', oenanthe(150, 290, 0.9), 'flor BLANCA; raíces en racimo', 'Nabo del diablo', 'Oenanthe: huele a apio', 'Qué evitar: nabo del diablo, MORTAL'),
                ['PELIGRO MORTAL: el nabo del diablo tiene hojas brillantes parecidas y TAMBIÉN huele a apio. Da flores blancas y un racimo de raíces cuyo jugo amarillea.',
                 'La cicuta tiene manchas púrpura en el tallo. Usa solo el levístico que hayas plantado tú, con etiqueta. Ante una ingestión dudosa, 112.']))


SPECS = {'roser': roser, 'agripalma': agripalma, 'levistic': levistic}
