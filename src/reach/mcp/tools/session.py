"""reach_viewer_* — the live session tools.

The tools that let an agent work WITH the reader instead of
merely AROUND them: ask what the reader is looking at right
now, announce whether anyone is watching at all, glide the
reader's camera to a topic as the explanation reaches it, walk
the reader's open page, highlight a quote of it, and rest a
dot on a node, an edge, or its text.

They speak to the /~session/* bridge that `reach --serve --watch`
answers (reach/session.py). The bridge URL travels in
REACH_BRIDGE_URL (default http://127.0.0.1:8734 — the serve
port); every tool fails with a pointer to that when no bridge
answers, so an agent working against a plain static checkout
learns the session is offline instead of guessing.

Stdlib only, like the rest of the MCP server: urllib for HTTP,
no client framework, small timeouts — a missing bridge must
never hang an agent turn.

The steering law, shared by focus, scroll, mark, and point: the
reader's tab owns every pixel. While no explanation has begun,
a steering command is what wakes the follow button and arms
following; once the reader decouples from a running explanation
the tab ghosts every command, so each tool reads the freshest
published view to fail loudly on a decoupled reader — and mark
and point go one step further, waiting for the reader's tab to
publish the result (the mark count, what the dot sits on) before
claiming success. A command nobody can see is a lie.
"""
import json
import os
import time
import urllib.error
import urllib.request

from ..registry import register
from . import _shared

DEFAULT_URL = "http://127.0.0.1:8734"
TIMEOUT = 3          # seconds; a local (or forwarded) bridge answers fast
VERIFY_TIMEOUT = 1.6  # seconds a published result may take to arrive


def _bridge_url():
    return os.environ.get("REACH_BRIDGE_URL", DEFAULT_URL).rstrip("/")


def _steer_state(view):
    """One phrase for the three laws of the follow button: not
    live yet (the next steering command wakes it and steers),
    following, or decoupled by the reader."""
    if not view.get("live"):
        return ("no explanation steering yet — the next steering "
                "command wakes the follow button and steers")
    if view.get("follow"):
        return "following the explanation"
    return ("DECOPLED by the reader — commands are ghosted "
            "until they rejoin (the follow button or Shift-F)")


