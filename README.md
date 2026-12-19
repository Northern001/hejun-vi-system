# Hejun Consulting - Corporate Brand VI System (deliverable package)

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
