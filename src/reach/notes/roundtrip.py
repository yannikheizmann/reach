"""Round-trip payloads for writers that cannot show every object.

A writer prunes what its format cannot represent, but the pruned
fragments can still travel in a payload the target app ignores:
an HTML comment in Markdown, a `<metadata>` element in SVG. On the
way back, the reader restores the fragments it finds, so a reach
round trip keeps everything even when the visible file does not.

The payload is deliberately small and page-scoped. It records only
what `policy.prune` dropped, never a whole document, so an edit
made in the target app stays authoritative for the parts the app
can show.
"""
import base64
import json
import re

from . import model

MARKER = re.compile(r"<!--\s*reach-roundtrip:\s*([A-Za-z0-9+/=\s]+?)\s*-->")


def encode(payload):
    """The payload as base64 JSON, safe inside a comment or XML."""
    raw = json.dumps(payload, separators=(",", ":"),
                     sort_keys=True).encode("utf-8")
    return base64.b64encode(raw).decode("ascii")


def decode(text):
    """The dict in a base64 payload, or None when it is not ours."""
    try:
        if isinstance(text, bytes):
            text = text.decode("ascii")
        raw = base64.b64decode("".join(str(text).split()),
                               validate=True)
        got = json.loads(raw.decode("utf-8"))
    except (ValueError, TypeError, UnicodeDecodeError):
        return None
    return got if isinstance(got, dict) else None


def for_page(dropped, page_no):
    """The dropped fragments belonging to one page."""
    return {"version": 1, "page": int(page_no),
            "dropped": [d for d in dropped if d.get("page") == page_no]}


def payload_text(page_no, dropped):
    """The base64 payload for a page, or None when nothing was lost."""
    frags = [d for d in dropped if d.get("page") == page_no]
    if not frags:
        return None
    return encode({"version": 1, "page": int(page_no),
                   "dropped": frags})


def markdown_with_payload(text, page_no, dropped):
    """Append the payload comment to a Markdown page, if needed."""
    encoded = payload_text(page_no, dropped)
    if not encoded:
        return text
    if not text.endswith("\n"):
        text += "\n"
    return text + "\n<!-- reach-roundtrip: %s -->\n" % encoded


def split_markdown(text):
    """(visible Markdown, payload dicts) of one file."""
    payloads = []
    for m in MARKER.finditer(text):
        got = decode(m.group(1))
        if got is not None:
            payloads.append(got)
    return MARKER.sub("", text), payloads


def drop_opaque(doc, report, vendor):
    """Record vendor objects this writer cannot show, so a round-trip
    payload can keep them. Same-vendor objects are the writer's own
    and are left to it. Returns the count."""
    n = 0
    for pi, page in enumerate(doc["pages"], 1):
        for o in page.get("opaque") or []:
            if o.get("vendor") != vendor:
                report.drop(pi, "opaque", o)
                n += 1
    if n:
        report.lost("opaque objects",
                    "%d vendor object(s) kept in the round-trip payload "
                    "for reach; the target format does not show them" % n)
    return n


def restore_page(page, payload, report, restore_blocks=False,
                 label="round-trip metadata"):
    """Add the dropped fragments back to a page. Returns the count.

    Elements are matched by id, so an object the target app did
    represent is never duplicated. Backgrounds and page fields are
    only filled when the visible file did not carry them. Blocks are
    left to the visible file unless the caller asks for them, because
    text in the target is authoritative.
    """
    if not isinstance(payload, dict):
        return 0
    n = 0
    els = page.setdefault("elements", [])
    ids = {e.get("id") for e in els}
    for frag in payload.get("dropped") or []:
        if not isinstance(frag, dict):
            continue
        kind = frag.get("kind")
        value = frag.get("value")
        if kind == "element" and isinstance(value, dict):
            if value.get("id") in ids:
                continue
            els.append(model.normalize_element(
                value, "round-trip element"))
            ids.add(value.get("id"))
            n += 1
        elif kind == "background" and isinstance(value, dict):
            if not page.get("background"):
                page["background"] = value
                n += 1
        elif kind == "opaque" and isinstance(value, dict):
            ops = page.setdefault("opaque", [])
            if value not in ops:
                ops.append(value)
                n += 1
        elif kind == "page_meta" and frag.get("field"):
            field = frag["field"]
            if not page.get(field):
                page[field] = value
                n += 1
        elif kind == "block" and restore_blocks and isinstance(value,
                                                               dict):
            page.setdefault("blocks", []).append(
                model.normalize_block(value, "round-trip block"))
            n += 1
    if n and report is not None and label:
        report.exact(label,
                     "%d dropped item(s) restored from the embedded "
                     "payload" % n)
    return n


__all__ = ["MARKER", "encode", "decode", "for_page", "payload_text",
           "markdown_with_payload", "split_markdown", "drop_opaque",
           "restore_page"]
