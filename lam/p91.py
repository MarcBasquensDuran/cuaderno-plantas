from h6 import *
from p61 import holly_twig, holm_leaf, acorn, wood_block
from p62 import wood_root
from p21 import ruscus_sprig


# ------------------------------------------------------------ GRÈVOL
def hol_leaf(x, y, a=0, s=1, smooth_=False, color='#1f5a2a'):
    L, W = 100, 30
    if smooth_:
        return leaf(x, y, a, s, L, W * 0.9, 'eliptica', color=color, pairs=6, petiole=8, sw=1, waxy=True)
    pts = []
    n = 5
    for sd in (1, -1):
        side = []
        for k in range(n):
            t = 0.1 + 0.8 * k / (n - 1)
            w = W * (0.75 + 0.35 * math.sin(math.pi * t))
            side += [(sd * w * 0.62, -L * (t - 0.075)), (sd * w * 1.12, -L * t - 3)]
        pts += side if sd > 0 else side[::-1]
        if sd > 0:
            pts += [(4, -L * 0.96), (0, -L * 1.1), (-4, -L * 0.96)]
    ol = [(3, 0)] + pts + [(-3, 0)]
    out = line(x, y, *at((0, 10), x, y, a, s), stroke=INK, sw=1.6)
    out += path(poly(tf(ol, x, y, a, s)), fill=color, stroke=INK, sw=1, extra="stroke-linejoin='round'")
    out += line(x, y, *at((0, -L * 0.98), x, y, a, s), stroke='#8ab080', sw=1.5 * s)
    for k in range(4):
        for sd in (-1, 1):
            p, q = at((0, -L * (0.14 + k * 0.2)), x, y, a, s), at((sd * W * 0.6, -L * (0.24 + k * 0.2)), x, y, a, s)
            out += line(p[0], p[1], q[0], q[1], stroke='#5a8a5a', sw=0.8 * s)
    return out


def grevol():
    fl = curve([(60, 270), (150, 190), (240, 90)], '#4a5a3a', 4)
    for (cx, cy) in ((110, 200), (150, 165), (190, 118)):
        for k in range(4):
            a = k * 1.57 + 0.4
            fx, fy = cx + 17 * math.cos(a), cy + 15 * math.sin(a)
            fl += radial_flower(fx, fy, 14, 4, '#fdfaf4', 'ancho', center='#a8c080', cr=3.4, stamens=4, stamen_color='#d8b830', sw=0.7)
    ber = ''
    for (dx, dy) in ((0, 0), (30, 6), (14, 28), (-18, 24), (44, 32), (-4, 50), (30, 54)):
        ber += circle(130 + dx, 130 + dy, 15, fill='#d0202a', stroke=INK, sw=1) + circle(125 + dx, 125 + dy, 3.4, fill='#ffffff', stroke='none') + circle(130 + dx, 143 + dy, 1.8, fill='#2a1010', stroke='none')
    trunk = path('M74 290 L82 60 L132 60 L142 290Z', fill='#b8b8b0', stroke=INK, sw=1.2)
    rnd = random.Random(9)
    for _ in range(26):
        trunk += ellipse(rnd.uniform(86, 132), rnd.uniform(74, 282), 4, 1.3, 0, fill='#8a8a82', stroke='none')
    trunk += wood_block(172, 150, 74, 60, '#f6f2e4', '#ece6d2', grain='#e0d8c0') + T(238, 'madera casi BLANCA', 10.5, 220)
    right = ruscus_sprig(150, 288, 0.98)
    return pack(
        hoja=(hol_leaf(95, 250, -0.05, 1.6) + hol_leaf(220, 236, 0.05, 1.3, True) + T(284, 'ramas bajas: PINCHA', 10.5, 95) + T(284, 'ramas altas: lisa', 10.5, 222), 'Hoja', 'Dos hojas en el mismo árbol', 'Hojas duras y muy brillantes. Abajo, onduladas y con pinchos; en las ramas altas, a menudo lisas.'),
        flor=(fl + T(286, '4 pétalos; mayo–junio', 10.5, 215), 'Flor', 'Blanca y pequeña', 'Florecitas blancas de cuatro pétalos. Hay árboles macho y hembra: solo las hembras dan bayas.'),
        tallo=(trunk, 'Tronco y madera', 'Gris y lisa; madera blanca', 'Corteza gris y lisa. Madera blanca como el marfil, dura y compacta, para marquetería y piezas de ajedrez.'),
        raiz=wr('raíz profunda', 'Raíz leñosa y profunda. El árbol crece muy despacio y puede vivir siglos.'),
        fruto=(ber + T(232, 'ROJAS, en otoño e invierno') + T(252, 'TÓXICAS: no se comen', 11.5, 150, True, DANG), 'Fruto', 'Bayas tóxicas', 'Bayas rojas brillantes, solo en los árboles hembra. Son tóxicas para las personas y las mascotas; los pájaros sí las comen.'),
        evitar=(ev(holly_twig(150, 288, 1.05), 'árbol; hoja con ONDAS', 'Acebo', 'Ilex aquifolium', right, 'mata; baya en el CENTRO', 'Rusco', 'Ruscus aculeatus', 'Acebo y rusco: las dos bayas son tóxicas', True, False, True),
                ['Las bayas de los DOS son tóxicas. En Navidad, ponlas altas. Si un niño ha comido: 91 562 04 20; con vómitos repetidos o mucho sueño, 112.', 'En Cataluña está prohibido arrancar acebo o coger ramas para adornar: cómpralo cultivado.']))


