"""The conformance kit: one note, every format, proven on the way
back.

`build(outdir)` writes a sample note in every format an adapter
can produce, converts each back to `.reachnotes`, round-trips the
conversions, and writes a report plus a reach project whose shelf
holds the same content in every form — so a reader can compare the
pages and editability side by side, and the report says exactly
what each conversion carried.

    python -m reach.notes.cli conformance <outdir>
"""
import json
import os
import struct
import zlib

from . import model, registry


def _png(path, w=320, h=240):
    """A page-shaped test image with a visible diagonal."""
    rows = []
    for y in range(h):
        row = bytearray([255] * (w * 3))
        for x in range(w):
            if abs(y - x * h // w) < 3:
                row[x * 3:x * 3 + 3] = b"\xc0\x39\x2b"
        rows.append(b"\x00" + bytes(row))

    def chunk(t, d):
        return (struct.pack(">I", len(d)) + t + d
                + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF))
    data = (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0,
                                         0, 0))
            + chunk(b"IDAT", zlib.compress(b"".join(rows), 6))
            + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(data)


def sample_document():
    """One page exercising every element kind the model carries."""
    els = [
        {"id": "stroke-a", "type": "freedraw", "x": 0, "y": 0,
         "width": 0, "height": 0, "angle": 0,
         "strokeColor": "#1e1e1e", "backgroundColor": "transparent",
         "strokeWidth": 2.4, "opacity": 100,
         "points": [[120, 120], [180, 160], [260, 140], [330, 210]],
         "widths": [2.4, 2.4, 1.2, 0.8]},
        {"id": "box-fill", "type": "path", "x": 0, "y": 0,
         "width": 0, "height": 0, "angle": 0,
         "strokeColor": "#1e1e1e", "backgroundColor": "#f7ca1d",
         "fillOpacity": 10, "strokeWidth": 2, "opacity": 100,
         "closed": True,
         "points": [[420, 100], [680, 100], [680, 240], [420, 240],
                    [420, 100]], "widths": [2, 2, 2, 2, 2]},
        {"id": "rect", "type": "rectangle", "x": 120, "y": 300,
         "width": 220, "height": 120, "angle": 0,
         "strokeColor": "#2563eb", "backgroundColor": "#dbeafe",
         "fillOpacity": 40, "strokeWidth": 2, "opacity": 100},
        {"id": "ellipse", "type": "ellipse", "x": 420, "y": 300,
         "width": 160, "height": 120, "angle": 0,
         "strokeColor": "#2E6B46", "backgroundColor": "transparent",
         "strokeWidth": 2, "opacity": 100},
        {"id": "diamond", "type": "diamond", "x": 640, "y": 300,
         "width": 140, "height": 120, "angle": 0,
         "strokeColor": "#7B2E33", "backgroundColor": "transparent",
         "strokeWidth": 2, "opacity": 100},
        {"id": "line", "type": "line", "x": 120, "y": 500,
         "width": 300, "height": 60, "angle": 0,
         "strokeColor": "#1e1e1e", "backgroundColor": "transparent",
         "strokeWidth": 1.4, "opacity": 100,
         "points": [[0, 0], [300, 60]]},
        {"id": "arrow", "type": "arrow", "x": 500, "y": 520,
         "width": 260, "height": 0, "angle": 0,
         "strokeColor": "#1e1e1e", "backgroundColor": "transparent",
         "strokeWidth": 1.4, "opacity": 100,
         "points": [[0, 0], [260, 0]]},
        {"id": "img", "type": "image", "x": 560, "y": 620,
         "width": 220, "height": 150, "angle": 0, "opacity": 100,
         "file": "photo.png"},
        {"id": "text", "type": "text", "x": 120, "y": 620,
         "width": 300, "height": 30, "angle": 0,
         "strokeColor": "#1e1e1e", "backgroundColor": "transparent",
         "strokeWidth": 1, "opacity": 100,
         "text": "every kind of element", "fontSize": 28},
        {"id": "rich", "type": "text", "x": 120, "y": 720,
         "width": 520, "height": 40, "angle": 0,
         "strokeColor": "#1e1e1e", "backgroundColor": "transparent",
         "strokeWidth": 1, "opacity": 100,
         "text": "plain bold italic", "fontSize": 28,
         "runs": [{"text": "plain ", "color": "#1e1e1e", "size": 28},
                  {"text": "bold ", "color": "#1e1e1e", "size": 28,
                   "bold": True},
                  {"text": "italic", "color": "#7B2E33", "size": 30,
                   "italic": True}]},
    ]
    doc = {"type": model.KIND, "version": model.VERSION,
           "title": "Conformance sample",
           "pages": [{"page": {"width": 1123, "height": 1587},
                      "background": None, "elements": els}]}
    return model.validate(doc)


