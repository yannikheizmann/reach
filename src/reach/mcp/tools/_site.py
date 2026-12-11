"""Shared plumbing for the authoring and serve tools: the
per-project site directory, the webapp-asset sync, and the serve
state. None of this touches the compiler or the webapp; it is
infrastructure around them.

A project's compiled site lives in <project>/.reach/site —
beside the entry folder, so it is project context (like GOAL.md)
and invisible to the graph. The webapp's own code is synced in
from the reach install (the wheel ships it beside the crawler;
a dev checkout carries it at the repo root), so a compile needs
no clone and no network."""
import io
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import time
from contextlib import redirect_stdout

from ... import crawler
from . import _shared

#: the project-side build/state folder (a dot folder beside the
#: entry folder: project context, never a graph node)
SITE_DIR = ".reach"

#: what never rides from the app-assets source into a project
#: site: `data` is the project's own compiled output, `.cache`
#: holds fetched abstracts, `__meta__` is a build product
_SKIP = shutil.ignore_patterns("data", ".cache", "__meta__")

_SLUG = re.compile(r"[a-z0-9][a-z0-9-]{0,49}")


def root_of(project):
    """The absolute project root from a tool's `project`
    argument. A chat writes paths the way a person does, so a
    leading ~ means the home folder (a server launched by a
    desktop app has no shell to expand it)."""
    return os.path.abspath(os.path.expanduser(project))


def site_dir(root):
    """The compiled site directory of a project."""
    return os.path.join(root, SITE_DIR, "site")


def app_assets():
    """The webapp's own code (index.html, kernel/, vendor/), from
    the installed package first, a dev checkout second. None if
    this reach install carries no webapp."""
    here = os.path.dirname(crawler.__file__)
    pkg = os.path.join(here, "webapp")
    dev = os.path.abspath(os.path.join(here, "..", "..", "webapp"))
    for cand in (pkg, dev):
        if os.path.isfile(os.path.join(cand, "index.html")):
            return cand
    return None


def ensure_site(root):
    """(Re)sync the webapp's code into the project's site dir and
    return the site dir. Idempotent: unchanged files are
    re-copied (they are small), so a reach install's newer code
    always wins over a stale site."""
    src = app_assets()
    if not src:
        raise ValueError(
            "this reach install carries no webapp (no index.html "
            "beside the crawler and no webapp/ at the checkout "
            "root) — a project cannot be compiled or served "
            "here; install reach with its webapp assets")
    site = site_dir(root)
    os.makedirs(site, exist_ok=True)
    shutil.copytree(src, site, dirs_exist_ok=True, ignore=_SKIP)
    return site


def compile_into(root, fetch=False):
    """The real compile, in-process, into the project's site dir:
    asset sync, the crawl (warnings captured verbatim), write()
    and write_meta(). Returns (graph, narration lines, site dir).
    The compile narrates on stdout — here that stream is the MCP
    wire, so every write is captured, never leaked."""
    site = ensure_site(root)
    if not crawler.find_entry(root):
        raise ValueError(
            "no entry folder in %r — a project is a folder with "
            "_reach/ carrying a .meta (reach_project_new "
            "scaffolds one)" % root)
    g, lines = _shared.crawl(root, fetch=fetch)
    if "." not in g.nodes:
        raise ValueError(
            "the entry folder carries no readable root .meta — "
            "reach_project_new writes one")
    buf = io.StringIO()
    with redirect_stdout(buf):
        g.write(site)
        g.write_meta()
    lines += [l for l in
              (x.strip() for x in buf.getvalue().splitlines())
              if l]
    return g, lines, site


def slugify(text, what="id"):
    """A folder/handle slug from free text: lowercase, dashes,
    max 50 (the same hygiene reach_check asks for)."""
    s = re.sub(r"[^a-z0-9]+", "-", (text or "").lower()) \
        .strip("-")[:50].rstrip("-")
    if not _SLUG.fullmatch(s):
        raise ValueError(
            "cannot derive a slug %s from %r — give an explicit "
            "slug (lowercase letters, digits, dashes)" % (what, text))
    return s


def check_path(path):
    """Validate an entry-relative node path: slug segments joined
    by /, no reserved folders. Returns the segment list."""
    segs = [s for s in (path or "").split("/") if s]
    for s in segs:
        if s.startswith("_"):
            raise ValueError(
                "reserved folder %r is not a node (reserved "
                "folders are attributes of their parent, "
                "registered by convention, never by a .meta)" % s)
        if not _SLUG.fullmatch(s):
            raise ValueError(
                "folder names are slugs, not titles: %r is not "
                "one (lowercase letters, digits, dashes — the # "
                "line carries the display title)" % s)
    return segs


def free_port():
    """A free TCP port on 127.0.0.1 (bind 0, read, close)."""
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    return port


def port_alive(port):
    """Whether something is listening on 127.0.0.1:<port>."""
    s = socket.socket()
    s.settimeout(0.5)
    try:
        return s.connect_ex(("127.0.0.1", port)) == 0
    finally:
        s.close()


def state_path(root):
    return os.path.join(root, SITE_DIR, "serve.json")


def read_state(root):
    """The recorded serve state of a project, or None."""
    try:
        with open(state_path(root), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def write_state(root, state):
    os.makedirs(os.path.join(root, SITE_DIR), exist_ok=True)
    with open(state_path(root), "w", encoding="utf-8") as f:
        json.dump(state, f, indent=1)


def serving_url(root):
    """The project's live serve URL, or None if not serving (a
    recorded port nothing listens on is dead — serve it fresh)."""
    st = read_state(root)
    if st and port_alive(st["port"]):
        return st["url"]
    return None


def spawn_server(root, site, port, watch, host="127.0.0.1"):
    """Run the real CLI as a child process — the exact `reach
    <project> --serve` path, unchanged — and wait until the port
    answers. The child outlives this tool call; its output is
    discarded (the in-process compile already surfaced every
    warning that mattered)."""
    args = [sys.executable, "-m", "reach.cli", root,
            "-o", site, "--serve", str(port), "--host", host]
    if watch:
        args.append("--watch")
    child = subprocess.Popen(
        args, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        cwd=root, env=os.environ.copy())
    deadline = time.time() + 15
    while time.time() < deadline:
        if port_alive(port):
            return child.pid
        if child.poll() is not None:
            raise ValueError(
                "the serve exited immediately (exit %d) — try the "
                "CLI directly to see why: %s"
                % (child.returncode,
                   "uv run reach %r --serve" % root))
        time.sleep(0.1)
    raise ValueError("the serve did not come up within 15s — "
                     "try the CLI directly to see why")
