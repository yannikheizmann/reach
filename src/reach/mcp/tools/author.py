"""reach_node_write — author one node.

Writing itself: a topic folder with its .meta (front matter,
display title, body) is exactly what makes a folder a node, and
this tool writes that file — the .edges too, when relations are
given. The body speaks only the domain's language; everything
procedural (handles, visibility, edges) rides the structure,
per FORMAT.md."""
import json
import os

from ... import crawler
from ..registry import register
from . import _site


def _norm_edges(edges):
    """The declared relations, validated: a list of
    {"to": ..., "type": ..., "note": ...} objects (a JSON string
    carrying the same is accepted too)."""
    if isinstance(edges, str):
        try:
            edges = json.loads(edges)
        except ValueError:
            raise ValueError("edges is not valid JSON: %r" % edges)
    if not isinstance(edges, list):
        raise ValueError("edges must be a JSON list of "
                         '{"to", "type", "note"} objects')
    out = []
    for e in edges:
        if not isinstance(e, dict) or "to" not in e or "type" not in e \
                or not isinstance(e["to"], str) \
                or not isinstance(e["type"], str):
            raise ValueError("bad edge %r — each entry is "
                             '{"to": "<@handle or path>", '
                             '"type": "informs", "note": "..."}'
                             % (e,))
        clean = {"to": e["to"], "type": e["type"]}
        if e.get("note"):
            clean["note"] = e["note"]
        out.append(clean)
    return out


@register(
    "reach_node_write",
    """Write (or rewrite) one node: the topic folder with its
.meta — front matter, the display title, the body. Optionally
writes the folder's .edges, the node's declared relations.
Rewriting an existing node replaces its .meta; an .edges the
call does not mention is left as it was. Folder names are
slugs (the # line carries the title); reserved folders are not
nodes and are refused; '.' rewrites the root node.""",
    [("project", "string", "path to the project root (the folder "
      "containing _reach/, GOAL.md)", True),
     ("path", "string", "entry-relative folder path of the node, "
      "slug segments joined by / (example: origins/attention); "
      "'.' rewrites the root node", True),
     ("title", "string", "the node's display title — its # line", True),
     ("content", "string", "the node's markdown body: a summary "
      "or a full document, in the domain's language only", True),
     ("id", "string", "optional stable handle (default: the slug "
      "of the last path segment)", False),
     ("hide", "boolean", "optional: write hide: true, suppressing "
      "the tree edge to the node", False),
     ("edges", "array", "optional declared relations, a JSON list "
      'of {"to": "<@handle or path>", "type": "informs", '
      '"note": "..."} objects — written to the folder\'s .edges',
      False)])
def reach_node_write(project, path, title, content, id=None,
                     hide=None, edges=None):
    root = os.path.abspath(project)
    if not os.path.isdir(root):
        raise ValueError("project root does not exist: %r" % project)
    entry = crawler.find_entry(root)
    if not entry:
        raise ValueError(
            "no entry folder in %r — create the project first "
            "(reach_project_new)" % root)
    base = os.path.join(root, entry)

    segs = [] if (path or "").strip() in (".", "") \
        else _site.check_path(path)
    if segs:
        folder = os.path.join(base, *segs)
        handle = id or _site.slugify(segs[-1], "id")
    else:
        folder, segs = base, []
        if not (id or title):
            raise ValueError("the root node rewrite needs a title")
        handle = id or _site.slugify(title, "id")
    os.makedirs(folder, exist_ok=True)

    meta = ["---", "id: %s" % handle, "---",
            "# %s" % (title or handle).strip(), ""]
    body = (content or "").strip()
    if body:
        meta.append(body)
    meta.append("")
    existed = os.path.isfile(os.path.join(folder, ".meta"))
    with open(os.path.join(folder, ".meta"), "w",
              encoding="utf-8") as f:
        f.write("\n".join(meta))

    out = ["# %s — %s" % ("updated" if existed else "created",
                          "/".join(segs) or "."),
           "",
           "folder: %s" % folder,
           "handle: @%s · title: %s · body: %d chars"
           % (handle, (title or "").strip(), len(body))]
    if hide:
        out.append("hidden: the tree edge to this node is "
                   "suppressed (hide: true)")

    if edges is not None:
        rel = _norm_edges(edges)
        with open(os.path.join(folder, ".edges"), "w",
                  encoding="utf-8") as f:
            json.dump(rel, f, indent=1, ensure_ascii=False)
            f.write("\n")
        out.append("edges (%d): %s" % (
            len(rel), ", ".join("%s → %s" % (e["type"], e["to"])
                                for e in rel)))
    out += ["",
            "reach_check to gate it, reach_compile to build, "
            "reach_serve to (re)open the live graph"]
    return "\n".join(out)