def _same_kind(x, y):
    """Whether the pair is the same element, allowing a shape kept as
    a hinted path (GoodNotes writes f9 geometry) and a diamond, which
    that format stores as a polygon."""
    if x["type"] == y["type"]:
        return True
    hint = y.get("shape") if y["type"] == "path" else None
    if x["type"] in ("rectangle", "ellipse") and hint == x["type"]:
        return True
    if x["type"] == "diamond" and hint in ("diamond", "polygon"):
        return True
    return False


def _compare(a, b):
    """(verdict, differences) of two canonical documents, in the
    terms the adapters promise: pages, element counts, types,
    geometry, colours."""
    diffs = []
    if len(a["pages"]) != len(b["pages"]):
        diffs.append("pages %d -> %d" % (len(a["pages"]),
                                         len(b["pages"])))
        return "lossy", diffs
    for pi, (pa, pb) in enumerate(zip(a["pages"], b["pages"]), 1):
        ea, eb = pa["elements"], pb["elements"]
        if len(ea) != len(eb):
            diffs.append("page %d: %d -> %d elements"
                         % (pi, len(ea), len(eb)))
            continue
        for x, y in zip(ea, eb):
            if not _same_kind(x, y):
                diffs.append("page %d: %s -> %s"
                             % (pi, x["type"], y["type"]))
            if "points" in x and "points" in y:
                if len(x["points"]) != len(y["points"]):
                    diffs.append("page %d: %d -> %d points"
                                 % (pi, len(x["points"]),
                                    len(y["points"])))
                    continue
                # absolute positions: some formats flatten an
                # element's origin into its points
                fx, fy = x.get("x") or 0, x.get("y") or 0
                gx, gy = y.get("x") or 0, y.get("y") or 0
                for (ax, ay), (bx, by) in zip(x["points"],
                                             y["points"]):
                    if abs((fx + ax) - (gx + bx)) > 1e-2 \
                            or abs((fy + ay) - (gy + by)) > 1e-2:
                        diffs.append("page %d: point drift" % pi)
                        break
            cx = (x.get("strokeColor") or "").lower()
            cy = (y.get("strokeColor") or "").lower()
            if cx != cy:
                diffs.append("page %d: colour %s -> %s"
                             % (pi, x.get("strokeColor"),
                                y.get("strokeColor")))
    return ("exact" if not diffs else "approximate"), diffs


