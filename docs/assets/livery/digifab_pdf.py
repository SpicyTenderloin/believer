"""Build a print-and-cut PDF of the chosen Believer stickers for QUT DigiFab.

Makes, at actual size:
* out/print/digifab-vinyl-C-C1-A4-single.pdf: 1 x wingtip roundel C + 1 x side ID C1
  on A4. This is the file to order: DigiFab wants one of each sticker in the file
  and the copy count entered on the HEAT form.
* out/print/digifab-vinyl-C-C1.pdf: 2 + 2 on one 288 x 279 mm sheet.

Both are set up the way DigiFab's vinyl page asks:

* artwork filled in CMYK (converted from the sRGB hex colours in the SVGs)
* every cut line stroked in a spot colour named "CutContour" (100% magenta),
  0.25 pt wide, set to overprint
* nothing but the CutContour lines in that spot colour
* lettering is already outlines (the SVGs hold only M/L/Z paths, no text)

It reads the existing print SVGs (out/print/wingtip-C.svg, id-C1.svg) and writes
the PDF by hand, so it needs only the standard library plus lxml.
The coloured artwork stays 2.5 mm inside each cut line, so no colour bleeds to
the cut, and each cut line has at least 3 mm of clear vinyl around it.
"""

import re
import zlib
from pathlib import Path

from lxml import etree

HERE = Path(__file__).resolve().parent
PRINT = HERE / "out" / "print"
OUT = PRINT / "digifab-vinyl-C-C1.pdf"

PT = 72 / 25.4          # points per mm
GAP = 4.0               # mm between SVG boxes (each box already has a 2 mm pad round its cut line)
MARGIN = 3.0            # mm from the outermost SVG boxes to the page edge
CUT_WIDTH_PT = 0.25     # DigiFab: CutContour line weight 0.25 pt
SVG_NS = "{http://www.w3.org/2000/svg}"


def hex_to_cmyk(h):
    """Plain sRGB -> CMYK (no ICC profile). DigiFab notes printed colour may vary."""
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
    k = 1 - max(r, g, b)
    if k >= 1:
        return 0.0, 0.0, 0.0, 1.0
    c, m, y = ((1 - v - k) / (1 - k) for v in (r, g, b))
    return tuple(round(v, 3) for v in (c, m, y, k))


def mm_attr(v):
    return float(re.sub(r"[a-z]+$", "", v))


def load_svg(path):
    """Return (width_mm, height_mm, fills, cuts); fills = [(hex, evenodd, subpaths)], cuts = [subpaths]."""
    root = etree.parse(str(path)).getroot()
    w, h = mm_attr(root.get("width")), mm_attr(root.get("height"))
    vb = [float(v) for v in root.get("viewBox").split()]
    assert abs(vb[2] - w) < 0.01 and abs(vb[3] - h) < 0.01, "viewBox is not in mm"
    fills, cuts = [], []
    for p in root.iter(SVG_NS + "path"):
        sub = parse_d(p.get("d"))
        if p.get("fill") == "none":
            assert p.get("stroke", "").upper() == "#EC008C", f"unexpected stroke in {path.name}"
            cuts.append(sub)
        else:
            fills.append((p.get("fill"), p.get("fill-rule") == "evenodd", sub))
    assert cuts, f"no cut line in {path.name}"
    return w, h, fills, cuts


def parse_d(d):
    """Parse an absolute M/L/Z path into a list of (points, closed) subpaths."""
    toks = re.findall(r"[MLZ]|-?\d*\.?\d+(?:e-?\d+)?", d)
    assert not set(re.findall(r"[A-Za-z]", d)) - set("MLZe"), "only M/L/Z paths are handled"
    subs, cur, i = [], None, 0
    while i < len(toks):
        t = toks[i]
        if t in "ML":
            if t == "M":
                cur = ([], False)
                subs.append(cur)
            i += 1
            while i < len(toks) and toks[i] not in "MLZ":
                cur[0].append((float(toks[i]), float(toks[i + 1])))
                i += 2
        elif t == "Z":
            subs[-1] = (subs[-1][0], True)
            i += 1
    return subs


def path_ops(subs, ox, oy, page_h, rot=False, box_h=0.0):
    """PDF path operators for subpaths, placing the SVG box's top-left at (ox, oy) mm (page y down).
    rot=True turns the sticker 90 deg clockwise (box_h = the SVG box height before turning)."""
    out = []
    for pts, closed in subs:
        for j, (x, y) in enumerate(pts):
            if rot:
                x, y = box_h - y, x
            X = (ox + x) * PT
            Y = (page_h - (oy + y)) * PT
            out.append(f"{X:.3f} {Y:.3f} {'m' if j == 0 else 'l'}")
        if closed:
            out.append("h")
    return out


