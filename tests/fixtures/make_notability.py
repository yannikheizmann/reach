"""Build tests/fixtures/notability/archive.note by hand.

A classic Notability archive: a zip with Session.plist, an
NSKeyedArchiver plist holding the stroke arrays. Two strokes (black
pen, translucent yellow highlighter) and a fractional-width blob.
Not produced by the app.
"""
import os
import plistlib
import struct
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out = os.path.join(HERE, "notability")
    os.makedirs(out, exist_ok=True)
    pts = [10.0, 10.0, 40.0, 50.0, 10.0, 80.0, 90.0, 90.0]
    obj = {"numcurves": 2,
           "numpoints": 4,
           "curvesnumpoints": struct.pack("<2i", 2, 2),
           "curvespoints": struct.pack("<8f", *pts),
           "curveswidth": struct.pack("<2f", 3.0, 2.0),
           "curvescolors": bytes([0, 0, 0, 255, 255, 255, 0, 100]),
           "curvesfractionalwidths": b"\x00" * 8,
           "numfractionalwidths": 2}
    plist = {"$archiver": "GLKeyedArchiver", "$version": 100000,
             "$objects": [obj], "$top": {"root": 0}}
    raw = plistlib.dumps(plist, fmt=plistlib.FMT_BINARY)
    path = os.path.join(out, "archive.note")
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("Lecture/Session.plist", raw)
        z.writestr("Lecture/metadata.plist",
                   plistlib.dumps({"title": "Lecture"},
                                  fmt=plistlib.FMT_BINARY))
    print("wrote", path)


if __name__ == "__main__":
    main()
