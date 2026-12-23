from h6 import *
from p76 import horseradish, aconite_tubers
from p26 import aethusa_specimen


# ------------------------------------------------------------ CAPUTXINA
def nas_leaf(x, y, r=40, color='#7aaa5a'):
    pts = [(x + r * (1 + 0.035 * math.cos(9 * t)) * math.cos(t), y + r * (1 + 0.035 * math.cos(9 * t)) * math.sin(t)) for t in [2 * math.pi * k / 40 for k in range(40)]]
    out = path(smooth(pts), fill=color, stroke=INK, sw=1)
    for k in range(9):
        a = 2 * math.pi * k / 9
        out += line(x, y, x + r * 0.9 * math.cos(a), y + r * 0.9 * math.sin(a), stroke='#d8e8b8', sw=max(0.8, r * 0.03))
    return out + circle(x, y, r * 0.07, fill='#e8f0c8', stroke='none')


def nas_flower(x, y, s=1, color='#f08a20', spur=True):
    out = ''
    if spur:
        out += path(smooth(tf([(-6, 4), (-40, 26), (-74, 58), (-66, 62), (-32, 40), (4, 14)], x, y, 0, s)), fill='#e8a040', stroke=INK, sw=0.8)
    for k in range(5):
        a = 2 * math.pi * k / 5
        out += path(smooth(tf(petal_shape(44, 27, 'escotado'), x, y, a, s)), fill=color, stroke=INK, sw=0.8)
        if k in (0, 1, 4):
            for u in (-0.16, 0, 0.16):
                p, q = at((0, -10), x, y, a + u, s), at((0, -27), x, y, a + u, s)
                out += line(p[0], p[1], q[0], q[1], stroke='#9a2a1a', sw=1.3 * s)
    return out + circle(x, y, 6 * s, fill='#f8d860', stroke=INK, sw=0.6)


def nas_plant(x, y, s=1):
    out = ''
    for (dx, dy, r) in ((-46, -60, 27), (40, -50, 25), (-20, -112, 25), (52, -118, 22), (-58, -138, 20), (8, -40, 24)):
        out += curve([(x, y), (x + dx * 0.4 * s, y + dy * 0.6 * s), (x + dx * s, y + dy * s)], '#8aaa60', 2 * s) + nas_leaf(x + dx * s, y + dy * s, r * s)
    for (dx, dy, c) in ((12, -160, '#f08a20'), (-30, -190, '#f2c020'), (58, -186, '#d8401a')):
        out += curve([(x, y - 30 * s), (x + dx * 0.6 * s, y + dy * 0.7 * s), (x + dx * s, y + dy * s)], '#8aaa60', 1.6 * s) + nas_flower(x + dx * s, y + dy * s, 0.5 * s, c)
    return out


def umbilicus(x, y, s=1):
    out = line(x, y, x, y - 190 * s, stroke='#a8b070', sw=3 * s)
    for k in range(13):
        sd = (-1) ** k
        out += tubular_flower(x + sd * 4 * s, y - (70 + k * 9) * s, 0.75 * s, '#dce4b0', sd * 2.4, 18, 4, 2, 5)
    for (dx, dy, r) in ((-44, -26, 24), (40, -30, 25), (-14, -44, 20), (18, -8, 21)):
        cx, cy = x + dx * s, y + dy * s
        pts = [(cx + r * s * (1 + 0.06 * math.cos(11 * t)) * math.cos(t), cy + r * 0.8 * s * (1 + 0.06 * math.cos(11 * t)) * math.sin(t)) for t in [2 * math.pi * j / 44 for j in range(44)]]
        out += path(smooth(pts), fill='#6a9a60', stroke=INK, sw=0.9) + ellipse(cx, cy, r * 0.3 * s, r * 0.2 * s, 0, fill='#4f7a48', stroke=INK, sw=0.6)
    return out


