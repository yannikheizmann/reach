"""reach_note_new — a blank scene in a node's notes.

The drawing door: an empty Excalidraw document (reach's canvas
format) in the node's `_notes` folder, with an optional
transcription. The canvas opens it from the grid; an agent
draws into it with reach_note_draw."""
import os

from ..registry import register
from . import _notes, _shared


@register(
    "reach_note_new",
    """Create a blank scene in a node's notes: an empty Excalidraw
document (the canvas's own format) named by the key. The
optional transcription becomes its .md and its searchable text.
An agent draws into a scene with reach_note_draw.""",
    [("project", "string", "path to the project root (the folder "
      "containing _reach/, GOAL.md)", True),
     ("target", "string", "the node (or its notes bundle) the "
      "scene belongs to", True),
     ("title", "string", "the scene's title", True),
     ("key", "string", "optional stable key (default: the slug of "
      "the title)", False),
     ("transcription", "string", "optional text written beside "
      "the scene", False)])
def reach_note_new(project, target, title, key=None,
                   transcription=None):
    root = _shared.resolve(project)
    g, _ = _shared.crawl(root)
    bundle = _notes.bundle_of(g, target)
    if not bundle:
        from .traverse import _find
        owner = _find(g, target)
        if g.nodes[owner]["kind"] == "note":
            bundle = g.nodes[owner]["parent"]
        else:
            bundle = (owner + "/_notes") if owner != "." else "_notes"
    folder = _notes.bundle_folder(root, bundle)
    os.makedirs(folder, exist_ok=True)
    k = key or _notes.slug(title)
    path = os.path.join(folder, k + _notes.SCENE)
    n = 2
    while os.path.exists(path):
        k = "%s-%d" % (k.rsplit("-", 1)[0], n)
        path = os.path.join(folder, k + _notes.SCENE)
        n += 1
    scene = {"type": "excalidraw", "version": 2, "source": "reach",
             "elements": [],
             "appState": {"viewBackgroundColor": "#ffffff"}}
    _notes.write_scene(path, scene)
    if transcription and transcription.strip():
        with open(os.path.join(folder, k + ".md"), "w",
                  encoding="utf-8") as f:
            f.write("# %s\n\n%s\n" % (title, transcription.strip()))
    return "\n".join([
        "# scene created — %s" % title,
        "",
        "folder: %s" % folder,
        "note: @%s · %s/%s" % (k, bundle, k),
        "",
        "reach_note_draw adds elements; the served page's canvas "
        "opens it for the reader"])
