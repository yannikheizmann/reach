"""A public-domain 5x7 font shared by raster and stroke fallbacks.

The glyph table is the fixed 5x7 font from the public-domain
ucs-fonts collection (ASCII 32..125), five column bytes per glyph.
"""
FONT5X7 = [bytes.fromhex(value) for value in ['0000000000', '00005e0000', '000e000e00', '287c287c28', '08547c5420', '2610086400', '2854284000', '00000e0000', '003c420000', '00423c0000', '0054385400', '10107c1010', '0080602000', '1010101000', '0060600000', '2010080400', '003c423c00', '00447e4000', '4462524c00', '224a4a3600', '18147e1000', '2e4a4a3200', '3c4a4a3000', '02621a0600', '344a4a3400', '0c52523c00', '006c6c0000', '806c2c0000', '0010284400', '2828282800', '0044281000', '0004520c00', '3c425a1c00', '7c12127c00', '7e4a4a3400', '3c42422400', '7e42423c00', '7e4a4a4200', '7e0a0a0200', '3c42527400', '7e08087e00', '00427e4200', '2040403e00', '7e18244200', '7e40404000', '7e0c0c7e00', '7e0c307e00', '3c42423c00', '7e12120c00', '3c6242bc00', '7e12324c00', '244a522400', '00027e0200', '3e40403e00', '1e60601e00', '7e30307e00', '6618186600', '000e700e00', '62524a4600', '007e424200', '0408102000', '0042427e00', '0004020400', '4040404000', '0002040000', '3048287800', '7e48483000', '3048480000', '3048487e00', '3068581000', '107c120400', '50a8a89800', '7e08087000', '00487a4000', '0040807a00', '7e10284000', '00427e4000', '7810187000', '7808087000', '3048483000', 'f848483000', '304848f800', '7808081000', '5058682800', '083e484000', '3840407800', '0038403800', '7860607800', '4830304800', '18a0403800', '4868584800', '00083c4200', '00007e0000', '00423c0800']]
FONT_FIRST = 32
_MISSING_GLYPH = bytes.fromhex("7f4141417f")


def glyph(char):
    index = ord(char) - FONT_FIRST
    if 0 <= index < len(FONT5X7):
        return FONT5X7[index]
    return _MISSING_GLYPH if char not in (" ", "\n", "\t") else FONT5X7[0]


def text_width(text, size):
    scale = max(1, int(round(float(size) / 7.0)))
    longest = max((len(line) for line in str(text).split("\n")),
                  default=0)
    return longest * 6 * scale


def wrapped_lines(text, size, max_width):
    scale = max(1, int(round(float(size) / 7.0)))
    advance = 6 * scale
    out = []
    for paragraph in str(text).split("\n"):
        words, line = paragraph.split(), ""
        for word in words:
            candidate = (line + " " + word).strip()
            if line and max_width and len(candidate) * advance > max_width:
                out.append(line)
                line = word
            else:
                line = candidate
        out.append(line)
    return out


def text_runs(text, x, y, size, max_width=None, line_height=None):
    """Horizontal runs of set glyph pixels, (x0, y0, x1, y1)."""
    scale = max(1, int(round(float(size) / 7.0)))
    advance = 6 * scale
    line_h = line_height or max(8, int(round(float(size) * 1.25)))
    runs = []
    cy = float(y)
    for line in wrapped_lines(text, size, max_width):
        cx = float(x)
        for char in line:
            bits = glyph(char)
            for row in range(7):
                column = 0
                while column < 5:
                    if not (bits[column] >> row) & 1:
                        column += 1
                        continue
                    start = column
                    while column < 5 and (bits[column] >> row) & 1:
                        column += 1
                    runs.append((cx + start * scale, cy + row * scale,
                                 cx + column * scale, cy + row * scale))
            cx += advance
        cy += line_h
    return runs
