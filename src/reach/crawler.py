#!/usr/bin/env python3
"""research-visualization crawler (v2) — see FORMAT.md.

The project structure this parses (the "NN" format):

    <project>/
      GOAL.md        project charter (project context, not a node)
      GRAPH.json     optional project-level index (entry-relative paths)
      _reach/        THE entry folder (reserved name, like the
                     other framework-named folders)
        .meta        the root node's description (a broad question /
                     goal) — every folder has a .meta: the node's
                     metadata file (title + description)
        <family>/    the first fan-out: the big research fields
          ...       subdirections / hypotheses / units, arbitrary depth

A folder under the entry folder is a node by its .meta alone —
no .meta, no node, and the walker does not descend into it: the
subtree stays out of the graph until the chain is curated. The
tree is the skeleton; index files (.meta, .edges, node.json,
GRAPH.json) add metadata and typed cross-edges. Folders may
belong to several families conceptually — that is expressed
with cross-edges, which is the point of drawing a graph.

Usage:
  uv run reach <project-root> [-o <webapp-dir>] [--serve [PORT]]

Zero third-party dependencies. Python 3.9+.
"""
import argparse
import base64
import hashlib
import json
import os
import re
import shutil
import socket
import ssl
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import webbrowser
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler

from . import session
from .session import SessionMixin

#: `__meta__` folders are compile artifacts (like node_modules after
#: a node compile): the crawler writes each node's structural index
#: there and never reads it back as graph content
DEFAULT_IGNORE = {".git", "__pycache__", "node_modules", ".DS_Store",
                  "__meta__"}


def read_text(path, limit=None):
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            return f.read(limit) if limit else f.read()
    except OSError:
        return ""


def first_heading(text):
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("#"):
            return s.lstrip("#").strip()
    return None


def load_json(path):
    if not os.path.isfile(path):
        return None
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        print("  warning: bad JSON in %s (%s)" % (path, e))
        return None


def find_entry(root):
    """The entry folder: by convention the project-root child folder
    named research/; if absent, the unique child folder carrying a
    .meta. Every node — the root included — is described by a
    .meta in its folder. Returns the folder name, or None."""
    try:
        entries = sorted(os.listdir(root))
    except OSError:
        return None
    if os.path.isdir(os.path.join(root, "_reach")) and \
            os.path.isfile(os.path.join(root, "_reach", ".meta")):
        return "_reach"
    candidates = [e for e in entries
                  if e not in DEFAULT_IGNORE
                  and os.path.isdir(os.path.join(root, e))
                  and os.path.isfile(os.path.join(root, e, ".meta"))]
    if len(candidates) > 1:
        print("  warning: multiple .meta entry folders (%s) — "
              "using %s" % (", ".join(candidates), candidates[0]))
    return candidates[0] if candidates else None


# ------------------------------------------------------- node kinds
# Every node belongs to a registered structural KIND. The kinds are
# the framework's type system: the crawler detects them by
# convention, the data carries `kind`, and the webapp uses the
# registry for presentation (coloring, filtering, views) — never
# hard-coded per project. New kinds register here; nothing else
# changes.
class Node:
    """Abstract node kind."""
    kind = "node"
    display = "Node"
    #: folder names reserved by the framework for this kind (a
    #: leading underscore marks framework-named folders)
    folder_names = ()
    #: extensions of files inside a reserved folder that become
    #: record nodes of this kind (empty: the folder itself is the
    #: only node)
    record_ext = ()

    @classmethod
    def owns_folder(cls, name):
        return name in cls.folder_names


NODE_KINDS = []


def register(kind_cls):
    """Registration pattern: every concrete Node subclass registers
    itself; detection runs over the registry in registration order."""
    NODE_KINDS.append(kind_cls)
    return kind_cls


@register
class RootNode(Node):
    kind = "root"
    display = "Root"


@register
class LiteratureNode(Node):
    """Background literature for the folder that contains the
    reserved `_literature` folder. Each `.md` inside becomes one
    literature node (title = its first heading, body = the file)."""
    kind = "literature"
    display = "Literature"
    folder_names = ("_literature",)
    record_ext = (".md",)


@register
class VideoNode(Node):
    """Curated videos for the folder that contains the reserved
    `_videos` folder. `videos.json` is the database — one node
    per entry; a sibling <key>.md note becomes the node's
    summary; a local <key>.mp4/.webm attachment rides along and
    the built-in player plays it."""
    kind = "video"
    display = "Videos"
    folder_names = ("_videos",)
    record_ext = (".md",)


@register
class NotesNode(Node):
    """The reader's own pages for the folder that contains the
    reserved `_notes` folder. The files ARE the notes: a page
    `.pdf` or an image, or a scene `.excalidraw` (the canvas
    document, close to Excalidraw's format). An optional
    `<key>.md` carries the transcription (the node's text, and
    what the search reads); `notes.json` may add titles and
    dates. Nothing else is required: dropping a file into the
    folder is adding a note."""
    kind = "note"
    display = "Notes"
    folder_names = ("_notes",)
    record_ext = (".md",)


@register
class DirectionNode(Node):
    """Default: a research direction / subproblem folder."""
    kind = "direction"
    display = "Direction"


def kind_for_folder(name):
    for K in NODE_KINDS:
        if K.folder_names and K.owns_folder(name):
            return K
    return DirectionNode


def record_kind_for_folder(name):
    for K in NODE_KINDS:
        if K.folder_names and K.owns_folder(name) and K.record_ext:
            return K
    return None


def display_title_from_slug(name):
    s = name.lstrip("_").replace("-", " ").replace("_", " ")
    return s[:1].upper() + s[1:] if s else name


def parse_front_matter(text):
    """`.meta` front matter: a leading `---` block of `key: value`
    lines (machine metadata) before the human description. Returns
    (front_matter_dict, description_markdown)."""
    if text.startswith("---"):
        m = re.match(r"^---\s*\n(.*?)\n---\s*\n?", text, re.S)
        if m:
            fm = {}
            for line in m.group(1).splitlines():
                if ":" not in line:
                    continue
                k, v = line.split(":", 1)
                fm[k.strip().lower()] = v.strip()
            return fm, text[m.end():]
    return {}, text


# ------------------------------------------------------------- bibtex
def parse_bibtex(text):
    """Minimal stdlib BibTeX parser: returns a list of
    {key, type, fields} dicts. Handles nested braces and quoted
    values; ignores @comment/@preamble/@string."""
    entries = []
    i = 0
    while True:
        at = text.find("@", i)
        if at < 0:
            break
        brace = text.find("{", at)
        if brace < 0:
            break
        etype = text[at + 1:brace].strip().lower()
        depth, j = 1, brace + 1
        while j < len(text) and depth:
            if text[j] == "{":
                depth += 1
            elif text[j] == "}":
                depth -= 1
            j += 1
        body = text[brace + 1:j - 1]
        i = j
        if etype in ("comment", "preamble", "string"):
            continue
        comma = body.find(",")
        if comma < 0:
            continue
        entries.append({
            "key": body[:comma].strip(),
            "type": etype,
            "fields": _bib_fields(body[comma + 1:]),
        })
    return entries


def _bib_fields(body):
    # % comment lines (line-start, the corpus annotates entries
    # with them) are dropped before parsing — otherwise they glue
    # themselves onto the first field's key and lose it
    body = "\n".join(l for l in body.splitlines()
                     if not l.lstrip().startswith("%"))
    parts, depth, quote, cur = [], 0, False, []
    for ch in body:
        if ch == "{" and not quote:
            depth += 1
        elif ch == "}" and not quote:
            depth -= 1
        elif ch == '"' and depth == 0:
            quote = not quote
        if ch == "," and depth == 0 and not quote:
            parts.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
    parts.append("".join(cur))
    fields = {}
    for p in parts:
        if "=" not in p:
            continue
        k, v = p.split("=", 1)
        v = re.sub(r"\s+", " ", v.strip()).strip("{}\"").strip()
        fields[k.strip().lower()] = v
    return fields


def clean_bibtex(s):
    return re.sub(r"[{}]", "", s or "").strip()


# the corpus annotates un-resolved bib titles in place —
# "[Title not captured ...]", "GPFQ (recorded name; verbatim
# title not captured)" — a cached fetch carries the real one
PLACEHOLDER = re.compile(r"not captured", re.I)


