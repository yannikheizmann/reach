"""The live session bridge: watcher, HTTP surface, and the
viewer MCP tools, exercised against real objects — a real
ThreadingHTTPServer on an ephemeral port, a real recompile of a
temp project — so the test speaks the same wire the browser and
the agent speak."""
import json
import os
import shutil
import socket
import tempfile
import threading
import time
import unittest
import unittest.mock
import urllib.error
import urllib.request
from http.server import (ThreadingHTTPServer,
                         SimpleHTTPRequestHandler)
from pathlib import Path

from reach import session as session_mod
from reach.crawler import Graph
from reach.mcp import registry
from reach.mcp.registry import by_name

registry.load_tools()      # the @register decorators must run

REPO = Path(__file__).resolve().parent.parent


def _free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    return port


class _Handler(session_mod.SessionMixin,
               SimpleHTTPRequestHandler):
    """The session wire surface only: no files, no pdfs — the
    bridge's own answers are what the tests drive."""

    def log_message(self, *a):     # silence the test output
        pass

    def do_GET(self):
        if self._session_route("GET"):
            return
        self._session_json({"error": "not found"}, 404)

    def do_POST(self):
        if self._session_route("POST"):
            return
        self._session_json({"error": "not found"}, 404)


class _BridgeServer:
    """One bridge on one ephemeral port, as a test fixture."""

    def __init__(self, webdir):
        self.tmp = tempfile.TemporaryDirectory()
        if webdir is None:
            self.webdir = Path(self.tmp.name) / "web"
            (self.webdir / "data").mkdir(parents=True)
            (self.webdir / "data" / "graph-data.js").write_text(
                "window.GRAPH_DATA = {};\n")
        else:
            self.webdir = Path(webdir)
        self.bridge = session_mod.Bridge(str(self.webdir))
        _Handler.bridge = self.bridge
        self.port = _free_port()
        self.httpd = ThreadingHTTPServer(
            ("127.0.0.1", self.port), _Handler)
        threading.Thread(target=self.httpd.serve_forever,
                         daemon=True).start()

    def stop(self):
        self.httpd.shutdown()
        self.tmp.cleanup()

    @property
    def url(self):
        return "http://127.0.0.1:%d" % self.port

    def get(self, path):
        with urllib.request.urlopen(self.url + path,
                                    timeout=3) as r:
            return json.loads(r.read().decode("utf-8"))

    def post(self, path, body):
        req = urllib.request.Request(
            self.url + path,
            data=json.dumps(body).encode("utf-8"),
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=3) as r:
            return json.loads(r.read().decode("utf-8"))

    def sse_reader(self):
        """One connected SSE stream. Returns (box, thread): the
        thread fills box["event"] with the first data event."""
        box = {}

        def read():
            req = urllib.request.Request(
                self.url + "/~session/events")
            try:
                with urllib.request.urlopen(req, timeout=5) as r:
                    for raw in r:
                        line = raw.decode("utf-8").strip()
                        if line.startswith("data: "):
                            box["event"] = json.loads(line[6:])
                            return
            except Exception as e:              # noqa: BLE001
                box["error"] = e
        t = threading.Thread(target=read, daemon=True)
        t.start()
        deadline = time.time() + 3
        while time.time() < deadline and self.bridge.clients() < 1:
            time.sleep(0.02)
        return box, t


