"""reach_serve — the local graph, live in the reader's browser.

Compile (if stale) and serve the project's site as a real
localhost website via the reach CLI itself — a child process,
so it outlives this tool call and this server. The reader's
browser opens on it. Idempotent: a project already serving
returns its URL. With watch (the default), every quiet file
change recompiles and live-updates the open page — the same
bridge the reach_viewer_* tools speak."""
import os

from ..registry import register
from . import _site


@register(
    "reach_serve",
    """Serve the project's graph as a local website and open it in
the reader's browser; returns the localhost URL. Idempotent: a
project already being served is not served twice. With watch
(the default) every quiet file change recompiles and
live-updates the open page, so authoring tools show their
effect immediately. The serve is the reach CLI itself, as a
child process; .reach/serve.json records its port and pid.""",
    [("project", "string", "path to the project root (the folder "
      "containing _reach/, GOAL.md)", True),
     ("port", "number", "optional TCP port to serve on (default: "
      "a free one)", False),
     ("host", "string", "optional interface: 0.0.0.0 opens the "
      "graph, and the note upload, to your network (an iPad "
      "photographing a page); the loopback stays the default",
      False),
     ("watch", "boolean", "recompile and live-update the open "
      "page on every quiet file change (default: on)", False)])
def reach_serve(project, port=None, watch=None, host=None):
    root = _site.root_of(project)
    if not os.path.isdir(root):
        raise ValueError("project root does not exist: %r" % project)

    live = _site.serving_url(root)
    if live:
        return ("\n".join([
            "# already serving — %s" % os.path.basename(root),
            "",
            "url: %s (nothing was started twice)" % live,
            "",
            "reach_link makes a deep link to any node; "
            "reach_node_write a node and the open page "
            "live-updates"]) )

    # a fresh compile first: the served site must match the
    # files, and a broken project says so here, not in a
    # discarded child log
    _, lines, site = _site.compile_into(root)

    if port:
        port = int(port)
        if _site.port_alive(port):
            raise ValueError("port %d is already in use" % port)
    else:
        port = _site.free_port()
    watch = watch is not False
    host = host or "127.0.0.1"
    pid = _site.spawn_server(root, site, port, watch, host)
    url = "http://%s:%d/index.html" % (
        "127.0.0.1" if host == "0.0.0.0" else host, port)
    is_lan = host == "0.0.0.0"
    _site.write_state(root, {"port": port, "pid": pid,
                             "url": url, "watch": watch,
                             "host": host})

    out = ["# serving — %s" % os.path.basename(root),
           "",
           "url: %s (now open in the reader's browser)" % url,
           ("network: open the same address on the tablet to "
            "photograph pages into the notes (a trusted "
            "network only)" if is_lan else ""),
           "port: %d · pid: %d · watch: %s"
           % (port, pid, "on" if watch else "off")]
    warn = [l for l in lines if "warning" in l.lower()]
    if warn:
        out += ["", "the compile had %d warning(s):" % len(warn)]
        out += ["- %s" % l for l in warn]
    out += ["",
            "deep links: %s#n=<node>&rail=1 (reach_link builds "
            "one); the reach_viewer_* tools steer the open page"
            % url]
    return "\n".join(out)
