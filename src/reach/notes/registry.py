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
    None when nothing claims it."""
    ext = os.path.splitext(path)[1].lower()
    for a in adapters():
        if ext in a.extensions:
            return a
    with open(path, "rb") as f:
        head = f.read(4096)
    for a in adapters():
        probe = getattr(a, "detect", None)
        if probe and probe(head, path):
            return a
    return None


def load(path, adapter=None):
    """(document, report) from any supported file."""
    a = by_name(adapter) if adapter else detect(path)
    if a is None:
        raise model.NoteError(
            "unknown note format %r: no adapter claims it"
            % os.path.basename(path))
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
