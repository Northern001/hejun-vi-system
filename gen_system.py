# -*- coding: utf-8 -*-
"""Basic visual system (6 items) + application system (8 items) for Hejun VI."""
import os
import sys
import io
import math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PIL import Image, ImageDraw, ImageFont
import brand as B
import gen_logos as G

DIST = B.OUT
BASIC = os.path.join(DIST, '02_basic')
APP = os.path.join(DIST, '03_application')
for p in (BASIC, APP):
    os.makedirs(p, exist_ok=True)

F_CN = lambda s: ImageFont.truetype(B.FONT_CN, s)
F_CNB = lambda s: ImageFont.truetype(B.FONT_CN_B, s)
F_EN = lambda s: ImageFont.truetype(B.FONT_LAT, s)
F_ENB = lambda s: ImageFont.truetype(B.FONT_LAT_B, s)


def new(w, h, bg=B.PAPER):
    im = Image.new('RGB', (w, h), bg)
    return im, ImageDraw.Draw(im)


def sheet_title(dr, w, num, cn, en):
    dr.rectangle([0, 0, w, 150], fill=B.INK)
    dr.text((60, 44), num, font=F_ENB(46), fill=B.RED)
    dr.text((60 + 120, 46), cn, font=F_CNB(44), fill=B.PAPER)
    dr.text((60 + 120, 100), en, font=F_EN(24), fill=B.GREY_L)


def mark_tile(d, px, variant='color', pad=60, bg=None):
    sh = G.shapes(d, G.VARIANTS[variant])
    return B.shapes_to_png(sh, px, os.path.join(BASIC, '_t.png'), bg=bg, pad=pad)


def tile(d, px, variant='color', pad=60, bg=None):
    p = mark_tile(d, px, variant, pad, bg)
    return Image.open(p)


# --- 01 construction / clear space / min size ----------------------------
def basic_01():
    W, H = 2400, 1600
    im, dr = new(W, H)
    sheet_title(dr, W, '01', '标志制图与使用规范', 'Logo Construction, Clear Space & Minimum Size')
    # construction grid for direction A
    ox, oy, S = 180, 320, 900
    u = S / 1000.0
    dr.rectangle([ox, oy, ox + S, oy + S], outline=B.GREY_L, width=2)
    for i in range(1, 10):
        dr.line([ox + S * i / 10, oy, ox + S * i / 10, oy + S], fill=(235, 235, 235), width=1)
        dr.line([ox, oy + S * i / 10, ox + S, oy + S * i / 10], fill=(235, 235, 235), width=1)
    t = tile('A', int(S), pad=0)
    im.paste(t, (ox, oy))
    # construction circles / diagonals
    dr.line([ox, oy, ox + S, oy + S], fill=B.RED, width=2)
    dr.line([ox + S, oy, ox, oy + S], fill=B.RED, width=2)
    dr.ellipse([ox + 200 * u, oy + 200 * u, ox + 800 * u, oy + 800 * u], outline=B.RED, width=2)
    dr.text((ox, oy + S + 30), '10 x 10 module grid; frame stroke = 0.84 module; '
                              'diamond half-diagonal = 2.12 modules', font=F_EN(26), fill=B.GREY)
    # clear space
    cx, cy, cs = 1350, 320, 560
    m = tile('A', cs, pad=0)
    pad = int(cs * 0.84 / 6.0)  # clear space = frame stroke width
    dr.rectangle([cx - pad, cy - pad, cx + cs + pad, cy + cs + pad], outline=B.RED, width=3)
    im.paste(m, (cx, cy))
    dr.text((cx - pad, cy + cs + pad + 24), 'Clear space = 1 x frame stroke (0.84 module) '
                                           'on all sides', font=F_EN(26), fill=B.GREY)
    # min size
    my = 1120
    dr.text((180, my - 60), 'Minimum reproduction size', font=F_CNB(30), fill=B.INK)
    for px, lbl in ((160, 'Print 12 mm'), (96, 'Screen 32 px'), (48, 'Favicon 16 px')):
        m = tile('A', px, pad=int(px * 0.06))
        im.paste(m, (180 + (0 if px == 160 else (260 if px == 96 else 400)), my))
        dr.text((180 + (0 if px == 160 else (260 if px == 96 else 400)), my + px + 16),
                lbl, font=F_EN(24), fill=B.GREY)
    dr.text((700, my + 20), 'Below 16 px use the single-colour mark without the diamond '
                           'counter; below 12 mm print use Direction A mono ink.',
            font=F_EN(26), fill=B.GREY)
    im.save(os.path.join(BASIC, 'basic_01_construction.png'))


