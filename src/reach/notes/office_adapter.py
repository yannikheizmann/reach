"""Office documents as notes: DOCX, ODT and RTF.

Word and LibreOffice documents are how a lot of people keep notes,
and every note app can print to them. reach reads the text layer:
headings from the style (Word's `Heading N`, ODT's outline level),
paragraphs with bold, italic, underline and strike runs, nested
lists, tables, images (extracted beside the document), links and
line breaks. Layout, columns, headers and footers, footnotes and
fields are declared as what the model has no place for. Writing
office documents is out of scope: the model's blocks are simpler
than a page layout, and a print target that loses the layout is not
honest to call a Word file.
"""
import os
import re
import xml.etree.ElementTree as ET
import zipfile

from . import model
from .fidelity import Report
from .registry import Adapter, register

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
T = "{urn:oasis:names:tc:opendocument:xmlns:text:1.0}"
S = "{urn:oasis:names:tc:opendocument:xmlns:style:1.0}"
DRAW = "{urn:oasis:names:tc:opendocument:xmlns:drawing:1.0}"
XL = "{http://www.w3.org/1999/xlink}"
OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
TABLE = "{urn:oasis:names:tc:opendocument:xmlns:table:1.0}"
FO = "{urn:oasis:names:tc:opendocument:xmlns:xsl-fo-compatible:1.0}"


def _spans(runs):
    out = []
    for text, flags in runs:
        if not text:
            continue
        sp = {"text": text}
        sp.update({k: True for k, v in flags.items() if v})
        out.append(sp)
    return out or [{"text": ""}]


def _docx(path, report):
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        if "word/document.xml" not in names:
            raise model.NoteError("the .docx holds no word/document.xml")
        root = ET.fromstring(z.read("word/document.xml"))
        rels = {}
        if "word/_rels/document.xml.rels" in names:
            for rel in ET.fromstring(
                    z.read("word/_rels/document.xml.rels")):
                rels[rel.get("Id")] = rel.get("Target")
        media = {}
        for n in names:
            if n.startswith("word/media/"):
                base = os.path.basename(n)
                with open(os.path.join(
                        os.path.dirname(os.path.abspath(path)), base),
                        "wb") as f:
                    f.write(z.read(n))
                media[n] = base
    blocks = []
    body = root.find(W + "body")
    if body is None:
        return blocks

    def run_flags(r):
        props = r.find(W + "rPr")
        flags = {}
        if props is not None:
            if props.find(W + "b") is not None:
                flags["bold"] = True
            if props.find(W + "i") is not None:
                flags["italic"] = True
            if props.find(W + "u") is not None:
                flags["underline"] = True
            if props.find(W + "strike") is not None:
                flags["strike"] = True
        return flags

    def para_runs(p):
        runs = []
        for child in p:
            if child.tag == W + "r":
                flags = run_flags(child)
                text = "".join(t.text or "" for t in child
                               if t.tag == W + "t")
                if child.find(W + "br") is not None:
                    text += "\n"
                runs.append((text, flags))
            elif child.tag == W + "hyperlink":
                for r in child:
                    if r.tag == W + "r":
                        target = rels.get(child.get(R + "id"))
                        text = "".join(t.text or "" for t in r
                                       if t.tag == W + "t")
                        flags = run_flags(r)
                        flags["link"] = target
                        runs.append((text, flags))
        return runs

    def walk(parent):
        for child in parent:
            if child.tag == W + "p":
                ppr = child.find(W + "pPr")
                style = ""
                numbered = False
                if ppr is not None:
                    st = ppr.find(W + "pStyle")
                    if st is not None:
                        style = st.get(W + "val") or ""
                    if ppr.find(W + "numPr") is not None:
                        numbered = True
                runs = para_runs(child)
                text = "".join(t for t, _f in runs)
                m = re.match(r"(?i)heading\s*(\d)", style)
                if m:
                    blocks.append({"type": "heading",
                                   "level": min(6, int(m.group(1))),
                                   "spans": _spans(runs)})
                elif numbered and text.strip():
                    item = {"spans": _spans(runs)}
                    last = blocks[-1] if blocks else None
                    if last and last.get("type") == "list" \
                            and not last.get("_closed"):
                        last["items"].append(item)
                    else:
                        blocks.append({"type": "list", "ordered": True,
                                       "items": [item]})
                elif text.strip():
                    blocks.append({"type": "paragraph",
                                   "spans": _spans(runs)})
                for rel in child.iter():
                    if rel.tag.endswith("}blip") or rel.tag.endswith(
                            "}imagedata"):
                        rid = rel.get(R + "embed") or rel.get(R + "id")
                        target = rels.get(rid) or ""
                        name = media.get("word/" + target) or \
                            os.path.basename(target)
                        if name:
                            blocks.append({"type": "embed",
                                           "kind": "image",
                                           "file": name})
            elif child.tag == W + "tbl":
                rows = []
                header = None
                for tr in child.findall(W + "tr"):
                    row = []
                    for tc in tr.findall(W + "tc"):
                        pieces = []
                        for p in tc.findall(W + "p"):
                            pieces.extend(para_runs(p))
                        row.append(_spans(pieces))
                    rows.append(row)
                block = {"type": "table", "rows": rows}
                if header:
                    block["header"] = header
                blocks.append(block)
            elif child.tag == W + "sdt":
                walk(child)

    walk(body)
    return blocks


