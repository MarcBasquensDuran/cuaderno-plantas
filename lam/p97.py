from h6 import *
from p38 import datura_plant
from p54 import datura_leaf
from p16 import foxglove_rosette
from p66 import senecio_plant


# ------------------------------------------------------------ RAVENISSA
def rav_leaf(x, y, a=0, s=1, color='#5f9a50'):
    return leaf(x, y, a, s, 110, 24, 'oblanceolada', 'dentado', teeth=8, tooth=4, color=color, pairs=5, petiole=8, lobes=4, lobe_depth=0.5, sw=0.9)


def rav_plant(x, y, s=1, fl='#fbf8ff'):
    out = ''
    for a in (-1.35, -0.95, 0.95, 1.35):
        out += rav_leaf(x, y, a, 0.8 * s)
    for (dx, h) in ((-34, 150), (4, 190), (40, 158)):
        out += curve([(x, y), (x + dx * 0.5 * s, y - h * 0.5 * s), (x + dx * s, y - h * s)], '#7a9a5a', 2.2 * s)
        out += rav_leaf(x + dx * 0.6 * s, y - h * 0.5 * s, 0.9 if dx > 0 else -0.9, 0.34 * s)
        for k in range(4):
            sd = (-1) ** k
            px, py = x + dx * (0.72 + k * 0.05) * s, y - h * (0.66 + k * 0.06) * s
            out += line(px, py, px + sd * 15 * s, py - 20 * s, stroke='#8aa860', sw=2.2 * s)
        for (ex, ey) in ((-10, -2), (0, -11), (10, -3), (1, 2)):
            out += cross_flower(x + (dx + ex) * s, y - h * s + ey * s, 8 * s, fl)
    return out


def ravenissa():
    fl = radial_flower(150, 165, 78, 4, '#fbf8ff', 'ancho', center='#d8d060', cr=9, a0=math.pi / 4)
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        for u in (-0.16, 0, 0.16):
            p, q = at((0, -18), 150, 165, a), at((0, -66), 150, 165, a + u)
            fl += line(p[0], p[1], q[0], q[1], stroke='#c8a8d8', sw=1)
    fl += ''.join(ellipse(150 + 13 * math.cos(k * 1.05), 165 + 13 * math.sin(k * 1.05), 3, 5, k * 1.05, fill='#e8d040', stroke=INK, sw=0.5) for k in range(6)) + T(276, '4 pétalos en CRUZ; se tiñen de lila', 10.5)
    fr = line(150, 290, 150, 70, stroke='#7a9a5a', sw=3)
    for k in range(6):
        sd = (-1) ** k
        yy = 262 - k * 28
        fr += line(150, yy, 150 + sd * 18, yy - 12, stroke='#7a9a5a', sw=1.6) + pod(150 + sd * 18, yy - 12, 1, 58, 5, '#a8b070', sd * 0.6, 8)
    return pack(
        hoja=(rav_leaf(150, 270, 0.03, 1.75) + T(66, 'PICA como la mostaza', 11, 150, True), 'Hoja', 'Con lóbulos', 'Hojas verdes con lóbulos y dientes irregulares. Pican como la mostaza.'),
        flor=(fl, 'Flor', 'Blanca, en cruz', 'Cuatro pétalos blancos en cruz, que con los días se vuelven violetas.'),
        tallo=stem('redondo', '#7a9a5a', 'alternas', 'algo peludo', False, 'Tallo', 'De 20 a 50 cm', 'Tallos ramificados de 20 a 50 cm, con pelitos cortos.', hairs=True),
        raiz=(root_panel('pivotante', '#d8c8a0', W=8, base=rosette_base(150, 110, '#5f9a50', 7, 60, 12, 'oblanceolada', 'dentado', lobes=3), labels=((150, 170, 206, 256, 'fina'),)), 'Raíz', 'Pivotante', 'Raíz fina con una roseta de hojas encima: en otoño e invierno es lo mejor para comer.'),
        fruto=(fr, 'Fruto', 'Vainas finas', 'Vainas finas y largas, levantadas, con dos filas de semillitas.'),
        evitar=(ev(rav_plant(150, 285, 1.0), '4 pétalos BLANCOS; pica', 'Rabaniza blanca', 'Diplotaxis erucoides', senecio_plant(150, 285, 1.0), 'botones AMARILLOS; no pica', 'Hierba cana', 'Senecio: daña el hígado', 'Qué evitar: hierba cana, tóxica'),
                ['En los mismos campos crece la hierba cana (Senecio), que daña el hígado: sus hojas no pican y sus flores son botones amarillos.', 'Nunca en viñas o campos tratados: el herbicida no se ve y no se va lavando.']))


