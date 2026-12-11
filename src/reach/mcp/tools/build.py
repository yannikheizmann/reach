"""reach_compile — build the project's private site.

The real compile (the exact crawl the CLI runs), writing into
<project>/.reach/site: the webapp's code synced in, then
graph.json, graph-data.js, pdfs.json and the per-folder
__meta__ indexes. The compiler's narration comes back verbatim
as the tool's output, so the model reads the same warnings a
human reads at the terminal — and fixes them the same way."""
import os

from ... import crawler
from ..registry import register
from . import _site


@register(
    "reach_compile",
    """Compile the project into its own site folder (.reach/site):
the webapp's code, then the graph data — the same compile the
reach CLI performs. Returns the compiler's narration verbatim
(warnings included), so an incomplete project says exactly what
it is missing. Offline by default; pass fetch to also fill
missing public abstracts over the network. Read-only for the
project itself; serve the result with reach_serve.""",
    [("project", "string", "path to the project root (the folder "
      "containing _reach/, GOAL.md)", True),
     ("fetch", "boolean", "also fetch missing public abstracts "
      "over the network (the full CLI behavior)", False)])
def reach_compile(project, fetch=None):
    root = os.path.abspath(project)
    if not os.path.isdir(root):
        raise ValueError("project root does not exist: %r" % project)
    g, lines, site = _site.compile_into(root, fetch=bool(fetch))

    warnings = [l for l in lines if "warning" in l.lower()]
    by_kind = {}
    for n in g.nodes.values():
        k = n.get("kind") or "?"
        by_kind[k] = by_kind.get(k, 0) + 1
    out = ["# compiled — %s" % os.path.basename(root),
           "",
           "nodes: %d (%s) · edges: %d · warnings: %d"
           % (len(g.nodes),
              ", ".join("%s %s" % (v, k)
                        for k, v in sorted(by_kind.items())),
              len(g.edges), len(warnings)),
           "site: %s" % site,
           ""]
    if lines:
        out.append("## the compiler says")
        out += ["- %s" % l for l in lines]
        out.append("")
    out.append("reach_serve opens it as a live local graph; "
                "reach_check adds the conformance lint on top")
    return "\n".join(out)
