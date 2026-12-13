"""Build tests/fixtures/ntb/note.ntb by hand with reach's FlatBuffers
builder: a noteBundle whose op log adds one pen stroke (f16 Bézier
chain) and carries an op type reach does not read."""
import io
import os
import struct
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "src"))

from reach.notes import flatbuf  # noqa: E402


def half(v):
    return struct.pack("<e", v)


def point_blob():
    out = b"\x00" + struct.pack("<H", 2) + b"\x03" + struct.pack("<I", 0)
    out += half(1.0) + half(1.0) + b"\xff" + struct.pack("<H", 0)
    for x, y in ((10.0, 0.0), (20.0, 0.0), (30.0, 0.0)):
        out += half(x) + half(y)
    out += half(1.0) + half(1.0) + b"\xff" + struct.pack("<H", 0)
    return out


def main():
    os.makedirs(os.path.join(HERE, "ntb"), exist_ok=True)
    blob = flatbuf.bytes_obj(point_blob())
    stroke = flatbuf.table_obj(f1=("s8", struct.pack("<ff", 100.0, 100.0)),
                           f4=("u8", 0),
                           f7=("s4", bytes([0, 0, 0, 255])),
                           f8=("f32", 2.0),
                           f9=("ref", blob))
    add = flatbuf.table_obj(f4=("u8", 15), f5=("ref", stroke))
    odd = flatbuf.table_obj(f4=("u8", 9))
    ops = flatbuf.vector_obj([add, odd])
    root = flatbuf.table_obj(f6=("ref", ops))
    buf = flatbuf.build([ops, add, odd, stroke, blob], root)
    path = os.path.join(HERE, "ntb", "note.ntb")
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("version", "1")
        z.writestr("noteBundle", buf)
        z.writestr("manifest.json", '{"appVersion": "16.5.3"}')
    print("wrote", path)


if __name__ == "__main__":
    main()
