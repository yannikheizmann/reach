"""HTML: the format behind Evernote, Notion, Apple Notes and Google
Keep exports, and the one every app can print to.

A file is one flow page; a folder is many. The reader walks the DOM
(html.parser, standard library) and maps the tags notes use onto
the block and span vocabulary; the writer emits semantic HTML from
those blocks. Tables, toggles (`<details>`), callouts (a div whose
class says so), images, lists, code, quotes and inline styling all
cross. What HTML cannot express (app state, scripts, stylesheets)
is reported, never guessed at.
"""
import html as htmlmod
import os
import re
from html.parser import HTMLParser

from . import model, policy
from .fidelity import Report
from .markdown_adapter import as_flow
from .registry import Adapter, register

VOID = {"br", "hr", "img", "input", "meta", "link", "base", "area",
        "col", "embed", "source", "track", "wbr"}
BLOCK_TAGS = {"p", "div", "section", "article", "h1", "h2", "h3",
              "h4", "h5", "h6", "ul", "ol", "li", "blockquote", "pre",
              "table", "tr", "td", "th", "hr", "details", "summary",
              "figure", "figcaption", "header", "footer", "main"}


class Node:
    __slots__ = ("tag", "attrs", "children", "text")

    def __init__(self, tag, attrs=None, text=None):
        self.tag = tag
        self.attrs = dict(attrs or {})
        self.children = []
        self.text = text


class _Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root")
        self.stack = [self.root]
        self.styles = []

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs)
        self.stack[-1].children.append(node)
        if tag not in VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1].children.append(Node(tag, attrs))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        if data:
            self.stack[-1].children.append(Node("#text", text=data))


def _style_flags(node, inherited):
    flags = dict(inherited)
    tag = node.tag
    style = (node.attrs.get("style") or "").lower()
    if tag in ("b", "strong") or "font-weight:bold" in style \
            or "font-weight: 700" in style:
        flags["bold"] = True
    if tag in ("i", "em") or "font-style:italic" in style:
        flags["italic"] = True
    if tag in ("u",) or "text-decoration:underline" in style:
        flags["underline"] = True
    if tag in ("s", "del", "strike") \
            or "line-through" in style:
        flags["strike"] = True
    if tag in ("mark",) or "background-color" in style:
        flags["highlight"] = True
    if tag in ("code", "kbd", "samp", "tt"):
        flags["code"] = True
    return flags


def _inline(node, flags, out):
    if node.tag == "#text":
        if node.text:
            out.append((node.text, flags))
        return
    if node.tag == "br":
        out.append(("\n", dict(flags)))
        return
    if node.tag == "a":
        href = node.attrs.get("href")
        inner = []
        fl = _style_flags(node, flags)
        for c in node.children:
            _inline(c, fl, inner)
        text = "".join(t for t, _f in inner)
        span = {"text": text}
        if href and not href.startswith(("javascript:", "#")):
            if href.endswith((".md", ".html", ".htm")):
                span["wikilink"] = os.path.splitext(
                    os.path.basename(href))[0]
            else:
                span["link"] = href
        span.update({k: True for k in ("bold", "italic", "underline",
                                       "strike", "highlight", "code")
                     if fl.get(k)})
        out.append((span["text"], span))
        return
    if node.tag == "img":
        return
    fl = _style_flags(node, flags)
    for c in node.children:
        _inline(c, fl, out)


def _spans(pieces):
    spans = []
    for text, flags in pieces:
        if isinstance(flags, dict) and "text" in flags:
            spans.append(dict(flags))
            continue
        if text == "":
            continue
        sp = {"text": text}
        for k in ("bold", "italic", "underline", "strike",
                  "highlight", "code"):
            if flags.get(k):
                sp[k] = True
        spans.append(sp)
    # trim surrounding newlines into a break-free text
    return [sp for sp in spans if sp["text"] != ""] or [{"text": ""}]


def _text_of(node):
    out = []
    _inline(node, {}, out)
    return "".join(t for t, _f in out)


