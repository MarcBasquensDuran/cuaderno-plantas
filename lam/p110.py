from h6 import *
from p103 import vid_vine
from p109 import plank


def cane(x, y, L=180, w=16, col='#c8c070', nodes=4, groove=False):
    out = path(poly([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y - L), (x - w / 2, y - L)]), fill=col, stroke=INK, sw=1)
    out += line(x - w * 0.25, y, x - w * 0.25, y - L, stroke=light(col, 0.5), sw=w * 0.12)
    if groove:
        out += line(x + w * 0.2, y, x + w * 0.2, y - L, stroke=dark(col, 0.25), sw=w * 0.12)
    for k in range(nodes + 1):
        yy = y - L * k / nodes
        out += path(poly([(x - w * 0.6, yy - 3), (x + w * 0.6, yy - 3), (x + w * 0.6, yy + 3), (x - w * 0.6, yy + 3)]), fill=dark(col, 0.12), stroke=INK, sw=0.7)
    return out


def ribbon(x, y, a=0, s=1, L=130, w=11, col='#7aa060', neck=False):
    pts = [(-w * 0.9, 0), (-w, -L * 0.25), (-w * 0.7, -L * 0.7), (0, -L), (w * 0.7, -L * 0.7), (w, -L * 0.25), (w * 0.9, 0)] if not neck else [(-1.5, 0), (-2, -8), (-w, -L * 0.3), (-w * 0.6, -L * 0.75), (0, -L), (w * 0.6, -L * 0.75), (w, -L * 0.3), (2, -8), (1.5, 0)]
    return path(smooth(tf(pts, x, y, a, s)), fill=col, stroke=INK, sw=0.9) + line(*at((0, -4), x, y, a, s), *at((0, -L * 0.95), x, y, a, s), stroke=light(col, 0.4), sw=1 * s)


def plume_arundo(x, y, s=1):
    out = ''
    rnd = random.Random(8)
    for k in range(46):
        t = k / 45
        w = 26 * math.sin(math.pi * (0.1 + 0.88 * t))
        for sd in (-1, 1):
            yy = y - t * 110 * s
            out += curve([(x, yy + 8 * s), (x + sd * w * 0.5 * s, yy - 4 * s), (x + sd * w * s, yy - 14 * s - rnd.uniform(0, 8) * s)], ('#c8a890', '#e8dcc8')[k % 2], 1.8 * s)
    return out


def canya_plant(x, y, s=1):
    out = ''
    for (dx, h) in ((-34, 150), (4, 180), (38, 145)):
        out += line(x + dx * 0.5 * s, y, x + dx * s, y - h * s, stroke='#b8b868', sw=5 * s)
        for k in range(5):
            t = 0.2 + k * 0.16
            sd = (-1) ** k
            out += ribbon(x + dx * (0.5 + 0.5 * t) * s, y - h * t * s, sd * 0.9, 0.5 * s)
        out += plume_arundo(x + dx * s, y - (h - 10) * s, 0.48 * s)
    return out


def reed(x, y, s=1):
    out = ''
    for (dx, h) in ((-26, 120), (0, 140), (26, 116)):
        out += line(x + dx * 0.6 * s, y, x + dx * s, y - h * s, stroke='#a8b868', sw=2.4 * s)
        for k in range(4):
            out += ribbon(x + dx * 0.8 * s, y - h * (0.25 + k * 0.17) * s, (-1) ** k * 0.9, 0.36 * s, 130, 7, '#8ab070')
        for k in range(9):
            for sd in (-1, 1):
                out += curve([(x + dx * s, y - (h + k * 3.4) * s), (x + (dx + sd * 7) * s, y - (h + 8 + k * 3.4) * s), (x + (dx + sd * 12) * s, y - (h + 2 + k * 3.4) * s)], '#5a3a4a', 1.4 * s)
    return out


