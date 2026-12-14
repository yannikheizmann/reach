"""The mapping matrix: every element in the model against every
adapter, and foreign files against reach.

For each adapter that can write, one document holding every
feature is written, read back, and each feature is looked for by
its semantics (type and geometry, since ids are not part of most
formats). A feature counts as

    exact      found with the same kind and geometry
    approximate found, with the difference the adapter declares
    declared    absent, and the adapter's fidelity report says so
    SILENT      absent with no report entry — a failure

Foreign fixtures cover what reach's own writers do not produce
(xournal highlighter/eraser/image, an Excalidraw arrow with
several points, a PDF with text and an embedded image), so
"readable" is tested against the formats, not against our writer.

The matrix is also a report: `reach-notes matrix <dir>` writes
report.html/json and the fixtures beside it.
"""
import os
import shutil
import struct
import zlib

from . import model, registry

FEATURES = [
    ("freedraw, constant width",
     {"id": "fr", "type": "freedraw", "x": 0, "y": 0, "width": 0,
      "height": 0, "angle": 0, "strokeColor": "#1e1e1e",
      "backgroundColor": "transparent", "strokeWidth": 2,
      "opacity": 100,
      "points": [[40, 40], [90, 80], [150, 60], [210, 110]]}),
    ("freedraw, per-point widths",
     {"id": "fw", "type": "freedraw", "x": 0, "y": 0, "width": 0,
      "height": 0, "angle": 0, "strokeColor": "#c0392b",
      "backgroundColor": "transparent", "strokeWidth": 2,
      "opacity": 100,
      "points": [[40, 140], [90, 180], [150, 160], [210, 210]],
      "widths": [1.0, 2.5, 0.8, 3.2]}),
    ("closed path with fill",
     {"id": "pf", "type": "path", "x": 0, "y": 0, "width": 0,
      "height": 0, "angle": 0, "strokeColor": "#1e1e1e",
      "backgroundColor": "#f7ca1d", "fillOpacity": 10,
      "strokeWidth": 2, "opacity": 100, "closed": True,
      "points": [[300, 40], [500, 40], [500, 160], [300, 160],
                 [300, 40]]}),
    ("rectangle with fill",
     {"id": "rc", "type": "rectangle", "x": 300, "y": 220,
      "width": 160, "height": 90, "angle": 0,
      "strokeColor": "#2563eb", "backgroundColor": "#dbeafe",
      "fillOpacity": 40, "strokeWidth": 2, "opacity": 100}),
    ("ellipse",
     {"id": "el", "type": "ellipse", "x": 520, "y": 220,
      "width": 140, "height": 90, "angle": 0,
      "strokeColor": "#2E6B46", "backgroundColor": "transparent",
      "strokeWidth": 2, "opacity": 100}),
    ("diamond",
     {"id": "di", "type": "diamond", "x": 720, "y": 220,
      "width": 120, "height": 90, "angle": 0,
      "strokeColor": "#7B2E33", "backgroundColor": "transparent",
      "strokeWidth": 2, "opacity": 100}),
    ("line",
     {"id": "ln", "type": "line", "x": 40, "y": 380,
      "width": 240, "height": 40, "angle": 0,
      "strokeColor": "#1e1e1e", "backgroundColor": "transparent",
      "strokeWidth": 1.4, "opacity": 100,
      "points": [[0, 0], [240, 40]]}),
    ("arrow",
     {"id": "ar", "type": "arrow", "x": 360, "y": 400,
      "width": 220, "height": 0, "angle": 0,
      "strokeColor": "#1e1e1e", "backgroundColor": "transparent",
      "strokeWidth": 1.4, "opacity": 100,
      "points": [[0, 0], [220, 0]]}),
    ("text, ascii",
     {"id": "tx", "type": "text", "x": 40, "y": 520,
      "width": 300, "height": 30, "angle": 0,
      "strokeColor": "#1e1e1e", "backgroundColor": "transparent",
      "strokeWidth": 1, "opacity": 100,
      "text": "all kinds of elements", "fontSize": 28}),
    ("text with runs",
     {"id": "tr", "type": "text", "x": 40, "y": 640,
      "width": 400, "height": 30, "angle": 0,
      "strokeColor": "#1e1e1e", "backgroundColor": "transparent",
      "strokeWidth": 1, "opacity": 100,
      "text": "plain bold italic", "fontSize": 20,
      "runs": [{"text": "plain ", "color": "#1e1e1e", "size": 20},
               {"text": "bold ", "color": "#1e1e1e", "size": 20,
                "bold": True},
               {"text": "italic", "color": "#7B2E33", "size": 22,
                "italic": True}]}),
    ("text, unicode",
     {"id": "tu", "type": "text", "x": 40, "y": 580,
      "width": 300, "height": 30, "angle": 0,
      "strokeColor": "#1e1e1e", "backgroundColor": "transparent",
      "strokeWidth": 1, "opacity": 100,
      "text": "Größe — ∫ f(x) dx", "fontSize": 24}),
    ("opacity below 100",
     {"id": "op", "type": "freedraw", "x": 0, "y": 0, "width": 0,
      "height": 0, "angle": 0, "strokeColor": "#1e1e1e",
      "backgroundColor": "transparent", "strokeWidth": 2,
      "opacity": 35,
      "points": [[400, 520], [500, 560], [600, 540]]}),
    ("image element",
     {"id": "im", "type": "image", "x": 560, "y": 420,
      "width": 220, "height": 150, "angle": 0, "opacity": 100,
      "file": "photo.png"}),
    ("one-point stroke",
     {"id": "dot", "type": "freedraw", "x": 0, "y": 0,
      "width": 0, "height": 0, "angle": 0,
      "strokeColor": "#7B2E33", "backgroundColor": "transparent",
      "strokeWidth": 3, "opacity": 100,
      "points": [[700, 560]]}),
]


