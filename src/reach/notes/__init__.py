"""reach notes: the canonical document and its adapters.

`.reachnotes` is the interchange format: one JSON document, a
list of pages with a background and ink elements. Adapters read
vendor files into it and write it back out, each with a fidelity
report. The mapping rulebook is docs/notes-adapters.md.
"""
from . import model, fidelity, registry  # noqa: F401
from . import (adapters, excalidraw_adapter, goodnotes,  # noqa: F401
                boox_adapter, enex_adapter,
                jsoncanvas_adapter,
                markdown_adapter,
                nebo_adapter, noteful_adapter, notability_adapter, notion_adapter,
                ntb_adapter,
                onenote_adapter,
                pencilkit_adapter,
                remarkable_adapter,
                sdocx_adapter,
                supernote_adapter,
                svg_adapter,
                pdf_adapter, xournal_adapter)  # noqa: F401
from .fidelity import Report  # noqa: F401
from .model import NoteError, new_document, validate  # noqa: F401
from .registry import adapters as all_adapters  # noqa: F401
from .registry import load, save, capabilities  # noqa: F401

__all__ = ["model", "fidelity", "registry", "Report", "NoteError",
           "new_document", "validate", "all_adapters", "load",
           "save", "capabilities"]
