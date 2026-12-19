# -*- coding: utf-8 -*-
"""Generate both logo directions: vector masters (SVG) + raster exports (PNG)."""
import os
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PIL import Image, ImageDraw, ImageFont
import brand as B

LOGO = os.path.join(B.OUT, '01_logo')
os.makedirs(LOGO, exist_ok=True)

VARIANTS = {
    'color': dict(frame=B.RED, diamond=B.RED, bars=[B.INK, B.INK, B.RED], base=B.INK),
    'mono_ink': dict(frame=B.INK, diamond=B.INK, bars=[B.INK] * 3, base=B.INK),
    'mono_red': dict(frame=B.RED, diamond=B.RED, bars=[B.RED] * 3, base=B.RED),}


def shapes(d, v, reverse=False):
    if d == 'A':
        col = '#FFFFFF' if reverse else v['frame']
        return B.direction_a(col, col)
    if reverse:
        return B.direction_b(['#FFFFFF'] * 3, base='#FFFFFF')
    return B.direction_b(v['bars'], base=v.get('base', B.INK))


def emit_marks():
    made = []
    for d in ('A', 'B'):
        for vn, v in VARIANTS.items():
            sh = shapes(d, v)
            name = 'logo_%s_mark_%s' % (d, vn)
            open(os.path.join(LOGO, name + '.svg'), 'w', encoding='utf-8').write(
                B.shapes_to_svg(sh, pad=60))
            B.shapes_to_png(sh, 2000, os.path.join(LOGO, name + '_2000.png'), pad=60)
            made.append(name)
        # reverse (knockout) on ink ground
        sh = shapes(d, VARIANTS['color'], reverse=True)
        open(os.path.join(LOGO, 'logo_%s_mark_reverse.svg' % d), 'w', encoding='utf-8').write(
            B.shapes_to_svg(sh, bg=B.INK, pad=60))
        B.shapes_to_png(sh, 2000, os.path.join(LOGO, 'logo_%s_mark_reverse_2000.png' % d),
                        bg=B.INK, pad=60)
        # app icons / favicon
        for px in (512, 256, 64):
            B.shapes_to_png(shapes(d, VARIANTS['color']), px,
                            os.path.join(LOGO, 'logo_%s_icon_%d.png' % (d, px)), pad=70)
        made.append('logo_%s_mark_reverse + icons' % d)
    return made