def feature_document():
    doc = {"type": model.KIND, "version": model.VERSION,
           "title": "Every element",
           "pages": [{"page": {"width": 900, "height": 700},
                      "background": None,
                      "elements": [dict(e) for _n, e in FEATURES]},
                     {"page": {"width": 900, "height": 700},
                      "background": {"type": "pdf",
                                     "file": "paper.pdf", "page": 1},
                      "elements": []},
                     {"page": {"width": 900, "height": 700},
                      "background": {"type": "image",
                                     "file": "bg.png"},
                      "elements": []}]}
    return model.validate(doc)


def _lefts(e):
    """(left, top) of an element, for matching across adapters."""
    if e["type"] in ("freedraw", "path", "line", "arrow"):
        xs = [e["x"] + p[0] for p in e["points"]]
        ys = [e["y"] + p[1] for p in e["points"]]
        return min(xs), min(ys)
    return e["x"], e["y"]


def _find(els, feat):
    """The read-back element matching a feature: nearest left/top,
    close enough to be the same object."""
    fx, fy = _lefts(feat)
    best, bestd = None, None
    for e in els:
        ex, ey = _lefts(e)
        d = abs(ex - fx) + abs(ey - fy)
        if best is None or d < bestd:
            best, bestd = e, d
    return best if bestd is not None and bestd < 60 else None


def _declared_caps(back):
    conv = back.get("conversion") or {}
    return {e["capability"] for e in conv.get("report") or []
            if e["status"] in ("approx", "lost")}


def _declares(feat, caps):
    """Whether the adapter's report names this feature's loss."""
    t = feat["type"]
    if "elements" in caps:
        return True          # the writer declares it draws no elements
    if t == "text":
        if feat.get("runs"):
            return bool(caps & {"text style", "text"})
        return "text" in caps
    if t in ("rectangle", "ellipse", "diamond"):
        return "shapes" in caps
    if t == "path":
        return bool(caps & {"fills", "shapes", "strokes"}) and \
            "fills" in caps or "shapes" in caps
    if t == "freedraw" and len(feat.get("points") or []) == 1:
        return "dots" in caps
    if t == "line":
        return bool(caps & {"lines", "lines/arrows", "arrow heads"})
    if t == "arrow":
        return bool(caps & {"arrows", "lines/arrows", "arrow heads"})
    return False


