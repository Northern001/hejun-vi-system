# -*- coding: utf-8 -*-
"""Hejun Consulting VI system - shared brand kernel.

One geometry spec drives both the vector master (SVG) and the raster export
(PIL), so the delivered SVG and PNG can never drift apart.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'dist')

# --- Brand palette -------------------------------------------------------
RED = '#A81C1C'        # Hejun Red (primary) - continuity with existing site #a91515
RED_DARK = '#7E1212'
INK = '#1A1A1A'          # primary neutral
GREY = '#5A5A5A'         # secondary text
GREY_L = '#B9B9B9'
PAPER = '#FFFFFF'
OFFWHITE = '#F5F3EF'     # warm paper for stationery
GOLD = '#B08A3E'         # auxiliary accent 1 (consulting gravitas)
TEAL = '#1F5C63'         # auxiliary accent 2 (capital / growth)
CLAY = '#C4703A'         # auxiliary accent 3 (culture / craft)

PALETTE = [
    ('Hejun Red', RED, 'Primary. Logo, key emphasis, CTA.', 'C15 M92 Y88 K7', 'R168 G28 B28'),
    ('Hejun Red Dark', RED_DARK, 'Pressed / gradient end state.', 'C22 M96 Y100 K20', 'R126 G18 B18'),
    ('Ink', INK, 'Wordmark, body headings, mono logo.', 'C72 M64 Y62 K69', 'R26 G26 B26'),
    ('Grey', GREY, 'Secondary text, captions.', 'C62 M52 Y49 K8', 'R90 G90 B90'),
    ('Warm Paper', OFFWHITE, 'Stationery stock, page ground.', 'C3 M3 Y6 K0', 'R245 G243 G239'),
    ('Gold', GOLD, 'Auxiliary 1 - awards, certificates.', 'C32 M46 Y82 K9', 'R176 G138 B62'),
    ('Teal', TEAL, 'Auxiliary 2 - capital, data.', 'C82 M41 Y45 K11', 'R31 G92 G99'),
    ('Clay', CLAY, 'Auxiliary 3 - culture, craft IP.', 'C21 M57 Y76 K4', 'R196 G112 G58'),
]

FONT_CN = 'C:/Windows/Fonts/msyh.ttc'
FONT_CN_B = 'C:/Windows/Fonts/msyhbd.ttc'
FONT_LAT = 'C:/Windows/Fonts/Deng.ttf'
FONT_LAT_B = 'C:/Windows/Fonts/Dengb.ttf'

CN_NAME = '和君咨询'
EN_NAME = 'HEJUN CONSULTING'

U = 1000.0  # logo design space is 1000 x 1000 units


# --- Shape primitives (shared by SVG + raster) ---------------------------
class Rect(object):
    def __init__(self, x, y, w, h, c):
        self.x, self.y, self.w, self.h, self.c = x, y, w, h, c

    def svg(self):
        return '<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="%s"/>' % (
            self.x, self.y, self.w, self.h, self.c)

    def draw(self, d, s):
        d.rectangle([self.x * s, self.y * s, (self.x + self.w) * s, (self.y + self.h) * s], fill=self.c)


class Poly(object):
    def __init__(self, pts, c):
        self.pts, self.c = pts, c

    def svg(self):
        p = ' '.join('%.2f,%.2f' % (a, b) for a, b in self.pts)
        return '<polygon points="%s" fill="%s"/>' % (p, self.c)

    def draw(self, d, s):
        d.polygon([(a * s, b * s) for a, b in self.pts], fill=self.c)


class Ring(object):
    """Square frame built from four bars so it stays a pure polygon mark."""

    def __init__(self, x, y, size, t, c):
        self.x, self.y, self.size, self.t, self.c = x, y, size, t, c

    def bars(self):
        x, y, s, t = self.x, self.y, self.size, self.t
        return [Rect(x, y, s, t, self.c),
                Rect(x, y + s - t, s, t, self.c),
                Rect(x, y + t, t, s - 2 * t, self.c),
                Rect(x + s - t, y + t, t, s - 2 * t, self.c)]

    def svg(self):
        return ''.join(b.svg() for b in self.bars())

    def draw(self, d, s):
        for b in self.bars():
            b.draw(d, s)


# --- Direction A: "He-He Ring" - square frame + inscribed diamond --------
# Frame outer 600x600 at (200,200), stroke 84 -> inner square 288..712.
# Diamond half-diagonal 212 touches the inner square at its four midpoints,
# which is the geometric idea: a compass rose inside a stable frame
# ("giving enterprises direction, inside a disciplined structure").
A_FRAME = (200.0, 200.0, 600.0, 84.0)
A_HALF = 212.0


def direction_a(color_frame=None, color_diamond=None):
    cf = color_frame or RED
    cd = color_diamond or RED
    c = 500.0
    h = A_HALF
    return [Ring(A_FRAME[0], A_FRAME[1], A_FRAME[2], A_FRAME[3], cf),
            Poly([(c, c - h), (c + h, c), (c, c + h), (c - h, c)], cd)]


# --- Direction B: "Three-Step Ascent" ------------------------------------
# Three bars whose top edges are cut at an exact 45 degrees, ascending left
# to right on a shared baseline; the tallest bar carries the brand red.
B_BASE = (180.0, 760.0, 640.0, 36.0)
B_BARS = [(210.0, 650.0, 150.0), (425.0, 520.0, 150.0), (640.0, 390.0, 150.0)]
B_BOTTOM = 740.0


def direction_b(colors=None, base=None):
    cols = colors or [INK, INK, RED]
    out = [Rect(B_BASE[0], B_BASE[1], B_BASE[2], B_BASE[3], base or INK)]
    for (x, ytop, w), col in zip(B_BARS, cols):
        out.append(Poly([(x, B_BOTTOM), (x, ytop), (x + w, ytop - w), (x + w, B_BOTTOM)], col))
    return out


DIRECTIONS = {'A': direction_a, 'B': direction_b}
DIR_NAMES = {'A': 'Direction A / He-He Ring', 'B': 'Direction B / Three-Step Ascent'}
DIR_CN = {'A': 'A / 和合回环', 'B': 'B / 三阶登高'}


# --- Emitters ------------------------------------------------------------
def shapes_to_svg(shapes, size=U, bg=None, pad=0.0):
    box = size + 2 * pad
    inner = []
    if bg:
        inner.append('<rect x="0" y="0" width="%.2f" height="%.2f" fill="%s"/>' % (box, box, bg))
    for s in shapes:
        inner.append(s.svg())
    body = ''.join(inner)
    if pad:
        body = '<g transform="translate(%.2f,%.2f)">%s</g>' % (pad, pad, body)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<svg xmlns="http://www.w3.org/2000/svg" width="%.2f" height="%.2f" '
            'viewBox="0 0 %.2f %.2f">%s</svg>\n') % (box, box, box, box, body)


def shapes_to_png(shapes, px, path, bg=None, pad=0.0):
    from PIL import Image, ImageDraw
    box = U + 2 * pad
    s = px / box
    im = Image.new('RGB', (px, px), bg or PAPER)
    d = ImageDraw.Draw(im)
    dx, dy = pad * s, pad * s
    for sh in shapes:
        _draw_offset(sh, d, s, dx, dy)
    im.save(path)
    return path


def _draw_offset(sh, d, s, dx, dy):
    if isinstance(sh, Rect):
        d.rectangle([sh.x * s + dx, sh.y * s + dy, (sh.x + sh.w) * s + dx, (sh.y + sh.h) * s + dy],
                    fill=sh.c)
    elif isinstance(sh, Poly):
        d.polygon([(a * s + dx, b * s + dy) for a, b in sh.pts], fill=sh.c)
    elif isinstance(sh, Ring):
        for b in sh.bars():
            _draw_offset(b, d, s, dx, dy)


def text_size(draw, txt, font):
    b = draw.textbbox((0, 0), txt, font=font)
    return b[2] - b[0], b[3] - b[1], b[0], b[1]


def letterspaced(draw, xy, txt, font, fill, tracking=0.0):
    """Draw text with explicit tracking; returns total advance width."""
    x, y = xy
    for ch in txt:
        draw.text((x, y), ch, font=font, fill=fill)
        w, _h, _ox, _oy = text_size(draw, ch, font)
        x += w + tracking
    return x - tracking - xy[0]
