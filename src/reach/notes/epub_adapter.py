"""EPUB: a published book read as notes.

An EPUB is a zip: `META-INF/container.xml` names the OPF package,
the OPF lists the XHTML documents in spine order, and each document
is HTML the HTML reader already understands. reach reads one page
per spine document, in reading order, and extracts the images they
reference beside the document. The book's structure outside the
spine (navigation, cover, styling) is reported, not guessed at.
"""
import os
import posixpath
import xml.etree.ElementTree as ET
import zipfile

from . import model
from .fidelity import Report
from .html_adapter import html_to_blocks
from .registry import Adapter, register

CONTAINER = "{urn:oasis:names:tc:opendocument:xmlns:container}"
OPF = "{http://www.idpf.org/2007/opf}"


class Epub(Adapter):
    name = "epub"
    extensions = (".epub",)
    capabilities = ("read",)
    draws = ()
    blocks = True
    page_meta = ("frontmatter", "tags")
    backgrounds = ()

    @staticmethod
    def detect(head, path):
        return head.startswith(b"PK\x03\x04")

    def read(self, path):
        report = Report(self.name)
        base = os.path.dirname(os.path.abspath(path))
        try:
            z = zipfile.ZipFile(path)
        except zipfile.BadZipFile as e:
            raise model.NoteError("%s is not a zip: %s"
                                  % (os.path.basename(path), e))
        with z:
            names = set(z.namelist())
            opf = None
            if "META-INF/container.xml" in names:
                try:
                    root = ET.fromstring(z.read(
                        "META-INF/container.xml"))
                    for el in root.iter(CONTAINER + "rootfile"):
                        opf = el.get("full-path")
                        break
                except ET.ParseError:
                    opf = None
            if not opf:
                opf = next((n for n in sorted(names)
                            if n.lower().endswith(".opf")), None)
            if not opf:
                raise model.NoteError("the EPUB has no package document")
            pkg = ET.fromstring(z.read(opf))
            opf_dir = posixpath.dirname(opf)
            manifest = {}
            for item in pkg.iter(OPF + "item"):
                manifest[item.get("id")] = (
                    item.get("href") or "",
                    item.get("media-type") or "")
            spine = [ref.get("idref") for ref in pkg.iter(OPF + "spine")
                     for ref in ref if ref.get("idref")]
            if not spine:
                spine = [i for i, (h, m) in manifest.items()
                         if m in ("application/xhtml+xml", "text/html")]
            pages, written = [], 0
            for idref in spine:
                href, mime = manifest.get(idref, ("", ""))
                if not href:
                    continue
                full = posixpath.normpath(posixpath.join(opf_dir, href))
                if full not in names:
                    continue
                markup = z.read(full).decode("utf-8", "replace")
                title, blocks = html_to_blocks(markup)
                # images the chapter references are extracted beside
                for item_id, (src, mt) in manifest.items():
                    if not mt.startswith("image/"):
                        continue
                    src_full = posixpath.normpath(
                        posixpath.join(opf_dir, src))
                    if src_full not in names:
                        continue
                    name = posixpath.basename(src)
                    local = os.path.join(base, name)
                    if not os.path.exists(local):
                        with open(local, "wb") as f:
                            f.write(z.read(src_full))
                        written += 1
                    for b in blocks:
                        if b.get("type") == "embed" \
                                and b.get("file") == src:
                            b["file"] = name
                pages.append({"page": {"width": 800, "height": 1000},
                              "layout": "flow", "blocks": blocks,
                              "tags": [], "frontmatter": None,
                              "title": title})
            if not pages:
                raise model.NoteError("the EPUB's spine holds no "
                                      "documents")
            doc = {"type": model.KIND, "version": model.VERSION,
                   "title": os.path.splitext(
                       os.path.basename(path))[0], "pages": pages}
            report.exact("chapters", "%d document(s) in spine order, "
                         "%d image(s) beside the document"
                         % (len(pages), written))
            report.lost("book structure", "navigation, cover and the "
                        "book's styling are not note content")
            raw = open(path, "rb").read()
            return model.stamp(model.validate(doc), self.name,
                               os.path.basename(path), raw,
                               report.as_list()), report


register(Epub())