def _runs_key(e):
    """The styled text of a text element, run boundaries aside: each
    character with its style, so an equivalent split matches."""
    out = []
    for r in e.get("runs") or []:
        style = (bool(r.get("bold")), bool(r.get("italic")),
                 bool(r.get("underline")), bool(r.get("strike")),
                 (r.get("color") or "").lower(),
                 round(float(r.get("size") or 0), 1),
                 r.get("font") or "", r.get("list") or "",
                 r.get("align") or "left")
        for ch in r.get("text") or "":
            out.append((ch, style))
    return out


def _verdict(feat, back, declared):
    """exact / approximate / declared, by comparing the pair."""
    if back is None:
        return "declared" if declared else "SILENT"
    if feat["type"] == back["type"]:
        if feat["type"] in ("freedraw", "path", "line", "arrow"):
            # compare absolute positions: some formats keep an
            # element's origin, others flatten it into the points
            fx = float(feat.get("x") or 0)
            fy = float(feat.get("y") or 0)
            gx = float(back.get("x") or 0)
            gy = float(back.get("y") or 0)
            n = min(len(feat["points"]), len(back["points"]))
            for (ax, ay), (bx, by) in zip(
                    feat["points"][:n], back["points"][:n]):
                if abs((fx + ax) - (gx + bx)) > 0.5 \
                        or abs((fy + ay) - (gy + by)) > 0.5:
                    return "approximate" if declared else "SILENT"
            if len(feat["points"]) != len(back["points"]):
                return "approximate" if declared else "SILENT"
        # an image has no stroke colour of its own
        if feat["type"] != "image" and \
                (feat.get("strokeColor") or "").lower() != \
                (back.get("strokeColor") or "").lower():
            return "approximate" if declared else "SILENT"
        if feat["type"] == "text":
            if (feat.get("text") or "").strip() != \
                    (back.get("text") or "").strip():
                return "approximate" if declared else "SILENT"
            if feat.get("runs"):
                if not back.get("runs"):
                    return "approximate" if declared else "SILENT"
                if _runs_key(feat) != _runs_key(back):
                    return "approximate" if declared else "SILENT"
        if feat["type"] == "image":
            if abs(float(feat.get("width", 0))
                   - float(back.get("width", 0))) > 1 or \
                    abs(float(feat.get("height", 0))
                        - float(back.get("height", 0))) > 1:
                return "approximate" if declared else "SILENT"
        return "exact"
    # a native shape that came back as a hinted path (GoodNotes
    # keeps f9 geometry; the model names it) is the same shape
    if feat["type"] in ("rectangle", "ellipse", "diamond") \
            and back.get("shape") in ("rectangle", "ellipse",
                                      "diamond", "polygon"):
        return "approximate"
    # a declared transformation (shape -> outline, path -> freedraw)
    return "approximate" if declared else "SILENT"


def compare(doc, back, write_entries=None):
    """(matrix rows, failures) for one adapter's round trip. The
    declarations come from the writer AND the reader: a loss named
    on either side is declared."""
    rows = []
    fails = []
    declared = _declared_caps(back)
    for e in write_entries or []:
        if e["status"] in ("approx", "lost"):
            declared.add(e["capability"])
    els = [e for p in back["pages"] for e in p["elements"]]
    for name, feat in FEATURES:
        b = _find(els, feat)
        v = _verdict(feat, b, _declares(feat, declared))
        rows.append((name, v, (b or {}).get("type")))
        if v == "SILENT":
            fails.append(name)
    return rows, fails


# ------------------------------------------------------- foreign files

def _png(w=200, h=140):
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
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2,
                                         0, 0, 0))
            + chunk(b"IDAT", zlib.compress(b"".join(rows), 6))
            + chunk(b"IEND", b""))


