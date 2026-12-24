from h6 import *
from p25 import tendril
from p38 import zucchini


def vine5(x, y, a=0, s=1, col='#5a8a42', depth=0.3, lobes=5):
    return palm_leaf(x, y, a, s, 58, lobes, depth, col, teeth=5, tooth=3, petiole=46)


def palm_leaf(*a, **k):
    from p03 import palm_leaf as pl
    return pl(*a, **k)


def trellis(x, y, s=1, H=226):
    out = ''.join(line(x + dx * s, y, x + dx * s, y - H * s, stroke='#c8b890', sw=2 * s) for dx in (-60, -20, 20, 60))
    return out + ''.join(line(x - 62 * s, y - h * s, x + 62 * s, y - h * s, stroke='#c8b890', sw=1.6 * s) for h in (30, 90, 150, 210))


def luf_fruit(x, y, s=1, dry=False):
    """(x,y) = arriba."""
    col = '#b89a60' if dry else '#5f9a42'
    out = line(x, y - 14 * s, x, y + 2 * s, stroke='#6a7a3a', sw=4 * s) + path(smooth([(x - 7 * s, y), (x - 15 * s, y + 30 * s), (x - 20 * s, y + 90 * s), (x - 15 * s, y + 124 * s), (x, y + 134 * s), (x + 15 * s, y + 124 * s), (x + 20 * s, y + 90 * s), (x + 15 * s, y + 30 * s), (x + 7 * s, y)]), fill=col, stroke=INK, sw=1.1)
    for k in (-0.6, -0.2, 0.2, 0.6):
        out += curve([(x + k * 9 * s, y + 6 * s), (x + k * 28 * s, y + 80 * s), (x + k * 14 * s, y + 126 * s)], dark(col, 0.28), 1.3 * s)
    return out


def sponge(x, y, s=1):
    out = path(smooth([(x - 26 * s, y - 62 * s), (x - 32 * s, y), (x - 26 * s, y + 62 * s), (x + 26 * s, y + 62 * s), (x + 32 * s, y), (x + 26 * s, y - 62 * s)]), fill='#f0e2b8', stroke=INK, sw=1.2)
    rnd = random.Random(4)
    for _ in range(90):
        px, py = x + rnd.uniform(-24, 24) * s, y + rnd.uniform(-56, 56) * s
        a = rnd.uniform(0, 3.14)
        out += line(px, py, px + 12 * s * math.cos(a), py + 12 * s * math.sin(a), stroke=('#c8a868', '#a88848', '#dcc48c')[_ % 3], sw=1.2 * s)
    return out


def cuc_flower(x, y, r, col, ctr='#e8b020'):
    return radial_flower(x, y, r, 5, col, 'ancho', center=ctr, cr=r * 0.17, veins=True, sw=1)


def luffa():
    cut = circle(214, 164, 46, fill='#5f9a42', stroke=INK, sw=1.1) + circle(214, 164, 40, fill='#f6f4dc', stroke='none') + ''.join(ellipse(214 + 20 * math.cos(k * 2.094), 164 + 20 * math.sin(k * 2.094), 11, 14, k, fill='#e8e8c0', stroke='#c8c898', sw=1) + ellipse(214 + 20 * math.cos(k * 2.094), 164 + 20 * math.sin(k * 2.094), 3, 5, k, fill='#3a2a1a', stroke='none') for k in range(3))
    plant = trellis(150, 290) + path(smooth([(120, 290), (132, 200), (104, 130), (160, 90), (200, 74)], False), stroke='#6a8a3a', sw=4) + ''.join(vine5(px, py, a, 0.42) for (px, py, a) in ((108, 220, -0.6), (150, 156, 0.6), (96, 104, -0.4), (176, 66, 0.2))) + luf_fruit(140, 130, 0.72) + luf_fruit(196, 96, 0.72) + cuc_flower(118, 74, 15, '#f2cc20') + tendril(196, 78, 1.2, 1)
    return pack(
        hoja=(vine5(150, 196, 0, 1.6, depth=0.36), 'Hoja', 'De 5 a 7 puntas', 'Hojas grandes y ásperas, de cinco a siete puntas.'),
        flor=(cuc_flower(150, 168, 84, '#f2cc20'), 'Flor', 'Amarilla y grande', 'Flores amarillas grandes, de julio a septiembre.'),
        tallo=(plant, 'Planta', 'Trepa de 5 a 8 m', 'Trepadora con zarcillos: necesita una valla o pérgola fuerte.'),
        raiz=(sponge(150, 156, 1.3) + T(262, 'seca, pelada y sin semillas', 10.5) + T(282, 'sécala tras cada uso', 11.5, 150, True), 'Esponja', 'La esponja', 'Es la red de dentro del fruto seco. Sécala tras cada uso y cámbiala cada mes.'),
        fruto=(luf_fruit(92, 90, 1.3) + cut + T(236, 'tierna, por dentro', 10.5, 214), 'Fruto', 'Como un calabacín', 'Fruto alargado como un calabacín, con rayas y semillas negras.'),
        evitar=(ev(luf_fruit(150, 96, 0.95), 'menos de 15 cm: TIERNA', 'Para comer', 'pelada y cocinada', luf_fruit(150, 96, 1.2, True), 'marrón y SECA', 'Para esponja', 'ya no se come', 'Tierna y seca', False),
                ['Si un trozo AMARGA, escúpelo y tira el fruto entero.', 'Vómitos o diarrea tras comerla: 91 562 04 20. Con sangre o mareo: 112.']))


