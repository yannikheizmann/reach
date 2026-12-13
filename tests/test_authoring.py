"""The authoring tools and the HTTP transport, exercised against
real objects: real project folders in a temp directory, the real
compile into a project's own site, and a real HTTP server on an
ephemeral port speaking the same wire a URL-connecting client
speaks."""
import http.client
import json
import os
import shutil
import socket
import tempfile
import threading
import unittest
import unittest.mock
from http.server import ThreadingHTTPServer

from reach.mcp import httpapi, protocol, registry
from reach.mcp.registry import by_name
from reach.mcp.tools import _site

TOOLS = registry.load_tools()      # the @register decorators must run


def _call(name, **args):
    return by_name(name)["fn"](**args)


class _Project(unittest.TestCase):
    """A temp directory per test; `self.proj` is a project path
    inside it that does not exist yet."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-authoring-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.proj = os.path.join(self.tmp, "topic")

    def new(self):
        return _call("reach_project_new", project=self.proj,
                     title="A Test Topic",
                     question="What a scaffolded project holds "
                              "before anything is written into it.")


class ProjectNew(_Project):
    def test_scaffolds_charter_and_root(self):
        out = self.new()
        self.assertIn("@a-test-topic", out)
        with open(os.path.join(self.proj, "_reach", ".meta"),
                  encoding="utf-8") as f:
            meta = f.read()
        self.assertTrue(meta.startswith("---\nid: a-test-topic\n---\n"))
        self.assertIn("# A Test Topic", meta)
        self.assertTrue(os.path.isfile(
            os.path.join(self.proj, "GOAL.md")))

    def test_explicit_goal_and_id(self):
        _call("reach_project_new", project=self.proj, title="T",
              question="Q.", goal="# Charter\n\nOwn words.",
              id="my-handle")
        with open(os.path.join(self.proj, "GOAL.md"),
                  encoding="utf-8") as f:
            self.assertEqual(f.read(), "# Charter\n\nOwn words.\n")
        with open(os.path.join(self.proj, "_reach", ".meta"),
                  encoding="utf-8") as f:
            self.assertIn("id: my-handle", f.read())

    def test_refuses_a_folder_that_is_not_empty(self):
        os.makedirs(self.proj)
        with open(os.path.join(self.proj, "keep.txt"), "w") as f:
            f.write("someone's file")
        with self.assertRaises(ValueError):
            self.new()
        self.assertEqual(os.listdir(self.proj), ["keep.txt"])

    def test_home_relative_path(self):
        with unittest.mock.patch.dict(os.environ,
                                      {"HOME": self.tmp}):
            _call("reach_project_new", project="~/from-home",
                  title="Home", question="Addressed with a tilde.")
        self.assertTrue(os.path.isfile(os.path.join(
            self.tmp, "from-home", "_reach", ".meta")))


class NodeWrite(_Project):
    def setUp(self):
        super().setUp()
        self.new()
        self.base = os.path.join(self.proj, "_reach")

    def write(self, path, **kw):
        kw.setdefault("title", "A Node")
        kw.setdefault("content", "What the node says.")
        return _call("reach_node_write", project=self.proj,
                     path=path, **kw)

    def read(self, *parts):
        with open(os.path.join(self.base, *parts),
                  encoding="utf-8") as f:
            return f.read()

    def test_creates_nested_node(self):
        out = self.write("family/topic", title="The Topic")
        self.assertIn("created", out)
        meta = self.read("family", "topic", ".meta")
        self.assertIn("id: topic", meta)
        self.assertIn("# The Topic", meta)
        self.assertIn("What the node says.", meta)

    def test_rewrite_keeps_unmentioned_edges(self):
        edges = [{"to": "@other", "type": "informs", "note": "n"}]
        self.write("family", edges=edges)
        out = self.write("family", content="Second version.")
        self.assertIn("updated", out)
        self.assertIn("Second version.", self.read("family", ".meta"))
        self.assertEqual(json.loads(self.read("family", ".edges")),
                         edges)

    def test_edges_as_json_string(self):
        self.write("family",
                   edges='[{"to": "@x", "type": "reuses"}]')
        self.assertEqual(json.loads(self.read("family", ".edges")),
                         [{"to": "@x", "type": "reuses"}])

    def test_refuses_bad_edges(self):
        for bad in ("not json", {"to": "@x"}, [{"to": "@x"}],
                    [{"type": "informs"}], ["@x"]):
            with self.assertRaises(ValueError, msg=repr(bad)):
                self.write("family", edges=bad)

    def test_refuses_reserved_folders_and_titles_as_names(self):
        for bad in ("_literature", "family/_videos", "Bad Slug",
                    "UPPER", "family/has space"):
            with self.assertRaises(ValueError, msg=bad):
                self.write(bad)
        self.assertEqual(sorted(os.listdir(self.base)), [".meta"])

    def test_dot_rewrites_the_root(self):
        self.write(".", title="New Root", content="New question.",
                   id="kept-handle")
        meta = self.read(".meta")
        self.assertIn("id: kept-handle", meta)
        self.assertIn("# New Root", meta)

    def test_needs_an_existing_project(self):
        with self.assertRaises(ValueError):
            _call("reach_node_write",
                  project=os.path.join(self.tmp, "nowhere"),
                  path="a", title="A", content="b")


class CompileAndLink(_Project):
    def setUp(self):
        super().setUp()
        self.new()
        _call("reach_node_write", project=self.proj,
              path="family/topic", title="The Topic",
              content="A topic deep enough to link to, with a "
                      "summary long enough to read as one.")
        _call("reach_node_write", project=self.proj,
              path="family", title="The Family",
              content="The first fan-out of the test project, "
                      "holding the one topic that is linked to.")

    def test_compile_builds_the_projects_own_site(self):
        out = _call("reach_compile", project=self.proj)
        self.assertIn("nodes: 3", out)
        self.assertIn("warnings: 0", out)
        site = _site.site_dir(self.proj)
        self.assertTrue(os.path.isfile(
            os.path.join(site, "index.html")))
        with open(os.path.join(site, "data", "graph.json"),
                  encoding="utf-8") as f:
            graph = json.load(f)
        self.assertEqual(sorted(n["id"] for n in graph["nodes"]),
                         [".", "family", "family/topic"])

    def test_compile_never_copies_another_projects_data(self):
        # the install's own webapp carries a compiled example in
        # data/; a fresh project's site must hold only its own
        _call("reach_compile", project=self.proj)
        with open(os.path.join(_site.site_dir(self.proj), "data",
                               "graph.json"), encoding="utf-8") as f:
            self.assertEqual(len(json.load(f)["nodes"]), 3)

    def test_compile_reports_a_warning_verbatim(self):
        os.makedirs(os.path.join(self.proj, "_reach", "untitled"))
        with open(os.path.join(self.proj, "_reach", "untitled",
                               ".meta"), "w") as f:
            f.write("---\nid: untitled\n---\nno heading here\n")
        out = _call("reach_compile", project=self.proj)
        self.assertNotIn("warnings: 0", out)
        self.assertIn("warning", out.lower())

    def test_compile_needs_a_project(self):
        empty = os.path.join(self.tmp, "empty")
        os.makedirs(empty)
        with self.assertRaises(ValueError):
            _call("reach_compile", project=empty)

    def test_link_needs_a_serve(self):
        with self.assertRaises(ValueError):
            _call("reach_link", project=self.proj, target="@topic")

    def test_link_and_serve_reuse_a_live_serve(self):
        # a listening socket stands in for the serve: the state
        # file plus an answering port is all "serving" means.
        # Nobody accepts, so every liveness probe stays queued:
        # the backlog must hold all of them (reach_link probes
        # once, reach_serve once more) — a real serve accepts.
        sock = socket.socket()
        sock.bind(("127.0.0.1", 0))
        sock.listen(8)
        self.addCleanup(sock.close)
        port = sock.getsockname()[1]
        url = "http://127.0.0.1:%d/index.html" % port
        _site.write_state(self.proj, {"port": port, "pid": 0,
                                      "url": url, "watch": True})
        out = _call("reach_link", project=self.proj,
                    target="@topic")
        self.assertIn(url + "#n=family%2Ftopic&rail=1", out)
        with unittest.mock.patch.object(_site, "spawn_server") as sp:
            out = _call("reach_serve", project=self.proj)
        sp.assert_not_called()
        self.assertIn("already serving", out)

    def test_a_dead_port_is_not_serving(self):
        port = _site.free_port()
        _site.write_state(self.proj, {
            "port": port, "pid": 0, "watch": True,
            "url": "http://127.0.0.1:%d/index.html" % port})
        self.assertIsNone(_site.serving_url(self.proj))


class Protocol(unittest.TestCase):
    def test_initialize_echoes_the_clients_version(self):
        r = protocol.handle({"jsonrpc": "2.0", "id": 1,
                             "method": "initialize", "params": {
                                 "protocolVersion": "2025-11-25"}},
                            TOOLS)
        self.assertEqual(r["result"]["protocolVersion"],
                         "2025-11-25")
        self.assertEqual(r["result"]["serverInfo"]["name"], "reach")

    def test_notification_gets_no_reply(self):
        self.assertIsNone(protocol.handle(
            {"jsonrpc": "2.0",
             "method": "notifications/initialized"}, TOOLS))

    def test_tools_list_carries_the_authoring_tools(self):
        r = protocol.handle({"jsonrpc": "2.0", "id": 2,
                             "method": "tools/list"}, TOOLS)
        names = {t["name"] for t in r["result"]["tools"]}
        self.assertLessEqual(
            {"reach_project_new", "reach_node_write",
             "reach_compile", "reach_serve", "reach_link"}, names)
        for t in r["result"]["tools"]:
            self.assertNotIn("fn", t)

    def test_errors(self):
        def call(method, params=None):
            return protocol.handle({"jsonrpc": "2.0", "id": 9,
                                    "method": method,
                                    "params": params}, TOOLS)
        self.assertEqual(call("no/such")["error"]["code"], -32601)
        self.assertEqual(call("tools/call", {"name": "nope"})
                         ["error"]["code"], -32602)
        r = call("tools/call", {"name": "reach_compile",
                                "arguments": {"bogus": 1}})
        self.assertTrue(r["result"]["isError"])
        self.assertIn("unknown argument", r["result"]["content"]
                      [0]["text"])
        r = call("tools/call", {"name": "reach_compile", "arguments": {
            "project": "/nonexistent/reach/project"}})
        self.assertTrue(r["result"]["isError"])


class Http(unittest.TestCase):
    def serve(self, token=None):
        httpd = ThreadingHTTPServer(("127.0.0.1", 0),
                                    httpapi._Handler)
        httpd.tools = TOOLS
        httpd.token = token
        threading.Thread(target=httpd.serve_forever,
                         daemon=True).start()
        self.addCleanup(httpd.server_close)
        self.addCleanup(httpd.shutdown)
        conn = http.client.HTTPConnection(
            "127.0.0.1", httpd.server_address[1], timeout=10)
        self.addCleanup(conn.close)
        return conn

    def setUp(self):
        patcher = unittest.mock.patch.object(
            httpapi._Handler, "log_message", lambda *a: None)
        patcher.start()
        self.addCleanup(patcher.stop)

    @staticmethod
    def post(conn, body, path="/mcp", headers=None):
        if not isinstance(body, (bytes, str)):
            body = json.dumps(body)
        conn.request("POST", path, body=body, headers=dict(
            {"Content-Type": "application/json"}, **(headers or {})))
        r = conn.getresponse()
        return r.status, r.read().decode("utf-8")

    def test_handshake_list_and_notification(self):
        conn = self.serve()
        status, text = self.post(conn, {
            "jsonrpc": "2.0", "id": 1, "method": "initialize",
            "params": {"protocolVersion": "2025-06-18"}})
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(text)["result"]["serverInfo"]
                         ["name"], "reach")
        status, text = self.post(conn, {
            "jsonrpc": "2.0", "method": "notifications/initialized"})
        self.assertEqual((status, text), (202, ""))
        status, text = self.post(conn, {
            "jsonrpc": "2.0", "id": 2, "method": "tools/list"})
        self.assertEqual(len(json.loads(text)["result"]["tools"]),
                         len(TOOLS))

    def test_wire_errors(self):
        conn = self.serve()
        status, text = self.post(conn, "this is not json")
        self.assertEqual(status, 400)
        self.assertEqual(json.loads(text)["error"]["code"], -32700)
        status, _ = self.post(conn, "[1, 2]")
        self.assertEqual(status, 400)
        status, _ = self.post(conn, {"id": 1, "method": "ping"},
                              path="/elsewhere")
        self.assertEqual(status, 404)
        conn.request("GET", "/mcp")
        r = conn.getresponse()
        r.read()
        self.assertEqual(r.status, 405)
        self.assertEqual(r.getheader("Allow"), "POST")

    def test_bearer_token_and_keep_alive(self):
        # the refused request and the accepted one ride the SAME
        # connection: a refusal that left its body unread would
        # corrupt the request that follows it
        conn = self.serve(token="s3cret")
        ping = {"jsonrpc": "2.0", "id": 7, "method": "ping"}
        status, _ = self.post(conn, ping)
        self.assertEqual(status, 401)
        status, _ = self.post(conn, ping, headers={
            "Authorization": "Bearer wrong"})
        self.assertEqual(status, 401)
        status, text = self.post(conn, ping, headers={
            "Authorization": "Bearer s3cret"})
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(text),
                         {"jsonrpc": "2.0", "id": 7, "result": {}})


if __name__ == "__main__":
    unittest.main()
