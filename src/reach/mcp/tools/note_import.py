"""reach_note_import — a page into a node's hands.

The import door for the reader's own documents: a GoodNotes or
Notability export, an Apple Notes PDF, or a photograph lands in
the node's `_notes` folder under the folder law, with an
optional transcription written beside it. An agent that can see
the page (in the chat) writes the transcription here; the page
itself stays exactly what the note app exported."""
import os
import shutil

from ..registry import register
from . import _notes, _shared


@register(
    "reach_note_import",
    """Import one page into a node's notes: copies a pdf or image
into the node's _notes folder (creating it when the node has
none) and writes the optional transcription beside it as the
page's searchable text. The key and title default from the file
name. GoodNotes, Notability and Apple Notes all export PDF,
which imports unchanged.""",
    [("project", "string", "path to the project root (the folder "
      "containing _reach/, GOAL.md)", True),
     ("target", "string", "the node (or its notes bundle) the "
      "page belongs to", True),
     ("file", "string", "path of the pdf or image to import", True),
     ("title", "string", "optional page title (default: the file "
      "name)", False),
     ("key", "string", "optional stable key (default: the slug of "
      "the title)", False),
     ("transcription", "string", "optional transcription: the "
      "page's text, written as its .md and read by the search",
      False)])
def reach_note_import(project, target, file, title=None,
                      key=None, transcription=None):
    root = _shared.resolve(project)
    g, _ = _shared.crawl(root)
    bundle = _notes.bundle_of(g, target)
    if not bundle:
        # a node without pages yet: the bundle is its folder
        from .traverse import _find
        owner = _find(g, target)
        if g.nodes[owner]["kind"] == "note":
            bundle = g.nodes[owner]["parent"]
        else:
            bundle = (owner + "/_notes") if owner != "." else "_notes"
    folder = _notes.bundle_folder(root, bundle)
    src = os.path.abspath(os.path.expanduser(file))
    if not os.path.isfile(src):
        raise ValueError("no such file: %r" % file)
    ext = os.path.splitext(src)[1].lower()
    if ext not in _notes.MEDIA:
        raise ValueError("a page is a pdf or an image (%s); "
                         "got %r" % (", ".join(_notes.MEDIA), ext))
    k = key or _notes.slug(title or os.path.splitext(
        os.path.basename(src))[0])
    os.makedirs(folder, exist_ok=True)
    base = k
    n = 2
    while os.path.exists(os.path.join(folder, k + ext)) or \
            os.path.exists(os.path.join(folder, k + ".md")):
        k = "%s-%d" % (base, n)
        n += 1
    dest = os.path.join(folder, k + ext)
    shutil.copy2(src, dest)
    if transcription and transcription.strip():
        with open(os.path.join(folder, k + ".md"), "w",
                  encoding="utf-8") as f:
            f.write("# %s\n\n%s\n"
                    % ((title or k), transcription.strip()))
    nid = bundle + "/" + k
    return "\n".join([
        "# imported — %s" % (title or k),
        "",
        "folder: %s" % folder,
        "note: @%s · %s" % (k, nid),
        "transcription: %s" % ("written" if transcription else
                               "none (the page still opens)"),
        "",
        "reach_compile (or the live serve) draws it as a page of "
        "the node; reach_note_page hands an agent its image"])
