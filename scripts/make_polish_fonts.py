#!/usr/bin/env python3
"""Build LumosPL: the bundled Lumos font plus Polish letters.

Run from the repository root; needs fontTools. Accents are drawn here or taken
from the font's own glyphs, and are placed by hand for each letter.
"""

from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.reverseContourPen import ReverseContourPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont

NAMES = {
    "ą": "aogonek", "ć": "cacute", "ę": "eogonek", "ł": "lslash", "ń": "nacute",
    "ó": "oacute", "ś": "sacute", "ź": "zacute", "ż": "zdotaccent",
    "Ą": "Aogonek", "Ć": "Cacute", "Ę": "Eogonek", "Ł": "Lslash", "Ń": "Nacute",
    "Ó": "Oacute", "Ś": "Sacute", "Ź": "Zacute", "Ż": "Zdotaccent",
    "„": "quotedblbase", "‚": "quotesinglbase", "«": "guillemotleft", "»": "guillemotright",
    "”": "quotedblright", "’": "quoteright", "–": "endash", "—": "emdash", "…": "ellipsis",
}  # fmt: skip

# Unit shapes as cubic outlines; (0, 0) is the anchor.
OGONEK = [
    ("moveTo", [(0.30, 0.10)]),
    ("curveTo", [(-0.02, -0.18), (-0.14, -0.38), (-0.14, -0.55)]),
    ("curveTo", [(-0.14, -0.74), (0.00, -0.82), (0.16, -0.82)]),
    ("curveTo", [(0.28, -0.82), (0.38, -0.78), (0.48, -0.70)]),
    ("lineTo", [(0.52, -0.78)]),
    ("curveTo", [(0.38, -0.94), (0.20, -1.02), (0.02, -1.02)]),
    ("curveTo", [(-0.24, -1.02), (-0.42, -0.88), (-0.42, -0.64)]),
    ("curveTo", [(-0.42, -0.38), (-0.24, -0.12), (0.06, 0.10)]),
]
ACUTE = [
    ("moveTo", [(-0.50, 0.00)]),
    ("lineTo", [(-0.36, -0.02)]),
    ("lineTo", [(0.50, 0.52)]),
    ("curveTo", [(0.52, 0.64), (0.40, 0.76), (0.22, 0.74)]),
]
SLASH = [
    ("moveTo", [(-0.50, -0.34)]),
    ("lineTo", [(-0.46, -0.40)]),
    ("lineTo", [(0.50, 0.26)]),
    ("curveTo", [(0.52, 0.34), (0.48, 0.40), (0.40, 0.40)]),
]
CHEVRON = [
    ("moveTo", [(0.00, 0.00)]),
    ("lineTo", [(0.42, -0.50)]),
    ("lineTo", [(0.50, -0.46)]),
    ("lineTo", [(0.18, 0.00)]),
    ("lineTo", [(0.50, 0.46)]),
    ("lineTo", [(0.42, 0.50)]),
]


class Builder:
    def __init__(self, path):
        self.font = TTFont(path)
        self.glyphs = self.font.getGlyphSet()
        self.cmap = self.font.getBestCmap()
        self.new = {}
        self.base_of = {}

    def outline(self, char):
        """Contours of an existing glyph, each a list of pen commands."""
        pen = DecomposingRecordingPen(self.glyphs)
        self.glyphs[self.cmap[ord(char)]].draw(pen)
        contours = []
        for command in pen.value:
            if command[0] == "moveTo" or not contours or contours[-1][-1][0] in ("closePath", "endPath"):
                contours.append([])
            contours[-1].append(command)
        return contours

    def bounds(self, contours):
        pen = BoundsPen(None)
        for c in contours:
            replay(c, pen)
        return pen.bounds

    def width(self, char):
        return self.font["hmtx"][self.cmap[ord(char)]][0]

    def add(self, char, parts, width, base=None):
        """parts: (contours, (sx, sy, dx, dy)). Filled contours all run clockwise."""
        pen = TTGlyphPen(None)
        for contours, (sx, sy, dx, dy) in parts:
            for c in contours:
                replay(c, TransformPen(pen, (sx, 0, 0, sy, dx, dy)))
        glyph = pen.glyph()
        if glyph.numberOfContours > 0:
            glyph.flags[0] |= 0x40  # OVERLAP_SIMPLE
        self.new[char] = (glyph, round(width))
        if base:
            self.base_of[char] = self.cmap[ord(base)]

    def shape(self, unit):
        """A unit shape scaled up to 1000, as clockwise quadratic contours.

        Overlapping contours must run the same way or the overlap turns white.
        """
        points = [p for _, pts in unit for p in pts]
        area = sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(points, points[1:] + points[:1]))
        rec = DecomposingRecordingPen(None)
        pen = Cu2QuPen(ReverseContourPen(rec) if area > 0 else rec, 1.0)
        for op, pts in unit:
            getattr(pen, op)(*[(x * 1000, y * 1000) for x, y in pts])
        pen.closePath()
        return [rec.value]

    def save(self, path, family):
        font = self.font
        order = font.getGlyphOrder()
        renamed = {}
        for char, (glyph, width) in self.new.items():
            name = NAMES[char] + ".pl"
            order.append(name)
            font["glyf"].glyphs[name] = glyph
            font["hmtx"][name] = (width, 0)
            renamed[char] = name
        font.setGlyphOrder(order)
        font["glyf"].glyphOrder = order
        for name in renamed.values():
            glyph = font["glyf"][name]
            glyph.recalcBounds(font["glyf"])
            font["hmtx"][name] = (font["hmtx"][name][0], glyph.xMin)
        for table in font["cmap"].tables:
            if table.isUnicode():
                table.cmap.update({ord(c): n for c, n in renamed.items()})
        if "GPOS" in font:
            self.copy_kerning({renamed[c]: b for c, b in self.base_of.items()})
        # The old hinting programs do not cover the new glyphs.
        for tag in ("fpgm", "prep", "cvt ", "FFTM", "hdmx", "VDMX", "LTSH", "DSIG"):
            if tag in font:
                del font[tag]
        for name in font["glyf"].keys():
            if hasattr(font["glyf"][name], "program"):
                font["glyf"][name].removeHinting()
        for record in font["name"].names:
            if record.nameID in (1, 3, 4, 16):
                record.string = family
            elif record.nameID == 6:
                record.string = family.replace(" ", "")
        font.save(path)
        print(path)

    def copy_kerning(self, base_of):
        for lookup in self.font["GPOS"].table.LookupList.Lookup:
            for sub in lookup.SubTable:
                sub = getattr(sub, "ExtSubTable", sub)
                if sub.LookupType != 2:
                    continue
                if sub.Format == 2:
                    for new, old in base_of.items():
                        if old in sub.Coverage.glyphs and new not in sub.Coverage.glyphs:
                            sub.Coverage.glyphs.append(new)
                        for classes in (sub.ClassDef1.classDefs, sub.ClassDef2.classDefs):
                            if old in classes:
                                classes[new] = classes[old]
                else:
                    copy_pairs(sub, base_of)