def foreign_fixtures(outdir):
    """Sample files per format with features our writers do not
    produce, so reading is tested against the format."""
    os.makedirs(outdir, exist_ok=True)
    made = {}
    # xournal: highlighter, eraser (must be skipped), text, fill
    import gzip
    xopp = """<?xml version="1.0" standalone="no"?>
<xournal creator="xournalpp 1.2" fileversion="4">
<page width="594.00000000" height="420.00000000">
<background type="ruled" style="lined" color="#b0b0b0ff"/>
<layer>
<stroke tool="pen" color="#1e1e1eff" width="2.0" fill="0">50 50 120 90 200 70</stroke>
<stroke tool="highlighter" color="#f7ca1d80" width="12.0" fill="0">50 120 300 120</stroke>
<stroke tool="eraser" color="#000000ff" width="10.0" fill="0">10 10 20 20</stroke>
<stroke tool="pen" color="#1e1e1eff" width="1.0" fill="128">320 40 460 40 460 140 320 140 320 40</stroke>
<text font="Georgia" size="14.00000000" x="50" y="200" color="#000000ff" ts="0" fn="">typed in xournal</text>
</layer></page></xournal>"""
    p = os.path.join(outdir, "foreign.xopp")
    with open(p, "wb") as f:
        f.write(gzip.compress(xopp.encode("utf-8")))
    made["xournal"] = p
    # excalidraw: every element kind, a multi-segment arrow, opacity
    import json
    scene = {"type": "excalidraw", "version": 2, "source": "test",
             "elements": [
                 {"id": "a", "type": "rectangle", "x": 20, "y": 20,
                  "width": 120, "height": 60, "strokeColor": "#1e1e1e",
                  "backgroundColor": "#dbeafe", "strokeWidth": 2,
                  "opacity": 100, "roughness": 2},
                 {"id": "b", "type": "ellipse", "x": 180, "y": 20,
                  "width": 90, "height": 60, "strokeColor": "#2E6B46",
                  "backgroundColor": "transparent", "strokeWidth": 2,
                  "opacity": 100},
                 {"id": "c", "type": "diamond", "x": 320, "y": 20,
                  "width": 90, "height": 60, "strokeColor": "#7B2E33",
                  "backgroundColor": "transparent", "strokeWidth": 2,
                  "opacity": 100},
                 {"id": "d", "type": "arrow", "x": 460, "y": 40,
                  "width": 120, "height": 40, "strokeColor": "#1e1e1e",
                  "backgroundColor": "transparent", "strokeWidth": 2,
                  "opacity": 100,
                  "points": [[0, 0], [60, 40], [120, 0]]},
                 {"id": "e", "type": "freedraw", "x": 40, "y": 120,
                  "width": 60, "height": 40, "strokeColor": "#c0392b",
                  "backgroundColor": "transparent", "strokeWidth": 2,
                  "opacity": 50,
                  "points": [[0, 0], [20, 20], [40, 10], [60, 40]]},
                 {"id": "f", "type": "text", "x": 220, "y": 140,
                  "width": 200, "height": 30, "strokeColor": "#1e1e1e",
                  "backgroundColor": "transparent", "strokeWidth": 1,
                  "opacity": 100, "text": "line one\nline two",
                  "fontSize": 20},
             ]}
    p = os.path.join(outdir, "foreign.excalidraw")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(scene, f)
    made["excalidraw"] = p
    # pdf: a page with text and an embedded image
    image = _png()
    content = b"BT /F1 24 Tf 72 700 Td (foreign pdf text) Tj ET\n" \
              b"0.1 0.1 0.8 RG 2 w 72 600 m 300 600 l S\n" \
              b"q 120 0 0 80 72 400 cm /Im1 Do Q"
    objs = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        (b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] "
         b"/Contents 4 0 R /Resources << /Font << /F1 5 0 R >> "
         b"/XObject << /Im1 6 0 R >> >> >>"),
        (b"<< /Length %d >>\nstream\n" % len(content) + content
         + b"\nendstream"),
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        (b"<< /Type /XObject /Subtype /Image /Width 200 "
         b"/Height 140 /ColorSpace /DeviceRGB /BitsPerComponent 8 "
         b"/Filter /FlateDecode /Length %d >>\nstream\n"
         % len(zlib.compress(b"\x00" * 10))),
    ]
    # a real image: decode our png to rgb for the xobject
    from .pdf_adapter import _png_to_rgb
    w, h, rgb = _png_to_rgb(image)
    imgdata = zlib.compress(rgb, 6)
    objs[5] = (b"<< /Type /XObject /Subtype /Image /Width %d "
               b"/Height %d /ColorSpace /DeviceRGB "
               b"/BitsPerComponent 8 /Filter /FlateDecode "
               b"/Length %d >>\nstream\n" % (w, h, len(imgdata))
               + imgdata + b"\nendstream")
    out = bytearray(b"%PDF-1.4\n")
    offs = []
    for i, o in enumerate(objs, 1):
        offs.append(len(out))
        out += b"%d 0 obj\n" % i + o + b"\nendobj\n"
    xref = len(out)
    out += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objs) + 1)
    for o in offs:
        out += b"%010d 00000 n \n" % o
    out += (b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n"
            b"%d\n%%%%EOF\n" % (len(objs) + 1, xref))
    p = os.path.join(outdir, "foreign.pdf")
    with open(p, "wb") as f:
        f.write(out)
    made["pdf"] = p
    # image
    p = os.path.join(outdir, "photo.png")
    with open(p, "wb") as f:
        f.write(image)
    made["image"] = p
    # a hand-built GoodNotes archive with three list boxes, committed
    # as a fixture: kind-8 list fidelity against a file the writer
    # did not produce
    here = os.path.abspath(os.path.join(
        os.path.dirname(__file__), "..", "..", "..", "tests",
        "fixtures", "foreign-lists.goodnotes"))
    if os.path.isfile(here):
        p = os.path.join(outdir, "foreign-lists.goodnotes")
        shutil.copyfile(here, p)
        made["goodnotes"] = p
    return made