def wr(lbl, txt):
    return (root_panel('lenosa', base=shoot_base(150, 110, woody=True, h=60), labels=((150, 165, 208, 258, lbl),)), 'Raíz', 'Leñosa', txt)


# ------------------------------------------------------------ BRUC
def bell(x, y, s=1, color='#fdfafa', a=math.pi):
    out = path(smooth(tf([(-4, 0), (-10, -8), (-10, -18), (-7, -24), (7, -24), (10, -18), (10, -8), (4, 0)], x, y, a, s)), fill=color, stroke=INK, sw=0.8)
    p = at((0, -30), x, y, a, s)
    return out + circle(p[0], p[1], 2.6 * s, fill='#d86a6a', stroke=INK, sw=0.5)


def heath_twig(x, y, s=1, color='#fdfafa', H=200, dens=26, hair=True):
    out = curve([(x, y), (x + 4 * s, y - H * 0.5 * s), (x, y - H * s)], '#8a6a4a', 2.6 * s)
    rnd = random.Random(int(H + x))
    for k in range(dens):
        h = 14 + k * (H - 20) / dens
        for a in (-1.0, 1.0, -0.45):
            out += leaf(x + 2 * s, y - h * s, a + rnd.uniform(-0.1, 0.1), 0.6 * s, 20, 2.4, 'lineal', color='#4f7a3f', vein='media', pairs=0, petiole=0, sw=0.5)
        if h > H * 0.4:
            for sd in (-1, 1):
                q = (x + sd * rnd.uniform(9, 22) * s, y - (h + rnd.uniform(0, 8)) * s)
                out += path(smooth([(q[0] - 3 * s, q[1]), (q[0] - 4.4 * s, q[1] + 5 * s), (q[0] - 3 * s, q[1] + 9 * s), (q[0] + 3 * s, q[1] + 9 * s), (q[0] + 4.4 * s, q[1] + 5 * s), (q[0] + 3 * s, q[1])]), fill=color, stroke='#8a7a7a', sw=0.5)
    return out