def main():
    roundel = load_svg(PRINT / "wingtip-C.svg")
    ident = load_svg(PRINT / "id-C1.svg")
    rw, rh = roundel[0], roundel[1]
    iw, ih = ident[0], ident[1]

    # DigiFab's HEAT form: "for multiples of the same sticker, provide one object in
    # the file with the number of copies below". So the order file is one roundel +
    # one ID on an A4 page (the form's Dimensions list has A4), ordered x copies.
    a4_w, a4_h = 210.0, 297.0
    write_pdf(PRINT / "digifab-vinyl-C-C1-A4-single.pdf", a4_w, a4_h, [
        (roundel, (a4_w - rw) / 2, MARGIN),
        (ident, (a4_w - iw) / 2, MARGIN + rh + GAP),
    ])

    # Full set on one sheet: two roundels side by side, two IDs stacked underneath.
    top_w = 2 * rw + GAP
    page_w = max(top_w, iw) + 2 * MARGIN
    page_h = rh + 2 * ih + 2 * GAP + 2 * MARGIN
    write_pdf(OUT, page_w, page_h, [
        (roundel, MARGIN + (page_w - 2 * MARGIN - top_w) / 2, MARGIN),
        (roundel, MARGIN + (page_w - 2 * MARGIN - top_w) / 2 + rw + GAP, MARGIN),
        (ident, (page_w - iw) / 2, MARGIN + rh + GAP),
        (ident, (page_w - iw) / 2, MARGIN + rh + GAP + ih + GAP),
    ])
    # Roundel-only sheets: as many roundels as fit, packed so every cut line keeps
    # CUT_CLEAR mm to its neighbours and to the page edge.
    for name, (pw, ph) in {"A4": (210.0, 297.0), "A3": (297.0, 420.0)}.items():
        write_pdf(PRINT / f"digifab-vinyl-roundel-C-{name}-max.pdf", pw, ph,
                  grid(roundel, pw, ph))

    # Mixed sheets packed as full as they go (cut-line coordinates, CUT_CLEAR apart).
    # Roundel cut 135 x 135, ID cut 193.6 x 59 (59 x 193.6 turned sideways).
    rc = rw - 2 * SVG_PAD                       # roundel cut size
    icw, ich = iw - 2 * SVG_PAD, ih - 2 * SVG_PAD
    s = CUT_CLEAR
    # A3: 3 roundels + 3 IDs.
    #   row 1: two roundels; band 2: roundel + two sideways IDs; row 3: one ID.
    packed("digifab-vinyl-C-C1-A3-packed.pdf", 297.0, 420.0, [
        (roundel, 0, 0, False), (roundel, rc + s, 0, False),
        (roundel, 0, rc + s, False),
        (ident, rc + s, rc + s, True), (ident, rc + s + ich + s, rc + s, True),
        (ident, 0, rc + s + icw + s, False),
    ])
    # A4: 2 roundels stacked + 1 sideways ID beside them.
    packed("digifab-vinyl-C-C1-A4-packed-2R1ID.pdf", 210.0, 297.0, [
        (roundel, 0, 0, False), (roundel, 0, rc + s, False),
        (ident, rc + s, 0, True),
    ])
    # A4: 1 roundel + 2 IDs stacked.
    packed("digifab-vinyl-C-C1-A4-packed-1R2ID.pdf", 210.0, 297.0, [
        (roundel, (icw - rc) / 2, 0, False),
        (ident, 0, rc + s, False), (ident, 0, rc + s + ich + s, False),
    ])
    print(f"roundel box {rw:.1f} x {rh:.1f} mm, ID box {iw:.1f} x {ih:.1f} mm")
    for colour in sorted({f[0] for p in (roundel, ident) for f in p[2]}):
        print(colour, "-> CMYK", hex_to_cmyk(colour))


CUT_CLEAR = 3.0         # mm of clear vinyl between packed cut lines and to the page edge
SVG_PAD = 2.0           # mm between each SVG box edge and its cut line


