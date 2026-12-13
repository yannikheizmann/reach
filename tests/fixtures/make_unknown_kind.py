"""Build tests/fixtures/unknown-kind.goodnotes.

A hand-built archive (not written by reach) with one page whose only
object is of a kind reach has no branch for. It proves the reader
keeps what it does not model, counts it, and reports it, instead of
letting it vanish.

    python3 tests/fixtures/make_unknown_kind.py
"""
import os
import struct
import zipfile

PAGE = "99999999-9999-4999-8999-999999999999"
LAYER = "88888888-8888-4888-8888-888888888888"


def vint(n):
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        out.append(b | (0x80 if n else 0))
        if not n:
            return bytes(out)


def fvar(no, n):
    return vint((no << 3) | 0) + vint(n)


def fbytes(no, data):
    if isinstance(data, str):
        data = data.encode()
    return vint((no << 3) | 2) + vint(len(data)) + data


def ffloat(no, x):
    return vint((no << 3) | 5) + struct.pack("<f", x)


def record(data):
    return vint(len(data)) + data


versioned = lambda s: fbytes(1, s) + fbytes(2, fvar(1, 1))
event = fbytes(54, fbytes(2, PAGE) + fbytes(3, versioned(LAYER))
               + fbytes(4, versioned(b"01")))
canvas = fvar(1, 900) + fvar(2, 700)
events = (record(event)
          + record(fbytes(1, LAYER) + fbytes(2, fbytes(8, canvas))))

# one object: header (id, version, sequence) and a body under an
# unused kind number
header = (fbytes(1, "aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa")
          + fbytes(2, fvar(1, 1) + fvar(2, 0))
          + fvar(9, 1) + fvar(16, 24))
page_records = (record(header)
                + record(fbytes(99, fbytes(1, b"mystery")
                                + ffloat(2, 12.5))))

index = record(fbytes(1, PAGE))

path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "unknown-kind.goodnotes")
with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("index.notes.pb", index)
    z.writestr("index.events.pb", events)
    z.writestr("notes/" + PAGE, page_records)
    z.writestr("document.info.pb", b"")
print("wrote", path)