def caputxina():
    fr = ''
    for a in (0, 2.094, 4.189):
        cx, cy = 100 + 22 * math.sin(a), 160 - 22 * math.cos(a)
        fr += circle(cx, cy, 22, fill='#8ab060', stroke=INK, sw=1) + curve([(cx - 12, cy - 10), (cx, cy), (cx - 6, cy + 14)], '#5a7a3a', 1) + curve([(cx + 6, cy - 14), (cx + 10, cy), (cx + 4, cy + 14)], '#5a7a3a', 1)
    fr += circle(222, 160, 20, fill='#c8a878', stroke=INK, sw=1) + curve([(210, 150), (222, 158), (216, 172)], '#8a6a40', 1.2) + curve([(230, 146), (234, 160), (228, 174)], '#8a6a40', 1.2)
    return pack(
        hoja=(curve([(150, 165), (170, 230), (150, 290)], '#8aaa60', 5) + nas_leaf(150, 160, 78) + callout(150, 160, 236, 262, 'rabillo en el CENTRO', 'middle'), 'Hoja', 'Redonda como un platillo', 'Hojas redondas con el rabillo clavado en el centro, como un paraguas. Las gotas de agua ruedan sin mojarlas.'),
        flor=(nas_flower(172, 140, 1.7) + callout(64, 234, 100, 276, 'ESPOLÓN', 'middle') + T(276, 'pica como el berro', 10.5, 216), 'Flor', 'Con espolón', 'Flores grandes naranjas, amarillas o rojas, con un espolón largo por detrás. Se comen y pican.'),
        tallo=stem('redondo', '#8aaa60', 'alternas', 'jugoso, rastrero', False, 'Tallo', 'Tierno y trepador', 'Tallos tiernos y jugosos que se arrastran o trepan enrollando el rabillo de las hojas.'),
        raiz=(root_panel('fibrosa', '#d8c8a0', base=shoot_base(150, 110, '#8aaa60', 40), L=95), 'Raíz', 'Fina y corta', 'Raíces finas y cortas. Con las primeras heladas la planta muere.'),
        fruto=(fr + T(214, 'VERDES, de tres en tres:', 10.5, 100) + T(230, 'en vinagre', 10.5, 100) + T(214, 'seco:', 10.5, 224) + T(230, 'para sembrar', 10.5, 224), 'Fruto', 'Grupos de tres', 'Frutos arrugados en grupos de tres. Verdes y blandos se encurten como alcaparras; secos, son la semilla.'),
        evitar=(ev(nas_plant(150, 288, 1.0), 'flor con ESPOLÓN; hoja fina', 'Capuchina', 'Tropaeolum majus', umbilicus(150, 288, 1.05), 'hoja CARNOSA con hoyuelo', 'Ombligo de Venus', 'Umbilicus rupestris', 'Capuchina y ombligo de Venus', False, True),
                ['El ombligo de Venus, de los muros, también tiene hojas redondas, pero carnosas, con un hoyuelo en el centro y flores verdosas. No es tóxico.', 'Come solo capuchinas sin tratar. En cantidad irritan el estómago.']))


# ------------------------------------------------------------ RAVE RUSTICÀ
def rr_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 200, 40, 'oblonga', 'festoneado', teeth=22, tooth=2.4, color='#5f8a45', pairs=11, petiole=40, sw=1)