# ------------------------------------------------------------ BLET BLANC
def cen_leaf(x, y, a=0, s=1, color='#7aa070', powder=True):
    out = leaf(x, y, a, s, 84, 30, 'aovada-ancha', 'dentado', teeth=5, tooth=7, color=color, pairs=3, petiole=26, sw=0.9)
    if powder:
        rnd = random.Random(int(x + y))
        for _ in range(34):
            t = rnd.uniform(0.1, 0.85)
            p = at((rnd.uniform(-1, 1) * 20 * math.sin(math.pi * min(1, t * 1.1)), -84 * t), x, y, a, s)
            out += circle(p[0], p[1], 1.1 * s, fill='#ffffff', stroke='none')
    return out


def cen_plant(x, y, s=1):
    out = line(x, y, x, y - 190 * s, stroke='#8aa870', sw=5 * s) + line(x - 1 * s, y, x - 1 * s, y - 180 * s, stroke='#b85a6a', sw=1 * s)
    for k, h in enumerate((30, 62, 94, 124, 150)):
        sd = (-1) ** k
        for u in (sd, -sd):
            b = at((0, -20), x, y - (h + (4 if u > 0 else 0)) * s, u * 1.0, s)
            out += cen_leaf(b[0], b[1], u * 1.0, (0.62 - k * 0.07) * s)
    for a in (-0.7, 0, 0.7):
        out += leaf(x, y - 184 * s, a, 0.32 * s, 84, 28, 'aovada-ancha', color='#e4ece0', pairs=2, petiole=2, sw=0.7)
    return out


def blet_blanc():
    fl = curve([(150, 290), (146, 180), (150, 80)], '#8aa870', 4)
    rnd = random.Random(4)
    for k in range(9):
        for sd in (-1, 1):
            yy = 262 - k * 20
            L = 44 - k * 3.4
            for j in range(4):
                fl += circle(148 + sd * (10 + j * L / 4), yy - j * 4, 5.6 - j * 0.6, fill=('#b8c8a0', '#d4dcc4')[j % 2], stroke=INK, sw=0.5)
    st = line(100, 285, 100, 80, stroke='#8aa870', sw=26)
    for dx, c in ((-9, '#5a8a4a'), (-3, '#c05a6a'), (4, '#5a8a4a'), (9, '#c05a6a')):
        st += line(100 + dx, 285, 100 + dx, 80, stroke=c, sw=2.4)
    st += T(180, 'RAYAS verdes', 10.5, 200) + T(196, 'o rojizas', 10.5, 200)
    pot = path('M80 180 L88 250 Q90 262 102 262 L198 262 Q210 262 212 250 L220 180Z', fill='#c8ccd0', stroke=INK, sw=1.3) + ellipse(150, 180, 70, 14, 0, fill='#8ab080', stroke=INK, sw=1.1) + ''.join(curve([(120 + k * 30, 158), (114 + k * 30, 142), (122 + k * 30, 128), (116 + k * 30, 112)], '#b8b8b0', 1.8) for k in range(3)) + T(82, 'hierve 5–8 minutos', 11, 150, True) + T(286, 'y TIRA EL AGUA', 11.5, 150, True, DANG)
    return pack(
        hoja=(cen_leaf(150, 238, 0, 1.85) + T(66, 'HARINA blanca', 11, 150, True), 'Hoja', 'Con harina blanca', 'Hojas en rombo o pata de oca, con un polvillo blanco como harina, sobre todo en las puntas y por debajo.'),
        flor=(fl, 'Flor', 'Bolitas verdes', 'Racimos de bolitas verdes harinosas, sin pétalos, de junio a septiembre.'),
        tallo=(st, 'Tallo', 'Con rayas', 'Tallo de 20 a 150 cm con rayas verdes o rojizas a lo largo.'),
        raiz=(root_panel('pivotante', '#d8c8a0', W=9, base=shoot_base(150, 110, '#8aa870', 50), labels=((150, 170, 206, 256, 'se arranca fácil'),)), 'Raíz', 'Pivotante', 'Raíz corta que se arranca bien de joven. Sale en tierra muy abonada.'),
        fruto=(pot, 'Cómo se come', 'Siempre hervido', 'Hervir y tirar el agua quita buena parte de los oxalatos y nitratos.'),
        evitar=(ev(cen_plant(150, 285, 1.0), 'puntas con HARINA blanca', 'Cenizo', 'Chenopodium album', datura_plant(150, 285, 0.9), 'sin harina; huele MAL', 'Estramonio', 'Datura: MORTAL', 'Qué evitar: estramonio, MORTAL'),
                ['Los dos salen en los huertos en verano. Frota la punta: el cenizo deja harina blanca en el dedo.', 'NO con piedras en el riñón ni para menores de 3 años. Boca seca, pupilas grandes o delirio: 112.']))