# --- 02 combinations ------------------------------------------------------
def basic_02():
    W, H = 2400, 1600
    im, dr = new(W, H)
    sheet_title(dr, W, '02', '标志标准组合', 'Approved Logo Combinations')
    cells = [('Horizontal, colour', G.lockup('A', 1000, 'h', False, 'color'), 120, 300),
             ('Vertical, colour', G.lockup('A', 700, 'v', False, 'color'), 1300, 260),
             ('Horizontal, mono ink', G.lockup('A', 1000, 'h', False, 'mono_ink'), 120, 760),
             ('Horizontal, reverse', G.lockup('A', 1000, 'h', True, 'color'), 120, 1140),
             ('Mark only', tile('A', 380, pad=40), 1350, 1080),
             ('Mark reverse', tile('A', 380, pad=40, bg=B.INK), 1800, 1080)]
    for lbl, img, x, y in cells:
        if lbl.endswith('reverse'):
            dr.rectangle([x - 30, y - 30, x + img.width + 30, y + img.height + 30], fill=B.INK)
        im.paste(img, (x, y), img if img.mode == 'RGBA' else None)
        dr.text((x, y + img.height + 44), lbl, font=F_EN(26), fill=B.GREY)
    im.save(os.path.join(BASIC, 'basic_02_combinations.png'))


