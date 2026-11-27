"""reach_literature_pdfs — the literature retrieval audit.

For every _literature folder and every BibTeX entry: is the
PDF attached locally, fetchable from the entry itself (arXiv
derivation or url), or must it be dropped by hand? Also notes
which entries have abstracts cached and which carry agent
notes. This answers "could this paper be crawled from the bib
entry alone?" entry by entry.
"""
import os

from ... import crawler
from ..registry import register
from . import _shared


@register(
    "reach_literature_pdfs",
    """Audit PDF retrievability for the whole project's
    literature: walks every _literature/references.bib and
    reports, per entry, whether the PDF is attached locally
    (<key>.pdf), fetchable from the entry (arXiv url derived, or
    a public url), or needs a manual drop. Also reports which
    entries carry agent notes (<key>.md) and which have their
    abstract cached. Optional `node` filters to one research
    node's _literature (substring of its entry-relative id).""",
    [("project", "string", "path to the project root (the folder "
      "containing _reach/, GOAL.md)", True),
     ("node", "string", "only report the _literature folders of "
      "research nodes whose id contains this string", False)])
def reach_literature_pdfs(project, node=None):
    root = _shared.resolve(project)
    g, _ = _shared.crawl(root)
    if not g.base:
        raise SystemExit("error: no entry folder — does %r match "
                         "the reach format?" % root)
    node = (node or "").strip().strip("/")

    folders = []
    for dirpath, dirnames, filenames in os.walk(g.base):
        if "references.bib" in filenames:
            rel = os.path.relpath(dirpath, g.base).replace(os.sep, "/")
            if rel.endswith("/_literature"):
                rel = rel[: -len("/_literature")]
            elif rel == "_literature":
                rel = "."
            if node and node not in rel:
                continue
            folders.append((rel, dirpath, filenames))

    out = ["# literature pdfs — %s" % os.path.basename(root), ""]
    n_local = n_fetch = n_manual = n_notes = n_cache = n_tot = 0
    for rel, dirpath, _ in sorted(folders):
        bib = crawler.parse_bibtex(crawler.read_text(
            os.path.join(dirpath, "references.bib")) or "")
        if not bib:
            continue
        out.append("## %s (%d entries)" % (rel, len(bib)))
        for e in bib:
            n_tot += 1
            f = e["fields"]
            aid = crawler.arxiv_id_from(f.get("url") or "")
            local = os.path.isfile(
                os.path.join(dirpath, e["key"] + ".pdf"))
            note = os.path.isfile(
                os.path.join(dirpath, e["key"] + ".md"))
            cache = os.path.isfile(os.path.join(
                dirpath, ".cache", e["key"] + ".txt"))
            if local:
                verdict = "attached"
                n_local += 1
            elif aid or f.get("url"):
                verdict = ("fetchable — arXiv %s" % aid) if aid \
                    else "fetchable — url in entry"
                n_fetch += 1
            else:
                verdict = "MANUAL — no url/doi: drop <key>.pdf"
                n_manual += 1
            if note:
                n_notes += 1
            if cache:
                n_cache += 1
            tags = []
            if note:
                tags.append("note")
            if cache:
                tags.append("abstract cached")
            out.append("- %-32s %-14s %s"
                       % (e["key"], verdict,
                          (" · " + ", ".join(tags)) if tags else ""))
        out.append("")
    out.insert(1, "%d entries: %d attached, %d fetchable, "
                 "%d manual" % (n_tot, n_local, n_fetch, n_manual))
    out.append("notes: %d entries carry <key>.md; %d have the "
               "abstract cached (the rest crawl from arXiv on "
               "the next real compile)" % (n_notes, n_cache))
    return "\n".join(out)
