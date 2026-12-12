"""One-off builder for tests/fixtures/foreign-lists.goodnotes.

Hand-builds the protobuf records and the zip, not using reach's
writer, so the fixture is a file the writer did not produce.
"""
import struct
import zipfile

PAGE = "11111111-1111-4111-8111-111111111111"
LAYER = "22222222-2222-4222-8222-222222222222"
BOXES = [
    ("33333333-3333-4333-8333-333333333333", 60, 80,
     b"{\\rtf1\\ansi\\ansicpg1252{\\fonttbl\\f0\\fswiss\\fcharset0 Helvetica;}"
     b"{\\colortbl;\\red30\\green30\\blue30;}"
     b"{\\*\\listtable{\\list\\listtemplateid1{\\listlevel\\levelnfc23;}}}"
     b"{\\*\\listoverridetable{\\listoverride\\listid1\\listoverridecount0\\ls1}}"
     b"\\pard\\qc\\ls1\\ilvl0\\f0\\fs36\\cf1 {\\listtext\t1.\t}1.\tcentered first\\par}"),
    ("44444444-4444-4444-8444-444444444444", 60, 160,
     b"{\\rtf1\\ansi\\ansicpg1252{\\fonttbl\\f0\\fswiss\\fcharset0 Helvetica;}"
     b"{\\colortbl;\\red30\\green30\\blue30;}"
     b"\\pard\\ql\\ls1\\ilvl0\\f0\\fs36\\cf1 "
     b"{\\listtext\t2.\t}2.\tleft {\\b second}\\par}"),
    ("55555555-5555-4555-8555-555555555555", 60, 240,
     b"{\\rtf1\\ansi\\ansicpg1252{\\fonttbl\\f0\\fswiss\\fcharset0 Helvetica;}"
     b"{\\colortbl;\\red30\\green30\\blue30;}"
     b"\\pard\\qr\\ls1\\ilvl0\\f0\\fs36\\cf1 "
     b"{\\listtext\t3.\t}3.\tright third\\par}"),
]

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

def point(x, y):
    return ffloat(1, x) + ffloat(2, y)

def record(data):
    return vint(len(data)) + data

versioned = lambda s: fbytes(1, s) + fbytes(2, fvar(1, 1))
event = fbytes(54, fbytes(2, PAGE) + fbytes(3, versioned(LAYER))
               + fbytes(4, versioned(b"01")))
canvas = fvar(1, 900) + fvar(2, 700)
events = record(event) + record(fbytes(1, LAYER) + fbytes(2, fbytes(8, canvas)))

page_records = b""
seq = 0
for oid, x, y, rtf in BOXES:
    seq += 1
    header = (fbytes(1, oid) + fbytes(2, fvar(1, 1) + fvar(2, 0))
              + fvar(9, seq) + fvar(16, 24))
    matrix = fbytes(1, point(x, y)) + fbytes(2, point(420, 60))
    body = fbytes(1, oid) + fbytes(2, matrix) + fbytes(6, rtf)
    page_records += record(header) + record(fbytes(8, body))

index = record(fbytes(1, PAGE))

path = __file__.replace("make_foreign_goodnotes.py",
                        "foreign-lists.goodnotes")
with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("index.notes.pb", index)
    z.writestr("index.events.pb", events)
    z.writestr("notes/" + PAGE, page_records)
    z.writestr("document.info.pb", b"")
print("wrote", path)
