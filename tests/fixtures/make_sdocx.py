"""Build tests/fixtures/sdocx/note.sdocx by hand.

A one-page Samsung Notes archive: page header ending at a declared
offset, one layer, one framed stroke object (object base frame +
stroke frame) with two uncompressed events, a colour and a pen size.
Not produced by the app; follows the format notes of the public
MIT reference (sdocx2pdf).
"""
import os
import struct
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE_END = b"Page for SAMSUNG S-Pen SDK"


def u16(v):
    return struct.pack("<H", v)


def u32(v):
    return struct.pack("<I", v)


def i64(v):
    return struct.pack("<q", v)


def f32(v):
    return struct.pack("<f", v)


def f64(v):
    return struct.pack("<d", v)


def bf(v=0):
    if v == 0:
        return b"\x00"
    n = (v.bit_length() + 7) // 8
    return bytes([n]) + v.to_bytes(n, "little")


def s16(text):
    raw = text.encode("utf-16-le")
    return u16(len(raw) // 2) + raw


def s8(text):
    raw = text.encode()
    return u16(len(raw)) + raw


def base_frame():
    fixed = u32(1) + s8("uuid-base") + i64(0)
    fixed += f64(0) + f64(0) + f64(20) + f64(20)
    fixed += u32(0) + bytes([0])
    block = u32(0) + bf() + bf()
    payload = u16(0) + block + fixed
    return u32(len(payload) + 4) + payload


def stroke_frame():
    fixed = u16(2)
    for x, y in ((10.0, 10.0), (40.0, 50.0)):
        fixed += f64(x) + f64(y)
    fixed += f32(0.5) + f32(0.8)
    fixed += u32(0) + u32(16)
    fixed += u16(2)          # S-Pen
    flags = bf((1 << 2) | (1 << 3))
    flex_offset = len(u16(1)) + 4 + len(bf()) + len(flags) + len(fixed)
    flex = bytes([0, 0, 255, 255]) + f32(4.0)     # BGRA red, pen size
    block = u32(flex_offset) + bf() + flags
    payload = u16(1) + block + fixed + flex
    return u32(len(payload) + 4) + payload


def object_bytes():
    payload = base_frame() + stroke_frame()
    return bytes([1]) + u16(0) + u32(len(payload) + 32) + payload \
        + b"\x00" * 32


def text_object():
    payload = b"text payload"
    return bytes([2]) + u16(0) + u32(len(payload) + 32) + payload \
        + b"\x00" * 32


def layer_bytes(objects):
    header = u32(0) + bf() + bf() + u32(1)     # flex 0, no fields, id
    frame = u32(len(header) + 4) + header
    return frame + u32(2) + objects + text_object() + b"\x00" * 32


def page_bytes():
    header = u32(0) + u32(0) + bf() + bf()
    header += u32(0) + u32(1404) + u32(1872) + u32(0) + u32(0)
    header += s16("page-uuid") + i64(0) + u32(1) + u32(1)
    page_end = len(header)
    header = u32(page_end) + header[4:]
    body = layer_bytes(object_bytes())
    tail = u16(1) + u16(0) + body + b"\x00" * 32 + PAGE_END
    return header + tail


def main():
    out = os.path.join(HERE, "sdocx")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "note.sdocx")
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("page-uuid.page", page_bytes())
        z.writestr("note.note", b"")
        z.writestr("end_tag.bin", b"Document for S-Pen SDK")
    print("wrote", path)


if __name__ == "__main__":
    main()
