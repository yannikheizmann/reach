"""Minimal PNG writing and reading for the image and Supernote adapters.

Only the pieces reach needs: an 8-bit RGB image, a `tEXt` chunk that
carries the round-trip payload, and the visible rasterization of
strokes and shapes. No external image library is required.
"""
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


def render_page(page, cap=4000):
    """(w, h, pixels, scale) of a page's visible strokes and shapes."""
    width = int(round(float(page["page"]["width"])))
    height = int(round(float(page["page"]["height"])))
    scale = min(1.0, float(cap) / max(1, width, height))
    w = max(1, int(round(width * scale)))
    h = max(1, int(round(height * scale)))
    pixels = bytearray(b"\xff" * (w * h * 3))
    for e in page["elements"]:
        pts = outline(e)
        if len(pts) < 2:
            continue
        colour = rgb(e.get("strokeColor"))
        stroke = max(1, int(round(float(e.get("strokeWidth") or 1.0)
                                  * scale)))
        for a, b in zip(pts, pts[1:]):
            line(pixels, w, h, a[0] * scale, a[1] * scale,
                 b[0] * scale, b[1] * scale, colour, stroke)
        if e["type"] == "arrow":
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
