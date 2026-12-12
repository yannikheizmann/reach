"""Notes: the reserved folder, its records, the tools that write
them, and the serve routes a page arrives through — exercised
against real folders and a real HTTP server."""
import http.client
import json
import os
import shutil
import tempfile
import threading
import unittest
import unittest.mock
from http.server import ThreadingHTTPServer

from reach import crawler
from reach.mcp import httpapi, protocol, registry
from reach.mcp.registry import by_name

TOOLS = registry.load_tools()


def _call(name, **args):
    return by_name(name)["fn"](**args)


def _png():
    """A 1x1 png, enough for a page's file."""
    import base64
    return base64.b64decode(
        "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR4"
        "nGP4z8DwHwAFAAH/q842iQAAAABJRU5ErkJggg==")


class Notes(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-notes-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.proj = os.path.join(self.tmp, "topic")
        os.makedirs(os.path.join(self.proj, "_reach", "eigen",
                                 "_notes"))
        with open(os.path.join(self.proj, "_reach", ".meta"), "w") as f:
            f.write("---\nid: root\n---\n# Root\n\nThe root.\n")
        with open(os.path.join(self.proj, "_reach", "eigen", ".meta"),
                  "w") as f:
            f.write("---\nid: eigen\n---\n# Eigen\n\nThe topic.\n")
        self.notes = os.path.join(self.proj, "_reach", "eigen",
                                  "_notes")
        with open(os.path.join(self.notes, "page.png"), "wb") as f:
            f.write(_png())
        with open(os.path.join(self.notes, "page.md"), "w") as f:
            f.write("# The page\n\nA transcribed page.\n")
        with open(os.path.join(self.notes, "box.excalidraw"),
                  "w") as f:
            json.dump({"type": "excalidraw", "version": 2,
                       "elements": [{"type": "rectangle", "x": 0,
                                     "y": 0, "width": 10,
                                     "height": 10}]}, f)
        with open(os.path.join(self.notes, "notes.json"), "w") as f:
            json.dump([{"key": "page", "date": "2026-01-02T00:00:00",
                        "title": "Named by notes.json"}], f)
        self.g = crawler.Graph(self.proj, offline=True).crawl()

    def test_the_files_are_the_notes(self):
        ids = {n for n, x in self.g.nodes.items()
               if x.get("noteType")}
        self.assertEqual(ids, {"eigen/_notes/page",
                               "eigen/_notes/box"})
        page = self.g.nodes["eigen/_notes/page"]
        self.assertEqual(page["noteType"], "image")
        self.assertEqual(page["noteTitle"], "Named by notes.json")
        self.assertEqual(page["noteDate"], "2026-01-02T00:00:00")
        self.assertEqual(page["docText"], "# The page\n\nA "
                         "transcribed page.\n")
        self.assertEqual(page["noteFile"], "page.png")
        self.assertEqual(sorted(page["files"]), ["page.md", "page.png"])
        box = self.g.nodes["eigen/_notes/box"]
        self.assertEqual(box["noteType"], "scene")

    def test_a_referenced_image_is_an_attachment_not_a_note(self):
        with open(os.path.join(self.notes, "book.reachnotes"),
                  "w") as f:
            json.dump({"type": "reach-notes", "version": 1,
                       "pages": [{"page": {"width": 900,
                                           "height": 700},
                                  "elements": [{
                                      "id": "i", "type": "image",
                                      "x": 1, "y": 2, "width": 3,
                                      "height": 4,
                                      "file": "page.png"}]}]}, f)
        g = crawler.Graph(self.proj, offline=True).crawl()
        ids = {n for n, x in g.nodes.items() if x.get("noteType")}
        self.assertIn("eigen/_notes/book", ids)
        self.assertNotIn("eigen/_notes/page", ids)

    def test_a_stray_md_is_no_note(self):
        with open(os.path.join(self.notes, "orphan.md"), "w") as f:
            f.write("# No page\n\nnothing to show\n")
        g = crawler.Graph(self.proj, offline=True).crawl()
        self.assertNotIn("eigen/_notes/orphan", g.nodes)

    def test_a_notebook_registers_its_pages_and_backgrounds(self):
        with open(os.path.join(self.notes, "book.reachnotes"),
                  "w") as f:
            json.dump({"type": "reach-notes", "version": 1,
                       "pages": [
                           {"page": {"width": 841.89,
                                     "height": 1190.55},
                            "background": {"type": "image",
                                           "file": "page.png"},
                            "elements": [{"type": "freedraw",
                                          "x": 1, "y": 2,
                                          "points": [[0, 0]]}]},
                           {"page": {"width": 841.89,
                                     "height": 1190.55},
                            "elements": []}]}, f)
        g = crawler.Graph(self.proj, offline=True).crawl()
        n = g.nodes["eigen/_notes/book"]
        self.assertEqual(n["noteType"], "notebook")
        self.assertEqual(n["notePages"], 2)
        self.assertIn("book.reachnotes", n["files"])
        out = os.path.join(self.tmp, "site2")
        g.write(out)
        self.assertTrue(os.path.isfile(os.path.join(
            out, "data", "notes",
            "eigen--_notes--book--page.png")))

    def test_the_build_copies_the_pages(self):
        out = os.path.join(self.tmp, "site")
        self.g.write(out)
        self.assertEqual(sorted(os.listdir(
            os.path.join(out, "data", "notes"))),
            ["eigen--_notes--box.excalidraw",
             "eigen--_notes--page.png"])
        self.assertEqual(self.g.nodes["eigen/_notes/page"]["noteFile"],
                         "data/notes/eigen--_notes--page.png")

    def test_tools_list_import_new_and_draw(self):
        root = self.proj
        out = _call("reach_notes", project=root, target="eigen")
        self.assertIn("@page", out)
        src = os.path.join(self.tmp, "photo.png")
        with open(src, "wb") as f:
            f.write(_png())
        _call("reach_note_import", project=root, target="eigen",
              file=src, title="A new page",
              transcription="Read off the page.")
        self.assertTrue(os.path.isfile(os.path.join(
            self.notes, "a-new-page.png")))
        with open(os.path.join(self.notes, "a-new-page.md")) as f:
            self.assertIn("Read off the page.", f.read())
        _call("reach_note_new", project=root, target="eigen",
              title="Drawn by an agent")
        out = _call("reach_note_draw", project=root,
                    target="@drawn-by-an-agent",
                    elements=[{"type": "text", "x": 1, "y": 2,
                               "width": 10, "height": 10,
                               "text": "hello"}])
        self.assertIn("1 (1 added)", out)
        with open(os.path.join(self.notes,
                               "drawn-by-an-agent.excalidraw")) as f:
            self.assertEqual(len(json.load(f)["elements"]), 1)

    def test_import_refuses_a_foreign_file(self):
        bad = os.path.join(self.tmp, "notes.txt")
        with open(bad, "w") as f:
            f.write("x")
        with self.assertRaises(ValueError):
            _call("reach_note_import", project=self.proj,
                  target="eigen", file=bad)

    def test_draw_refuses_an_unknown_element(self):
        _call("reach_note_new", project=self.proj, target="eigen",
              title="Scene")
        with self.assertRaises(ValueError):
            _call("reach_note_draw", project=self.proj,
                  target="@scene",
                  elements=[{"type": "hexagon", "x": 0, "y": 0}])

    def test_draw_refuses_a_non_scene(self):
        with self.assertRaises(ValueError):
            _call("reach_note_draw", project=self.proj,
                  target="@page", elements=[])


class NotesRoutes(unittest.TestCase):
    """The serve's note routes, against a real server."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-notes-http-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.proj = os.path.join(self.tmp, "topic")
        notes = os.path.join(self.proj, "_reach", "eigen", "_notes")
        os.makedirs(notes)
        with open(os.path.join(self.proj, "_reach", ".meta"), "w") as f:
            f.write("---\nid: root\n---\n# Root\n\nx\n")
        with open(os.path.join(self.proj, "_reach", "eigen", ".meta"),
                  "w") as f:
            f.write("---\nid: eigen\n---\n# Eigen\n\nx\n")
        self.notes = notes
        from reach import session as session_mod
        handler = crawler._NoCacheHandler
        handler.bridge = session_mod.Bridge(self.proj)
        handler.project_root = self.proj
        httpd = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=httpd.serve_forever,
                         daemon=True).start()
        self.addCleanup(httpd.server_close)
        self.addCleanup(httpd.shutdown)
        self.conn = http.client.HTTPConnection(
            "127.0.0.1", httpd.server_address[1], timeout=10)
        self.addCleanup(self.conn.close)
        p = unittest.mock.patch.object(
            crawler._NoCacheHandler, "log_message", lambda *a: None)
        p.start()
        self.addCleanup(p.stop)

    def post(self, path, body=None, raw=None):
        self.conn.request(
            "POST", path,
            body=raw if raw is not None else
            json.dumps(body or {}).encode(),
            headers={"Content-Type": "application/json"})
        r = self.conn.getresponse()
        return r.status, r.read().decode()

    def get(self, path):
        self.conn.request("GET", path)
        r = self.conn.getresponse()
        return r.status, r.read().decode()

    def test_upload_lands_in_the_folder(self):
        st, body = self.post(
            "/~session/note-upload?node=eigen%2F_notes&name=a%20page.png",
            raw=_png())
        self.assertEqual(st, 200)
        j = json.loads(body)
        self.assertTrue(os.path.isfile(os.path.join(self.notes,
                                                    j["name"])))
        self.assertTrue(j["note"].startswith("eigen/_notes/a-page"))

    def test_upload_refuses_a_foreign_kind_and_a_foreign_node(self):
        st, _ = self.post(
            "/~session/note-upload?node=eigen%2F_notes&name=x.txt",
            raw=b"x")
        self.assertEqual(st, 400)
        st, _ = self.post(
            "/~session/note-upload?node=..%2F..%2Ftmp&name=x.png",
            raw=_png())
        self.assertEqual(st, 400)

    def test_new_scene_and_scene_save(self):
        st, body = self.post("/~session/note-new?node=eigen%2F_notes")
        self.assertEqual(st, 200)
        key = json.loads(body)["key"]
        scene = {"type": "excalidraw", "version": 2,
                 "elements": [{"type": "ellipse", "x": 1, "y": 2,
                               "width": 3, "height": 4}]}
        st, _ = self.post("/~session/note-scene",
                          {"id": "eigen/_notes/" + key,
                           "scene": scene})
        self.assertEqual(st, 200)
        with open(os.path.join(self.notes, key + ".excalidraw")) as f:
            self.assertEqual(len(json.load(f)["elements"]), 1)
        st, _ = self.post("/~session/note-scene",
                          {"id": "eigen/_notes/" + key,
                           "scene": {"nope": True}})
        self.assertEqual(st, 400)

    def test_the_page_shot_store(self):
        st, _ = self.post("/~session/note-shot",
                          {"id": "eigen/_notes/x", "page": 2,
                           "dataUrl": "data:image/jpeg;base64,QQ=="})
        self.assertEqual(st, 200)
        st, body = self.get("/~session/note-shot?id=eigen%2F_notes%2Fx"
                            "&page=2")
        self.assertEqual(st, 200)
        self.assertEqual(json.loads(body)["dataUrl"],
                         "data:image/jpeg;base64,QQ==")
        st, _ = self.get("/~session/note-shot?id=eigen%2F_notes%2Fx"
                         "&page=3")
        self.assertEqual(st, 404)


class ImageResult(unittest.TestCase):
    def test_a_tool_may_answer_with_an_image(self):
        tools = [{"name": "img", "description": "x",
                  "inputSchema": {"type": "object", "properties": {},
                                  "required": []},
                  "fn": lambda: {"text": "page", "image": {
                      "mimeType": "image/jpeg", "data": "QQ=="}}}]
        r = protocol.handle({"jsonrpc": "2.0", "id": 1,
                             "method": "tools/call",
                             "params": {"name": "img",
                                        "arguments": {}}}, tools)
        kinds = [c["type"] for c in r["result"]["content"]]
        self.assertEqual(kinds, ["text", "image"])
        self.assertEqual(r["result"]["content"][1]["mimeType"],
                         "image/jpeg")

    def test_a_string_answer_stays_one_text_block(self):
        tools = [{"name": "t", "description": "x",
                  "inputSchema": {"type": "object", "properties": {},
                                  "required": []},
                  "fn": lambda: "plain"}]
        r = protocol.handle({"jsonrpc": "2.0", "id": 2,
                             "method": "tools/call",
                             "params": {"name": "t",
                                        "arguments": {}}}, tools)
        self.assertEqual(r["result"]["content"][0]["text"], "plain")


if __name__ == "__main__":
    unittest.main()