def canya():
    return pack(
        hoja=(ribbon(150, 262, 0, 1.45, 130, 13) + line(150, 290, 150, 262, stroke='#b8b868', sw=16) + ellipse(134, 264, 6, 10, 0.5, fill='#c8d090', stroke=INK, sw=0.9) + ellipse(166, 264, 6, 10, -0.5, fill='#c8d090', stroke=INK, sw=0.9) + callout(168, 264, 226, 232, 'dos orejitas', 'start'), 'Hoja', 'Cinta con orejitas', 'Hojas anchas como cintas, que abrazan la caña con dos orejitas claras.'),
        flor=(line(150, 292, 150, 210, stroke='#b8b868', sw=5) + plume_arundo(150, 220, 1.35), 'Flor', 'Plumero de otoño', 'Plumeros grandes, rojizos primero y luego blancos, de septiembre a noviembre. Casi nunca da semilla: se extiende por la raíz.'),
        tallo=(cane(100, 280, 200, 24, '#d0c870', 3) + circle(222, 150, 38, fill='#d0c870', stroke=INK, sw=1.2) + circle(222, 150, 29, fill='#fdfcf4', stroke=INK, sw=1) + T(206, 'HUECA, con nudos', 10.5, 222), 'Caña', 'Hueca', 'Cañas huecas de 2 a 6 metros, con nudos. Las de más de un año sirven de tutores y cestería.'),
        raiz=(root_panel('rizoma', '#c8b078', base=cane(150, 110, 60, 12, '#c0c070', 2), labels=((150, 142, 206, 256, 'cada trozo BROTA'),)), 'Raíz', 'Tapón de rizomas', 'Rizomas gruesos y enredados. Cada trozo o nudo que llega al agua brota: así invade.'),
        fruto=(path(smooth([(64, 180), (78, 262), (222, 262), (236, 180)], k=0.2), fill='#d8c078', stroke=INK, sw=1.4) + ''.join(line(70 + k * 18, 184, 82 + k * 15.5, 258, stroke='#a88a40', sw=3) for k in range(10)) + ''.join(curve([(66 + r * 3, 192 + r * 16), (150, 197 + r * 16), (234 - r * 3, 192 + r * 16)], '#8a6a30', 2.4) for r in range(4)) + ''.join(cane(100 + k * 34, 150, 74, 7, '#d0c870', 3) for k in range(4)) + T(286, 'corta en INVIERNO y seca de pie', 10.5), 'Para qué sirve', 'Cestos y tutores', 'Tutores, cestos, cañizos y lengüetas de gralla. Corta en invierno y seca de pie.'),
        evitar=(ev(reed(150, 285, 1.0), 'FINO; plumero OSCURO', 'Carrizo', 'autóctono: respétalo', canya_plant(150, 288, 0.95), 'GRUESA; plumero claro', 'Caña común', 'Arundo: INVASORA', 'Qué evitar: plantar cañas'),
                ['No la plantes ni tires trozos al agua. Aprovecha las que se cortan al limpiar riberas.', 'En el fuego los tramos cerrados EXPLOTAN: rájalos antes. Cañas mohosas: mascarilla FFP2.']))


def bam_plant(x, y, s=1):
    out = ''
    for (dx, h) in ((-40, 170), (-10, 195), (22, 185), (48, 160)):
        out += cane(x + dx * s, y, h * s, 8 * s, '#8ab050', 5)
        for k in (2, 3, 4):
            yy = y - h * k / 5 * s
            for sd in (-1, 1):
                out += line(x + dx * s, yy, x + (dx + sd * 16) * s, yy - 14 * s, stroke='#7a9a40', sw=1.2 * s)
                for a in (0.7, 1.3):
                    out += ribbon(x + (dx + sd * 16) * s, yy - 14 * s, sd * a, 0.24 * s, 130, 11, '#5fa040', True)
    return out


def shoot_b(x, y, s=1):
    out = path(smooth([(x - 26 * s, y), (x + 26 * s, y), (x + 22 * s, y - 40 * s), (x + 8 * s, y - 86 * s), (x, y - 104 * s), (x - 8 * s, y - 86 * s), (x - 22 * s, y - 40 * s)]), fill='#c8a868', stroke=INK, sw=1.1)
    for k in range(5):
        yy = y - k * 18 * s
        out += curve([(x - (25 - k * 3) * s, yy), (x + ((-1) ** k) * 6 * s, yy - 26 * s), (x + (25 - k * 3) * s, yy)], '#7a5a2a', 1.4)
    return out