class SessionBridgeTest(unittest.TestCase):
    def setUp(self):
        self.srv = _BridgeServer(None)
        self.addCleanup(self.srv.stop)

    # -- bridge internals -----------------------------------------

    def test_stamp_matches_the_crawlers_language(self):
        import hashlib
        stamp = self.srv.bridge.stamp()
        raw = (self.srv.webdir / "data" / "graph-data.js")\
            .read_bytes()
        self.assertEqual(stamp,
                         hashlib.sha256(raw).hexdigest()[:12])
        (self.srv.webdir / "data" / "graph-data.js").write_text(
            "window.GRAPH_DATA = {\"n\": 1};\n")
        self.assertNotEqual(self.srv.bridge.stamp(), stamp)

    def test_broadcast_reaches_subscribers_and_drops_silently(self):
        b = self.srv.bridge
        q1, q2 = b.subscribe(), b.subscribe()
        self.assertEqual(b.clients(), 2)
        b.broadcast({"type": "focus-node", "id": "x"})
        self.assertEqual(q1.get(timeout=1)["id"], "x")
        self.assertEqual(q2.get(timeout=1)["id"], "x")
        full = session_mod.queue.Queue(maxsize=1)
        full.put("stale")               # a stalled stream
        b._clients.add(full)
        b.broadcast({"type": "data-updated"})
        self.assertEqual(q1.get(timeout=1)["type"], "data-updated")
        b.unsubscribe(q1)
        b.unsubscribe(q2)
        b.unsubscribe(full)
        self.assertEqual(b.clients(), 0)

    # -- the HTTP surface -------------------------------------------

    def test_ping_status_and_view_roundtrip(self):
        srv = self.srv
        ping = srv.get("/~session/ping")
        self.assertTrue(ping["ok"])
        self.assertFalse(ping["watch"])
        self.assertEqual(srv.get("/~session/status")["viewers"], 0)
        self.assertIsNone(srv.get("/~session/view")["view"])
        srv.post("/~session/view",
                 {"selection": "vectors", "follow": True})
        view = srv.get("/~session/view")["view"]
        self.assertEqual(view["selection"], "vectors")
        self.assertTrue(view["follow"])

    def test_focus_reaches_a_connected_stream(self):
        srv = self.srv
        box, t = srv.sse_reader()
        self.assertEqual(srv.bridge.clients(), 1,
                         "the SSE stream did not register")
        got = srv.post("/~session/focus",
                       {"id": "vectors", "select": True})
        self.assertEqual(got["viewers"], 1)
        t.join(timeout=3)
        self.assertEqual(box["event"]["type"], "focus-node")
        self.assertEqual(box["event"]["id"], "vectors")
        self.assertTrue(box["event"]["select"])
        # the stream is gone: the EOF probe must unregister it
        # within its one-second beat, so a focus with no viewer
        # is honestly delivered to zero
        deadline = time.time() + 3
        while time.time() < deadline and \
                self.srv.bridge.clients() > 0:
            time.sleep(0.05)
        self.assertEqual(self.srv.bridge.clients(), 0)
        self.assertEqual(
            self.srv.post("/~session/focus", {"id": "x"})["viewers"],
            0)

    def test_focus_requires_an_id(self):
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            self.srv.post("/~session/focus", {"select": True})
        self.assertEqual(ctx.exception.code, 400)

    def test_scroll_reaches_a_connected_stream(self):
        box, t = self.srv.sse_reader()
        self.addCleanup(t.join, timeout=3)
        self.assertEqual(
            self.srv.post("/~session/scroll", {"top": 0.5})["viewers"],
            1)
        t.join(timeout=3)
        self.assertEqual(box["event"]["type"], "page-scroll")
        self.assertEqual(box["event"]["top"], 0.5)
        # a heading goes through untouched, an out-of-range
        # fraction is clamped server-side, an empty body is a 400
        self.srv.post("/~session/scroll", {"heading": "content"})
        self.srv.post("/~session/scroll", {"top": 7})
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            self.srv.post("/~session/scroll", {})
        self.assertEqual(ctx.exception.code, 400)

    def test_mark_reaches_a_connected_stream(self):
        # one stream, three events in order: add, remove, clear —
        # a multi-event reader, so the remove broadcast is heard
        # without racing a second single-event stream
        events = []

        def read():
            req = urllib.request.Request(
                self.srv.url + "/~session/events")
            try:
                with urllib.request.urlopen(req, timeout=10) as r:
                    for raw in r:
                        line = raw.decode("utf-8").strip()
                        if line.startswith("data: "):
                            events.append(json.loads(line[6:]))
                            if len(events) >= 3:
                                return
            except Exception:               # the test server stopped
                pass
        t = threading.Thread(target=read, daemon=True)
        t.start()
        self.addCleanup(t.join, timeout=3)
        deadline = time.time() + 3
        while time.time() < deadline and self.srv.bridge.clients() < 1:
            time.sleep(0.02)
        self.assertEqual(
            self.srv.post("/~session/mark",
                          {"quote": "the score"})["viewers"], 1)
        self.assertEqual(
            self.srv.post("/~session/mark",
                          {"remove": "the score"})["ok"], True)
        self.assertEqual(
            self.srv.post("/~session/mark", {"clear": True})["ok"],
            True)
        deadline = time.time() + 3
        while time.time() < deadline and len(events) < 3:
            time.sleep(0.02)
        t.join(timeout=3)
        self.assertEqual(len(events), 3)
        self.assertEqual(events[0],
                         {"type": "page-mark", "action": "add",
                          "quote": "the score"})
        self.assertEqual(events[1],
                         {"type": "page-mark", "action": "remove",
                          "quote": "the score"})
        self.assertEqual(events[2],
                         {"type": "page-mark", "action": "clear"})
        # empty and blank bodies are 400s
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            self.srv.post("/~session/mark", {})
        self.assertEqual(ctx.exception.code, 400)
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            self.srv.post("/~session/mark", {"quote": "   "})
        self.assertEqual(ctx.exception.code, 400)
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            self.srv.post("/~session/mark", {"remove": "   "})
        self.assertEqual(ctx.exception.code, 400)

    def test_point_reaches_a_connected_stream(self):
        box, t = self.srv.sse_reader()
        self.addCleanup(t.join, timeout=3)
        self.assertEqual(
            self.srv.post("/~session/point",
                          {"action": "circle",
                           "edge": ["a", "b"]})["viewers"], 1)
        t.join(timeout=3)
        self.assertEqual(box["event"]["type"], "page-point")
        self.assertEqual(box["event"]["action"], "circle")
        self.assertEqual(box["event"]["edge"], ["a", "b"])
        # a quote target, a hide, and the shape failures
        self.assertEqual(
            self.srv.post("/~session/point",
                          {"action": "blink", "quote": "here"})["ok"],
            True)
        self.assertEqual(
            self.srv.post("/~session/point",
                          {"action": "hide"})["ok"], True)
        for bad in ({"action": "point"},                 # no target
                    {"action": "point", "node": "a",    # two targets
                     "quote": "b"},
                    {"action": "wag", "node": "a"},     # no such gesture
                    {"action": "pulse", "node": "a"},   # old name, now blink
                    {"action": "point", "edge": ["a"]},  # half an edge
                    {"action": "point", "node": ""}):   # blank id
            with self.assertRaises(urllib.error.HTTPError) as ctx:
                self.srv.post("/~session/point", bad)
            self.assertEqual(ctx.exception.code, 400)