# --- 03 misuse ------------------------------------------------------------
def basic_03():
    W, H = 2400, 1600
    im, dr = new(W, H)
    sheet_title(dr, W, '03', '标志禁用示例', 'Logo Misuse - Do Not')
    src = tile('A', 300, pad=30)
    cases = []
    cases.append(('Do not stretch', src.resize((420, 300))))
    cases.append(('Do not rotate', src.rotate(18, expand=True, fillcolor=B.PAPER)))
    cases.append(('Do not recolour', Image.eval(src, lambda v: min(255, v + 60))))
    cases.append(('Do not outline', _outline(src)))
    cases.append(('Do not add shadow', _shadow(src)))
    cases.append(('Do not place on busy ground', _busy(src)))
    for i, (lbl, img) in enumerate(cases):
        x = 120 + (i % 3) * 760
        y = 300 + (i // 3) * 620
        dr.rectangle([x, y, x + 640, y + 480], outline=B.GREY_L, width=2)
        im.paste(img, (x + (640 - img.width) // 2, y + (440 - img.height) // 2),
                 img if img.mode == 'RGBA' else None)
        dr.line([x + 20, y + 20, x + 80, y + 80], fill=B.RED, width=6)
        dr.line([x + 80, y + 20, x + 20, y + 80], fill=B.RED, width=6)
        dr.text((x + 8, y + 492), lbl, font=F_EN(26), fill=B.RED)
    im.save(os.path.join(BASIC, 'basic_03_misuse.png'))


def _outline(src):
    base = src.copy()
    d = ImageDraw.Draw(base)
    d.rectangle([6, 6, src.width - 7, src.height - 7], outline=B.GOLD, width=8)
    return base


def _shadow(src):
    bg = Image.new('RGBA', (src.width + 40, src.height + 40), (255, 255, 255, 255))
    sh = Image.new('RGBA', bg.size, (0, 0, 0, 0))
    sh.paste((90, 90, 90, 200), (30, 30, 30 + src.width, 30 + src.height))
    bg.alpha_composite(sh)
    bg.alpha_composite(src.convert('RGBA'), (10, 10))
    return bg.convert('RGB')


def _busy(src):
    bg = Image.new('RGB', (src.width + 60, src.height + 60), B.OFFWHITE)
    d = ImageDraw.Draw(bg)
    for i in range(0, bg.width + bg.height, 40):
        d.line([i, 0, i - bg.height, bg.height], fill=B.CLAY, width=14)
    bg.paste(src, (30, 30), src if src.mode == 'RGBA' else None)
    return bg


# --- 04 colour ------------------------------------------------------------
def basic_04():
    W, H = 2400, 1600
    im, dr = new(W, H)
    sheet_title(dr, W, '04', '品牌标准色与辅助色', 'Brand Colours & Auxiliary Palette')
    x, y = 120, 300
    for i, (name, hexv, use, cmyk, rgb) in enumerate(B.PALETTE):
        col = i % 4
        row = i // 4
        bx = x + col * 560
        by = y + row * 620
        dr.rectangle([bx, by, bx + 500, by + 300], fill=hexv)
        dr.text((bx, by + 320), name, font=F_CNB(34), fill=B.INK)
        dr.text((bx, by + 372), hexv + '   ' + rgb, font=F_EN(26), fill=B.GREY)
        dr.text((bx, by + 410), 'CMYK ' + cmyk, font=F_EN(24), fill=B.GREY)
        dr.text((bx, by + 448), use, font=F_EN(24), fill=B.GREY)
    dr.text((120, 1500), 'Primary ratio 70 / 20 / 10: Hejun Red for identity moments, '
                        'Ink for structure, neutrals for ground.', font=F_EN(28), fill=B.INK)
    im.save(os.path.join(BASIC, 'basic_04_colour.png'))


# --- 05 typography --------------------------------------------------------
def basic_05():
    W, H = 2400, 1600
    im, dr = new(W, H)
    sheet_title(dr, W, '05', '品牌标准字体', 'Brand Typography')
    dr.text((120, 300), '中文主字体 / Chinese primary', font=F_CNB(36), fill=B.INK)
    dr.text((120, 360), '思源黑体 CN (Source Han Sans / Noto Sans SC) - SIL OFL 1.1',
            font=F_EN(28), fill=B.GREY)
    dr.text((120, 430), '和君咨询 战略 资本 商学', font=F_CNB(120), fill=B.INK)
    dr.text((120, 600), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', font=F_CNB(64), fill=B.INK)
    dr.text((120, 690), 'abcdefghijklmnopqrstuvwxyz 0123456789', font=F_CN(64), fill=B.INK)
    dr.text((120, 830), '英文主字体 / Latin primary', font=F_CNB(36), fill=B.INK)
    dr.text((120, 890), 'Noto Sans SC Latin / DengXian fallback - weights Regular, Bold',
            font=F_EN(28), fill=B.GREY)
    dr.text((120, 960), 'HEJUN CONSULTING', font=F_ENB(96), fill=B.INK)
    dr.text((120, 1100), 'Type scale (pt): 96 / 64 / 44 / 32 / 24 / 18 / 14', font=F_EN(30), fill=B.INK)
    dr.text((120, 1180), 'Body copy: 14-16 pt print, 16-18 px screen; line-height 1.6; '
                         'CN tracking +2%, EN tracking +8% for small caps.',
            font=F_EN(28), fill=B.GREY)
    dr.text((120, 1300), 'Aa Bb Cc 0123 4567 890', font=F_EN(96), fill=B.INK)
    im.save(os.path.join(BASIC, 'basic_05_typography.png'))


# --- 06 auxiliary graphic -------------------------------------------------
def aux_pattern(px, cell=120, color=B.RED, bg=B.PAPER, density=1.0):
    im = Image.new('RGB', (px, px), bg)
    d = ImageDraw.Draw(im)
    h = cell // 2
    for gy in range(-1, px // cell + 2):
        for gx in range(-1, px // cell + 2):
            if (gx + gy) % 2:
                continue
            cx, cy = gx * cell + h, gy * cell + h
            r = int(h * 0.72 * density)
            d.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], fill=color)
    return im


def basic_06():
    W, H = 2400, 1600
    im, dr = new(W, H)
    sheet_title(dr, W, '06', '辅助图形与视觉延展', 'Auxiliary Graphic & Visual Extension')
    p1 = aux_pattern(700, 140, B.RED)
    im.paste(p1, (120, 300))
    dr.text((120, 1030), 'Pattern A - diamond lattice from the mark counter',
            font=F_EN(28), fill=B.GREY)
    p2 = aux_pattern(700, 140, B.INK, B.OFFWHITE, 0.5)
    im.paste(p2, (900, 300))
    dr.text((900, 1030), 'Pattern B - low-density ink lattice for stationery ground',
            font=F_EN(28), fill=B.GREY)
    # 45 degree stripe motif from Direction B
    p3 = Image.new('RGB', (700, 700), B.PAPER)
    d3 = ImageDraw.Draw(p3)
    for i in range(-700, 1400, 160):
        d3.polygon([(i, 700), (i, 480), (i + 220, 260), (i + 220, 700)],
                   fill=B.RED if (i // 160) % 3 == 0 else B.INK)
    im.paste(p3, (1680, 300))
    dr.text((1680, 1030), 'Pattern C - 45 degree ascent stripes (Direction B motif)',
            font=F_EN(28), fill=B.GREY)
    dr.text((120, 1180), 'Auxiliary graphics may be cropped, scaled and recoloured only '
                        'with palette colours. Never rotate Pattern C off 45 degrees; '
                        'never use patterns behind the logo lockup.',
            font=F_EN(30), fill=B.INK)
    im.save(os.path.join(BASIC, 'basic_06_auxiliary.png'))


# --- applications ---------------------------------------------------------
def app_01_card():
    W, H = 2400, 1400
    im, dr = new(W, H, B.OFFWHITE)
    sheet_title(dr, W, 'A1', '名片', 'Business Card 90 x 54 mm')
    cw, ch = 1000, 600
    # front
    dr.rectangle([120, 300, 120 + cw, 300 + ch], fill=B.PAPER)
    lk = G.lockup('A', 760, 'h', False, 'color')
    im.paste(lk, (240, 380))
    dr.text((240, 690), '王明  合伙人 / 战略咨询事业部', font=F_CNB(40), fill=B.INK)
    dr.text((240, 748), 'WANG Ming  Partner', font=F_EN(28), fill=B.GREY)
    dr.text((240, 800), 'M +86 138 0000 0000   wangming@hejun.com', font=F_EN(26), fill=B.GREY)
    dr.text((240, 840), '北京市朝阳区 和君大厦 12 层', font=F_CN(26), fill=B.GREY)
    dr.rectangle([120, 300 + ch - 14, 120 + cw, 300 + ch], fill=B.RED)
    # back
    bx = 1280
    dr.rectangle([bx, 300, bx + cw, 300 + ch], fill=B.INK)
    m = tile('A', 300, pad=40, bg=B.INK)
    im.paste(m, (bx + (cw - 300) // 2, 300 + 90))
    dr.text((bx + 300, 300 + 430), 'HEJUN CONSULTING', font=F_EN(30), fill=B.GREY_L)
    dr.text((120, 1000), 'Front: white 300 gsm, logo horizontal lockup, red footline. '
                         'Back: ink ground, knockout mark centred.', font=F_EN(28), fill=B.GREY)
    im.save(os.path.join(APP, 'app_01_business_card.png'))


def app_02_letterhead():
    W, H = 1754, 2480  # A4 @150dpi
    im, dr = new(W, H)
    lk = G.lockup('A', 900, 'h', False, 'color')
    im.paste(lk, (140, 130))
    dr.line([140, 400, W - 140, 400], fill=B.GREY_L, width=2)
    dr.text((140, 430), '北京市朝阳区和君大厦 12 层  |  +86 10 0000 0000  |  www.hejun.com',
            font=F_EN(26), fill=B.GREY)
    for i in range(14):
        dr.line([140, 700 + i * 90, W - 140, 700 + i * 90], fill=(238, 238, 238), width=1)
    dr.rectangle([0, H - 90, W, H], fill=B.RED)
    p = aux_pattern(300, 100, B.RED, B.PAPER, 0.6)
    im.paste(p, (W - 440, 120))
    dr.text((140, H - 200), 'Hejun Consulting  |  Letterhead A4  |  80 gsm white',
            font=F_EN(24), fill=B.GREY)
    im.save(os.path.join(APP, 'app_02_letterhead.png'))


def app_03_envelope():
    W, H = 2400, 1400
    im, dr = new(W, H, B.OFFWHITE)
    sheet_title(dr, W, 'A3', '信封', 'Envelopes DL 220x110 & C5 229x162')
    # DL
    dr.rectangle([120, 320, 120 + 1100, 320 + 550], fill=B.PAPER)
    lk = G.lockup('A', 520, 'h', False, 'color')
    im.paste(lk, (170, 360))
    dr.rectangle([120, 320 + 550 - 26, 120 + 1100, 320 + 550], fill=B.RED)
    dr.text((170, 700), '收件人 / To:', font=F_CN(30), fill=B.INK)
    dr.line([170, 780, 1000, 780], fill=B.GREY_L, width=2)
    dr.line([170, 830, 1000, 830], fill=B.GREY_L, width=2)
    # C5
    dr.rectangle([1300, 320, 1300 + 980, 320 + 700], fill=B.INK)
    m = tile('A', 260, pad=30, bg=B.INK)
    im.paste(m, (1360, 380))
    dr.text((1360, 700), 'HEJUN CONSULTING', font=F_EN(34), fill=B.PAPER)
    dr.text((1360, 760), '北京市朝阳区和君大厦 12 层', font=F_CN(26), fill=B.GREY_L)
    dr.rectangle([1300, 320 + 700 - 18, 1300 + 980, 320 + 700], fill=B.RED)
    dr.text((120, 1120), 'DL for correspondence, C5 for documents; C5 uses ink ground with '
                         'knockout mark for external prestige mail.', font=F_EN(28), fill=B.GREY)
    im.save(os.path.join(APP, 'app_03_envelope.png'))


def app_04_folder():
    W, H = 2400, 1500
    im, dr = new(W, H, B.OFFWHITE)
    sheet_title(dr, W, 'A4', '文件夹', 'Presentation Folder A4 closed 220x310')
    dr.rectangle([150, 300, 150 + 900, 300 + 1050], fill=B.INK)
    m = tile('A', 420, pad=50, bg=B.INK)
    im.paste(m, (150 + 240, 300 + 180))
    dr.text((150 + 240, 300 + 700), '和君咨询', font=F_CNB(72), fill=B.PAPER)
    dr.text((150 + 242, 300 + 800), 'HEJUN CONSULTING', font=F_EN(34), fill=B.GREY_L)
    dr.rectangle([150, 300 + 1050 - 30, 150 + 900, 300 + 1050], fill=B.RED)
    # open view with pocket
    dr.rectangle([1200, 300, 1200 + 1050, 300 + 1050], fill=B.PAPER)
    p = aux_pattern(1050, 150, B.RED, B.PAPER, 0.55)
    im.paste(p, (1200, 300 + 640))
    dr.polygon([(1200, 300 + 1050), (1200, 300 + 700), (1200 + 1050, 300 + 700),
                (1200 + 1050, 300 + 1050)], fill=B.OFFWHITE)
    dr.line([1200, 300 + 700, 1200 + 1050, 300 + 700], fill=B.RED, width=6)
    lk = G.lockup('A', 560, 'h', False, 'color')
    im.paste(lk, (1260, 380))
    dr.text((150, 1400), 'Closed cover: ink ground, knockout mark. Inside: lattice pocket '
                        'with red edge line.', font=F_EN(28), fill=B.GREY)
    im.save(os.path.join(APP, 'app_04_folder.png'))


def app_05_badge():
    W, H = 2400, 1500
    im, dr = new(W, H, B.OFFWHITE)
    sheet_title(dr, W, 'A5', '员工工牌', 'Employee ID Badge 86 x 54 mm + lanyard')
    bw, bh = 700, 1000
    dr.rectangle([300, 300, 300 + bw, 300 + bh], fill=B.PAPER)
    dr.rectangle([300, 300, 300 + bw, 300 + 200], fill=B.RED)
    m = tile('A', 130, pad=15, bg=B.RED)
    im.paste(m, (330, 330))
    dr.text((490, 360), '和君咨询', font=F_CNB(52), fill=B.PAPER)
    dr.ellipse([300 + 200, 560, 300 + 500, 860], fill=B.OFFWHITE)
    dr.ellipse([300 + 210, 570, 300 + 490, 850], outline=B.GREY_L, width=3)
    dr.text((300 + 60, 900), '王明', font=F_CNB(64), fill=B.INK)
    dr.text((300 + 60, 990), '战略咨询事业部 / 合伙人', font=F_CN(32), fill=B.GREY)
    dr.text((300 + 60, 1050), 'NO. HJ-2026-0001', font=F_EN(28), fill=B.GREY)
    dr.rectangle([300, 300 + bh - 60, 300 + bw, 300 + bh], fill=B.INK)
    # lanyard
    dr.rectangle([1200, 300, 1260, 1300], fill=B.RED)
    for y in range(300, 1300, 90):
        dr.text((1206, y), 'H', font=F_ENB(40), fill=B.PAPER)
    dr.text((1320, 400), 'Lanyard: Hejun Red webbing, white logo repeat every 90 mm.',
            font=F_EN(28), fill=B.GREY)
    dr.text((1320, 460), 'Badge: PVC 0.76 mm, matte lamination, slot punch 12 mm.',
            font=F_EN(28), fill=B.GREY)
    im.save(os.path.join(APP, 'app_05_id_badge.png'))


def app_06_ppt():
    W, H = 2400, 1500
    im, dr = new(W, H, B.OFFWHITE)
    sheet_title(dr, W, 'A6', 'PPT 模板', 'Presentation Template 16:9 cover + content')
    pw, ph = 1060, 596
    # cover
    dr.rectangle([120, 300, 120 + pw, 300 + ph], fill=B.INK)
    m = tile('A', 220, pad=25, bg=B.INK)
    im.paste(m, (180, 360))
    dr.text((180, 620), '战略咨询项目建议书', font=F_CNB(64), fill=B.PAPER)
    dr.text((182, 710), 'STRATEGY ENGAGEMENT PROPOSAL', font=F_EN(30), fill=B.GREY_L)
    dr.rectangle([120, 300 + ph - 16, 120 + pw, 300 + ph], fill=B.RED)
    p = aux_pattern(260, 90, B.RED, B.INK, 0.5)
    im.paste(p, (120 + pw - 260, 300))
    # content layout
    cx = 1260
    dr.rectangle([cx, 300, cx + pw, 300 + ph], fill=B.PAPER)
    lk = G.lockup('A', 380, 'h', False, 'color')
    im.paste(lk, (cx + 50, 340))
    dr.line([cx + 50, 470, cx + pw - 50, 470], fill=B.GREY_L, width=2)
    dr.text((cx + 50, 500), '01  章节标题 / Section title', font=F_CNB(44), fill=B.INK)
    dr.rectangle([cx + 50, 590, cx + 50 + 300, 590 + 180], fill=B.OFFWHITE)
    dr.rectangle([cx + 390, 590, cx + 390 + 300, 590 + 180], fill=B.OFFWHITE)
    dr.rectangle([cx + 730, 590, cx + 730 + 280, 590 + 180], fill=B.OFFWHITE)
    dr.rectangle([cx + 50, 590, cx + 50 + 300, 596], fill=B.RED)
    dr.text((cx + 50, 800), 'Body 18 pt / captions 14 pt / charts use palette accents.',
            font=F_EN(26), fill=B.GREY)
    dr.rectangle([cx, 300 + ph - 10, cx + pw, 300 + ph], fill=B.RED)
    dr.text((120, 1000), 'Master slides: cover, section divider, content 3-col, chart, '
                         'closing. Grid 12 columns, margin 5%.', font=F_EN(28), fill=B.GREY)
    im.save(os.path.join(APP, 'app_06_ppt_template.png'))


def app_07_poster():
    W, H = 1754, 2480  # A3-ish portrait
    im, dr = new(W, H, B.INK)
    p = aux_pattern(W, 200, B.RED, B.INK, 0.5)
    im.paste(p, (0, H - 700))
    m = tile('A', 300, pad=35, bg=B.INK)
    im.paste(m, (140, 140))
    dr.text((140, 560), '以思想', font=F_CNB(200), fill=B.PAPER)
    dr.text((140, 800), '成就客户', font=F_CNB(200), fill=B.RED)
    dr.text((144, 1060), 'THOUGHT THAT MOVES BUSINESS FORWARD', font=F_EN(44), fill=B.GREY_L)
    dr.line([140, 1180, 900, 1180], fill=B.RED, width=8)
    dr.text((140, 1240), '和君咨询  |  战略  资本  商学', font=F_CNB(56), fill=B.PAPER)
    dr.text((140, H - 260), 'www.hejun.com', font=F_EN(40), fill=B.GREY_L)
    dr.rectangle([0, H - 60, W, H], fill=B.RED)
    im.save(os.path.join(APP, 'app_07_poster.png'))


def app_08_social():
    W, H = 2400, 1500
    im, dr = new(W, H, B.OFFWHITE)
    sheet_title(dr, W, 'A8', '社交媒体模板', 'Social Media Templates')
    # WeChat article cover 900x383 ratio
    cw, ch = 1060, 450
    dr.rectangle([120, 300, 120 + cw, 300 + ch], fill=B.PAPER)
    p = aux_pattern(cw, 130, B.RED, B.PAPER, 0.5)
    im.paste(p, (120, 300))
    dr.rectangle([120, 300, 120 + cw, 300 + ch], fill=None, outline=B.GREY_L, width=2)
    dr.rectangle([170, 380, 170 + 640, 380 + 290], fill=B.PAPER)
    dr.text((200, 410), '和君每日观察', font=F_CNB(64), fill=B.INK)
    dr.text((202, 500), '县域经济的下一程', font=F_CN(40), fill=B.GREY)
    dr.rectangle([170, 380 + 290 - 10, 170 + 640, 380 + 290], fill=B.RED)
    # square post
    sx, sy, ss = 1300, 300, 700
    dr.rectangle([sx, sy, sx + ss, sy + ss], fill=B.INK)
    m = tile('A', 260, pad=30, bg=B.INK)
    im.paste(m, (sx + 220, sy + 90))
    dr.text((sx + 120, sy + 420), '思想见地', font=F_CNB(72), fill=B.PAPER)
    dr.text((sx + 122, sy + 520), 'INSIGHT / WEEKLY', font=F_EN(34), fill=B.GREY_L)
    dr.rectangle([sx, sy + ss - 14, sx + ss, sy + ss], fill=B.RED)
    dr.text((120, 1120), 'Article cover 900x383, square post 1080x1080, story 1080x1920: '
                         'same grid, lattice or ink ground, red footline always.',
            font=F_EN(28), fill=B.GREY)
    im.save(os.path.join(APP, 'app_08_social.png'))


if __name__ == '__main__':
    basic_01()
    basic_02()
    basic_03()
    basic_04()
    basic_05()
    basic_06()
    app_01_card()
    app_02_letterhead()
    app_03_envelope()
    app_04_folder()
    app_05_badge()
    app_06_ppt()
    app_07_poster()
    app_08_social()
    for d in (BASIC, APP):
        for f in sorted(os.listdir(d)):
            if not f.startswith('_'):
                print('  %-40s %8d' % (f, os.path.getsize(os.path.join(d, f))))