def bambu():
    pot = path('M86 190 L94 250 Q96 260 106 260 L194 260 Q204 260 206 250 L214 190Z', fill='#c8ccd0', stroke=INK, sw=1.3) + ellipse(150, 190, 64, 13, 0, fill='#dfe8d8', stroke=INK, sw=1) + ''.join(curve([(122 + k * 28, 168), (116 + k * 28, 152), (124 + k * 28, 138), (118 + k * 28, 122)], '#b8b8b0', 1.8) for k in range(3))
    return pack(
        hoja=(ribbon(150, 250, 0, 1.45, 130, 15, '#5fa040', True) + line(150, 290, 150, 250, stroke='#8ab050', sw=9) + callout(152, 244, 218, 232, 'CUELLECITO', 'start'), 'Hoja', 'Con cuellecito', 'Hoja en forma de lanza con un cuellecito estrecho antes de la vaina. La de la caña no lo tiene.'),
        flor=(shoot_b(100, 262, 1.3) + T(284, 'brote', 10.5, 100) + T(150, 'florece cada', 10.5, 222) + T(166, '60–120 AÑOS', 11, 222, True) + T(182, 'y muere', 10.5, 222), 'Brote', 'En primavera', 'Los brotes salen en primavera como conos con escamas. Casi nunca florece: cada 60 a 120 años.'),
        tallo=(cane(110, 280, 200, 26, '#8ab050', 3, True) + ''.join(line(110, 280 - 200 * k / 3, 110 + sd * 44, 252 - 200 * k / 3, stroke='#7a9a40', sw=3) for k in (1, 2) for sd in (0.7, 1)) + T(150, 'DOS ramitas', 10.5, 226, True) + T(166, 'por nudo y un surco', 10, 226), 'Caña', 'Dos ramitas por nudo', 'Cañas leñosas huecas con un surco a un lado y dos ramitas en cada nudo.'),
        raiz=(root_panel('rizoma', '#c8a868', base=cane(150, 110, 60, 10, '#8ab050', 3)) + line(232, 104, 232, 214, stroke='#2a2a2a', sw=6) + T(250, 'BARRERA de 70 cm', 11, 200, True, DANG), 'Raíz', 'Corre muchos metros', 'Rizomas que corren muchos metros. Entierra una barrera de 70 centímetros o usa maceta.'),
        fruto=(pot + T(84, 'brotes: pela, corta fino', 10.5) + T(102, 'y HIERVE 20–30 minutos', 11, 150, True) + T(284, 'tira el agua: lleva cianuro', 11, 150, True, DANG), 'Cómo se come', 'Siempre hervido', 'Pelados, cortados finos y hervidos 20 a 30 minutos. El agua se tira.'),
        evitar=(ev(bam_plant(150, 288, 0.95), 'RAMITAS en cada nudo', 'Bambú', 'Phyllostachys', canya_plant(150, 288, 0.95), 'sin ramitas; plumero', 'Caña común', 'Arundo: invasora', 'Bambú y caña', False),
                ['El brote CRUDO suelta CIANURO. Mareo, ahogo o vómitos tras comerlo crudo: 112.', 'El «bambú de la suerte» en agua es una Dracaena: no se come y es tóxico para gatos y perros.']))


def wil_leaf(x, y, a=0, s=1, under=False):
    return leaf(x, y, a, s, 120, 7, 'lineal', color='#dfe4dc' if under else '#6f9a4a', vein='media', pairs=0, petiole=5, sw=0.8)


def wil_shrub(x, y, s=1, dog=False):
    out = ellipse(x, y - 6 * s, 24 * s, 13 * s, 0, fill='#8a7050', stroke=INK, sw=1)
    for k in range(11):
        a = -0.62 + k * 0.124
        e = at((0, -190 + abs(k - 5) * 6), x + (k - 5) * 3 * s, y - 10 * s, a, s)
        out += curve([(x + (k - 5) * 3 * s, y - 10 * s), at((0, -90), x + (k - 5) * 3 * s, y - 10 * s, a * 0.7, s), e], '#b8a050', 2.6 * s)
        for j in range(5):
            p = at((0, -70 - j * 24), x + (k - 5) * 3 * s, y - 10 * s, a * (0.75 + j * 0.05), s)
            out += wil_leaf(p[0], p[1], a + (-1) ** j * 0.6, 0.3 * s, (j + k) % 3 == 0)
    return out