def bottle(x, y, s=1, col='#a8c47a', dry=False):
    """Calabaza vinatera; (x,y) arriba."""
    if dry:
        col = '#c89a58'
    out = line(x, y - 16 * s, x, y + 2 * s, stroke='#8a7a4a', sw=4.4 * s) + path(smooth([(x - 7 * s, y), (x - 24 * s, y + 18 * s), (x - 26 * s, y + 40 * s), (x - 13 * s, y + 60 * s), (x - 38 * s, y + 84 * s), (x - 44 * s, y + 116 * s), (x - 26 * s, y + 144 * s), (x, y + 150 * s), (x + 26 * s, y + 144 * s), (x + 44 * s, y + 116 * s), (x + 38 * s, y + 84 * s), (x + 13 * s, y + 60 * s), (x + 26 * s, y + 40 * s), (x + 24 * s, y + 18 * s), (x + 7 * s, y)]), fill=col, stroke=INK, sw=1.2)
    rnd = random.Random(int(x + 2))
    for _ in range(18):
        t = rnd.random()
        px, py = (x + rnd.uniform(-30, 30) * s, y + rnd.uniform(94, 138) * s) if t > 0.35 else (x + rnd.uniform(-16, 16) * s, y + rnd.uniform(16, 44) * s)
        out += ellipse(px, py, 3.4 * s, 2.2 * s, rnd.uniform(0, 3), fill=light(col, 0.4) if not dry else dark(col, 0.12), stroke='none')
    return out


def carbassa_vi():
    plant = trellis(150, 290) + path(smooth([(116, 290), (128, 200), (100, 130), (160, 84), (206, 74)], False), stroke='#8aa86a', sw=4) + ''.join(heart_leaf(px, py, a, 0.62, S=3.4, color='#7aa468', petiole=26, tip=0.9) for (px, py, a) in ((104, 218, -0.6), (150, 150, 0.6), (92, 108, -0.4), (178, 70, 0.2))) + bottle(150, 128, 0.62) + bottle(206, 96, 0.62) + cuc_flower(120, 72, 16, '#ffffff', '#d8e0a0')
    pilg = line(214, 292, 214, 62, stroke='#8a6a40', sw=7) + path(smooth([(214, 82), (180, 88), (166, 104)], False), stroke='#a8845a', sw=2.4) + bottle(166, 116, 0.86, dry=True) + path(smooth([(60, 196), (66, 158), (92, 142), (118, 158), (124, 196), (92, 206)]), fill='#f4ecd8', stroke=INK, sw=1.2) + ''.join(line(92, 200, 92 + (k - 3) * 9, 150 + abs(k - 3) * 3, stroke='#b8a888', sw=1.4) for k in range(7)) + T(236, 'bordón y concha', 10.5, 92)
    return pack(
        hoja=(heart_leaf(150, 226, 0, 1.25, S=5.0, color='#7aa468', petiole=44, tip=0.9) + T(290, 'suave como terciopelo', 10.5, 222), 'Hoja', 'De terciopelo', 'Hojas grandes, redondeadas y suaves como terciopelo.'),
        flor=(path(poly([(12, 60), (288, 60), (288, 292), (12, 292)]), fill='#4a5478', stroke='none') + cuc_flower(150, 172, 84, '#ffffff', '#d8e0a0') + T(280, 'se abre al ATARDECER', 11.5, 150, True, '#ffffff'), 'Flor', 'Blanca, de noche', 'Flores blancas que se abren al atardecer. Las demás calabazas las tienen amarillas.'),
        tallo=(plant, 'Planta', 'Mejor colgada', 'Trepadora fuerte. Colgado, el fruto sale con el cuello recto.'),
        raiz=(pilg, 'Uso', 'Calabaza de peregrino', 'Seca es dura como madera: botella, cuenco o cucharón.'),
        fruto=(bottle(150, 96, 1.2) + T(290, 'pruébala con la punta de la lengua', 10.5), 'Fruto', 'Botella verde', 'Fruto con forma de botella o de ocho, verde claro de joven.'),
        evitar=(ev(bottle(150, 90, 0.92), 'muy tierna; NO amarga', 'Dulce', 'se cocina', bottle(150, 90, 0.92, '#7a9a4a') + line(84, 236, 216, 84, stroke=DANG, sw=8), 'AMARGA', 'Amarga', 'puede MATAR', 'Qué evitar: calabaza amarga'),
                ['Cocerla no quita el veneno. Nunca bebas zumo de calabaza que amargue.', 'Vómitos, diarrea o sangre tras comerla: 112. Un bocado y estás bien: 91 562 04 20.']))


