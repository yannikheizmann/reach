"""Notion: its export, read into the block model and written back.

Notion exports a page tree as Markdown and HTML, and every database
as CSV. That export is lossy by design: views, formulas, rollups,
relations and synced blocks are computed by Notion and never leave
it. This adapter reads the Markdown and the CSV, keeps what they
carry in the model, and says plainly what an export cannot hold.

A folder (or the zip Notion hands you) is one document. Every `.md`
becomes a flow page; a `.csv` beside it becomes a `database` block on
that page, with a property schema inferred from the rows. Toggles
(`<details>`), emoji callouts, page links and to-do lists are read
from Notion's Markdown dialect.
"""
import csv
import io
import json
import os
import re
import shutil
import tempfile
import zipfile

from . import model, policy
from .fidelity import Report
from .markdown_adapter import (dump_frontmatter, parse_markdown,
                               render_markdown, render_spans,
                               as_flow)
from .registry import Adapter, register

DATE = re.compile(r"^\d{4}-\d{2}-\d{2}")
NUM = re.compile(r"^-?\d+(\.\d+)?$")


def _infer(name, values, first):
    vals = [v for v in values if v not in ("", None)]
    if first:
        return {"name": name, "type": "title"}
    if vals and all(v in ("Yes", "No", "true", "false", "☑", "☐")
                    for v in vals):
        return {"name": name, "type": "checkbox"}
    if vals and all(NUM.match(str(v).strip()) for v in vals):
        return {"name": name, "type": "number"}
    if vals and all(DATE.match(str(v).strip()) for v in vals):
        return {"name": name, "type": "date"}
    distinct = {str(v) for v in vals}
    if vals and len(distinct) <= 12 and all(
            len(v) < 24 and "," not in v for v in distinct):
        if all("," in str(v) for v in vals):
            return {"name": name, "type": "multi-select"}
        return {"name": name, "type": "select"}
    return {"name": name, "type": "text"}