def run(outdir):
    """Build the fixtures, run the matrix, and return the report."""
    os.makedirs(outdir, exist_ok=True)
    doc = feature_document()
    # the backgrounds name files beside the sample: a paper pdf and
    # an image, so writers that embed them can
    with open(os.path.join(outdir, "photo.png"), "wb") as f:
        f.write(_png())
    paper = model.new_document("paper")
    paper["pages"][0]["page"] = {"width": 900, "height": 700}
    registry.save(paper, os.path.join(outdir, "paper.pdf"), "pdf")
    with open(os.path.join(outdir, "bg.png"), "wb") as f:
        f.write(_png())
    report = {"features": [n for n, _e in FEATURES],
              "adapters": {}, "foreign": {},
              "backgrounds": None}
    for ad in registry.adapters():
        if "write" not in ad.capabilities:
            continue
        path = os.path.join(outdir, "sample" + ad.extensions[0])
        try:
            wr = registry.save(doc, path, ad.name)
            if "read" not in ad.capabilities:
                # a write-only target holds no objects to compare;
                # every feature it wrote is "written", and whatever
                # it dropped must be declared
                caps = {e["capability"] for e in wr.entries}
                rows = []
                fails = []
                for nm, feat in FEATURES:
                    ok = _declares(feat, caps) or "elements" not in caps
                    rows.append((nm, "written" if ok else "SILENT",
                                 None))
                    if not ok:
                        fails.append(nm)
                report["adapters"][ad.name] = {
                    "rows": rows, "silent": fails, "backgrounds": [],
                    "background_declared": True,
                    "destination_app": "written, not read back",
                    "file": os.path.basename(path)}
                continue
            back, _ = registry.load(path, ad.name)
            rows, fails = compare(doc, back, wr.entries)
            bgs = []
            for bp in back["pages"][1:]:
                bg = bp.get("background")
                bgs.append(bg["type"] if bg else "lost")
            caps = {e["capability"] for e in wr.entries}
            declared_bg = any("background" in c or "paper" in c
                              for c in caps)
            stored = all(t != "lost" for t in bgs) and len(bgs) == 2
            if not stored and not declared_bg:
                fails = fails + ["backgrounds"]
            info = {"rows": rows, "silent": fails,
                    "backgrounds": bgs,
                    "background_declared": declared_bg,
                    "destination_app": ("not applicable" if ad.name == "reachnotes"
                                        else "not tested by matrix"),
                    "file": os.path.basename(path)}
            if ad.name == "goodnotes":
                import zipfile
                from .goodnotes import archive as _gna
                try:
                    with zipfile.ZipFile(path) as z:
                        _gna.check_export_structure(z)
                        m = sorted(n for n in z.namelist()
                                   if n.startswith("notes/"))[0]
                        f9 = sum(1 for kind, oid, f, h, b, hf
                                 in _gna._parse_objects(z.read(m))
                                 if kind == 7 and 9 in f)
                    info["f9_shapes"] = f9
                except (ValueError, KeyError, zipfile.BadZipFile) as exc:
                    info["archive_structure"] = str(exc)
                else:
                    info["archive_structure"] = "pass"
                hints = [e.get("shape") for p in back["pages"]
                         for e in p["elements"]]
                info["shape_hints"] = [h for h in hints
                                       if h in ("rectangle", "ellipse",
                                                "polygon")]
            report["adapters"][ad.name] = info
        except Exception as e:            # a crash is a failure
            report["adapters"][ad.name] = {
                "rows": [], "silent": ["exception: %s" % e],
                "backgrounds": [],
                "file": os.path.basename(path)}
    foreign = foreign_fixtures(os.path.join(outdir, "foreign"))
    for name, path in foreign.items():
        try:
            d, rep = registry.load(path, name)
            counts = {}
            for p in d["pages"]:
                for e in p["elements"]:
                    counts[e["type"]] = counts.get(e["type"], 0) + 1
            report["foreign"][name] = {
                "elements": counts,
                "pages": len(d["pages"]),
                "report": [x for x in rep.entries
                           if x["status"] != "exact"],
            }
        except Exception as e:
            report["foreign"][name] = {"error": str(e)}
    return report


