"""reach_viewer_* — the live session tools.

The three tools that let an agent work WITH the reader instead
of merely AROUND them: ask what the reader is looking at right
now, announce whether anyone is watching at all, and glide the
reader's camera to a topic as the explanation reaches it.

They speak to the /~session/* bridge that `reach --serve --watch`
answers (reach/session.py). The bridge URL travels in
REACH_BRIDGE_URL (default http://127.0.0.1:8734 — the serve
port); every tool fails with a pointer to that when no bridge
answers, so an agent working against a plain static checkout
learns the session is offline instead of guessing.

Stdlib only, like the rest of the MCP server: urllib for HTTP,
no client framework, small timeouts — a missing bridge must
never hang an agent turn.
"""
import json
import os
import urllib.error
import urllib.request

from ..registry import register
from . import _shared

DEFAULT_URL = "http://127.0.0.1:8734"
TIMEOUT = 3          # seconds; a local (or forwarded) bridge answers fast


def _bridge_url():
    return os.environ.get("REACH_BRIDGE_URL", DEFAULT_URL).rstrip("/")


def _assert_listening(viewers, view, age):
    """The honest delivery report, shared by focus and scroll:
    a delivered command is worthless with nobody connected or
    while the reader's steering is paused — the browser drops
    it, and nothing moves on screen. The reader's tab publishes
    the follow flip instantly (keepalive POST), so the freshest
    view tells the truth within milliseconds."""
    if not viewers:
        raise ValueError(
            "the command was accepted but NO viewer tab is "
            "connected: nobody saw it. Have the reader open the "
            "served page (reach_viewer_status shows connections).")
    if view and view.get("follow") is False:
        raise ValueError(
            "the command reached %d viewer%s, but the reader's "
            "steering is PAUSED (their freshest view, %.0fs old): "
            "the browser is ignoring steering commands, and nothing "
            "will move on their screen. Ask the reader to tap the "
            "chip in the canvas's bottom-left corner back to "
            "\"following\" — only the reader can re-enable it."
            % (viewers, "" if viewers == 1 else "s", age))


def _freshest_view():
    """(view, age) from the bridge; (None, 0) when nobody has
    published yet."""
    v = _bridge_call("/~session/view")
    return v.get("view"), v.get("ageSeconds") or 0


def _bridge_call(path, body=None):
    """One request against the session bridge. Returns the parsed
    JSON answer; raises ValueError (the protocol's isError path)
    with a message that teaches the fix when the bridge is
    absent."""
    url = _bridge_url() + path
    req = urllib.request.Request(
        url, data=json.dumps(body).encode("utf-8") if body is not None
        else None,
        headers={"Content-Type": "application/json"},
        method="POST" if body is not None else "GET")
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        try:
            detail = e.read().decode("utf-8")
        except Exception:                        # noqa: BLE001
            detail = ""
        raise ValueError("the bridge answered %d for %s%s"
                         % (e.code, path,
                            ": " + detail if detail else ""))
    except urllib.error.URLError as e:
        raise ValueError(
            "no reach session bridge at %s (%s). The bridge is the "
            "dev server's --serve/--watch channel: start the "
            "viewer with `uv run reach <project> --serve --watch` "
            "and, if it is not on this machine's port 8734, point "
            "REACH_BRIDGE_URL at it." % (url, e.reason))


@register(
    "reach_viewer_status",
    """Report the live viewer session: how many browser tabs are
connected to the bridge, whether live recompile (--watch) is
on, the compiled data stamp, and the freshest view state the
reader published. Use it to learn whether anyone is watching
before narrating a graph tour.""")
def reach_viewer_status():
    s = _bridge_call("/~session/status")
    out = ["# viewer session — %s" % _bridge_url(), ""]
    out.append("viewers connected: %d" % s.get("viewers", 0))
    out.append("live recompile (--watch): %s"
               % ("on" if s.get("watch") else "off"))
    out.append("compiled data stamp: %s" % (s.get("stamp") or "?"))
    view, age = s.get("view"), s.get("viewAgeSeconds")
    if view:
        out.append("last view: %s (%.0fs ago)"
                   % (_describe_view(view), age or 0))
    else:
        out.append("last view: none yet — a tab is connected but "
                    "has not published state")
    out.append("")
    out.append("The camera tools: reach_viewer_state reads what "
               "the reader sees; reach_viewer_focus glides the "
               "reader's camera to a node.")
    return "\n".join(out)


