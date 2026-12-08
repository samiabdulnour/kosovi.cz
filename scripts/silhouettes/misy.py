"""The bowls' drawings from docs/design/kosovi_misy.pdf (Sami, December 2026):
the fruit bowl first, then the salad bowl, the soup bowl and the small bowl,
spaced as in that PDF.

The PDF has no ruler, so the scale comes from the three bowls it shares with
kosovi_eshop_vektory.pdf (the same drawings, larger): the ratio of their
widths turns its points into the old PDF's, whose ruler gives centimetres.
Its floor line is the bowls' floor. The first bowl starts where the salad
bowl started before (data-x), the others follow at the PDF's distances.
The SVGs are written as pdf_vectors.py writes them (see README.md).

The bowls are then drawn smaller (SCALE), each round its own axis, which
stays where the PDF puts it: at full size they rose 19 to 40 % above their
height in the product data, while the mugs and teapots stand at about their
own (90 to 110 %), so the bowls looked much larger than the mugs (Sami,
December 2026). At 78 % they keep the mugs' proportion to their data.

Usage: python misy.py <kosovi_eshop_vektory.pdf> <kosovi_misy.pdf> <out dir>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fitz  # noqa: E402

from pdf_vectors import BANDS, bowl, d_of, parts_of  # noqa: E402

# drawing indices in kosovi_misy.pdf, left to right
KINDS = {'misa-na-ovoce': 6, 'misa-salatova': 3, 'miska-polevkova': 4, 'miska-mala': 5}
FLOOR = 639.7  # the floor line in kosovi_misy.pdf
START = 10.518  # cm from the ruler, where the salad bowl stood in kosovi_eshop_vektory.pdf
PAD = 0.6
SCALE = 0.78  # of kosovi_misy.pdf's size, see above


def box(drawing):
    subs = list(bowl(drawing['items']))
    pts = [p for s in subs for p in s.pts]
    return subs, min(p.x for p in pts) - PAD, min(p.y for p in pts) - PAD, max(p.x for p in pts) + PAD, max(p.y for p in pts) + PAD


def main():
    old = fitz.open(sys.argv[1])[0].get_drawings()
    new = fitz.open(sys.argv[2])[0].get_drawings()
    out = sys.argv[3]
    floor, tick20, _, shared = next(b for b in BANDS if 'misa-salatova' in b[3])
    k_old = (floor - tick20) / 20  # points per cm in the old PDF
    ratios = []
    for kind, idx in shared.items():
        _, ox0, _, ox1, _ = box(old[idx[0]])
        _, nx0, _, nx1, _ = box(new[KINDS[kind]])
        ratios.append((nx1 - nx0) / (ox1 - ox0))
    k = k_old * sum(ratios) / len(ratios)  # points per cm in kosovi_misy.pdf
    first = box(new[KINDS['misa-na-ovoce']])[1]
    d = k / SCALE  # points per cm of the drawings themselves
    for kind, i in KINDS.items():
        subs, x0, y0, x1, y1 = box(new[i])
        parts, axis = parts_of(kind, subs)
        body = ''.join(f'<path class="{cls}" d="{d_of(group, x0, y0)}" vector-effect="non-scaling-stroke"/>' for group, cls, _ in parts)
        # the axis where the PDF has it, the drawing smaller round it
        x = START + (axis - first) / k - (axis - x0) / d
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {(x1 - x0) / d:.3f} {(y1 - y0) / d:.3f}" '
            f'data-axis="{(axis - x0) / d:.3f}" data-floor="{(FLOOR - y0) / d:.3f}" data-x="{x:.3f}" '
            f'fill="#fff" stroke="currentColor" stroke-width="1" stroke-linejoin="round" stroke-linecap="round">'
            f'<g transform="scale({1 / d:.6f})">{body}</g></svg>'
        )
        open(f'{out}/{kind}.svg', 'w').write(svg)
        print(f'{kind:22s} {(x1 - x0) / d:6.2f} x {(y1 - y0) / d:5.2f} cm  at {x:6.2f} cm  axis {(axis - x0) / d:5.2f}  above the floor {(FLOOR - y0) / d:5.2f}')
    print(f'scale {k:.3f} pt/cm (ratios {", ".join(f"{r:.4f}" for r in ratios)}), drawn at {SCALE:.0%}')


if __name__ == '__main__':
    main()
