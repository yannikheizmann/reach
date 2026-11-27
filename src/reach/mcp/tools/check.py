"""reach_check — the conformance gate.

Runs the real compiler in-process (verbatim warnings) plus the
soft-rule lint: the conventions that are protocol policy but
that the crawler has no opinion on — display titles, node
abstracts, slug hygiene, front-matter discipline, prose
hygiene, and bib completeness. Together these are the
"suggested best way" an agent keeps itself honest against.
"""
import os
import re

from ... import crawler
from ..registry import register
from . import _shared

# what counts as structure-language in prose (D16): the names
# the convention already knows, so saying them is noise
_PROSE_STRUCT = re.compile(
    r"(_literature/|_experiments/|_claims/|\.summary|\.edges|"
    r"GOAL\.md|CONTEXT\.md|LOG\.md|OUTPUT\.md|_output/|_code/)")
_HEXISH = re.compile(r"^[0-9a-f]{6,}$")
# every node kind that is presented as a research topic (a
# titled box on the ring): the title and the abstract matter
_TOPIC_KINDS = {"root", "direction"}
_MAX_TITLE = 60
_MAX_SLUG = 50
_MIN_ABSTRACT = 80


def _meta_of(folder):
    """(front matter dict, display title, abstract body) from a
    node folder's .meta — the same split the crawler makes."""
    text = crawler.read_text(os.path.join(folder, ".meta")) or ""
    fm, rest = crawler.parse_front_matter(text)
    lines = rest.splitlines()
    title = None
    body_at = 0
    for i, l in enumerate(lines):
        if l.startswith("# "):
            title = l[2:].strip()
            body_at = i + 1
            break
    body = "\n".join(lines[body_at:]).strip()
    if not title:
        title = fm.get("title") or None
    return fm, title, body


def _lint(root, g, findings, research=False):
    if not g.base:
        return
    for dirpath, dirnames, filenames in os.walk(g.base):
        dirnames[:] = [d for d in dirnames
                       if d not in crawler.DEFAULT_IGNORE]
        if ".meta" not in filenames:
            continue
        rel = os.path.relpath(dirpath, g.base).replace(os.sep, "/")
        if rel == ".":
            rel_id = "."
        else:
            rel_id = rel
        nd = g.nodes.get(rel_id) or {}
        kind = nd.get("kind") or "direction"
        fm, title, body = _meta_of(dirpath)

        def say(level, msg):
            findings.append((level, rel_id, msg))

        # -- the display title: what the graph shows on the node
        if not title:
            if kind in _TOPIC_KINDS:
                say("warning", "no display title — the node shows a "
                    "slug on the ring (first `# heading` of .meta "
                    "is the title)")
        elif len(title) > _MAX_TITLE:
            say("suggestion", "title is %d chars — the node cuts it "
                "off; keep the ring title under ~%d and let prose "
                "carry the rest" % (len(title), _MAX_TITLE))

        # -- the abstract: what shows on hover / opens the detail
        if kind in _TOPIC_KINDS and len(body) < _MIN_ABSTRACT:
            say("warning", "the .meta body is the node's abstract "
                "(%d chars) — it is what shows on hover; write the "
                "few-sentence summary" % len(body))

        # -- slug hygiene: slugs are identities, make them
        #    human-meaningful
        slug = os.path.basename(dirpath)
        if kind not in ("root",):
            if len(slug) > _MAX_SLUG:
                say("suggestion", "folder slug %r is long — slugs "
                    "are identities; short and recognizable "
                    "beats exhaustive" % slug)
            if _HEXISH.match(slug) or slug.isdigit():
                say("suggestion", "cryptic slug %r — name folders "
                    "for what they investigate, not for counters"
                    % slug)

        # -- workflow discipline: only relevant when the project
        #    tracks ongoing RESEARCH (reach_check research=true);
        #    a pure field representation may omit status/origin
        if research and kind == "direction":
            if not fm.get("status"):
                say("suggestion", "no status — the live workflow "
                    "state makes the programme observable")
            if not fm.get("origin") and rel != ".":
                say("suggestion", "no origin — established "
                    "(pre-existing field) or novel (the agent's "
                    "own line)?")
        if kind == "direction" and fm.get("summary"):
                say("suggestion", "front-matter `summary` on a "
                    "research node — the summary is the text "
                    "underneath; the key is not read")
        if kind == "claim" and fm.get("type"):
            say("warning", "a claim carries no `type` — it is the "
                "wrap-up of a finished leaf")

        # -- prose hygiene (D16): structure carries process
        for doc_name, doc_text in (
                (".meta", body),
                (".summary", crawler.read_text(
                    os.path.join(dirpath, ".summary")) or "")):
            hit = _PROSE_STRUCT.search(doc_text or "")
            if hit:
                say("suggestion",
                    "prose in %s references structure (%r) — the "
                    "convention already knows; prose carries the "
                    "domain" % (doc_name, hit.group(0)))

        # -- bib completeness (BibTeX hygiene)
        bib_path = os.path.join(dirpath, "_literature",
                                "references.bib")
        if os.path.isfile(bib_path):
            for e in crawler.parse_bibtex(
                    crawler.read_text(bib_path) or ""):
                f = e["fields"]
                miss = [k for k in ("author", "title", "year")
                        if not crawler.clean_bibtex(f.get(k) or "")]
                if miss:
                    say("warning", "bib entry %s misses %s — take "
                        "entries from official sources and check "
                        "completeness"
                        % (e["key"], ", ".join(miss)))
                if not (f.get("url") or f.get("doi")):
                    say("suggestion", "bib entry %s has no url/doi "
                        "— the pdf cannot be fetched; drop "
                        "<key>.pdf manually or add the public "
                        "pointer" % e["key"])