def _odt(path, report):
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        if "content.xml" not in names:
            raise model.NoteError("the .odt holds no content.xml")
        content = ET.fromstring(z.read("content.xml"))
        styles = {}
        auto = None
        for child in content:
            if child.tag == OFFICE + "automatic-styles":
                auto = child
        if auto is not None:
            for st in auto:
                name = st.get(S + "name")
                props = st.find(S + "text-properties")
                flags = {}
                if props is not None:
                    if props.get(FO + "font-weight") in ("bold", "700",
                                                         "800", "900"):
                        flags["bold"] = True
                    if props.get(FO + "font-style") == "italic":
                        flags["italic"] = True
                    if props.get(S + "text-underline-style"):
                        flags["underline"] = True
                    if props.get(S + "text-line-through-style"):
                        flags["strike"] = True
                styles[name] = flags
        for n in names:
            if n.startswith("Pictures/"):
                with open(os.path.join(
                        os.path.dirname(os.path.abspath(path)),
                        os.path.basename(n)), "wb") as f:
                    f.write(z.read(n))
    blocks = []

    def inline(node, flags):
        out = []
        for child in node:
            tag = child.tag
            if tag == T + "span":
                fl = dict(flags)
                fl.update(styles.get(child.get(T + "style-name"), {}))
                if child.text:
                    out.append((child.text, fl))
                out.extend(inline(child, fl))
            elif tag == T + "s":
                out.append((" " * int(child.get(T + "c") or 1), flags))
            elif tag == T + "tab":
                out.append(("\t", flags))
            elif tag == T + "line-break":
                out.append(("\n", flags))
            elif tag == T + "a":
                text = "".join(t for t, _f in inline(child, flags))
                fl = dict(flags)
                fl["link"] = child.get(XL + "href")
                out.append((text, fl))
            elif tag == DRAW + "frame":
                img = child.find(DRAW + "image")
                if img is not None:
                    href = img.get(XL + "href") or ""
                    name = os.path.basename(href)
                    if name:
                        blocks.append({"type": "embed",
                                       "kind": "image", "file": name})
            else:
                if child.text:
                    out.append((child.text, flags))
                out.extend(inline(child, flags))
                if child.tail:
                    out.append((child.tail, flags))
        return out

    def walk(node, flags=None):
        flags = flags or {}
        for child in node:
            tag = child.tag
            if tag == T + "h":
                pieces = ([(child.text, flags)] if child.text else []) \
                    + inline(child, flags)
                level = int(child.get(T + "outline-level") or 1)
                blocks.append({"type": "heading",
                               "level": min(6, level),
                               "spans": _spans(pieces)})
            elif tag == T + "p":
                pieces = ([(child.text, flags)] if child.text else []) \
                    + inline(child, flags)
                if "".join(t for t, _f in pieces).strip():
                    blocks.append({"type": "paragraph",
                                   "spans": _spans(pieces)})
            elif tag == T + "list":
                items = []
                for li in child.findall(T + "list-item"):
                    pieces = []
                    nested = []
                    for p in li.findall(T + "p"):
                        pieces.extend(inline(p, flags))
                    for sub in li.findall(T + "list"):
                        nested.append(_odt_list(sub, inline, _spans))
                    item = {"spans": _spans(pieces)}
                    if nested:
                        item["children"] = nested
                    items.append(item)
                blocks.append({"type": "list",
                               "ordered": bool(child.get(T + "style-name")
                                               and "number" in (
                                                   child.get(
                                                       T + "style-name")
                                                   or "")),
                               "items": items})
            elif tag == TABLE + "table":
                rows = []
                for tr in child.findall(TABLE + "table-row"):
                    row = []
                    for tc in tr.findall(TABLE + "table-cell"):
                        pieces = []
                        for p in tc.findall(T + "p"):
                            pieces.extend(inline(p, flags))
                        row.append(_spans(pieces))
                    rows.append(row)
                blocks.append({"type": "table", "rows": rows})
            else:
                walk(child, flags)

    walk(content)
    return blocks


