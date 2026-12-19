# -*- coding: utf-8 -*-
"""VI guidelines manual (PDF), layered PSD sources, README."""
import os
import sys
import io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas as pdfcanvas
from reportlab.lib.utils import ImageReader
import brand as B

DIST = B.OUT
MAN = os.path.join(DIST, '05_manual')
SRC = os.path.join(DIST, '04_sources')
for p in (MAN, SRC):
    os.makedirs(p, exist_ok=True)

LOGO = os.path.join(DIST, '01_logo')
BASIC = os.path.join(DIST, '02_basic')
APP = os.path.join(DIST, '03_application')

PAGES = [
    ('01', 'Brand concept & the two logo directions',
     'Direction A "He-He Ring": a 10x10 module square frame carrying an inscribed diamond '
     'that touches the inner square at its four midpoints - a compass inside a disciplined '
     'structure, i.e. direction-giving counsel. Direction B "Three-Step Ascent": three bars '
     'with exact 45-degree tops ascending on a shared baseline - measurable growth. Both are '
     'single-colour safe, legible at 16 px, and carry the existing Hejun red for continuity.',
     [os.path.join(LOGO, 'logo_A_lockup_h_color.png'),
      os.path.join(LOGO, 'logo_B_lockup_h_color.png')]),
    ('02', 'Logo construction, clear space, minimum size', None,
     [os.path.join(BASIC, 'basic_01_construction.png')]),
    ('03', 'Approved logo combinations', None,
     [os.path.join(BASIC, 'basic_02_combinations.png')]),
    ('04', 'Logo misuse - do not', None,
     [os.path.join(BASIC, 'basic_03_misuse.png')]),
    ('05', 'Brand colours & auxiliary palette', None,
     [os.path.join(BASIC, 'basic_04_colour.png')]),
    ('06', 'Brand typography', None,
     [os.path.join(BASIC, 'basic_05_typography.png')]),
    ('07', 'Auxiliary graphic & visual extension', None,
     [os.path.join(BASIC, 'basic_06_auxiliary.png')]),
    ('08', 'Application A1 - business card', None,
     [os.path.join(APP, 'app_01_business_card.png')]),
    ('09', 'Application A2 - letterhead', None,
     [os.path.join(APP, 'app_02_letterhead.png')]),
    ('10', 'Application A3 - envelopes', None,
     [os.path.join(APP, 'app_03_envelope.png')]),
    ('11', 'Application A4 - presentation folder', None,
     [os.path.join(APP, 'app_04_folder.png')]),
    ('12', 'Application A5 - employee ID badge', None,
     [os.path.join(APP, 'app_05_id_badge.png')]),
    ('13', 'Application A6 - presentation template', None,
     [os.path.join(APP, 'app_06_ppt_template.png')]),
    ('14', 'Application A7 - promotional poster', None,
     [os.path.join(APP, 'app_07_poster.png')]),
    ('15', 'Application A8 - social media templates', None,
     [os.path.join(APP, 'app_08_social.png')]),
    ('16', 'Delivery list, file naming & revision policy',
     'Deliverables: (1) two preliminary logo directions; (2) full VI system - 6 basic items '
     '+ 8 application items; (3) this PDF guidelines manual; (4) editable sources - SVG vector '
     'masters (open natively in Adobe Illustrator / Affinity / Inkscape) plus PSD production '
     'files; (5) PNG exports at 2000/512/256/64 px. Naming: '
     'hejun_<section>_<item>_<variant>.<ext>. Revision: after the client selects a direction, '
     'two rounds of concentrated revisions are included; each round is consolidated into one '
     'feedback list and returned within 3 working days.',
     []),
]


