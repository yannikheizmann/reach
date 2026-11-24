#!/usr/bin/env python3
"""research-visualization crawler (v1) — see FORMAT.md.

Walks a folder-structured research project and emits the graph
(node per folder + declared file-nodes; tree edges + index edges)
as graph.json and graph-data.js for the webapp.

Usage:
  python3 crawler.py <project-root> [-o <webapp-dir>] [--serve [PORT]]

Zero third-party dependencies. Python 3.9+.
"""
import argparse
import json
import os
import sys
import threading
import webbrowser
from http.server import HTTPServer, SimpleHTTPRequestHandler

DEFAULT_IGNORE = {".git", "__pycache__", "node_modules", ".DS_Store",
                  ".wiki-graph", ".brain-map"}


def read_text(path, limit=None):
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            return f.read(limit) if limit else f.read()
    except OSError:
        return ""


def first_heading(text):
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("#"):
            return s.lstrip("#").strip()
    return None


def load_json(path):
    if not os.path.isfile(path):
        return None
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        print("  warning: bad JSON in %s (%s)" % (path, e))
        return None


def find_entry(root):
    """Format v2: the ENTRY FOLDER — the project-root child folder
    that contains a `ROOT.md` file. The entry folder is the graph's
    root node; its `ROOT.md` file says what the root node says (a
    broad question, a research goal). Everything next to it
    (GOAL.md, git, meta) is project-level context, not the graph.
    Returns the folder name, or None for v1 mode (the project root
    itself is the graph; GOAL.md is the root's content)."""
    try:
        entries = sorted(os.listdir(root))
    except OSError:
        return None
    found = [e for e in entries
             if e not in DEFAULT_IGNORE
             and os.path.isdir(os.path.join(root, e))
             and os.path.isfile(os.path.join(root, e, "ROOT.md"))]
    if len(found) > 1:
        print("  warning: multiple ROOT.md entry folders (%s) — using %s"
              % (", ".join(found), found[0]))
    return found[0] if found else None