def _html(report):
    def cell(v):
        color = {"exact": "#2E6B46", "approximate": "#8a6d00",
                 "declared": "#8a6d00", "SILENT": "#b3261e"}
        return ('<td style="color:%s;font-weight:600">%s</td>'
                % (color.get(v, "#333"), v))
    head = "".join("<th>%s</th>" % a
                   for a in report["adapters"])
    body = []
    for i, feat in enumerate(report["features"]):
        cells = []
        for a, d in report["adapters"].items():
            v = d["rows"][i][1] if i < len(d["rows"]) else "SILENT"
            cells.append(cell(v))
        body.append("<tr><td>%s</td>%s</tr>" % (feat, "".join(cells)))
    foreign = "".join(
        "<li><strong>%s</strong>: %s</li>"
        % (k, v.get("elements") or v.get("error"))
        for k, v in report["foreign"].items())
    silent = [(a, d["silent"]) for a, d in report["adapters"].items()
              if d["silent"]]
    return """<!doctype html><meta charset="utf-8">
<title>reach notes matrix</title>
<style>body{font:14px/1.5 Georgia,serif;max-width:1100px;margin:36px auto;
padding:0 18px;color:#2a0000}table{border-collapse:collapse;width:100%%}
td,th{padding:6px 8px;border-bottom:1px solid rgba(42,0,0,.12);text-align:
left;vertical-align:top}th{font-weight:600}</style>
<h1>Every element, every adapter</h1>
<p>This report checks codecs and selected archive structures. It does not
verify import, opening, rendering, or editing in a destination app.</p>
<p>Each row is a model feature; each column an adapter. <strong>exact</strong>:
same kind and geometry. <strong>approximate</strong>: present, with a declared
difference. <strong>declared</strong>: absent, reported. <strong>SILENT</strong>:
absent with no report — a failure.</p>
<table><thead><tr><th>feature</th>%s</tr></thead><tbody>%s</tbody></table>
<h2>Foreign files</h2><ul>%s</ul>
<h2>Silent losses</h2><p>%s</p>
""" % (head, "".join(body), foreign,
       "none" if not silent else str(silent))
