"""Build the small foreign text sources the chain tests read.

Every file here is synthetic (written by this script, not by any
app): one HTML page, one EPUB, one JEX, one Notion export folder,
and one DOCX/ODT/RTF each. They share the word "Stability" so a
chain can look for it after every hop.

    python3 tests/fixtures/make_text_sources.py
"""
import io
import json
import os
import tarfile
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
WORD = "Stability"


def html():
    out = os.path.join(HERE, "html")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "note.html"), "w", encoding="utf-8") as f:
        f.write("<!doctype html><html><head><title>Lecture</title>"
                "</head><body><h1>%s</h1><p>A plan replans.</p>"
                "</body></html>" % WORD)


def epub():
    out = os.path.join(HERE, "epub")
    os.makedirs(out, exist_ok=True)
    with zipfile.ZipFile(os.path.join(out, "book.epub"), "w") as z:
        z.writestr("mimetype", "application/epub+zip")
        z.writestr("META-INF/container.xml",
                   '<?xml version="1.0"?><container version="1.0" '
                   'xmlns="urn:oasis:names:tc:opendocument:xmlns:'
                   'container"><rootfiles><rootfile '
                   'full-path="OEBPS/content.opf" media-type='
                   '"application/oebps-package+xml"/></rootfiles>'
                   '</container>')
        z.writestr("OEBPS/content.opf",
                   '<?xml version="1.0"?><package xmlns="http://www.'
                   'idpf.org/2007/opf" version="2.0"><manifest>'
                   '<item id="c1" href="ch1.xhtml" media-type='
                   '"application/xhtml+xml"/></manifest><spine>'
                   '<itemref idref="c1"/></spine></package>')
        z.writestr("OEBPS/ch1.xhtml",
                   "<html><head><title>%s</title></head><body><h1>%s"
                   "</h1><p>A plan replans.</p></body></html>"
                   % (WORD, WORD))


def jex():
    out = os.path.join(HERE, "jex")
    os.makedirs(out, exist_ok=True)
    body = ("%s\n%s\n\nid: abc\ncreated_time: 1700000000000\n\n"
            "# %s\n\nA plan replans.\n" % (WORD, "=" * len(WORD), WORD))
    data = body.encode()
    with tarfile.open(os.path.join(out, "export.jex"), "w") as t:
        info = tarfile.TarInfo("abc.md")
        info.size = len(data)
        t.addfile(info, io.BytesIO(data))


def notion():
    out = os.path.join(HERE, "notion", "Export")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "Reading notes.md"), "w",
              encoding="utf-8") as f:
        f.write("# %s\n\nA plan replans.\n\n- [x] read\n" % WORD)
    with open(os.path.join(out, "Papers.md"), "w",
              encoding="utf-8") as f:
        f.write("# Papers\n\nSee [[Reading notes]].\n")
    with open(os.path.join(out, "Papers.csv"), "w",
              encoding="utf-8") as f:
        f.write("Name,Year\nHewing 2020,2020\n")


def office():
    out = os.path.join(HERE, "office")
    os.makedirs(out, exist_ok=True)
    docx = ('<?xml version="1.0"?><w:document xmlns:w="http://schemas.'
            'openxmlformats.org/wordprocessingml/2006/main"><w:body>'
            '<w:p><w:pPr><w:pStyle w:val="Heading1"/></w:pPr><w:r>'
            '<w:t>%s</w:t></w:r></w:p><w:p><w:r><w:t>A plan replans.'
            '</w:t></w:r></w:p></w:body></w:document>' % WORD)
    with zipfile.ZipFile(os.path.join(out, "x.docx"), "w") as z:
        z.writestr("word/document.xml", docx)
    odt = ('<?xml version="1.0"?><office:document-content xmlns:office='
           '"urn:oasis:names:tc:opendocument:xmlns:office:1.0" '
           'xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0">'
           '<office:body><office:text><text:h text:outline-level="1">'
           '%s</text:h><text:p>A plan replans.</text:p></office:text>'
           '</office:body></office:document-content>' % WORD)
    with zipfile.ZipFile(os.path.join(out, "x.odt"), "w") as z:
        z.writestr("content.xml", odt)
    with open(os.path.join(out, "x.rtf"), "w", encoding="utf-8") as f:
        f.write(r"{\rtf1\ansi{\fonttbl\f0\fswiss Helvetica;}\f0\fs28 "
                + WORD + r"\par A plan replans.\par}")


def main():
    html()
    epub()
    jex()
    notion()
    office()
    print("wrote text sources under", HERE)


if __name__ == "__main__":
    main()
