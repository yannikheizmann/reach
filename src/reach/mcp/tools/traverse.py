"""reach traversal tools — walk the graph, retrieve knowledge.

The agent-side counterpart of the webapp: the same compiled graph
(reolved @ids, typed edges, fetched abstracts), answered as
markdown through narrow tools. The survey of the field is clear:
one tool per question beats one tool with flags — an agent calls
narrow tools predictably, and every answer stays short enough to
check.

The tool set mirrors the moves a reader makes in the webapp:
search finds (reach_search), a node page reads (reach_node),
the tree view orients (reach_tree), the connections sections
answer "what relates to this?" (reach_neighbors). Raw file
reading stays the agent's own — these tools add only what plain
files cannot say: the resolved graph.
"""

from ..registry import register
from . import _shared


def _find(g, target):
    """Resolve a node reference: `@stable-id`, entry-relative
    path, unique path suffix, exact title, or unique title
    substring — the same ladder every traversal tool reads, so
    any handle an earlier answer printed works in the next call.
    Ambiguity is an error that lists the candidates."""
    t = (target or "").strip()
    if not t:
        raise ValueError("empty target — give a path, an @id, "
                         "or a title")
    t = t.lstrip("@")

    def siblings(pref):
        return [(i, n) for i, n in g.nodes.items()
                if i.endswith("/" + pref) or i == pref]

    # the stable handle (front-matter id / bib key)
    if t in g._uid and g._uid[t] in g.nodes:
        return g._uid[t]
    # the full entry-relative path
    if t in g.nodes:
        return t
    # a unique path suffix ("transformers", "attention/_literature/…")
    cands = siblings(t)
    if len(cands) == 1:
        return cands[0][0]
    # a title, exactly or as a unique substring
    tl = t.lower()
    exact = [i for i, n in g.nodes.items()
             if (n["title"] or "").lower() == tl]
    if len(exact) == 1:
        return exact[0]
    sub = [(i, n) for i, n in g.nodes.items()
           if tl in (n["title"] or "").lower()]
    if len(sub) == 1:
        return sub[0][0]
    # nothing — say what came near, so the next call lands
    near = sorted(set(i for i, _ in cands) |
                  set(i for i, _ in sub))[:8]
    msg = "no node matches %r" % target
    if near:
        msg += " — near misses:\n" + "\n".join(
            "  %s — %s" % (i, g.nodes[i]["title"]) for i in near)
    elif exact or len(sub) > 1:
        names = [(i, g.nodes[i]["title"])
                 for i in (set(exact) | {i for i, _ in sub})]
        msg += " — ambiguous:\n" + "\n".join(
            "  %s — %s" % (i, t2) for i, t2 in sorted(names)[:8])
    raise ValueError(msg)


def _children(g, nid):
    """Folder children in tree order — hidden nodes hold no
    contains edge, so they stay invisible here too."""
    return [e["to"] for e in g.edges
            if e["from"] == nid and e["type"] == "contains"]


def _relations(g, nid):
    """(out, ins): declared + cites edges touching the node,
    contains edges excluded (the tree answers those)."""
    out, ins = [], []
    for e in g.edges:
        if e["type"] == "contains":
            continue
        f, t = e["from"], e["to"]
        if f == nid and t in g.nodes:
            out.append(e)
        if t == nid and f in g.nodes:
            ins.append(e)
    return out, ins


def _branch(g, nid):
    """The path from the root to the node's PARENT — where the
    node sits. The node's own title stays out: it already spoke
    at the head of the answer."""
    chain, cur = [], g.nodes[nid]["parent"]
    while cur and cur in g.nodes:
        chain.append(g.nodes[cur]["title"])
        cur = g.nodes[cur]["parent"]
    return " → ".join(reversed(chain)) or "(the root)"


def _paper_line(n):
    bits = []
    if n.get("authors"):
        bits.append(", ".join(n["authors"]))
    if n.get("venue"):
        bits.append(n["venue"])
    if n.get("year"):
        bits.append(str(n["year"]))
    return " · ".join(bits)


