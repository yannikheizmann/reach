"""Build tests/fixtures/remarkable/ : a v6 .rm page and a notebook.

Written by hand from the public v6 block layout (rmscene's MIT work
and Inkterop's notes), not by the app: a SceneInfo block with a paper
size, one line block with three points (stored widths, so no width
laws are guessed), and a typed-text block. The notebook folder adds
`.content` (page order, template) and `.metadata` (visible name).

    python3 tests/fixtures/make_remarkable.py
"""
import json
import os
import struct
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..",
                                "src"))

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "remarkable")
HEADER = b"reMarkable .lines file, version=6          "
PAGE = "11111111-1111-4111-8111-111111111111"


def varuint(n):
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        out.append(b | (0x80 if n else 0))
        if not n:
            return bytes(out)


def tag(index, kind):
    return varuint(index << 4 | kind)


def subblock(payload):
    return tag(0, 0xC) + struct.pack("<I", len(payload)) + payload


def block(kind, minv, cur, payload):
    return struct.pack("<I", len(payload)) + bytes([0, minv, cur, kind]) \
        + payload


def crdt(part1, part2):
    return bytes([part1]) + varuint(part2)


def scene_info(width, height):
    payload = tag(5, 0xC) + struct.pack("<I", 8) \
        + struct.pack("<II", width, height)
    return block(0x0D, 0, 1, payload)


def line_block(tool, colour, points, rgba=None):
    payload = tag(1, 0xF) + crdt(0, 1)
    payload += tag(2, 0xF) + crdt(1, 2)
    payload += tag(3, 0xF) + crdt(0, 0)
    payload += tag(4, 0xF) + crdt(0, 0)
    payload += tag(5, 0x4) + struct.pack("<I", 0)
    inner = bytes([0x03])
    inner += tag(1, 0x4) + struct.pack("<I", tool)
    inner += tag(2, 0x4) + struct.pack("<I", colour)
    inner += tag(3, 0x8) + struct.pack("<d", 2.0)
    inner += tag(4, 0x4) + struct.pack("<f", 0.0)
    pts = b"".join(struct.pack("<ffHHBB", x, y, 0, w, 0, p)
                   for x, y, w, p in points)
    inner += tag(5, 0xC) + struct.pack("<I", len(pts)) + pts
    inner += tag(6, 0xF) + crdt(0, 1)
    if rgba is not None:
        r, g, b, a = rgba
        # stored as a little-endian uint32 in BGRA byte order
        packed = (a << 24) | (r << 16) | (g << 8) | b
        inner += tag(8, 0x4) + struct.pack("<I", packed)
    payload += tag(6, 0xC) + struct.pack("<I", len(inner)) + inner
    return block(0x05, 2, 2, payload)


def page_bytes(paper=(1620, 2160)):
    out = HEADER
    out += scene_info(*paper)
    out += line_block(6, 0, [(100.0, 100.0, 8, 100),
                             (150.0, 140.0, 8, 120),
                             (200.0, 120.0, 8, 90)])
    out += line_block(4, 3, [(300.0, 200.0, 120, 60),
                             (420.0, 220.0, 120, 60)],
                      rgba=(255, 237, 117, 255))
    out += line_block(14, 7, [(10.0, 10.0, 8, 100),
                              (20.0, 20.0, 8, 100)])   # eraser: skipped
    # a valid root-text block (block type 0x07)
    from reach.notes.remarkable_adapter import _root_text_block
    out += _root_text_block("typed text", 50.0, 500.0, 300.0)
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "page.rm"), "wb").write(page_bytes())
    nb = os.path.join(OUT, "notebook")
    os.makedirs(nb, exist_ok=True)
    open(os.path.join(nb, PAGE + ".rm"), "wb").write(page_bytes())
    json.dump({"visibleName": "Lecture notes",
               "cPages": {"pages": [
                   {"id": PAGE, "template": {"value": "P Dots S"}}]}},
              open(os.path.join(nb, ".content"), "w"))
    json.dump({"visibleName": "Lecture notes", "type": "DocumentType"},
              open(os.path.join(nb, ".metadata"), "w"))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
