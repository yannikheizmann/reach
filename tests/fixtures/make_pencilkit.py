"""Build tests/fixtures/pencilkit/ink.pkdrawing by hand.

Magic, version, then a protobuf PencilKit drawing: one ink (black
pen), one stroke whose path has location and force per point and
width and opacity constant. Not produced by the framework.
"""
import os
import struct

HERE = os.path.dirname(os.path.abspath(__file__))


def varint(n):
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        out.append(b | (0x80 if n else 0))
        if not n:
            return bytes(out)


def tag(field, wire):
    return varint(field << 3 | wire)


def fld_var(field, v):
    return tag(field, 0) + varint(v)


def fld_bytes(field, b):
    return tag(field, 2) + varint(len(b)) + b


def fld_f32(field, x):
    return tag(field, 5) + struct.pack("<f", x)


def fld_f64(field, x):
    return tag(field, 1) + struct.pack("<d", x)


def main():
    out = os.path.join(HERE, "pencilkit")
    os.makedirs(out, exist_ok=True)
    ink = fld_bytes(1, fld_f32(1, 0.0) + fld_f32(2, 0.0)
                    + fld_f32(3, 0.0) + fld_f32(4, 1.0)) \
        + fld_bytes(2, b"com.apple.ink.pen")
    # per point: location (bit 0), force (bit 5); constant: width (2), opacity (8)
    per_mask = (1 << 0) | (1 << 5)
    const_mask = (1 << 2) | (1 << 8)
    points = b""
    for x, y, force in ((10.0, 10.0, 500), (40.0, 50.0, 800),
                        (70.0, 30.0, 300)):
        points += struct.pack("<ff", x, y) + struct.pack("<H", force)
    consts = struct.pack("<f", 2.4) + struct.pack("<H", 32767)
    path = fld_bytes(1, b"P" * 16) + fld_f64(2, 700000000.0) \
        + fld_var(3, 3) + fld_var(4, per_mask) + fld_var(5, const_mask) \
        + fld_bytes(6, consts) + fld_bytes(7, points)
    stroke = fld_bytes(1, b"S" * 16) + fld_var(4, 0) + fld_bytes(5, path) \
        + fld_bytes(6, struct.pack("<4f", 10, 10, 60, 40))
    top = fld_var(1, 0) + fld_bytes(4, ink) + fld_bytes(5, stroke)
    path_out = os.path.join(out, "ink.pkdrawing")
    open(path_out, "wb").write(b"wrd\xf0" + struct.pack("<H", 1) + top)
    print("wrote", path_out)


if __name__ == "__main__":
    main()
