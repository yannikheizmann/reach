"""Author the synthetic Noteful fixture used by the adapter tests.

The file is written by reach's Noteful writer, not by the app: one
grid page with a red pen stroke and a yellow highlighter. It proves
the container, TLV and ink codecs and the page/paper mapping without
shipping a third-party notebook.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..",
                                "src"))

from reach import notes  # noqa: E402
from reach.notes import model  # noqa: E402


def document():
    doc = model.new_document("Noteful Ink")
    page = doc["pages"][0]
    page["page"] = {"width": 595.28, "height": 841.89}
    page["layout"] = "canvas"
    page["ruling"] = "grid"
    page["elements"] = [
        {"id": "pen", "type": "freedraw", "x": 0, "y": 0,
         "width": 0, "height": 0, "angle": 0,
         "strokeColor": "#c0392b", "backgroundColor": "transparent",
         "strokeWidth": 2.0, "opacity": 100,
         "points": [[80, 100], [160, 160], [240, 120], [320, 200]],
         "pressures": [0.2, 0.5, 0.7, 0.9]},
        {"id": "highlighter", "type": "freedraw", "x": 0, "y": 0,
         "width": 0, "height": 0, "angle": 0,
         "strokeColor": "#ffdd33", "backgroundColor": "transparent",
         "strokeWidth": 12.0, "opacity": 40,
         "points": [[80, 260], [360, 260]],
         "pen": {"kind": "highlighter", "highlighter": True}}]
    return model.validate(doc)


if __name__ == "__main__":
    target = os.path.join(os.path.dirname(__file__), "noteful",
                          "ink.noteful")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    notes.registry.by_name("noteful").write(document(), target)
    print("wrote %s" % target)
