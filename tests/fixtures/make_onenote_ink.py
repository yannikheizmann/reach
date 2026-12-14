"""Author the synthetic OneNote ink fixture used by the reader tests.

The section is written by reach's own MS-ONESTORE object-space builder,
not by the OneNote application. It contains one page with a four-point
stroke so the ink object graph, the path codec and the geometry
conversion are exercised without shipping a third-party sample.
"""
import os
import struct
import sys
import uuid

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..",
                                "src"))

from reach.notes import _onenote_store as store  # noqa: E402

PAGE_WIDTH = 0x14001C01
PAGE_HEIGHT = 0x14001C02
PAGE_CHILDREN = 0x24001C20
CACHED_TITLE = 0x1C001CF3

OFFSET_HORIZ = 0x14001C14
OFFSET_VERT = 0x14001C15
INK_DATA = 0x20003415
INK_STROKES = 0x24003416
INK_STROKE_PROPERTIES = 0x20003409
INK_PATH = 0x1C00340B
INK_DIMENSIONS = 0x1C00340A
INK_WIDTH = 0x1400340D
INK_HEIGHT = 0x1400340C
INK_COLOR = 0x1400340F
INK_TRANSPARENCY = 0x0C003414
INK_PEN_TIP = 0x0C003412

PAGE_NODE = 0x0006000B
PAGE_META = 0x00020030
INK_CONTAINER = 0x00060014
INK_DATA_NODE = 0x0002003B
INK_STROKE_NODE = 0x00020047
STROKE_PROPERTIES_NODE = 0x00120048

X_GUID = uuid.UUID("598a6a8f-52c0-4ba0-93af-af357411a561")
Y_GUID = uuid.UUID("b53f9f75-04e0-4498-a7ee-c30dbb5a9011")


def _uint(value):
    out = bytearray()
    while value > 0x7F:
        out.append(0x80 | (value & 0x7F))
        value >>= 7
    out.append(value)
    return bytes(out)


def _sint(value):
    return _uint((abs(value) << 1) | (1 if value < 0 else 0))


def _path(xs, ys):
    deltas = []
    for values in (xs, ys):
        previous = 0
        for value in values:
            deltas.append(value - previous)
            previous = value
    out = bytearray(_sint(len(deltas)))
    for value in deltas:
        out += _sint(value)
    return bytes(out)


def _dimensions():
    out = bytearray()
    for guid in (X_GUID, Y_GUID):
        out += guid.bytes_le
        out += struct.pack("<iiIf", -2147483648, 2147483647, 2, 1000.0)
    return bytes(out)


def build(path):
    section = store.Section(
        guid=uuid.UUID("2c0f0a55-4c61-4f0f-9e3a-2e3d6c1b7a10"))
    properties = section.add(
        STROKE_PROPERTIES_NODE,
        [(INK_DIMENSIONS, store.Data(_dimensions())),
         (INK_WIDTH, 60.0),
         (INK_HEIGHT, 60.0),
         (INK_COLOR, 0x000000FF),
         (INK_TRANSPARENCY, 0x00),
         (INK_PEN_TIP, 0x00)])
    stroke = section.add(
        INK_STROKE_NODE,
        [(INK_PATH, store.Data(_path(
            [10000, 12000, 14000, 16000],
            [20000, 21000, 22000, 23000]))),
         (INK_STROKE_PROPERTIES, store.Ref(properties))])
    data = section.add(INK_DATA_NODE, [(INK_STROKES, store.Refs([stroke]))])
    container = section.add(
        INK_CONTAINER,
        [(OFFSET_HORIZ, 0.0), (OFFSET_VERT, 0.0),
         (INK_DATA, store.Ref(data))])
    section.add(
        PAGE_NODE,
        [(PAGE_WIDTH, 20.0), (PAGE_HEIGHT, 22.0),
         (PAGE_CHILDREN, store.Refs([container]))])
    section.add(
        PAGE_META,
        [(CACHED_TITLE, store.Data("Ink Page".encode("utf-16-le")))])
    section.write(path)


if __name__ == "__main__":
    target = os.path.join(os.path.dirname(__file__), "onenote", "ink.one")
    build(target)
    print("wrote %s" % target)