@register(
    "reach_search",
    """Find nodes by name and content — the entry point for every
    traversal: titles rank first, then ids and stable handles,
    then the bodies themselves (with a context excerpt). Every
    result prints the path and title the other traversal tools
    accept as their target.""",
    [("project", "string", "path to the project root (the folder "
      "containing _reach/, GOAL.md)", True),
     ("query", "string", "the search string — matched against "
      "titles, node ids, stable handles, and node bodies", True),
     ("limit", "number", "maximum results (default 12)", False)])
def reach_search(project, query, limit=12):
    root = _shared.resolve(project)
    g, _ = _shared.crawl(root)
    q = (query or "").strip().lower()
    if not q:
        raise ValueError("empty query")
    limit = max(1, min(int(limit or 12), 50))

    def score(n):
        t = (n["title"] or "").lower()
        if t == q:
            return 100
        if t.startswith(q):
            return 80
        if q in t:
            return 60
        if q in n["id"].lower() or \
                (n.get("uid") and q == n["uid"].lower()):
            return 40
        if q in (n.get("docText") or "").lower():
            return 20
        return -1

    hits = []
    for n in g.nodes.values():
        s = score(n)
        if s >= 0:
            hits.append((s, n))
    hits.sort(key=lambda h: (-h[0], h[1]["id"]))
    out = ["%d nodes match %r (%d shown):"
           % (len(hits), query, min(len(hits), limit))]
    for s, n in hits[:limit]:
        out.append("- %s — %s (%s)"
                   % (n["id"], n["title"], n["kind"]))
        if s == 20 and n.get("docText"):
            # the body carried the hit: quote its own words back
            body = " ".join(n["docText"].split())
            i = body.lower().find(q)
            ctx = body[max(0, i - 50):i + len(q) + 50]
            out.append("  …%s…" % ctx)
    out.append("")
    out.append("read one with reach_node (target = path or title).")
    return "\n".join(out)


@register(
    "reach_node",
    """Read one node's whole page: the branch it sits on, its
    full document (title, body, everything it says), its
    children, its declared relations, and its files. For a
    literature node the document is the note (or the fetched
    abstract) and the paper's authors/venue/year ride along.
    The output is the node's complete voice — no truncation.""",
    [("project", "string", "path to the project root (the folder "
      "containing _reach/, GOAL.md)", True),
     ("target", "string", "the node: an @stable-id, an "
      "entry-relative path, a unique path suffix, or a (unique) "
      "title", True)])
def reach_node(project, target):
    root = _shared.resolve(project)
    g, lines = _shared.crawl(root)
    nid = _find(g, target)
    n = g.nodes[nid]
    out = ["# %s" % n["title"]]
    head = "`%s` · %s" % (nid, n["kind"])
    if n.get("uid"):
        head += " · @%s" % n["uid"]
    out.append(head)
    out.append("")
    out.append("branch: %s" % _branch(g, nid))
    pl = _paper_line(n)
    if pl:
        out.append("paper: %s" % pl)
    out.append("")
    body = n.get("docText") or "(no document — the folder " \
                              "carries only files)"
    head = (n["title"] or "").strip()
    if head and body.startswith("#"):
        first, _, rest = body.partition("\n")
        if first[1:].strip() == head:
            body = rest.lstrip("\n")   # the title already spoke
    out.append(body)

    kids = _children(g, nid)
    if kids:
        out.append("")
        out.append("## children (%d)" % len(kids))
        for c in kids:
            out.append("- %s — %s" % (c, g.nodes[c]["title"]))

    outs, ins = _relations(g, nid)
    if outs or ins:
        out.append("")
        out.append("## relations (%d out, %d in)"
                   % (len(outs), len(ins)))
        for e in outs:
            o = g.nodes[e["to"]]
            out.append("- %s → %s — %s%s" % (
                e["type"], o["id"], o["title"],
                " — %s" % e["note"] if e["note"] else ""))
        for e in ins:
            o = g.nodes[e["from"]]
            out.append("- %s ← %s — %s%s" % (
                e["type"], o["id"], o["title"],
                " — %s" % e["note"] if e["note"] else ""))

    if n.get("files"):
        out.append("")
        out.append("## files")
        out.append(", ".join(sorted(n["files"])))
    return "\n".join(out)


