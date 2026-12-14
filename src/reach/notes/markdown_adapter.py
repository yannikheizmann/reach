"""Markdown: the wide net of note formats.

Obsidian, Logseq, Joplin, Roam, Notion and most other apps export
Markdown (or HTML, or both). One `.md` file is one flow page; a
folder is a vault of pages. The adapter reads the CommonMark/GFM
constructs that notes actually use into the canonical block model
and writes them back, declaring what a text format cannot hold.

Not modelled on purpose: full CommonMark edge cases (reference
links, HTML blocks are kept as `raw`), plugin queries, and anything
an app computes. Those are reported, not guessed.
"""
import os
import re

from . import model, policy, roundtrip
from .fidelity import Report
from .registry import Adapter, register

FENCE = re.compile(r"^```([\w+-]*)\s*$")
HEADING = re.compile(r"^(#{1,6})\s+(.*)$")
UL = re.compile(r"^(\s*)[-*+]\s+(.*)$")
OL = re.compile(r"^(\s*)(\d{1,9})[.)]\s+(.*)$")
TASK = re.compile(r"^\[([ xX])\]\s*(.*)$")
CALLOUT = re.compile(r"^\[!([\w-]+)\]([+-]?)\s*(.*)$")
HR = re.compile(r"^\s*([-*_])(?:\s*\1){2,}\s*$")
TABLE_SEP = re.compile(
    r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$")
WIKI = re.compile(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]")
MDLINK = re.compile(r"\[([^\]]*)\]\(([^)\s]+)\)")
EMBED = re.compile(r"^!\[\[([^\]]+)\]\]$")
IMAGE = re.compile(r"^!\[([^\]]*)\]\(([^)\s]+)\)$")
FOOTDEF = re.compile(r"^\[\^([^\]]+)\]:\s*(.*)$")
FOOTREF = re.compile(r"\[\^([^\]]+)\]")
MATH = re.compile(r"\$([^$]+)\$")
COMMENT = re.compile(r"%%(.*?)%%", re.S)


def _yaml_scalar(v):
    v = v.strip()
    if v in ("", "~", "null"):
        return None
    if v.lower() in ("true", "false"):
        return v.lower() == "true"
    if re.fullmatch(r"-?\d+", v):
        return int(v)
    if re.fullmatch(r"-?\d+\.\d+", v):
        return float(v)
    if v[:1] in "[{" and v[-1:] in "]}":
        body = v[1:-1].strip()
        if v[0] == "[":
            return [_yaml_scalar(x) for x in body.split(",")] \
                if body else []
        out = {}
        for part in body.split(","):
            if ":" in part:
                k, val = part.split(":", 1)
                out[k.strip()] = _yaml_scalar(val)
        return out
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    return v


def parse_frontmatter(text):
    """(frontmatter, rest). A YAML subset: scalars, inline lists and
    maps, and `- item` lists. Anything stranger stays as its line."""
    if not text.startswith("---"):
        return None, text
    end = text.find("\n---", 3)
    if end < 0:
        return None, text
    body = text[3:end].strip("\n")
    rest = text[end + 4:]
    if rest.startswith("\n"):
        rest = rest[1:]
    front, key, items = {}, None, None
    for line in body.splitlines():
        if not line.strip():
            continue
        item = line.strip()
        if item.startswith("- ") and key is not None:
            if not isinstance(front.get(key), list):
                front[key] = []
            front[key].append(_yaml_scalar(item[2:]))
            continue
        if line.startswith((" ", "\t")) and key is not None:
            if ":" in item:
                k, v = item.split(":", 1)
                if not isinstance(front.get(key), dict):
                    front[key] = {}
                front[key][k.strip()] = _yaml_scalar(v)
            continue
        if ":" in line:
            key, value = line.split(":", 1)
            key = key.strip()
            front[key] = _yaml_scalar(value) if value.strip() else []
            if not value.strip():
                front[key] = []
            items = key
    return front, rest


def dump_frontmatter(front):
    if not front:
        return ""
    lines = ["---"]
    for key, value in front.items():
        if isinstance(value, list):
            if not value:
                lines.append("%s: []" % key)
            else:
                lines.append("%s:" % key)
                lines.extend("- %s" % _yaml_scalar_out(v) for v in value)
        elif isinstance(value, dict):
            lines.append("%s:" % key)
            lines.extend("  %s: %s" % (k, _yaml_scalar_out(v))
                         for k, v in value.items())
        else:
            lines.append("%s: %s" % (key, _yaml_scalar_out(value)))
    lines.append("---")
    return "\n".join(lines) + "\n\n"


def _yaml_scalar_out(v):
    if v is None:
        return "null"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return str(v)
    text = str(v)
    return text


# ---------------------------------------------------------------- spans

def parse_spans(text):
    """Inline markdown to spans. The tokenizer is deliberately
    simple and nesting-free: notes use bold, italic, code, links,
    wikilinks, tags, highlight, strike, math, footnotes."""
    out, buf = [], []

    def flush():
        if buf:
            out.append({"text": "".join(buf)})
            buf.clear()

    i, n = 0, len(text)
    while i < n:
        ch = text[i]
        if ch == "\\" and i + 1 < n:
            buf.append(text[i + 1])
            i += 2
            continue
        if text.startswith("`", i):
            j = text.find("`", i + 1)
            if j > i:
                flush()
                out.append({"text": text[i + 1:j], "code": True})
                i = j + 1
                continue
        if text.startswith("**", i) or text.startswith("__", i):
            j = text.find(text[i:i + 2], i + 2)
            if j > i:
                flush()
                out.append({"text": text[i + 2:j], "bold": True})
                i = j + 2
                continue
        if text.startswith("~~", i):
            j = text.find("~~", i + 2)
            if j > i:
                flush()
                out.append({"text": text[i + 2:j], "strike": True})
                i = j + 2
                continue
        if text.startswith("==", i):
            j = text.find("==", i + 2)
            if j > i:
                flush()
                out.append({"text": text[i + 2:j], "highlight": True})
                i = j + 2
                continue
        if ch in "*_":
            j = text.find(ch, i + 1)
            if j > i:
                flush()
                out.append({"text": text[i + 1:j], "italic": True})
                i = j + 1
                continue
        m = WIKI.match(text, i)
        if m:
            flush()
            sp = {"text": (m.group(2) or m.group(1)).strip(),
                  "wikilink": m.group(1).strip()}
            out.append(sp)
            i = m.end()
            continue
        m = MDLINK.match(text, i)
        if m:
            flush()
            out.append({"text": m.group(1) or m.group(2),
                        "link": m.group(2)})
            i = m.end()
            continue
        m = MATH.match(text, i)
        if m:
            flush()
            out.append({"text": m.group(1), "math": m.group(1)})
            i = m.end()
            continue
        m = FOOTREF.match(text, i)
        if m:
            flush()
            out.append({"text": m.group(1),
                        "footnote": m.group(1)})
            i = m.end()
            continue
        if ch == "#" and (i == 0 or text[i - 1].isspace()):
            m = re.match(r"#([\w/-]+)", text[i:])
            if m:
                flush()
                out.append({"text": "#" + m.group(1),
                            "tag": m.group(1)})
                i += m.end()
                continue
        buf.append(ch)
        i += 1
    flush()
    return [sp for sp in out if sp["text"] != ""] or [{"text": ""}]


def _escape(text):
    return re.sub(r"([\\`*_\[\]<>~=|])", r"\\\1", text)


def render_spans(spans):
    out = []
    for sp in spans or []:
        text = sp.get("text") or ""
        if sp.get("code"):
            out.append("`%s`" % text)
        elif sp.get("math"):
            out.append("$%s$" % text)
        elif sp.get("wikilink"):
            target = sp["wikilink"]
            out.append("[[%s]]" % target if text == target
                       else "[[%s|%s]]" % (target, text))
        elif sp.get("link"):
            out.append("[%s](%s)" % (text, sp["link"]))
        elif sp.get("tag"):
            out.append("#%s" % sp["tag"])
        elif sp.get("footnote"):
            out.append("[^%s]" % sp["footnote"])
        elif sp.get("mention"):
            m = sp["mention"]
            out.append("[%s](mention:%s/%s)"
                       % (text, m.get("kind"), m.get("target")))
        elif not sp.get("text"):
            out.append("")
        else:
            piece = _escape(text)
            if sp.get("bold"):
                piece = "**%s**" % piece
            if sp.get("italic"):
                piece = "*%s*" % piece
            if sp.get("strike"):
                piece = "~~%s~~" % piece
            if sp.get("highlight"):
                piece = "==%s==" % piece
            out.append(piece)
    return "".join(out)


# ---------------------------------------------------------------- blocks

def _split_row(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    cells = re.split(r"(?<!\\)\|", line)
    return [c.strip().replace("\\|", "|") for c in cells]


def parse_markdown(text):
    """(frontmatter, blocks) of a markdown note."""
    front, text = parse_frontmatter(text)
    comments = COMMENT.findall(text)
    text = COMMENT.sub(lambda m: "", text)
    lines = text.splitlines()
    blocks, i = [], 0
    footnotes = {}

    def push(b):
        b.setdefault("id", "b%d" % (len(blocks) + 1))
        blocks.append(b)

    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        m = HEADING.match(line)
        if m:
            push({"type": "heading", "level": len(m.group(1)),
                  "spans": parse_spans(m.group(2).strip())})
            i += 1
            continue
        m = FENCE.match(line.strip())
        if m:
            lang = m.group(1) or None
            body, i = [], i + 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                body.append(lines[i])
                i += 1
            i += 1
            text = "\n".join(body)
            if lang == "mermaid":
                push({"type": "raw", "format": "mermaid",
                      "text": text})
            else:
                push({"type": "code", "language": lang,
                      "text": text})
            continue
        if HR.match(line):
            push({"type": "divider"})
            i += 1
            continue
        if line.strip().startswith("$$"):
            body = []
            first = line.strip()[2:]
            if first.endswith("$$") and len(first) > 2:
                push({"type": "math", "text": first[:-2].strip()})
                i += 1
                continue
            if first.strip():
                body.append(first)
            i += 1
            while i < len(lines) and "$$" not in lines[i]:
                body.append(lines[i])
                i += 1
            if i < len(lines):
                tail = lines[i].split("$$")[0]
                if tail.strip():
                    body.append(tail)
                i += 1
            push({"type": "math", "text": "\n".join(body).strip()})
            continue
        m = FOOTDEF.match(line.strip())
        if m:
            footnotes[m.group(1)] = parse_spans(m.group(2))
            i += 1
            continue
        if line.lstrip().startswith("|") and i + 1 < len(lines) \
                and TABLE_SEP.match(lines[i + 1]):
            header = [parse_spans(c) for c in _split_row(line)]
            i += 2
            rows = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append([parse_spans(c)
                             for c in _split_row(lines[i])])
                i += 1
            push({"type": "table", "header": header, "rows": rows})
            continue
        if line.lstrip().lower().startswith("<details"):
            first = line.lstrip()
            m = re.match(r"<details[^>]*>\s*(?:<summary>(.*?)</summary>)?",
                         first, re.S | re.I)
            summary = (m.group(1) or "").strip() if m else ""
            body, i = [], i + 1
            while i < len(lines) and "</details>" not in lines[i].lower():
                body.append(lines[i])
                i += 1
            if i < len(lines):
                tail = re.split(r"</details>", lines[i], flags=re.I)[0]
                if tail.strip():
                    body.append(tail)
                i += 1
            if not summary:
                for k, ln in enumerate(body):
                    sm = re.match(r"\s*<summary>(.*?)</summary>", ln,
                                  re.I)
                    if sm:
                        summary = sm.group(1).strip()
                        del body[k]
                        break
            _f, kids = parse_markdown("\n".join(body))
            push({"type": "toggle", "spans": parse_spans(summary),
                  "children": kids})
            continue
        if line.lstrip().startswith(">"):
            body, i = [], i  # noqa: E501 (kept for the quote branch)
            while i < len(lines) and lines[i].lstrip().startswith(">"):
                body.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            first = body[0].strip() if body else ""
            m = CALLOUT.match(first)
            if m:
                rest = body[1:]
                push({"type": "callout", "flavour": m.group(1),
                      "icon": None,
                      "foldable": bool(m.group(2)),
                      "folded": m.group(2) == "-",
                      "spans": parse_spans(m.group(3)),
                      "children": [{"id": "c%d" % k,
                                    "type": "paragraph",
                                    "spans": parse_spans(t)}
                                   for k, t in enumerate(rest)
                                   if t.strip()]})
            else:
                spans = parse_spans(" ".join(body).strip())
                first_text = spans[0].get("text") if spans else ""
                m = re.match(r"^([\U0001F300-\U0001FAFF\u2600-\u27BF"
                             r"\u2B00-\u2BFF])\s+(.*)$", first_text,
                             re.S)
                if m:
                    rest = ([{"text": m.group(2)}] + spans[1:])
                    push({"type": "callout", "flavour": "note",
                          "icon": m.group(1),
                          "spans": [sp for sp in rest
                                    if sp.get("text")]})
                else:
                    push({"type": "quote", "spans": spans})
            continue
        m = UL.match(line)
        mo = OL.match(line)
        if m or mo:
            ordered = bool(mo)
            items, stack, i = [], [], i

            counter = [0]

            def finish(item, depth=0):
                counter[0] += 1
                kids = item.pop("_kids", [])
                if kids:
                    item["children"] = [{
                        "id": "l%d" % counter[0],
                        "type": "list", "ordered": ordered,
                        "items": [finish(k2, depth + 1) for k2 in kids]}]
                return item

            while i < len(lines):
                mm = OL.match(lines[i]) if ordered else UL.match(lines[i])
                if not mm:
                    break
                indent = len(mm.group(1))
                body = mm.group(3) if ordered else mm.group(2)
                task = TASK.match(body)
                item = {"spans": parse_spans(
                    task.group(2) if task else body)}
                if task:
                    item["checked"] = task.group(1).lower() == "x"
                while stack and indent <= stack[-1][0]:
                    stack.pop()
                if stack:
                    stack[-1][1].setdefault("_kids", []).append(item)
                else:
                    items.append(item)
                stack.append((indent, item))
                i += 1
            push({"type": "list", "ordered": ordered,
                  "items": [finish(it) for it in items]})
            continue
        m = EMBED.match(line.strip())
        if m:
            target = m.group(1).strip()
            ext = os.path.splitext(target)[1].lower()
            kind = ("image" if ext in (".png", ".jpg", ".jpeg",
                                       ".gif", ".webp", ".svg")
                    else "pdf" if ext == ".pdf"
                    else "audio" if ext in (".mp3", ".m4a", ".wav",
                                            ".ogg")
                    else "video" if ext in (".mp4", ".mov", ".webm")
                    else "canvas" if ext == ".canvas" else "note")
            push({"type": "embed", "kind": kind, "file": target})
            i += 1
            continue
        m = IMAGE.match(line.strip())
        if m:
            push({"type": "embed", "kind": "image", "file": m.group(2),
                  "caption": m.group(1) or None})
            i += 1
            continue
        if line.lstrip().startswith("<"):
            body, i = [], i
            while i < len(lines) and lines[i].strip():
                body.append(lines[i])
                i += 1
            push({"type": "raw", "format": "html",
                  "text": "\n".join(body)})
            continue
        # a paragraph: consecutive plain lines
        body, i = [], i
        while i < len(lines) and lines[i].strip() \
                and not HEADING.match(lines[i]) \
                and not UL.match(lines[i]) \
                and not OL.match(lines[i]) \
                and not HR.match(lines[i]) \
                and not EMBED.match(lines[i].strip()) \
                and not FOOTDEF.match(lines[i].strip()) \
                and not lines[i].lstrip().startswith(
                    (">", "|", "```", "$$")):
            body.append(lines[i].strip())
            i += 1
        if body:
            push({"type": "paragraph",
                  "spans": parse_spans(" ".join(body))})
        else:
            # A line no branch consumed would otherwise spin forever.
            i += 1
    for c in comments:
        blocks.append({"id": "c%d" % (len(blocks) + 1),
                       "type": "comment",
                       "spans": parse_spans(c.strip())})
    if footnotes:
        blocks.append({"id": "footnotes", "type": "raw",
                       "format": "footnotes",
                       "text": "\n".join("%s: %s" % (k, "".join(
                           sp["text"] for sp in v))
                                         for k, v in footnotes.items())})
    return front, blocks


def _page_meta_from_front(page, front):
    if not front:
        return
    if isinstance(front.get("tags"), list):
        page["tags"] = [str(t) for t in front["tags"]]
    cover = front.get("cover")
    if isinstance(cover, dict) and isinstance(cover.get("file"), str):
        page["cover"] = {"file": cover["file"]}
    if isinstance(front.get("icon"), str):
        page["icon"] = front["icon"]
    if isinstance(front.get("ruling"), str):
        page["ruling"] = front["ruling"]
    for key in ("tags", "cover", "icon", "ruling"):
        front.pop(key, None)


def render_markdown(page):
    front = dict(page.get("frontmatter") or {})
    if page.get("tags"):
        front.setdefault("tags", page["tags"])
    if page.get("cover"):
        front.setdefault("cover", page["cover"])
    if page.get("icon"):
        front.setdefault("icon", page["icon"])
    if page.get("ruling"):
        front.setdefault("ruling", page["ruling"])
    parts = [dump_frontmatter(front).rstrip("\n")]
    parts = [p for p in parts if p.strip()]
    for b in page.get("blocks") or []:
        t = b["type"]
        if t == "heading":
            parts.append("#" * b.get("level", 1) + " "
                         + render_spans(b["spans"]))
        elif t == "paragraph":
            parts.append(render_spans(b["spans"]))
        elif t == "quote":
            parts.append("> " + render_spans(b["spans"]))
        elif t == "callout":
            if b.get("icon"):
                parts.append("> %s %s" % (
                    b["icon"],
                    render_spans(b.get("spans") or [])))
                for child in b.get("children") or []:
                    parts.append("> " + render_block_inline(child))
                continue
            head = "[!%s]%s %s" % (b.get("flavour") or "note",
                                   "-" if b.get("folded") else
                                   "+" if b.get("foldable") else "",
                                   render_spans(b.get("spans") or []))
            lines = ["> " + head]
            for child in b.get("children") or []:
                lines.append("> " + render_block_inline(child))
            parts.append("\n".join(lines))
        elif t == "toggle":
            inner = "\n\n".join(render_block_inline(c)
                                 for c in b.get("children") or []
                                 if c.get("type") != "list")
            parts.append("<details%s>\n<summary>%s</summary>\n\n%s\n\n"
                         "</details>" % (" open" if b.get("open")
                                         else "",
                                         render_spans(b.get("spans")
                                                      or []),
                                         inner))
        elif t == "code":
            fence = "```" + (b.get("language") or "")
            parts.append("%s\n%s\n```" % (fence, b.get("text") or ""))
        elif t == "math":
            parts.append("$$\n%s\n$$" % (b.get("text") or ""))
        elif t == "divider":
            parts.append("---")
        elif t == "table":
            head = b.get("header") or []
            rows = b.get("rows") or []
            n = max([len(head)] + [len(r) for r in rows] + [1])
            def row(cells):
                cells = list(cells) + [[]] * (n - len(cells))
                return "| " + " | ".join(
                    render_spans(c) for c in cells) + " |"
            lines = [row(head), "|" + "|".join([" --- "] * n) + "|"]
            lines.extend(row(r) for r in rows)
            parts.append("\n".join(lines))
        elif t == "list":
            parts.append("\n".join(render_list(b)))
        elif t == "embed":
            kind = b.get("kind")
            if b.get("file") and kind == "image":
                parts.append("![%s](%s)" % (b.get("caption") or "",
                                            b["file"]))
            elif b.get("file") and kind in ("pdf", "audio", "video",
                                            "note", "canvas"):
                parts.append("![[%s]]" % b["file"])
            else:
                label = render_spans(b.get("title") and
                                     [{"text": b["title"]}]
                                     or [{"text": b.get("url") or ""}])
                parts.append("[%s](%s)" % (label, b.get("url") or ""))
        elif t == "child-page":
            parts.append("[[%s]]" % b["title"])
        elif t == "comment":
            parts.append("%% " + render_spans(b.get("spans")
                                              or []) + " %%")
        elif t == "database":
            props = [p["name"] for p in b.get("properties") or []]
            head = "| " + " | ".join(props) + " |"
            sep = "|" + "|".join([" --- "] * max(1, len(props))) + "|"
            rows = []
            for r in b.get("rows") or []:
                cells = r.get("cells") if isinstance(r, dict) else {}
                if not cells and isinstance(r, dict):
                    cells = {p: r.get(p, "") for p in props}
                rows.append("| " + " | ".join(
                    str(cells.get(p, "")) for p in props) + " |")
            parts.append("\n".join([head, sep] + rows))
        elif t == "raw" and b.get("format") == "footnotes":
            lines = []
            for line in (b.get("text") or "").splitlines():
                if ":" in line:
                    key, text = line.split(":", 1)
                    lines.append("[^%s]:%s" % (key, text))
            parts.append("\n".join(lines))
        elif t == "raw":
            parts.append(b.get("text") or "")
    return "\n\n".join(p for p in parts if p is not None) + "\n"


def render_list(block, indent=0):
    """A list, its items and their nested blocks, as markdown lines."""
    lines = []
    start = (block.get("start") or 1) if block.get("ordered") else 1
    for k, item in enumerate(block.get("items") or []):
        marker = ("%d. " % (start + k) if block.get("ordered")
                  else "- ")
        box = ("[x] " if item.get("checked")
               else "[ ] " if item.get("checked") is False else "")
        lines.append(" " * indent + marker + box
                     + render_spans(item.get("spans") or []))
        for child in item.get("children") or []:
            if child.get("type") == "list":
                lines.extend(render_list(child, indent + 2))
            else:
                lines.append(" " * (indent + 2)
                             + render_block_inline(child))
    return lines


def render_block_inline(b):
    t = b.get("type")
    if t == "paragraph":
        return render_spans(b.get("spans") or [])
    if t == "quote":
        return "> " + render_spans(b.get("spans") or [])
    if t == "heading":
        return "#" * b.get("level", 1) + " " \
            + render_spans(b.get("spans") or [])
    if t == "list":
        return " ".join(render_spans(i.get("spans") or [])
                        for i in b.get("items") or [])
    if t == "code":
        return "`%s`" % (b.get("text") or "").replace("`", "")
    return render_spans(b.get("spans") or [])


# ---------------------------------------------------------------- adapter

class Markdown(Adapter):
    name = "markdown"
    extensions = (".md", ".markdown")
    capabilities = ("read", "write")
    draws = ()
    blocks = True
    page_meta = ("frontmatter", "tags", "cover", "icon", "ruling")
    backgrounds = ()

    def read(self, path):
        report = Report(self.name)
        raw = None
        if os.path.isdir(path):
            pages, files, boards = [], [], []
            for root, dirs, names in os.walk(path):
                dirs[:] = sorted(d for d in dirs
                                 if not d.startswith("."))
                for name in sorted(names):
                    if name.lower().endswith((".md", ".markdown")):
                        files.append(os.path.join(root, name))
                    elif name.lower().endswith(".canvas"):
                        boards.append(os.path.join(root, name))
            others = []
            for base, dirs, names in os.walk(path):
                dirs[:] = sorted(d for d in dirs
                                 if not d.startswith("."))
                for name in sorted(names):
                    if not name.lower().endswith(
                            (".md", ".markdown", ".canvas")):
                        others.append(os.path.join(base, name))
            for f in files:
                with open(f, encoding="utf-8", errors="replace") as fh:
                    text = fh.read()
                visible, payloads = roundtrip.split_markdown(text)
                front, blocks = parse_markdown(visible)
                rel = os.path.relpath(f, path)
                title = os.path.splitext(os.path.basename(f))[0]
                page = {"page": {"width": 800, "height": 1000},
                        "layout": "flow", "blocks": blocks,
                        "tags": [], "frontmatter": front}
                _page_meta_from_front(page, front)
                page["metaSource"] = rel
                for payload in payloads:
                    roundtrip.restore_page(page, payload, report)
                pages.append(page)
            if boards:
                from .registry import by_name
                canvas = by_name("jsoncanvas")
                for f in boards:
                    cdoc, _rep = canvas.read(f)
                    page = cdoc["pages"][0]
                    page["layout"] = "canvas"
                    page["metaSource"] = os.path.relpath(f, path)
                    pages.append(page)
            if not pages:
                raise model.NoteError("the vault holds no markdown")
            doc = {"type": model.KIND, "version": model.VERSION,
                   "title": os.path.basename(
                       os.path.normpath(path)) or "vault",
                   "pages": pages}
            report.exact("pages", "%d note(s): %d markdown as flow "
                         "pages, %d canvas board(s) as canvas pages"
                         % (len(pages), len(files), len(boards)))
            if others:
                report.approx("attachments", "%d other file(s) stay "
                              "beside the notes: images and papers are "
                              "referenced by name; .base and plugin "
                              "files are not evaluated" % len(others))
            report.approx("page size", "flow pages carry no sheet; "
                          "a canvas target lays them out")
            return model.stamp(model.validate(doc), self.name,
                               os.path.basename(
                                   os.path.normpath(path)), None,
                               report.as_list()), report
        with open(path, encoding="utf-8", errors="replace") as f:
            text = f.read()
        visible, payloads = roundtrip.split_markdown(text)
        front, blocks = parse_markdown(visible)
        title = os.path.splitext(os.path.basename(path))[0]
        page = {"page": {"width": 800, "height": 1000},
                "layout": "flow", "blocks": blocks,
                "tags": [], "frontmatter": front}
        _page_meta_from_front(page, front)
        for payload in payloads:
            roundtrip.restore_page(page, payload, report)
        doc = {"type": model.KIND, "version": model.VERSION,
               "title": title, "pages": [page]}
        report.exact("blocks", "%d block(s)" % len(blocks))
        report.approx("inline styling", "bold, italic, strike, "
                      "highlight, code, links, wikilinks, tags and "
                      "math read as spans")
        return model.stamp(model.validate(doc), self.name,
                           os.path.basename(path), None,
                           report.as_list()), report

    def write(self, doc, path):
        report = Report(self.name)
        base_dir = path if not path.lower().endswith(
            (".md", ".markdown")) else os.path.dirname(
                os.path.abspath(path))
        doc = as_flow(doc, report, base_dir)
        doc = policy.prune(doc, self, report)
        roundtrip.drop_opaque(doc, report, self.name)
        pages = doc["pages"]
        if report.dropped:
            report.payload_embedded = True
            report.exact(
                "round-trip metadata",
                "%d dropped item(s) kept in the Markdown comment for "
                "reach; a Markdown viewer does not show them"
                % len(report.dropped))
        if len(pages) > 1 and not path.lower().endswith(
                (".md", ".markdown")):
            # a folder path: one file per page, named by its title
            os.makedirs(path, exist_ok=True)
            for i, page in enumerate(pages, 1):
                base = _page_name(page, i)
                _write_page(os.path.join(path, base + ".md"), page, i,
                            report.dropped)
            report.exact("pages", "%d note(s) written into the folder"
                         % len(pages))
            return report
        if len(pages) > 1:
            # one file cannot hold several pages: the first keeps the
            # path, the rest are written beside it, and the report
            # says where they went
            stem, ext = os.path.splitext(path)
            for i, page in enumerate(pages, 1):
                target = path if i == 1 else "%s-%02d%s" % (
                    stem, i, ext or ".md")
                _write_page(target, page, i, report.dropped)
            report.approx("pages", "%d pages written as sibling files "
                          "beside the first" % len(pages))
            return report
        page = pages[0]
        _write_page(path, page, 1, report.dropped)
        report.exact("blocks", "%d block(s) as markdown"
                     % len(page.get("blocks") or []))
        return report

#: element kinds a text note can carry, and the block each becomes
_AS_BLOCK = {"text": "paragraph", "note": "callout",
             "frame": "heading", "image": "embed",
             "audio": "embed", "video": "embed", "file": "embed"}


def _spans_of_element(e):
    runs = e.get("runs")
    if runs:
        return [{k: v for k, v in (("text", r.get("text")),
                                   ("bold", r.get("bold")),
                                   ("italic", r.get("italic")),
                                   ("strike", r.get("strike")),
                                   ("underline", r.get("underline")),
                                   ("color", r.get("color")),
                                   ("size", r.get("size")))
                 if v not in (None, False)} for r in runs]
    text = e.get("text")
    if text is None:
        text = e.get("label")
    return [{"text": text or ""}]


def as_flow(doc, report, base_dir=None):
    """The elements a text note can still say, as blocks: text boxes
    become paragraphs, sticky notes callouts, frames headings,
    media embeds. Reading order is top-to-bottom, left-to-right.

    This is the element-to-block counterpart of `flow.textualize`.
    Block writers call it before `policy.prune`, so a canvas note's
    words survive as paragraphs instead of being reported as dropped
    text elements.
    """
    out = dict(doc)
    pages, moved = [], {}
    for page in doc["pages"]:
        page = dict(page)
        els = sorted(page.get("elements") or [],
                     key=lambda e: (e.get("y") or 0, e.get("x") or 0))
        blocks = list(page.get("blocks") or [])
        for e in els:
            target = _AS_BLOCK.get(e["type"])
            if not target:
                continue
            moved[e["type"]] = moved.get(e["type"], 0) + 1
            if target == "embed":
                kind = ("image" if e["type"] == "image" else
                        "audio" if e["type"] == "audio" else
                        "video" if e["type"] == "video" else "pdf")
                blocks.append({"id": e["id"] + "-block",
                               "type": "embed", "kind": kind,
                               "file": e.get("file"),
                               "caption": e.get("caption")})
            elif target == "callout":
                blocks.append({"id": e["id"] + "-block",
                               "type": "callout", "flavour": "note",
                               "spans": _spans_of_element(e)})
            elif target == "heading":
                blocks.append({"id": e["id"] + "-block",
                               "type": "heading", "level": 3,
                               "spans": _spans_of_element(e)})
            else:
                blocks.append({"id": e["id"] + "-block",
                               "type": "paragraph",
                               "spans": _spans_of_element(e)})
        page["blocks"] = blocks
        remaining = [e for e in page.get("elements") or []
                     if e["type"] not in _AS_BLOCK]
        if remaining and base_dir:
            from .png import png_bytes, render_page
            os.makedirs(base_dir, exist_ok=True)
            name = "canvas-%02d.png" % (len(pages) + 1)
            w, h, pixels, _scale = render_page(
                {"page": page["page"], "background": None,
                 "elements": remaining}, base_dir=base_dir)
            with open(os.path.join(base_dir, name), "wb") as handle:
                handle.write(png_bytes(w, h, pixels))
            blocks.append({"id": "canvas-%02d" % (len(pages) + 1),
                           "type": "embed", "kind": "image",
                           "file": name,
                           "caption": "vector canvas (rendered)"})
            report.approx("vector canvas", "page %d's ink and shapes "
                          "are a rendered image; the sidecar keeps the "
                          "vectors" % (len(pages) + 1))
            report.needs_sidecar = True
            remaining = []
        page["elements"] = remaining
        pages.append(page)
    out["pages"] = pages
    for kind, n in sorted(moved.items()):
        report.approx("layout", "%d %s element(s) placed as flow "
                      "blocks in reading order" % (n, kind))
    return out


def _write_page(target, page, page_no, dropped):
    """Render a page and, when the writer dropped something, append
    the round-trip comment the reader will look for."""
    text = render_markdown(page)
    text = roundtrip.markdown_with_payload(text, page_no, dropped)
    with open(target, "w", encoding="utf-8") as f:
        f.write(text)


def _page_name(page, i):
    front = page.get("frontmatter") or {}
    title = page.get("title") or front.get("title")
    if not title:
        first = (page.get("blocks") or [{}])[0]
        if first.get("type") == "heading":
            title = "".join(sp.get("text", "")
                            for sp in first.get("spans") or [])
    if not title:
        src = page.get("metaSource")
        title = os.path.splitext(os.path.basename(src))[0] \
            if src else "note-%02d" % i
    slug = re.sub(r"[^a-zA-Z0-9._-]+", "-", str(title)).strip("-")
    return slug or "note-%02d" % i


register(Markdown())