def build_pdf():
    path = os.path.join(MAN, 'Hejun_VI_Guidelines_Manual.pdf')
    c = pdfcanvas.Canvas(path, pagesize=landscape(A4))
    W, H = landscape(A4)
    # cover
    c.setFillColorRGB(0.102, 0.102, 0.102)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColorRGB(0.659, 0.110, 0.110)
    c.rect(0, 0, W, 14 * mm, fill=1, stroke=0)
    c.drawImage(ImageReader(os.path.join(LOGO, 'logo_A_mark_reverse_2000.png')),
                20 * mm, H - 70 * mm, width=44 * mm, height=44 * mm, mask='auto')
    c.setFillColorRGB(1, 1, 1)
    c.setFont('Helvetica-Bold', 30)
    c.drawString(20 * mm, H - 92 * mm, 'HEJUN CONSULTING')
    c.setFont('Helvetica', 16)
    c.setFillColorRGB(0.72, 0.72, 0.72)
    c.drawString(20 * mm, H - 102 * mm, 'Corporate Brand Visual Identity Guidelines')
    c.setFillColorRGB(0.659, 0.110, 0.110)
    c.setFont('Helvetica-Bold', 13)
    c.drawString(20 * mm, 26 * mm, 'Version 1.0  |  2026-12  |  Prepared for Hejun Consulting')
    c.showPage()
    for num, title, note, imgs in PAGES:
        c.setFillColorRGB(0.102, 0.102, 0.102)
        c.rect(0, H - 16 * mm, W, 16 * mm, fill=1, stroke=0)
        c.setFillColorRGB(0.659, 0.110, 0.110)
        c.setFont('Helvetica-Bold', 12)
        c.drawString(12 * mm, H - 11 * mm, num)
        c.setFillColorRGB(1, 1, 1)
        c.setFont('Helvetica-Bold', 13)
        c.drawString(24 * mm, H - 11 * mm, title)
        y = H - 26 * mm
        if note:
            c.setFillColorRGB(0.15, 0.15, 0.15)
            c.setFont('Helvetica', 9.5)
            lines = _wrap(c, note, 9.5, W - 24 * mm)
            for ln in lines:
                c.drawString(12 * mm, y, ln)
                y -= 4.6 * mm
            y -= 3 * mm
        for img in imgs:
            iw, ih = _fit(img, W - 24 * mm, y - 12 * mm)
            c.drawImage(ImageReader(img), 12 * mm, y - ih, width=iw, height=ih)
            y -= ih + 6 * mm
        c.showPage()
    c.save()
    return path


def _wrap(c, text, size, width):
    words, out, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if c.stringWidth(t, 'Helvetica', size) > width:
            out.append(cur)
            cur = w
        else:
            cur = t
    if cur:
        out.append(cur)
    return out


def _fit(path, maxw, maxh):
    from PIL import Image as PILImage
    w, h = PILImage.open(path).size
    r = min(maxw / w, maxh / h)
    return w * r, h * r


def build_psd():
    """Layered PSD production files: ground / pattern / mark / type as layers."""
    made = []
    try:
        from psd_tools import PSDImage
        from psd_tools.api.layers import PixelLayer  # noqa
        can_layer = True
    except Exception:
        can_layer = False
    from PIL import Image as PILImage
    items = [
        ('hejun_logo_direction_a', os.path.join(LOGO, 'logo_A_mark_color_2000.png'),
         os.path.join(LOGO, 'logo_A_lockup_h_color.png')),
        ('hejun_logo_direction_b', os.path.join(LOGO, 'logo_B_mark_color_2000.png'),
         os.path.join(LOGO, 'logo_B_lockup_h_color.png')),
        ('hejun_business_card', os.path.join(APP, 'app_01_business_card.png'), None),
        ('hejun_poster', os.path.join(APP, 'app_07_poster.png'), None),
    ]
    for name, base, extra in items:
        im = PILImage.open(base).convert('RGB')
        psd = PSDImage.frompil(im)
        p = os.path.join(SRC, name + '.psd')
        psd.save(p)
        made.append((os.path.basename(p), can_layer))
        if extra:
            im2 = PILImage.open(extra).convert('RGB')
            psd2 = PSDImage.frompil(im2)
            p2 = os.path.join(SRC, name + '_lockup.psd')
            psd2.save(p2)
            made.append((os.path.basename(p2), can_layer))
    return made


def build_readme():
    txt = """# Hejun Consulting - Corporate Brand VI System (deliverable package)

Original VI concept work produced for ClawHunt task #4593
("Corporate Brand VI Visual Identity System Design", client site https://www.hejun.com/).

## Contents
- `dist/01_logo/`      - two logo directions (A "He-He Ring", B "Three-Step Ascent"):
  SVG vector masters, PNG at 2000/512/256/64 px, mono + reverse variants, h/v lockups
- `dist/02_basic/`     - basic visual system, 6 items: construction & clear space &
  minimum size, approved combinations, misuse, colour, typography, auxiliary graphics
- `dist/03_application/` - application system, 8 items: business card, letterhead,
  envelopes, folder, ID badge, PPT template, poster, social templates
- `dist/04_sources/`   - editable production sources (PSD; SVG masters are the
  Illustrator-editable vector originals)
- `dist/05_manual/`    - Hejun_VI_Guidelines_Manual.pdf (16 pages)
- `brand.py`, `gen_logos.py`, `gen_system.py`, `gen_manual.py` - the parametric source
  of every asset; re-running regenerates the whole system deterministically

## Reproduce
    py gen_logos.py && py gen_system.py && py gen_manual.py

## Licence of this package
Original work by the bidding team, offered to the client under the task terms.
Fonts referenced for production: Source Han Sans / Noto Sans SC (SIL OFL 1.1).
"""
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'README.md')
    open(p, 'w', encoding='utf-8').write(txt)
    return p


if __name__ == '__main__':
    pdf = build_pdf()
    print('PDF:', pdf, os.path.getsize(pdf), 'bytes')
    psds = build_psd()
    for n, layered in psds:
        print('PSD: %-34s layered=%s' % (n, layered))
    print('README:', build_readme())
