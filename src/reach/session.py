"""The live session bridge for `reach --serve --watch`.

The compiler's output is a static site, and the viewer honors
that: on plain hosting nothing here exists. But when the same
directory is served by reach itself, three more doors open:

  GET  /~session/events   the viewer's inbound stream (SSE):
                          data-updated and focus-node commands
  POST /~session/view     the viewer's outbound state: what the
                          reader is looking at right now
  POST /~session/focus    the agent's steering wheel: glide the
                          reader's camera to a node
  POST /~session/scroll   the agent's page hand: glide the
                          reader's open page to a fraction of
                          its height, or to a heading
  POST /~session/mark     the agent's pen: highlight a quote of
                          the reader's open page, or clear every
                          mark
  POST /~session/point    the agent's finger: rest a dot on a
                          node, an edge, or page text, with
                          circle and blink gestures, or hide it
  POST /~session/pin      the reader's own queue: the p key in
                          the viewer freezes what is underlined
                          and where the hand rests; the last ten
                          wait for the agent's reach_viewer_pins.
                          POST ask=true is the a key: the bell
                          that says "look now"; POST ack=true is
                          the agent's answer mark (the pins stay
                          queued, answered and fresh told apart).
                          GET reads the queue and both stamps,
                           POST clear=true empties everything
  POST /~session/end      the closing word: the explanation is
                          over — the follow button goes grey

Plus the quiet ones the viewer probes with and the agent polls:
GET /~session/ping, /~session/status, /~session/view.

The `~` prefix keeps the namespace out of every project's path
space; the endpoints are answered by the same dev server that
serves the compiled files, so the bridge is one process, one
port, and zero configuration for a reader on the same machine
or behind an SSH forward.

The MCP side (reach/mcp/tools/session.py) talks to these
endpoints over plain HTTP from wherever the agent runs; only
the URL travels (REACH_BRIDGE_URL, default the serve port).
"""
import hashlib
import json
import os
import queue
import re
import select
import socket
import threading
import time
import urllib.parse

HEARTBEAT = 15.0        # seconds between SSE keepalive comments


