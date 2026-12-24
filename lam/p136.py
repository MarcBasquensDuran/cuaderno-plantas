from h6 import *
from p32 import sauco_branch
from p40 import ecballium, cucumber_plant
from p94 import art_plant, art_leaf


def pok_leaf(x, y, a=0, s=1):
    return leaf(x, y, a, s, 120, 32, 'eliptica', color='#6a9a4a', pairs=8, petiole=16, sw=1)


def pok_raceme(x, y, s=1, L=110, a=0, stage='ripe'):
    """Racimo colgante; (x,y) arriba."""
    out = curve([(x, y), (x + 4 * s, y + L * 0.5 * s), (x, y + L * s)], '#c02a6a', 3 * s)
    n = 13
    for k in range(n):
        t = k / (n - 1)
        r = (8.6 - 4 * t) * s
        for sd in (-1, 1):
            px, py = x + sd * (14 - 6 * t) * s, y + (8 + (L - 8) * t) * s
            col = {'ripe': '#2a1030' if t < 0.7 else '#6a8a3a', 'flower': '#fbeef2'}[stage]
            out += line(x + 2 * s, py - 3 * s, px, py, stroke='#c02a6a', sw=1.2 * s) + ellipse(px, py, r, r * 0.86, 0, fill=col, stroke=INK, sw=0.7)
            if stage == 'ripe':
                out += ellipse(px - r * 0.3, py - r * 0.3, r * 0.2, r * 0.2, 0, fill='#ffffff', stroke='none')
            else:
                out += circle(px, py, r * 0.36, fill='#8ab060', stroke='none')
    return out


def pok_plant(x, y, s=1):
    out = line(x, y, x, y - 130 * s, stroke='#b8285a', sw=8 * s)
    for (h, dx, dy) in ((60, -56, 60), (80, 58, 56), (128, -34, 60), (130, 34, 62)):
        out += line(x, y - h * s, x + dx * s, y - (h + dy) * s, stroke='#b8285a', sw=4.6 * s)
    for (px, py, a) in ((-30, 92, -1.6), (-54, 118, -0.7), (32, 110, 1.6), (56, 134, 0.7), (-16, 158, -1.3), (-32, 188, -0.3), (18, 160, 1.3), (32, 192, 0.3), (0, 40, -1.2), (0, 48, 1.2)):
        out += pok_leaf(x + px * s, y - py * s, a, 0.42 * s)
    for (px, py) in ((-46, 108), (46, 120), (-20, 168), (22, 172)):
        out += pok_raceme(x + px * s, y - py * s, 0.52 * s, 110)
    return out


def herba_carmi():
    fl = pok_raceme(110, 70, 1.5, 125, 0, 'flower') + radial_flower(226, 160, 34, 5, '#fbeef2', 'ancho', center='#8ab060', cr=12, sw=1) + T(214, '5 piezas blanco rosadas', 9.6, 222)
    return pack(
        hoja=(pok_leaf(150, 262, 0, 1.6), 'Hoja', 'Grande y lisa', 'Hojas grandes, enteras, lisas y en punta.'),
        flor=(fl, 'Flor', 'Racimo blanco', 'Racimos de florecitas blanco rosadas, de junio a septiembre.'),
        tallo=stem('redondo', '#b8285a', 'alternas', 'ROJO morado, grueso', True, 'Tallo', 'De 1 a 3 m', 'Tallos gruesos, jugosos y rojo morado, de 1 a 3 metros.'),
        raiz=(root_panel('pivotante', '#e8dcc0', L=160, W=26, base=line(150, 112, 150, 66, stroke='#b8285a', sw=9)) + T(284, 'lo MÁS TÓXICO', 12, 226, True, DANG), 'Raíz', 'Como un nabo blanco', 'Raíz gruesa y blanca, como un nabo. Es lo más tóxico.'),
        fruto=(pok_raceme(150, 62, 1.75, 118) + T(290, 'jugo morado que MANCHA', 11.5, 150, True, DANG), 'Fruto', 'Racimo que cuelga', 'Bayas negro moradas en racimo colgante. El jugo mancha.'),
        evitar=(ev(sauco_branch(150, 285, 0.95), 'hoja de FOLÍOLOS; plano', 'Saúco', 'Sambucus nigra', pok_plant(150, 288, 0.98), 'tallo ROJO; cuelga', 'Hierba carmín', 'MUY TÓXICA', 'Qué evitar: hierba carmín por saúco'),
                ['El saúco lleva las bolitas en ramillete plano. La hierba carmín, en racimo que cuelga como uvas.', 'Niño que ha comido bayas: 91 562 04 20 ya. Respira mal o convulsiona: 112.']))


