"""Evernote ENEX: the published export format (ENEX doctype 3/4).

One XML file holds many notes: a title, an ENML body (XHTML), tags,
timestamps, and resources (images, PDFs, any file) base64-embedded.
reach reads the notes into flow pages, extracts resources beside the
document and rewrites `en-media` references to the files, and writes
the export back: notes, tags, ENML and resources.
"""
import base64
import hashlib
import os
import re
import time
import xml.etree.ElementTree as ET

from . import model, policy
from .fidelity import Report
from .html_adapter import html_to_blocks, render_blocks_html
from .markdown_adapter import as_flow
from .registry import Adapter, register

MIME_EXT = {"image/png": ".png", "image/jpeg": ".jpg",
            "image/gif": ".gif", "image/webp": ".webp",
            "image/svg+xml": ".svg", "application/pdf": ".pdf",
            "audio/mpeg": ".mp3", "audio/mp4": ".m4a",
            "video/mp4": ".mp4", "text/plain": ".txt"}


def _local(tag):
    return tag.rsplit("}", 1)[-1]


def _child(node, name):
    for c in node:
        if _local(c.tag) == name:
            return c
    return None


def _text(node, name, default=None):
    c = _child(node, name)
    return (c.text or default) if c is not None else default


def _safe(name):
    name = re.sub(r"[^A-Za-z0-9._-]+", "-", name or "")
    return name.strip("-") or "resource"