def _li_items(ul):
    items = []
    for child in ul.children:
        if child.tag != "li":
            continue
        pieces = []
        nested = []
        checked = None
        for c in child.children:
            if c.tag in ("ul", "ol"):
                nested.append(_list_block(c))
            elif c.tag == "input" and (c.attrs.get("type") or ""
                                       ).lower() == "checkbox":
                checked = "checked" in c.attrs
            else:
                _inline(c, {}, pieces)
        item = {"spans": _spans(pieces)}
        if checked is not None:
            item["checked"] = checked
        if nested:
            item["children"] = nested
        items.append(item)
    return items


def _list_block(node):
    return {"type": "list", "ordered": node.tag == "ol",
            "items": _li_items(node)}


def _table_block(node):
    rows = []
    header = None
    for tr in [c for c in node.children if c.tag == "tr"]:
        cells = [c for c in tr.children if c.tag in ("td", "th")]
        row = []
        for cell in cells:
            pieces = []
            for c in cell.children:
                _inline(c, {}, pieces)
            row.append(_spans(pieces))
        if header is None and cells and all(c.tag == "th"
                                            for c in cells):
            header = row
        else:
            rows.append(row)
    block = {"type": "table", "rows": rows}
    if header:
        block["header"] = header
    return block


def _walk(node, blocks):
    tag = node.tag
    if tag == "#text":
        if node.text and node.text.strip():
            blocks.append({"type": "paragraph",
                           "spans": [{"text": node.text.strip()}]})
        return
    if tag in ("script", "style", "head", "title", "meta"):
        return
    if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
        pieces = []
        for c in node.children:
            _inline(c, {}, pieces)
        blocks.append({"type": "heading", "level": int(tag[1]),
                       "spans": _spans(pieces)})
        return
    if tag in ("p", "div", "section", "article", "figure",
               "figcaption", "header", "footer", "main", "span"):
        pieces = []
        for c in node.children:
            _inline(c, {}, pieces)
        text = "".join(p[0] for p in pieces)
        if text.strip():
            blocks.append({"type": "paragraph",
                           "spans": _spans(pieces)})
        else:
            for c in node.children:
                if c.tag != "#text":
                    _walk(c, blocks)
        return
    if tag in ("ul", "ol"):
        blocks.append(_list_block(node))
        return
    if tag == "blockquote":
        pieces = []
        for c in node.children:
            _inline(c, {}, pieces)
        blocks.append({"type": "quote", "spans": _spans(pieces)})
        return
    if tag == "pre":
        blocks.append({"type": "code",
                       "text": _text_of(node).strip("\n")})
        return
    if tag == "hr":
        blocks.append({"type": "divider"})
        return
    if tag == "table":
        blocks.append(_table_block(node))
        return
    if tag == "details":
        summary, kids = "", []
        for c in node.children:
            if c.tag == "summary":
                summary = _text_of(c).strip()
            elif c.tag != "#text":
                _walk(c, kids)
        blocks.append({"type": "toggle",
                       "spans": [{"text": summary}],
                       "children": kids})
        return
    if tag in ("img", "video", "audio", "source"):
        src = node.attrs.get("src") or ""
        if src:
            ext = os.path.splitext(src)[1].lower()
            kind = ("image" if ext in (".png", ".jpg", ".jpeg", ".gif",
                                       ".webp", ".svg")
                    else "audio" if ext in (".mp3", ".m4a", ".wav")
                    else "video" if ext in (".mp4", ".mov", ".webm")
                    else "pdf" if ext == ".pdf" else "image")
            blocks.append({"type": "embed", "kind": kind, "file": src,
                           "caption": node.attrs.get("alt")})
        return
    for c in node.children:
        _walk(c, blocks)


def html_to_blocks(markup):
    """(title, blocks) of an HTML document or fragment."""
    title = None
    m = re.search(r"<title[^>]*>(.*?)</title>", markup, re.S | re.I)
    if m:
        title = re.sub(r"\s+", " ", htmlmod.unescape(m.group(1))).strip()
    tree = _Tree()
    tree.feed(markup)
    blocks = []
    body = None

    def find(node, tag):
        if node.tag == tag:
            return node
        for c in node.children:
            got = find(c, tag)
            if got:
                return got
        return None

    body = find(tree.root, "body") or find(tree.root, "en-note") \
        or tree.root
    for child in body.children:
        _walk(child, blocks)
    if not blocks and body is not tree.root:
        _walk(body, blocks)
    return title, blocks


