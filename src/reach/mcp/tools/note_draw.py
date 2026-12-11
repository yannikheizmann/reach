"""reach_note_draw — an agent's hand on a scene.

Append or replace elements in a note's Excalidraw document: the
drawing MCP for agents. Elements are plain JSON in Excalidraw's
vocabulary (rectangle, diamond, ellipse, line, arrow, freedraw,
text), so what an agent draws is the same document the canvas
edits and Excalidraw opens."""
import os

from ..registry import register
from . import _notes, _shared


@register(
    "reach_note_draw",
    """Draw into a note's scene: appends (or replaces) elements in
its Excalidraw document. Each element is a JSON object with a
type (rectangle, diamond, ellipse, line, arrow, freedraw,
text), x and y, and for shapes width and height; text carries
text, lines and arrows carry points [[x, y], ...]; strokeColor,
backgroundColor and strokeWidth are welcome. The reader's open
canvas shows the change after the recompile.""",
    [("project", "string", "path to the project root (the folder "
      "containing _reach/, GOAL.md)", True),
     ("target", "string", "the scene: its note key or @handle",
      True),
     ("elements", "array", "the JSON elements to draw", True),
     ("replace", "boolean", "replace the scene's elements instead "
      "of appending", False)])
def reach_note_draw(project, target, elements, replace=None):
    root = _shared.resolve(project)
    g, _ = _shared.crawl(root)
    from .traverse import _find
    nid = _find(g, target)
    n = g.nodes[nid]
    if n.get("kind") != "note" or n.get("noteType") != "scene":
        raise ValueError("not a scene: %r (a scene is a note whose "
                         "page is an .excalidraw document)" % target)
    folder = _notes.bundle_folder(root, n["parent"])
    path = os.path.join(folder, n.get("noteKey") + _notes.SCENE)
    scene = _notes.read_scene(path)
    drawn = _notes.norm_elements(elements)
    scene["elements"] = drawn if replace else (
        scene.get("elements") or []) + drawn
    _notes.write_scene(path, scene)
    return "\n".join([
        "# drawn — %s" % (n.get("noteTitle") or n["title"]),
        "",
        "scene: %s" % path,
        "elements: %d%s" % (len(scene["elements"]),
                            " (replaced)" if replace else
                            " (%d added)" % len(drawn)),
        "the open canvas shows it after the watcher's recompile"])