def rave_rusti():
    fl = line(150, 290, 150, 150, stroke='#7a9a5a', sw=3)
    fl += irregular_panicle(150, 260, 1.0, 180, lambda x, y: cross_flower(x, y, 6.5, '#ffffff'), '#7a9a5a', 2, 9, 7, 62, False)
    rz = soil(96) + path(smooth([(122, 100), (120, 170), (128, 240), (140, 284), (152, 284), (162, 240), (172, 170), (174, 100)]), fill='#c8a878', stroke=INK, sw=1.1)
    for k in range(9):
        rz += path(f'M{f(123 + k * 0.8)} {f(116 + k * 17)} q24 5 {f(48 - k * 2)} 0', stroke='#8a6a44', sw=0.8)
    for (yy, sd) in ((180, 1), (215, -1), (250, 1)):
        rz += curve([(148 + sd * 22, yy), (148 + sd * 52, yy + 14), (148 + sd * 78, yy + 40)], '#c8a878', 4)
    rz += circle(246, 146, 30, fill='#c8a878', stroke=INK, sw=1) + circle(246, 146, 25, fill='#fdfcf4', stroke='none') + circle(246, 146, 13, fill='none', stroke='#d8d4c0', sw=1.2)
    left = horseradish(150, 158, 0.8)
    right = aconite_tubers(150, 130, 1.55) + line(150, 60, 150, 128, stroke='#5a7a4a', sw=4) + T(272, 'corta y OSCURA', 13, 150, True, DANG)
    return pack(
        hoja=(rr_leaf(150, 250, 0.04, 0.95) + callout(180, 150, 240, 74, 'hasta 80 cm', 'middle'), 'Hoja', 'Enorme, como de acelga áspera', 'Hojas muy grandes, largas, onduladas y dentadas, con un nervio central blanco. Salen todas del suelo.'),
        flor=(fl, 'Flor', 'Blanca, en cruz', 'Racimos altos de florecitas blancas de cuatro pétalos en cruz, en mayo y junio. Aquí florece poco.'),
        tallo=stem('redondo', '#7a9a5a', 'alternas', 'solo sale para florecer', True, 'Tallo', 'Solo el de la flor', 'El único tallo es el de la flor, de hasta 1 metro. Las hojas salen del suelo.', ribs=8),
        raiz=(rz + T(192, 'BLANCA por dentro', 10, 240) + T(66, 'al rallarla hace LLORAR', 10.5, 215), 'Raíz', 'Es lo que se come', 'Raíz larga y cilíndrica, parda por fuera y blanca y fibrosa por dentro. Entera no huele; al rallarla pica muchísimo.'),
        fruto=(T(130, 'Casi nunca da semillas:', 11.5) + T(148, 'se planta un trozo de raíz', 11.5) + path(smooth([(90, 200), (200, 184), (212, 196), (204, 208), (96, 218)]), fill='#c8a878', stroke=INK, sw=1) + ''.join(line(110 + k * 22, 212 - k * 2, 104 + k * 22, 232, stroke='#b8986a', sw=1) for k in range(5)) + T(262, 'cualquier trozo rebrota', 10.5), 'Fruto', 'Se multiplica por raíz', 'Casi nunca da semilla útil. Se planta un trozo de raíz de 15 a 20 cm, y cualquier resto rebrota.'),
        evitar=(ev(left, 'raíz LARGA y blanca; pica', 'Rábano picante', 'Armoracia rusticana', right, 'nabitos OSCUROS; no pica', 'Acónito', 'Aconitum: MORTAL', 'Qué evitar: raíz de acónito, MORTAL'),
                ['PELIGRO MORTAL: la raíz del acónito se ha comido por rábano picante. Es corta, oscura, en forma de nabito doble y NO pica al rallarla: adormece la lengua.', 'Desentierra solo la planta que marcaste tú. Hormigueo en la boca después de comerla: 112.']))


# ------------------------------------------------------------ PIMPINELLA
def pim_leaf(x, y, a=0, s=1, n=8, color='#6f9a5a'):
    out = path(poly([at((0, 34), x, y, a, s), at((0, -150), x, y, a, s)], False), stroke='#a8605a', sw=1.8 * s)
    for k in range(n):
        h = 6 + k * 144 / n
        for sd in (-1, 1):
            p = at((sd * 2, -h), x, y, a, s)
            out += leaf(p[0], p[1], a + sd * 1.45, s, 21 - abs(k - n * 0.55) * 1.1, 10.5 - abs(k - n * 0.55) * 0.4, 'aovada-ancha', 'dentado', teeth=5, tooth=3, color=color, vein='media', pairs=0, petiole=2, sw=0.7)
    p = at((0, -150), x, y, a, s)
    return out + leaf(p[0], p[1], a, s, 20, 10, 'aovada-ancha', 'dentado', teeth=5, tooth=3, color=color, vein='media', pairs=0, petiole=1, sw=0.7)


def pim_head(x, y, r=16):
    out = ''
    for k in range(12):
        a = math.pi * (0.08 + 0.84 * k / 11)
        ex, ey = x + r * 1.5 * math.cos(a), y + r * 1.6 * math.sin(a) + r * 0.2
        out += line(x + r * 0.7 * math.cos(a), y + r * 0.7 * math.sin(a), ex, ey, stroke='#a8a870', sw=0.7) + ellipse(ex, ey, 1.6, 2.6, 0, fill='#e8d860', stroke='none')
    out += circle(x, y, r, fill='#8a9a6a', stroke=INK, sw=0.9)
    for k in range(22):
        a, q = k * 2.4, r * 0.9 * math.sqrt((k + 0.5) / 22)
        out += circle(x + q * math.cos(a), y + q * math.sin(a), r * 0.15, fill='#a8b080', stroke='#6a7a4a', sw=0.4)
    for k in range(9):
        a = -math.pi * (0.15 + 0.7 * k / 8)
        ex, ey = x + r * 1.05 * math.cos(a), y + r * 1.05 * math.sin(a)
        out += line(x + r * 0.7 * math.cos(a), y + r * 0.7 * math.sin(a), ex, ey, stroke='#c83a4a', sw=1) + circle(ex, ey, r * 0.14, fill='#d84a5a', stroke='none')
    return out