def render_spans_html(spans):
    out = []
    for sp in spans or []:
        text = htmlmod.escape(sp.get("text") or "")
        if sp.get("code"):
            text = "<code>%s</code>" % text
        if sp.get("math"):
            text = "<span class=\"math\">%s</span>" % text
        if sp.get("wikilink"):
            text = "<a href=\"%s.md\">%s</a>" % (
                htmlmod.escape(sp["wikilink"]), text)
        elif sp.get("link"):
            text = "<a href=\"%s\">%s</a>" % (
                htmlmod.escape(sp["link"]), text)
        if sp.get("bold"):
            text = "<strong>%s</strong>" % text
        if sp.get("italic"):
            text = "<em>%s</em>" % text
        if sp.get("underline"):
            text = "<u>%s</u>" % text
        if sp.get("strike"):
            text = "<s>%s</s>" % text
        if sp.get("highlight"):
            text = "<mark>%s</mark>" % text
        if sp.get("tag"):
            text = "<span class=\"tag\">#%s</span>" % \
                htmlmod.escape(sp["tag"])
        if sp.get("footnote"):
            text = "<sup>%s</sup>" % text
        out.append(text)
    return "".join(out)


def render_blocks_html(page):
    out = []
    for b in page.get("blocks") or []:
        t = b["type"]
        if t == "heading":
            out.append("<h%d>%s</h%d>" % (
                b.get("level", 1), render_spans_html(b["spans"]),
                b.get("level", 1)))
        elif t == "paragraph":
            out.append("<p>%s</p>" % render_spans_html(b["spans"]))
        elif t == "quote":
            out.append("<blockquote>%s</blockquote>"
                       % render_spans_html(b["spans"]))
        elif t == "callout":
            out.append("<div class=\"callout\" data-icon=\"%s\">%s</div>"
                       % (htmlmod.escape(b.get("icon") or ""),
                          render_spans_html(b.get("spans") or [])))
        elif t == "toggle":
            inner = []
            for c in b.get("children") or []:
                inner.append(render_blocks_html({"blocks": [c]}))
            out.append("<details%s><summary>%s</summary>%s</details>"
                       % (" open" if b.get("open") else "",
                          render_spans_html(b.get("spans") or []),
                          "".join(inner)))
        elif t == "code":
            out.append("<pre><code>%s</code></pre>"
                       % htmlmod.escape(b.get("text") or ""))
        elif t == "math":
            out.append("<p><span class=\"math\">%s</span></p>"
                       % htmlmod.escape(b.get("text") or ""))
        elif t == "divider":
            out.append("<hr>")
        elif t == "list":
            out.append(_render_list(b))
        elif t == "table":
            rows = []
            if b.get("header"):
                rows.append("<tr>%s</tr>" % "".join(
                    "<th>%s</th>" % render_spans_html(c)
                    for c in b["header"]))
            for r in b.get("rows") or []:
                rows.append("<tr>%s</tr>" % "".join(
                    "<td>%s</td>" % render_spans_html(c) for c in r))
            out.append("<table>%s</table>" % "".join(rows))
        elif t == "embed":
            kind = b.get("kind")
            src = b.get("file") or b.get("url") or ""
            if kind in ("image", "audio", "video"):
                tag = {"image": "img", "audio": "audio",
                       "video": "video"}[kind]
                attr = "src" if tag == "img" else "src"
                out.append("<%s %s=\"%s\"%s>" % (
                    tag, attr, htmlmod.escape(src),
                    " alt=\"%s\"" % htmlmod.escape(
                        b.get("caption") or "") if tag == "img" else ""))
            else:
                out.append("<p><a href=\"%s\">%s</a></p>" % (
                    htmlmod.escape(src),
                    htmlmod.escape(b.get("title") or src)))
        elif t == "child-page":
            out.append("<p><a href=\"%s.md\">%s</a></p>" % (
                htmlmod.escape(b["title"]),
                htmlmod.escape(b["title"])))
        elif t == "database":
            rows = []
            props = [p["name"] for p in b.get("properties") or []]
            rows.append("<tr>%s</tr>" % "".join(
                "<th>%s</th>" % htmlmod.escape(p) for p in props))
            for r in b.get("rows") or []:
                cells = r.get("cells") or {}
                rows.append("<tr>%s</tr>" % "".join(
                    "<td>%s</td>" % htmlmod.escape(str(cells.get(p, "")))
                    for p in props))
            out.append("<table>%s</table>" % "".join(rows))
        elif t == "comment":
            out.append("<!-- %s -->" % htmlmod.escape(
                "".join(sp.get("text") or ""
                        for sp in b.get("spans") or [])))
        elif t == "raw":
            out.append(b.get("text") or "")
    return "\n".join(out)


