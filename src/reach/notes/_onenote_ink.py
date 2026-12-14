"""OneNote ink: the InkContainer graph and its stroke path codec.

OneNote stores pen strokes as an object graph rather than an ISF
stream. An ``InkContainer`` carries an offset from its parent in
half-inch increments and an optional ``InkScalingX/Y`` pair; it points
at an ``InkDataNode`` whose ``InkStrokes`` array names ``InkStrokeNode``
objects. Each stroke has an ``InkPath`` byte string and a
``StrokeProperties`` object with the page-space dimensions (the X, Y and
pressure GUIDs), colour, width, pen tip, raster operation and
transparency.

The path codec reuses the ISF multibyte integer encoding: a signed
count followed by signed values. Values are first-order deltas, stored
dimension-major (all X, then all Y, then pressure). Coordinates are
HIMETRIC (0.01 mm), so they convert to points by 72/2540; container
offsets are half-inches and convert by 36.

The object model facts come from the public MS-ONE documentation and
the openly documented ink extension used by onenote.rs and inkterop.
This module only decodes; the revision store writer is separate.
"""
import struct
import uuid

HIMETRIC_TO_PT = 72.0 / 2540.0
HALF_INCH_TO_PT = 36.0

X_GUID = uuid.UUID("598a6a8f-52c0-4ba0-93af-af357411a561")
Y_GUID = uuid.UUID("b53f9f75-04e0-4498-a7ee-c30dbb5a9011")
PRESSURE_GUID = uuid.UUID("7307502d-f9f4-4e18-b3f2-2ce1b1a3610c")

DEFAULT_WIDTH_HIMETRIC = 53.0
RASTER_OP_MASK_PEN = 9


# ---------------------------------------------------------------- multibyte

def read_uint(data, pos):
    """An ISF multibyte uint: 7-bit little-endian groups."""
    value = shift = 0
    while True:
        if pos >= len(data):
            raise ValueError("multibyte past end of data")
        byte = data[pos]
        pos += 1
        value |= (byte & 0x7F) << shift
        if not byte & 0x80:
            return value, pos
        shift += 7
        if shift > 63:
            raise ValueError("multibyte too long")


def read_sint(data, pos):
    """A signed ISF multibyte: sign-flipped, not zigzag."""
    raw, pos = read_uint(data, pos)
    value = raw >> 1
    return (-value if raw & 1 else value), pos


def decode_signed(data):
    """Decode a counted multibyte stream into its signed values."""
    count, pos = read_sint(data, 0)
    values = []
    for _ in range(abs(count)):
        value, pos = read_sint(data, pos)
        values.append(value)
    return values


# -------------------------------------------------------------- properties

def _float32(value, default=0.0):
    if value is None:
        return default
    if isinstance(value, bytes) and len(value) >= 4:
        return struct.unpack_from("<f", value)[0]
    if isinstance(value, (int, float)):
        return float(value)
    return default


def _uint(value, default=0):
    if value is None:
        return default
    if isinstance(value, bytes):
        return int.from_bytes(value, "little")
    if isinstance(value, (int, float)):
        return int(value)
    return default


def _refs(value):
    """Object references formatted by the parser as ``<ExtendedGUID>``."""
    if isinstance(value, list):
        return [str(item) for item in value
                if str(item).startswith("<ExtendedGUID>")]
    if isinstance(value, str) and value.startswith("<ExtendedGUID>"):
        return [value]
    return []


def parse_dimensions(data):
    """The 32-byte dimension records: GUID, lower, upper, unit, resolution."""
    if not isinstance(data, bytes):
        return []
    entries = []
    for offset in range(0, len(data) - 31, 32):
        guid = uuid.UUID(bytes_le=data[offset:offset + 16])
        lower, upper, _unit, resolution = struct.unpack_from(
            "<iiIf", data, offset + 16)
        entries.append((guid, lower, upper, resolution or 1.0))
    return entries


def _color(value):
    """COLORREF 0x00BBGGRR to a canonical colour."""
    value = _uint(value) & 0xFFFFFF
    return "#%02x%02x%02x" % (value & 0xFF, (value >> 8) & 0xFF,
                              (value >> 16) & 0xFF)


# ------------------------------------------------------------------- strokes

def _dimension_arrays(values, dimensions):
    per = len(values) // len(dimensions) if dimensions else 0
    if per < 2:
        return {}
    arrays = {}
    for index, entry in enumerate(dimensions):
        chunk = values[index * per:(index + 1) * per]
        running = 0
        absolute = []
        for delta in chunk:
            running += delta
            absolute.append(running)
        arrays[entry[0]] = absolute
    return arrays


