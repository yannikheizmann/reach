"""Build tests/fixtures/uim/ink.uim by hand (RIFF UINK v3.1).

One InkData with two strokes: a black pen with a property-table
colour and size, and a highlighter brush with plain spline floats.
Not produced by the Wacom encoder.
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


def zigzag(v):
    return ((v << 1) ^ (v >> 63)) & ((1 << 64) - 1)


def tag(field, wire):
    return varint(field << 3 | wire)


def msg(field, payload):
    return tag(field, 2) + varint(len(payload)) + payload


def fld(field, wire, payload):
    return tag(field, wire) + payload


def packed_floats(field, values):
    return msg(field, struct.pack("<%df" % len(values), *values))


def main():
    out = os.path.join(HERE, "uim")
    os.makedirs(out, exist_ok=True)
    # property table: colour (R in the high byte, zigzag) + size
    colour = zigzag(0x1E1E1EFF)
    prop = fld(1, 0, varint(colour)) + fld(2, 5,
                                            struct.pack("<f", 2.0))
    # stroke 1: black pen, plain spline, property table index 1
    spline1 = packed_floats(1, [10.0, 40.0, 70.0]) \
        + packed_floats(2, [10.0, 50.0, 30.0])
    stroke1 = msg(3, b"S" * 16) + fld(2, 0, varint(0)) \
        + msg(5, spline1) + fld(7, 0, varint(1))
    # stroke 2: highlighter brush, plain spline, inline rgba
    spline2 = packed_floats(1, [20.0, 120.0]) \
        + packed_floats(2, [60.0, 70.0]) \
        + msg(4, varint(255) + varint(255)) \
        + msg(5, varint(247) + varint(247)) \
        + msg(6, varint(0) + varint(0)) \
        + msg(7, varint(160) + varint(160)) \
        + packed_floats(8, [12.0, 12.0])
    brushes = ["inkterop://brush/highlighter"]
    stroke2 = msg(3, b"H" * 16) + msg(5, spline2) + fld(9, 0, varint(1))
    ink = msg(1, stroke1) + msg(1, stroke2) + msg(6, prop)
    for i, b in enumerate(brushes, 1):
        ink += msg(4, b.encode())
    head = bytes([3, 1, 0, 0]) \
        + bytes([3, 1, 0, 1, 0, 0, 0, 0])
    def chunk(cid, payload):
        return cid + struct.pack("<I", len(payload)) + payload \
            + (b"\x00" if len(payload) % 2 else b"")
    body = chunk(b"HEAD", head) + chunk(b"INKD", ink)
    riff = b"RIFF" + struct.pack("<I", len(body) + 4) + b"UINK" + body
    path = os.path.join(out, "ink.uim")
    open(path, "wb").write(riff)
    print("wrote", path)


if __name__ == "__main__":
    main()