class Bridge:
    """The shared state of one live session: the connected
    viewers, the freshest view state the reader published, and
    the data stamp of the compiled output. Everything an agent
    can ask about the session lives here; the HTTP surface only
    reads and writes it."""

    def __init__(self, webdir=None):
        self._lock = threading.Lock()
        self._clients = set()          # of queue.Queue — one per SSE stream
        self._view = None              # the latest POSTed view state
        self._view_at = 0.0
        self._pins = []               # the reader's frozen moments (last 10)
        self._asked_at = None         # the reader's bell: when a last rang
        self._acked_at = None         # the agent's answer mark: pins at or
                                      # before this are already answered
        self.watch = False             # True once a watcher recompiles
        self._webdir = webdir
        self._shots = {}               # (note id, page) -> data URL

    # -- clients ------------------------------------------------------

    def subscribe(self):
        q = queue.Queue(maxsize=64)
        with self._lock:
            self._clients.add(q)
        return q

    def unsubscribe(self, q):
        with self._lock:
            self._clients.discard(q)

    def clients(self):
        with self._lock:
            return len(self._clients)

    def broadcast(self, event):
        """Push one event dict to every connected viewer. A full
        queue means a stalled stream: the drop is the client's
        to notice (the ping/status endpoints still tell the
        truth about who is connected)."""
        with self._lock:
            clients = list(self._clients)
        for q in clients:
            try:
                q.put_nowait(event)
            except queue.Full:
                pass

    # -- view state ---------------------------------------------------

    def store_shot(self, nid, page, data_url):
        """Keep the page a viewer rendered: the agent's way to
        read a note's own hand, answered by the tab."""
        with self._lock:
            self._shots[(str(nid), int(page))] = {
                "id": str(nid), "page": int(page),
                "dataUrl": str(data_url),
                "at": round(time.time(), 1)}
            # a page the reader just wrote replaces the old one;
            # keep the map from growing without a bound
            if len(self._shots) > 64:
                oldest = min(self._shots, key=lambda k:
                             self._shots[k]["at"])
                self._shots.pop(oldest, None)
        return len(self._shots)

    def shot(self, nid, page):
        with self._lock:
            return self._shots.get((str(nid), int(page)))

    def set_view(self, view):
        with self._lock:
            self._view = view
            self._view_at = time.time()
            n = len(self._clients)
        return n

    def view(self):
        with self._lock:
            return self._view, self._view_at

    # -- the reader's pins --------------------------------------------
    # The reader's frozen moments: the p key in the viewer posts
    # what is underlined and where the hand rests, and the queue
    # keeps the last ten so one question can carry several
    # places. Answering never removes a pin — the reader may
    # want to ask about one again — so the agent's read leaves
    # an ack stamp instead: pins at or before it are answered,
    # pins after it wait, and the next ring tells the two apart.
    # The pins queue silently; the a key rings the bell
    # (asked_at) when the reader wants the agent's eyes on the
    # queue — pinning is collecting, ringing is asking. Only a
    # clear (the agent's reach_viewer_pins with clear=true)
    # empties the queue and resets both stamps.

    def pin(self, pin):
        """Add one pin, stamped by the bridge's own clock; the
        newest ten stay. Returns the queue's length."""
        with self._lock:
            pin = dict(pin)
            pin["at"] = time.time()
            self._pins.append(pin)
            del self._pins[:-10]
            return len(self._pins)

    def pins(self):
        with self._lock:
            return list(self._pins)

    def ask(self):
        """The reader rang: stamp the bell with the bridge's own
        clock. A fresh ring is newer than any ring the poller has
        seen; ringing again while a ring waits simply re-stamps
        it. Returns the stamp."""
        with self._lock:
            self._asked_at = time.time()
            return self._asked_at

    def asked_at(self):
        with self._lock:
            return self._asked_at

    def ack(self):
        """The agent answered: stamp the mark. Pins at or before
        this moment count as answered; the queue itself is
        untouched, so a pin can be asked about again."""
        with self._lock:
            self._acked_at = time.time()
            return self._acked_at

    def acked_at(self):
        with self._lock:
            return self._acked_at

    def clear_pins(self):
        with self._lock:
            n = len(self._pins)
            self._pins = []
            self._asked_at = None   # answered: the bell resets too
            self._acked_at = None
            return n

    # -- the data stamp -----------------------------------------------

    def stamp(self):
        """The content hash of the compiled graph — the same
        language the crawler stamps into index.html, so a viewer
        and an agent can agree on which build they see."""
        if not self._webdir:
            return None
        try:
            with open(os.path.join(self._webdir, "data",
                                   "graph-data.js"), "rb") as f:
                return hashlib.sha256(f.read()).hexdigest()[:12]
        except OSError:
            return None

    def status(self):
        view, view_at = self.view()
        return {"ok": True, "watch": self.watch,
                "viewers": self.clients(), "stamp": self.stamp(),
                "view": view,
                "viewAgeSeconds": round(time.time() - view_at, 1)
                if view_at else None}


class Watcher(threading.Thread):
    """Recompile on project changes and announce every new
    build to the connected viewers.

    Polling, not inotify: the crawl is a whole-tree read anyway,
    mtime snapshots are portable, and the debounce (a quiet
    window after the last change) coalesces an agent's burst of
    file writes into ONE rebuild — the reader's tab reloads
    once, not once per file.
    """

    POLL = 0.4          # seconds between snapshots
    QUIET = 0.8         # seconds of stillness before a rebuild

    def __init__(self, project_root, outdir, bridge,
                 compile_fn=None, poll=POLL, quiet=QUIET):
        super().__init__(daemon=True, name="reach-watch")
        self.root = os.path.abspath(project_root)
        self.outdir = os.path.abspath(outdir)
        self.bridge = bridge
        self._compile = compile_fn or self._default_compile
        self._poll, self._quiet = poll, quiet
        self._stop = threading.Event()
        # the baseline is taken HERE, in the constructing thread:
        # a snapshot taken inside run() races the first edits — a
        # change written before the thread got scheduled would
        # disappear into the baseline and never be seen
        self._base = self._snapshot()

    def _snapshot(self):
        """path -> mtime for every authoring file, skipping the
        output directory (which may sit inside the project) and
        anything hidden or vendored."""
        snap = {}
        outdir = self.outdir + os.sep
        for dp, dns, fns in os.walk(self.root):
            dns[:] = sorted(d for d in dns
                            if not d.startswith(".")
                            and d not in ("node_modules",))
            for fn in fns:
                if not fn.endswith((".md", ".meta", ".json",
                                    ".pdf", ".png", ".jpg", ".jpeg",
                                    ".webp", ".excalidraw")):
                    continue
                full = os.path.join(dp, fn)
                if full.startswith(outdir):
                    continue
                try:
                    snap[full] = os.path.getmtime(full)
                except OSError:
                    pass        # vanished mid-walk: a change, let the
                                # next snapshot speak for the new state
        return snap

    def _default_compile(self):
        """One offline recompile: no network round-trips, so a
        rebuild cannot stall on a slow arXiv fetch — the cache
        keeps whatever the last online crawl fetched."""
        import io
        from contextlib import redirect_stdout
        from . import crawler
        buf = io.StringIO()
        g = crawler.Graph(self.root, offline=True)
        with redirect_stdout(buf):
            g.crawl()
            g.write(self.outdir)
        return "rebuilt: %d nodes, %d edges" % (len(g.nodes),
                                                len(g.edges))

    def run(self):
        self.bridge.watch = True
        snap = self._base
        pending_at = None
        while not self._stop.is_set():
            time.sleep(self._poll)
            now = self._snapshot()
            if now != snap:
                snap = now
                pending_at = time.time()
                continue
            if pending_at is None:
                continue
            if time.time() - pending_at < self._quiet:
                continue
            pending_at = None
            try:
                msg = self._compile()
            except Exception as ex:            # noqa: BLE001
                # a broken project must not kill the watcher: the
                # agent is mid-edit, the next quiet window retries
                print("watch: recompile failed (%s)" % ex,
                      flush=True)
                continue
            self.bridge.broadcast({"type": "data-updated",
                                   "stamp": self.bridge.stamp()})
            print("watch: %s" % msg, flush=True)

    def stop(self):
        self._stop.set()


