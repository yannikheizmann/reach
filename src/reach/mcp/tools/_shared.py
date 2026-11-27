"""Shared plumbing for the reach MCP tools."""
import io
import os
from contextlib import redirect_stdout

from ... import crawler


def resolve(project):
    root = os.path.abspath(project)
    if not os.path.isdir(root):
        raise ValueError(
            "project root does not exist: %r" % project)
    return root


def crawl(root, fetch=False):
    """Crawl the project in-process — exactly what the compiler
    does, minus write(): no output files are touched. The
    crawler narrates its warnings on stdout, so they are
    captured here and returned as lines.

    fetch: also fetch missing public abstracts (the real
    compile behavior, network + cache); default OFF — a check
    must be fast and repeatable, and the cache keeps whatever
    the last real crawl fetched."""
    buf = io.StringIO()
    g = crawler.Graph(root, offline=not fetch)
    with redirect_stdout(buf):
        g.crawl()
    lines = [l.strip() for l in buf.getvalue().splitlines()]
    return g, [l for l in lines if l.strip()]
