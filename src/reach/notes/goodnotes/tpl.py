"""The `tpl` container GoodNotes uses for stroke geometry, decoded
and encoded.

A decompressed blob is::

    b"tpl\\0" | u32 length | type signature (ascii) | b"\\0" | values

The signature spells packed little-endian values: `v` u16, `u`/`f`
float32, `A(T)` a u32 count then values, `S(...)` a struct. Paths
are node flags (`0` move, `1` quadratic segment, bit 1 = own
width, bit 2 = trailing floats) plus the point arrays.

Four layouts occur; this module reads all of them and writes the
uniform one (`vuA(v)A(S(uu))A(S(uuuu))`), which every reader
understands and which carries a constant width per stroke.
"""
import struct

UNIFORM_WIDTH_FACTOR = 11.0 / 12.0
QUAD_STEPS = 6
PENCIL_TILT = 1.27
_PENCIL_MIN_ALT = 0.51


class TemplateError(ValueError):
    pass


def _parse_signature(sig, i=0):
    out = []
    while i < len(sig):
        c = sig[i]
        if c in "AS":
            if sig[i + 1:i + 2] != "(":
                raise TemplateError("expected ( after %r in %r"
                                    % (c, sig))
            sub, i = _parse_signature(sig, i + 2)
            out.append((c, sub))
        elif c == ")":
            return out, i + 1
        elif c in "vuf":
            out.append(c)
            i += 1
        else:
            raise TemplateError("unknown type %r in %r" % (c, sig))
    return out, i


def _read(raw, types, off):
    vals = []
    for t in types:
        if isinstance(t, tuple):
            kind, sub = t
            if kind == "S":
                v, off = _read(raw, sub, off)
                vals.append(tuple(v))
            else:
                (n,) = struct.unpack_from("<I", raw, off)
                off += 4
                arr = []
                for _ in range(n):
                    v, off = _read(raw, sub, off)
                    arr.append(v[0] if len(sub) == 1 else tuple(v))
                vals.append(arr)
        elif t == "v":
            vals.append(struct.unpack_from("<H", raw, off)[0])
            off += 2
        elif t in ("u", "f"):
            vals.append(struct.unpack_from("<f", raw, off)[0])
            off += 4
        else:
            raise TemplateError("bad signature element %r" % (t,))
    return vals, off


def read_template(raw):
    if raw[:4] != b"tpl\0":
        raise TemplateError("missing tpl magic")
    end = raw.find(b"\0", 8)
    if end < 0:
        raise TemplateError("unterminated signature")
    sig = raw[8:end].decode("ascii")
    types, _ = _parse_signature(sig)
    vals, _off = _read(raw, types, end + 1)
    return sig, vals


def _quad(p0, c, p1, out):
    # a segment whose control is its own start is a straight line:
    # one point, not six samples of one
    if (abs(c[0] - p0[0]) < 1e-6 and abs(c[1] - p0[1]) < 1e-6
            and abs(c[2] - p0[2]) < 1e-3):
        out.append(p1)
        return
    for i in range(1, QUAD_STEPS + 1):
        t = i / QUAD_STEPS
        a, b, d = (1 - t) ** 2, 2 * (1 - t) * t, t * t
        out.append((a * p0[0] + b * c[0] + d * p1[0],
                    a * p0[1] + b * c[1] + d * p1[1],
                    a * p0[2] + b * c[2] + d * p1[2]))


def _assemble(flags, moves, quads):
    paths, mi, qi = [], 0, 0
    for flag in flags:
        if flag > 7:
            raise TemplateError("unknown node flag %d" % flag)
        if flag & 1 == 0:
            if mi >= len(moves):
                raise TemplateError("more moves than points")
            paths.append([moves[mi]])
            mi += 1
        else:
            if qi >= len(quads) or not paths:
                raise TemplateError("segment without data")
            c, e = quads[qi]
            qi += 1
            _quad(paths[-1][-1], c, e, paths[-1])
    return [p for p in paths if p]


def _pressure(flags, start, seg, default_r=None):
    newer = default_r is not None
    moves, quads = [], []
    si = gi = 0
    for flag in flags:
        extra = bool(flag & 4)
        own = not newer or bool(flag & 2)
        if flag & 1 == 0:
            if newer:
                x, y = start[si:si + 2]
                r = start[si + 2] if own else default_r
            else:
                x, y, r = start[si:si + 3]
            moves.append((x, y, 2.0 * r))
            si += (3 if own else 2) + (1 if extra else 0)
        else:
            if not newer:
                cx, cy, cr, ex, ey, er = seg[gi:gi + 6]
            elif own:
                cx, cy, ex, ey, cr, er = seg[gi:gi + 6]
            else:
                cx, cy, ex, ey = seg[gi:gi + 4]
                cr = er = default_r
            quads.append(((cx, cy, 2.0 * cr), (ex, ey, 2.0 * er)))
            gi += (6 if own else 4) + (3 if extra else 0)
    return _assemble(flags, moves, quads)