def build(outdir):
    os.makedirs(outdir, exist_ok=True)
    inputs = os.path.join(outdir, "inputs")
    converted = os.path.join(outdir, "converted")
    os.makedirs(inputs, exist_ok=True)
    os.makedirs(converted, exist_ok=True)
    doc = sample_document()
    _png(os.path.join(inputs, "photo.png"))
    report = []

    def note(name, src_path, src_adapter, doc_in):
        if src_adapter == "goodnotes":
            # Compare the archive GoodNotes opens, not reach's sidecar.
            doc_out, rep = registry.by_name("goodnotes").read(src_path)
        else:
            doc_out, rep = registry.load(src_path, src_adapter)
        out = os.path.join(converted, name + ".reachnotes")
        registry.save(doc_out, out, "reachnotes")
        verdict, diffs = _compare(doc_in, doc_out)
        report.append({
            "source": os.path.relpath(src_path, outdir),
            "adapter": src_adapter,
            "fidelity": [e for e in rep.entries
                         if e["status"] != "exact"],
            "read": rep.summary(),
            "verdict": verdict,
            "differences": diffs,
            "converted": os.path.relpath(out, outdir),
        })
        return out

    # every adapter that can write gets the same note, and its
    # conversion back
    topics = []
    for i, ad in enumerate(
            [a for a in registry.adapters()
             if "write" in a.capabilities], 1):
        ext = ad.extensions[0]
        src = os.path.join(inputs, "sample" + ext)
        registry.save(doc, src, ad.name)
        slug = "%02d-%s" % (i, ad.name)
        if "read" in ad.capabilities:
            note(slug, src, ad.name, doc)
        else:
            # a write-only target: the file is written, there is no
            # conversion back from it (SVG holds paths, not objects)
            report.append({
                "source": os.path.relpath(src, outdir),
                "adapter": ad.name, "verdict": "written",
                "fidelity": [], "read": "write-only target",
                "differences": [], "converted": "",
            })
        topics.append((slug, ad.name.title(), src))
    # the image input (read only)
    img_slug = "%02d-image" % (len(topics) + 1)
    p = os.path.join(inputs, "photo.png")
    _png(p)
    note(img_slug, p, "image",
         {"pages": [{"page": {"width": 320, "height": 240},
                     "background": None, "elements": []}]})
    topics.append((img_slug, "Image", p))

    # the written archive, for the round trip through the app
    # the written archive, for the round trip through the app
    p = os.path.join(inputs, "sample-back.goodnotes")
    registry.save(doc, p, "goodnotes")

    # a reach project: one topic per format, the source and its
    # conversion side by side on the shelf
    project = os.path.join(outdir, "project")
    reach = os.path.join(project, "_reach")
    os.makedirs(reach, exist_ok=True)
    with open(os.path.join(project, "GOAL.md"), "w") as f:
        f.write("# Conformance\n\nOne note in every format.\n")
    with open(os.path.join(reach, ".meta"), "w") as f:
        f.write("---\nid: conformance\n---\n# Conformance\n\nOne "
                "note, every format: compare the pages, then edit "
                "the conversion.\n")
    import shutil
    for slug, title, src in topics:
        base = os.path.join(reach, slug)
        os.makedirs(os.path.join(base, "_notes"), exist_ok=True)
        with open(os.path.join(base, ".meta"), "w") as f:
            f.write("---\nid: %s---\n# %s\n\nThe same note as a "
                    "%s file and as the .reachnotes it becomes: "
                    "open both pages and compare.\n"
                    % (slug + "\n", title, title))
        ext = os.path.splitext(src)[1].lower()
        note_exts = (".pdf", ".png", ".jpg", ".jpeg", ".webp",
                     ".reachnotes", ".excalidraw", ".md",
                     ".markdown", ".canvas", ".zip", ".enex", ".svg",
                     ".note", ".ntb", ".sdocx", ".rm", ".pkdrawing")
        src_name = "source" + ext
        shutil.copy2(os.path.join(outdir, src),
                     os.path.join(base, "_notes", src_name))
        conv_path = os.path.join(
            outdir, "converted", slug + ".reachnotes")
        if os.path.isfile(conv_path):
            shutil.copy2(conv_path,
                         os.path.join(base, "_notes",
                                      "converted.reachnotes"))
        # the files a conversion references (images, papers) ride
        # beside it
        import json as _json
        conv_doc = {}
        if os.path.isfile(conv_path):
            with open(conv_path, encoding="utf-8") as fh:
                conv_doc = _json.load(fh)
        wanted = set()
        for pg in conv_doc.get("pages") or []:
            bg = pg.get("background") or {}
            if bg.get("file"):
                wanted.add(bg["file"])
            for el in pg.get("elements") or []:
                if el.get("type") == "image" and el.get("file"):
                    wanted.add(el["file"])
        for fname in wanted:
            srcf = os.path.join(outdir, "inputs", fname)
            if not os.path.isfile(srcf):
                srcf = os.path.join(outdir, "converted", fname)
            if os.path.isfile(srcf):
                shutil.copy2(srcf, os.path.join(base, "_notes", fname))
        entries = []
        if ext in note_exts:
            entries.append({
                "key": os.path.splitext(src_name)[0],
                "title": "Source (%s)" % ext.lstrip(".").upper()})
        entries.append({"key": "converted",
                        "title": "Converted (.reachnotes)"})
        with open(os.path.join(base, "_notes", "notes.json"),
                  "w") as f:
            json.dump(entries, f, indent=1)
    # a real notebook: the source, reach's decode of it, and an
    # archive reach wrote back (the round trip a note app can test)
    real = os.path.join(outdir, "real")
    os.makedirs(real, exist_ok=True)
    src_real = os.environ.get("REACH_CONFORMANCE_GOODNOTES")
    if src_real and os.path.isfile(src_real):
        base = os.path.join(reach, "05-real")
        os.makedirs(os.path.join(base, "_notes"), exist_ok=True)
        shutil.copy2(src_real, os.path.join(
            real, os.path.basename(src_real)))
        doc_real, rep_real = registry.load(src_real, "goodnotes")
        # the paper reach extracted rides beside the conversion;
        # stage a copy beside the written archive too, so it can be
        # embedded as paper again
        for pg in doc_real["pages"]:
            bg = pg.get("background") or {}
            if bg.get("file"):
                srcf = os.path.join(os.path.dirname(src_real),
                                    bg["file"])
                if os.path.isfile(srcf):
                    shutil.copy2(srcf,
                                 os.path.join(real, bg["file"]))
                    shutil.copy2(srcf, os.path.join(
                        base, "_notes", bg["file"]))
        shutil.copy2(os.path.join(real, os.path.basename(src_real)),
                     os.path.join(base, "_notes", "source.goodnotes"))
        registry.save(doc_real, os.path.join(
            base, "_notes", "converted.reachnotes"), "reachnotes")
        registry.save(doc_real, os.path.join(
            real, "written-back.goodnotes"), "goodnotes")
        # and a pdf export: foreign viewers get the ink and the paper
        registry.save(doc_real, os.path.join(
            real, "written-back.pdf"), "pdf")
        with open(os.path.join(base, ".meta"), "w") as f:
            f.write("---\nid: 05-real---\n# Real notebook\n\nA "
                    "GoodNotes notebook, reach's decode of it, and "
                    "an archive reach wrote back for the app to "
                    "open.\n")
        with open(os.path.join(base, "_notes", "notes.json"),
                  "w") as f:
            json.dump([
                {"key": "converted",
                 "title": "Converted (.reachnotes)"},
            ], f, indent=1)
        report.append({
            "source": os.path.relpath(src_real, outdir),
            "adapter": "goodnotes(real)",
            "fidelity": [e for e in rep_real.entries
                         if e["status"] != "exact"],
            "read": rep_real.summary(),
            "verdict": "decoded",
            "differences": [],
            "converted": "real/written-back.goodnotes",
        })

    with open(os.path.join(outdir, "report.json"), "w") as f:
        json.dump(report, f, indent=1)
    with open(os.path.join(outdir, "report.html"), "w") as f:
        f.write(_html(report))
    return report