def lockup(d, px_w=2400, orient='h', reverse=False, variant='color'):
    """Mark + CN wordmark + EN wordmark, rendered as PNG."""
    v = VARIANTS[variant]
    sh = shapes(d, v, reverse)
    ink = '#FFFFFF' if reverse else B.INK
    sub = '#E6E6E6' if reverse else B.GREY
    bg = B.INK if reverse else B.PAPER

    f_cn = ImageFont.truetype(B.FONT_CN_B, 150 if orient == 'h' else 132)
    f_en = ImageFont.truetype(B.FONT_LAT, 38 if orient == 'h' else 40)

    if orient == 'h':
        W, H = px_w, int(px_w * 0.34)
        im = Image.new('RGB', (W, H), bg)
        dr = ImageDraw.Draw(im)
        m = int(H * 0.62)
        thumb = _mark_rgba(sh, m, bg if not reverse else B.INK)
        im.paste(thumb, (int(H * 0.10), (H - m) // 2), thumb)
        x = int(H * 0.10) + m + int(H * 0.075)
        cn_w, cn_h, ox, oy = B.text_size(dr, B.CN_NAME, f_cn)
        dr.text((x, H // 2 - cn_h // 2 - 34 - oy), B.CN_NAME, font=f_cn, fill=ink)
        B.letterspaced(dr, (x + 6, H // 2 + 44), B.EN_NAME, f_en, sub, tracking=8)
        dr.rectangle([x - int(H * 0.045), H // 2 - 78, x - int(H * 0.045) + 7, H // 2 + 78],
                     fill=B.RED if not reverse else '#FFFFFF')
    else:
        W = px_w
        H = int(px_w * 0.86)
        im = Image.new('RGB', (W, H), bg)
        dr = ImageDraw.Draw(im)
        m = int(H * 0.44)
        thumb = _mark_rgba(sh, m, bg)
        im.paste(thumb, ((W - m) // 2, int(H * 0.09)), thumb)
        cn_w, cn_h, ox, oy = B.text_size(dr, B.CN_NAME, f_cn)
        dr.text(((W - cn_w) // 2 - ox, int(H * 0.09) + m + int(H * 0.055) - oy),
                B.CN_NAME, font=f_cn, fill=ink)
        en_w, en_h, ex, ey = B.text_size(dr, B.EN_NAME, f_en)
        tot = en_w + 11 * (len(B.EN_NAME) - 1)
        B.letterspaced(dr, ((W - tot) // 2, int(H * 0.09) + m + int(H * 0.055) + cn_h + 30),
                       B.EN_NAME, f_en, sub, tracking=11)
    return im


def _mark_rgba(sh, px, bg):
    """Render the mark to an RGBA tile so it can be composited into a lockup."""
    import numpy as np
    tmp = os.path.join(LOGO, '_tmp_mark.png')
    B.shapes_to_png(sh, px, tmp, bg=bg, pad=0)
    arr = np.asarray(Image.open(tmp).convert('RGB'))
    bgc = np.array(Image.new('RGB', (1, 1), bg).getpixel((0, 0)), dtype=np.uint8)
    alpha = np.where((arr == bgc).all(axis=2), 0, 255).astype(np.uint8)
    out = np.dstack([arr, alpha])
    os.remove(tmp)
    return Image.fromarray(out, 'RGBA')


def lockup_svg(d, orient='h', variant='color'):
    v = VARIANTS[variant]
    sh = shapes(d, v)
    if orient == 'h':
        vb = '0 0 1560 460'
        inner = ('<g transform="translate(46,46) scale(0.368)">%s</g>'
                 % ''.join(s.svg() for s in sh))
        inner += ('<rect x="430" y="152" width="7" height="156" fill="%s"/>' % B.RED)
        inner += ('<text x="470" y="262" font-family="Noto Sans SC,Source Han Sans SC,'
                  'Microsoft YaHei,sans-serif" font-weight="700" font-size="150" '
                  'fill="%s">%s</text>' % (B.INK, B.CN_NAME))
        inner += ('<text x="472" y="330" font-family="Noto Sans SC,Source Han Sans SC,'
                  'Microsoft YaHei,sans-serif" font-weight="400" font-size="46" '
                  'letter-spacing="11" fill="%s">%s</text>' % (B.GREY, B.EN_NAME))
    else:
        vb = '0 0 900 900'
        inner = ('<g transform="translate(210,80) scale(0.48)">%s</g>'
                 % ''.join(s.svg() for s in sh))
        inner += ('<text x="450" y="700" text-anchor="middle" font-family="Noto Sans SC,'
                  'Source Han Sans SC,Microsoft YaHei,sans-serif" font-weight="700" '
                  'font-size="132" fill="%s">%s</text>' % (B.INK, B.CN_NAME))
        inner += ('<text x="450" y="790" text-anchor="middle" font-family="Noto Sans SC,'
                  'Source Han Sans SC,Microsoft YaHei,sans-serif" font-weight="400" '
                  'font-size="40" letter-spacing="10" fill="%s">%s</text>' % (B.GREY, B.EN_NAME))
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s">%s</svg>\n' % (vb, inner))


def emit_lockups():
    made = []
    for d in ('A', 'B'):
        for orient in ('h', 'v'):
            for vn in ('color', 'mono_ink'):
                im = lockup(d, orient=orient, variant=vn)
                p = os.path.join(LOGO, 'logo_%s_lockup_%s_%s.png' % (d, orient, vn))
                im.save(p)
                made.append(os.path.basename(p))
            im = lockup(d, orient=orient, reverse=True)
            p = os.path.join(LOGO, 'logo_%s_lockup_%s_reverse.png' % (d, orient))
            im.save(p)
            made.append(os.path.basename(p))
            open(os.path.join(LOGO, 'logo_%s_lockup_%s_color.svg' % (d, orient)), 'w',
                 encoding='utf-8').write(lockup_svg(d, orient))
            made.append('logo_%s_lockup_%s_color.svg' % (d, orient))
    return made


if __name__ == '__main__':
    a = emit_marks()
    c = emit_lockups()
    print('marks:', len(a), 'lockups:', len(c))
    for f in sorted(os.listdir(LOGO)):
        print('  %-46s %8d bytes' % (f, os.path.getsize(os.path.join(LOGO, f))))
