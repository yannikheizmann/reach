"""A small FlatBuffers reader: just enough for the formats reach reads.

FlatBuffers lays out tables with a vtable of field offsets; strings
and vectors are length-prefixed and referenced by forward offsets.
These helpers read fields by index without a schema, which is what
a note format needs when its schema lives in someone else's app.

`flatbuf.build` is the writer side, used by the fixtures we author:
it lays objects out forward (targets after the fields that point at
them), which is all the spec requires.
"""
import struct


def _u32(buf, pos):
    return struct.unpack_from("<I", buf, pos)[0]


def root(buf, pos=0):
    """The position of the root table."""
    return pos + _u32(buf, pos)


def _vtable(buf, table):
    soffset = struct.unpack_from("<i", buf, table)[0]
    return table - soffset


def field(buf, table, index, size, fmt):
    """A scalar field by index, or None."""
    vt = _vtable(buf, table)
    vtsize = struct.unpack_from("<H", buf, vt)[0]
    slot = 4 + 2 * index
    if slot + 2 > vtsize:
        return None
    off = struct.unpack_from("<H", buf, vt + slot)[0]
    if not off:
        return None
    return struct.unpack_from(fmt, buf, table + off)[0]


def raw_field(buf, table, index, size):
    vt = _vtable(buf, table)
    vtsize = struct.unpack_from("<H", buf, vt)[0]
    slot = 4 + 2 * index
    if slot + 2 > vtsize:
        return None
    off = struct.unpack_from("<H", buf, vt + slot)[0]
    if not off:
        return None
    return buf[table + off:table + off + size]


def _target(buf, pos):
    return pos + _u32(buf, pos)


def string(buf, table, index):
    vt = _vtable(buf, table)
    vtsize = struct.unpack_from("<H", buf, vt)[0]
    slot = 4 + 2 * index
    if slot + 2 > vtsize:
        return None
    off = struct.unpack_from("<H", buf, vt + slot)[0]
    if not off:
        return None
    target = _target(buf, table + off)
    n = _u32(buf, target)
    return buf[target + 4:target + 4 + n].decode("utf-8", "replace")


def vector(buf, table, index, elem=1):
    """(start, count) of a vector field, or None."""
    vt = _vtable(buf, table)
    vtsize = struct.unpack_from("<H", buf, vt)[0]
    slot = 4 + 2 * index
    if slot + 2 > vtsize:
        return None
    off = struct.unpack_from("<H", buf, vt + slot)[0]
    if not off:
        return None
    target = _target(buf, table + off)
    n = _u32(buf, target)
    return target + 4, n


def table_at(buf, pos):
    return pos


def vector_tables(buf, table, index):
    got = vector(buf, table, index)
    if not got:
        return []
    start, n = got
    out = []
    for i in range(n):
        p = start + 4 * i
        out.append(_target(buf, p))
    return out


# ------------------------------------------------------------------ build

def _pad(n, align):
    return (align - n % align) % align


class _Obj:
    def __init__(self, kind, slots=None, data=None, refs=None):
        self.kind = kind            # "table" | "vector" | "bytes"
        self.slots = slots or {}    # index -> ("u8"|"u16"|"u32"|"f32"|"ref", value)
        self.data = data or b""
        self.refs = refs or []
        self.pos = 0
        self.size = 0


def build(objects, root_obj):
    """Lay objects out forward and return bytes.

    `objects` is a list in dependency order (a target must come after
    every field that points at it); positions and offsets are filled
    in here. `root_obj` is the first object written as the root.
    """
    ordered = [root_obj] + [o for o in objects if o is not root_obj]
    # sizes
    for o in ordered:
        if o.kind == "table":
            size = 4
            for idx in sorted(o.slots):
                kind, value = o.slots[idx]
                if kind in ("u8",):
                    size += 1
                elif kind in ("u16",):
                    size += _pad(size, 2) + 2
                elif kind in ("u32", "f32", "ref", "s4"):
                    size += _pad(size, 4) + 4
                elif kind == "s8":
                    size += _pad(size, 4) + 8
                elif kind == "s64":
                    size += _pad(size, 4) + 64
            o.size = size + _pad(size, 4)
        elif o.kind == "vector":
            o.size = 4 + 4 * len(o.refs)
        else:
            o.size = 4 + len(o.data)
    # positions: start at 4 for the root uoffset
    pos = 4
    for o in ordered:
        if o.kind == "table":
            vtsize = 4 + 2 * (max(o.slots) + 1 if o.slots else 0)
            pos += _pad(pos, 2)
            vtsize += _pad(vtsize, 2)
            o.vt = pos
            pos += vtsize
            pos += _pad(pos, 4)
            o.pos = pos
            pos += o.size
        else:
            pos += _pad(pos, 4)
            o.pos = pos
            pos += o.size
    buf = bytearray(pos + 8)
    struct.pack_into("<I", buf, 0, root_obj.pos)
    # tables
    for o in ordered:
        if o.kind != "table":
            continue
        nslots = max(o.slots) + 1 if o.slots else 0
        vtsize = 4 + 2 * nslots
        struct.pack_into("<HH", buf, o.vt, vtsize, o.size)
        struct.pack_into("<i", buf, o.pos, o.pos - o.vt)
        off = 4
        for idx in sorted(o.slots):
            kind, value = o.slots[idx]
            if kind == "u8":
                struct.pack_into("<H", buf, o.vt + 4 + 2 * idx, off)
                struct.pack_into("<B", buf, o.pos + off, value)
                off += 1
            else:
                align = 2 if kind == "u16" else 4
                off += _pad(off, align)
                struct.pack_into("<H", buf, o.vt + 4 + 2 * idx, off)
                if kind == "s4":
                    buf[o.pos + off:o.pos + off + 4] = value
                elif kind == "s8":
                    buf[o.pos + off:o.pos + off + 8] = value
                elif kind == "s64":
                    buf[o.pos + off:o.pos + off + 64] = value
                elif kind == "u16":
                    struct.pack_into("<H", buf, o.pos + off, value)
                elif kind == "u32":
                    struct.pack_into("<I", buf, o.pos + off, value)
                elif kind == "f32":
                    struct.pack_into("<f", buf, o.pos + off, value)
                else:
                    target = value
                    struct.pack_into("<I", buf, o.pos + off,
                                     target.pos - (o.pos + off))
                off += 64 if kind == "s64" else align
    for o in ordered:
        if o.kind == "vector":
            buf[o.pos:o.pos + 4] = struct.pack("<I", len(o.refs))
            for i, target in enumerate(o.refs):
                at = o.pos + 4 + 4 * i
                struct.pack_into("<I", buf, at, target.pos - at)
        elif o.kind == "bytes":
            buf[o.pos:o.pos + 4] = struct.pack("<I", len(o.data))
            buf[o.pos + 4:o.pos + 4 + len(o.data)] = o.data
    return bytes(buf)


def table_obj(**slots):
    return _Obj("table", slots={int(k.lstrip("f")): v
                                for k, v in slots.items()})


def vector_obj(refs):
    return _Obj("vector", refs=list(refs))


def bytes_obj(data):
    return _Obj("bytes", data=data)