class WatcherTest(unittest.TestCase):
    """A real project, a real recompile, a real broadcast."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / "project"
        self.out = Path(self.tmp.name) / "web"
        self.root.mkdir()
        (self.root / "GOAL.md").write_text("# Test\n")
        entry = self.root / "_reach"
        entry.mkdir()
        (entry / ".meta").write_text(
            "---\nid: test-topic\n---\n# Topic\n")
        (entry / "branch").mkdir()
        (entry / "branch" / ".meta").write_text("# Branch\n")
        shutil.copytree(REPO / "webapp", self.out)
        Graph(str(self.root), offline=True).crawl()\
            .write(str(self.out))
        self.bridge = session_mod.Bridge(str(self.out))
        self.watcher = session_mod.Watcher(
            str(self.root), str(self.out), self.bridge,
            poll=0.05, quiet=0.15)
        self.watcher.start()
        self.addCleanup(self.watcher.stop)
        self.q = self.bridge.subscribe()

    def _wait_event(self, timeout=10):
        deadline = time.time() + timeout
        while time.time() < deadline:
            try:
                return self.q.get(timeout=0.5)
            except Exception:              # noqa: BLE001
                pass
        raise AssertionError("no watcher event arrived")

    def test_a_quiet_change_recompiles_and_announces(self):
        stamp0 = self.bridge.stamp()
        time.sleep(0.3)                    # let a snapshot settle
        (self.root / "_reach" / "branch" / ".meta")\
            .write_text("# Branch, edited\n")
        event = self._wait_event()
        self.assertEqual(event["type"], "data-updated")
        self.assertNotEqual(event["stamp"], stamp0)
        self.assertTrue(self.bridge.watch)
        # the recompiled build really contains the edit
        data = json.loads(
            (self.out / "data" / "graph-data.js")
            .read_text().split("window.GRAPH_DATA = ", 1)[1]
            .rsplit(";", 1)[0])
        titles = [n.get("title") for n in data["nodes"]]
        self.assertIn("Branch, edited", titles)

    def test_a_failed_recompile_never_kills_the_watcher(self):
        """The agent edits THROUGH broken intermediate states; the
        watcher must skip a failed rebuild and still announce the
        next quiet one."""
        calls = {"n": 0}

        def flaky():
            calls["n"] += 1
            if calls["n"] == 1:
                raise RuntimeError("mid-edit state")
            return "rebuilt"
        self.watcher._compile = flaky
        (self.root / "_reach" / "branch" / ".meta")\
            .write_text("# Branch, half-edited\n")
        # the failed rebuild happens (and is skipped); only a
        # NEXT change reaches the good rebuild
        deadline = time.time() + 5
        while time.time() < deadline and calls["n"] < 1:
            time.sleep(0.05)
        (self.root / "_reach" / "branch" / ".meta")\
            .write_text("# Branch, edited again\n")
        event = self._wait_event()
        self.assertEqual(event["type"], "data-updated")
        self.assertGreaterEqual(calls["n"], 2)

    def test_output_inside_the_project_is_not_watched(self):
        """The watcher must not watch its own output: compiling
        into a folder inside the project must not re-trigger."""
        inner = self.root / "inside-out"
        shutil.copytree(self.out, inner)
        w = session_mod.Watcher(str(self.root), str(inner),
                                self.bridge, poll=0.05, quiet=0.15)
        snap = w._snapshot()
        self.assertFalse(
            any(p.startswith(str(inner) + os.sep) for p in snap))


class ViewerToolsTest(unittest.TestCase):
    """The MCP tools against a live bridge, exactly the way an
    agent's process talks to it."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.srv = _BridgeServer(None)
        self.addCleanup(self.srv.stop)
        # a tiny real project for focus validation
        self.root = Path(self.tmp.name) / "project"
        self.root.mkdir()
        (self.root / "GOAL.md").write_text("# Test\n")
        entry = self.root / "_reach"
        entry.mkdir()
        (entry / ".meta").write_text(
            "---\nid: test-topic\n---\n# Topic\n")
        (entry / "vectors").mkdir()
        (entry / "vectors" / ".meta").write_text("# Vectors\n")

    def _tool(self, name, **args):
        fn = by_name(name)["fn"]
        env = dict(os.environ,
                   REACH_BRIDGE_URL=self.srv.url)
        with unittest.mock.patch.dict(os.environ, env):
            return fn(**args)

    def test_pins_keep_the_last_ten_and_clear(self):
        for i in range(12):
            self.srv.bridge.pin({"page": "n%d" % i})
        pins = self.srv.bridge.pins()
        self.assertEqual(len(pins), 10)
        self.assertEqual(pins[0]["page"], "n2")   # oldest kept: #3
        self.assertEqual(pins[-1]["page"], "n11")
        self.assertTrue(all("at" in p for p in pins))
        n = self.srv.bridge.clear_pins()
        self.assertEqual(n, 10)
        self.assertEqual(self.srv.bridge.pins(), [])

    def test_ask_rings_and_clear_resets_the_bell(self):
        self.assertIsNone(self.srv.bridge.asked_at())
        at1 = self.srv.bridge.ask()
        self.assertEqual(self.srv.bridge.asked_at(), at1)
        time.sleep(0.01)
        at2 = self.srv.bridge.ask()      # ringing again re-stamps
        self.assertGreater(at2, at1)
        self.srv.bridge.clear_pins()     # answered: bell resets too
        self.assertIsNone(self.srv.bridge.asked_at())

    def test_ack_marks_pins_answered_without_removing(self):
        self.srv.bridge.pin({"page": "vectors"})
        self.assertIsNone(self.srv.bridge.acked_at())
        at = self.srv.bridge.ack()
        self.assertEqual(self.srv.bridge.acked_at(), at)
        # the answer marks, it never empties: the pin stays
        self.assertEqual(len(self.srv.bridge.pins()), 1)
        time.sleep(0.01)
        self.srv.bridge.pin({"page": "attention"})
        # the older pin is answered; the newer one waits
        acked = self.srv.bridge.acked_at()
        states = [p["at"] <= acked for p in self.srv.bridge.pins()]
        self.assertEqual(states, [True, False])
        self.srv.bridge.clear_pins()
        self.assertIsNone(self.srv.bridge.acked_at())

    def test_pin_route_rings_acks_and_reads_the_stamps(self):
        ring = self.srv.post("/~session/pin", {"ask": True})
        self.assertTrue(ring["ok"])
        self.assertGreater(ring["askedAt"], 0)
        ack = self.srv.post("/~session/pin", {"ack": True})
        self.assertTrue(ack["ok"])
        self.assertGreaterEqual(ack["ackedAt"], ring["askedAt"])
        j = self.srv.get("/~session/pin")
        self.assertEqual(j["askedAt"], ring["askedAt"])
        self.assertEqual(j["ackedAt"], ack["ackedAt"])
        self.assertEqual(j["pins"], [])
        c = self.srv.post("/~session/pin", {"clear": True})
        self.assertEqual(c["cleared"], 0)
        j = self.srv.get("/~session/pin")
        self.assertIsNone(j["askedAt"])
        self.assertIsNone(j["ackedAt"])

    def test_status_reports_the_session(self):
        self.srv.bridge.set_view({"selection": "vectors"})
        out = self._tool("reach_viewer_status")
        self.assertIn("viewers connected: 0", out)
        self.assertIn("live recompile (--watch): off", out)
        self.assertIn("vectors", out)

    def test_state_describes_the_readers_view(self):
        self.srv.bridge.set_view(
            {"selection": "vectors", "world": None, "live": True,
             "follow": True, "camera": {"k": 1, "x": 0, "y": 0}})
        out = self._tool("reach_viewer_state")
        self.assertIn("selection: `vectors`", out)
        self.assertIn("agent steering: following", out)

    def test_state_names_a_viewer_where_no_explanation_runs(self):
        # before the first steering command the button is grey and
        # the tab ghosts nothing yet: this command is what wakes it
        self.srv.bridge.set_view(
            {"selection": None, "world": None, "follow": False,
             "camera": {"k": 1, "x": 0, "y": 0}})
        out = self._tool("reach_viewer_state")
        self.assertIn("no explanation steering yet", out)

    def test_state_fails_loudly_when_no_viewer_spoke(self):
        with self.assertRaises(ValueError):
            self._tool("reach_viewer_state")

    def test_focus_validates_then_steers(self):
        q = self.srv.bridge.subscribe()
        out = self._tool("reach_viewer_focus",
                         project=str(self.root), node="vectors")
        self.assertIn("focused `vectors`", out)
        event = q.get(timeout=1)
        self.assertEqual(event["type"], "focus-node")
        self.assertEqual(event["id"], "vectors")

    def test_focus_rejects_an_unknown_node_with_a_hint(self):
        with self.assertRaises(ValueError) as ctx:
            self._tool("reach_viewer_focus",
                       project=str(self.root), node="nope")
        self.assertIn("no node `nope`", str(ctx.exception))

    def test_focus_fails_loudly_when_the_reader_paused_steering(self):
        # the exact failure mode of the first live tour: the
        # reader touched the graph before the agent's first
        # command, every focus was delivered and silently
        # dropped, and the agent narrated to a frozen screen
        box, t = self.srv.sse_reader()
        self.addCleanup(t.join, timeout=3)
        self.assertEqual(self.srv.bridge.clients(), 1)
        self.srv.bridge.set_view(
            {"selection": None, "world": None, "live": True,
             "follow": False, "camera": {"k": 1, "x": 0, "y": 0}})
        with self.assertRaises(ValueError) as ctx:
            self._tool("reach_viewer_focus",
                       project=str(self.root), node="vectors")
        msg = str(ctx.exception)
        self.assertIn("DECOPLED", msg)
        self.assertIn("nothing will move", msg)
        self.assertIn("follow button", msg)
        self.assertIn("Shift-F", msg)

    def test_focus_wakes_a_viewer_where_no_explanation_runs(self):
        # the other side of the liveness law: a decoupled-looking
        # view from a tab where no explanation has begun is NOT a
        # refusal — the steering command itself wakes the follow
        # button and arms following, so the tool must deliver
        box, t = self.srv.sse_reader()
        self.addCleanup(t.join, timeout=3)
        self.srv.bridge.set_view(
            {"selection": None, "world": None,
             "follow": False, "camera": {"k": 1, "x": 0, "y": 0}})
        out = self._tool("reach_viewer_focus",
                         project=str(self.root), node="vectors")
        self.assertIn("delivered to 1 viewer", out)

    def test_end_reaches_a_connected_stream(self):
        box, t = self.srv.sse_reader()
        self.assertEqual(self.srv.bridge.clients(), 1)
        got = self.srv.post("/~session/end", {})
        self.assertEqual(got["viewers"], 1)
        t.join(timeout=3)
        self.assertEqual(box["event"]["type"], "explanation-end")

    def test_end_closes_the_explanation(self):
        # the closing word: the tab publishes the sleep a beat
        # after the command lands, the way a browser's publish
        # does, and the tool waits for that before claiming it
        box, t = self.srv.sse_reader()
        self.addCleanup(t.join, timeout=3)
        self.srv.bridge.set_view(
            {"selection": None, "world": None, "live": True,
             "follow": True, "camera": {"k": 1, "x": 0, "y": 0}})
        timer = threading.Timer(0.3, lambda: self.srv.bridge.set_view(
            {"selection": None, "world": None, "live": False,
             "follow": True, "camera": {"k": 1, "x": 0, "y": 0}}))
        timer.start()
        self.addCleanup(timer.cancel)
        out = self._tool("reach_viewer_end")
        self.assertIn("sleeps grey", out)
        t.join(timeout=3)
        self.assertEqual(box["event"]["type"], "explanation-end")

    def test_status_names_the_pause_in_its_summary(self):
        self.srv.bridge.set_view(
            {"selection": None, "world": None, "live": True,
             "follow": False, "camera": {"k": 1, "x": 0, "y": 0}})
        out = self._tool("reach_viewer_status")
        self.assertIn("decoupled by the reader", out)

    def test_scroll_glides_the_open_page(self):
        box, t = self.srv.sse_reader()
        self.addCleanup(t.join, timeout=3)
        self.srv.bridge.set_view(
            {"selection": "vectors", "world": None, "follow": True,
             "paneScroll": {"top": 0, "heading": None},
             "camera": {"k": 1, "x": 0, "y": 0}})
        out = self._tool("reach_viewer_scroll", fraction=0.5)
        self.assertIn("50% down", out)
        # the first reader consumed its one event and disconnected;
        # the second command needs a connected viewer too
        box, t = self.srv.sse_reader()
        self.addCleanup(t.join, timeout=3)
        out = self._tool("reach_viewer_scroll", heading="content")
        self.assertIn("first heading matching", out)

    def test_scroll_needs_a_target(self):
        with self.assertRaises(ValueError) as ctx:
            self._tool("reach_viewer_scroll")
        self.assertIn("pass fraction", str(ctx.exception))
        with self.assertRaises(ValueError) as ctx:
            self._tool("reach_viewer_scroll", fraction=2)
        self.assertIn("[0, 1]", str(ctx.exception))

    def test_scroll_fails_loudly_with_no_page_open(self):
        box, t = self.srv.sse_reader()
        self.addCleanup(t.join, timeout=3)
        self.srv.bridge.set_view(
            {"selection": None, "world": None, "follow": True,
             "camera": {"k": 1, "x": 0, "y": 0}})
        with self.assertRaises(ValueError) as ctx:
            self._tool("reach_viewer_scroll", fraction=0.5)
        self.assertIn("no page is open", str(ctx.exception))

    def test_scroll_fails_loudly_when_the_reader_paused_steering(self):
        box, t = self.srv.sse_reader()
        self.addCleanup(t.join, timeout=3)
        self.srv.bridge.set_view(
            {"selection": "vectors", "world": None, "live": True,
             "follow": False,
             "camera": {"k": 1, "x": 0, "y": 0}})
        with self.assertRaises(ValueError) as ctx:
            self._tool("reach_viewer_scroll", fraction=0.5)
        self.assertIn("DECOPLED", str(ctx.exception))

    # -- the pen and the finger -------------------------------------

    def _view(self, **over):
        v = {"selection": "vectors", "world": None, "live": True,
             "follow": True,
             "paneScroll": {"top": 0, "heading": None},
             "marks": 0, "pointer": None,
             "camera": {"k": 1, "x": 0, "y": 0}}
        v.update(over)
        return v

    def _reader(self, **later):
        """A connected viewer whose tab answers a beat after the
        next command lands, the way a browser's publish does."""
        box, t = self.srv.sse_reader()
        self.addCleanup(t.join, timeout=3)
        self.srv.bridge.set_view(self._view())
        if later:
            timer = threading.Timer(
                0.3, lambda: self.srv.bridge.set_view(later))
            timer.start()
            self.addCleanup(timer.cancel)
        return box, t

    def test_mark_waits_for_the_landed_count(self):
        self._reader(marks=2)
        out = self._tool("reach_viewer_mark", quote="the score")
        self.assertIn("2 marks now", out)

    def test_mark_fails_loudly_when_the_quote_is_not_on_the_page(self):
        self._reader()      # the count never rises: no such text
        with self.assertRaises(ValueError) as ctx:
            self._tool("reach_viewer_mark", quote="not there")
        self.assertIn("NOT marked", str(ctx.exception))

    def test_mark_clear_wipes_the_page(self):
        self.srv.bridge.set_view(self._view(marks=2))
        box, t = self.srv.sse_reader()
        self.addCleanup(t.join, timeout=3)
        out = self._tool("reach_viewer_mark", clear=True)
        self.assertIn("cleared", out)

    def test_mark_remove_lifts_one_specific_mark(self):
        # the page carries two marks; a beat after the command the
        # tab publishes one — the lifted quote is gone, the rest
        # stays
        box, t = self.srv.sse_reader()
        self.addCleanup(t.join, timeout=3)
        self.srv.bridge.set_view(self._view(marks=2))
        timer = threading.Timer(
            0.3, lambda: self.srv.bridge.set_view(self._view(marks=1)))
        timer.start()
        self.addCleanup(timer.cancel)
        out = self._tool("reach_viewer_mark", quote="the score",
                         remove=True)
        self.assertIn("1 mark left", out)

    def test_mark_remove_fails_loudly_when_nothing_is_marked(self):
        box, t = self.srv.sse_reader()
        self.addCleanup(t.join, timeout=3)
        self.srv.bridge.set_view(self._view(marks=0))
        with self.assertRaises(ValueError) as ctx:
            self._tool("reach_viewer_mark", quote="the score",
                       remove=True)
        self.assertIn("nothing is marked", str(ctx.exception))

    def test_mark_remove_fails_loudly_when_the_quote_was_not_marked(self):
        # two marks sit on the page, but not this quote: the count
        # never drops, so the tool says so instead of pretending
        box, t = self.srv.sse_reader()
        self.addCleanup(t.join, timeout=3)
        self.srv.bridge.set_view(self._view(marks=2))
        with self.assertRaises(ValueError) as ctx:
            self._tool("reach_viewer_mark", quote="not marked",
                       remove=True)
        self.assertIn("not marked", str(ctx.exception))

    def test_mark_fails_loudly_with_no_page_open(self):
        box, t = self.srv.sse_reader()
        self.addCleanup(t.join, timeout=3)
        self.srv.bridge.set_view(self._view(selection=None))
        with self.assertRaises(ValueError) as ctx:
            self._tool("reach_viewer_mark", quote="anything")
        self.assertIn("no page is open", str(ctx.exception))

    def test_mark_fails_loudly_when_the_reader_paused_steering(self):
        box, t = self.srv.sse_reader()
        self.addCleanup(t.join, timeout=3)
        self.srv.bridge.set_view(self._view(follow=False))
        with self.assertRaises(ValueError) as ctx:
            self._tool("reach_viewer_mark", quote="anything")
        self.assertIn("DECOPLED", str(ctx.exception))

    def test_point_rests_the_dot_and_reports_it(self):
        self._reader(
            pointer={"kind": "node", "ref": "vectors"})
        out = self._tool("reach_viewer_point", node="vectors")
        self.assertIn("the dot is resting on node `vectors`", out)

    def test_point_accepts_an_edge_pair(self):
        self._reader(
            pointer={"kind": "edge", "ref": "a->b"})
        out = self._tool("reach_viewer_point", edge=["a", "b"])
        self.assertIn("the dot is resting on edge `a->b`", out)

    def test_point_fails_loudly_when_the_target_cannot_land(self):
        self._reader()      # the viewer never resolved the target
        with self.assertRaises(ValueError) as ctx:
            self._tool("reach_viewer_point", node="ghost")
        self.assertIn("could NOT land", str(ctx.exception))

    def test_point_hide_needs_no_target(self):
        box, t = self.srv.sse_reader()
        self.addCleanup(t.join, timeout=3)
        self.srv.bridge.set_view(self._view())
        out = self._tool("reach_viewer_point", action="hide")
        self.assertIn("pointer hidden", out)

    def test_point_needs_exactly_one_known_target(self):
        with self.assertRaises(ValueError) as ctx:
            self._tool("reach_viewer_point")
        self.assertIn("exactly one target", str(ctx.exception))
        with self.assertRaises(ValueError) as ctx:
            self._tool("reach_viewer_point", node="a", quote="b")
        self.assertIn("exactly one target", str(ctx.exception))
        with self.assertRaises(ValueError) as ctx:
            self._tool("reach_viewer_point", node="a", action="wag")
        self.assertIn("action must be", str(ctx.exception))
        with self.assertRaises(ValueError) as ctx:
            self._tool("reach_viewer_point", edge=["a"])
        self.assertIn("[from, to]", str(ctx.exception))

    def test_state_reports_marks_and_pointer(self):
        self.srv.bridge.set_view(self._view(
            paneScroll={"top": .3, "heading": "Context"},
            marks=2,
            pointer={"kind": "node", "ref": "vectors"}))
        out = self._tool("reach_viewer_state")
        self.assertIn("page marks: 2 highlights", out)
        self.assertIn("pointer: on node `vectors`", out)

    def test_reading_reports_the_readers_own_underline(self):
        self.srv.bridge.set_view(self._view(
            reading={"text": "the residual stream carries "
                             "positions forward", "node": "vectors"}))
        out = self._tool("reach_viewer_reading")
        self.assertIn("the reader underlined this on `vectors`", out)
        self.assertIn("residual stream", out)

    def test_reading_is_honest_when_nothing_is_selected(self):
        self.srv.bridge.set_view(self._view())
        out = self._tool("reach_viewer_reading")
        self.assertIn("nothing is underlined", out)

    def test_reading_fails_loudly_when_no_viewer_spoke(self):
        with self.assertRaises(ValueError):
            self._tool("reach_viewer_reading")

    def test_hand_names_what_the_hand_hovers(self):
        self.srv.bridge.set_view(self._view(
            hand={"x": 400, "y": 300, "spread": 0,
                  "region": "pane", "targets": [], "age": 0,
                  "over": 'the pane\'s button "Connectors"'}))
        out = self._tool("reach_viewer_hand")
        self.assertIn('over: the pane\'s button "Connectors"', out)

    def test_hand_reports_a_held_target(self):
        self.srv.bridge.set_view(self._view(
            hand={"x": 400, "y": 300, "spread": 2.1,
                  "region": "canvas", "targets": ["vectors"],
                  "age": 0}))
        out = self._tool("reach_viewer_hand")
        self.assertIn("resting on one specific target", out)
        self.assertIn("over node `vectors`", out)
        self.assertIn("spread 2.1px", out)

    def test_hand_reports_a_circling_group(self):
        self.srv.bridge.set_view(self._view(
            hand={"x": 400, "y": 300, "spread": 64.0,
                  "region": "canvas",
                  "targets": ["vectors", "attention", "softmax"],
                  "age": 0}))
        out = self._tool("reach_viewer_hand")
        self.assertIn("sweeping wide across the view", out)
        self.assertIn("likely pointing at the group", out)

    def test_hand_reports_a_resting_hand_by_its_age(self):
        self.srv.bridge.set_view(self._view(
            hand={"x": 400, "y": 300, "spread": 0,
                  "region": "pane", "targets": [], "age": 6000}))
        out = self._tool("reach_viewer_hand")
        self.assertIn("holding still on one spot", out)

    def test_hand_is_honest_when_the_hand_is_gone(self):
        self.srv.bridge.set_view(self._view())
        out = self._tool("reach_viewer_hand")
        self.assertIn("not on the page right now", out)

    def test_hand_fails_loudly_when_no_viewer_spoke(self):
        with self.assertRaises(ValueError):
            self._tool("reach_viewer_hand")

    def test_pins_list_the_readers_frozen_moments(self):
        self.srv.bridge.pin({
            "page": "vectors",
            "reading": {"text": "the residual stream",
                        "node": "vectors"},
            "hand": None})
        self.srv.bridge.pin({
            "page": "attention",
            "reading": None,
            "hand": {"x": 400, "y": 300, "spread": 3.2,
                     "region": "canvas", "over": "node `x`",
                     "targets": ["x"], "age": 0}})
        out = self._tool("reach_viewer_pins")
        self.assertIn("2 pins waiting, oldest first", out)
        self.assertIn("pin 1", out)
        self.assertIn("underlined: \"the residual stream\"", out)
        self.assertIn("pin 2", out)
        self.assertIn("over node `x`", out)

    def test_pins_clear_empties_the_queue(self):
        self.srv.bridge.pin({"page": "vectors", "hand": {}})
        out = self._tool("reach_viewer_pins", clear=True)
        self.assertIn("queue cleared (1 pin removed)", out)
        self.assertEqual(self.srv.bridge.pins(), [])

    def test_pins_are_honest_when_the_queue_is_empty(self):
        out = self._tool("reach_viewer_pins")
        self.assertIn("no pins waiting", out)

    def test_pins_ring_when_the_reader_asked(self):
        self.srv.bridge.pin({"page": "vectors", "hand": {}})
        self.srv.bridge.ask()
        out = self._tool("reach_viewer_pins")
        self.assertIn("RANG", out)
        self.assertIn("1 pin waiting", out)

    def test_pins_ring_resets_when_the_queue_clears(self):
        self.srv.bridge.pin({"page": "vectors", "hand": {}})
        self.srv.bridge.ask()
        out = self._tool("reach_viewer_pins", clear=True)
        self.assertIn("RANG", out)
        self.assertIn("queue cleared (1 pin removed)", out)
        self.assertIsNone(self.srv.bridge.asked_at())
        self.assertIn("no pins waiting", self._tool("reach_viewer_pins"))

    def test_pins_answered_stay_queued_and_new_ones_show(self):
        self.srv.bridge.pin({"page": "vectors", "hand": {}})
        first = self._tool("reach_viewer_pins")   # answers pin 1
        self.assertIn("NEW since your last answer", first)
        self.assertIn("pins marked answered", first)
        self.assertEqual(len(self.srv.bridge.pins()), 1)
        self.srv.bridge.pin({"page": "attention", "hand": {}})
        second = self._tool("reach_viewer_pins")  # pin 2 is new
        self.assertIn("already answered - still queued", second)
        self.assertIn("NEW since your last answer", second)
        self.assertEqual(len(self.srv.bridge.pins()), 2)
        # the ring waits until the answer marks it
        self.srv.bridge.ask()
        third = self._tool("reach_viewer_pins")
        self.assertIn("RANG", third)

    def test_pins_peek_marks_nothing(self):
        self.srv.bridge.pin({"page": "vectors", "hand": {}})
        out = self._tool("reach_viewer_pins", ack=False)
        self.assertIn("NEW since your last answer", out)
        self.assertNotIn("pins marked answered", out)
        self.assertIsNone(self.srv.bridge.acked_at())

    def test_a_missing_bridge_teaches_the_fix(self):
        from reach.mcp.tools import session as tools
        env = dict(os.environ,
                   REACH_BRIDGE_URL="http://127.0.0.1:1")
        with unittest.mock.patch.dict(os.environ, env):
            with self.assertRaises(ValueError) as ctx:
                tools.reach_viewer_status()
        self.assertIn("--serve", str(ctx.exception))