def _stroke_element(stroke, properties, offset_x, offset_y, scale_x,
                    scale_y, number):
    path = stroke.get("InkPath")
    if not isinstance(path, bytes) or len(path) < 2:
        return None
    values = decode_signed(path)
    dimensions = parse_dimensions(properties.get("InkDimensions"))
    arrays = _dimension_arrays(values, dimensions)
    if X_GUID not in arrays or Y_GUID not in arrays:
        return None
    xs = arrays[X_GUID]
    ys = arrays[Y_GUID]
    points = [[round(offset_x + x * scale_x * HIMETRIC_TO_PT, 2),
               round(offset_y + y * scale_y * HIMETRIC_TO_PT, 2)]
              for x, y in zip(xs, ys)]
    if not points:
        return None
    width = _float32(properties.get("InkWidth"),
                     _float32(properties.get("InkHeight"),
                              DEFAULT_WIDTH_HIMETRIC))
    if width <= 0:
        width = DEFAULT_WIDTH_HIMETRIC
    transparency = max(0, min(255, _uint(
        properties.get("InkTransparency"), 0)))
    opacity = max(0, min(100, round((255 - transparency) / 255 * 100)))
    raster = _uint(properties.get("InkRasterOperation"), 0)
    element = {
        "id": "onenote-ink-%d" % number,
        "type": "freedraw", "x": 0, "y": 0, "width": 0,
        "height": 0, "angle": 0,
        "strokeColor": _color(properties.get("InkColor")),
        "backgroundColor": "transparent",
        "strokeWidth": max(0.5, round(width * HIMETRIC_TO_PT, 3)),
        "opacity": opacity, "points": points,
        "pen": {"kind": "highlighter" if raster == RASTER_OP_MASK_PEN
                else "pen",
                "highlighter": raster == RASTER_OP_MASK_PEN,
                "tip": "square" if _uint(
                    properties.get("InkPenTip")) == 1 else "round"},
    }
    pressure_arrays = arrays.get(PRESSURE_GUID)
    limits = {entry[0]: (entry[1], entry[2])
              for entry in dimensions}
    if pressure_arrays:
        lower, upper = limits.get(PRESSURE_GUID, (0, 1023))
        span = upper - lower
        if span > 0:
            element["pressures"] = [
                round(min(1.0, max(0.0, (value - lower) / span)), 3)
                for value in pressure_arrays]
    return element


# ------------------------------------------------------------- graph walking

def _roots(objects, container_ids):
    """Containers not nested inside another container on the same page."""
    nested = set()
    for identity in container_ids:
        props = objects.get(identity, {}).get("props") or {}
        for key in ("ContentChildNodesOfInkContainer",
                    "ContentChildNodes"):
            nested.update(_refs(props.get(key)))
    return [identity for identity in container_ids if identity not in nested]


def elements(objects, container_ids, page_number, start=1):
    """Canonical freedraw elements for the page's ink containers.

    ``objects`` maps an identity to ``{"type": ..., "props": ...}`` with
    raw property values. Returns ``(elements, stats)``; stats counts the
    strokes read and the containers that had no readable path.
    """
    ordered = list(dict.fromkeys(container_ids))
    out = []
    state = {"strokes": 0, "empty": 0, "number": start}

    def walk(identity, base_x, base_y, depth, visited):
        if depth > 16 or identity in visited:
            return
        visited = visited | {identity}
        obj = objects.get(identity)
        if not obj or obj.get("type") != "jcidInkContainer":
            return
        props = obj.get("props") or {}
        offset_x = base_x + _float32(
            props.get("OffsetFromParentHoriz")) * HALF_INCH_TO_PT
        offset_y = base_y + _float32(
            props.get("OffsetFromParentVert")) * HALF_INCH_TO_PT
        scale_x = _float32(props.get("InkScalingX"), 1.0) or 1.0
        scale_y = _float32(props.get("InkScalingY"), 1.0) or 1.0
        data_ids = _refs(props.get("InkData"))
        if data_ids:
            data = objects.get(data_ids[0], {})
            strokes = _refs((data.get("props") or {}).get("InkStrokes"))
            if not strokes:
                state["empty"] += 1
            for stroke_id in strokes:
                stroke = objects.get(stroke_id, {})
                stroke_props = stroke.get("props") or {}
                property_ids = _refs(
                    stroke_props.get("InkStrokeProperties"))
                properties = objects.get(
                    property_ids[0], {}).get("props") if property_ids else {}
                element = _stroke_element(
                    stroke_props, properties or {}, offset_x, offset_y,
                    scale_x, scale_y, state["number"])
                if element is None:
                    state["empty"] += 1
                    continue
                state["number"] += 1
                state["strokes"] += 1
                out.append(element)
        for child in _refs(props.get("ContentChildNodesOfInkContainer")):
            walk(child, offset_x, offset_y, depth + 1, visited)

    for identity in _roots(objects, ordered):
        walk(identity, 0.0, 0.0, 0, frozenset())
    return out, state
