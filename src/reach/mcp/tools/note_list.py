"""reach_notes — a node's own pages, listed.

The orientation tool for notes: what pages a topic holds, in
which form, and when. The reading of one page is reach_node's
(the transcription is the record's docText); this lists the
shelf."""
from ..registry import register
from . import _notes, _shared


@register(
    "reach_notes",
    """List a node's notes: the reader's own pages (PDF exports,
photographs, and scenes) with their type and date, newest
first, plus the folder they live in. The target may be the
notes bundle, a page inside it, or any node that owns pages.
Read one page's transcription with reach_node.""",
    [("project", "string", "path to the project root (the folder "
      "containing _reach/, GOAL.md)", True),
     ("target", "string", "the node: an @stable-id, an "
      "entry-relative path, a unique path suffix, or a (unique) "
      "title", True)])
def reach_notes(project, target):
    root = _shared.resolve(project)
    g, _ = _shared.crawl(root)
    bundle = _notes.bundle_of(g, target)
    if not bundle:
        raise ValueError("this node has no notes — import a page "
                         "into it first (reach_note_import)")
    records = _notes.notes_of(g, bundle)
    folder = _notes.bundle_folder(root, bundle)
    out = ["# notes — %s" % g.nodes[bundle]["title"], ""]
    if not records:
        out.append("no pages yet — the folder stands empty")
    for n in records:
        out.append("- %s · %s · %s · @%s"
                   % (n.get("noteTitle") or n["title"],
                      n.get("noteType") or "?",
                      (n.get("noteDate") or "")[:10] or "?",
                      n.get("noteKey") or n["id"]))
    out += ["",
            "folder: %s" % folder,
            "read a page: reach_node on its target; its image: "
            "reach_note_page"]
    return "\n".join(out)
