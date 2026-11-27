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

Every folder under the entry folder is a node; the tree is the
skeleton; index files (.meta, .edges, node.json, GRAPH.json) add
metadata and typed cross-edges. Folders may belong to several
families conceptually — that is expressed with cross-edges, which
is the point of drawing a graph.

Usage:
  uv run reach <project-root> [-o <webapp-dir>] [--serve [PORT]]

Zero third-party dependencies. Python 3.9+.
"""
import argparse
import hashlib
import json
import os
import re
import ssl
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import webbrowser
from http.server import HTTPServer, SimpleHTTPRequestHandler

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
class DirectionNode(Node):
    """Default: a research direction / subproblem folder."""
    kind = "direction"
    display = "Direction"


@register
class ExperimentNode(Node):
    """The agent's own experiments for the folder containing the
    reserved `_experiments` folder. Each SUBFOLDER inside becomes
    one experiment node; its .meta front matter carries id/status/
    summary, its description text is the node's content."""
    kind = "experiment"
    display = "Experiment"
    folder_names = ("_experiments",)


@register
class ClaimNode(Node):
    """The formalized outcomes of a research node's experiments —
    the bubble: novel claims packed from run results. Each
    subfolder of the reserved `_claims` folder is one claim node;
    its .meta front matter carries id/type/status/summary, its
    body IS the claim statement. `type` (the work-level field)
    lives here: hypothesis | finding | open-question | limitation.
    Proofs and machine verifications (Lean etc.) are the claim's
    attached artifacts (proof.md, _code/, _output/)."""
    kind = "claim"
    display = "Claim"
    folder_names = ("_claims",)
    type_names = ("hypothesis", "finding", "open-question",
                  "limitation")


#: the well-defined status set (FORMAT.md); a node's status must be
#: one of these — all nuance lives in the description prose
STATUSES = {
    "scouting",     # being scoped; no registered claims yet
    "probing",      # probes in flight
    "registered",   # preregistration frozen; awaiting a run
    "in-flight",    # a run is executing right now
    "landed",       # results landed and adjudicated
    "closed",       # finished — negative or positive, content frozen
    "parked",       # deliberately not pursued; findings preserved
    "superseded",   # replaced by another node
    "user-gated",   # waiting on the user's decision
    "dormant",      # alive on mandate but no active work
}


def check_origin(node_id, origin):
    if origin and origin not in ("established", "novel"):
        print("  warning: %s: origin %r is not 'established' or "
              "'novel'" % (node_id, origin))


def check_status(node_id, status):
    if status and status not in STATUSES:
        print("  warning: %s: status %r is not in the defined set "
              "(FORMAT.md § statuses)" % (node_id, status))


CLAIM_STATUSES = {"registered", "in-flight", "landed", "closed"}


def check_claim(node_id, origin, status):
    """D14: claim statuses belong to the agent's own (novel) lines —
    an established node never carries them."""
    if origin == "established" and status in CLAIM_STATUSES:
        print("  warning: %s: established nodes take only live "
              "context states — %r is a claim status; open a novel "
              "sub-node for the agent's own line"
              % (node_id, status))


