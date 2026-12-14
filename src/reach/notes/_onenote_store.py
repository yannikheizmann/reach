"""A small MS-ONESTORE section builder for reach-authored `.one` files.

It writes one object space as a single root FileNodeListFragment: a
GlobalIdTable entry for the section's GUID followed by
ObjectDeclaration2RefCountFND records whose property sets follow the
fragment. That is enough for the public parsers used by reach and for
the reader in `onenote_adapter.py`, and it keeps the visible text, ink
and file objects explicit instead of hiding them in a blob.

It is deliberately not a full OneNote revision store. A section
written by OneNote also carries transaction-log, revision-manifest and
object-group structures. reach's writer emits the object-space subset
and embeds the canonical document as a payload, so a reach round trip
is lossless; opening the file in the OneNote application is not
claimed without an app-accepted sample round trip.

Values:
  - ``Data(bytes)`` is a length-prefixed property payload (type 7).
  - ``Ref(n)`` and ``Refs([n, ...])`` are CompactID references.
  - ``float`` packs as a little-endian float32.
  - ``int`` packs at the property id's width (u8/u16/u32/u64).
  - ``bytes`` packs verbatim (u32/u64/float payloads).
"""
import struct
import uuid

from ._pyonenote.Header import Header

SECTION_GUID = uuid.UUID("{7B5C52E4-D88C-4DA7-AEB1-5378D02996D3}")
FILE_FORMAT_GUID = uuid.UUID("{109ADD3F-911B-49F5-A5D0-1791EDC8AED8}")

FRAGMENT_MAGIC = 0xA4567AB1F5F7F4C4
FRAGMENT_FOOTER = 0x8BC215C38233BA4B
NIL64 = struct.pack("<QI", 0xFFFFFFFFFFFFFFFF, 0)
NIL32 = struct.pack("<II", 0xFFFFFFFF, 0)


class Data:
    """A property payload with a four-byte length prefix."""

    __slots__ = ("value",)

    def __init__(self, value):
        self.value = bytes(value)


class Ref:
    __slots__ = ("n", "guid_index")

    def __init__(self, n, guid_index=0):
        self.n = int(n)
        self.guid_index = int(guid_index)


class Refs:
    __slots__ = ("items",)

    def __init__(self, items):
        self.items = [item if isinstance(item, Ref) else Ref(item)
                      for item in items]


def _compact_id(value):
    if not isinstance(value, Ref):
        value = Ref(value)
    return struct.pack("<I", (value.n & 0xFF) |
                       ((value.guid_index & 0xFFFFFF) << 8))


def _node_header(file_node_id, size, stp_format=0, cb_format=0,
                 base_type=0):
    value = ((file_node_id & 0x3FF) | ((size & 0x1FFF) << 10) |
             ((stp_format & 3) << 23) | ((cb_format & 3) << 25) |
             ((base_type & 0xF) << 27))
    return struct.pack("<I", value)


def _property_set(properties):
    """An ObjectSpaceObjectPropSet.

    Object references live in the OID stream, in property order; a type
    8/9 property only contributes its count (for an array) to the
    property values. The OSID and context streams are absent.
    """
    references = []
    for property_id, value in properties:
        kind = (property_id >> 26) & 0x1F
        if kind == 8:
            references.append(value)
        elif kind == 9:
            items = value.items if isinstance(value, Refs) else value
            references.extend(items)
    out = bytearray(struct.pack("<I", (len(references) & 0xFFFFFF) |
                                (1 << 31)))
    for item in references:
        out += _compact_id(item)
    out += struct.pack("<H", len(properties))
    for property_id, value in properties:
        kind = (property_id >> 26) & 0x1F
        if kind == 2 and value:
            property_id |= 0x80000000
        out += struct.pack("<I", property_id)
    for property_id, value in properties:
        kind = (property_id >> 26) & 0x1F
        if kind in (1, 2):
            continue
        if kind in (8, 9):
            if kind == 9:
                items = value.items if isinstance(value, Refs) else value
                out += struct.pack("<I", len(items))
            continue
        if kind == 7:
            data = value.value if isinstance(value, Data) else bytes(value)
            out += struct.pack("<I", len(data)) + data
            continue
        if isinstance(value, float):
            out += struct.pack("<f", value)
            continue
        if isinstance(value, int):
            width = {3: 1, 4: 2, 5: 4, 6: 8}.get(kind)
            if width is None:
                raise ValueError("property 0x%x has no integer width"
                                 % property_id)
            out += int(value).to_bytes(width, "little", signed=False)
            continue
        out += bytes(value)
    return bytes(out)