def olean(x, y, s=1):
    out = ''
    for (dx, h) in ((-40, 160), (0, 190), (40, 160)):
        out += line(x, y, x + dx * s, y - h * s, stroke='#8a8a5a', sw=3 * s)
        for k in range(5):
            t = 0.3 + k * 0.15
            for a in (-1.0, 0.1, 1.0):
                out += leaf(x + dx * t * s, y - h * t * s, a, 0.5 * s, 92, 10, 'lanceolada', color='#4f7a5a', vein='media', pairs=0, petiole=3, sw=0.7)
        for j in range(3):
            out += radial_flower(x + (dx + (j - 1) * 13) * s, y - (h + 6 + (j % 2) * 9) * s, 11 * s, 5, '#e87aa8', 'ancho', center='#f8d0e0', cr=2.4 * s, sw=0.6)
    return out


def vimetera():
    basket = path(smooth([(62, 170), (78, 262), (222, 262), (238, 170)], k=0.2), fill='#c89858', stroke=INK, sw=1.4)
    for r in range(8):
        for k in range(13):
            basket += curve([(66 + r * 2 + k * (13 - r * 0.3), 180 + r * 10), (72 + r * 2 + k * (13 - r * 0.3), 175 + r * 10 + (k + r) % 2 * 6), (79 + r * 2 + k * (13 - r * 0.3), 180 + r * 10)], '#7a5228', 2.2)
    basket += curve([(74, 172), (92, 94), (150, 70), (208, 94), (226, 172)], '#a87a40', 9) + T(286, 'remojo: 1 día por cada 30 cm', 10.5)
    return pack(
        hoja=(wil_leaf(105, 278, -0.06, 1.6) + wil_leaf(200, 278, 0.06, 1.6, True) + T(66, 'estrechísima; envés PLATEADO', 10.5), 'Hoja', 'Estrecha y plateada', 'Hojas larguísimas y estrechas, con el envés sedoso y plateado.'),
        flor=(line(150, 290, 150, 70, stroke='#b8a050', sw=4) + ''.join(ellipse(150 + (-1) ** k * 18, 258 - k * 30, 9, 17, (-1) ** k * 0.4, fill='#e8d878', stroke=INK, sw=0.9) for k in range(7)), 'Flor', 'Gatitos', 'Gatitos amarillos en marzo, antes que las hojas. De las primeras flores para las abejas.'),
        tallo=(wil_shrub(150, 288, 1.0), 'Planta', 'Cabeza con varas', 'Cortada cada invierno a ras, saca varas largas, rectas y flexibles.'),
        raiz=(line(20, 170, 280, 170, stroke='#b8a070', sw=2) + ''.join(line(60 + k * 60, 236, 60 + k * 60, 130, stroke='#a88a48', sw=11) + circle(66 + k * 60, 146, 3, fill='#6a9a3a', stroke=INK, sw=0.6) + ''.join(line(60 + k * 60, 200 + j * 12, 60 + k * 60 + (j - 1) * 18, 214 + j * 12, stroke='#c8b088', sw=1) for j in range(3)) for k in range(4)) + T(100, 'estaca de 30 cm en ENERO', 11, 150, True) + T(274, 'clava 20 cm; yemas arriba', 10.5), 'Plantar', 'Una estaca basta', 'Clava estacas de 30 centímetros en enero, con las yemas hacia arriba. Agarran casi todas.'),
        fruto=(basket, 'Para qué sirve', 'Mimbre', 'Varas de un año para cestos, atados de viña y vallas trenzadas.'),
        evitar=(ev(wil_shrub(150, 290, 0.95), 'hoja BLANDA; de una en una', 'Mimbrera', 'Salix viminalis', olean(150, 290, 0.95), 'hoja DURA, de TRES en tres', 'Adelfa', 'Nerium: MORTAL', 'Qué evitar: adelfa, MORTAL'),
                ['Crecen en las mismas ramblas. Nunca hagas cestos, pinchos ni cucharas con adelfa.', 'La corteza de mimbre lleva algo parecido a la aspirina: si eres alérgico, no la mastiques.']))


SPECS = {'canya': canya, 'bambu': bambu, 'vimetera': vimetera}