class Graph:
    def __init__(self, root):
        self.root = os.path.abspath(root)
        self.meta = {}
        self.ignore = set(DEFAULT_IGNORE)
        self.nodes = {}          # id -> node dict
        self.edges = []           # edge dicts
        self.declared_files = {}  # file-node ids
        self.dangling = []

    # -- metadata merge (convention < node.json < GRAPH.json) -------
    def meta_for(self, rel, folder, files):
        m = {"type": None, "title": None, "status": None,
             "summary": None, "doc": None, "hide": False}
        nj = load_json(os.path.join(folder, "node.json")) if \
            os.path.isdir(folder) else None
        if isinstance(nj, dict):
            m.update({k: nj[k] for k in m if k in nj})
        gm = self.meta.get("nodes", {}).get(rel)
        if isinstance(gm, dict):
            m.update({k: gm[k] for k in m if k in gm})
        # conventions
        if not m["title"]:
            readme = read_text(os.path.join(folder, "README.md"), 4000) \
                if os.path.isdir(folder) else ""
            h = first_heading(readme)
            m["title"] = h or os.path.basename(rel) or "root"
        if not m["doc"]:
            names = sorted(files)
            if "README.md" in files:
                m["doc"] = "README.md"
            elif names:
                m["doc"] = next((n for n in names if n.endswith(".md")),
                                None)
        return m

    def crawl(self):
        g = load_json(os.path.join(self.root, "GRAPH.json")) or {}
        self.meta = g if isinstance(g, dict) else {}
        mi = self.meta.get("meta", {})
        if isinstance(mi, dict):
            self.ignore |= set(mi.get("ignore", []))

        # v2: entry folder (contains ROOT.md) is the graph's root;
        # v1 (no ROOT.md anywhere): the project root itself is.
        self.entry = find_entry(self.root)
        if self.entry:
            base = os.path.join(self.root, self.entry)
            goal = read_text(os.path.join(self.root, "GOAL.md"))
            root_text = read_text(os.path.join(base, "ROOT.md"))
            root_files = [f for f in sorted(os.listdir(base))
                          if f != "ROOT.md"
                          and os.path.isfile(os.path.join(base, f))]
        else:
            base = self.root
            goal = read_text(os.path.join(self.root, "GOAL.md"))
            root_text = goal
            root_files = []
        self.base = base  # crawl base: node paths are base-relative
        self.goal_text = goal

        # declared file-nodes (GRAPH.json nodes keyed by a file path
        # inside the crawl base)
        for rel, m in self.meta.get("nodes", {}).items():
            if os.path.isfile(os.path.join(base, rel)):
                self.declared_files[rel] = m if isinstance(m, dict) else {}

        # root node
        rmeta = self.meta.get("nodes", {}).get(".", {}) or {}
        self.nodes["."] = {
            "id": ".", "parent": None, "depth": 0, "path": ".",
            "type": rmeta.get("type", "goal"),
            "title": rmeta.get("title") or first_heading(root_text)
            or mi.get("title") or os.path.basename(self.root),
            "status": rmeta.get("status"), "summary": rmeta.get("summary"),
            "doc": "ROOT.md" if self.entry else "GOAL.md",
            "docText": root_text, "files": root_files, "isFile": False,
        }
        self._walk(base, ".", 1)

        # GRAPH.json edges
        for e in self.meta.get("edges", []):
            if not isinstance(e, dict) or "from" not in e:
                continue
            self._add_edge(e["from"], e.get("to"), e.get("type", "link"),
                            e.get("note", ""), "index")
        self._report()
        return self

    def _walk(self, folder, rel, depth):
        try:
            entries = sorted(os.listdir(folder))
        except OSError:
            return
        dirs = [e for e in entries if os.path.isdir(
            os.path.join(folder, e)) and e not in self.ignore]
        files = [e for e in entries if os.path.isfile(
            os.path.join(folder, e))]
        for name in dirs:
            crel = "%s/%s" % (rel, name) if rel != "." else name
            cpath = os.path.join(folder, name)
            cfiles = sorted(os.listdir(cpath))
            m = self.meta_for(crel, cpath, cfiles)
            doc_text = read_text(os.path.join(cpath, m["doc"])) if m["doc"] \
                else ""
            self.nodes[crel] = {
                "id": crel, "parent": rel, "depth": depth,
                "path": crel, "type": m["type"], "title": m["title"],
                "status": m["status"], "summary": m["summary"],
                "doc": m["doc"], "docText": doc_text,
                "files": cfiles, "isFile": False,
            }
            if not m["hide"]:
                self.edges.append({"from": rel, "to": crel,
                                   "type": "contains", "note": "",
                                   "origin": "tree"})
            self._walk(cpath, crel, depth + 1)
        # per-folder edges.json
        ej = load_json(os.path.join(folder, "edges.json"))
        if isinstance(ej, list):
            for e in ej:
                if isinstance(e, dict) and "to" in e:
                    self._add_edge(rel, e["to"], e.get("type", "link"),
                                   e.get("note", ""), "index")
        # file-nodes physically inside this folder
        for relf, fm in self.declared_files.items():
            d = os.path.dirname(relf)
            in_here = d == rel or (rel == "." and d == "")
            if in_here:
                path = os.path.join(self.base, relf)
                text = read_text(path)
                fm = fm if isinstance(fm, dict) else {}
                title = fm.get("title") or first_heading(text) \
                    or os.path.basename(relf)
                self.nodes[relf] = {
                    "id": relf, "parent": rel, "depth": depth,
                    "path": relf, "type": fm.get("type"),
                    "title": title, "status": fm.get("status"),
                    "summary": fm.get("summary"), "doc": None,
                    "docText": text, "files": [], "isFile": True,
                }
                if not fm.get("hide"):
                    self.edges.append({"from": rel, "to": relf,
                                       "type": "contains", "note": "",
                                       "origin": "tree"})

    def _add_edge(self, f, t, typ, note, origin):
        if t is None:
            return
        f = f if f != "." else "."
        for end in (f, t):
            if end not in self.nodes and end not in self.declared_files \
                    and end != ".":
                self.dangling.append((end, f))
        self.edges.append({"from": f, "to": t, "type": typ,
                           "note": note or "", "origin": origin})

    def _report(self):
        keep = []
        for e in self.edges:
            if e["from"] in self.nodes and e["to"] in self.nodes:
                keep.append(e)
            elif e["origin"] == "index":
                self.dangling.append((e["to"], e["from"]))
        self.edges = keep
        if self.dangling:
            print("  warning: %d dangling edge endpoints:"
                  % len(self.dangling))
            for end, src in self.dangling[:10]:
                print("    %s (from %s)" % (end, src))

    # -- output -----------------------------------------------------
    def data(self):
        mi = self.meta.get("meta", {})
        mi = mi if isinstance(mi, dict) else {}
        return {
            "meta": {
                "title": mi.get("title")
                    or self.nodes["."]["title"],
                "subtitle": mi.get("subtitle", ""),
                "goal": self.goal_text or self.nodes["."]["docText"],
                "root": ".",
                "entryFolder": self.entry,
                "startCollapsed": [
                    p for p in mi.get("startCollapsed", [])
                    if p in self.nodes
                ],
            },
            "nodes": list(self.nodes.values()),
            "edges": self.edges,
        }

    def write(self, outdir):
        os.makedirs(os.path.join(outdir, "data"), exist_ok=True)
        data = self.data()
        jpath = os.path.join(outdir, "data", "graph.json")
        with open(jpath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False)
        jspath = os.path.join(outdir, "data", "graph-data.js")
        with open(jspath, "w", encoding="utf-8") as f:
            f.write("// generated by crawler.py — do not edit\n")
            f.write("window.GRAPH_DATA = ")
            json.dump(data, f, ensure_ascii=False)
            f.write(";\n")
        print("nodes: %d  edges: %d" % (len(data["nodes"]),
                                        len(data["edges"])))
        print("wrote %s" % jpath)
        print("wrote %s" % jspath)
        return jpath


def serve(webdir, port):
    os.chdir(webdir)
    httpd = HTTPServer(("127.0.0.1", port), SimpleHTTPRequestHandler)
    url = "http://127.0.0.1:%d/index.html" % port
    print("serving %s at %s (Ctrl+C to stop)" % (webdir, url))
    threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nstopped")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project_root")
    ap.add_argument("-o", "--out", default=os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "webapp"))
    ap.add_argument("--serve", nargs="?", const=8734, type=int,
                    help="serve the webapp after writing (optionally a "
                         "port number)")
    a = ap.parse_args()
    root = os.path.abspath(a.project_root)
    entry = find_entry(root)
    if not os.path.isfile(os.path.join(root, "GOAL.md")):
        print("warning: no GOAL.md in project root (%s) — the project "
              "charter (★ in the webapp) will be empty" % root,
              file=sys.stderr)
    print("crawling %s%s" % (root,
          " (entry folder: %s)" % entry if entry else " [v1: project "
          "root is the graph]"))
    g = Graph(root).crawl()
    g.write(a.out)
    if a.serve:
        serve(a.out, a.serve)


if __name__ == "__main__":
    main()