def _csv_database(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    if not rows:
        return None
    header = [h.strip() or "column %d" % (i + 1)
              for i, h in enumerate(rows[0])]
    body = [r for r in rows[1:] if any(c.strip() for c in r)]
    props = []
    for i, name in enumerate(header):
        props.append(_infer(name, [r[i] if i < len(r) else ""
                                   for r in body], i == 0))
    out_rows = []
    for r in body:
        cells = {}
        for i, name in enumerate(header):
            value = r[i] if i < len(r) else ""
            kind = props[i]["type"]
            if kind == "number" and NUM.match(value.strip() or "x"):
                value = float(value) if "." in value else int(value)
            elif kind == "checkbox":
                value = value in ("Yes", "true", "☑")
            cells[name] = value
        out_rows.append({"cells": cells})
    return {"type": "database", "title": os.path.splitext(
        os.path.basename(path))[0], "properties": props,
        "rows": out_rows}


def _notion_links(blocks):
    """Notion writes a page link as `[Title](Title.md)`; that is a
    wikilink to another page of the same export."""
    def fix(spans):
        for sp in spans:
            link = sp.get("link")
            if link and link.lower().endswith((".md", ".html")):
                sp["wikilink"] = os.path.splitext(link)[0]
                sp.pop("link", None)
        return spans

    def walk(b):
        if b.get("spans"):
            fix(b["spans"])
        for item in b.get("items") or []:
            fix(item.get("spans") or [])
            for child in item.get("children") or []:
                walk(child)
        for child in b.get("children") or []:
            walk(child)

    for b in blocks:
        walk(b)
    return blocks


class Notion(Adapter):
    name = "notion"
    extensions = (".zip",)
    capabilities = ("read", "write")
    draws = ()
    blocks = True
    page_meta = ("frontmatter", "tags", "cover", "icon", "ruling")
    backgrounds = ()

    @staticmethod
    def detect(head, path):
        return (path.lower().endswith(".zip")
                and head.startswith(b"PK\x03\x04"))

    # ------------------------------------------------------------ read

    def read(self, path):
        report = Report(self.name)
        if os.path.isdir(path):
            root = path
        else:
            root = tempfile.mkdtemp(prefix="reach-notion-")
            if zipfile.is_zipfile(path):
                with zipfile.ZipFile(path) as z:
                    z.extractall(root)
            else:
                raise model.NoteError("a Notion export is a folder or a "
                                      "zip of Markdown and CSV")
        pages, csvs = [], set()
        all_csv = set()
        for base, dirs, names in os.walk(root):
            for name in names:
                if name.lower().endswith(".csv"):
                    all_csv.add(os.path.abspath(
                        os.path.join(base, name)))
        for base, dirs, names in os.walk(root):
            dirs[:] = sorted(d for d in dirs if not d.startswith("."))
            for name in sorted(names):
                f = os.path.join(base, name)
                low = name.lower()
                if low.endswith((".md", ".markdown")):
                    text = open(f, encoding="utf-8",
                                errors="replace").read()
                    front, blocks = parse_markdown(text)
                    blocks = _notion_links(blocks)
                    page = {"page": {"width": 800, "height": 1000},
                            "layout": "flow", "blocks": blocks,
                            "tags": [], "frontmatter": front,
                            "metaSource": os.path.relpath(f, root)}
                    if front and isinstance(front.get("tags"), list):
                        page["tags"] = [str(t) for t in front["tags"]]
                    csvb = os.path.join(base, os.path.splitext(
                        name)[0] + ".csv")
                    if os.path.isfile(csvb):
                        db = _csv_database(csvb)
                        csvs.add(os.path.abspath(csvb))
                        if db:
                            db["id"] = "db-%d" % (len(pages) + 1)
                            blocks.append(db)
                    pages.append(page)
        for f in sorted(all_csv - csvs):
            db = _csv_database(f)
            if db:
                db["id"] = "db-%d" % (len(pages) + 1)
                pages.append({
                    "page": {"width": 800, "height": 1000},
                    "layout": "flow", "blocks": [db],
                    "tags": [], "frontmatter": None,
                    "metaSource": os.path.relpath(f, root)})
        htmls = [os.path.join(b, n)
                 for b, _d, ns in os.walk(root) for n in ns
                 if n.lower().endswith((".html", ".htm"))]
        if not pages and htmls:
            raise model.NoteError("this is an HTML export; export again "
                                  "as Markdown and CSV")
        if not pages:
            raise model.NoteError("the export holds no Markdown or CSV")
        with_csv = sum(1 for p in pages for b in p["blocks"]
                       if b.get("type") == "database")
        report.exact("pages", "%d page(s), %d database(s) from CSV"
                     % (len(pages), with_csv))
        report.approx("notion export", "pages, blocks and database "
                      "rows; views, formulas, rollups, relations and "
                      "synced blocks are computed by Notion and are "
                      "not in any export")
        report.lost("covers and icons", "the Markdown/CSV export drops "
                    "page covers and icons")
        if htmls:
            report.approx("html pages", "%d HTML file(s) in the export "
                          "are not read; the Markdown and CSV export "
                          "carries the same pages" % len(htmls))
        doc = {"type": model.KIND, "version": model.VERSION,
               "title": os.path.basename(
                   os.path.normpath(path)).replace(".zip", "")
               or "Notion export", "pages": pages}
        source = None
        if os.path.isfile(path):
            source = open(path, "rb").read()
        doc = model.stamp(model.validate(doc), self.name,
                          os.path.basename(path), source,
                          report.as_list())
        if root != path and not os.path.isfile(path):
            shutil.rmtree(root, ignore_errors=True)
        return doc, report

    # ----------------------------------------------------------- write

    def write(self, doc, path):
        report = Report(self.name)
        target = path
        tmp = None
        if path.lower().endswith(".zip"):
            tmp = tempfile.mkdtemp(prefix="reach-notion-out-")
            target = tmp
        os.makedirs(target, exist_ok=True)
        doc = as_flow(doc, report, target)
        doc = policy.prune(doc, self, report)
        for i, page in enumerate(doc["pages"], 1):
            name = _page_name(page, i)
            blocks = page.get("blocks") or []
            dbs = [b for b in blocks if b.get("type") == "database"]
            md = dict(page)
            md["blocks"] = [b for b in blocks
                            if b.get("type") != "database"]
            with open(os.path.join(target, name + ".md"), "w",
                      encoding="utf-8") as f:
                f.write(render_markdown(md))
            for db in dbs:
                _write_csv(os.path.join(target, name + ".csv"), db)
                report.approx("database", "%s written as CSV beside its "
                              "page; Notion's views do not survive"
                              % (db.get("title") or name))
            if page.get("cover") or page.get("icon"):
                report.lost("covers and icons", "%s: the export has no "
                            "field for them" % name)
        if tmp:
            with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
                for f in sorted(os.listdir(tmp)):
                    z.write(os.path.join(tmp, f), f)
            shutil.rmtree(tmp, ignore_errors=True)
        report.exact("pages", "%d page(s) as Markdown" % len(doc["pages"]))
        return report


def _write_csv(path, db):
    props = [p["name"] for p in db.get("properties") or []]
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(props)
        for row in db.get("rows") or []:
            cells = row.get("cells") or {}
            w.writerow([_cell(cells.get(p)) for p in props])


def _cell(value):
    if isinstance(value, bool):
        return "Yes" if value else "No"
    if isinstance(value, (list, dict)):
        return json.dumps(value, ensure_ascii=False)
    return "" if value is None else value


def _page_name(page, i):
    title = page.get("title")
    if not title:
        first = (page.get("blocks") or [{}])[0]
        if first.get("type") == "heading":
            title = "".join(sp.get("text", "")
                            for sp in first.get("spans") or [])
    if not title:
        src = page.get("metaSource")
        title = os.path.splitext(os.path.basename(src))[0] \
            if src else "page %02d" % i
    slug = re.sub(r"[^\w .-]+", "", str(title)).strip()
    return slug or "page %02d" % i


register(Notion())
