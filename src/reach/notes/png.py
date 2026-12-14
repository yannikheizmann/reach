"""Minimal PNG writing and reading for the image and Supernote adapters.

Only the pieces reach needs: an 8-bit RGB image, a `tEXt` chunk that
carries the round-trip payload, and the visible rasterization of
strokes and shapes. No external image library is required.
"""
import os
import struct
import zlib

from . import roundtrip
from ._draw import arrow_head_strokes, outline


def rgb(value):
    if not (isinstance(value, str) and value.startswith("#")
            and len(value) == 7):
        return (30, 30, 30)
    try:
        return tuple(int(value[i:i + 2], 16) for i in (1, 3, 5))
    except ValueError:
        return (30, 30, 30)


from ._font import FONT5X7, FONT_FIRST, glyph, text_width


def draw_text(pixels, w, h, x, y, text, size, colour,
              max_width=None, line_height=None):
    scale = max(1, int(round(float(size) / 7.0)))
    advance = 6 * scale
    line_h = line_height or max(8, int(round(float(size) * 1.25)))
    cx, cy = float(x), float(y)
    for paragraph in str(text).split("\n"):
        if max_width:
            words, line = paragraph.split(), ""
            paragraphs = []
            for word in words:
                candidate = (line + " " + word).strip()
                if line and len(candidate) * advance > max_width:
                    paragraphs.append(line)
                    line = word
                else:
                    line = candidate
            paragraphs.append(line)
        else:
            paragraphs = [paragraph]
        for line in paragraphs:
            for char in line:
                bits = glyph(char)
                for column, value in enumerate(bits):
                    for row in range(7):
                        if not (value >> row) & 1:
                            continue
                        for dy in range(scale):
                            for dx in range(scale):
                                px = int(round(cx)) + column * scale + dx
                                py = int(round(cy)) + row * scale + dy
                                if 0 <= px < w and 0 <= py < h:
                                    i = (py * w + px) * 3
                                    pixels[i:i + 3] = bytes(colour)
                cx += advance
            cy += line_h
            cx = float(x)
    return cy


def fill_rect(pixels, w, h, x, y, width, height, colour):
    x, y = int(round(x)), int(round(y))
    width, height = int(round(width)), int(round(height))
    for yy in range(max(0, y), min(h, y + height)):
        start = max(0, x)
        end = min(w, x + width)
        if end <= start:
            continue
        i = (yy * w + start) * 3
        pixels[i:i + (end - start) * 3] = bytes(colour) * (end - start)


def load_png(path):
    """(width, height, RGB bytes) of an 8-bit non-interlaced PNG."""
    with open(path, "rb") as handle:
        data = handle.read()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        return None
    pos, width = 8, 0
    height = depth = colour_type = interlace = None
    idat = bytearray()
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        tag = data[pos + 4:pos + 8]
        body = data[pos + 8:pos + 8 + length]
        pos += 12 + length
        if tag == b"IHDR":
            width, height, depth, colour_type, _comp, _filt, interlace = \
                struct.unpack(">IIBBBBB", body)
        elif tag == b"IDAT":
            idat += body
        elif tag == b"IEND":
            break
    if depth != 8 or interlace != 0 or colour_type not in (2, 6):
        return None
    channels = 3 if colour_type == 2 else 4
    raw = zlib.decompress(bytes(idat))
    stride = width * channels
    previous = bytearray(stride)
    out = bytearray(width * height * 3)
    offset = 0
    for row in range(height):
        filter_type = raw[offset]
        offset += 1
        scan = bytearray(raw[offset:offset + stride])
        offset += stride
        for i in range(stride):
            left = scan[i - channels] if i >= channels else 0
            up = previous[i]
            upleft = previous[i - channels] if i >= channels else 0
            if filter_type == 1:
                scan[i] = (scan[i] + left) & 0xFF
            elif filter_type == 2:
                scan[i] = (scan[i] + up) & 0xFF
            elif filter_type == 3:
                scan[i] = (scan[i] + ((left + up) >> 1)) & 0xFF
            elif filter_type == 4:
                p = left + up - upleft
                pa, pb, pc = abs(p - left), abs(p - up), abs(p - upleft)
                predictor = left if pa <= pb and pa <= pc else (
                    up if pb <= pc else upleft)
                scan[i] = (scan[i] + predictor) & 0xFF
        for x in range(width):
            src = x * channels
            dst = (row * width + x) * 3
            if channels == 3:
                out[dst:dst + 3] = scan[src:src + 3]
            else:
                alpha = scan[src + 3]
                for c in range(3):
                    out[dst + c] = (scan[src + c] * alpha +
                                    255 * (255 - alpha)) // 255
        previous = scan
    return width, height, bytes(out)