def pim_plant(x, y, s=1):
    out = ''
    for a in (-1.15, -0.75, 0.75, 1.15, -0.35, 0.35):
        out += pim_leaf(*at((0, -20), x, y, a, s), a, 0.68 * s)
    for (dx, h) in ((-26, 190), (6, 215), (34, 180)):
        out += curve([(x, y - 10 * s), (x + dx * 0.4 * s, y - h * 0.6 * s), (x + dx * s, y - h * s)], '#a8605a', 1.8 * s) + pim_head(x + dx * s, y - (h + 6) * s, 9 * s)
    return out


def pimpinella():
    fr = ''
    for k in range(3):
        cx = 80 + k * 70
        fr += ellipse(cx, 165, 20, 28, 0, fill='#b89a68', stroke=INK, sw=1)
        for d in (-13, 0, 13):
            fr += curve([(cx + d * 0.4, 139), (cx + d, 165), (cx + d * 0.4, 191)], '#7a5a30', 1.6)
        for j in range(8):
            fr += line(cx - 12 + (j % 4) * 7, 150 + (j // 4) * 20, cx - 8 + (j % 4) * 7, 156 + (j // 4) * 20, stroke='#8a6a40', sw=0.8)
    return pack(
        hoja=(pim_leaf(150, 250, 0, 1.25, 8) + callout(176, 160, 236, 76, 'folíolos REDONDOS', 'middle') + T(292, 'huele a PEPINO', 11, 228, True), 'Hoja', 'Muchos folíolos iguales', 'Hojas largas con 9 a 25 folíolos redondos, de dientes bien marcados y todos parecidos. Huelen a pepino.'),
        flor=(line(150, 290, 150, 180, stroke='#a8605a', sw=3) + pim_head(150, 150, 46) + callout(168, 104, 232, 72, 'arriba, hilos ROJOS', 'middle') + callout(102, 210, 72, 262, 'abajo, estambres', 'middle'), 'Flor', 'Bolita verde y roja', 'Cabezuelas redondas verdosas, con hilos rojos arriba (flores hembra) y estambres colgando abajo (macho).'),
        tallo=stem('estriado', '#a8706a', 'alternas', 'fino, rojizo', False, 'Tallo', 'Fino y con rayas', 'Tallos finos y rojizos de 20 a 50 cm, con rayas, casi sin hojas arriba.', ribs=8),
        raiz=(root_panel('pivotante', '#8a6044', W=11, base=pim_leaf(150, 108, -0.9, 0.36) + pim_leaf(150, 108, 0.9, 0.36) + pim_leaf(150, 108, 0, 0.36), labels=((150, 175, 210, 250, 'fuerte y honda'),)), 'Raíz', 'Honda: aguanta la sequía', 'Raíz fuerte y profunda, que le permite seguir verde en sequía y en invierno.'),
        fruto=(fr + T(224, 'con 4 costillas y arrugas') + T(240, 'junio–agosto', 10), 'Fruto', 'Pequeño y rugoso', 'Frutitos secos de 3 a 4 mm, con cuatro costillas y arrugas. Se siembran tal cual.'),
        evitar=(ev(pim_plant(150, 288, 1.0), 'folíolos REDONDOS e iguales', 'Pimpinela', 'Sanguisorba minor', aethusa_specimen(), 'hojas en trocitos DESIGUALES', 'Perejil de perro', 'Aethusa: MORTAL', 'Qué evitar: umbelíferas tóxicas'),
                ['Las umbelíferas tóxicas (cicuta, perejil de perro) tienen hojas partidas en trocitos desiguales y no huelen a pepino.', 'Si los folíolos no son redondos, dentados y todos parecidos, no la recojas.']))


SPECS = {'caputxina': caputxina, 'rave-rusti': rave_rusti, 'pimpinella': pimpinella}