def copy_pairs(sub, base_of):
    from copy import deepcopy

    for pairs in sub.PairSet:
        known = {r.SecondGlyph: r for r in pairs.PairValueRecord}
        for new, old in base_of.items():
            if old in known:
                record = deepcopy(known[old])
                record.SecondGlyph = new
                known[new] = record
        pairs.PairValueRecord = list(known.values())
        pairs.PairValueCount = len(known)
    sets = dict(zip(sub.Coverage.glyphs, sub.PairSet))
    for new, old in base_of.items():
        if old in sets:
            sets[new] = deepcopy(sets[old])
    sub.Coverage.glyphs = list(sets)
    sub.PairSet = list(sets.values())
    sub.PairSetCount = len(sets)


def replay(contour, pen):
    for op, args in contour:
        getattr(pen, op)(*args)


def build(source, target, family, spec):
    b = Builder(source)
    acute = spec["acute"](b)
    dot = spec["dot"](b)
    ogonek = b.shape(OGONEK)
    slash = b.shape(SLASH)

    def centred(contours, x, bottom, scale=1.0):
        x0, y0, x1, _ = b.bounds(contours)
        return contours, (scale, scale, x - scale * (x0 + x1) / 2, bottom - scale * y0)

    for chars, mark in (("ćńóśźĆŃÓŚŹ", acute), ("żŻ", dot)):
        for char in chars:
            base = dict(zip("ćńóśźżĆŃÓŚŹŻ", "cnoszzCNOSZZ"))[char]
            x0, _, x1, y1 = b.bounds(b.outline(base))
            dx, dy = spec["shift"].get(char, (0, 0))
            scale = spec["upper" if char.isupper() else "lower"] * (spec["dot_scale"] if mark is dot else 1)
            top = y1 + spec["gap"] + dy
            b.add(char, [(b.outline(base), (1, 1, 0, 0)), centred(mark, (x0 + x1) / 2 + dx, top, scale)], b.width(base), base)
    for char, (x, y, size) in spec["ogonek"].items():
        base = dict(zip("ąęĄĘ", "aeAE"))[char]
        b.add(char, [(b.outline(base), (1, 1, 0, 0)), (ogonek, (size, size, x, y))], b.width(base), base)
    for char, (x, y, w, h, extra) in spec["slash"].items():
        base = dict(zip("łŁ", "lL"))[char]
        b.add(char, [(b.outline(base), (1, 1, extra, 0)), (slash, (w, h, x + extra, y))], b.width(base) + extra, base)
    spec["quotes"](b)
    size, middle = spec["guillemets"]
    chevron = b.shape(CHEVRON)
    mirrored = b.shape([(op, [(0.5 - x, y) for x, y in pts]) for op, pts in CHEVRON])
    for char, shape in (("«", chevron), ("»", mirrored)):
        step = size * 420
        b.add(char, [(shape, (size, size, 80 + i * step, middle)) for i in (0, 1)], 160 + step + size * 500)
    b.save(target, family)


def from_glyph(char, index):
    return lambda b: [b.outline(char)[index]]


def low_quotes(drop, single_width):
    """„ is ” lowered to the comma's place."""

    def add(b):
        quote = b.outline("”")
        b.add("„", [(quote, (1, 1, 0, -drop))], b.width("”"))
        b.add("‚", [(b.outline(","), (1, 1, 0, 0))], single_width or b.width(","))

    return add


LUMOS = {
    "acute": from_glyph("É", 0),
    "dot": from_glyph(".", 0),
    "gap": 70, "upper": 1.0, "lower": 0.8, "dot_scale": 1.0,
    "shift": {},
    "ogonek": {"ą": (860, 0, 0.36), "ę": (700, 0, 0.36), "Ą": (1250, -150, 0.42), "Ę": (640, 0, 0.42)},
    "slash": {"ł": (330, 420, 0.6, 0.6, 0), "Ł": (370, 640, 0.75, 0.75, 0)},
    "quotes": low_quotes(1296, None),
    "guillemets": (0.9, 480),
}  # fmt: skip


if __name__ == "__main__":
    build("fonts/lumos/Lumos.ttf", "fonts/lumos/LumosPL.ttf", "Lumos PL", LUMOS)