def ecb_leaf(x, y, a=0, s=1):
    out = leaf(x, y, a, s, 92, 48, 'ovada', 'festoneado', teeth=7, tooth=5, color='#8aa890', pairs=5, petiole=30, sw=1)
    rnd = random.Random(3)
    for _ in range(40):
        p = at((rnd.uniform(-32, 32), -rnd.uniform(12, 74)), x, y, a, s)
        out += line(p[0], p[1], p[0] + 2 * s, p[1] - 3 * s, stroke='#e8eee4', sw=0.8)
    return out


def ecb_fruit(x, y, s=1, a=0):
    out = ellipse(x, y, 22 * s, 40 * s, a, fill='#9aba7a', stroke=INK, sw=1.1)
    rnd = random.Random(5)
    for _ in range(46):
        q, t = rnd.uniform(0, 6.283), math.sqrt(rnd.random())
        p = at((21 * t * math.cos(q), 38 * t * math.sin(q)), x, y, a, s)
        out += line(p[0], p[1], p[0] + 5 * s * math.cos(q), p[1] + 5 * s * math.sin(q), stroke='#f2f4e6', sw=1 * s)
    return out


def cogombre_salvatge():
    shoot = curve([(60, 292), (92, 220), (112, 176)], '#7a9a6a', 6) + ellipse(112, 172, 9, 5, 0.5, fill='#7a9a6a', stroke=INK, sw=0.9) + ecb_fruit(166, 128, 0.95, 0.85)
    rnd = random.Random(2)
    for k in range(22):
        t = rnd.random()
        shoot += circle(142 - 96 * t + rnd.uniform(-10, 10), 146 + 70 * t + rnd.uniform(-26, 26) * t, rnd.uniform(2, 3.4), fill='#3a2a1a' if k % 2 else '#c8dcae', stroke=INK, sw=0.4)
    face = path(smooth([(96, 286), (100, 232), (70, 208), (84, 188), (76, 150), (92, 104), (150, 80), (212, 104), (226, 170), (206, 230), (208, 286)]), fill='#f0d0b0', stroke=INK, sw=1.2)
    face += path(smooth([(96, 176), (126, 172), (160, 184), (174, 214), (174, 276)], False), stroke='#c86a5a', sw=13) + path(smooth([(92, 212), (124, 208), (150, 214)], False), stroke='#c86a5a', sw=9)
    face += ellipse(160, 212, 11, 19, 0.15, fill='#e0302a', stroke=INK, sw=1.2) + line(240, 128, 170, 200, stroke=DANG, sw=1.6)
    return pack(
        hoja=(ecb_leaf(150, 236, 0, 1.7), 'Hoja', 'Gris y áspera', 'Hojas grises, gruesas y muy ásperas.'),
        flor=(radial_flower(150, 168, 78, 5, '#f0e48a', 'oval', center='#d8b838', cr=16, veins=True, sw=1.1), 'Flor', 'Amarillo pálido', 'Flores amarillo pálido de cinco puntas, de abril a octubre.'),
        tallo=(ecballium(150, 288, 1.12), 'Planta', 'Rastrera, sin zarcillos', 'Planta rastrera, gris, sin zarcillos para trepar.'),
        raiz=(face + T(72, 'NO en la nariz', 13, 150, True, DANG) + T(124, 'campanilla', 10, 258, True) + T(246, 'se hincha', 11, 254, True, DANG) + T(262, 'y AHOGA', 11, 254, True, DANG), 'Peligro', 'Nunca en la nariz', 'Su jugo en la nariz hincha la campanilla y la garganta. Puede ahogar.'),
        fruto=(shoot + T(290, 'EXPLOTA: jugo a los ojos', 11.5, 200, True, DANG), 'Fruto', 'Se dispara', 'Pepinillo peludo que se dispara al tocarlo y lanza jugo y semillas.'),
        evitar=(ev(cucumber_plant(150, 290, 0.92), 'TREPA; fruto largo', 'Pepino', 'Cucumis sativus', ecballium(150, 286, 0.86), 'por el SUELO; peludo', 'Pepinillo del diablo', 'TÓXICO', 'Qué evitar: pepinillo del diablo'),
                ['No lo uses para la sinusitis. Si alguien se lo ha puesto en la nariz: urgencias; ahogo o voz rara: 112.', 'Jugo en los ojos: 15 minutos de agua y urgencias.']))


def amb_spike(x, y, s=1, a=0, L=90):
    out = line(x, y, *at((0, -L), x, y, a, s), stroke='#8aa050', sw=2 * s)
    for k in range(13):
        for sd in (-1, 1):
            p = at((sd * 5.5, -(8 + k * (L - 8) / 13)), x, y, a, s)
            out += path(smooth([(p[0] - 5 * s, p[1]), (p[0], p[1] - 5 * s), (p[0] + 5 * s, p[1]), (p[0], p[1] + 3 * s)]), fill='#b8c860', stroke=INK, sw=0.5) + circle(p[0], p[1] + 2.4 * s, 1.6 * s, fill='#e8d860', stroke='none')
    return out


