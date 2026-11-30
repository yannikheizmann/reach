"""reach_graph_overview — the map at a glance.

The structural summary an agent (or a human) needs before
deciding where to go next: families, node counts by kind,
declared cross-edges, dangling edges, the deepest branch, and
the literature footprint. Read-only, offline, fast — the
groundwork layer for the richer traversal tools to come.
"""
import os

from ..registry import register
from . import _shared

@register(
    "reach_graph_overview",
    """Summarize a reach project's graph: the families (first
    fan-out), node counts by kind, declared cross-edges, dangling
    edge endpoints, the deepest branch, and the literature
    footprint (entries, local PDFs). Read-only and offline; run
    it any time to re-orient inside a project.""",
    [("project", "string", "path to the project root (the folder "
      "containing _reach/, GOAL.md)", True)])
def reach_graph_overview(project):
    root = _shared.resolve(project)
    g, _ = _shared.crawl(root)

    by_kind = {}
    for n in g.nodes.values():
        by_kind[n.get("kind") or "?"] = \
            by_kind.get(n.get("kind") or "?", 0) + 1

    families = [n for n in g.nodes.values()
                if n.get("parent") == "." and n.get("kind") in
                ("direction",)]

    out = ["# graph overview — %s" % os.path.basename(root), ""]
    out.append("GOAL.md: %s" % ("present" if g.goal_text
                               else "MISSING — the ★ charter is empty"))
    out.append("entry folder: %s" % (g.entry or "NOT FOUND"))
    out.append("nodes: %d (%s); edges: %d declared, %d dangling"
               % (len(g.nodes),
                  ", ".join("%s %s" % (v, k) for k, v in
                            sorted(by_kind.items())),
                  len(g.edges), len(g.dangling)))
    out.append("")
    out.append("## families (%d)" % len(families))
    for n in sorted(families, key=lambda x: x.get("title") or ""):
        out.append("- %s — %s%s"
                   % (n["id"], n.get("title") or n["path"],
                      " — DANGLING" if n["id"] in
                      [d[0] for d in g.dangling] else ""))
    out.append("")
    deepest = max(g.nodes.values(),
                  key=lambda n: n.get("depth") or 0)
    out.append("deepest branch: depth %d (%s)"
               % (deepest.get("depth") or 0, deepest["id"]))
    pdfs_local = sum(1 for v in g._pdfs.values()
                     if v.get("local"))
    out.append("literature: %d entries project-wide, %d pdfs "
               "attached locally" % (len(g._lit_index), pdfs_local))
    return "\n".join(out)
