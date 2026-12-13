"""Protocol Buffers wire format, read and written, standard library
only. GoodNotes publishes no schema, so the files are read as the
self-describing wire format: field number, wire type, value.

Read side is tolerant (a truncated field ends the message, group
markers are skipped). Write side covers the two types the writer
needs: varint and length-delimited.
"""
import struct


class WireError(ValueError):
    """A malformed message."""


def read_varint(data, i):
    result = 0
    shift = 0
    while True:
        if i >= len(data):
            raise WireError("truncated varint")
        b = data[i]
        i += 1
        result |= (b & 0x7F) << shift
        if not (b & 0x80):
            return result, i
        shift += 7


def iter_fields(data, tolerant=True):
    """Yield (field, wire_type, value). value is an int for varints,
    bytes for length-delimited, float for fixed 32/64."""
    i, n = 0, len(data)
    while i < n:
        try:
            key, i = read_varint(data, i)
        except WireError:
            if tolerant:
                return
            raise
        field, wt = key >> 3, key & 7
        if wt == 0:
            try:
                val, i = read_varint(data, i)
            except WireError:
                if tolerant:
                    return
                raise
            yield field, wt, val
        elif wt == 2:
            try:
                ln, i = read_varint(data, i)
            except WireError:
                if tolerant:
                    return
                raise
            if i + ln > n:
                if tolerant:
                    return
                raise WireError("truncated length-delimited field")
            yield field, wt, data[i:i + ln]
            i += ln
        elif wt == 5:
            if i + 4 > n:
                if tolerant:
                    return
                raise WireError("truncated fixed32")
            yield field, wt, struct.unpack_from("<f", data, i)[0]
            i += 4
        elif wt == 1:
            if i + 8 > n:
                if tolerant:
                    return
                raise WireError("truncated fixed64")
            yield field, wt, struct.unpack_from("<d", data, i)[0]
            i += 8
        elif wt in (3, 4):      # group start/end markers carry nothing
            yield field, wt, None
        else:
            if tolerant:
                return
            raise WireError("unknown wire type %d" % wt)


def parse(data, tolerant=True):
    """{field: [values]} of one message."""
    out = {}
    for f, _wt, v in iter_fields(data, tolerant):
        out.setdefault(f, []).append(v)
    return out


def first(data, field_no):
    for f, _wt, v in iter_fields(data):
        if f == field_no:
            return v
    return None


def records(data):
    """A stream of <varint length><message> records."""
    out = []
    i, n = 0, len(data)
    while i < n:
        ln, i = read_varint(data, i)
        if i + ln > n:
            break
        out.append(data[i:i + ln])
        i += ln
    return out


# ------------------------------------------------------------- writing


def varint(value):
    out = bytearray()
    v = int(value)
    while True:
        b = v & 0x7F
        v >>= 7
        if v:
            out.append(b | 0x80)
        else:
            out.append(b)
            return bytes(out)


def field_varint(no, value):
    return varint((no << 3) | 0) + varint(value)


def field_bytes(no, value):
    if isinstance(value, str):
        value = value.encode("utf-8")
    return varint((no << 3) | 2) + varint(len(value)) + bytes(value)


def field_float(no, value):
    return varint((no << 3) | 5) + struct.pack("<f", float(value))


def field_double(no, value):
    return varint((no << 3) | 1) + struct.pack("<d", float(value))
