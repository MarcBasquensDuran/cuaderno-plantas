"""Ayudas para las láminas de la tanda 6 (packs 82–91)."""
from gen import *
import math, random
OK = '#4f7a3a'
DANG = '#b3261e'
WARN = '#a07a20'


def T(y, s, size=10.5, x=150, bold=False, fill=LABEL):
    return text(x, y, s, size, 'middle', fill=fill, weight='bold' if bold else 'normal')


def ev(left, lt, ln, lsub, right, rt, rn, rsub, title, danger=True, neutral=False, left_warn=False):
    def sz(t):
        return 11.5 if len(t) <= 28 else (10.5 if len(t) <= 31 else 9.6)
    a = left + text(150, 45, lt, sz(lt), 'middle', fill=DANG if left_warn else OK, weight='bold')
    b = right + text(150, 45, rt, sz(rt), 'middle', fill=DANG if danger else WARN, weight='bold')
    return evitar_plate(a, b, ln, rn, title, danger=danger, left_sub=lsub, right_sub=rsub, neutral=neutral, left_warn=left_warn)


def pack(**k):
    """hoja=(cuerpo, título, subtítulo, texto)…; evitar=(lámina, [textos])"""
    out = {}
    for p in ('hoja', 'flor', 'tallo', 'raiz', 'fruto'):
        body, t, sub, tx = k[p]
        out[p] = (frame(body, t, sub), tx)
    out['evitar'] = k['evitar']
    return out


def stem(kind, col, nodes, lab, hollow=False, title='Tallo', sub='', txt='', **kw):
    return (stem_panel(kind, color=col, nodes=nodes, hollow=hollow, label_sec=kw.pop('sec', 'Corte: hueco' if hollow else 'Corte: macizo'),
                       labels=((112, 200, 172, 250, lab),), **kw), title, sub, txt)


def curve(pts, col, sw):
    return path(smooth(pts, False), stroke=col, sw=sw)


def cross_flower(x, y, r=8, color='#f2d21a'):
    return radial_flower(x, y, r, 4, color, 'ancho', center='#c8b030', cr=r * 0.2, a0=math.pi / 4, sw=0.5)


def fern_frond(x, y, a=0, s=1, L=200, n=11, W=34, color='#5f8f45', sori=False, twice=False):
    """Fronde pinnatífida (polipodio) o dos veces dividida (helecho macho)."""
    out = path(poly([at((0, 40), x, y, a, s), at((0, -L), x, y, a, s)], False), stroke='#7a6a3a', sw=2 * s)
    for k in range(n):
        t = k / (n - 1)
        w = W * (1 - 0.85 * t ** 1.6) * (0.75 + 0.25 * min(1, t * 5))
        py = -L * (0.06 + 0.88 * t)
        for sd in (-1, 1):
            p = at((0, py - (4 if sd > 0 else 0)), x, y, a, s)
            if twice:
                q = at((sd * w, py - w * 0.35), x, y, a, s)
                out += line(p[0], p[1], q[0], q[1], stroke=color, sw=1 * s)
                m = max(3, int(w / 5))
                for j in range(m):
                    tt = (j + 0.6) / m
                    c = at((sd * w * tt, py - w * 0.35 * tt), x, y, a, s)
                    for u in (-1, 1):
                        out += ellipse(c[0] + 0.5, c[1] + u * 4 * s, 2.2 * s, (5.2 - 3 * tt) * s, 0, fill=color, stroke=INK, sw=0.3)
            else:
                out += leaf(p[0], p[1], a + sd * 1.32, s, w, 7.6 * (1 - 0.5 * t) + 1, 'oblonga', 'entero', color=color, vein='media', pairs=0, petiole=0, sw=0.7)
                if sori:
                    for j in range(max(2, int(w / 7))):
                        tt = (j + 0.8) / max(2, int(w / 7))
                        if tt > 0.92:
                            continue
                        for u in (-1, 1):
                            c = tf([(u * 3.4, -w * tt)], p[0], p[1], a + sd * 1.32, s)[0]
                            out += circle(c[0], c[1], 1.7 * s, fill='#e8a020', stroke='#8a5a10', sw=0.4)
    out += leaf(*at((0, -L * 0.95), x, y, a, s), a, s, W * 0.5, 5, 'lanceolada', color=color, vein='media', pairs=0, petiole=0, sw=0.7)
    return out


def rock_wall(y=230):
    out = ''
    rnd = random.Random(5)
    for r in range(4):
        x = -10 - 20 * (r % 2)
        while x < 300:
            w = rnd.uniform(38, 62)
            if 12 < x + w and x < 288:
                out += path(smooth([(max(12, x + 2), y + r * 16 + 2), (min(288, x + w - 2), y + r * 16 + 1), (min(288, x + w - 2), y + r * 16 + 14), (max(12, x + 2), y + r * 16 + 14)], k=0.2), fill='#c8c0b0', stroke='#8a8274', sw=0.7)
            x += w
    return out