def bit_melon(x, y, s=1, ripe=False, opened=False):
    """(x,y) = arriba."""
    col = '#f0922a' if ripe else '#7ab04a'
    out = line(x, y - 16 * s, x, y + 2 * s, stroke='#6a8a3a', sw=3 * s) + path(smooth([(x - 4 * s, y), (x - 18 * s, y + 20 * s), (x - 27 * s, y + 62 * s), (x - 18 * s, y + 104 * s), (x, y + 130 * s), (x + 18 * s, y + 104 * s), (x + 27 * s, y + 62 * s), (x + 18 * s, y + 20 * s), (x + 4 * s, y)]), fill=col, stroke=INK, sw=1.1)
    if opened:
        out += path(smooth([(x, y + 26 * s), (x - 14 * s, y + 62 * s), (x - 8 * s, y + 104 * s), (x, y + 116 * s), (x + 8 * s, y + 104 * s), (x + 14 * s, y + 62 * s)]), fill='#f8d8a0', stroke=INK, sw=0.9) + ''.join(ellipse(x + ((k % 2) * 11 - 5.5) * s, y + (44 + k * 11) * s, 5.4 * s, 7 * s, 0.2, fill='#d8202a', stroke=INK, sw=0.7) for k in range(6))
        return out
    for r in range(11):
        yy = y + (10 + r * 10.6) * s
        w = 27 * math.sin(math.pi * min(0.97, 0.1 + r * 0.082)) * s
        for c in range(-2, 3):
            out += ellipse(x + c * w * 0.42 + (r % 2) * 2.4 * s, yy, 3.6 * s, 4.8 * s, 0, fill=light(col, 0.28), stroke=dark(col, 0.3), sw=0.6)
    return out


def melo_amarg():
    plant = trellis(150, 290) + path(smooth([(120, 290), (130, 200), (106, 130), (160, 90), (200, 74)], False), stroke='#6a8a3a', sw=3) + ''.join(vine5(px, py, a, 0.36, '#6a9a4a', 0.6, 7) for (px, py, a) in ((108, 214, -0.6), (152, 150, 0.6), (94, 104, -0.4), (176, 64, 0.2), (196, 180, 0.8))) + bit_melon(140, 128, 0.56) + bit_melon(196, 92, 0.56) + bit_melon(98, 150, 0.5, True) + cuc_flower(122, 72, 13, '#f4d030')
    belly = path(smooth([(116, 72), (170, 72), (178, 112), (212, 152), (206, 206), (172, 236), (118, 236), (108, 160)]), fill='#f0d0b0', stroke=INK, sw=1.3) + circle(180, 176, 3, fill='#a87848', stroke='none') + line(72, 84, 232, 232, stroke=DANG, sw=9)
    return pack(
        hoja=(vine5(150, 196, 0, 1.55, '#6a9a4a', 0.6, 7), 'Hoja', 'Muy recortada', 'Hojas finas y muy recortadas, de cinco a siete lóbulos.'),
        flor=(cuc_flower(150, 164, 76, '#f4d030') + T(276, 'huele a vainilla', 10.5), 'Flor', 'Amarilla y perfumada', 'Flores amarillas pequeñas con olor a vainilla.'),
        tallo=(plant, 'Planta', 'Trepadora fina', 'Trepadora fina con zarcillos, de 2 a 4 metros.'),
        raiz=(belly + T(264, 'EMBARAZO: no', 13, 150, True, DANG) + T(284, 'niños y diabetes con pastillas: tampoco', 10, 150, True, DANG), 'Peligro', 'Quién no puede', 'No en el embarazo, ni niños, ni con insulina o pastillas para el azúcar sin hablar con el médico.'),
        fruto=(bit_melon(150, 96, 1.35) + T(290, 'VERDE y con verrugas', 11.5, 150, True), 'Fruto', 'Lleno de verrugas', 'Fruto verde lleno de verrugas, muy amargo.'),
        evitar=(ev(bit_melon(150, 104, 1.0), 'VERDE, sin semillas', 'Verde', 'verdura', bit_melon(150, 104, 1.0, True, True), 'NARANJA; semillas ROJAS', 'Maduro', 'semillas TÓXICAS', 'Qué evitar: melón amargo maduro'),
                ['Las semillas rojas y dulces atraen a los niños: no se comen.', 'Niño que las ha comido: 91 562 04 20 ya. Muy dormido, sudor frío o convulsiones: 112.']))


SPECS = {'luffa': luffa, 'carbassa-vi': carbassa_vi, 'melo-amarg': melo_amarg}