def _uniform(vals):
    w = vals[1] * UNIFORM_WIDTH_FACTOR
    moves = [(x, y, w) for x, y in vals[3]]
    quads = [((cx, cy, w), (ex, ey, w)) for cx, cy, ex, ey in vals[4]]
    return _assemble(vals[2], moves, quads)


def _pencil(vals):
    w = vals[1] * UNIFORM_WIDTH_FACTOR
    press = []

    def pt(x, y, _azi, alt, pr):
        if pr > 0:
            press.append(pr)
        import math
        cot = 1.0 / math.tan(min(max(alt, _PENCIL_MIN_ALT),
                                  math.pi / 2))
        return (x, y, w * (1.0 + PENCIL_TILT * (cot * cot - 1 / 3)))
    moves = [pt(*s) for s in vals[3]]
    quads = [(pt(*s[1:6]), pt(*s[6:11])) for s in vals[4]]
    return _assemble(vals[2], moves, quads), (
        sum(press) / len(press) if press else 0.0)


def decode(raw):
    """(subpaths, pencil_pressure): each point (x, y, full width)
    in canvas units. pencil_pressure is 0 for pens."""
    sig, vals = read_template(raw)
    if sig.startswith("vA(v)A(u)A(u)A(v)A(v)A(u)A(u)A(u)A(u)A(v)"):
        return _pressure(vals[1], vals[2], vals[3]), 0.0
    if sig.startswith("vuA(v)A(u)A(u)A(v)A(v)A(u)A(u)A(u)A(u)A(v)"):
        return _pressure(vals[2], vals[3], vals[4],
                         default_r=vals[1]), 0.0
    if sig.startswith("vuA(v)A(S(uu))A(S(uuuu))"):
        return _uniform(vals), 0.0
    if sig.startswith("vuA(v)A(S(uuuuu))A(S(uuuuuuuuuuu))"):
        return _pencil(vals)
    raise TemplateError("unknown stroke layout %r" % sig)


# ------------------------------------------------------------- writing

_UNIFORM_SIG = "vuA(v)A(S(uu))A(S(uuuu))vA(f)"
_PRESSURE_SIG = "vA(v)A(u)A(u)A(v)A(v)A(u)A(u)A(u)A(u)A(v)"


def encode_pressure(points, widths):
    """A `tpl` blob that keeps a width per point (canvas units), in
    the newer pressure layout: every node carries its own half
    width, segments are straight (control = own start)."""
    pts = [(float(x), float(y)) for x, y in points]
    ws = [max(0.05, float(w)) for w in widths]
    if len(pts) < 2 or len(ws) != len(pts):
        return None
    flags = [0] + [1] * (len(pts) - 1)
    body = bytearray()
    body += struct.pack("<H", 1)                 # v
    body += struct.pack("<I", len(flags))
    for f in flags:
        body += struct.pack("<H", f)
    # the starts array holds the move node only: (x, y, half width)
    body += struct.pack("<I", 3)
    body += struct.pack("<fff", pts[0][0], pts[0][1], ws[0] / 2.0)
    body += struct.pack("<I", 6 * (len(pts) - 1))  # segments (floats)
    cur = pts[0]
    for (nxt, wc, we) in zip(pts[1:], ws[:-1], ws[1:]):
        # control point, its radius, end point, its radius
        body += struct.pack("<ffffff", cur[0], cur[1], wc / 2.0,
                            nxt[0], nxt[1], we / 2.0)
        cur = nxt
    for _ in range(7):                 # the signature's other arrays
        body += struct.pack("<I", 0)
    sig = _PRESSURE_SIG.encode("ascii")
    head = b"tpl\0" + struct.pack("<I", 8 + len(sig) + 1 + len(body))
    return head + sig + b"\0" + bytes(body)


def encode_polyline(points, width):
    """A `tpl` blob for one polyline at a constant width (canvas
    units). Each segment is the quadratic whose control is its own
    start point, so the sampled curve is the straight segment."""
    pts = [(float(x), float(y)) for x, y in points]
    if len(pts) < 2:
        return None
    flags = [0] + [1] * (len(pts) - 1)
    starts = [pts[0]]
    quads = []
    cur = pts[0]
    for nxt in pts[1:]:
        quads.append((cur[0], cur[1], nxt[0], nxt[1]))
        cur = nxt
    body = bytearray()
    body += struct.pack("<H", 2)                 # v (native strokes use 2)
    body += struct.pack("<f", float(width))
    body += struct.pack("<I", len(flags))
    for f in flags:
        body += struct.pack("<H", f)
    body += struct.pack("<I", len(starts))
    for x, y in starts:
        body += struct.pack("<ff", x, y)
    body += struct.pack("<I", len(quads))
    for cx, cy, ex, ey in quads:
        body += struct.pack("<ffff", cx, cy, ex, ey)
    # native strokes always end with v=1 and an empty float array
    body += struct.pack("<H", 1)
    body += struct.pack("<I", 0)
    sig = _UNIFORM_SIG.encode("ascii")
    head = b"tpl\0" + struct.pack("<I", 8 + len(sig) + 1 + len(body))
    return head + sig + b"\0" + bytes(body)
