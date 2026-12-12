"""Shared plumbing for the note tools: resolving a notes bundle,
its folder in the project, and the scene document itself."""
import json
import os
import re

from ... import crawler

#: a note's page: what the folder law accepts
MEDIA = (".pdf", ".png", ".jpg", ".jpeg", ".webp")
#: the scene document (Excalidraw's own format)
SCENE = ".excalidraw"
#: element types the canvas draws
TYPES = {"rectangle", "diamond", "ellipse", "line", "arrow",
         "freedraw", "path", "image", "text", "rect"}


def slug(text, fallback="note"):
    s = re.sub(r"[^a-z0-9]+", "-", (text or "").lower()).strip("-")
    return (s[:50].rstrip("-") or fallback)


def bundle_of(g, target):
    """The `_notes` bundle id a target names: the bundle itself,
    the record inside it, or any node that owns one."""
    from .traverse import _find
    nid = _find(g, target)
    n = g.nodes[nid]
    if n.get("kind") == "note":
        kids = [x for x in g.nodes.values() if x.get("parent") == nid]
        if kids:                     # the bundle page itself
            return nid
        return n.get("parent")       # a record: its bundle
    for b in kids_with_suffix(g, nid, "_notes"):
        return b
    return None


def kids_with_suffix(g, parent, suffix):
    for x in g.nodes.values():
        if x.get("parent") == parent and x["id"].endswith("/" + suffix):
            yield x["id"]


def bundle_folder(root, bundle):
    """The on-disk folder of a notes bundle (created on demand is
    the caller's business)."""
    entry = crawler.find_entry(root)
    if not entry:
        raise ValueError("no entry folder in %r" % root)
    base = os.path.realpath(os.path.join(root, entry))
    folder = os.path.realpath(os.path.join(base, bundle))
    if not folder.startswith(base + os.sep) \
            or os.path.basename(folder) != "_notes":
        raise ValueError("not a notes bundle: %r" % bundle)
    return folder


def notes_of(g, bundle):
    """The bundle's records, newest first by date."""
    kids = [x for x in g.nodes.values()
            if x.get("parent") == bundle and x.get("noteType")]
    kids.sort(key=lambda x: (x.get("noteDate") or "",
                             x.get("noteTitle") or ""), reverse=True)
    return kids


def norm_scene(scene):
    """A scene kept as a scene: a JSON object whose `elements`
    is a list; the canvas and Excalidraw share the vocabulary."""
    if not isinstance(scene, dict):
        raise ValueError("a scene is a JSON object")
    els = scene.get("elements")
    if not isinstance(els, list):
        raise ValueError("a scene carries an elements list")
    if len(els) > 4000:
        raise ValueError("a scene holds at most 4000 elements")
    return scene


def norm_elements(items):
    """Validate the elements an agent drew. Each needs a known
    type and numeric geometry; the rest rides through untouched
    (Excalidraw's fields are welcome)."""
    if not isinstance(items, list):
        raise ValueError("elements must be a JSON list")
    out = []
    for e in items:
        if not isinstance(e, dict):
            raise ValueError("each element is an object")
        typ = e.get("type")
        if typ not in TYPES:
            raise ValueError(
                "unknown element type %r — use one of %s"
                % (typ, ", ".join(sorted(TYPES))))
        clean = dict(e)
        if clean["type"] == "rect":
            clean["type"] = "rectangle"
        for k in ("x", "y"):
            if not isinstance(clean.get(k), (int, float)):
                raise ValueError("element %r needs a numeric %s"
                                 % (clean.get("id") or "?", k))
        if clean["type"] in ("rectangle", "diamond", "ellipse") \
                or clean["type"] == "text":
            for k in ("width", "height"):
                if not isinstance(clean.get(k), (int, float)):
                    raise ValueError(
                        "element %r needs a numeric %s"
                        % (clean.get("id") or "?", k))
        if clean["type"] == "text":
            if not isinstance(clean.get("text"), str):
                raise ValueError("a text element carries its text")
        if clean["type"] in ("freedraw", "line", "arrow", "path"):
            pts = clean.get("points")
            if not isinstance(pts, list) or len(pts) < 1:
                raise ValueError(
                    "a %s carries points [[x, y], ...]"
                    % clean["type"])
        out.append(clean)
    return out


def read_scene(path):
    with open(path, encoding="utf-8") as f:
        return norm_scene(json.load(f))


def write_scene(path, scene):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(norm_scene(scene), f, indent=1,
                  ensure_ascii=False)
    os.replace(tmp, path)