@register
class CodeNode(Node):
    """The executable artifacts of the folder containing the reserved
    `_code` folder — scripts, notebooks, run logs. Each FILE inside
    is one code record (title = its filename, body = the file).
    Inside experiment and claim folders `_code/` remains an artifact
    folder (files ride along with the owning node, nothing is
    drawn); as a direct child of a research node it is an attribute
    bundle, like _literature/_experiments/_claims."""
    kind = "code"
    display = "Code"
    folder_names = ("_code",)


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
        self._lit_refs = []      # (node id, [referenced keys])
        self._uid = {}           # declared stable id -> node id
        self._pending_edges = [] # (rel, edge) — resolved after the walk
        self._names = {}          # folder name -> [occurrences]
        self._alias_rels = set()  # rels the walk skips (aliases)
        self._alias_edges = []    # (alias parent rel, canonical rel)

    # -- metadata merge (convention < node.json < GRAPH.json) -------
    def meta_for(self, rel, folder, files):
        m = {"type": None, "title": None, "status": None,
             "summary": None, "doc": None, "hide": False}
        nj = load_json(os.path.join(folder, "node.json"))
        if isinstance(nj, dict):
            m.update({k: nj[k] for k in m if k in nj})
        # .meta front matter (machine metadata; the description
        # below it is the node's content)
        fm, _ = parse_front_matter(
            read_text(os.path.join(folder, ".meta")))
        for k in ("title", "type", "status", "summary", "source"):
            if fm.get(k):
                m[k] = fm[k]
        if fm.get("type") == "direction":
            # research nodes carry their kind by convention; a
            # redundant type is a legacy artefact — drop it
            m["type"] = None
        m["uid"] = fm.get("id") or None
        m["origin"] = fm.get("origin") or None
        check_origin(rel, m["origin"])
        check_status(rel, fm.get("status"))
        check_claim(rel, m["origin"], fm.get("status"))
        if str(fm.get("hide", "")).lower() == "true":
            m["hide"] = True
        gm = self.meta.get("nodes", {}).get(rel)
        if isinstance(gm, dict):
            m.update({k: gm[k] for k in m if k in gm})
        # conventions
        if not m["title"]:
            info = read_text(os.path.join(folder, ".meta"), 4000)
            m["title"] = first_heading(info) \
                or display_title_from_slug(os.path.basename(rel))
        if not m["doc"]:
            names = sorted(files)
            if os.path.isfile(os.path.join(folder, ".meta")):
                m["doc"] = ".meta"
            elif names and not record_kind_for_folder(
                    os.path.basename(rel)):
                m["doc"] = next((n for n in names if n.endswith(".md")),
                                None)
        return m

    # -- folder-name identity (cross-references) --------------------
    def _scan_names(self, folder, rel):
        """Pre-walk scan for folder-name identity: the NAME of a
        research folder is its project-wide id (FORMAT.md §
        Cross-references) — two folders with the same name are ONE
        node. This pass records every identity-eligible occurrence;
        _resolve_names() then picks the one contentful occurrence
        per name (the canonical) and the aliases, which the main
        walk skips: walking an alias symlink would duplicate the
        canonical's whole subtree under a second path.

        Scope: research folders only — framework `_`-folders and
        the records inside them keep path identity, as today. The
        emptiness test mirrors the walk's scaffold rule exactly
        (`.gitkeep` is the commit-marker, `.DS_Store` is Finder
        noise) so the two passes can never disagree about a
        folder."""
        try:
            entries = sorted(os.listdir(folder))
        except OSError:
            return
        for name in entries:
            p = os.path.join(folder, name)
            if name in self.ignore or name.startswith(".") \
                    or not os.path.isdir(p):
                continue
            if name.startswith("_") \
                    or kind_for_folder(name) is not DirectionNode:
                continue       # framework-named, or a records folder
            crel = "%s/%s" % (rel, name) if rel != "." else name
            kids = os.listdir(p)
            empty = not any(k for k in kids
                            if os.path.isdir(os.path.join(p, k))) \
                and set(kids) <= {".gitkeep", ".DS_Store"}
            self._names.setdefault(name, []).append({
                "rel": crel, "parent": rel,
                "link": os.path.islink(p), "empty": empty})
            if not empty:
                self._scan_names(p, crel)

    def _resolve_names(self):
        """Folder-name identity (see _scan_names): one name, one
        node. Exactly one contentful local occurrence is the
        CANONICAL — it provides the node's whole content and
        placement (its path stays the node's id, its ring stays its
        ring). Every empty or symlink occurrence of the name is an
        ALIAS: not a node, just a second parent — the crawl emits an
        `also-contains` edge from the alias's folder to the
        canonical node, which the webapp draws like any cross-link:
        one arc pointing at the single node.

        Conflicts and cycles are COMPILATION ERRORS. Two contentful
        folders with one name is near-always a mistake — which
        content would win? And an alias may not attach a node that
        sits inside its own subtree: the merged parent graph (tree
        parents + alias parents) must stay acyclic, or a node would
        become its own ancestor."""
        errs = []
        for name, occ in sorted(self._names.items()):
            if len(occ) < 2:
                continue
            canon = [o for o in occ
                     if not o["empty"] and not o["link"]]
            alias = [o for o in occ if o["empty"] or o["link"]]
            if not canon:
                if not any(o["link"] for o in occ):
                    print("  warning: folder name %r occurs %d times, "
                          "all empty — no content anywhere; nothing is "
                          "drawn (fill one, or remove the copies)"
                          % (name, len(occ)))
                continue
            if len(canon) > 1:
                errs.append(
                    "folder name %r carries content in %d places — "
                    "one name is one node: keep exactly one contentful "
                    "folder and make the others empty (aliases):\n%s"
                    % (name, len(canon),
                       "\n".join("    " + o["rel"] for o in canon)))
                continue
            c = canon[0]["rel"]
            for a in alias:
                self._alias_edges.append((a["parent"], c))
                self._alias_rels.add(a["rel"])
        # cycles: every cycle must cross an alias edge, so it
        # suffices to check per edge: if the canonical is reachable
        # from the alias's parent by walking UP (tree parents +
        # alias parents), the alias would make it its own ancestor
        par = {}
        for occ in self._names.values():
            for o in occ:
                par.setdefault(o["rel"], []).append(o["parent"])
        for p, c in self._alias_edges:
            par.setdefault(c, []).append(p)
        for p, c in self._alias_edges:
            if p == c:
                errs.append(
                    "folder named %r sits inside its own canonical "
                    "folder — an alias cannot attach a node to itself"
                    % c.rsplit("/", 1)[-1])
                continue
            seen, stack = {p}, [p]
            while stack:
                cur = stack.pop()
                for q in par.get(cur, []):
                    if q == "." or q in seen:
                        continue
                    if q == c:
                        errs.append(
                            "alias at %s would make %r its own ancestor "
                            "— a cross-reference may not sit inside the "
                            "canonical's subtree (cycle: %s / %s)"
                            % (p, c, c, p))
                        stack = []
                        break
                    seen.add(q)
                    stack.append(q)
        if errs:
            sys.exit("error: cross-references — %d conflict(s):\n  %s"
                      % (len(errs), "\n  ".join(errs)))
        if self._alias_edges:
            print("  cross-references: %d alias parent(s) resolved"
                  % len(self._alias_edges))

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

        # folder-name identity (cross-references) resolves BEFORE
        # the walk: the walk must know which same-named folders are
        # aliases (it skips them — their content belongs to the
        # canonical elsewhere)
        self._scan_names(self.base, ".")
        self._resolve_names()

        # the root node: the entry folder's .meta (same file name
        # as every other node's description file)
        rmeta = self.meta.get("nodes", {}).get(".", {}) or {}
        rfm, root_text = parse_front_matter(
            read_text(os.path.join(self.base, ".meta")))
        if rfm.get("id"):
            self._uid[rfm["id"]] = "."
        root_files = [f for f in sorted(os.listdir(self.base))
                      if f != ".meta"
                      and os.path.isfile(os.path.join(self.base, f))]
        self.summary_doc = None
        sp = os.path.join(self.base, ".summary")
        if os.path.isfile(sp):
            self.summary_doc = read_text(sp)
        self.nodes["."] = {
            "id": ".", "parent": None, "depth": 0, "path": ".",
            "kind": RootNode.kind, "uid": rfm.get("id"),
            "origin": rfm.get("origin"),
            "type": rmeta.get("type", "goal"),
            "title": rmeta.get("title") or first_heading(root_text)
            or mi.get("title") or self.entry,
            "status": rfm.get("status") or rmeta.get("status"),
            "summary": rmeta.get("summary"),
            "doc": ".meta", "docText": root_text,
            "summaryDoc": self.summary_doc,
            "files": root_files, "isFile": False,
        }
        self._walk(self.base, ".", 1)

        # cross-reference aliases: each empty/symlink twin of a
        # contentful folder parents the merged node — one
        # `also-contains` edge per alias (endpoints are real nodes
        # now; the webapp draws them like cross-links: one arc
        # pointing at the single node)
        for p, c in self._alias_edges:
            self._add_edge(p, c, "also-contains", "", "tree")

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
        # scaffold rule: a folder with no real content (nothing but
        # .gitkeep; .DS_Store is Finder noise, never content) is
        # not a node yet — it becomes one when filled
        def is_scaffold(name):
            p = os.path.join(folder, name)
            if not os.path.isdir(p) or name in self.ignore:
                return False
            kids = os.listdir(p)
            return not any(k for k in kids
                           if os.path.isdir(os.path.join(p, k))) \
                and set(kids) <= {".gitkeep", ".DS_Store"}
        dirs = [e for e in dirs if not is_scaffold(e)]
        for name in dirs:
            crel = "%s/%s" % (rel, name) if rel != "." else name
            cpath = os.path.join(folder, name)
            if crel in self._alias_rels:
                # a cross-reference alias: a same-named contentful
                # folder elsewhere IS the node (carries all its
                # content and placement); this folder's only role
                # is parenting it — the also-contains edge,
                # resolved by the pre-walk scan
                continue
            cfiles = [f for f in sorted(os.listdir(cpath))
                      if f != ".meta"
                      and os.path.isfile(os.path.join(cpath, f))]
            K = kind_for_folder(name)          # registered node kind
            m = self.meta_for(crel, cpath, cfiles)
            if not m["title"]:
                m["title"] = display_title_from_slug(name)
            summary_doc = read_text(os.path.join(cpath, ".summary")) \
                if os.path.isfile(os.path.join(cpath, ".summary")) \
                else None
            doc_text = parse_front_matter(
                read_text(os.path.join(cpath, ".meta")))[1] \
                if m["doc"] == ".meta" \
                else (read_text(os.path.join(cpath, m["doc"])) if m["doc"]
                      else "")
            self.nodes[crel] = {
                "id": crel, "parent": rel, "depth": depth,
                "path": crel, "kind": K.kind, "uid": m.get("uid"),
                "origin": m.get("origin"), "type": m["type"],
                "title": m["title"],
                "status": m["status"], "summary": m["summary"],
                "source": m.get("source"),
                "doc": m["doc"], "docText": doc_text,
                "summaryDoc": summary_doc,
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
            elif K is ExperimentNode:
                self._register_experiments(crel, cpath, depth + 1)
            elif K is ClaimNode:
                self._register_claims(crel, cpath, depth + 1)
            elif K is CodeNode:
                self._register_code(crel, cpath, depth + 1)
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
                        "type": RK.kind,
                        "title": first_heading(rtext)
                        or display_title_from_slug(rf.rsplit(".", 1)[0]),
                        "status": None, "summary": None, "doc": None,
                        "docText": rtext, "files": [], "isFile": True,
                    }
                    self.edges.append({"from": crel, "to": relf,
                                       "type": "contains", "note": "",
                                       "origin": "tree"})
            if K in (LiteratureNode, ExperimentNode, ClaimNode,
                     CodeNode):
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
                    "path": relf, "type": fm.get("type"),
                    "title": title, "status": fm.get("status"),
                    "summary": fm.get("summary"), "doc": None,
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
        # warm the whole bundle's abstract cache in a couple of
        # batched requests before the per-entry loop
        wanted = []
        for e in bib:
            aid = arxiv_id_from(e["fields"].get("url") or "")
            if aid:
                wanted.append((aid, os.path.join(
                    cpath, ".cache", e["key"] + ".txt")))
        if not self.offline:
            fetch_arxiv_many(wanted)
        for e in bib:
            f = e["fields"]
            nid = crel + "/" + e["key"]
            note = os.path.join(cpath, e["key"] + ".md")
            note_text = read_text(note) if os.path.isfile(note) else ""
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
            abstract = ""
            if note_text:
                nfm, nbody = parse_front_matter(note_text)
                abstract = str(nfm.get("abstract") or "").strip() \
                    or re.sub(r"^#[^\n]*\n+", "", nbody).strip()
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
                "type": LiteratureNode.kind,
                "uid": e["key"],
                "title": title,
                "status": None, "summary": summary,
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
                "type": LiteratureNode.kind,
                "title": first_heading(rtext)
                or display_title_from_slug(rf[:-3]),
                "status": None, "summary": None, "doc": None,
                "docText": rtext, "files": [], "isFile": True,
                "abstract": str(rfm.get("abstract") or "").strip()
                or re.sub(r"^#[^\n]*\n+", "", rbody).strip() or None,
            }
            self.edges.append({"from": crel, "to": relf,
                               "type": "contains", "note": "",
                               "origin": "tree"})

    def _register_code(self, crel, cpath, depth):
        """Reserved `_code` folder: one FILE = one code record —
        scripts, notebooks, logs, raw outputs (title = filename,
        body = the file). No front matter, no recursion: the
        folder's listing is its content."""
        for rf in sorted(os.listdir(cpath)):
            p = os.path.join(cpath, rf)
            if not os.path.isfile(p) or rf in self.ignore:
                continue
            relf = crel + "/" + rf
            self.nodes[relf] = {
                "id": relf, "parent": crel, "depth": depth,
                "path": relf, "kind": CodeNode.kind,
                "uid": None, "origin": None, "type": CodeNode.kind,
                "title": rf,
                "status": None, "summary": None, "source": None,
                "doc": None, "docText": read_text(p), "files": [],
                "isFile": True,
            }
            self.edges.append({"from": crel, "to": relf,
                               "type": "contains", "note": "",
                               "origin": "tree"})

    def _register_experiments(self, crel, cpath, depth):
        """Reserved `_experiments` folder: one SUBFOLDER = one
        experiment node — the layer where the agent's own progress
        lives. The subfolder's canonical layout speaks for itself:
        `.meta` (identity + short what-was-found abstract), GOAL.md
        (the frozen goal formulation, pre-registered), CONTEXT.md
        (what is known going in), LOG.md (the dated log of
        tests/results), `_code/` (executables), `_output/` (run
        artifacts). All are attached to the node's data and file
        list; nothing points at them in prose.

        Recursion: an experiment folder that itself contains
        `_experiments/` is a GROUP — shared `_code/` at the group
        level, and its sub-experiments are the instantiations."""
        self._register_experiment_children(crel, cpath, depth)

    def _register_experiment_children(self, crel, cpath, depth):
        for sf in sorted(os.listdir(cpath)):
            p = os.path.join(cpath, sf)
            if not os.path.isdir(p) or sf in self.ignore \
                    or sf.startswith("."):
                continue
            nid = "%s/%s" % (crel, sf)
            if os.path.isfile(os.path.join(p, ".meta")):
                fm, content = parse_front_matter(
                    read_text(os.path.join(p, ".meta")))
            else:
                fm, content = {}, ""
            files = [fn for fn in sorted(os.listdir(p))
                     if not fn.startswith(".")
                     and os.path.isfile(os.path.join(p, fn))]

            def reserved(name):
                q = os.path.join(p, name)
                return read_text(q) if os.path.isfile(q) else None

            goal_doc, context_doc, log_doc, summary_doc = (
                reserved(".goal"), reserved(".context"),
                reserved(".log"), reserved(".summary"))
            status = fm.get("status")
            check_status(nid, status)
            if fm.get("origin"):
                print("  warning: %s: origin is a research-node axis — "
                      "experiments are inherently the agent's own work; "
                      "the origin key is unused here" % nid)
            # the schema dotfiles are required — missing ones warn,
            # status-aware (.log comes with the run, .summary with
            # the landing)
            missing = [name for name in (".meta", ".goal", ".context")
                       if not os.path.isfile(os.path.join(p, name))]
            if status not in (None, "registered", "scouting") \
                    and not os.path.isfile(os.path.join(p, ".log")):
                missing.append(".log")
            if status == "landed" \
                    and not os.path.isfile(os.path.join(p, ".summary")):
                missing.append(".summary")
            if missing:
                print("  warning: %s: missing schema file(s): %s"
                      % (nid, ", ".join(missing)))
            self.nodes[nid] = {
                "id": nid, "parent": crel, "depth": depth,
                "path": nid, "kind": ExperimentNode.kind,
                "uid": fm.get("id"), "origin": fm.get("origin"),
                "type": fm.get("type"),
                "title": fm.get("title") or first_heading(content)
                or display_title_from_slug(sf),
                "status": status, "summary": fm.get("summary"),
                "source": fm.get("source"),
                "doc": ".meta" if content else None,
                "docText": content,
                "goalDoc": goal_doc, "contextDoc": context_doc,
                "logDoc": log_doc, "summaryDoc": summary_doc,
                "files": files, "isFile": False,
            }
            if fm.get("id"):
                if fm["id"] in self._uid:
                    print("  warning: duplicate node id %r (%s) — the "
                          "first occurrence wins"
                          % (fm["id"], self._uid[fm["id"]]))
                else:
                    self._uid[fm["id"]] = nid
            self.edges.append({"from": crel, "to": nid,
                               "type": "contains", "note": "",
                               "origin": "tree"})
            # recursion: a nested _experiments/ makes this
            # experiment a GROUP (shared _code/ at group level;
            # the children are its instantiations)
            sub = os.path.join(p, "_experiments")
            if os.path.isdir(sub):
                self._register_experiment_children(nid, sub,
                                                   depth + 1)
            ej = load_json(os.path.join(p, ".edges"))
            if isinstance(ej, list):
                for e in ej:
                    if isinstance(e, dict) and "to" in e:
                        self._pending_edges.append((nid, e))

    def _register_claims(self, crel, cpath, depth):
        """Reserved `_claims` folder: one SUBFOLDER = one claim
        node. The body of its .meta IS the claim statement (frozen
        at registration); `type` selects the work-level class
        (hypothesis/finding/open-question/limitation); proofs and
        machine verifications (Lean etc.) ride along as artifacts
        (proof.md, _code/, _output/)."""
        for sf in sorted(os.listdir(cpath)):
            p = os.path.join(cpath, sf)
            if not os.path.isdir(p) or sf in self.ignore \
                    or sf.startswith("."):
                continue
            nid = "%s/%s" % (crel, sf)
            if os.path.isfile(os.path.join(p, ".meta")):
                fm, content = parse_front_matter(
                    read_text(os.path.join(p, ".meta")))
            else:
                fm, content = {}, ""
            files = [fn for fn in sorted(os.listdir(p))
                     if fn != ".meta"
                     and os.path.isfile(os.path.join(p, fn))]
            ctype = fm.get("type")
            if ctype:
                print("  warning: %s: claims have no type — a claim is "
                      "the wrap-up of a finished leaf; hypotheses/ideas "
                      "are research nodes; findings/formalizations/"
                      "proofs/limitations are the claim's parts"
                      % nid)
            status = fm.get("status")
            check_status(nid, status)
            if fm.get("origin"):
                print("  warning: %s: origin unused on claims — a "
                      "claim is by definition the agent's own" % nid)
            self.nodes[nid] = {
                "id": nid, "parent": crel, "depth": depth,
                "path": nid, "kind": ClaimNode.kind,
                "uid": fm.get("id"), "origin": None,
                "type": None,
                "title": fm.get("title") or first_heading(content)
                or display_title_from_slug(sf),
                "status": status, "summary": fm.get("summary"),
                "source": fm.get("source"),
                "doc": ".meta" if content else None,
                "docText": content, "files": files, "isFile": False,
            }
            if fm.get("id"):
                if fm["id"] in self._uid:
                    print("  warning: duplicate node id %r (%s) — the "
                          "first occurrence wins"
                          % (fm["id"], self._uid[fm["id"]]))
                else:
                    self._uid[fm["id"]] = nid
            self.edges.append({"from": crel, "to": nid,
                               "type": "contains", "note": "",
                               "origin": "tree"})
            ej = load_json(os.path.join(p, ".edges"))
            if isinstance(ej, list):
                for e in ej:
                    if isinstance(e, dict) and "to" in e:
                        self._pending_edges.append((nid, e))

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
        research direction nor the root (literature, experiment,
        claim...) — the same notion the webapp's satKinds carries."""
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
        identified — the basis for incremental recompiles and later
        live updates while the agent works."""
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
                "id": nid, "kind": n.get("kind"), "type": n.get("type"),
                "title": n.get("title"), "status": n.get("status"),
                "origin": n.get("origin"), "uid": n.get("uid"),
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

    def write(self, outdir):
        os.makedirs(os.path.join(outdir, "data"), exist_ok=True)
        data = self.data()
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
            html = re.sub(r'data/graph-data\.js(\?v=\w*)?',
                          "data/graph-data.js?v=" + stamp, html)
            html = self._version_modules(outdir, html)
            with open(ipath, "w", encoding="utf-8") as f:
                f.write(html)
        return jpath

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


class _NoCacheHandler(SimpleHTTPRequestHandler):
    """Dev server: never let the browser replay a stale build.
    /pdf/<node id> serves a paper's pdf: a corpus file when one
    exists, else the arXiv original, downloaded on first request
    and cached under data/.pdf-cache/."""
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        SimpleHTTPRequestHandler.end_headers(self)

    def do_GET(self):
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


def serve(webdir, port):
    os.chdir(webdir)
    httpd = HTTPServer(("127.0.0.1", port), _NoCacheHandler)
    url = "http://127.0.0.1:%d/index.html" % port
    print("serving %s at %s (Ctrl+C to stop)" % (webdir, url))
    threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nstopped")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project_root")
    ap.add_argument("-o", "--out", default=os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "webapp"))
    ap.add_argument("--serve", nargs="?", const=8734, type=int,
                    help="serve the webapp after writing (optionally a "
                         "port number)")
    a = ap.parse_args()
    root = os.path.abspath(a.project_root)
    if not os.path.isfile(os.path.join(root, "GOAL.md")):
        print("warning: no GOAL.md in %s — the project charter (★) "
              "will be empty" % root, file=sys.stderr)
    print("crawling %s (entry folder: %s)"
          % (root, find_entry(root) or "NOT FOUND"))
    g = Graph(root).crawl()
    g.write(a.out)
    g.write_meta()
    if a.serve:
        serve(a.out, a.serve)


if __name__ == "__main__":
    main()