def _odt_list(node, inline, spans):
    items = []
    for li in node.findall(T + "list-item"):
        pieces = []
        for p in li.findall(T + "p"):
            pieces.extend(inline(p, {}))
        item = {"spans": spans(pieces)}
        nested = [ _odt_list(s, inline, spans)
                   for s in li.findall(T + "list")]
        if nested:
            item["children"] = nested
        items.append(item)
    return {"type": "list", "ordered": False, "items": items}


RTF_GROUP = re.compile(r"\{\\?(?:fonttbl|colortbl|stylesheet|info|"
                       r"pict|header|footer)[^{}]*(?:\{[^{}]*\}"
                       r"[^{}]*)*\}")


def _strip_groups(text):
    prev = None
    while prev != text:
        prev = text
        text = RTF_GROUP.sub("", text)
    return text


def _rtf(path, report):
    r"""A small RTF reader: groups that are definitions are dropped,
    escapes and \'hh bytes decoded, then the text is split on \par
    and styled by the control words in effect."""
    raw = open(path, "rb").read().decode("latin-1")
    text = _strip_groups(raw)
    # escapes first
    text = re.sub(r"\\'([0-9a-fA-F]{2})",
                  lambda m: bytes([int(m.group(1), 16)]).decode(
                      "latin-1"), text)
    text = re.sub(r"\\u(-?\d+)\??",
                  lambda m: chr(int(m.group(1)) % 65536), text)
    text = text.replace("\\{", "{").replace("\\}", "}")
    text = text.replace("\\~", "\u00a0").replace("\\_", "-")
    blocks = []
    paragraphs = re.split(r"\\par\b", text)
    for para in paragraphs:
        runs = []
        style = {"bold": False, "italic": False, "underline": False,
                 "strike": False}
        for m in re.finditer(
                r"\\([a-z]+)(-?\d+)? ?|\\\*|\\([{}])|([^\\{}]+)"
                r"|\\", para):
            if m.group(1):
                word, arg = m.group(1), m.group(2)
                on = arg not in ("0",)
                if word == "b":
                    style["bold"] = on
                elif word == "i":
                    style["italic"] = on
                elif word == "ul":
                    style["underline"] = on
                elif word == "strike":
                    style["strike"] = on
                elif word in ("tab",):
                    runs.append(("\t", dict(style)))
                continue
            if m.group(4):
                runs.append((m.group(4), dict(style)))
        body = "".join(t for t, _f in runs).strip()
        if not body:
            continue
        spans = []
        for t, f in runs:
            if not t:
                continue
            sp = {"text": t}
            sp.update({k: True for k, v in f.items() if v})
            spans.append(sp)
        blocks.append({"type": "paragraph", "spans": spans})
    return blocks


class _Office(Adapter):
    draws = ()
    blocks = True
    page_meta = ()
    backgrounds = ()

    def _read(self, path, parser, what):
        report = Report(self.name)
        blocks = parser(path, report)
        if not blocks:
            report.lost("text", "the document holds no readable text")
        doc = {"type": model.KIND, "version": model.VERSION,
               "title": os.path.splitext(
                   os.path.basename(path))[0],
               "pages": [{"page": {"width": 800, "height": 1000},
                          "layout": "flow", "blocks": blocks,
                          "tags": [], "frontmatter": None}]}
        report.approx("layout", "%s: headings, runs, lists, tables and "
                      "images read; page layout, columns, headers, "
                      "footnotes and fields are dropped" % what)
        raw = open(path, "rb").read()
        return model.stamp(model.validate(doc), self.name,
                           os.path.basename(path), raw,
                           report.as_list()), report


class Docx(_Office):
    name = "docx"
    extensions = (".docx",)
    capabilities = ("read",)

    @staticmethod
    def detect(head, path):
        return head.startswith(b"PK\x03\x04") and b"word/" in head

    def read(self, path):
        return self._read(path, _docx, "Word")


class Odt(_Office):
    name = "odt"
    extensions = (".odt",)
    capabilities = ("read",)

    @staticmethod
    def detect(head, path):
        return head.startswith(b"PK\x03\x04") and b"content.xml" in head

    def read(self, path):
        return self._read(path, _odt, "OpenDocument")


class Rtf(_Office):
    name = "rtf"
    extensions = (".rtf",)
    capabilities = ("read",)

    @staticmethod
    def detect(head, path):
        return head.lstrip().startswith(b"{\\rtf")

    def read(self, path):
        return self._read(path, _rtf, "RTF")


register(Docx())
register(Odt())
register(Rtf())
