"""reach_link — the deep link into the served graph.

The URL that opens the project's live site standing on one node:
pane open, rail as usual, the reading state restored (the same
#n= grammar the webapp writes itself). A link a chat can paste,
or hand to a browser; with open, the reader's browser goes
there now. Needs the project serving (reach_serve)."""
import webbrowser
from urllib.parse import quote

from ..registry import register
from . import _site, _shared
from .traverse import _find


@register(
    "reach_link",
    """The deep link into the project's served graph: the URL that
opens the live site standing on one node (its pane open, the
rail as usual). Returns the link for pasting into chat or a
browser; pass open to also send the reader's browser there now.
The project must be serving (reach_serve starts that).""",
    [("project", "string", "path to the project root (the folder "
      "containing _reach/, GOAL.md)", True),
     ("target", "string", "the node: an @stable-id, an "
      "entry-relative path, a unique path suffix, or a (unique) "
      "title", True),
     ("open", "boolean", "open the link in the reader's browser "
      "now", False)])
def reach_link(project, target, open=None):
    root = _shared.resolve(_site.root_of(project))
    url = _site.serving_url(root)
    if not url:
        raise ValueError("this project is not being served — "
                         "reach_serve it first")
    g, _ = _shared.crawl(root)
    nid = _find(g, target)
    link = "%s#n=%s&rail=1" % (url, quote(nid, safe=""))
    if open:
        webbrowser.open(link)
    n = g.nodes[nid]
    return "\n".join([
        "# deep link — %s" % (n.get("title") or nid),
        "",
        link,
        "",
        "node: `%s` · %s%s" % (nid, n.get("kind") or "?",
                              " · @%s" % n["uid"] if n.get("uid")
                              else ""),
    ])
