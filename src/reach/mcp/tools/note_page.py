"""reach_note_page — a page's pixels for an agent that can see.

The image door: asks the reader's open tab to render one page
of a note (a pdf page, a photograph, or a scene) and answers
with the image itself, as the MCP's image content. The tab
renders, never the server: pdf.js and the canvas live in the
browser, which is also why a note has to be open in a served
project. Transcription is the text route; this is the eyes."""
import re
import time

from ..registry import register
from . import _notes, _shared
from .session import _bridge_call


@register(
    "reach_note_page",
    """Show a note's page as an image: the reader's open tab
renders the page (a PDF page, a photograph, or a scene) and
this returns it as an image content block for a model that can
see. Needs the project served with a viewer connected (the
reader's tab open). The transcription is reach_node's route;
this is the page's own hand.""",
    [("project", "string", "path to the project root (the folder "
      "containing _reach/, GOAL.md)", True),
     ("target", "string", "the note: its key, @handle, title, or "
      "path", True),
     ("page", "number", "the pdf page number (default 1)", False)])
def reach_note_page(project, target, page=None):
    root = _shared.resolve(project)
    g, _ = _shared.crawl(root)
    from .traverse import _find
    nid = _find(g, target)
    n = g.nodes[nid]
    if n.get("kind") != "note" or not n.get("noteType"):
        raise ValueError("not a note: %r" % target)
    page = max(1, int(page or 1))
    def ask():
        try:
            return _bridge_call("/~session/note-shot?id=%s&page=%d"
                                % (nid.replace("/", "%2F"), page))
        except ValueError as e:
            if "answered 404" in str(e):
                return None
            raise
    shot = ask()
    if not shot:
        # ask the reader's tab to render it, then wait a beat
        _bridge_call("/~session/note-request", {"id": nid,
                                                "page": page})
        for _ in range(6):
            time.sleep(1.0)
            shot = ask()
            if shot:
                break
    if not shot or not shot.get("dataUrl"):
        raise ValueError(
            "no tab answered: open the served graph beside this "
            "session (reach_serve), select the note, and ask "
            "again")
    m = re.match(r"data:([^;,]+);base64,(.*)$", shot["dataUrl"],
                 re.S)
    if not m:
        raise ValueError("the tab's answer was not an image")
    return {
        "text": "# %s — page %d\n\n%s\n\nThe image is the rendered "
                "page; the transcription, when one exists, is "
                "reach_node's."
                % (n.get("noteTitle") or n["title"], page,
                   "scene" if n.get("noteType") == "scene"
                   else n.get("noteType")),
        "image": {"mimeType": m.group(1), "data": m.group(2)},
    }