@register(
    "reach_tree",
    """Read a node's subtree as an indented tree — titles with
    paths, bounded by depth (default 2). The orientation view:
    what lives under a node, without reading every page. A
    folded branch prints as `title (+ n below)`; deepen with a
    bigger depth or open the branch as the new root.""",
    [("project", "string", "path to the project root (the folder "
      "containing _reach/, GOAL.md)", True),
     ("target", "string", "the subtree's root node: an "
      "@stable-id, a path, a path suffix, or a title "
      "(default: the project root)", False),
     ("depth", "number", "levels below the root to print "
      "(default 2)", False)])
def reach_tree(project, target=".", depth=2):
    root = _shared.resolve(project)
    g, lines = _shared.crawl(root)
    nid = _find(g, target or ".")
    depth = max(1, min(int(depth or 2), 8))
    n = g.nodes[nid]
    out = ["# %s — %s" % (n["title"], nid)]

    def below_count(i):
        seen, stack = 0, _children(g, i)
        while stack:
            c = stack.pop()
            seen += 1
            stack.extend(_children(g, c))
        return seen

    def walk(i, d, prefix):
        for c in _children(g, i):
            cn = g.nodes[c]
            line = "%s- %s — %s" % (prefix, c, cn["title"])
            if cn["kind"] == "literature" and cn.get("uid"):
                line += " (@%s)" % cn["uid"]
            out.append(line)
            if d < depth:
                walk(c, d + 1, prefix + "  ")
            elif _children(g, c):
                out.append("%s  (+ %d below — "
                           "reach_tree %s %d)"
                           % (prefix, below_count(c), c, depth + 1))

    walk(nid, 1, "")
    if len(out) == 1:
        out.append("(no children)")
    return "\n".join(out)


@register(
    "reach_neighbors",
    """Read one node's relations: every declared and cites edge
    touching it, both directions, with the other end's title and
    the edge's note — the "find references" view. also-in edges
    additionally speak as additional parents. The structural
    family (real parent, children) rides along as context.""",
    [("project", "string", "path to the project root (the folder "
      "containing _reach/, GOAL.md)", True),
     ("target", "string", "the node: an @stable-id, a path, a "
      "path suffix, or a title", True)])
def reach_neighbors(project, target):
    root = _shared.resolve(project)
    g, lines = _shared.crawl(root)
    nid = _find(g, target)
    n = g.nodes[nid]
    out = ["# relations of %s" % n["title"], "`%s`" % nid, ""]

    parent = n["parent"]
    if parent in g.nodes:
        out.append("parent: %s — %s"
                   % (parent, g.nodes[parent]["title"]))
    kids = _children(g, nid)
    out.append("children: %d%s" % (
        len(kids), " — " + ", ".join(
            "`%s`" % c for c in kids) if len(kids) <= 8 else ""))
    out.append("")

    outs, ins = _relations(g, nid)
    if not outs and not ins:
        out.append("no declared relations touch this node.")
        return "\n".join(out)

    if outs:
        out.append("## outgoing (%d)" % len(outs))
        for e in outs:
            o = g.nodes[e["to"]]
            line = "- %s → %s (%s)" % (
                e["type"], o["title"], o["id"])
            if o["kind"] == "literature":
                line += " · paper"
            if e["note"]:
                line += " — %s" % e["note"]
            out.append(line)
        out.append("")
    if ins:
        out.append("## incoming (%d)" % len(ins))
        for e in ins:
            o = g.nodes[e["from"]]
            line = "- %s ← %s (%s)" % (
                e["type"], o["title"], o["id"])
            if e["type"] == "also-in":
                line += " · additional parent"
            if e["note"]:
                line += " — %s" % e["note"]
            out.append(line)
        out.append("")
    out.append("directions of speech: `A -type-> B` on the "
               "outgoing list means the edge lives in A's "
               "`.edges`; `also-in` inverts — the parent "
               "declares the child.")
    return "\n".join(out)