class Section:
    """Build one section from named objects, then write the `.one` bytes.

    A CompactID's object index is one byte, so each global id holds at
    most 255 objects. ``namespace()`` opens another global id when a
    document needs more; references then pass the namespace explicitly.
    """

    def __init__(self, guid=None):
        self.guids = [guid or uuid.uuid4()]
        self.objects = []
        self._next = [1]

    @property
    def guid(self):
        return self.guids[0]

    def namespace(self):
        self.guids.append(uuid.uuid4())
        self._next.append(1)
        return len(self.guids) - 1

    def ref(self, n, namespace=0):
        return Ref(n, namespace)

    def add(self, jcid, properties=None, namespace=0):
        while namespace >= len(self.guids):
            self.namespace()
        n = self._next[namespace]
        if n > 255:
            raise ValueError("namespace %d is full; open a new one"
                             % namespace)
        self._next[namespace] += 1
        self.objects.append((namespace, n, int(jcid),
                             list(properties or [])))
        return n

    def _build(self):
        property_sets = [_property_set(props)
                         for _ns, _n, _jcid, props in self.objects]
        guid_nodes = b"".join(
            _node_header(0x024, 24) + struct.pack("<I", index) +
            guid.bytes_le
            for index, guid in enumerate(self.guids))
        declaration_size = 4 + 12 + 9 + 1
        fragment_size = (16 + len(guid_nodes) +
                         declaration_size * len(self.objects) + 20)
        cursor = 1024 + fragment_size
        offsets = []
        for payload in property_sets:
            offsets.append((cursor, len(payload)))
            cursor += len(payload)
        declarations = bytearray()
        for (namespace, n, jcid, _props), (stp, cb) in zip(
                self.objects, offsets):
            body = (_compact_id(Ref(n, namespace)) +
                    struct.pack("<I", jcid) + b"\x00" + b"\x01")
            declarations += (
                _node_header(0x0A4, declaration_size, 0, 0, 1) +
                struct.pack("<QI", stp, cb) + body)
        fragment = (
            struct.pack("<QII", FRAGMENT_MAGIC, 1, 1) + guid_nodes +
            bytes(declarations) + NIL64 +
            struct.pack("<Q", FRAGMENT_FOOTER))
        total = 1024 + len(fragment) + sum(len(p) for p in property_sets)
        header = self._header(1024, len(fragment), total)
        return header + fragment + b"".join(property_sets)

    def bytes(self):
        return self._build()

    def write(self, path):
        with open(path, "wb") as f:
            f.write(self._build())

    @staticmethod
    def _header(root_stp, root_cb, total):
        fields = [
            SECTION_GUID.bytes_le, uuid.uuid4().bytes_le, b"\0" * 16,
            FILE_FORMAT_GUID.bytes_le, 42, 42, 42, 42, NIL32, NIL32,
            0, 0, 0, NIL32, 0, 0, 0, 0, 0, b"\0" * 16, 0,
            NIL64, NIL64, struct.pack("<QI", root_stp, root_cb), NIL64,
            total, 0, uuid.uuid4().bytes_le, 0, b"\0" * 16, 0,
            NIL64, NIL64, 0, 0, 0, 0, b"\0" * 728]
        return struct.pack(Header.HEADER_FORMAT, *fields)


class ObjectWriter:
    """Add objects to one namespace, opening another at 255 objects."""

    def __init__(self, section, namespace=0):
        self.section = section
        self.namespace = namespace

    def add(self, jcid, properties=None):
        try:
            n = self.section.add(jcid, properties, self.namespace)
        except ValueError:
            self.namespace = self.section.namespace()
            n = self.section.add(jcid, properties, self.namespace)
        return Ref(n, self.namespace)