@register(
    "reach_check",
    """Run the reach compiler on a project and audit protocol
    conformance: every crawler warning verbatim, plus the
    soft-rule lint — display titles (what the graph shows on the
    node), node abstracts (what shows on hover), slug hygiene,
    prose-vs-structure hygiene, and BibTeX completeness.
    Returns a verdict: clean, or a list of findings to fix. Run
    this after every structural change until it reports clean.
    status/origin discipline is audited only with research=true
    (a project presenting a complete field may omit them).""",
    [("project", "string", "path to the project root (the folder "
      "containing _reach/, GOAL.md)", True),
     ("fetch", "boolean", "also fetch missing public abstracts "
      "like the real compile does (network; default false — "
      "answer from the cache)", False),
     ("research", "boolean", "additionally audit status/origin "
      "discipline — only meaningful when the project tracks "
      "ongoing research (default false)", False)])
def reach_check(project, fetch=False, research=False):
    root = _shared.resolve(project)
    g, lines = _shared.crawl(root, fetch=bool(fetch))
    findings = []
    _lint(root, g, findings, research=bool(research))

    warn = [l for l in lines if l.startswith("warning")]
    out = ["# reach check — %s" % os.path.basename(root), ""]
    out.append("## compile (%d warning%s)"
               % (len(warn), "" if len(warn) == 1 else "s"))
    out += ["- " + l for l in warn] if warn else ["- clean"]
    out.append("")
    out.append("## lint (%d finding%s)"
               % (len(findings), "" if len(findings) == 1 else "s"))
    for level, where, msg in findings:
        mark = "warning" if level == "warning" else "suggestion"
        out.append("- [%s] %s — %s" % (mark, where, msg))
    if not findings:
        out.append("- clean")
    out.append("")
    n_warn = len(warn) + sum(1 for f in findings
                             if f[0] == "warning")
    n_sugg = len(findings) - sum(1 for f in findings
                                 if f[0] == "warning")
    verdict = ("CLEAN" if n_warn == 0 and n_sugg == 0
               else "ISSUES: %d warning%s, %d suggestion%s"
               % (n_warn, "" if n_warn == 1 else "s",
                  n_sugg, "" if n_sugg == 1 else "s"))
    out.append("## verdict\n%s" % verdict)
    out.append("(%d nodes, %d edges, %d literature entries)"
               % (len(g.nodes), len(g.edges), len(g._lit_index)))
    return "\n".join(out)
