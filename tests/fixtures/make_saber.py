"""Build tests/fixtures/saber/page.sbn2 by hand (BSON subset).

One page with a pressure fountain-pen stroke, a translucent
highlighter and Quill text. Not produced by the app.
"""
import os
import struct

HERE = os.path.dirname(os.path.abspath(__file__))


def i32(v):
    v &= 0xFFFFFFFF
    return v - (1 << 32) if v >= (1 << 31) else v


def bson(doc):
    body = b""
    for k, v in doc.items():
        key = k.encode() + b"\x00"
        if isinstance(v, bool):
            body += b"\x08" + key + (b"\x01" if v else b"\x00")
        elif isinstance(v, int):
            body += b"\x10" + key + struct.pack("<i", i32(v))
        elif isinstance(v, float):
            body += b"\x01" + key + struct.pack("<d", v)
        elif isinstance(v, str):
            b = v.encode()
            body += b"\x02" + key + struct.pack("<i", len(b) + 1) + b \
                + b"\x00"
        elif isinstance(v, bytes):
            body += b"\x05" + key + struct.pack("<i", len(v) + 1) \
                + b"\x00" + v
        elif isinstance(v, dict):
            body += b"\x03" + key + bson(v)
        elif isinstance(v, list):
            body += b"\x04" + key + bson(
                {str(i): x for i, x in enumerate(v)})
        elif v is None:
            body += b"\x0a" + key
    out = body + b"\x00"
    return struct.pack("<i", len(out) + 4) + out


def main():
    os.makedirs(os.path.join(HERE, "saber"), exist_ok=True)
    pen = struct.pack("<fffffffff", 10, 10, 0.2, 40, 50, 0.8, 70, 30, 0.5)
    marker = struct.pack("<ffff", 20, 60, 120, 70)
    doc = {"v": 19, "z": [{"w": 1000, "h": 1400, "s": [
        {"ty": "fountainPen", "pe": True,
         "c": (255 << 24) | (255 << 16), "s": 5, "i": 0, "p": pen},
        {"ty": "Highlighter", "pe": False,
         "c": (101 << 24) | (255 << 16) | (255 << 8), "s": 50, "i": 0,
         "p": marker}],
        "q": {"ops": [{"insert": "Stability\n"}, {"insert": "a line\n"}]}}]}
    path = os.path.join(HERE, "saber", "page.sbn2")
    open(path, "wb").write(bson(doc))
    print("wrote", path)


if __name__ == "__main__":
    main()