def amb_plant(x, y, s=1):
    out = line(x, y, x, y - 160 * s, stroke='#a86a4a', sw=4 * s) + bris(x, y, y - 150 * s, s)
    for (h, sd) in ((22, -1), (30, 1), (62, -1), (70, 1), (102, -1), (110, 1)):
        out += art_leaf(*at((0, -10), x, y - h * s, sd * 1.05, s), sd * 1.05, (0.58 - h * 0.0014) * s, '#6a9a4a', 100)
    for (dx, h, a) in ((-24, 138, -0.35), (24, 138, 0.35)):
        out += line(x, y - 118 * s, x + dx * s, y - h * s, stroke='#a86a4a', sw=2 * s) + amb_spike(x + dx * s, y - h * s, 0.66 * s, a)
    return out + amb_spike(x, y - 150 * s, 0.78 * s)


def bris(x, y0, y1, s):
    out = ''
    for k in range(22):
        yy = y0 + (y1 - y0) * k / 22
        out += line(x, yy, x + (-1) ** k * 7 * s, yy - 3 * s, stroke='#d8c8b8', sw=0.8)
    return out


def ambrosia():
    pol = ''
    rnd = random.Random(6)
    for (px, py, r) in ((150, 160, 58),):
        for k in range(26):
            a = k * 0.2417
            pol += path(poly([(px + r * math.cos(a - 0.09), py + r * math.sin(a - 0.09)), (px + (r + 13) * math.cos(a), py + (r + 13) * math.sin(a)), (px + r * math.cos(a + 0.09), py + r * math.sin(a + 0.09))]), fill='#e8c840', stroke=INK, sw=0.8)
        pol += circle(px, py, r, fill='#f0d458', stroke=INK, sw=1.2)
        for k in range(26):
            q = r * 0.88 * math.sqrt((k + 0.5) / 26)
            pol += path(poly([(px + q * math.cos(k * 2.4) - 3, py + q * math.sin(k * 2.4) + 3), (px + q * math.cos(k * 2.4), py + q * math.sin(k * 2.4) - 5), (px + q * math.cos(k * 2.4) + 3, py + q * math.sin(k * 2.4) + 3)]), fill='#c8a02a', stroke='none')
    cal = ''
    for k, (m, c) in enumerate((('jun', OK), ('jul', OK), ('ago', DANG), ('sep', DANG), ('oct', DANG))):
        cal += path(poly([(26 + k * 50, 124), (72 + k * 50, 124), (72 + k * 50, 176), (26 + k * 50, 176)]), fill=c, stroke=INK, sw=1) + text(49 + k * 50, 155, m, 12.5, 'middle', fill='#ffffff', weight='bold')
    return pack(
        hoja=(art_leaf(150, 244, 0, 1.45, '#6a9a4a') + T(290, 'VERDE por los dos lados', 11, 150, True), 'Hoja', 'Muy recortada', 'Hojas muy recortadas, verdes por los dos lados.'),
        flor=(amb_spike(150, 288, 2.2, 0, 96), 'Flor', 'Espiga verde', 'Espigas de bolitas verdes que cuelgan, sin pétalos.'),
        tallo=(amb_plant(150, 288, 1.0), 'Planta', 'De 20 cm a 1 m', 'Hierba de verano muy ramosa, con el tallo peludo y rojizo.'),
        raiz=(cal + T(204, 'arráncala', 11.5, 74, True, OK) + T(204, 'polen: NO la toques', 11.5, 200, True, DANG) + T(230, 'con guantes, antes de la flor', 10.5), 'Cuándo', 'Antes de agosto', 'Arráncala en junio o julio, antes de que florezca. Después, no la toques.'),
        fruto=(pol + T(266, 'polen al microscopio', 10.5) + T(284, 'ALERGIA y ASMA', 12.5, 150, True, DANG), 'Polen', 'Bola de pinchos', 'Una sola planta suelta millones de granos de polen. Da alergia y asma.'),
        evitar=(ev(art_plant(150, 288, 0.98), 'envés BLANCO; huele', 'Artemisa', 'Artemisia vulgaris', amb_plant(150, 288, 0.98), 'VERDE; no huele', 'Ambrosía', 'ALERGIA fuerte', 'Artemisa y ambrosía'),
                ['Dale la vuelta a la hoja: blanca, artemisa; verde, ambrosía.', 'Ahogo o pitos al respirar: 112. Si la ves en flor, no la arranques: avisa al ayuntamiento.']))


SPECS = {'herba-carmi': herba_carmi, 'cogombre-salvatge': cogombre_salvatge, 'ambrosia': ambrosia}