def grid(svg, page_w, page_h):
    """Centre the largest grid of `svg` that fits, at CUT_CLEAR spacing between cut lines."""
    cw, ch = svg[0] - 2 * SVG_PAD, svg[1] - 2 * SVG_PAD      # cut-line size
    nx = int((page_w - 2 * CUT_CLEAR + CUT_CLEAR) // (cw + CUT_CLEAR))
    ny = int((page_h - 2 * CUT_CLEAR + CUT_CLEAR) // (ch + CUT_CLEAR))
    x0 = (page_w - (nx * cw + (nx - 1) * CUT_CLEAR)) / 2 - SVG_PAD
    y0 = (page_h - (ny * ch + (ny - 1) * CUT_CLEAR)) / 2 - SVG_PAD
    return [(svg, x0 + i * (cw + CUT_CLEAR), y0 + j * (ch + CUT_CLEAR))
            for j in range(ny) for i in range(nx)]


def packed(name, page_w, page_h, items):
    """Centre a layout given as (svg, cut_x, cut_y, sideways) in cut-line coordinates;
    checks every cut line stays CUT_CLEAR from the page edge."""
    def size(svg, rot):
        w, h = svg[0] - 2 * SVG_PAD, svg[1] - 2 * SVG_PAD
        return (h, w) if rot else (w, h)
    ext_w = max(x + size(svg, r)[0] for svg, x, y, r in items)
    ext_h = max(y + size(svg, r)[1] for svg, x, y, r in items)
    dx, dy = (page_w - ext_w) / 2, (page_h - ext_h) / 2
    assert min(dx, dy) >= CUT_CLEAR - 1e-6, f"{name}: layout does not fit"
    write_pdf(PRINT / name, page_w, page_h,
              [(svg, dx + x - SVG_PAD, dy + y - SVG_PAD, r) for svg, x, y, r in items])


def write_pdf(out, page_w, page_h, placements):
    """Write one page of page_w x page_h mm with each (svg, x, y[, sideways]) placed at its top-left."""
    placements = [p if len(p) == 4 else (*p, False) for p in placements]
    ops = []
    # Artwork first, in CMYK.
    for (w, h, fills, cuts), ox, oy, rot in placements:
        for colour, evenodd, subs in fills:
            c, m, y, k = hex_to_cmyk(colour)
            ops.append(f"{c} {m} {y} {k} k")
            ops += path_ops(subs, ox, oy, page_h, rot, h)
            ops.append("f*" if evenodd else "f")
    # Cut lines last, in the CutContour spot colour, overprinting.
    ops += ["q", "/GSop gs", "/CutContour CS 1 SCN", f"{CUT_WIDTH_PT} w", "1 j 1 J"]
    for (w, h, fills, cuts), ox, oy, rot in placements:
        for subs in cuts:
            ops += path_ops(subs, ox, oy, page_h, rot, h)
            ops.append("S")
    ops.append("Q")

    content = zlib.compress("\n".join(ops).encode("ascii"))
    W, H = page_w * PT, page_h * PT
    objs = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        (f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {W:.3f} {H:.3f}] "
         f"/TrimBox [0 0 {W:.3f} {H:.3f}] "
         "/Resources << /ColorSpace << /CutContour 5 0 R >> "
         "/ExtGState << /GSop << /Type /ExtGState /OP true /op true /OPM 1 >> >> >> "
         "/Contents 4 0 R >>").encode(),
        b"<< /Length %d /Filter /FlateDecode >>\nstream\n" % len(content) + content + b"\nendstream",
        b"[/Separation /CutContour /DeviceCMYK 6 0 R]",
        b"<< /FunctionType 2 /Domain [0 1] /C0 [0 0 0 0] /C1 [0 1 0 0] /N 1 >>",
        b"<< /Title (Believer stickers - roundel C x2, side ID C1 x2 - DigiFab vinyl) "
        b"/Creator (digifab_pdf.py) >>",
    ]
    pdf = bytearray(b"%PDF-1.6\n%\xe2\xe3\xcf\xd3\n")
    offsets = []
    for n, body in enumerate(objs, 1):
        offsets.append(len(pdf))
        pdf += b"%d 0 obj\n" % n + body + b"\nendobj\n"
    xref = len(pdf)
    pdf += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objs) + 1)
    for off in offsets:
        pdf += b"%010d 00000 n \n" % off
    pdf += (b"trailer\n<< /Size %d /Root 1 0 R /Info 7 0 R >>\nstartxref\n%d\n%%%%EOF\n"
            % (len(objs) + 1, xref))
    out.write_bytes(pdf)
    print(f"wrote {out.name}: page {page_w:.1f} x {page_h:.1f} mm, {len(placements)} stickers")


if __name__ == "__main__":
    main()