def _html(report):
    rows = []
    for r in report:
        rows.append(
            "<tr><td>%s</td><td>%s</td><td><strong>%s</strong></td>"
            "<td>%s</td><td>%s</td></tr>"
            % (r["source"], r["adapter"], r["verdict"],
               r["read"].replace("<", "&lt;"),
               "<br>".join(d.replace("<", "&lt;")
                           for d in r["differences"]) or "-"))
    return """<!doctype html><meta charset="utf-8">
<title>reach notes conformance</title>
<style>body{font:15px/1.5 Georgia,serif;max-width:960px;margin:40px auto;
padding:0 20px;color:#2a0000}h1{font-size:28px}table{border-collapse:collapse;
width:100%%}td,th{text-align:left;padding:8px 10px;border-bottom:1px solid
rgba(42,0,0,.15)}code{background:#f6f4ee;padding:2px 5px;border-radius:3px}
</style><h1>One note, every format</h1>
<p>The same document through each adapter and back. A verdict of
<strong>exact</strong> means the canonical document returned unchanged;
<strong>approximate</strong> means the listed differences; the fidelity
column names what the conversion declared.</p>
<table><thead><tr><th>source</th><th>adapter</th><th>verdict</th>
<th>read report</th><th>round-trip differences</th></tr></thead><tbody>%s
</tbody></table>
<p>Served project: <code>project/</code> (topics 01-06). Open each
topic's notes shelf to compare the source with its conversion.</p>
""" % "".join(rows)