# ------------------------------------------------------------ REPUNXÓ
def bellf(x, y, s=1, a=0, color='#b0a8e8'):
    out = path(smooth(tf([(-7, 0), (7, 0), (12, -20), (16, -34), (26, -50), (12, -44), (0, -56), (-12, -44), (-26, -50), (-16, -34), (-12, -20)], x, y, a, s)), fill=color, stroke=INK, sw=0.9)
    for u in (-9, 0, 9):
        p, q = at((u * 0.4, -4), x, y, a, s), at((u, -40), x, y, a, s)
        out += line(p[0], p[1], q[0], q[1], stroke=dark(color, 0.2), sw=0.8 * s)
    for u in (-9, 0, 9):
        p, q = at((u * 0.6, 2), x, y, a, s), at((u * 1.6, -15), x, y, a, s)
        out += line(p[0], p[1], q[0], q[1], stroke='#6a8a4a', sw=1.6 * s)
    return out


def rap_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 74, 13, 'oblanceolada', 'festoneado', teeth=6, tooth=2, color='#7ab05a', pairs=3, petiole=20, sw=0.9)


def rap_rosette(x, y, s=1, root=False):
    out = ''
    if root:
        out += path(smooth([(x - 9 * s, y), (x + 9 * s, y), (x + 8 * s, y + 40 * s), (x + 2 * s, y + 92 * s), (x - 2 * s, y + 92 * s), (x - 8 * s, y + 40 * s)]), fill='#f8f4e8', stroke=INK, sw=1)
    for a in (-1.35, -0.95, -0.55, -0.15, 0.25, 0.6, 1.0, 1.4):
        b = at((0, -18), x, y, a, s)
        out += rap_leaf(b[0], b[1], a, s)
    return out


def repunxo():
    pl = line(150, 288, 150, 72, stroke='#7a9a5a', sw=2.6) + rap_rosette(150, 288, 0.7)
    for k in range(7):
        sd = (-1) ** k
        yy = 200 - k * 19
        pl += line(150, yy, 150 + sd * 14, yy - 8, stroke='#7a9a5a', sw=1.4) + bellf(150 + sd * 14, yy - 8, 0.52, sd * 0.6)
    fr = ellipse(150, 160, 24, 34, 0, fill='#b8a878', stroke=INK, sw=1.1) + ''.join(line(150 + dx, 132, 150 + dx * 1.2, 190, stroke='#8a7a50', sw=1) for dx in (-12, 0, 12)) + ''.join(line(150 + dx, 128, 150 + dx * 1.7, 102, stroke='#8a9a5a', sw=2.4) for dx in (-14, -5, 5, 14)) + T(232, 'cápsula; semilla como polvo')
    return pack(
        hoja=(rap_leaf(95, 246, -0.1, 1.8) + rap_leaf(205, 246, 0.1, 1.8) + T(292, 'pequeñas, onduladas; leche blanca al romper', 10), 'Hoja', 'Pequeña y ondulada', 'Hojas de la roseta pequeñas, lisas u onduladas, que se estrechan en un rabillo. Al romperlas sale un poco de leche blanca.'),
        flor=(bellf(150, 256, 3.0) + T(290, '5 puntas; mayo–julio', 10.5), 'Flor', 'Campanita lila', 'Campanitas lila azuladas de cinco puntas.'),
        tallo=(pl, 'Planta', 'Fina, de 40 a 100 cm', 'Tallo alto y fino con muchas campanitas, el segundo año.'),
        raiz=(root_panel('pivotante', '#f4eedc', W=1, L=30, base='') + rap_rosette(150, 112, 0.75, True) + ellipse(150, 160, 11, 48, 0, fill='#f8f4e8', stroke=INK, sw=1.1) + callout(160, 170, 220, 256, 'blanca y CARNOSA'), 'Raíz', 'Lo que se come', 'Raíz blanca, crujiente y dulce, como un rabanito largo. Se arranca en invierno.'),
        fruto=(fr, 'Fruto', 'Cápsula con agujeros', 'Cápsula que suelta semillas finísimas por unos agujeritos.'),
        evitar=(ev(rap_rosette(150, 200, 1.05, True), 'hoja PEQUEÑA; suelta leche', 'Rapónchigo', 'Campanula rapunculus', foxglove_rosette(150, 285, 1.0), 'GRANDE, gris, de terciopelo', 'Dedalera', 'Digitalis: MORTAL', 'Qué evitar: dedalera, MORTAL'),
                ['En invierno no tiene flor y su roseta se confunde con la dedalera, que PARA EL CORAZÓN. Cultívalo en líneas marcadas.', 'No arranques raíces del campo. Vómitos o mareo tras comer una roseta silvestre: 112.']))


SPECS = {'ravenissa': ravenissa, 'blet-blanc': blet_blanc, 'repunxo': repunxo}
