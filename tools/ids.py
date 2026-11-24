#!/usr/bin/env python3
"""Node-id maintenance for research-visualization projects.

Research agents write the folder tree and declare stable ids in
`.meta` front matter; folder names and ids can drift apart over
time (renames, restructures). The drift is a useful signal — this
tool reports it and can heal it:

  check   report id drift, duplicate ids, dormant @id relations,
          and literature notes without a bib entry (default)
  fix     align ids to folder names: rewrite each drifted `id:` in
          .meta front matter and update every `@old-id` reference in
          .edges files accordingly

Usage:
  python3 tools/ids.py <project-root>          # check
  python3 tools/ids.py <project-root> fix      # heal drift

Zero third-party dependencies; reuses the crawler's parser.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(
    __file__))))
from crawler import Graph, parse_front_matter, read_text  # noqa: E402


def folder_ids(g):
    """entry-relative folder path -> declared uid (folders only)."""
    out = {}
    for n in g.nodes.values():
        if n["isFile"] or n["id"] == ".":
            continue
        if n.get("uid"):
            out[n["id"]] = n["uid"]
    return out


def iter_meta_files(base):
    for dirpath, dirnames, filenames in os.walk(base):
        dirnames[:] = [d for d in dirnames
                       if d not in (".git", "__pycache__", ".cache")]
        if ".meta" in filenames:
            yield os.path.join(dirpath, ".meta")


def iter_edges_files(base):
    for dirpath, dirnames, filenames in os.walk(base):
        dirnames[:] = [d for d in dirnames
                       if d not in (".git", "__pycache__", ".cache")]
        if ".edges" in filenames:
            yield os.path.join(dirpath, ".edges")


def rel_id(g, meta_path):
    """entry-relative folder path of a .meta file (or None: not a
    crawled folder, e.g. scaffold)."""
    folder = os.path.dirname(meta_path)
    rel = os.path.relpath(folder, g.base).replace(os.sep, "/")
    return "." if rel == "." else rel


def check(g):
    problems = 0
    ids = folder_ids(g)
    print("== id drift (folder name vs declared id) ==")
    for path, uid in sorted(ids.items()):
        base = path.rsplit("/", 1)[-1]
        if uid != base:
            print("  DRIFT  %s declares id %r" % (path, uid))
            problems += 1
    if not any(1 for p, u in ids.items()
               if u != p.rsplit("/", 1)[-1]):
        print("  none")

    print("== dormant @id relations (target id not declared) ==")
    declared = set(ids.values()) | {n.get("uid") for n in
                                    g.nodes.values() if n.get("uid")}
    dormant = 0
    for rel, e in g._pending_edges:
        to = e.get("to", "")
        if isinstance(to, str) and to.startswith("@") \
                and to[1:] not in declared:
            print("  DORMANT  %s -> %s" % (rel, to))
            dormant += 1
    if not dormant:
        print("  none")

    print("== literature notes without a bib entry ==")
    stray = 0
    for n in g.nodes.values():
        if n.get("kind") == "literature" and n["isFile"] \
                and n["id"].endswith(".md") and n["id"].find(
                    "_literature/") >= 0:
            print("  STRAY  %s" % n["id"])
            stray += 1
    if not stray:
        print("  none")
    print("problems: %d" % (problems + dormant + stray))
    return problems


def fix(g):
    ids = folder_ids(g)
    renames = {}
    for path, uid in sorted(ids.items()):
        base = path.rsplit("/", 1)[-1]
        if uid != base:
            renames[uid] = base
    if not renames:
        print("no id drift — nothing to fix")
        return
    for old, new in sorted(renames.items()):
        print("  id %r -> %r" % (old, new))

    # 1. rewrite the id: line in the drifted .meta front matter
    for meta_path in iter_meta_files(g.base):
        rel = rel_id(g, meta_path)
        uid = ids.get(rel)
        if not uid or uid not in renames:
            continue
        text = read_text(meta_path)
        m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
        if not m:
            continue
        block = re.sub(r"(?m)^id:.*$",
                       "id: %s" % renames[uid], m.group(1), count=1)
        text = text[:m.start(1)] + block + text[m.end(1):]
        with open(meta_path, "w", encoding="utf-8") as f:
            f.write(text)
        print("  wrote id: %s  (%s)" % (renames[uid], meta_path))

    # 2. update every @old-id reference in .edges files
    for edges_path in iter_edges_files(g.base):
        text = read_text(edges_path)
        new = text
        for old, newid in renames.items():
            new = re.sub("@" + re.escape(old) + r"(?![\w-])",
                         "@" + newid, new)
        if new != text:
            with open(edges_path, "w", encoding="utf-8") as f:
                f.write(new)
            print("  updated references  (%s)" % edges_path)
    print("done — re-run the crawler to verify")


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    root = os.path.abspath(sys.argv[1])
    mode = sys.argv[2] if len(sys.argv) > 2 else "check"
    g = Graph(root).crawl()
    if mode == "fix":
        fix(g)
    else:
        check(g)


if __name__ == "__main__":
    main()
