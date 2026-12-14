"""The adapter registry: one door per vendor format.

An adapter declares its name, the extensions it claims, and its
capabilities; read() turns a file into a canonical document, and
write() turns a document into a file. Both answer with a fidelity
report, so a conversion always says what it did.

Adding a vendor: one module with `NAME`, `EXTENSIONS`,
`CAPABILITIES`, `read(path)` and (when possible) `write(doc,
path)`, registered below. The conformance suite in
tests/test_notes_format.py picks it up automatically.
"""
import hashlib
import json
import os

from . import model, roundtrip
from .fidelity import Report


class Adapter:
    name = None
    extensions = ()
    capabilities = ()
    # True when the writer re-emits its own vendor opaque objects
    keeps_opaque = False

    def read(self, path):
        raise NotImplementedError

    def write(self, doc, path):
        raise NotImplementedError


_ADAPTERS = []


def register(adapter):
    _ADAPTERS.append(adapter)
    return adapter


def adapters():
    """Every registered adapter, native first."""
    return sorted(_ADAPTERS, key=lambda a: a.name != "reachnotes")


def by_name(name):
    for a in _ADAPTERS:
        if a.name == name:
            return a
    raise model.NoteError("no adapter named %r (have: %s)"
                          % (name, ", ".join(a.name
                                             for a in _ADAPTERS)))


def detect(path):
    """The adapter a file belongs to, by extension then content.
    None when nothing claims it. A folder is a vault of Markdown, or
    a Notion export when it carries CSV databases."""
    if os.path.isdir(path):
        has_csv = any(f.lower().endswith(".csv")
                      for _r, _d, fs in os.walk(path) for f in fs)
        return by_name("notion" if has_csv else "markdown")
    ext = os.path.splitext(path)[1].lower()
    cands = [a for a in adapters() if ext in a.extensions]
    head = None
    try:
        with open(path, "rb") as f:
            head = f.read(4096)
    except OSError:
        pass
    # `.note` is three formats in one extension: let the content decide
    if head is not None:
        for a in cands:
            probe = getattr(a, "detect", None)
            if probe and probe(head, path):
                return a
    if cands:
        return cands[0]
    if head is not None:
        for a in adapters():
            probe = getattr(a, "detect", None)
            if probe and probe(head, path):
                return a
    return None


#: formats with no open reader, and the way in
_PROPRIETARY = {
    ".one": "Microsoft OneNote",
    ".notability": "Notability",
    ".sdoc": "Samsung Notes",
    ".gnbak": "GoodNotes backup (export a notebook instead)",
    ".note": "unknown vendor",
}


def _proprietary_hint(path):
    ext = os.path.splitext(path)[1].lower()
    vendor = _PROPRIETARY.get(ext)
    if not vendor:
        return None
    return ("%s is a proprietary format with no open reader. Export "
            "the notebook as PDF from %s and import that: the PDF "
            "adapter keeps the pages as vector backgrounds, and a "
            "vendor adapter (GoodNotes, Xournal++, Excalidraw) keeps "
            "the objects exactly." % (os.path.basename(path), vendor))


def _sidecar_path(path):
    """The metadata sidecar beside a file or a folder output."""
    p = os.path.abspath(path)
    if os.path.isdir(p):
        p = p.rstrip(os.sep)
    return p + ".reachmeta.json"


def _digest(path):
    """SHA-256 of a file, or of a folder's relative paths and bytes."""
    try:
        h = hashlib.sha256()
        if os.path.isdir(path):
            for root, dirs, files in os.walk(path):
                dirs.sort()
                for name in sorted(files):
                    fp = os.path.join(root, name)
                    h.update(os.path.relpath(fp, path).encode("utf-8"))
                    with open(fp, "rb") as f:
                        for chunk in iter(lambda: f.read(65536), b""):
                            h.update(chunk)
        else:
            with open(path, "rb") as f:
                for chunk in iter(lambda: f.read(65536), b""):
                    h.update(chunk)
        return h.hexdigest()
    except OSError:
        return None


def _record_opaque(doc, adapter, report):
    """Record vendor objects this writer cannot re-emit, so the
    sidecar can keep them. A writer that re-emits its own vendor's
    objects keeps those; every foreign object is recorded."""
    keeps = getattr(adapter, "keeps_opaque", False)
    n = 0
    known = [d for d in report.dropped if d.get("kind") == "opaque"]
    for pi, page in enumerate(doc["pages"], 1):
        for obj in page.get("opaque") or []:
            if keeps and obj.get("vendor") == adapter.name:
                continue
            if any(d.get("page") == pi and d.get("value") == obj
                   for d in known):
                continue
            report.drop(pi, "opaque", obj)
            n += 1
    if n:
        already = any(e.get("capability") == "opaque objects"
                      and e.get("status") == "lost"
                      for e in report.entries)
        if not already:
            report.lost("opaque objects",
                        "%d vendor object(s) kept in the sidecar for "
                        "reach" % n)