def arxiv_id_from(url):
    m = re.search(r"arxiv\.org/(?:abs|pdf)/([^\s?#]+)", url or "", re.I)
    if m:
        return m.group(1)
    m = re.search(r"arxiv:([^\s,}]+)", url or "", re.I)
    return m.group(1) if m else None


ARXIV_UA = ("research-visualization-crawler/1.0 "
            "(local research tool; metadata fetches only)")


def _http_get(url, timeout):
    """GET with a pragmatic SSL fallback: some Python installs (the
    macOS python.org build) ship without a CA bundle; a failed
    certificate check downgrades to unverified — for public paper
    metadata only, and loudly warned."""
    req = urllib.request.Request(url, headers={"User-Agent": ARXIV_UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read().decode("utf-8", "replace")
    except urllib.error.URLError as e:
        if "CERTIFICATE_VERIFY_FAILED" in str(getattr(e, "reason", "")):
            print("  note: no system CA bundle — fetching %s without "
                  "certificate verification (public metadata only)"
                  % url.split("/api")[0])
            ctx = ssl.create_default_context()
            ctx.check_hostname = False
            ctx.verify_mode = ssl.CERT_NONE
            with urllib.request.urlopen(req, timeout=timeout,
                                        context=ctx) as r:
                return r.read().decode("utf-8", "replace")
        raise


def _http_bytes(url, timeout=120):
    """A binary GET — PDFs must not pass through the text
    decoder. Same pragmatic SSL fallback as _http_get."""
    req = urllib.request.Request(url, headers={"User-Agent": ARXIV_UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read()
    except urllib.error.URLError as e:
        if "CERTIFICATE_VERIFY_FAILED" in str(getattr(e, "reason", "")):
            ctx = ssl.create_default_context()
            ctx.check_hostname = False
            ctx.verify_mode = ssl.CERT_NONE
            with urllib.request.urlopen(req, timeout=timeout,
                                        context=ctx) as r:
                return r.read()
        raise


def fetch_arxiv_many(pairs, timeout=30):
    """Batched public abstracts for a whole _literature bundle:
    one request per ~40 ids (arXiv throttles single-id queries),
    every answer cached under _literature/.cache/<key>.txt so
    repeated crawls stay offline. Failures warn once and
    continue — the papers keep their bib metadata, no abstract."""
    todo = {}
    for aid, cache_path in pairs:
        if os.path.isfile(cache_path):
            continue
        # the request usually carries no version; the answer does
        todo[re.sub(r"v\d+$", "", aid)] = cache_path
    items = list(todo.items())
    for i in range(0, len(items), 40):
        chunk = dict(items[i:i + 40])
        xml = None
        for attempt in range(3):
            try:
                xml = _http_get(
                    "https://export.arxiv.org/api/query?max_results=100"
                    "&id_list=" + ",".join(chunk), timeout)
                break
            except Exception as e:
                if attempt == 2:
                    print("  warning: could not fetch %d arXiv "
                          "abstracts (%s) — those papers keep their "
                          "bib metadata" % (len(chunk), e))
                    break
                time.sleep(10)  # arXiv throttles; back off
        if not xml:
            continue
        for m in re.finditer(r"<entry>(.*?)</entry>", xml, re.S):
            body = m.group(1)
            im = re.search(r"<id>\s*http://arxiv.org/abs/([^<]+)</id>",
                           body)
            sm = re.search(r"<summary>(.*?)</summary>", body, re.S)
            tm = re.search(r"<title>(.*?)</title>", body, re.S)
            if not im or not sm:
                continue
            aid = re.sub(r"v\d+$", "", im.group(1).strip())
            cache_path = chunk.get(aid)
            if not cache_path:
                continue
            abstract = re.sub(r"\s+", " ", sm.group(1)).strip()
            title = re.sub(r"\s+", " ", tm.group(1)).strip() if tm else ""
            os.makedirs(os.path.dirname(cache_path), exist_ok=True)
            with open(cache_path, "w", encoding="utf-8") as f:
                f.write((title + "\n\n" + abstract).strip())


def fetch_youtube_meta(url, cache_dir, key, want=(), timeout=20):
    """A YouTube recording's public self, for a curated entry
    that names no speaker, no title, or carries no note: the
    oEmbed card names the channel that published it (and the
    real video title), and the watch page carries its
    description. Every answer is cached under the bundle's
    .cache/<key>.json so repeated crawls stay offline — but a
    PARTIAL answer (YouTube throttles some networks) never
    fossilizes: the cache only satisfies a build whose gaps it
    truly fills, and a still-wanted gap asks again. On any
    failure the entry simply keeps what the curator wrote —
    the same law the arXiv abstract rides."""
    vid = None
    m = re.search(r"(?:youtube\.com/watch\?[^#]*v=|youtu\.be/)"
                  r"([A-Za-z0-9_-]{6,})", url or "", re.I)
    if m:
        vid = m.group(1)
    if not vid:
        return {}
    os.makedirs(cache_dir, exist_ok=True)
    cf = os.path.join(cache_dir, key + ".json")
    want = [w for w in want if w]
    if os.path.isfile(cf):
        try:
            cached = json.loads(read_text(cf) or "{}")
        except Exception:
            cached = {}
        if all(cached.get(w) for w in want):
            return cached
    else:
        cached = {}
    meta = dict(cached)
    # the oEmbed card: the channel and the real title, no key
    try:
        j = json.loads(_http_get(
            "https://www.youtube.com/oembed?url="
            + urllib.parse.quote(url, safe="")
            + "&format=json", timeout))
        if j.get("author_name"):
            meta["channel"] = str(j["author_name"]).strip()
        if j.get("title"):
            meta["title"] = str(j["title"]).strip()
    except Exception as e:
        print("  note: no YouTube card for %s (%s) — the entry "
              "keeps what the curator wrote" % (key, e))
    # the description rides the watch page; YouTube throttles
    # datacenter addresses, and a build from such a network
    # simply goes without it
    if "description" in want or not want:
        try:
            req = urllib.request.Request(
                "https://www.youtube.com/watch?v=" + vid,
                headers={"User-Agent": ARXIV_UA,
                         "Accept-Language": "en-US,en;q=0.9",
                         "Cookie": "CONSENT=YES+cb.20210328-17-p0.en"
                                   "+FX+419"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                html = r.read().decode("utf-8", "replace")
            dm = re.search(r'"shortDescription":"((?:[^"\\]|\\.)*)"',
                           html)
            if dm:
                meta["description"] = json.loads(
                    '"' + dm.group(1) + '"')
        except Exception as e:
            if "description" not in meta:
                print("  note: no YouTube description for %s (%s) — "
                      "the summary stays what the curator wrote"
                      % (key, e))
    try:
        with open(cf, "w", encoding="utf-8") as f:
            json.dump(meta, f)
    except Exception:
        pass
    return meta


class Graph:
    def __init__(self, root, offline=False):
        self.root = os.path.abspath(root)
        # offline: never touch the network (abstracts stay
        # whatever the cache holds) — used by the MCP tools,
        # which must answer fast and deterministically
        self.offline = offline
        self.meta = {}
        self.ignore = set(DEFAULT_IGNORE)
        self.nodes = {}          # id -> node dict (entry-relative ids)
        self.edges = []
        self.declared_files = {} # file-node ids
        self.dangling = []
        self.entry = None
        self.base = None
        self.goal_text = ""
        self._lit_index = {}     # bib key -> node id (project-wide)
        self._pdfs = {}          # node id -> {local, arxiv} sources
        self._videos = {}        # node id -> local video file source
        self._notes = {}         # node id -> (source file, its name)
        self._notes_extra = {}   # (note id, name) -> background file
        self._lit_refs = []      # (node id, [referenced keys])
        self._uid = {}           # declared stable id -> node id
        self._pending_edges = [] # (rel, edge) — resolved after the walk

    # -- metadata merge (convention < node.json < GRAPH.json) -------
    def meta_for(self, rel, folder, files):
        """The .meta front matter is `id` and `hide` — nothing
        else. The body below it is the node's whole voice: the
        first `#` line is the title, the text under it is the
        summary, and anything a .md may carry is welcome there."""
        m = {"doc": None, "hide": False}
        nj = load_json(os.path.join(folder, "node.json"))
        if isinstance(nj, dict):
            m.update({k: nj[k] for k in m if k in nj})
        fm, _ = parse_front_matter(
            read_text(os.path.join(folder, ".meta")))
        stray = sorted(k for k in fm if k not in ("id", "hide"))
        if stray:
            print("  warning: %s: .meta front matter carries %s — "
                  "front matter is `id` and `hide` only; everything "
                  "else belongs in the body below"
                  % (rel, ", ".join(stray)))
        m["uid"] = fm.get("id") or None
        if str(fm.get("hide", "")).lower() == "true":
            m["hide"] = True
        gm = self.meta.get("nodes", {}).get(rel)
        if isinstance(gm, dict):
            m.update({k: gm[k] for k in m if k in gm})
        if not m["doc"]:
            names = sorted(files)
            if os.path.isfile(os.path.join(folder, ".meta")):
                m["doc"] = ".meta"
            elif names and not record_kind_for_folder(
                    os.path.basename(rel)):
                m["doc"] = next((n for n in names if n.endswith(".md")),
                                None)
        return m

    def crawl(self):
        self.entry = find_entry(self.root)
        if not self.entry:
            sys.exit("error: %s does not match the format — expected a "
                     "research/ entry folder containing .meta"
                     % self.root)
        self.base = os.path.join(self.root, self.entry)
        g = load_json(os.path.join(self.root, "GRAPH.json")) or {}
        self.meta = g if isinstance(g, dict) else {}
        mi = self.meta.get("meta", {})
        if isinstance(mi, dict):
            self.ignore |= set(mi.get("ignore", []))
        # project charter (project context; shown via the webapp)
        self.goal_text = read_text(os.path.join(self.root, "GOAL.md"))
        # declared file-nodes (GRAPH.json nodes keyed by a file path
        # inside the entry folder)
        for rel, m in self.meta.get("nodes", {}).items():
            if os.path.isfile(os.path.join(self.base, rel)):
                self.declared_files[rel] = m if isinstance(m, dict) else {}

        # the root node: the entry folder's .meta (same file name
        # as every other node's description file). The law holds
        # for the root like for every node: front matter is
        # `id` (+ `hide`), the first # line is the title, the
        # body is the summary
        rfm, root_text = parse_front_matter(
            read_text(os.path.join(self.base, ".meta")))
        if rfm.get("id"):
            self._uid[rfm["id"]] = "."
        stray = sorted(k for k in rfm if k not in ("id", "hide"))
        if stray:
            print("  warning: .: .meta front matter carries %s — "
                  "front matter is `id` and `hide` only; everything "
                  "else belongs in the body below"
                  % ", ".join(stray))
        root_files = [f for f in sorted(os.listdir(self.base))
                      if f != ".meta"
                      and os.path.isfile(os.path.join(self.base, f))]
        rtitle = first_heading(root_text)
        if not rtitle:
            print("  warning: .: no display title — the first "
                  "# line of .meta is the node's title; write one")
            rtitle = display_title_from_slug(self.entry)
        self.nodes["."] = {
            "id": ".", "parent": None, "depth": 0, "path": ".",
            "kind": RootNode.kind, "uid": rfm.get("id"),
            "title": rtitle,
            "doc": ".meta", "docText": root_text,
            "files": root_files, "isFile": False,
        }
        self._walk(self.base, ".", 1)

        # citation relations across the WHOLE project: a paper in one
        # topic's _literature may cite a paper in another's
        for src, refs in self._lit_refs:
            for k in refs:
                t = self._lit_index.get(k)
                if t and t != src:
                    self._add_edge(src, t, "cites",
                                   "bib references", "index")

        # declared .edges relations (deferred: @id targets may
        # reference nodes declared anywhere in the tree, or later;
        # literature works are addressable by their bib key)
        for rel, e in self._pending_edges:
            to = e["to"]
            if isinstance(to, str) and to.startswith("@"):
                to = self._uid.get(to[1:]) \
                    or self._lit_index.get(to[1:])
                if not to:
                    print("  note: dormant relation from %s — target id "
                          "'@%s' not declared yet" % (rel, e["to"][1:]))
                    continue
            self._add_edge(rel, to, e.get("type", "link"),
                           e.get("note", ""), "index")


        # GRAPH.json edges
        for e in self.meta.get("edges", []):
            if not isinstance(e, dict) or "from" not in e:
                continue
            self._add_edge(e["from"], e.get("to"), e.get("type", "link"),
                            e.get("note", ""), "index")
        self._report()
        return self

    def _walk(self, folder, rel, depth):
        try:
            entries = sorted(os.listdir(folder))
        except OSError:
            return
        dirs = [e for e in entries if os.path.isdir(
            os.path.join(folder, e)) and e not in self.ignore
            and not e.startswith(".")]
        files = [e for e in entries if os.path.isfile(
            os.path.join(folder, e))]
        # THE FOLDER LAW: a folder is a node by its .meta alone —
        # no .meta, no node, and the walker does not descend into
        # it: the whole subtree stays out of the graph until the
        # chain is curated. The reserved record folders (today
        # _literature) alone stand by convention, not by .meta —
        # they are attributes of their parent, registered from
        # the parent's own content
        for name in dirs:
            crel = "%s/%s" % (rel, name) if rel != "." else name
            cpath = os.path.join(folder, name)
            if not kind_for_folder(name).folder_names and \
                    not os.path.isfile(os.path.join(cpath, ".meta")):
                continue
            cfiles = [f for f in sorted(os.listdir(cpath))
                      if f != ".meta"
                      and os.path.isfile(os.path.join(cpath, f))]
            K = kind_for_folder(name)          # registered node kind
            m = self.meta_for(crel, cpath, cfiles)
            doc_text = parse_front_matter(
                read_text(os.path.join(cpath, ".meta")))[1] \
                if m["doc"] == ".meta" \
                else (read_text(os.path.join(cpath, m["doc"])) if m["doc"]
                      else "")
            # the title is ALWAYS the first # line of the body —
            # no override exists. A node whose document carries
            # none is broken: the crawl says so, loudly, and the
            # slug holds the node's place until the heading is
            # written
            title = first_heading(doc_text)
            if not title:
                if K is DirectionNode:
                    print("  warning: %s: no display title — the first "
                          "# line of .meta is the node's title; "
                          "write one" % crel)
                title = display_title_from_slug(name)
            self.nodes[crel] = {
                "id": crel, "parent": rel, "depth": depth,
                "path": crel, "kind": K.kind, "uid": m.get("uid"),
                "title": title,
                "doc": m["doc"], "docText": doc_text,
                "files": cfiles, "isFile": False,
            }
            if m.get("uid"):
                if m["uid"] in self._uid:
                    print("  warning: duplicate node id %r (%s) — the "
                          "first occurrence wins"
                          % (m["uid"], self._uid[m["uid"]]))
                else:
                    self._uid[m["uid"]] = crel
                if m["uid"] != name:
                    print("  note: id drift: %s declares id %r — folder "
                          "name and id have diverged (tools/ids.py can "
                          "report and heal)" % (crel, m["uid"]))
            if not m["hide"]:
                self.edges.append({"from": rel, "to": crel,
                                   "type": "contains", "note": "",
                                   "origin": "tree"})
            # reserved folder: its records register automatically
            RK = record_kind_for_folder(name)
            if K is LiteratureNode:
                self._register_literature(crel, cpath, depth + 1)
            elif K is VideoNode:
                self._register_videos(crel, cpath, depth + 1)
            elif K is NotesNode:
                self._register_notes(crel, cpath, depth + 1)
            elif RK:
                for rf in cfiles:
                    if not rf.endswith(RK.record_ext) or rf == ".meta":
                        continue
                    if not os.path.isfile(os.path.join(cpath, rf)):
                        continue
                    relf = crel + "/" + rf
                    rtext = read_text(os.path.join(cpath, rf))
                    self.nodes[relf] = {
                        "id": relf, "parent": crel, "depth": depth + 1,
                        "path": relf, "kind": RK.kind,
                        "title": first_heading(rtext)
                        or display_title_from_slug(rf.rsplit(".", 1)[0]),
                        "doc": None,
                        "docText": rtext, "files": [], "isFile": True,
                    }
                    self.edges.append({"from": crel, "to": relf,
                                       "type": "contains", "note": "",
                                       "origin": "tree"})
            if K in (LiteratureNode, VideoNode):
                continue        # children already registered internally
            self._walk(cpath, crel, depth + 1)

        # per-folder .edges (declared relations — deferred: @id
        # targets may point at nodes created later in the walk)
        ej = load_json(os.path.join(folder, ".edges"))
        if isinstance(ej, list):
            for e in ej:
                if isinstance(e, dict) and "to" in e:
                    self._pending_edges.append((rel, e))
        # file-nodes physically inside this folder
        for relf, fm in self.declared_files.items():
            d = os.path.dirname(relf)
            if d == rel or (rel == "." and d == ""):
                path = os.path.join(self.base, relf)
                text = read_text(path)
                fm = fm if isinstance(fm, dict) else {}
                title = fm.get("title") or first_heading(text) \
                    or os.path.basename(relf)
                self.nodes[relf] = {
                    "id": relf, "parent": rel, "depth": depth,
                    "path": relf, "uid": fm.get("id"),
                    "title": title, "doc": None,
                    "docText": text, "files": [], "isFile": True,
                }
                if not fm.get("hide"):
                    self.edges.append({"from": rel, "to": relf,
                                       "type": "contains", "note": "",
                                       "origin": "tree"})

    def _register_literature(self, crel, cpath, depth):
        """BibTeX-first literature: references.bib is the database —
        one node per entry; a sibling <key>.md note becomes the
        node's content; <key>.pdf attachments ride along in the file
        list; the `references` field draws cites edges between works
        that are BOTH present (not all cited papers need to join).

        Every entry also carries the paper's own record for the
        detail panel: the real title, authors and venue from the
        bib, and the abstract — the agent's `abstract:` front
        matter in the note when it wrote one, else the fetched
        public abstract. An absent abstract stays absent; the
        note's prose is never an abstract."""
        bib = parse_bibtex(read_text(os.path.join(cpath,
                                                  "references.bib")))
        notes = {e["key"]: read_text(os.path.join(
            cpath, e["key"] + ".md")) for e in bib}

        def note_abstract(text):
            if not text:
                return ""
            fm, body = parse_front_matter(text)
            return str(fm.get("abstract") or "").strip() \
                or re.sub(r"^#[^\n]*\n+", "", body).strip()

        # warm the whole bundle's abstract cache in a couple of
        # batched requests before the per-entry loop. A readable
        # authored note already supplies the content, so fetching
        # an unused public abstract only adds latency and throttling.
        wanted = []
        for e in bib:
            aid = arxiv_id_from(e["fields"].get("url") or "")
            placeholder = PLACEHOLDER.search(clean_bibtex(
                e["fields"].get("title") or ""))
            if aid and (placeholder or not note_abstract(notes[e["key"]])):
                wanted.append((aid, os.path.join(
                    cpath, ".cache", e["key"] + ".txt")))
        if not self.offline:
            fetch_arxiv_many(wanted)
        for e in bib:
            f = e["fields"]
            nid = crel + "/" + e["key"]
            note_text = notes[e["key"]]
            files = [fn for fn in (e["key"] + ".md", e["key"] + ".pdf")
                     if os.path.isfile(os.path.join(cpath, fn))]
            aid = arxiv_id_from(f.get("url") or "")
            pdf_local = os.path.isfile(
                os.path.join(cpath, e["key"] + ".pdf"))
            if pdf_local or aid:
                self._pdfs[nid] = {
                    "local": os.path.join(cpath, e["key"] + ".pdf")
                    if pdf_local else None,
                    "arxiv": aid or None}
            title = clean_bibtex(f.get("title")) or e["key"]
            summary = f.get("year")
            ab = ""
            if aid:
                cache = os.path.join(cpath, ".cache", e["key"] + ".txt")
                if os.path.isfile(cache):
                    ab = read_text(cache)
            # the paper's summary block: the note's text — an
            # `abstract:` front matter line when the agent wrote
            # one, else the note's body — replaces the fetched
            # abstract; without a note, the fetched one stands
            abstract = note_abstract(note_text)
            if not abstract and ab:
                _, _, abstract = ab.partition("\n\n")
                abstract = abstract.strip()
            if note_text:
                # title + description from the note (like every node)
                content = note_text
                title = first_heading(note_text) or title
                body = [p.strip() for p in note_text.split("\n\n")
                        if p.strip() and not p.strip().startswith("#")]
                if body:
                    summary = body[0]
            else:
                # descriptor: crawl the public abstract (cached);
                # the PDF is retrievable from the url — arXiv's pdf
                # link derives from the abs link
                links = []
                if f.get("url"):
                    links.append("[paper page](%s)" % f["url"])
                elif f.get("doi"):
                    links.append("[paper page](https://doi.org/%s)" % f["doi"])
                if aid:
                    links.append("[pdf](https://arxiv.org/pdf/%s)" % aid)
                if ab:
                    _t, _, fetched = ab.partition("\n\n")
                    summary = fetched
                head = " · ".join(x for x in
                                  [clean_bibtex(f.get("author") or ""),
                                   f.get("year") or ""] if x)
                content = (head + ("\n\n" + " · ".join(links)
                                   if links else "")
                           + ("\n\n> " + summary if summary else "")
                           + "\n\n```bibtex\n@%s{%s,\n%s\n}\n```" % (
                               e["type"], e["key"],
                               ",\n".join("  %s = {%s}" % (k, v)
                                          for k, v in f.items())))
            # a placeholder bib title — the programme's "not
            # captured" annotations — defers to the fetched
            # record: the cached arXiv entry carries the real
            # title. A note that wrote its own heading wins
            real_title = None
            if ab and PLACEHOLDER.search(clean_bibtex(f.get("title") or "")):
                fetched_title = ab.partition("\n\n")[0].strip()
                if fetched_title:
                    real_title = fetched_title
                    if PLACEHOLDER.search(title):
                        title = fetched_title
            self.nodes[nid] = {
                "id": nid, "parent": crel, "depth": depth,
                "path": nid, "kind": LiteratureNode.kind,
                "uid": e["key"],
                "title": title,
                "doc": None, "docText": content, "files": files,
                "isFile": True,
                # the paper's own record — what the detail panel
                # shows when a paper opens
                "paperTitle": real_title
                or clean_bibtex(f.get("title")) or None,
                # the author's own topic words, when the entry
                # carries them — the sharpest clustering signal
                "keywords": [k.strip() for k in re.split(
                    r"[;,]", clean_bibtex(f.get("keywords") or ""))
                    if k.strip()] or None,
                "authors": [clean_bibtex(a).strip()
                            for a in (f.get("author") or "")
                            .split(" and ") if a.strip()] or None,
                "venue": clean_bibtex(f.get("journal")
                                      or f.get("booktitle")
                                      or "") or None,
                "year": f.get("year") or None,
                "abstract": abstract or None,
                # a readable pdf: the corpus's own file, or the
                # arXiv original — the panel serves it via
                # /pdf/<node id>
                "pdf": (e["key"] + ".pdf") if pdf_local
                else ("arxiv" if aid else None),
                # the arXiv id itself: where no reach server runs
                # (a static host), the panel reads the pdf there
                "arxiv": aid or None,
                # the paper's own page: its url, else its DOI
                "link": f.get("url") or (("https://doi.org/" + f["doi"])
                                         if f.get("doi") else None),
            }
            self.edges.append({"from": crel, "to": nid,
                               "type": "contains", "note": "",
                               "origin": "tree"})
            if e["key"] in self._lit_index:
                print("  warning: duplicate literature key %r — keeping "
                      "the first occurrence" % e["key"])
            else:
                self._lit_index[e["key"]] = nid
            self._lit_refs.append((nid, [
                k.strip() for k in
                f.get("references", "").split(",") if k.strip()]))

        # stray notes: a paper noted before its bib entry exists
        # still becomes a literature node
        known = {e["key"] + ".md" for e in bib}
        for rf in sorted(os.listdir(cpath)):
            if not rf.endswith(".md") or rf in known or rf == ".meta":
                continue
            if not os.path.isfile(os.path.join(cpath, rf)):
                continue
            relf = crel + "/" + rf
            rtext = read_text(os.path.join(cpath, rf))
            rfm, rbody = parse_front_matter(rtext)
            self.nodes[relf] = {
                "id": relf, "parent": crel, "depth": depth,
                "path": relf, "kind": LiteratureNode.kind,
                "title": first_heading(rtext)
                or display_title_from_slug(rf[:-3]),
                "doc": None,
                "docText": rtext, "files": [], "isFile": True,
                "abstract": str(rfm.get("abstract") or "").strip()
                or re.sub(r"^#[^\n]*\n+", "", rbody).strip() or None,
            }
            self.edges.append({"from": crel, "to": relf,
                               "type": "contains", "note": "",
                               "origin": "tree"})

    def _register_videos(self, crel, cpath, depth):
        """Curated videos: `videos.json` is the database — the
        same law as references.bib, one node per entry
        {key, title, url, speaker, year}; every field but the
        key is optional. A sibling <key>.md note becomes the
        node's own summary; a local <key>.mp4/.webm attachment
        rides along and the built-in player plays it. Platform
        links (YouTube, Vimeo) stay links: the panel embeds
        them there, nothing is ever downloaded. For a YouTube
        entry the PUBLIC card is fetched once and cached: an
        absent speaker falls back to the channel's name, an
        absent title to the video's own, and with no note the
        video's description becomes the summary."""
        data = load_json(os.path.join(cpath, "videos.json"))
        if not isinstance(data, list):
            print("  warning: %s has no videos.json — videos not "
                  "registered" % crel)
            return
        for e in data:
            if not (isinstance(e, dict) and e.get("key")):
                print("  warning: videos entry without a key in %s — "
                      "skipped" % crel)
                continue
            key = str(e["key"])
            nid = crel + "/" + key
            note_path = os.path.join(cpath, key + ".md")
            note = read_text(note_path) \
                if os.path.isfile(note_path) else None
            local = next((key + ext for ext in (".mp4", ".webm", ".m4v")
                          if os.path.isfile(
                              os.path.join(cpath, key + ext))), None)
            if local:
                self._videos[nid] = os.path.join(cpath, local)
            url = str(e.get("url") or "").strip() or None
            platform = None
            if url:
                if re.match(r"https?://(www\.|m\.)?(youtube\.com"
                            r"|youtu\.be)/", url):
                    platform = "YouTube"
                elif re.match(r"https?://(www\.)?vimeo\.com/", url):
                    platform = "Vimeo"
            # a YouTube entry's public self — fetched only when
            # the curator left a gap for it to fill, and never
            # when the build runs offline
            ymeta = {}
            if platform == "YouTube" and not self.offline and (
                    not (e.get("speaker") or "").strip()
                    or not (e.get("title") or "").strip()
                    or not note):
                ymeta = fetch_youtube_meta(
                    url, os.path.join(cpath, ".cache"), key,
                    want=[(not (e.get("speaker") or "").strip()
                           and "channel"),
                          (not (e.get("title") or "").strip()
                           and "title"),
                          (not note and "description")])
            title = str(e.get("title") or "").strip() \
                or (first_heading(note) if note else "") \
                or ymeta.get("title") or key
            self.nodes[nid] = {
                "id": nid, "parent": crel, "depth": depth,
                "path": nid, "kind": VideoNode.kind, "uid": key,
                "title": title,
                "doc": None, "docText": note or ""
                          or (ymeta.get("description") or ""),
                "files": ([key + ".md"] if note else [])
                          + ([local] if local else []),
                "isFile": True,
                # the video's own record — what the detail panel
                # shows when the video opens
                "videoTitle": title,
                "speaker": str(e.get("speaker") or "").strip()
                    or ymeta.get("channel") or None,
                "year": e.get("year") or None,
                "duration": e.get("duration") or None,
                "url": url,
                "platform": platform,
                # a playable local file: the build copies it to
                # data/videos/ and this becomes its served path
                "videoFile": local,
            }
            self.edges.append({"from": crel, "to": nid,
                               "type": "contains", "note": "",
                               "origin": "tree"})

    #: a note's page: an exported document (every note app can
    #: export one), a photographed page, or a scene the canvas
    #: edits
    NOTE_MEDIA = (".pdf", ".png", ".jpg", ".jpeg", ".webp")
    NOTE_SCENE = (".excalidraw",)
    NOTE_BOOK = (".reachnotes",)

    def _register_notes(self, crel, cpath, depth):
        """The reader's own pages: the files ARE the notes. A
        page is a `<key>.pdf` or `<key>.png/.jpg/.webp`, or a
        `<key>.excalidraw` scene. An optional `<key>.md` carries
        the transcription (the node's text and the search's
        reading); `notes.json` may add titles and dates. A note
        without a page file is skipped with a warning, exactly
        as a folder without a .meta is not a node."""
        try:
            names = sorted(os.listdir(cpath))
        except OSError:
            return
        meta = load_json(os.path.join(cpath, "notes.json"))
        entries = {}
        if isinstance(meta, list):
            for e in meta:
                if isinstance(e, dict) and e.get("key"):
                    entries[str(e["key"])] = e
        elif meta is not None:
            print("  warning: %s/notes.json is not a list — "
                  "ignored" % crel)
        # files a notebook or scene references are its attachments,
        # not pages of their own
        referenced = set()
        for name in names:
            stem, ext = os.path.splitext(name)
            if ext.lower() not in (self.NOTE_BOOK + self.NOTE_SCENE):
                continue
            try:
                with open(os.path.join(cpath, name),
                          encoding="utf-8") as fh:
                    holder = json.load(fh)
            except (OSError, ValueError):
                continue
            holders = (holder.get("pages") if isinstance(holder, dict)
                       and isinstance(holder.get("pages"), list)
                       else [holder])
            for hh in holders or []:
                bg = (hh or {}).get("background") or {}
                if bg.get("file"):
                    referenced.add(str(bg["file"]))
                for el in (hh or {}).get("elements") or []:
                    if el.get("file"):
                        referenced.add(str(el["file"]))
        groups = {}
        for name in names:
            full = os.path.join(cpath, name)
            if name.startswith(".") or not os.path.isfile(full):
                continue
            if name in referenced:
                continue
            stem, ext = os.path.splitext(name)
            ext = ext.lower()
            if ext in self.NOTE_MEDIA:
                groups.setdefault(stem, {})["media"] = name
            elif ext in self.NOTE_SCENE:
                groups.setdefault(stem, {})["scene"] = name
            elif ext in self.NOTE_BOOK:
                groups.setdefault(stem, {})["book"] = name
            elif ext == ".md":
                groups.setdefault(stem, {})["note"] = name
        for key in entries:
            g = groups.get(key) or {}
            if not (g.get("media") or g.get("scene")
                    or g.get("book")):
                print("  warning: notes entry %r in %s has no page "
                      "file — skipped" % (key, crel))
        for key in sorted(groups):
            g = groups[key]
            src = g.get("media") or g.get("scene") or g.get("book")
            if not src:
                continue      # a stray .md with no page is no note
            e = entries.get(key) or {}
            nid = crel + "/" + key
            note_name = g.get("note")
            note = read_text(os.path.join(cpath, note_name)) \
                if note_name else None
            title = str(e.get("title") or "").strip() \
                or (first_heading(note) if note else "") \
                or display_title_from_slug(key)
            date = str(e.get("date") or "").strip() or None
            if not date:
                try:
                    date = time.strftime(
                        "%Y-%m-%dT%H:%M:%S",
                        time.localtime(os.path.getmtime(
                            os.path.join(cpath, src))))
                except OSError:
                    date = None
            low = src.lower()
            kind = "pdf" if low.endswith(".pdf") else (
                "scene" if low.endswith(self.NOTE_SCENE[0])
                else "image")
            book = None
            if low.endswith(self.NOTE_BOOK[0]):
                try:
                    with open(os.path.join(cpath, src),
                              encoding="utf-8") as f:
                        book = json.load(f)
                except (OSError, ValueError):
                    print("  warning: %s/%s is not a readable "
                          "notebook — skipped" % (crel, key))
                    continue
                if not isinstance(book, dict) \
                        or not isinstance(book.get("pages"), list):
                    print("  warning: %s/%s has no pages list — "
                          "skipped" % (crel, key))
                    continue
                kind = "notebook"
                # the pages name their own backgrounds, files
                # sitting beside the notebook: they ride into
                # the build together
                for pno, page in enumerate(book["pages"], 1):
                    bg = (page or {}).get("background") or {}
                    f = str(bg.get("file") or "").strip()
                    if not f or bg.get("type") not in ("pdf",
                                                       "image"):
                        continue
                    bpath = os.path.join(cpath, f)
                    if not os.path.isfile(bpath):
                        print("  warning: %s/%s: page %d names a "
                              "missing background %r — the page "
                              "stays blank" % (crel, key, pno, f))
                        continue
                    self._notes_extra[(nid, f)] = bpath
                for page in book["pages"]:
                    for el in (page or {}).get("elements") or []:
                        if el.get("type") != "image":
                            continue
                        f = str(el.get("file") or "").strip()
                        ipath = os.path.join(cpath, f)
                        if f and os.path.isfile(ipath):
                            self._notes_extra[(nid, f)] = ipath
                        elif f:
                            print("  warning: %s/%s names a missing "
                                  "image %r — it stays blank"
                                  % (crel, key, f))
            elif low.endswith(self.NOTE_SCENE[0]):
                try:
                    with open(os.path.join(cpath, src),
                              encoding="utf-8") as fh:
                        scene = json.load(fh)
                except (OSError, ValueError):
                    scene = None
                for el in (scene or {}).get("elements") or []:
                    if el.get("type") != "image":
                        continue
                    f = str(el.get("file") or "").strip()
                    ipath = os.path.join(cpath, f)
                    if f and os.path.isfile(ipath):
                        self._notes_extra[(nid, f)] = ipath
            self._notes[nid] = (os.path.join(cpath, src), src)
            files = [f for f in (note_name, g.get("media"),
                                 g.get("scene"), g.get("book")) if f]
            self.nodes[nid] = {
                "id": nid, "parent": crel, "depth": depth,
                "path": nid, "kind": NotesNode.kind, "uid": key,
                "title": title,
                "doc": None, "docText": note or "",
                "files": files, "isFile": True,
                # the note's own record — what the panel shows
                "noteTitle": title,
                "noteKey": key,
                "noteType": kind,
                "noteDate": date,
                "notePages": (len(book["pages"]) if book
                              else None),
                # the build copies the page or scene into
                # data/notes/ and this becomes its served path
                "noteFile": src,
            }
            self.edges.append({"from": crel, "to": nid,
                               "type": "contains", "note": "",
                               "origin": "index"})

    def _add_edge(self, f, t, typ, note, origin):
        if t is None:
            return
        for end in (f, t):
            if end not in self.nodes and end not in self.declared_files \
                    and end != ".":
                self.dangling.append((end, f))
        self.edges.append({"from": f, "to": t, "type": typ,
                           "note": note or "", "origin": origin})

    def _report(self):
        keep = []
        for e in self.edges:
            if e["from"] in self.nodes and e["to"] in self.nodes:
                keep.append(e)
            elif e["origin"] == "index":
                self.dangling.append((e["to"], e["from"]))
        self.edges = keep
        if self.dangling:
            print("  warning: %d dangling edge endpoints:"
                  % len(self.dangling))
            for end, src in self.dangling[:10]:
                print("    %s (from %s)" % (end, src))

    # -- compile artifacts (__meta__) -------------------------------
    def _sat_kinds(self):
        """Attribute kinds: everything registered that is neither a
        research direction nor the root (literature...) — the same
        notion the webapp's satKinds carries."""
        return {K.kind for K in NODE_KINDS
                if K is not RootNode and K is not DirectionNode}

    def write_meta(self):
        """Per-folder `__meta__`, like node_modules after a node
        compile: every node folder receives `__meta__/node.json`
        with its structural coordinates — layer, position in that
        layer, parent, children (research + attributes) — and the
        entry folder receives `__meta__/graph.json`, the whole-project
        index. Fingerprints are Merkle-style (`fp`: the node's
        compiled content, `treeFp`: content + children's treeFps),
        so two compiles can be diffed cheaply and unchanged subtrees
        identified — the basis for incremental recompiles."""
        stamp = time.strftime("%Y-%m-%dT%H:%M:%S")
        sats = self._sat_kinds()
        # ordered children (contains edges, in crawl order)
        kids = {nid: [] for nid in self.nodes}
        for e in self.edges:
            if e["type"] == "contains" and e["from"] in kids \
                    and e["to"] in self.nodes:
                kids[e["from"]].append(e["to"])
        # position in layer: the crawl is deterministic, so insertion
        # order IS the canonical order
        layerPos, counters = {}, {}
        for nid in self.nodes:
            d = self.nodes[nid]["depth"]
            layerPos[nid] = counters.get(d, 0)
            counters[d] = layerPos[nid] + 1
        # content fingerprints (the compiled node data)
        fp = {}
        for nid, n in self.nodes.items():
            blob = json.dumps(n, sort_keys=True, ensure_ascii=False,
                              default=str).encode()
            fp[nid] = hashlib.sha256(blob).hexdigest()[:16]
        # subtree fingerprints, bottom-up
        treeFp = dict(fp)
        for nid in sorted(self.nodes,
                          key=lambda i: -self.nodes[i]["depth"]):
            h = hashlib.sha256()
            h.update(treeFp[nid].encode())
            for c in sorted(kids[nid]):
                h.update(treeFp[c].encode())
            treeFp[nid] = h.hexdigest()[:16]

        def rec(nid):
            n = self.nodes[nid]
            ch = kids[nid]
            return {
                "id": nid, "kind": n.get("kind"),
                "title": n.get("title"),
                "uid": n.get("uid"),
                "layer": n["depth"], "posInLayer": layerPos[nid],
                "parent": n["parent"],
                "children": ch,
                "researchChildren": [
                    c for c in ch
                    if (self.nodes[c].get("kind") or "") not in sats],
                "attributeChildren": [
                    c for c in ch
                    if (self.nodes[c].get("kind") or "") in sats],
                "isFile": bool(n.get("isFile")),
                "fp": fp[nid], "treeFp": treeFp[nid],
                "compiledAt": stamp,
            }

        # stable writes: only touch files whose content changed (so
        # watchers later see real changes, and mtimes mean something)
        def put(path, obj):
            blob = json.dumps(obj, indent=1, sort_keys=True,
                              ensure_ascii=False) + "\n"
            try:
                with open(path, encoding="utf-8") as f:
                    if f.read() == blob:
                        return
            except OSError:
                pass
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(blob)

        index = {}
        for nid, n in self.nodes.items():
            r = rec(nid)
            index[nid] = r
            if n.get("isFile"):
                continue            # record nodes live in the parent's
            folder = self.base if nid == "." \
                else os.path.join(self.base, nid)
            if not os.path.isdir(folder):
                print("  warning: no folder for %s — meta skipped" % nid)
                continue
            put(os.path.join(folder, "__meta__", "node.json"), r)
        layers = {}
        for nid in sorted(index, key=lambda i: (index[i]["layer"],
                                                index[i]["posInLayer"])):
            layers.setdefault(str(index[nid]["layer"]), []).append(nid)
        counts = {}
        for nid in index:
            k = index[nid]["kind"] or "node"
            counts[k] = counts.get(k, 0) + 1
        put(os.path.join(self.base, "__meta__", "graph.json"), {
            "compiledAt": stamp,
            "root": ".",
            "rootTreeFp": treeFp["."],
            "layers": layers,
            "counts": counts,
            "nodes": index,
        })
        print("meta: %d node folders indexed (%s)"
              % (sum(1 for n in self.nodes.values()
                     if not n.get("isFile")), stamp))
        return self

    # -- output -----------------------------------------------------
    def data(self):
        mi = self.meta.get("meta", {})
        mi = mi if isinstance(mi, dict) else {}
        return {
            "meta": {
                "title": mi.get("title")
                    or self.nodes["."]["title"],
                "subtitle": mi.get("subtitle", ""),
                "goal": self.goal_text,
                "root": ".",
                "entryFolder": self.entry,
                "startCollapsed": [
                    p for p in mi.get("startCollapsed", [])
                    if p in self.nodes
                ],
            },
            "nodes": list(self.nodes.values()),
            "edges": self.edges,
        }

    def _inline_images(self, data):
        """VS Code renders an md image against the workspace it
        sits in; the webapp is self-contained — no project files
        are served — so a local image is embedded as a data URI
        at compile time, resolved from the node's own folder the
        way a .md file resolves it. Remote URLs pass untouched;
        a target that does not resolve (or one too heavy to
        embed) is left for the preview to miss — the same
        honesty as a broken link anywhere."""
        base = self.base
        img_re = re.compile(r'!\[([^\]]*)\]\(([^)]+)\)')
        mimes = {".png": "image/png", ".jpg": "image/jpeg",
                 ".jpeg": "image/jpeg", ".gif": "image/gif",
                 ".webp": "image/webp", ".svg": "image/svg+xml",
                 ".bmp": "image/bmp"}

        def embed(text, ref_dir):
            def sub(m):
                alt, src = m.group(1), m.group(2).strip()
                # remote (and protocol-relative) targets are the
                # browser's to fetch, not ours to inline
                if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", src) \
                        or src.startswith("//"):
                    return m.group(0)
                src = urllib.parse.unquote(src.split()[0])
                for cand in (os.path.join(ref_dir, src),
                             os.path.join(base, src)):
                    if os.path.isfile(cand):
                        mt = mimes.get(
                            os.path.splitext(cand)[1].lower())
                        if not mt or os.path.getsize(cand) \
                                > 8 * 1024 * 1024:
                            return m.group(0)
                        with open(cand, "rb") as f:
                            b64 = base64.b64encode(
                                f.read()).decode("ascii")
                        return "![%s](data:%s;base64,%s)" \
                            % (alt, mt, b64)
                return m.group(0)
            return img_re.sub(sub, text)

        for n in data.get("nodes", []):
            ref = os.path.join(base, n.get("path") or ".")
            if n.get("isFile"):
                ref = os.path.dirname(ref) or base
            for k in ("docText", "abstract"):
                if isinstance(n.get(k), str):
                    n[k] = embed(n[k], ref)
        meta = data.get("meta", {})
        if isinstance(meta.get("goal"), str):
            meta["goal"] = embed(meta["goal"], base)
        return data

    def write(self, outdir):
        os.makedirs(os.path.join(outdir, "data"), exist_ok=True)
        # local videos ride into the build: the built-in player
        # reads them from data/videos/, the one place reach's own
        # server and a static host both serve. Node ids carry
        # slashes (folder paths), file names cannot — the id folds
        # into the name with the one separator no id part uses.
        # This runs BEFORE the payload snapshot: the served path is
        # part of the graph data
        if self._videos:
            vdir = os.path.join(outdir, "data", "videos")
            os.makedirs(vdir, exist_ok=True)
            for nid, src in self._videos.items():
                fname = nid.replace("/", "--") \
                    + os.path.splitext(src)[1]
                shutil.copy2(src, os.path.join(vdir, fname))
                self.nodes[nid]["videoFile"] = "data/videos/" + fname
            print("wrote %s (%d videos)"
                  % (vdir, len(self._videos)))
        # a note's page or scene rides into the build the same
        # way: data/notes/ is the one place both reach's own
        # server and a static host serve. The node's noteFile
        # becomes its served path
        if self._notes:
            ndir = os.path.join(outdir, "data", "notes")
            os.makedirs(ndir, exist_ok=True)
            for nid, (src, name) in self._notes.items():
                ext = os.path.splitext(name)[1].lower()
                fname = nid.replace("/", "--") + ext
                dest = os.path.join(ndir, fname)
                if ext in self.NOTE_BOOK + self.NOTE_SCENE:
                    # rewrite every image element to its served
                    # path, so the viewer needs no naming rule
                    try:
                        with open(src, encoding="utf-8") as fh:
                            doc = json.load(fh)
                        prefix = "data/notes/" + nid.replace(
                            "/", "--") + "--"
                        holders = (doc["pages"] if ext in self.NOTE_BOOK
                                   else [doc])
                        for holder in holders:
                            for el in (holder or {}).get(
                                    "elements") or []:
                                if el.get("type") == "image" \
                                        and el.get("file"):
                                    el["file"] = prefix + os.path.basename(
                                        el["file"])
                        with open(dest, "w", encoding="utf-8") as fh:
                            json.dump(doc, fh, separators=(",", ":"))
                    except (OSError, ValueError, KeyError):
                        shutil.copy2(src, dest)
                else:
                    shutil.copy2(src, dest)
                self.nodes[nid]["noteFile"] = "data/notes/" + fname
            for (nid, name), src in self._notes_extra.items():
                fname = nid.replace("/", "--") + "--" + name
                shutil.copy2(src, os.path.join(ndir, fname))
            print("wrote %s (%d notes)"
                  % (ndir, len(self._notes)))
        data = self._inline_images(self.data())
        ipath = os.path.join(outdir, "index.html")
        jpath = os.path.join(outdir, "data", "graph.json")
        with open(jpath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False)
        jspath = os.path.join(outdir, "data", "graph-data.js")
        with open(jspath, "w", encoding="utf-8") as f:
            f.write("// generated by crawler.py — do not edit\n")
            f.write("window.GRAPH_DATA = ")
            json.dump(data, f, ensure_ascii=False)
            f.write(";\n")
        ppath = os.path.join(outdir, "data", "pdfs.json")
        with open(ppath, "w", encoding="utf-8") as f:
            json.dump(self._pdfs, f, ensure_ascii=False)
        print("wrote %s (%d readable)" % (ppath, len(self._pdfs)))
        print("nodes: %d  edges: %d" % (len(data["nodes"]),
                                        len(data["edges"])))
        print("wrote %s" % jpath)
        print("wrote %s" % jspath)
        # stamp the build from the FULL payload so any content change
        # busts the browser cache (index.html carries ?v=<stamp>)
        with open(jspath, "rb") as f:
            stamp = hashlib.sha256(f.read()).hexdigest()[:12]
        if os.path.exists(ipath):
            with open(ipath, encoding="utf-8") as f:
                html = f.read()
            # search engines index the built page, and the template's
            # head is generic — stamp the project's own title and a
            # one-line description into it so a result reads like the
            # project, not like "reach"
            html = self._stamp_seo(html)
            html = re.sub(r'data/graph-data\.js(\?v=\w*)?',
                          "data/graph-data.js?v=" + stamp, html)
            html = self._version_modules(outdir, html)
            # the stylesheet rides the same content-hash language:
            # a changed style.css always gets a fresh URL, so no
            # browser cache can replay an old look (the one link
            # the import map cannot reach)
            cpath = os.path.join(outdir, "style.css")
            if os.path.exists(cpath):
                with open(cpath, "rb") as f:
                    cstamp = hashlib.sha256(f.read()).hexdigest()[:12]
                html = re.sub(r'"style\.css(\?v=\w*)?"',
                              '"style.css?v=' + cstamp + '"', html)
            with open(ipath, "w", encoding="utf-8") as f:
                f.write(html)
        return jpath

    @staticmethod
    def _escape_attr(text):
        return (text.replace("&", "&amp;").replace("<", "&lt;")
                    .replace(">", "&gt;").replace('"', "&quot;"))

    @staticmethod
    def _first_paragraph(doc_text):
        """The first plain-text paragraph of a .meta body, as a
        one-line description for the search engines. Heading lines
        are skipped; the paragraph ends at the next heading, blank
        line, or list/table row."""
        lines = []
        for line in (doc_text or "").splitlines():
            stripped = line.strip()
            if not stripped or stripped.startswith(("#", "-", "*", ">",
                                                    "|")) \
                    or re.match(r"^\d+[.)] ", stripped):
                if lines:
                    break
                continue
            lines.append(stripped)
        text = " ".join(lines)
        text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)  # links
        text = re.sub(r"[*_`]", "", text)                     # emphasis
        return re.sub(r"\s+", " ", text).strip()

    def _stamp_seo(self, html):
        title = self.nodes["."].get("title")
        if title:
            html = re.sub(r"<title>.*?</title>",
                          "<title>%s</title>"
                          % self._escape_attr(title),
                          html, count=1, flags=re.S)
        description = self._first_paragraph(
            self.nodes["."].get("docText"))
        if description:
            if len(description) > 300:
                description = \
                    description[:297].rsplit(" ", 1)[0] + "…"
            escaped = self._escape_attr(description)
            if re.search(r'<meta name="description"', html):
                html = re.sub(r'<meta name="description"[^>]*>',
                              '<meta name="description" '
                              'content="%s">' % escaped,
                              html, count=1)
            else:
                html = html.replace(
                    '<meta name="viewport" '
                    'content="width=device-width, initial-scale=1">',
                    '<meta name="viewport" '
                    'content="width=device-width, initial-scale=1">\n'
                    '<meta name="description" content="%s">' % escaped,
                    1)
        return html

    @staticmethod
    def _version_modules(outdir, html):
        """Content-hash every ES module of the webapp: an import map
        sends each module URL to <path>?v=<hash>, and the entry script
        is stamped the same way. Changed code always gets a new URL,
        so no browser cache can replay an old module."""
        imports = {}
        for dp, dns, fns in os.walk(outdir):
            dns[:] = sorted(d for d in dns if d not in ("data", "vendor")
                            and not d.startswith("."))
            for fn in sorted(fns):
                if not fn.endswith(".js"):
                    continue
                full = os.path.join(dp, fn)
                rel = os.path.relpath(full, outdir).replace(os.sep, "/")
                with open(full, "rb") as f:
                    h = hashlib.sha256(f.read()).hexdigest()[:10]
                imports["./" + rel] = "./%s?v=%s" % (rel, h)
        imap = json.dumps({"imports": imports}, indent=1)
        html = re.sub(
            r'(<script type="importmap" id="reach-modules">).*?(</script>)',
            lambda m: m.group(1) + imap + m.group(2), html, flags=re.S)
        if "./config.js" in imports:
            html = re.sub(r'src="config\.js(\?v=\w*)?"',
                          'src="%s"' % imports["./config.js"][2:], html)
        return html


class _NoCacheHandler(SessionMixin, SimpleHTTPRequestHandler):
    """Dev server: never let the browser replay a stale build.
    /pdf/<node id> serves a paper's pdf: a corpus file when one
    exists, else the arXiv original, downloaded on first request
    and cached under data/.pdf-cache/.
    /~session/* is the live viewer bridge (reach/session.py)."""
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        SimpleHTTPRequestHandler.end_headers(self)

    def do_GET(self):
        if self._session_route("GET"):
            return
        if self.path.startswith("/pdf/"):
            return self._pdf(urllib.parse.unquote(self.path[5:]))
        SimpleHTTPRequestHandler.do_GET(self)

    def do_HEAD(self):
        # the panel asks before it mounts a viewer: a 200 here
        # means the pdf is servable (an uncached arXiv one is
        # downloaded right now, so the answer is honest)
        if self.path.startswith("/pdf/"):
            return self._pdf(urllib.parse.unquote(self.path[5:]),
                             head=True)
        SimpleHTTPRequestHandler.do_HEAD(self)

    def do_POST(self):
        if self._session_route("POST"):
            return
        self._not_found("POST is only answered under /~session/")

    def _not_found(self, msg):
        body = msg.encode("utf-8")
        self.send_response(404)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_pdf(self, path, head=False):
        self.send_response(200)
        self.send_header("Content-Type", "application/pdf")
        self.send_header("Content-Length", str(os.path.getsize(path)))
        self.end_headers()
        if not head:
            with open(path, "rb") as f:
                self.wfile.write(f.read())

    def _pdf(self, nid, head=False):
        try:
            with open(os.path.join("data", "pdfs.json"),
                      encoding="utf-8") as f:
                entries = json.load(f)
        except OSError:
            return self._not_found("no pdf manifest (rebuild)")
        e = entries.get(nid)
        if not e:
            return self._not_found("no pdf for " + nid)
        if e.get("local") and os.path.isfile(e["local"]):
            return self._send_pdf(e["local"], head)
        aid = e.get("arxiv")
        if not aid:
            return self._not_found("no pdf source for " + nid)
        cache = os.path.join("data", ".pdf-cache", aid + ".pdf")
        if not os.path.isfile(cache):
            try:
                pdf = _http_bytes("https://arxiv.org/pdf/" + aid)
            except Exception as ex:
                return self._not_found(
                    "could not fetch the pdf for %s (%s)" % (aid, ex))
            if b"%PDF" not in pdf[:1024]:
                return self._not_found(
                    "arXiv did not serve a pdf for " + aid)
            os.makedirs(os.path.dirname(cache), exist_ok=True)
            with open(cache, "wb") as f:
                f.write(pdf)
        self._send_pdf(cache, head)


def _lan_ip():
    """A best-effort LAN address for the "open this on the
    tablet" hint. No packet is sent; the socket only picks the
    route's own source address."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except OSError:
        return None


def serve(webdir, port, project_root=None, watch=False,
          host="127.0.0.1"):
    # the bridge is built over the ABSOLUTE outdir: serve chdirs
    # into it, and the watcher (which recompiles into it) and the
    # stamp endpoint must survive that move
    outdir = os.path.abspath(webdir)
    bridge = session.Bridge(outdir)
    _NoCacheHandler.bridge = bridge
    # the notes routes write the reader's pages back into the
    # project this serve compiled from
    _NoCacheHandler.project_root = project_root
    if watch and project_root:
        session.Watcher(project_root, outdir, bridge).start()
        print("watching %s — every quiet change recompiles and "
              "reaches the connected viewers" % project_root)
    os.chdir(outdir)
    # threaded: one slow /pdf/ fetch (an arXiv download) must never
    # queue every other request behind it — the browser stays live
    httpd = ThreadingHTTPServer((host, port), _NoCacheHandler)
    # the URL a browser should open: loopback by default; when
    # the server was opened to the network (an iPad uploading a
    # page), name the address the tablet can dial
    if host == "0.0.0.0":
        lan = _lan_ip()
        url = "http://%s:%d/index.html" % (lan or "127.0.0.1", port)
        print("reachable on your network: open %s on the tablet "
              "(a trusted network only)" % url)
    else:
        url = "http://%s:%d/index.html" % (host, port)
    print("serving %s at %s (Ctrl+C to stop)" % (outdir, url))
    threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nstopped")


def print_tree(g):
    """`reach <project> --tree`: the whole graph as a tree, the
    way the agent needs to SEE it — the folder structure, plus
    every declared additional edge (.edges / GRAPH.json) merged
    in: under each related node the target appears as `name*` —
    a REFERENCE, meaning the node's contents live somewhere
    else in the tree, but it belongs here too. `*` lines are
    terminal (no recursion): the node recurses at its own home.
    File satellites (literature, code) stay out — the tree shows
    folders, the way `tree` does."""
    sat = {"literature", "code"}
    kids = {}                          # parent id -> [folder node ids]
    for nid, n in g.nodes.items():
        if n["kind"] in sat:
            continue
        kids.setdefault(n["parent"], []).append(nid)
    refs = {}                          # node id -> [(target id, type)]
    for e in g.edges:
        if e["origin"] != "index" or e["type"] == "cites":
            continue
        f, t = e["from"], e["to"]
        if f not in g.nodes or t not in g.nodes \
                or g.nodes[f]["kind"] in sat \
                or g.nodes[t]["kind"] in sat \
                or t in kids.get(f, ()):   # already a child there
            continue
        refs.setdefault(f, []).append((t, e["type"]))

    def name(nid):
        return nid.rsplit("/", 1)[-1] if nid != "." \
            else (g.entry or ".")

    lines = [name(".")]

    def walk(nid, prefix):
        entries = [(c, None) for c in kids.get(nid, [])] \
            + list(refs.get(nid, []))
        for i, (c, rtype) in enumerate(entries):
            last = i == len(entries) - 1
            label = name(c) + ("* (%s)" % rtype if rtype else "")
            lines.append(prefix + ("└── " if last else "├── ")
                         + label)
            if rtype is None:               # references are terminal
                walk(c, prefix + ("    " if last else "│   "))

    walk(".", "")
    print("\n".join(lines))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project_root")
    ap.add_argument("-o", "--out", default=os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "webapp"))
    ap.add_argument("--serve", nargs="?", const=8734, type=int,
                    help="serve the webapp after writing (optionally a "
                         "port number)")
    ap.add_argument("--host", default="127.0.0.1",
                    help="with --serve: the interface to bind "
                         "(0.0.0.0 opens the graph, and the notes "
                         "upload, to your network; a trusted one)")
    ap.add_argument("--watch", action="store_true",
                    help="with --serve: recompile the project on every "
                         "quiet change and push live updates to "
                         "connected viewers (the agent-side /~session "
                         "bridge answers on the same port)")
    ap.add_argument("--tree", action="store_true",
                    help="print the whole graph as a tree — folders plus "
                         "declared additional edges as `name*` "
                         "references — and exit")
    a = ap.parse_args()
    root = os.path.abspath(a.project_root)
    if not os.path.isfile(os.path.join(root, "GOAL.md")):
        print("warning: no GOAL.md in %s — the project charter (★) "
              "will be empty" % root, file=sys.stderr)
    if a.tree:
        # offline: the tree is structure, not content — no
        # network round-trips, just a fast merge view
        print_tree(Graph(root, offline=True).crawl())
        return
    print("crawling %s (entry folder: %s)"
          % (root, find_entry(root) or "NOT FOUND"))
    g = Graph(root).crawl()
    g.write(a.out)
    g.write_meta()
    if a.serve or a.watch:
        # --watch is live update THROUGH a serve: without a port
        # there is no channel to push through, so it implies the
        # default one
        serve(a.out, a.serve or 8734, project_root=root,
              watch=a.watch, host=a.host)


if __name__ == "__main__":
    main()
