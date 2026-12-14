"""Apple's libcompression LZ4 frame (the `bv41` format), decoded
and encoded with the standard library.

A frame is a sequence of chunks:
    bv41 + u32 raw_size + u32 data_size + LZ4 block
    bv4- + u32 raw_size + raw bytes
    bv4$ end marker

Apple's decoder requires the end marker, even for a single chunk.
The reader also accepts older reach frames without it.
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


def block_compress(payload):
    """One standard LZ4 block, greedy hash matching. The output is
    smaller than the payload for real stroke data, the way a native
    frame is, and decodes with any LZ4 block decoder."""
    n = len(payload)
    out = bytearray()
    table = {}
    i = anchor = 0

    def literals(start, end):
        lit = end - start
        out.append((min(lit, 15) << 4))
        if lit >= 15:
            rem = lit - 15
            while rem >= 255:
                out.append(255)
                rem -= 255
            out.append(rem)
        out.extend(payload[start:end])

    # LZ4 leaves five final literals and starts the last match at
    # least twelve bytes before the end of the block.
    while i + 12 <= n:
        key = payload[i:i + 4]
        ref = table.get(key)
        table[key] = i
        if ref is not None and 0 < i - ref <= 65535:
            m = i
            r = ref
            while m < n - 5 and payload[m] == payload[r]:
                m += 1
                r += 1
            ml = m - i
            if ml >= 4:
                lit = i - anchor
                ml_code = ml - 4
                out.append((min(lit, 15) << 4) | min(ml_code, 15))
                if lit >= 15:
                    rem = lit - 15
                    while rem >= 255:
                        out.append(255)
                        rem -= 255
                    out.append(rem)
                out.extend(payload[anchor:i])
                off = i - ref
                out.append(off & 0xFF)
                out.append((off >> 8) & 0xFF)
                if ml_code >= 15:
                    rem = ml_code - 15
                    while rem >= 255:
                        out.append(255)
                        rem -= 255
                    out.append(rem)
                i = m
                anchor = m
                continue
        i += 1

    literals(anchor, n)
    return bytes(out)


def compress(payload):
    """Encode an Apple LZ4 stream, retaining raw chunks when smaller."""
    chunks = []
    for offset in range(0, len(payload), 65536):
        chunk = payload[offset:offset + 65536]
        block = block_compress(chunk)
        if len(block) + 4 < len(chunk):
            chunks.append(MAGIC_COMPRESSED
                          + struct.pack("<II", len(chunk), len(block))
                          + block)
        else:
            chunks.append(MAGIC_RAW + struct.pack("<I", len(chunk)) + chunk)
    return b"".join(chunks) + MAGIC_END


def is_framed(blob):
    return blob[:4] in (MAGIC_COMPRESSED, MAGIC_RAW)