class Enex(Adapter):
    name = "enex"
    extensions = (".enex",)
    capabilities = ("read", "write")
    draws = ()
    blocks = True
    page_meta = ("frontmatter", "tags", "cover", "icon", "ruling")
    backgrounds = ()

    def read(self, path):
        report = Report(self.name)
        try:
            tree = ET.parse(path).getroot()
        except ET.ParseError as e:
            raise model.NoteError("%s is not valid ENEX XML: %s"
                                  % (os.path.basename(path), e))
        base = os.path.dirname(os.path.abspath(path))
        pages = []
        notes = [n for n in tree.iter() if _local(n.tag) == "note"]
        resources = attrs = 0
        for i, note in enumerate(notes, 1):
            title = (_text(note, "title") or "note %d" % i).strip()
            content = _text(note, "content") or ""
            tags = [t.text.strip() for t in note
                    if _local(t.tag) == "tag" and t.text]
            created = (_text(note, "created") or "").strip()
            files = {}
            for res in [r for r in note
                        if _local(r.tag) == "resource"]:
                data_el = _child(res, "data")
                if data_el is None or not (data_el.text or "").strip():
                    continue
                raw = base64.b64decode(data_el.text.strip())
                mime = (_text(res, "mime") or "application/octet-stream")
                rattr = _child(res, "resource-attributes")
                name = (_text(rattr, "file-name") if rattr is not None
                        else None)
                name = _safe(name or hashlib.sha1(raw).hexdigest()[:12])
                if not os.path.splitext(name)[1]:
                    name += MIME_EXT.get(mime, ".bin")
                out = os.path.join(base, name)
                n = 1
                while os.path.exists(out) and \
                        open(out, "rb").read() != raw:
                    stem, ext = os.path.splitext(name)
                    out = os.path.join(base, "%s-%d%s" % (stem, n, ext))
                    n += 1
                if not os.path.exists(out):
                    with open(out, "wb") as f:
                        f.write(raw)
                files[hashlib.md5(raw).hexdigest()] = name
                resources += 1
            def media(m):
                h = m.group(1)
                name = files.get(h)
                if not name:
                    return m.group(0)
                return '<img src="%s">' % name
            content = re.sub(r'<en-media[^>]*hash="([0-9a-fA-F]+)"[^>]*/?>',
                             media, content)
            content = re.sub(r"&nbsp;", " ", content)
            _title, blocks = html_to_blocks(content)
            front = {}
            if created:
                front["created"] = created
            if tags:
                front["tags"] = tags
            page = {"page": {"width": 800, "height": 1000},
                    "layout": "flow", "blocks": blocks,
                    "tags": tags, "frontmatter": front or None,
                    "title": title}
            pages.append(page)
            na = _child(note, "note-attributes")
            if na is not None and len(na):
                attrs += 1
        if not pages:
            raise model.NoteError("the ENEX file holds no notes")
        report.exact("notes", "%d note(s) as flow pages, %d resource(s) "
                     "beside the document" % (len(pages), resources))
        if attrs:
            report.lost("note attributes", "%d note(s) carry attributes "
                        "(author, source URL, geo) with no model field"
                        % attrs)
        doc = {"type": model.KIND, "version": model.VERSION,
               "title": os.path.splitext(
                   os.path.basename(path))[0], "pages": pages}
        raw = open(path, "rb").read()
        return model.stamp(model.validate(doc), self.name,
                           os.path.basename(path), raw,
                           report.as_list()), report

    def write(self, doc, path):
        report = Report(self.name)
        base = os.path.dirname(os.path.abspath(path))
        doc = as_flow(doc, report, base)
        doc = policy.prune(doc, self, report)
        parts = ['<?xml version="1.0" encoding="UTF-8"?>',
                 '<!DOCTYPE en-export SYSTEM '
                 '"http://xml.evernote.com/pub/evernote-export3.dtd">',
                 '<en-export application="reach" version="10" '
                 'export-date="%s">'
                 % time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())]
        for page in doc["pages"]:
            enml = render_blocks_html(page)
            resources = []
            seen = set()
            for m in re.finditer(r'<img src="([^"]+)"', enml):
                name = m.group(1)
                if name in seen:
                    continue
                seen.add(name)
                src = os.path.join(base, name)
                if not os.path.isfile(src):
                    report.lost("images", "%s is referenced but not "
                                "beside the note" % name)
                    continue
                raw = open(src, "rb").read()
                digest = hashlib.md5(raw).hexdigest()
                mime = _mime(name)
                enml = re.sub(r'<img src="%s"[^>]*>' % re.escape(name),
                              '<en-media hash="%s" type="%s"/>'
                              % (digest, mime), enml)
                resources.append((name, mime, raw, digest))
            title = page.get("title") or _first_heading(page) or "note"
            parts.append("<note>")
            parts.append("<title>%s</title>" % _esc(title))
            cdata = enml.replace("]]>", "]]]]><![CDATA[>")
            parts.append("<content><![CDATA[<?xml version=\"1.0\" "
                         "encoding=\"UTF-8\"?>\n<!DOCTYPE en-note "
                         "SYSTEM \"http://xml.evernote.com/pub/enml2.dtd\">"
                         "<en-note>%s</en-note>]]></content>" % cdata)
            for tag in page.get("tags") or []:
                parts.append("<tag>%s</tag>" % _esc(str(tag)))
            created = (page.get("frontmatter") or {}).get("created")
            if created:
                parts.append("<created>%s</created>" % _esc(str(created)))
            for name, mime, raw, digest in resources:
                parts.append(
                    "<resource><data encoding=\"base64\">%s</data>"
                    "<mime>%s</mime><resource-attributes><file-name>%s"
                    "</file-name></resource-attributes></resource>"
                    % (base64.b64encode(raw).decode(), mime, _esc(name)))
            parts.append("</note>")
        parts.append("</en-export>")
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(parts) + "\n")
        report.exact("notes", "%d note(s) written" % len(doc["pages"]))
        return report


def _esc(text):
    return (str(text).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


def _first_heading(page):
    for b in page.get("blocks") or []:
        if b.get("type") == "heading":
            return "".join(sp.get("text") or ""
                           for sp in b.get("spans") or [])
    return None


def _mime(name):
    ext = os.path.splitext(name)[1].lower()
    for mime, e in MIME_EXT.items():
        if e == ext:
            return mime
    return "application/octet-stream"


register(Enex())