def _write_sidecar(path, adapter, report, doc):
    payload = {"version": 1, "adapter": adapter.name,
               "dropped": report.dropped, "document": doc}
    digest = _digest(path)
    if digest:
        payload["source_sha256"] = digest
    side = _sidecar_path(path)
    try:
        with open(side, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, default=str)
    except OSError as exc:
        report.lost("sidecar", "could not write %s: %s"
                    % (os.path.basename(side), exc))
        return
    report.exact("sidecar", "%d dropped item(s) kept in %s"
                 % (len(report.dropped), os.path.basename(side)))


def _restore_sidecar(doc, path, adapter, report):
    side = _sidecar_path(path)
    if not os.path.isfile(side):
        return None
    try:
        with open(side, encoding="utf-8") as f:
            payload = json.load(f)
    except (OSError, ValueError) as exc:
        report.approx("sidecar", "%s is unreadable: %s"
                      % (os.path.basename(side), exc))
        return None
    if not isinstance(payload, dict) or \
            payload.get("adapter") != adapter.name:
        return None
    digest = payload.get("source_sha256")
    if digest and _digest(path) != digest:
        report.approx("sidecar", "the payload was written for a "
                      "different version of %s; not restored"
                      % os.path.basename(path))
        return None
    full = payload.get("document")
    if isinstance(full, dict):
        try:
            full = model.validate(full)
        except model.NoteError as exc:
            report.approx("sidecar", "the full payload is invalid: %s"
                          % exc)
        else:
            full = dict(full)
            conv = dict(full.get("conversion") or {})
            conv["adapter"] = adapter.name
            conv["source"] = os.path.basename(path)
            full["conversion"] = conv
            report = Report(adapter.name)
            report.exact("sidecar", "full document restored from %s; "
                         "the visible file may show less"
                         % os.path.basename(side))
            return full, report
    by_page = {}
    for frag in payload.get("dropped") or []:
        if isinstance(frag, dict):
            by_page.setdefault(frag.get("page"), []).append(frag)
    restored = 0
    for page_no, frags in sorted(by_page.items(),
                                 key=lambda kv: kv[0] or 0):
        if not isinstance(page_no, int) or page_no < 1:
            continue
        if page_no > len(doc["pages"]):
            report.lost("sidecar", "%d fragment(s) for page %d, but "
                        "the target has %d page(s)"
                        % (len(frags), page_no, len(doc["pages"])))
            continue
        restored += roundtrip.restore_page(
            doc["pages"][page_no - 1], {"dropped": frags}, report,
            label=None)
    if restored:
        report.exact("sidecar", "%d dropped item(s) restored from %s"
                     % (restored, os.path.basename(side)))
    return None


def load(path, adapter=None):
    """(document, report) from any supported file."""
    a = by_name(adapter) if adapter else detect(path)
    if a is None:
        hint = _proprietary_hint(path)
        if hint:
            raise model.NoteError(hint)
        raise model.NoteError(
            "unknown note format %r: no adapter claims it. Known "
            "open formats: %s. Every note app exports PDF, which "
            "renders and imports as a page." % (
                os.path.basename(path),
                ", ".join(e for a in _ADAPTERS for e in a.extensions)))
    if "read" not in a.capabilities:
        raise model.NoteError("%s is a %s file, and %s only writes "
                             "that format" % (os.path.basename(path),
                                              a.name, a.name))
    doc, report = a.read(path)
    exact = _restore_sidecar(doc, path, a, report)
    if exact:
        return exact
    return doc, report


def save(doc, path, adapter=None):
    """Write a canonical (validated) document; returns the
    adapter's fidelity report."""
    doc = model.validate(doc)
    a = by_name(adapter) if adapter else detect(path)
    if a is None:
        raise model.NoteError(
            "no adapter writes %r" % os.path.basename(path))
    report = a.write(doc, path)
    if a.name != "reachnotes":
        _record_opaque(doc, a, report)
        if report.needs_sidecar or (report.dropped and
                                    not report.payload_embedded):
            _write_sidecar(path, a, report, doc)
    return report


def capabilities():
    """What each adapter can and cannot do, for the CLI and the
    rulebook's checks."""
    return {a.name: list(a.capabilities) for a in adapters()}
