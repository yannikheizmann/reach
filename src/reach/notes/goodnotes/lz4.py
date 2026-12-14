"""Apple's libcompression LZ4 frame (the `bv41` format), decoded
and encoded with the standard library.

A frame is a sequence of chunks:
    bv41 + u32 raw_size + u32 data_size + LZ4 block
    bv4- + u32 raw_size + raw bytes
    bv4$ end marker

The writer emits compressed (`bv41`) chunks, matching a native export.
The block is literal-only, so no bytes are saved, but the frame shape,
the two length words and the absence of an end marker are the ones the
app writes and reads.
"""
import struct

MAGIC_COMPRESSED = b"bv41"
MAGIC_RAW = b"bv4-"
MAGIC_END = b"bv4$"


def block_decompress(src, expected=None):
    """One standard LZ4 block (no frame)."""
    out = bytearray()
    i, n = 0, len(src)
    while i < n:
        token = src[i]
        i += 1
        lit = token >> 4
        if lit == 15:
            while True:
                b = src[i]
                i += 1
                lit += b
                if b != 0xFF:
                    break
        out += src[i:i + lit]
        i += lit
        if i >= n:
            break
        offset = src[i] | (src[i + 1] << 8)
        i += 2
        if offset == 0:
            raise ValueError("lz4 match offset 0")
        ml = token & 0x0F
        if ml == 15:
            while True:
                b = src[i]
                i += 1
                ml += b
                if b != 0xFF:
                    break
        ml += 4
        start = len(out) - offset
        for j in range(ml):
            out.append(out[start + j])
    if expected is not None and len(out) != expected:
        raise ValueError("lz4 size mismatch: %d != %d"
                         % (len(out), expected))
    return bytes(out)


def decompress(blob):
    """A whole Apple frame to its payload."""
    out = bytearray()
    i, n = 0, len(blob)
    while i < n:
        magic = blob[i:i + 4]
        if magic == MAGIC_COMPRESSED:
            dsize, csize = struct.unpack_from("<II", blob, i + 4)
            i += 12
            out += block_decompress(blob[i:i + csize], dsize)
            i += csize
        elif magic == MAGIC_RAW:
            (dsize,) = struct.unpack_from("<I", blob, i + 4)
            i += 8
            out += blob[i:i + dsize]
            i += dsize
        elif magic == MAGIC_END:
            break
        else:
            raise ValueError("unexpected Apple-LZ4 chunk %r" % magic)
    return bytes(out)


def block_compress_literal(payload):
    """One valid LZ4 block holding the payload as literals only."""
    n = len(payload)
    out = bytearray()
    out.append(min(n, 15) << 4)
    if n >= 15:
        extra = n - 15
        while extra >= 255:
            out.append(255)
            extra -= 255
        out.append(extra)
    out += payload
    return bytes(out)


def compress(payload):
    """A native-shaped Apple frame: one compressed chunk, no end marker.
    The block is literals only, so nothing is lost and the frame is the
    same shape the app itself writes."""
    block = block_compress_literal(payload)
    return (MAGIC_COMPRESSED + struct.pack("<II", len(payload), len(block))
            + block)


def is_framed(blob):
    return blob[:4] in (MAGIC_COMPRESSED, MAGIC_RAW)
