"""Joplin JEX: a tar of Markdown notes and their resources.

A JEX export is a tar: each note is a `.md` file with a small header
(a title line, an `=====` rule, then `key: value` metadata), and the
note's attachments live under `resources/<id>.<ext>`, referenced in
the body as `:/<id>.<ext>`. reach reads each note as a flow page
through the Markdown reader, extracts the resources it references,
and writes the same archive back.
"""
import hashlib
import os
import re
import tarfile
import time
import uuid

from . import model, policy
from .fidelity import Report
from .markdown_adapter import as_flow, parse_markdown, render_markdown
from .registry import Adapter, register

HEADER = re.compile(r"^(?P<title>.*)\n=+\n\n(?P<meta>(?:[\w-]+:.*\n)*)"
                    r"\n(?P<body>.*)$", re.S)
RESOURCE = re.compile(r":/([0-9A-Za-z]+)(\.[A-Za-z0-9]+)")


class Jex(Adapter):
    name = "jex"
    extensions = (".jex",)
    capabilities = ("read", "write")
    draws = ()
    blocks = True
    page_meta = ("frontmatter", "tags")
    backgrounds = ()

    @staticmethod
    def detect(head, path):
        return len(head) > 262 and head[257:262] in (b"ustar", b"ustar")

    def read(self, path):
        report = Report(self.name)
        base = os.path.dirname(os.path.abspath(path))
        out_dir = os.path.join(base, os.path.splitext(
            os.path.basename(path))[0] + "-resources")
        try:
            tar = tarfile.open(path, "r:*")
        except (tarfile.TarError, OSError) as e:
            raise model.NoteError("%s is not a tar archive: %s"
                                  % (os.path.basename(path), e))
        pages, resources = [], {}
        with tar:
            members = [m for m in tar.getmembers() if m.isfile()]
            for m in members:
                name = m.name.lstrip("./")
                if name.startswith("resources/"):
                    fname = os.path.basename(name)
                    os.makedirs(out_dir, exist_ok=True)
                    with open(os.path.join(out_dir, fname), "wb") as f:
                        f.write(tar.extractfile(m).read())
                    resources[fname] = os.path.join(
                        os.path.basename(out_dir), fname)
            for m in members:
                name = m.name.lstrip("./")
                if not name.lower().endswith((".md", ".markdown")):
                    continue
                text = tar.extractfile(m).read().decode(
                    "utf-8", "replace")
                lines = text.splitlines()
                if len(lines) >= 3 and set(lines[1].strip()) == {"="}:
                    title = lines[0].strip()
                    meta, i = {}, 2
                    while i < len(lines) and not lines[i].strip():
                        i += 1
                    while i < len(lines) and lines[i].strip() \
                            and ":" in lines[i]:
                        k, v = lines[i].split(":", 1)
                        meta[k.strip()] = v.strip()
                        i += 1
                    while i < len(lines) and not lines[i].strip():
                        i += 1
                    body = "\n".join(lines[i:])
                else:
                    title = os.path.splitext(
                        os.path.basename(name))[0]
                    meta, body = {}, text

                def resolve(match):
                    fname = match.group(1) + match.group(2)
                    local = resources.get(fname)
                    return local or match.group(0)
                body = RESOURCE.sub(resolve, body)
                front, blocks = parse_markdown(body)
                front = dict(front or {})
                for key in ("created_time", "updated_time"):
                    if meta.get(key):
                        front[key] = meta[key]
                page = {"page": {"width": 800, "height": 1000},
                        "layout": "flow", "blocks": blocks,
                        "tags": [], "frontmatter": front or None,
                        "title": title}
                pages.append(page)
        if not pages:
            raise model.NoteError("the JEX archive holds no note")
        report.exact("notes", "%d note(s), %d resource(s) extracted"
                     % (len(pages), len(resources)))
        doc = {"type": model.KIND, "version": model.VERSION,
               "title": os.path.splitext(
                   os.path.basename(path))[0], "pages": pages}
        raw = open(path, "rb").read()
        return model.stamp(model.validate(doc), self.name,
                           os.path.basename(path), raw,
                           report.as_list()), report

    def write(self, doc, path):
        report = Report(self.name)
        doc = as_flow(doc, report)
        doc = policy.prune(doc, self, report)
        base = os.path.dirname(os.path.abspath(path))
        with tarfile.open(path, "w") as tar:
            for i, page in enumerate(doc["pages"], 1):
                md = render_markdown(page)
                ids = {}

                def pack(match):
                    fname = match.group(1)
                    src = os.path.join(base, fname)
                    if not os.path.isfile(src):
                        report.lost("images", "%s is referenced but "
                                    "not beside the note" % fname)
                        return match.group(0)
                    raw = open(src, "rb").read()
                    rid = hashlib.md5(raw).hexdigest()[:32]
                    ext = os.path.splitext(fname)[1]
                    name = rid + ext
                    if name not in ids:
                        info = tarfile.TarInfo("resources/" + name)
                        info.size = len(raw)
                        info.mtime = int(time.time())
                        import io
                        tar.addfile(info, io.BytesIO(raw))
                        ids[name] = True
                    return ":/" + name
                def pack(match):
                    fname = match.group(1)
                    src = os.path.join(base, fname)
                    if not os.path.isfile(src):
                        report.lost("images", "%s is referenced but "
                                    "not beside the note" % fname)
                        return match.group(0)
                    raw = open(src, "rb").read()
                    rid = hashlib.md5(raw).hexdigest()[:32]
                    name = rid + os.path.splitext(fname)[1]
                    if name not in ids:
                        info = tarfile.TarInfo("resources/" + name)
                        info.size = len(raw)
                        info.mtime = int(time.time())
                        import io
                        tar.addfile(info, io.BytesIO(raw))
                        ids[name] = True
                    return "](:/" + name + ")"
                md = re.sub(r"\]\(([^):]+)\)", pack, md)
                title = page.get("title") or "note %02d" % i
                front = page.get("frontmatter") or {}
                meta = ["id: %s" % uuid.uuid4().hex,
                        "parent_id: ",
                        "created_time: %s" % (front.get("created_time")
                                              or int(time.time() * 1000)),
                        "updated_time: %d" % int(time.time() * 1000),
                        "source: reach",
                        "source_application: reach"]
                text = ("%s\n%s\n\n%s\n\n%s" % (
                    title, "=" * max(3, len(title)), "\n".join(meta),
                    md))
                data = text.encode("utf-8")
                info = tarfile.TarInfo("%02d-%s.md" % (
                    i, re.sub(r"[^\w.-]+", "-", title).strip("-")
                    or "note"))
                info.size = len(data)
                info.mtime = int(time.time())
                import io
                tar.addfile(info, io.BytesIO(data))
        report.exact("notes", "%d note(s) written" % len(doc["pages"]))
        return report


register(Jex())