@register(
    "reach_viewer_state",
    """Report what the reader is looking at RIGHT NOW: the
selected node, the open graph world (viewRoot), the focus mode,
the free camera, and whether the reader is letting the agent
steer (follow on) or has paused it. The single most important
signal before answering a question like \"what does this mean\"
— the \"this\" is usually on their screen.""")
def reach_viewer_state():
    s = _bridge_call("/~session/view")
    view, age = s.get("view"), s.get("ageSeconds")
    if not view:
        raise ValueError(
            "no viewer has published state yet: a browser tab is "
            "connected but silent, or nobody is connected "
            "(reach_viewer_status tells them apart)")
    out = ["# the reader's view (%.0fs old)" % (age or 0), ""]
    out.append(_describe_view(view))
    out.append("")
    sel = view.get("selection")
    if sel:
        out.append("selection: `%s`" % sel)
    root = view.get("world")
    out.append("graph world: %s"
               % ("home" if not root else "`%s`" % root))
    out.append("focus mode: %s"
               % ("on (`%s`)" % view["focusRoot"]
                  if view.get("focusMode") else "off"))
    out.append("agent steering: %s"
               % ("following" if view.get("follow")
                  else "PAUSED by the reader — focus commands are "
                       "being ignored until they re-enable"))
    ps = view.get("paneScroll")
    if ps:
        near = ""
        if ps.get("heading"):
            near = " — near \"%s\"" % ps["heading"]
        out.append("page scroll: %.0f%% down%s"
                   % (100 * (ps.get("top") or 0), near))
    elif sel:
        out.append("page scroll: at the page's head (pane closed "
                    "or the page too short to scroll)")
    cam = view.get("camera") or {}
    out.append("camera: k=%.3f x=%.0f y=%.0f"
               % (cam.get("k", 0), cam.get("x", 0), cam.get("y", 0)))
    return "\n".join(out)


@register(
    "reach_viewer_focus",
    """Glide the reader's camera to a node: the viewer selects the
node (its page opens) and the camera lands on it, the same
motion a reader's click produces. The node may live in another
graph world — the viewer opens that world first. Requires the
reader's follow to be on (a reader's own interaction pauses it);
the tool FAILS LOUDLY when the reader's freshest view shows
steering paused, because then nothing moves on their screen no
matter what the agent says. Set select=false to move only the
camera, leaving the reader's pane untouched.""",
    [("project", "string", "path to the project root (the folder "
      "containing _reach/, GOAL.md)", True),
     ("node", "string", "the node id to focus (a folder path id "
      "like efficiency/sparse-attention)", True),
     ("select", "boolean", "also select the node, opening its "
      "page in the reader's pane (default true)", False)])
def reach_viewer_focus(project, node, select=True):
    # the bridge relays the command; THIS process owns the truth
    # about which nodes exist, so the id is validated against the
    # project before any camera moves — a typo must never look
    # like a silent no-op to the agent
    root = _shared.resolve(project)
    g, _ = _shared.crawl(root)
    n = g.nodes.get(node)
    if n is None:
        families = sorted(
            (k, (v.get("title") or "")) for k, v in g.nodes.items()
            if v.get("parent") == ".")
        hint = "; ".join("`%s` %s" % (k, t) for k, t in families[:8])
        raise ValueError(
            "no node `%s` in this project. The top-level topics: "
            "%s" % (node, hint or "(none)"))
    res = _bridge_call("/~session/focus",
                       {"id": node, "select": bool(select)})
    view, age = _freshest_view()
    _assert_listening(res.get("viewers", 0), view, age)
    out = ["focused `%s` (%s) — delivered to %d viewer%s"
           % (node, n.get("title") or node, res["viewers"],
              "" if res["viewers"] == 1 else "s"), ""]
    out.append("The camera glides there now (the reader's follow "
               "must be on; their own interaction pauses it).")
    return "\n".join(out)


@register(
    "reach_viewer_scroll",
    """Glide the reader's open page: to a fraction of its height
(0 the page's head, 1 its foot) or to the first heading whose
text matches. The reading companion to reach_viewer_focus —
while explaining a long page section by section, this walks the
reader's pane through it. The reader's pane position (fraction
read, nearest heading) publishes back, so reach_viewer_state
shows where the pane actually landed. Same law as focus: the
reader's follow must be on, and the tool fails loudly when it
is paused or no page is open.""",
    [("fraction", "number", "where in the open page to glide: "
      "0 is the top, 1 the bottom (a fraction of the page's "
      "scrollable height)", False),
     ("heading", "string", "glide to the first heading whose "
      "text contains this, case-insensitive (e.g. "
      "'cross-attention')", False)])
def reach_viewer_scroll(fraction=None, heading=None):
    if fraction is None and not heading:
        raise ValueError(
            "pass fraction (0..1) or heading (text to find in "
            "the reader's open page)")
    if fraction is not None and not (
            isinstance(fraction, (int, float)) and
            0 <= fraction <= 1):
        raise ValueError("fraction must be a number in [0, 1]")
    body = {}
    if fraction is not None:
        body["top"] = float(fraction)
    if heading:
        body["heading"] = str(heading)
    res = _bridge_call("/~session/scroll", body)
    view, age = _freshest_view()
    _assert_listening(res.get("viewers", 0), view, age)
    if view and not view.get("selection"):
        raise ValueError(
            "no page is open in the reader's pane: scroll glides "
            "the OPEN page — reach_viewer_focus a node first "
            "(select opens its page at the top)")
    where = ("%.0f%% down" % (100 * float(fraction))
             if fraction is not None
             else "to the first heading matching `%s`" % heading)
    out = ["page glide: %s the open page — delivered to %d viewer%s"
           % (where, res["viewers"],
              "" if res["viewers"] == 1 else "s"), ""]
    out.append("The pane glides there now; reach_viewer_state "
               "reports where it landed (fraction read, nearest "
               "heading).")
    return "\n".join(out)


def _describe_view(view):
    sel = view.get("selection")
    root = view.get("world")
    text = "%s in %s" % (
        "`%s`" % sel if sel else "nothing selected",
        "the home world" if not root else "the `%s` world" % root)
    if view.get("follow") is False:
        text += " — steering PAUSED by the reader"
    return text
