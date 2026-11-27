"""reach_graph_overview — the map at a glance.

The structural summary an agent (or a human) needs before
deciding where to go next: families, node counts by kind and
status, the current frontier, dangling edges, the deepest
branch, and the literature footprint. Read-only, offline, fast —
the groundwork layer for the richer traversal tools to come.
"""
import os

from ..registry import register
from . import _shared

_LIVE = {"scouting", "probing", "registered", "in-flight"}


@register(
    "reach_graph_overview",
    """Summarize a reach project's graph: the families (first
    fan-out), node counts by kind and status, the live frontier
    (novel, unlanded leaves — where the programme's open work
    is), declared cross-edges, dangling edge endpoints, the
    deepest branch, and the literature footprint (entries, local
    PDFs). Read-only and offline; run it any time to re-orient
    inside a project.""",
    [("project", "string", "path to the project root (the folder "
      "containing _reach/, GOAL.md)", True)])
def reach_graph_overview(project):
    root = _shared.resolve(project)
    g, _ = _shared.crawl(root)

    by_kind, by_status = {}, {}
    for n in g.nodes.values():
        by_kind[n.get("kind") or "?"] = \
            by_kind.get(n.get("kind") or "?", 0) + 1
        if n.get("kind") in ("root", "direction", "experiment",
                             "claim"):
            by_status[n.get("status") or "(none)"] = \
                by_status.get(n.get("status") or "(none)", 0) + 1

    families = [n for n in g.nodes.values()
                if n.get("parent") == "." and n.get("kind") in
                ("direction", "experiment", "claim")]

    # the frontier, as the webapp derives it: novel, unlanded
    # leaves — where the open work of the programme sits
    def children(nid):
        return [n for n in g.nodes.values()
                if n.get("parent") == nid]
    frontier = []
    for n in g.nodes.values():
        if n.get("origin") != "novel" or n.get("status") not in _LIVE:
            continue
        if n.get("kind") not in ("direction", "experiment"):
            continue
        if any(c.get("kind") == "direction" for c in children(n["id"])):
            continue
        frontier.append(n)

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
        out.append("- %s — %s (%s, %s)%s"
                   % (n["id"], n.get("title") or n["path"],
                      n.get("origin") or "no origin",
                      n.get("status") or "no status",
                      " — DANGLING" if n["id"] in
                      [d[0] for d in g.dangling] else ""))
    out.append("")
    out.append("## status census")
    out.append(", ".join("%s %s" % (v, k) for k, v in
                         sorted(by_status.items())) or "-")
    out.append("")
    out.append("## frontier (%d — novel, unlanded leaves)"
               % len(frontier))
    for n in sorted(frontier, key=lambda x: x["id"]):
        out.append("- %s — %s" % (n["id"], n.get("status")))
    if not frontier:
        out.append("- (none)")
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
