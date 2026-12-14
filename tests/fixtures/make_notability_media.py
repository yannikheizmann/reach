"""Author the synthetic Notability media fixture.

The file is written by reach's classic Notability writer, not by the
app: one flow paragraph, a text box, an image, a sticky note, an audio
file and a PDF page background. It exercises every object the reader
now maps without shipping a third-party note.
"""
import os
import shutil
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..",
                                "src"))

from reach import notes  # noqa: E402
from reach.notes import model  # noqa: E402


def build():
    doc = model.new_document("Notability Media")
    page = doc["pages"][0]
    page["page"] = {"width": 612, "height": 792}
    page["layout"] = "flow"
    page["blocks"] = [
        {"id": "flow", "type": "paragraph",
         "spans": [{"text": "typed flow text"}]}]
    page["elements"] = [
        {"id": "box", "type": "text", "x": 40, "y": 300,
         "width": 220, "height": 40, "angle": 0,
         "strokeColor": "#123456", "backgroundColor": "transparent",
         "text": "a text box", "fontSize": 18, "opacity": 100},
        {"id": "img", "type": "image", "x": 40, "y": 120,
         "width": 120, "height": 80, "angle": 0, "opacity": 100,
         "file": "photo.png"},
        {"id": "sticky", "type": "note", "x": 40, "y": 400,
         "width": 120, "height": 80, "angle": 0,
         "strokeColor": "#1e1e1e", "backgroundColor": "#fff48e",
         "strokeWidth": 1, "opacity": 100, "text": ""},
        {"id": "voice", "type": "audio", "x": 40, "y": 500,
         "width": 120, "height": 30, "angle": 0, "opacity": 100,
         "file": "voice.m4a"},
        {"id": "ink", "type": "freedraw", "x": 0, "y": 0,
         "width": 0, "height": 0, "angle": 0,
         "strokeColor": "#c0392b", "backgroundColor": "transparent",
         "strokeWidth": 2, "opacity": 100,
         "points": [[200, 100], [260, 160], [320, 120]]}]
    page["background"] = {"type": "pdf", "file": "paper.pdf", "page": 1}
    return model.validate(doc)


if __name__ == "__main__":
    here = os.path.dirname(__file__)
    target_dir = os.path.join(here, "notability")
    os.makedirs(target_dir, exist_ok=True)
    for name in ("photo.png", "paper.pdf"):
        shutil.copyfile(os.path.join(here, name),
                        os.path.join(target_dir, name))
    with open(os.path.join(target_dir, "voice.m4a"), "wb") as handle:
        handle.write(b"reach audio fixture")
    target = os.path.join(target_dir, "media.note")
    notes.registry.by_name("notability").write(build(), target)
    print("wrote %s" % target)
