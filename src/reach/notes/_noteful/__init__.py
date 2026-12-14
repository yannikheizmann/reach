"""Vendored Noteful container, TLV and ink codec.

Adapted from the MIT-licensed `openninoor/noteful-mcp` project
(`tlv.py`, `container.py`, `ink.py`). The format documentation is in
that project's `docs/FORMAT.md`; the license is beside this file.
"""
from .container import Container
from .tlv import Field, Record, parse_record, serialize_record

__all__ = ["Container", "Field", "Record", "parse_record",
           "serialize_record"]