def bruc():
    hj = line(150, 290, 150, 64, stroke='#a88a6a', sw=7)
    for k in range(22):
        hj += line(146.5, 280 - k * 10, 139, 276 - k * 10, stroke='#f4f0e8', sw=1.2) + line(153.5, 280 - k * 10, 161, 276 - k * 10, stroke='#f4f0e8', sw=1.2)
    for yy in (250, 196, 142, 90):
        for a in (-1.15, 1.15, -0.4):
            hj += leaf(150, yy, a, 1.0, 74, 6, 'lineal', color='#4f7a3f', vein='media', pairs=0, petiole=2, sw=0.8)
    fl = curve([(50, 80), (150, 66), (250, 84)], '#8a6a4a', 4)
    for k in range(6):
        fl += line(76 + k * 30, 74, 76 + k * 30, 110, stroke='#c8a8a0', sw=1.4) + bell(76 + k * 30, 108 + 6 * math.sin(k * 1.7), 1.6)
    burl = soil(110) + path(smooth([(100, 120), (78, 160), (92, 214), (140, 236), (196, 224), (222, 176), (206, 124), (150, 108)]), fill='#a85a3a', stroke=INK, sw=1.3)
    rnd = random.Random(3)
    for _ in range(26):
        cx, cy = rnd.uniform(104, 196), rnd.uniform(130, 214)
        burl += circle(cx, cy, 3.6, fill='none', stroke='#6a2a1a', sw=0.8) + circle(cx, cy, 1.1, fill='#6a2a1a', stroke='none')
    for (dx, a) in ((-30, -0.25), (-8, -0.06), (16, 0.08), (38, 0.28)):
        t = at((0, -58), 150 + dx, 116, a)
        burl += line(150 + dx, 118, t[0], t[1], stroke='#8a6a4a', sw=6)
    for (px, py, ex, ey) in ((100, 214, 60, 270), (140, 234, 130, 288), (184, 226, 206, 280), (216, 190, 262, 232)):
        burl += line(px, py, ex, ey, stroke='#8a4a2a', sw=5)
    burl += callout(170, 180, 246, 146, 'CEPA dura', 'middle')
    pipe = path(smooth([(70, 150), (66, 200), (90, 226), (122, 212), (132, 150)]), fill='#8a3a1e', stroke=INK, sw=1.2) + ellipse(101, 150, 31, 9, 0, fill='#3a1a10', stroke=INK, sw=1)
    pipe += path(smooth([(118, 214), (160, 196), (210, 168), (240, 160), (244, 168), (214, 180), (166, 210), (122, 224)]), fill='#8a3a1e', stroke=INK, sw=1) + path(smooth([(206, 170), (240, 160), (262, 158), (262, 166), (242, 170), (212, 181)]), fill='#1e1a18', stroke=INK, sw=1)
    pipe += ''.join(curve([(76 + k * 9, 164), (80 + k * 9, 188), (88 + k * 6, 212)], '#c86a3e', 1) for k in range(6))
    for (cx, cy, r) in ((180, 258, 13), (202, 264, 11), (222, 256, 14), (200, 246, 10)):
        pipe += path(poly([(cx - r, cy), (cx - r * 0.5, cy - r * 0.8), (cx + r * 0.7, cy - r * 0.6), (cx + r, cy + r * 0.2), (cx + r * 0.3, cy + r * 0.8), (cx - r * 0.7, cy + r * 0.6)]), fill='#2a2624', stroke='#0a0808', sw=0.8)
    pipe += T(84, 'pipas y carbón de FORJA', 11.5, 150, True) + T(290, 'carbón de cepa', 10.5, 200)
    left = heath_twig(150, 290, 1.0)
    right = heath_twig(150, 290, 1.0, '#c8d090')
    return pack(
        hoja=(hj + T(38, 'ramilla con', 10.5, 238) + T(52, 'pelos BLANCOS', 10.5, 238) + T(290, 'de 3 en 3 o 4 en 4', 10.5, 226), 'Hoja', 'Agujitas en pisos', 'Hojas como agujitas de 3 a 5 mm, en grupos de tres o cuatro alrededor de la rama. Las ramillas jóvenes tienen pelos blancos.'),
        flor=(fl + T(206, 'campanitas BLANCAS diminutas') + T(224, 'huelen a miel; febrero–mayo', 10), 'Flor', 'Miles de campanitas', 'Miles de campanitas blancas diminutas, con olor a miel, de febrero a mayo. Las abejas las adoran.'),
        tallo=(pipe, 'Para qué sirve', 'Pipas y carbón', 'La cepa, hervida y seca, es la mejor madera para pipas. Su carbón, muy caliente, se usa en la forja.'),
        raiz=(burl, 'Raíz', 'La cepa', 'Cepa redonda y muy dura a ras de suelo, de madera rojiza con dibujos. De ella rebrota después de un incendio.'),
        fruto=(''.join(circle(80 + (k % 4) * 46, 140 + (k // 4) * 46, 15, fill='#b89a78', stroke=INK, sw=0.9) + ''.join(line(80 + (k % 4) * 46, 140 + (k // 4) * 46, 80 + (k % 4) * 46 + 14 * math.cos(j * 1.57 + 0.78), 140 + (k // 4) * 46 + 14 * math.sin(j * 1.57 + 0.78), stroke='#6a4a2a', sw=1) for j in range(4)) for k in range(8)) + T(236, 'cápsulas de 2 mm') + T(252, 'con semillas como polvo', 10), 'Fruto', 'Diminuto', 'Cápsulas de unos 2 mm con semillas finas como polvo.'),
        evitar=(ev(left, 'flor BLANCA; ramilla peluda', 'Brezo blanco', 'Erica arborea', right, 'flor VERDOSA; ramilla lisa', 'Brezo de escobas', 'Erica scoparia', 'Dos brezos parecidos', False, True),
                ['Ninguno de los dos es tóxico. La cepa buena para pipas y forja es la del brezo blanco.', 'Sacar la cepa mata la planta: solo con permiso. Arde con mucha facilidad: no hagas fuego en su monte.']))


# ------------------------------------------------------------ GARRIC
def gar_leaf(x, y, a=0, s=1):
    out = hol_leaf(x, y, a, s * 0.62, False, '#4f7a3a')
    return out


def gar_acorn(x, y, s=1):
    out = ellipse(x, y, 13 * s, 22 * s, 0, fill='#a87a42', stroke=INK, sw=1) + circle(x, y + 22 * s, 2 * s, fill='#5a3a1a', stroke='none')
    out += path(smooth(tf([(-17, 0), (-19, -12), (-10, -26), (10, -26), (19, -12), (17, 0), (0, 5)], x, y, 0, s)), fill='#8a8a6a', stroke=INK, sw=1)
    for r in range(3):
        for k in range(6):
            px, py = (-15 + k * 6) * (1 - r * 0.18), -1 - r * 8
            out += path(poly(tf([(px - 1.8, py), (px + (px * 0.35), py - 1 + 5), (px + 1.8, py - 2)], x, y, 0, s)), fill='#b8b088', stroke=INK, sw=0.6)
    return out


def gar_bush(x, y, s=1):
    out = ''
    for a in (-0.75, -0.4, 0, 0.4, 0.75):
        t = at((0, -165), x, y, a, s)
        out += line(x, y, t[0], t[1], stroke='#7a6a54', sw=2.6 * s)
        for k in range(7):
            p = at((0, -42 - k * 19), x, y, a, s)
            out += gar_leaf(p[0], p[1], a + (-1) ** k * 0.95, 0.56 * s)
    return out + gar_acorn(x - 30 * s, y - 104 * s, 0.6 * s) + gar_acorn(x + 38 * s, y - 88 * s, 0.6 * s)


def holm_bush(x, y, s=1):
    out = ''
    for a in (-0.6, -0.2, 0.2, 0.6):
        t = at((0, -170), x, y, a, s)
        out += line(x, y, t[0], t[1], stroke='#7a6a54', sw=2.8 * s)
        for k in range(6):
            p = at((0, -46 - k * 23), x, y, a, s)
            out += holm_leaf(p[0], p[1], a + (-1) ** k * 0.95, 0.72 * s, k % 3 == 0, k % 2 == 1)
    return out + acorn(x - 26 * s, y - 100 * s, 0.75 * s)


def garric():
    fl = curve([(60, 100), (150, 70), (240, 92)], '#7a6a54', 4) + ''.join(catkin(86 + k * 32, 84 - 8 * math.sin(k * 0.8), 1.4, 58, 6, '#d8c860') for k in range(5)) + gar_leaf(84, 90, -0.7, 0.8) + gar_leaf(222, 84, 0.7, 0.8)
    wood = wood_block(60, 130, 110, 78, '#a8704a', '#96603e', grain='#7a4a2e', ray=True)
    for k in range(5):
        cx = 206 + (k % 3) * 24
        cy = 232 + (k // 3) * 22
        wood += path(poly([(cx - 13, cy), (cx - 6, cy - 11), (cx + 9, cy - 9), (cx + 13, cy + 3), (cx + 3, cy + 11), (cx - 9, cy + 8)]), fill='#2a2624', stroke='#0a0808', sw=0.8)
    return pack(
        hoja=(gar_leaf(90, 230, -0.05, 2.3) + gar_leaf(212, 230, 0.05, 2.3) + T(282, 'verde y BRILLANTE por las dos caras') + T(76, 'pinchos', 10.5, 150), 'Hoja', 'Pequeña y con pinchos', 'Hojas pequeñas, duras y con pinchos, verdes y brillantes por las DOS caras. Es la clave frente a la encina.'),
        flor=(fl + T(210, 'amentos amarillentos') + T(228, 'abril–mayo', 10), 'Flor', 'Amentos colgantes', 'Amentos amarillentos colgantes (macho) y florecillas hembra casi invisibles, en primavera.'),
        tallo=(wood + T(252, 'DURÍSIMA', 11.5, 112, True) + T(284, 'leña y carbón excelentes', 10.5, 200), 'Madera', 'De las más duras', 'Madera parda rojiza, durísima y muy pesada. Piezas pequeñas; da brasas y carbón de primera.'),
        raiz=wr('cepa que rebrota', 'Cepa y raíces muy extensas, que sujetan la tierra y rebrotan después de un incendio.'),
        fruto=(gar_acorn(110, 160, 2.1) + gar_acorn(216, 170, 1.4) + T(236, 'la cúpula PINCHA') + T(254, 'maduran en 2 años', 10), 'Fruto', 'Bellota con cúpula pinchuda', 'Bellotas metidas en una cúpula de escamas que pinchan. Muy amargas: tardan dos años en madurar.'),
        evitar=(ev(gar_bush(150, 288, 0.84), 'hoja BRILLANTE por debajo', 'Coscoja', 'Quercus coccifera', holm_bush(150, 288, 0.88), 'hoja GRIS por debajo', 'Encina', 'Quercus ilex', 'Dale la vuelta a la hoja', False, True),
                ['La encina tiene las hojas grises y peludas por debajo, y la cúpula de la bellota no pincha. Ninguna de las dos es tóxica.', 'El acebo tiene hojas mucho más grandes y bayas rojas tóxicas. El serrín de roble y coscoja no se respira: mascarilla.']))


SPECS = {'grevol': grevol, 'bruc': bruc, 'garric': garric}