class SessionMixin:
    """The /~session/* HTTP surface, mixed into the dev server's
    request handler. Every method answers True when it consumed
    the request, so the host handler stays a plain file server
    for everything else.

    Class attribute `bridge` (a Bridge) is set by serve() before
    the server starts; one serve process is one bridge.
    """

    bridge = None
    #: the project the serve compiled from — the notes routes
    #: write the reader's pages back into it; None disables
    #: every write (a serve of a bare build directory)
    project_root = None

    # -- routing ------------------------------------------------------

    def _session_route(self, method):
        """Dispatch /~session/* — returns True when handled."""
        path = urllib.parse.urlparse(self.path).path
        if not path.startswith("/~session/"):
            return False
        tail = path[len("/~session/"):]
        if method == "GET":
            if tail == "ping":
                self._session_json({"ok": True, "watch":
                                    bool(self.bridge and
                                         self.bridge.watch),
                                    "stamp": self.bridge.stamp()
                                    if self.bridge else None})
            elif tail == "status":
                self._session_json(self.bridge.status())
            elif tail == "view":
                view, view_at = self.bridge.view()
                self._session_json({"view": view,
                                    "ageSeconds": round(
                                        time.time() - view_at, 1)
                                    if view_at else None})
            elif tail == "events":
                self._session_stream()
            elif tail == "note-shot":
                q = urllib.parse.parse_qs(
                    urllib.parse.urlparse(self.path).query)
                nid = (q.get("id") or [""])[0]
                page = (q.get("page") or ["1"])[0]
                if not self.bridge:
                    self._session_json({"error": "no bridge"}, 400)
                else:
                    shot = self.bridge.shot(nid, page)
                    if shot:
                        self._session_json(shot)
                    else:
                        self._session_json(
                            {"error": "no such page shot"}, 404)
            elif tail == "pin":
                if not self.bridge:
                    self._session_json({"error": "no bridge"}, 400)
                else:
                    self._session_json(
                        {"pins": self.bridge.pins(),
                         "askedAt": self.bridge.asked_at(),
                         "ackedAt": self.bridge.acked_at()})
            else:
                self._session_json({"error": "no such endpoint"},
                                   404)
        elif method == "POST":
            if tail == "note-upload":
                self._note_upload()
                return True
            if tail == "note-new":
                self._note_new()
                return True
            if tail == "note-scene":
                body = self._session_body()
                if body is None:
                    return True
                self._note_scene(body)
                return True
            if tail == "note-shot":
                body = self._session_body()
                if body is None:
                    return True
                if not isinstance(body, dict) or not body.get("id") \
                        or not body.get("dataUrl"):
                    self._session_json(
                        {"error": "a shot needs an id and a dataUrl"},
                        400)
                    return True
                n = self.bridge.store_shot(
                    body["id"], body.get("page") or 1,
                    body["dataUrl"])
                self._session_json({"ok": True, "shots": n})
                return True
            if tail == "note-request":
                body = self._session_body()
                if body is None:
                    return True
                if not isinstance(body, dict) or not body.get("id"):
                    self._session_json(
                        {"error": "a request needs an id"}, 400)
                    return True
                self.bridge.broadcast(
                    {"type": "note-shot", "id": body["id"],
                     "page": body.get("page") or 1})
                self._session_json({"ok": True,
                                    "viewers":
                                    self.bridge.clients()})
                return True
            if tail in ("view", "focus", "scroll", "mark", "point",
                        "pin", "end"):
                body = self._session_body()
                if body is None:
                    return True
                if tail == "view":
                    n = self.bridge.set_view(body)
                    self._session_json({"ok": True, "viewers": n})
                elif tail == "pin":
                    # the reader's own queue: a pin lands, a bell
                    # rings, the agent answers, or the queue
                    # empties — never anything in between
                    if isinstance(body, dict) and body.get("ask"):
                        at = self.bridge.ask()
                        self._session_json({"ok": True,
                                            "askedAt": at})
                        return True
                    if isinstance(body, dict) and body.get("ack"):
                        at = self.bridge.ack()
                        self._session_json({"ok": True,
                                            "ackedAt": at})
                        return True
                    if isinstance(body, dict) and body.get("clear"):
                        n = self.bridge.clear_pins()
                        self._session_json({"ok": True, "cleared": n})
                        return True
                    pin = body.get("pin") \
                        if isinstance(body, dict) else None
                    if not isinstance(pin, dict) or (
                            not pin.get("reading") and
                            not pin.get("hand")):
                        self._session_json(
                            {"error": "a pin needs a reading or a "
                             "hand"}, 400)
                        return True
                    n = self.bridge.pin(pin)
                    self._session_json({"ok": True, "pins": n})
                elif tail == "focus":
                    if not isinstance(body, dict) or \
                            not body.get("id"):
                        self._session_json(
                            {"error": "focus needs an id"}, 400)
                        return True
                    self.bridge.broadcast(
                        {"type": "focus-node", "id": body["id"],
                         "select": body.get("select", True)})
                    self._session_json(
                        {"ok": True,
                         "viewers": self.bridge.clients()})
                elif tail == "scroll":
                    # the page scroll: a fraction of the pane's
                    # scrollable height, or a heading to land on.
                    # The browser owns the page geometry (which
                    # pane child scrolls, what headings exist);
                    # here the body is only shaped and relayed
                    event = {}
                    if isinstance(body, dict):
                        try:
                            top = float(body.get("top"))
                        except (TypeError, ValueError):
                            top = None
                        if top is not None and top == top:  # NaN guard
                            event["top"] = min(1.0, max(0.0, top))
                        heading = body.get("heading")
                        if isinstance(heading, str) and heading:
                            event["heading"] = heading
                    if not event:
                        self._session_json(
                            {"error": "scroll needs top (0..1) "
                             "or heading (text)"}, 400)
                        return True
                    event["type"] = "page-scroll"
                    self.bridge.broadcast(event)
                    self._session_json(
                        {"ok": True,
                         "viewers": self.bridge.clients()})
                elif tail == "mark":
                    # the page pen: highlight a quote of the
                    # reader's open page, lift one specific mark,
                    # or clear every mark. The browser owns the
                    # page's text — the viewer finds the quote and
                    # reports the mark count back through its
                    # published view, so the sender can verify it
                    # landed
                    quote = body.get("quote") \
                        if isinstance(body, dict) else None
                    clear = isinstance(body, dict) and \
                        bool(body.get("clear"))
                    remove = body.get("remove") \
                        if isinstance(body, dict) else None
                    if clear:
                        event = {"type": "page-mark",
                                 "action": "clear"}
                    elif isinstance(remove, str) and remove.strip():
                        event = {"type": "page-mark",
                                 "action": "remove",
                                 "quote": remove.strip()[:400]}
                    elif isinstance(quote, str) and quote.strip():
                        event = {"type": "page-mark",
                                 "action": "add",
                                 "quote": quote.strip()[:400]}
                    else:
                        self._session_json(
                            {"error": "mark needs quote (text as "
                             "it appears on the page), remove "
                             "(the quote to lift), or clear"},
                            400)
                        return True
                    self.bridge.broadcast(event)
                    self._session_json(
                        {"ok": True,
                         "viewers": self.bridge.clients()})
                elif tail == "end":
                    # the closing word: no body, no arguments —
                    # the agent says the explanation is over, and
                    # the follow button goes grey (the tab keeps
                    # its own idle backstop for an agent that
                    # forgets or dies)
                    self.bridge.broadcast(
                        {"type": "explanation-end"})
                    self._session_json(
                        {"ok": True,
                         "viewers": self.bridge.clients()})
                else:
                    # the pointer: a dot the agent rests on a
                    # node, an edge, or a quote of the open page,
                    # with gestures (circle, blink). The browser
                    # owns every pixel — it resolves the semantic
                    # target to screen coordinates and publishes
                    # what the dot sits on, so a miss is visible
                    # to the sender as a miss
                    action = body.get("action") \
                        if isinstance(body, dict) else None
                    if action not in ("point", "circle", "blink",
                                      "hide"):
                        self._session_json(
                            {"error": "point action must be one "
                             "of point, circle, blink, hide"},
                            400)
                        return True
                    event = {"type": "page-point", "action": action}
                    if action != "hide":
                        targets = [k for k in ("node", "edge",
                                               "quote")
                                   if isinstance(body, dict) and
                                   body.get(k) is not None]
                        if len(targets) != 1:
                            self._session_json(
                                {"error": "point needs exactly one "
                                 "target: node (an id), edge "
                                 "([from, to]), or quote (page "
                                 "text)"}, 400)
                            return True
                        if targets[0] == "node":
                            if not isinstance(body["node"], str) \
                                    or not body["node"].strip():
                                self._session_json(
                                    {"error": "node must be a node "
                                     "id string"}, 400)
                                return True
                            event["node"] = body["node"].strip()
                        elif targets[0] == "edge":
                            edge = body["edge"]
                            if (not isinstance(edge, list) or
                                    len(edge) != 2 or
                                    not all(isinstance(e, str) and
                                            e.strip()
                                            for e in edge)):
                                self._session_json(
                                    {"error": "edge must be "
                                     "[from, to] node ids"},
                                    400)
                                return True
                            event["edge"] = [e.strip() for e in edge]
                        else:
                            if not isinstance(body["quote"], str) \
                                    or not body["quote"].strip():
                                self._session_json(
                                    {"error": "quote must be text "
                                     "as it appears on the page"},
                                    400)
                                return True
                            event["quote"] = body["quote"].strip()[:400]
                    self.bridge.broadcast(event)
                    self._session_json(
                        {"ok": True,
                         "viewers": self.bridge.clients()})
            else:
                self._session_json({"error": "no such endpoint"},
                                   404)
        return True

    # -- plumbing -----------------------------------------------------

    def _session_json(self, obj, code=200):
        body = json.dumps(obj).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type",
                         "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    # -- notes: the reader's own pages ---------------------------------

    #: what a note's page may arrive as
    NOTE_EXT = (".pdf", ".png", ".jpg", ".jpeg", ".webp")
    NOTE_MAX = 40 * 1024 * 1024

    def _note_folder(self, bundle):
        """The `_notes` folder a bundle id names, inside the
        served project. None when the id is not a notes bundle or
        would escape the project."""
        root = self.project_root
        if not root or not isinstance(bundle, str):
            return None
        from . import crawler          # lazy: crawler imports us
        entry = crawler.find_entry(root)
        if not entry:
            return None
        bundle = bundle.strip("/")
        if not (bundle == "_notes" or bundle.endswith("/_notes")):
            return None
        base = os.path.realpath(os.path.join(root, entry))
        folder = os.path.realpath(os.path.join(base, bundle))
        if not (folder == base or folder.startswith(base + os.sep)):
            return None
        if os.path.basename(folder) != "_notes":
            return None
        return folder

    def _note_upload(self):
        """A page from the reader's own hands: the browser (or the
        iPad on the same network) POSTs the bytes; the serve
        writes them into the project's _notes folder and the
        watcher compiles the note into the live graph."""
        q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        bundle = (q.get("node") or [""])[0]
        name = (q.get("name") or [""])[0]
        folder = self._note_folder(bundle)
        if not folder:
            return self._session_json(
                {"error": "not a notes folder"}, 400)
        ext = os.path.splitext(name)[1].lower()
        if ext not in self.NOTE_EXT:
            return self._session_json(
                {"error": "a page is a pdf or an image"}, 400)
        try:
            n = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            n = 0
        if n <= 0 or n > self.NOTE_MAX:
            return self._session_json(
                {"error": "an empty or oversized page"}, 400)
        raw = self.rfile.read(n)
        stem = re.sub(r"[^a-z0-9]+",
                      "-", os.path.splitext(name)[0].lower())
        stem = stem.strip("-")[:40] or "page"
        stamp = time.strftime("%Y%m%d-%H%M%S")
        out = stem + "-" + stamp + ext
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, out)
        k = 2
        while os.path.exists(path):
            out = "%s-%s-%d%s" % (stem, stamp, k, ext)
            path = os.path.join(folder, out)
            k += 1
        with open(path, "wb") as f:
            f.write(raw)
        self._session_json({
            "ok": True, "name": out,
            "note": bundle + "/" + os.path.splitext(out)[0]}, 200)

    def _note_new(self):
        """A fresh scene: an empty Excalidraw document in the
        bundle, opened from the grid as soon as the watcher
        compiles it."""
        q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        bundle = (q.get("node") or [""])[0]
        folder = self._note_folder(bundle)
        if not folder:
            return self._session_json(
                {"error": "not a notes folder"}, 400)
        stamp = time.strftime("%Y%m%d-%H%M%S")
        key = "scene-" + stamp
        path = os.path.join(folder, key + ".excalidraw")
        k = 2
        while os.path.exists(path):
            key = "scene-%s-%d" % (stamp, k)
            path = os.path.join(folder, key + ".excalidraw")
            k += 1
        scene = {"type": "excalidraw", "version": 2,
                 "source": "reach", "elements": [],
                 "appState": {"viewBackgroundColor": "#ffffff"}}
        os.makedirs(folder, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(scene, f, indent=1)
        self._session_json({"ok": True, "key": key,
                            "id": bundle + "/" + key}, 200)

    def _note_scene(self, body):
        """The canvas saved: write the scene back over its file,
        atomically, never outside the bundle."""
        nid = str(body.get("id") or "")
        scene = body.get("scene")
        bundle, _, key = nid.rpartition("/")
        if not key or not re.fullmatch(r"[a-z0-9][a-z0-9-]*", key):
            return self._session_json({"error": "not a note"}, 400)
        folder = self._note_folder(bundle)
        if not folder:
            return self._session_json(
                {"error": "not a notes folder"}, 400)
        if not isinstance(scene, dict) \
                or not isinstance(scene.get("elements"), list):
            return self._session_json(
                {"error": "a scene is a JSON document with "
                          "elements"}, 400)
        path = os.path.join(folder, key + ".excalidraw")
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(scene, f, indent=1, ensure_ascii=False)
        os.replace(tmp, path)
        self._session_json({"ok": True, "id": nid})

    def _session_body(self):
        """The parsed JSON body of a POST, or None when the
        request was already answered with an error."""
        try:
            n = int(self.headers.get("Content-Length") or 0)
            raw = self.rfile.read(n) if n else b""
            return json.loads(raw or b"{}")
        except ValueError:
            self._session_json({"error": "invalid JSON body"}, 400)
            return None

    def _session_stream(self):
        """The SSE stream: one long-lived response per viewer.
        Heartbeat comments keep intermediaries from timing the
        connection out; the socket is probed for EOF every beat,
        so a closed tab unregisters within a second — an agent's
        focus must never be delivered to a ghost, and its
        delivered-to count must not count one."""
        q = self.bridge.subscribe()
        try:
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(b"retry: 2000\n\n")
            self.wfile.flush()
            last_beat = time.time()
            while True:
                try:
                    event = q.get(timeout=1.0)
                    data = json.dumps(event).encode("utf-8")
                    self.wfile.write(b"data: " + data + b"\n\n")
                    self.wfile.flush()
                except queue.Empty:
                    pass
                # a closed tab reads as EOF: the socket turns
                # readable with nothing to take. The viewer never
                # SENDS on this stream, so readable-empty can only
                # mean gone
                r, _, _ = select.select([self.connection], [], [], 0)
                if r:
                    peek = self.connection.recv(1, socket.MSG_PEEK)
                    if not peek:
                        break
                if time.time() - last_beat >= HEARTBEAT:
                    self.wfile.write(b": hb\n\n")
                    self.wfile.flush()
                    last_beat = time.time()
        except (BrokenPipeError, ConnectionError, OSError):
            pass                       # the viewer went away
        finally:
            self.bridge.unsubscribe(q)
