"""Build tests/fixtures/boox/note.note by hand.

A single-note Onyx Boox archive: note_info (title, page order, page
size), a #points member with big-endian records, and a nested shape
zip with the protobuf stroke metadata. Not produced by the device.
"""
import io
import json
import os
import struct
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "11111111-1111-4111-8111-111111111111"
SHAPE1 = "aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa"
SHAPE2 = "bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb"
SHAPE3 = "cccccccc-cccc-4ccc-8ccc-cccccccccccc"


def varint(n):
    n &= (1 << 64) - 1
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        out.append(b | (0x80 if n else 0))
        if not n:
            return bytes(out)


def fld(field, wire):
    return varint(field << 3 | wire)


def pb_str(field, text):
    b = text.encode()
    return fld(field, 2) + varint(len(b)) + b


def pb_var(field, value):
    return fld(field, 0) + varint(value)


def pb_f32(field, value):
    return fld(field, 5) + struct.pack("<f", value)


def pb_msg(field, payload):
    return fld(field, 2) + varint(len(payload)) + payload


def points_blob():
    records = []
    # stroke 1: three points, ballpoint
    pts1 = b""
    for x, y, p, t in ((10.0, 10.0, 2048, 0), (40.0, 50.0, 3000, 16),
                       (70.0, 30.0, 1000, 32)):
        pts1 += struct.pack(">ffBBHI", x, y, 0, 0, p, t)
    # stroke 2: two points, highlighter
    pts2 = b""
    for x, y, p, t in ((20.0, 60.0, 4095, 0), (120.0, 70.0, 4095, 16)):
        pts2 += struct.pack(">ffBBHI", x, y, 0, 0, p, t)
    # stroke 3: a pen type reach has no family for
    pts3 = b""
    for x, y, p, t in ((200.0, 60.0, 2000, 0), (260.0, 80.0, 2000, 16)):
        pts3 += struct.pack(">ffBBHI", x, y, 0, 0, p, t)
    header = struct.pack(">I", 1) + PAGE.encode().ljust(36) \
        + b"D".ljust(36)
    body = bytearray(header)
    entries = []
    for uuid, pts in ((SHAPE1, pts1), (SHAPE2, pts2), (SHAPE3, pts3)):
        offset = len(body)
        chunk = b"\x00\x00\x00\x00" + pts
        body += chunk
        entries.append((uuid, offset, len(chunk)))
    index_start = len(body)
    for uuid, offset, size in entries:
        body += uuid.encode() + struct.pack(">II", offset, size)
    body += struct.pack(">I", index_start)
    return bytes(body)


def shape_zip():
    def stroke(uuid, colour, thickness, pen, text=None):
        msg = pb_str(1, uuid) + pb_var(4, colour) + pb_f32(5, thickness) \
            + pb_var(12, pen)
        if text:
            msg += pb_str(10, text)
        return msg
    inner = pb_msg(1, stroke(SHAPE1, 0xFF000000, 2.0, 2)) \
        + pb_msg(1, stroke(SHAPE2, 0x65FFFF00, 15.9375, 15)) \
        + pb_msg(1, stroke(SHAPE3, 0xFF0000FF, 3.0, 99))
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("shapes.pb", inner)
    return buf.getvalue()


def main():
    out = os.path.join(HERE, "boox")
    os.makedirs(out, exist_ok=True)
    meta = pb_str(1, "note-1") + pb_str(6, "Boox lecture")
    meta += pb_str(20, json.dumps([PAGE]))
    meta += pb_f32(22, 1860.0) + pb_f32(23, 2480.0)
    info = pb_msg(1, meta)
    path = os.path.join(out, "note.note")
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("note-1/note/pb/note_info", info)
        z.writestr("note-1/pageModel/pb/" + PAGE, pb_str(1, PAGE))
        z.writestr("note-1/point/" + PAGE + "/" + PAGE
                   + "#dead#points", points_blob())
        z.writestr("note-1/shape/" + PAGE + "#shape#1.zip", shape_zip())
        z.writestr("note-1/resource/pb/cover#1", b"image bytes")
    print("wrote", path)


if __name__ == "__main__":
    main()