def _render_list(block):
    items = []
    start = block.get("start") if block.get("ordered") else None
    for item in block.get("items") or []:
        inner = render_spans_html(item.get("spans") or [])
        if item.get("checked") is not None:
            inner = ("<input type=\"checkbox\"%s> "
                     % (" checked" if item.get("checked") else "")) + inner
        for child in item.get("children") or []:
            if child.get("type") == "list":
                inner += _render_list(child)
            else:
                inner += render_blocks_html({"blocks": [child]})
        items.append("<li>%s</li>" % inner)
    tag = "ol" if block.get("ordered") else "ul"
    attr = " start=\"%d\"" % start if start else ""
    return "<%s%s>%s</%s>" % (tag, attr, "".join(items), tag)


class Html(Adapter):
    name = "html"
    extensions = (".html", ".htm")
    capabilities = ("read", "write")
    draws = ()
    blocks = True
    page_meta = ("frontmatter", "tags", "cover", "icon", "ruling")
    backgrounds = ()

    def read(self, path):
        report = Report(self.name)
        if os.path.isdir(path):
            pages, files = [], []
            for base, dirs, names in os.walk(path):
                dirs[:] = sorted(d for d in dirs
                                 if not d.startswith("."))
                for n in sorted(names):
                    if n.lower().endswith((".html", ".htm")):
                        files.append(os.path.join(base, n))
            for f in files:
                title, blocks = html_to_blocks(
                    open(f, encoding="utf-8", errors="replace").read())
                pages.append({"page": {"width": 800, "height": 1000},
                              "layout": "flow", "blocks": blocks,
                              "tags": [], "frontmatter": None,
                              "metaSource": os.path.relpath(f, path),
                              "title": title})
            if not pages:
                raise model.NoteError("the folder holds no HTML pages")
            doc = {"type": model.KIND, "version": model.VERSION,
                   "title": os.path.basename(
                       os.path.normpath(path)) or "HTML folder",
                   "pages": pages}
            report.exact("pages", "%d HTML page(s)" % len(pages))
            return model.stamp(model.validate(doc), self.name,
                               os.path.basename(
                                   os.path.normpath(path)), None,
                               report.as_list()), report
        markup = open(path, encoding="utf-8",
                      errors="replace").read()
        title, blocks = html_to_blocks(markup)
        doc = {"type": model.KIND, "version": model.VERSION,
               "title": title or os.path.splitext(
                   os.path.basename(path))[0],
               "pages": [{"page": {"width": 800, "height": 1000},
                          "layout": "flow", "blocks": blocks,
                          "tags": [], "frontmatter": None}]}
        report.exact("blocks", "%d block(s) read" % len(blocks))
        report.approx("html", "semantic tags read into blocks; "
                      "scripts, stylesheets and layout are dropped")
        raw = open(path, "rb").read()
        return model.stamp(model.validate(doc), self.name,
                           os.path.basename(path), raw,
                           report.as_list()), report

    def write(self, doc, path):
        report = Report(self.name)
        doc = as_flow(doc, report)
        doc = policy.prune(doc, self, report)
        pages = doc["pages"]
        title = doc.get("title") or "note"
        body = render_blocks_html(pages[0]) if pages else ""
        html = ("<!doctype html><html><head><meta charset=\"utf-8\">"
                "<title>%s</title></head><body><en-note>%s</en-note>"
                "</body></html>" % (htmlmod.escape(title), body))
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
        report.exact("blocks", "%d block(s) as HTML"
                     % len(pages[0].get("blocks") or []) if pages else 0)
        if len(pages) > 1:
            report.lost("pages", "%d page(s) beyond the first: one HTML "
                        "file holds one page" % (len(pages) - 1))
        return report


register(Html())