def _assert_listening(viewers, view, age):
    """The honest delivery report, shared by all steering tools:
    a delivered command is worthless with nobody connected, and
    while the reader has decoupled from a RUNNING explanation
    the browser ghosts it, and nothing moves on screen. A viewer
    where no explanation has begun is the opposite case: the
    steering command itself is what wakes the follow button and
    arms following, so it must not fail. The reader's tab
    publishes state flips instantly (keepalive POST), so the
    freshest view tells the truth within milliseconds."""
    if not viewers:
        raise ValueError(
            "the command was accepted but NO viewer tab is "
            "connected: nobody saw it. Have the reader open the "
            "served page (reach_viewer_status shows connections).")
    if view and view.get("live") and view.get("follow") is False:
        raise ValueError(
            "the command reached %d viewer%s, but the reader has "
            "DECOPLED from the explanation (their freshest view, "
            "%.0fs old): the browser is ghosting steering "
            "commands, and nothing will move on their screen. "
            "Ask the reader to tap the rose follow button at the "
            "canvas's crown (or press Shift-F) to rejoin the "
            "explanation where it is now — only the reader can."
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
    out.append("The steering tools: reach_viewer_state reads "
                "what the reader sees; reach_viewer_focus "
                "glides the camera, reach_viewer_scroll walks "
                "the open page, reach_viewer_mark highlights "
                "its text, and reach_viewer_point rests a dot "
                "on a node. reach_viewer_reading and "
                "reach_viewer_hand read the reader's own "
                "answers: what they underlined and where their "
                "hand points; reach_viewer_pins reads the "
                "moments they froze with the p key and answers "
                "the bell of the a key (the last ten pins stay "
                "queued — answered pins are marked, not "
                "removed). reach_viewer_end"
                " closes the explanation when the telling is "
                "over.")
    return "\n".join(out)


@register(
    "reach_viewer_state",
    """Report what the reader is looking at RIGHT NOW: the
selected node, the open graph world (viewRoot), the focus mode,
the free camera, and the state of the follow button: no
explanation steering yet (the next steering command wakes it),
following, or decoupled by the reader. The single most important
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
    out.append("agent steering: %s" % _steer_state(view))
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
    marks = view.get("marks") or 0
    if marks:
        out.append("page marks: %d highlight%s on the open page"
                   % (marks, "" if marks == 1 else "s"))
    pt = view.get("pointer")
    if pt:
        out.append("pointer: on %s `%s`"
                   % (pt.get("kind"), pt.get("ref")))
    else:
        out.append("pointer: none")
    rd = view.get("reading")
    if rd:
        out.append("reader underline: \"%s%s\" (their own "
                   "selection on `%s`)"
                   % ((rd.get("text") or "")[:60],
                      "..." if len(rd.get("text") or "") > 60
                      else "", rd.get("node")))
    h = view.get("hand")
    if h:
        out.append("reader hand: x=%s y=%s, spread %spx, region %s"
                   % (h.get("x"), h.get("y"), h.get("spread"),
                      h.get("region")))
        if h.get("over"):
            out.append("reader hand over: %s" % h["over"])
    cam = view.get("camera") or {}
    out.append("camera: k=%.3f x=%.0f y=%.0f"
               % (cam.get("k", 0), cam.get("x", 0), cam.get("y", 0)))
    return "\n".join(out)


@register(
    "reach_viewer_reading",
    """Read what the reader has underlined with their own hand on
the open page RIGHT NOW: the selected text and the node whose
page it lives on. This is the reader's own answer channel — ask
it when they say \"this part\" or \"what does THIS mean\" and
you cannot see their screen. Nothing underlined is an honest
answer (they may just not have selected yet), not an error. The
view carries the selection only while it is held; a fresher
underline reaches the bridge within about a second.""")
def reach_viewer_reading():
    view, age = _freshest_view()
    if not view:
        raise ValueError(
            "no viewer has published state yet: a browser tab is "
            "connected but silent, or nobody is connected "
            "(reach_viewer_status tells them apart)")
    sel = view.get("reading")
    if not sel:
        return ("nothing is underlined right now (the reader's "
                "view is %.0fs old): the reader has not selected "
                "text on their open page" % age)
    out = ["the reader underlined this on `%s` (%.0fs old):"
           % (sel.get("node"), age)]
    out.append('"%s"' % sel.get("text", ""))
    return "\n".join(out)


@register(
    "reach_viewer_hand",
    """Read where the reader's own hand is pointing RIGHT NOW: the
mean position over the last few seconds of movement, the
SPREAD (a few pixels means they are holding on one specific
thing; a wide spread means they are sweeping or circling a
group of things), the region under it (pane, canvas, or
chrome), and any nodes the path touched. A hand that left the
window or has not moved for half a minute reads as nothing —
honestly. Ask this when the reader points somewhere on the tab
and says \"what about this\" or \"here\".""")
def reach_viewer_hand():
    view, age = _freshest_view()
    if not view:
        raise ValueError(
            "no viewer has published state yet: a browser tab is "
            "connected but silent, or nobody is connected "
            "(reach_viewer_status tells them apart)")
    h = view.get("hand")
    if not h:
        return ("the reader's hand is not on the page right now "
                "(the reader's view is %.0fs old): it left the "
                "window, or has not moved in half a minute" % age)
    spread = h.get("spread") or 0
    targets = h.get("targets") or []
    if h.get("age", 0) >= 2000:
        verdict = "holding still on one spot"
    elif spread <= 6:
        verdict = "resting on one specific target"
    elif spread <= 40:
        verdict = "roaming a small area"
    else:
        verdict = "sweeping wide across the view"
    if len(targets) == 1:
        verdict += " — over node `%s`" % targets[0]
    elif targets:
        verdict += (" — over %d nodes (%s), likely pointing at "
                    "the group" % (len(targets), ", ".join(
                        "`%s`" % t for t in targets[:4])))
    out = ["the reader's hand (%.0fs old): %s" % (age, verdict)]
    out.append("position: x=%s y=%s, spread %spx, region %s"
               % (h.get("x"), h.get("y"), spread, h.get("region")))
    if h.get("over"):
        out.append("over: %s" % h["over"])
    return "\n".join(out)


@register(
    "reach_viewer_pins",
    """Read the reader's PINS — the moments they froze for you:
each press of the p key in their tab captured what was
underlined and where their hand rested, and the queue keeps
the last ten. The pins queue SILENTLY: the reader collects
places while browsing, then rings the bell with the a key
when they want your eyes on the queue — answer promptly when
the output says the bell is fresh. Answering never removes a
pin (the reader may want to ask about one again): every pin
read here is marked as answered, and the next reading tells
the answered ones from the NEW ones since your last answer.
Nothing pinned is an honest answer, not an error. Use
ack=false for a silent peek that marks nothing, and
clear=true only when the reader explicitly wants the queue
emptied.""",
    [("ack", "boolean", "mark the pins you are about to read "
      "as answered (default true)", False),
     ("clear", "boolean", "empty the pin queue after this "
      "reading (default false)", False)])
def reach_viewer_pins(ack=True, clear=False):
    res = _bridge_call("/~session/pin")
    pins = res.get("pins") or []
    asked = res.get("askedAt")
    acked = res.get("ackedAt")
    out = []
    if asked and (not acked or acked < asked):
        out.append("the reader RANG (pressed a) %ds ago — they "
                   "want your eyes on this queue now"
                   % max(0, round(time.time() - asked)))
    if not pins:
        out.append("no pins waiting: the reader has not pressed "
                   "p in their tab (the queue holds the last "
                   "ten frozen moments)")
    else:
        out.append("%d pin%s waiting, oldest first:"
                   % (len(pins), "" if len(pins) == 1 else "s"))
        for i, p in enumerate(pins, 1):
            age = max(0, round(time.time() - (p.get("at") or 0)))
            state = ("NEW since your last answer"
                     if not acked or p["at"] > acked
                     else "already answered - still queued")
            bits = ["pin %d (%ds ago, %s)" % (i, age, state)]
            page = p.get("page")
            if page:
                bits.append("page `%s`" % page)
            out.append("  " + ", ".join(bits))
            rd = p.get("reading")
            if rd:
                text = rd.get("text") or ""
                out.append('    underlined: "%s"'
                           % (text[:160] +
                              ("..." if len(text) > 160 else "")))
            h = p.get("hand")
            if h:
                line = ("    hand: x=%s y=%s, spread %spx, "
                        "region %s"
                        % (h.get("x"), h.get("y"),
                           h.get("spread"), h.get("region")))
                if h.get("over"):
                    line += ", over %s" % h["over"]
                tg = h.get("targets") or []
                if len(tg) == 1:
                    line += ", node `%s`" % tg[0]
                elif tg:
                    line += (", nodes %s"
                             % ", ".join("`%s`" % t for t in tg[:4]))
                out.append(line)
            if not rd and not h:
                out.append("    (empty moment)")
    if clear:
        cres = _bridge_call("/~session/pin", {"clear": True})
        out.append("queue cleared (%d pin%s removed)"
                   % (cres.get("cleared", 0),
                      "" if cres.get("cleared", 0) == 1 else "s"))
    elif ack and pins:
        # the pins stay queued — this read only marks them
        # answered, so the next ring tells fresh from covered
        ares = _bridge_call("/~session/pin", {"ack": True})
        out.append("pins marked answered (they stay queued; "
                   "only newer pins will read as NEW)")
    return "\n".join(out)


@register(
    "reach_viewer_focus",
    """Glide the reader's camera to a node: the viewer selects the
node (its page opens) and the camera lands on it, the same
motion a reader's click produces. The node may live in another
graph world — the viewer opens that world first. A viewer where
no explanation has begun WAKES on this command: the follow
button lights rose and the camera follows. Once the reader has
decoupled from a running explanation the tool FAILS LOUDLY,
because then nothing moves on their screen no matter what the
agent says until they rejoin. Set select=false to move only the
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
    out.append("The camera glides there now (the reader's own "
               "touch decouples them; rejoining glides them to "
               "wherever the explanation has gone meanwhile).")
    return "\n".join(out)


@register(
    "reach_viewer_scroll",
    """Glide the reader's open page: to a fraction of its height
(0 the page's head, 1 its foot) or to the first heading whose
text matches. The reading companion to reach_viewer_focus —
while explaining a long page section by section, this walks the
reader's pane through it. The reader's pane position (fraction
read, nearest heading) publishes back, so reach_viewer_state
shows where the pane actually landed. Same law as focus: a
decoupled reader makes the tool fail loudly, and so does no
open page.""",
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


def _wait_view(match, timeout=VERIFY_TIMEOUT):
    """Poll the bridge's freshest published view until match(view)
    is true. Returns the confirming view, or None on timeout —
    the reader's tab is the only honest witness of what a command
    did on screen, and it publishes a beat after applying one."""
    end = time.time() + timeout
    while True:
        view, _ = _freshest_view()
        if view and match(view):
            return view
        if time.time() >= end:
            return None
        time.sleep(0.15)


@register(
    "reach_viewer_mark",
    """Highlight a quote of the reader's OPEN page — the pen beside
reach_viewer_scroll's hand. While explaining, quote a sentence
(or a few words) exactly as the page renders it and the reader
sees it highlighted; marks are session-scoped (turning the page
clears them) and never touch the compiled page. The mark count
publishes back with the reader's pane position, and the tool
WAITS for that count before claiming success: a quote that is
not on the page fails loudly instead of silently. Use
remove=true with the same quote to lift that one mark alone;
use clear=true to wipe every mark. Same law as focus: a
decoupled reader makes the tool fail loudly.""",
    [("quote", "string", "text to highlight, exactly as it "
      "appears on the reader's open page (case-insensitive, "
      "within one text element); with remove=true, the marked "
      "text to lift", False),
     ("clear", "boolean", "clear every mark on the reader's "
      "page (default false)", False),
     ("remove", "boolean", "lift the mark on quote alone, "
      "leaving every other mark (default false)", False)])
def reach_viewer_mark(quote=None, clear=False, remove=False):
    if clear:
        res = _bridge_call("/~session/mark", {"clear": True})
        view, age = _freshest_view()
        _assert_listening(res.get("viewers", 0), view, age)
        return "cleared every page mark — the reader's page is clean"
    if not quote or not str(quote).strip():
        raise ValueError(
            "pass quote (text as it appears on the reader's open "
            "page), or quote with remove=true to lift one mark, "
            "or clear=true")
    q = str(quote).strip()
    # the baseline: how many marks the page already carries
    base, _ = _freshest_view()
    base_marks = (base or {}).get("marks") or 0
    if remove:
        # lifting one mark: the count must DROP, or the quote was
        # never marked (or the pen never landed at all)
        if not base_marks:
            raise ValueError(
                "nothing is marked on the reader's page — there is "
                "no mark to lift")
        res = _bridge_call("/~session/mark", {"remove": q})
        view, age = _freshest_view()
        _assert_listening(res.get("viewers", 0), view, age)
        v = _wait_view(lambda v: (v.get("marks") or 0) < base_marks)
        if not v:
            raise ValueError(
                "that quote is not marked: the pen lifts only a "
                "quote it marked, quoted the same text as the "
                "page renders it — reach_viewer_state reports how "
                "many marks are on the page")
        marks = v["marks"]
        return ("lifted the mark (%d mark%s left) — delivered to "
                "%d viewer%s"
                % (marks, "" if marks == 1 else "s", res["viewers"],
                   "" if res["viewers"] == 1 else "s"))
    res = _bridge_call("/~session/mark", {"quote": q})
    view, age = _freshest_view()
    _assert_listening(res.get("viewers", 0), view, age)
    if view and not view.get("selection"):
        raise ValueError(
            "no page is open in the reader's pane: mark highlights "
            "the OPEN page — reach_viewer_focus a node first "
            "(select opens its page at the top)")
    v = _wait_view(lambda v: (v.get("marks") or 0) > base_marks)
    if not v:
        raise ValueError(
            "the quote was NOT marked: it does not appear on the "
            "reader's open page (or their browser cannot "
            "highlight). Quote the text exactly as the page "
            "renders it — reach_viewer_state shows the page's "
            "nearest heading and how many marks are on it.")
    marks = v["marks"]
    return ("marked the open page (%d mark%s now) — delivered to "
            "%d viewer%s"
            % (marks, "" if marks == 1 else "s", res["viewers"],
               "" if res["viewers"] == 1 else "s"))


@register(
    "reach_viewer_point",
    """Rest a rose dot on the reader's screen — the finger for what
cannot be marked: a node, an edge (its two ends), or a quote of
the open page. The target is semantic and the reader's viewer
resolves it to live screen coordinates, so the dot rides their
camera and pane. action=circle orbits the target a couple of
loops; action=blink flashes it; action=hide removes the dot
(the reader's touch removes it too). The viewer publishes what
the dot sits on, and the tool WAITS for that before claiming
success: a target it could not resolve fails loudly. Same law
as focus: a decoupled reader makes the tool fail loudly.""",
    [("node", "string", "the node id to point at (a folder path "
      "id like efficiency/sparse-attention)", False),
     ("edge", "array", "the edge to point at, its two node ids "
      "[from, to]", False),
     ("quote", "string", "page text to point at, exactly as it "
      "appears on the reader's open page", False),
     ("action", "string", "the gesture: point (default: rest the "
      "dot on the target), circle (orbit it), blink (a look-here "
      "flash), or hide (no target needed)", False)])
def reach_viewer_point(node=None, edge=None, quote=None,
                       action=None):
    action = action or "point"
    if action not in ("point", "circle", "blink", "hide"):
        raise ValueError(
            "action must be one of point, circle, blink, hide")
    if action == "hide":
        res = _bridge_call("/~session/point", {"action": "hide"})
        view, age = _freshest_view()
        _assert_listening(res.get("viewers", 0), view, age)
        return ("pointer hidden — delivered to %d viewer%s"
                % (res["viewers"],
                   "" if res["viewers"] == 1 else "s"))
    if isinstance(edge, str) and "->" in edge:
        edge = [p.strip() for p in edge.split("->", 1)]
    given = [k for k, v in (("node", node), ("edge", edge),
                            ("quote", quote)) if v is not None]
    if len(given) != 1:
        raise ValueError(
            "point needs exactly one target: node (an id), edge "
            "([from, to]), or quote (page text)")
    body = {"action": action}
    if node is not None:
        if not isinstance(node, str) or not node.strip():
            raise ValueError("node must be a node id string")
        body["node"] = node.strip()
        kind, want = "node", node.strip()
    elif edge is not None:
        if (not isinstance(edge, (list, tuple)) or len(edge) != 2 or
                not all(isinstance(e, str) and e.strip()
                        for e in edge)):
            raise ValueError("edge must be [from, to] node ids "
                             "(or a 'from->to' string)")
        edge = [e.strip() for e in edge]
        body["edge"] = edge
        kind, want = "edge", "%s->%s" % (edge[0], edge[1])
    else:
        if not isinstance(quote, str) or not quote.strip():
            raise ValueError("quote must be text as it appears on "
                             "the reader's open page")
        q = quote.strip()[:400]
        body["quote"] = q
        kind, want = "quote", q[:60]
    res = _bridge_call("/~session/point", body)
    view, age = _freshest_view()
    _assert_listening(res.get("viewers", 0), view, age)
    v = _wait_view(lambda v:
                   (v.get("pointer") or {}).get("kind") == kind and
                   (v.get("pointer") or {}).get("ref") == want)
    if not v:
        raise ValueError(
            "the dot could NOT land: the reader's viewer did not "
            "resolve `%s` (an unknown id, a culled or off-canvas "
            "node, a quote that is not on the open page). "
            "reach_viewer_focus the node first so it is on "
            "screen, and reach_viewer_state shows what the dot "
            "sits on." % want)
    gesture = {"point": "resting on", "circle": "circling",
               "blink": "blinking at"}[action]
    return ("the dot is %s %s `%s` — delivered to %d viewer%s"
            % (gesture, {"node": "node", "edge": "edge",
                         "quote": "the text"}[kind], want,
               res["viewers"], "" if res["viewers"] == 1 else "s"))


@register(
    "reach_viewer_end",
    """Close the explanation: the follow button sleeps grey and
the reader's tab returns to plain browsing until the next
steering command begins a new story. Call it when the telling
is over — the tab keeps its own idle backstop (five silent
minutes grey the button by themselves), but the closing word
is politer and immediate. Marks stay on the page (they are
annotations); the pointer dot leaves with the agent. The tool
WAITS for the tab to publish the sleep before claiming it.""",
    [])
def reach_viewer_end():
    res = _bridge_call("/~session/end", {})
    _assert_listening(res.get("viewers", 0), None, 0)
    v = _wait_view(lambda view: view.get("live") is False)
    if not v:
        raise ValueError(
            "the closing word was delivered but the reader's tab "
            "did not publish the sleep — reach_viewer_state shows "
            "where it stands.")
    return ("the explanation is closed — the follow button sleeps "
            "grey, delivered to %d viewer%s"
            % (res["viewers"], "" if res["viewers"] == 1 else "s"))


def _describe_view(view):
    sel = view.get("selection")
    root = view.get("world")
    text = "%s in %s" % (
        "`%s`" % sel if sel else "nothing selected",
        "the home world" if not root else "the `%s` world" % root)
    if view.get("live") and view.get("follow") is False:
        text += " — decoupled by the reader"
    elif not view.get("live"):
        text += " — no explanation steering yet"
    return text
