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
import os

from . import model


class Adapter:
    name = None
    extensions = ()
    capabilities = ()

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
    ".ntb": "Notability",
    ".one": "Microsoft OneNote",
    ".rm": "reMarkable",
    ".notability": "Notability",
    ".sdoc": "Samsung Notes",
    ".sdocx": "Samsung Notes",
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
    return a.read(path)


def save(doc, path, adapter=None):
    """Write a canonical (validated) document; returns the
    adapter's fidelity report."""
    doc = model.validate(doc)
    a = by_name(adapter) if adapter else detect(path)
    if a is None:
        raise model.NoteError(
            "no adapter writes %r" % os.path.basename(path))
    return a.write(doc, path)


def capabilities():
    """What each adapter can and cannot do, for the CLI and the
    rulebook's checks."""
    return {a.name: list(a.capabilities) for a in adapters()}