def draw_png(pixels, w, h, x, y, width, height, path):
    image = load_png(path)
    if image is None:
        return False
    iw, ih, data = image
    x, y = float(x), float(y)
    width, height = max(1.0, float(width)), max(1.0, float(height))
    for dy in range(max(0, int(y)), min(h, int(y + height))):
        sy = min(ih - 1, max(0, int((dy - y) / height * ih)))
        for dx in range(max(0, int(x)), min(w, int(x + width))):
            sx = min(iw - 1, max(0, int((dx - x) / width * iw)))
            src = (sy * iw + sx) * 3
            dst = (dy * w + dx) * 3
            pixels[dst:dst + 3] = data[src:src + 3]
    return True


def _dot(pixels, w, h, x, y, r, colour):
    for yy in range(y - r, y + r + 1):
        if yy < 0 or yy >= h:
            continue
        for xx in range(x - r, x + r + 1):
            if xx < 0 or xx >= w:
                continue
            if (xx - x) ** 2 + (yy - y) ** 2 > r * r + r:
                continue
            i = (yy * w + xx) * 3
            pixels[i:i + 3] = bytes(colour)


def line(pixels, w, h, x0, y0, x1, y1, colour, width):
    x0, y0 = int(round(x0)), int(round(y0))
    x1, y1 = int(round(x1)), int(round(y1))
    dx, dy = abs(x1 - x0), abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx - dy
    r = max(0, width // 2)
    while True:
        _dot(pixels, w, h, x0, y0, r, colour)
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * err
        if e2 > -dy:
            err -= dy
            x0 += sx
        if e2 < dx:
            err += dx
            y0 += sy


def _rect(pixels, w, h, x, y, width, height, colour, stroke):
    line(pixels, w, h, x, y, x + width, y, colour, stroke)
    line(pixels, w, h, x + width, y, x + width, y + height,
         colour, stroke)
    line(pixels, w, h, x + width, y + height, x, y + height,
         colour, stroke)
    line(pixels, w, h, x, y + height, x, y, colour, stroke)


def render_page(page, cap=4000, base_dir=None):
    """(w, h, pixels, scale) of a page's visible elements.

    Strokes and shapes draw as lines; text uses a public-domain 5x7
    font; images are decoded when a base directory is given; notes,
    frames and media draw as a box and a label. A PNG or a device image
    therefore shows every canonical element, not only ink.
    """
    width = int(round(float(page["page"]["width"])))
    height = int(round(float(page["page"]["height"])))
    scale = min(1.0, float(cap) / max(1, width, height))
    w = max(1, int(round(width * scale)))
    h = max(1, int(round(height * scale)))
    pixels = bytearray(b"\xff" * (w * h * 3))
    background = page.get("background") or {}
    if background.get("type") == "image" and base_dir and \
            background.get("file"):
        draw_png(pixels, w, h, 0, 0, w, h,
                 os.path.join(base_dir, background["file"]))
    for e in page.get("elements") or []:
        kind = e.get("type")
        colour = rgb(e.get("strokeColor"))
        stroke = max(1, int(round(float(e.get("strokeWidth") or 1.0)
                                  * scale)))
        if kind in ("text", "note"):
            x = float(e.get("x") or 0) * scale
            y = float(e.get("y") or 0) * scale
            width_e = float(e.get("width") or 240) * scale
            height_e = float(e.get("height") or 32) * scale
            if kind == "note":
                fill_rect(pixels, w, h, x, y, width_e, height_e,
                          rgb(e.get("backgroundColor")))
                _rect(pixels, w, h, x, y, width_e, height_e, colour,
                      stroke)
            text = e.get("text")
            if text is None:
                text = "".join(span.get("text") or ""
                               for span in e.get("spans") or [])
            draw_text(pixels, w, h, x + 2 * scale, y + 2 * scale,
                      text or "", float(e.get("fontSize") or 16) * scale,
                      colour, max_width=int(max(8, width_e - 4 * scale)))
            continue
        if kind == "image":
            path = os.path.join(base_dir or "", e.get("file") or "")
            x = float(e.get("x") or 0) * scale
            y = float(e.get("y") or 0) * scale
            width_e = float(e.get("width") or 1) * scale
            height_e = float(e.get("height") or 1) * scale
            if not (base_dir and e.get("file") and
                    draw_png(pixels, w, h, x, y, width_e, height_e, path)):
                _rect(pixels, w, h, x, y, width_e, height_e, colour,
                      stroke)
                draw_text(pixels, w, h, x + 2, y + 2, "image",
                          max(8.0, 10 * scale), colour)
            continue
        if kind in ("audio", "video", "file"):
            x = float(e.get("x") or 0) * scale
            y = float(e.get("y") or 0) * scale
            width_e = float(e.get("width") or 80) * scale
            height_e = float(e.get("height") or 36) * scale
            _rect(pixels, w, h, x, y, width_e, height_e, colour, stroke)
            label = "%s %s" % (kind, os.path.basename(
                e.get("file") or ""))
            draw_text(pixels, w, h, x + 2, y + 2, label,
                      max(7.0, 9 * scale), colour,
                      max_width=int(max(8, width_e - 4)))
            continue
        if kind == "frame":
            x = float(e.get("x") or 0) * scale
            y = float(e.get("y") or 0) * scale
            width_e = float(e.get("width") or 1) * scale
            height_e = float(e.get("height") or 1) * scale
            _rect(pixels, w, h, x, y, width_e, height_e, colour, stroke)
            if e.get("label"):
                draw_text(pixels, w, h, x + 2, y + 2, e["label"],
                          max(8.0, 10 * scale), colour,
                          max_width=int(max(8, width_e - 4)))
            continue
        pts = outline(e)
        if len(pts) < 2:
            continue
        for a, b in zip(pts, pts[1:]):
            line(pixels, w, h, a[0] * scale, a[1] * scale,
                 b[0] * scale, b[1] * scale, colour, stroke)
        if kind == "arrow":
            for head in arrow_head_strokes(pts, e.get("strokeWidth")):
                for a, b in zip(head, head[1:]):
                    line(pixels, w, h, a[0] * scale, a[1] * scale,
                         b[0] * scale, b[1] * scale, colour, stroke)
    return w, h, pixels, scale


def _chunk(tag, data):
    return (struct.pack(">I", len(data)) + tag + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))


def png_bytes(w, h, pixels, payload=None):
    raw = b"".join(b"\x00" + bytes(pixels[y * w * 3:(y + 1) * w * 3])
                   for y in range(h))
    out = b"\x89PNG\r\n\x1a\n"
    out += _chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2,
                                       0, 0, 0))
    out += _chunk(b"IDAT", zlib.compress(raw, 6))
    if payload:
        out += _chunk(b"tEXt", b"reach-roundtrip\x00"
                      + payload.encode("ascii"))
    out += _chunk(b"IEND", b"")
    return out


def png_payload(raw):
    if not raw.startswith(b"\x89PNG\r\n\x1a\n"):
        return None
    i = 8
    while i + 8 <= len(raw):
        n = struct.unpack(">I", raw[i:i + 4])[0]
        tag = raw[i + 4:i + 8]
        data = raw[i + 8:i + 8 + n]
        i += 12 + n
        if tag == b"tEXt" and data.startswith(b"reach-roundtrip\x00"):
            return roundtrip.decode(data.split(b"\x00", 1)[1])
        if tag == b"IEND":
            break
    return None


__all__ = ["rgb", "line", "render_page", "png_bytes", "png_payload"]
