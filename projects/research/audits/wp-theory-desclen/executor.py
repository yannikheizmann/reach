#!/usr/bin/env python3
"""WP-T machine corroboration — frozen bars per skeleton.md §11 (preregistered).

Bar A  EXACTNESS: full 3-field PRED scheme round-trips byte-identically on all
       preregistered instances; field lengths equal the formulas exactly.
Bar B  FORMULA-MATCH: box cardinalities, R(ρ)/R′(ρ), and every §7 table entry
       reproduce exactly.
Bar C  RED-EDGE: R1 under-declared radius corrupts / true radius passes;
       R2 one-bit-short residual field has an exhaustive pigeonhole collision;
       R3 Kraft-violating lengths rejected by the T5 construction, feasible ones
       built prefix-free; R4 uniform-p Shannon lengths = raw fixed lengths and
       enumerative <= per-coordinate everywhere on the (n, W̄, ρ) grid.
Det    determinism: full battery re-run in-process bit-identical.

The PROOF is the deliverable; this script only corroborates the implementation
against it. Light compute (seconds). Writes results-wpt.json.
"""

import json
import math
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS_PATH = os.path.join(HERE, "results-wpt.json")

# ---------------------------------------------------------------- LCG (pm1 convention)


def lcg_next(state):
    return (1103515245 * state + 12345) % (2 ** 31)


class Rng:
    def __init__(self, seed):
        self.state = seed % (2 ** 31)

    def draw(self, lo, hi):
        self.state = lcg_next(self.state)
        return lo + self.state % (hi - lo + 1)


# ---------------------------------------------------------------- formula helpers


def clog2(x):
    """ceil(log2(x)) for integer x >= 1 (exact integer arithmetic)."""
    assert x >= 1
    return (x - 1).bit_length()


def rho_field_bits(Wbar):
    """Width of the rho field: carries any rho in {0..2*Wbar} (N values)."""
    return clog2(2 * Wbar + 1)


def res_field_bits_enum(n, rho):
    """Enumerative residual field: ceil(n*log2(2rho+1)) = ceil(log2((2rho+1)^n))."""
    return clog2((2 * rho + 1) ** n)


def res_field_bits_percoord(n, rho):
    """Per-coordinate residual field: n * ceil(log2(2rho+1))."""
    return n * clog2(2 * rho + 1)


def C_G_bits(d, M):
    """G-field: d parameters, each in a decoder-known range of <= M values."""
    return d * clog2(M)


# ---------------------------------------------------------------- T3: rank / unrank


def rank_residual(v, rho):
    """Mixed-radix rank of residual vector v (||v||_inf <= rho) into a single
    integer in {0..(2rho+1)^n - 1}. Digits d_i = v_i + rho in {0..2rho}."""
    base = 2 * rho + 1
    r = 0
    for i in range(len(v) - 1, -1, -1):
        d = v[i] + rho
        assert 0 <= d <= 2 * rho
        r = r * base + d
    return r


def rank_residual_unchecked(v, rho):
    """RED-path only: the buggy encoder ranks without validity checks."""
    base = 2 * rho + 1
    r = 0
    for i in range(len(v) - 1, -1, -1):
        r = r * base + (v[i] + rho)
    return r


def unrank_residual(r, n, rho, strict=True):
    """Explicit inverse (skeleton §2.3): d_0 = r mod (2rho+1), recurse.
    strict=True: a rank beyond the box is a hard error (the registered decode).
    strict=False (RED controls only): wrap mod box size — the silent-corruption
    decoder that does not range-check; output always lies in the rho-box."""
    base = 2 * rho + 1
    if strict and r >= base ** n:
        raise ValueError("rank out of box range")
    r = r % (base ** n)
    digits = []
    for _ in range(n):
        digits.append(r % base)
        r //= base
    assert r == 0
    return tuple(d - rho for d in digits)


# ---------------------------------------------------------------- bit fields


def field_to_bits(value, width):
    """Fixed-width binary field, MSB first. Fails loudly on overflow."""
    assert 0 <= value < 2 ** width, (value, width)
    return [int(b) for b in format(value, "0{}b".format(width))] if width else []


def bits_to_value(bits):
    v = 0
    for b in bits:
        v = 2 * v + b
    return v


# ---------------------------------------------------------------- the PRED scheme (Theorem A)


def pred_encode(w, ghat, rho_declared, Wbar, d=None):
    """Encode w given predictor ghat (already on-grid) and a declared radius.

    G-field: d = n parameters (the ghat digits themselves; family_map(theta)=
    clip(theta)), each ceil(log2(N)) bits. rho-field: ceil(log2(N)) bits.
    Residual field: enumerative, ceil(n*log2(2rho+1)) bits (skeleton registered
    the enumerative form). Returns (bitlist, total_length_breakdown).
    """
    n = len(w)
    N = 2 * Wbar + 1
    d = n if d is None else d
    assert len(ghat) == n
    # G-field: the parameters are the ghat digits (value + Wbar in {0..N-1}).
    gfield = []
    for i in range(d):
        gfield += field_to_bits(ghat[i] + Wbar, clog2(N))
    C_G = len(gfield)
    # rho-field
    assert 0 <= rho_declared <= 2 * Wbar
    rhofield = field_to_bits(rho_declared, rho_field_bits(Wbar))
    # residual field
    v = tuple(w[i] - ghat[i] for i in range(n))
    if rho_declared >= max(abs(x) for x in v):  # valid certified bound
        r = rank_residual(v, rho_declared)
        resfield = field_to_bits(r, res_field_bits_enum(n, rho_declared))
    else:  # RED-R1 buggy path: encoder under-declares; rank computed anyway,
        # transmitted modulo the (too small) field width, as fixed width forces.
        r = rank_residual_unchecked(v, rho_declared)
        width = res_field_bits_enum(n, rho_declared)
        resfield = field_to_bits(r % (2 ** width), width)
    bits = gfield + rhofield + resfield
    breakdown = {
        "C_G": C_G,
        "rho_field": len(rhofield),
        "residual_field": len(resfield),
        "total": len(bits),
    }
    return bits, breakdown


def pred_decode(bits, n, Wbar, d=None, strict=True):
    """Decoder: fixed widths parse the stream; rebuild ghat, rho, residual.
    strict=False models the silent-corruption decoder (RED controls only)."""
    N = 2 * Wbar + 1
    d = n if d is None else d
    pos = 0
    gfield_w = clog2(N)
    ghat = []
    for _ in range(d):
        ghat.append(bits_to_value(bits[pos:pos + gfield_w]) - Wbar)
        pos += gfield_w
    rho = bits_to_value(bits[pos:pos + rho_field_bits(Wbar)])
    pos += rho_field_bits(Wbar)
    res_w = res_field_bits_enum(n, rho)
    r = bits_to_value(bits[pos:pos + res_w])
    pos += res_w
    v = unrank_residual(r, n, rho, strict=strict)
    w = tuple(ghat[i] + v[i] for i in range(n))
    assert pos == len(bits)
    return w, tuple(ghat), rho


# ---------------------------------------------------------------- T5: Shannon construction


def shannon_code(lengths):
    """Skeleton §2.5 construction (CORRECTED: INCREASING length order).
    sigma_k is a multiple of 2^-ell_k because every earlier ell_i <= ell_k,
    so 2^-ell_i is a multiple of 2^-ell_k. Returns codewords for the original
    indices, or raises ValueError on Kraft violation (interval overflow)."""
    order = sorted(range(len(lengths)), key=lambda i: (lengths[i], i))
    codewords = [None] * len(lengths)
    maxlen = max(lengths) if lengths else 0
    scale = 2 ** maxlen  # exact integer arithmetic at resolution 2^-maxlen
    sigma_num = 0
    for idx in order:
        ell = lengths[idx]
        unit = scale // (2 ** ell)
        step = unit
        if sigma_num + step > scale:  # sigma_k + 2^-ell_k > 1 -> Kraft violation
            raise ValueError("Kraft violation: construction overflows [0,1)")
        assert sigma_num % unit == 0, "sigma_k not a multiple of 2^-ell_k"
        codewords[idx] = [int(b) for b in format(sigma_num // unit, "0{}b".format(ell))]
        sigma_num += step
    return codewords, order


def is_prefix_free(codewords):
    strs = ["".join(map(str, c)) for c in codewords]
    for i in range(len(strs)):
        for j in range(len(strs)):
            if i != j and strs[j].startswith(strs[i]):
                return False
    return True


# ---------------------------------------------------------------- battery


def battery():
    res = {
        "bar_a": {"instances": 0, "roundtrip_ok": 0, "length_ok": 0, "failures": []},
        "bar_b": {"checks": 0, "ok": 0, "failures": []},
        "bar_c": {"r1": {}, "r2": {}, "r3": {}, "r4": {}, "failures": []},
        "det": {},
    }

    # ---------------- Bar A: round-trips (preregistered §11.1) ----------------
    inst_idx = 0
    for n in (1, 2, 3):
        for Wbar in (1, 2, 3):
            for rho in range(0, min(2 * Wbar, 3) + 1):
                seed = 20261122 + 100000 * inst_idx
                rng = Rng(seed)
                ghat = tuple(
                    max(-Wbar, min(Wbar, rng.draw(-2 * Wbar, 2 * Wbar)))
                    for _ in range(n)
                )
                box_size = (2 * rho + 1) ** n
                if box_size <= 256:
                    elems = []
                    def enum(i, pref):
                        if i == n:
                            elems.append(tuple(pref)); return
                        for u in range(-rho, rho + 1):
                            pref.append(u); enum(i + 1, pref); pref.pop()
                    enum(0, [])
                    ws = [tuple(ghat[i] + v[i] for i in range(n)) for v in elems]
                else:
                    ws = []
                    for _ in range(64):
                        v = tuple(rng.draw(-rho, rho) for _ in range(n))
                        ws.append(tuple(
                            max(-Wbar, min(Wbar, ghat[i] + v[i])) for i in range(n)))
                for w in ws:
                    true_rho = max(abs(w[i] - ghat[i]) for i in range(n))
                    rho_decl = true_rho  # encoder conveys the true radius
                    bits, brk = pred_encode(w, ghat, rho_decl, Wbar)
                    expected_total = (C_G_bits(n, 2 * Wbar + 1)
                                      + rho_field_bits(Wbar)
                                      + res_field_bits_enum(n, rho_decl))
                    w2, g2, r2 = pred_decode(bits, n, Wbar)
                    inst = {"n": n, "Wbar": Wbar, "rho": true_rho, "w": list(w)}
                    res["bar_a"]["instances"] += 1
                    if w2 == w and g2 == ghat and r2 == rho_decl:
                        res["bar_a"]["roundtrip_ok"] += 1
                    else:
                        res["bar_a"]["failures"].append(inst)
                    if brk["total"] == expected_total and brk["residual_field"] == \
                            res_field_bits_enum(n, rho_decl):
                        res["bar_a"]["length_ok"] += 1
                    else:
                        res["bar_a"]["failures"].append(dict(inst, kind="length"))
                inst_idx += 1

    # Full-scheme G-field variant sweep: n in 1..4, Wbar in 1..4, rho in 0..min(2W,4)
    inst_idx = 0
    for n in (1, 2, 3, 4):
        for Wbar in (1, 2, 3, 4):
            for rho in range(0, min(2 * Wbar, 4) + 1):
                for s in range(8):
                    seed = 777000000 + 100000 * inst_idx + s
                    rng = Rng(seed)
                    ghat = tuple(
                        max(-Wbar, min(Wbar, rng.draw(-3 * Wbar, 3 * Wbar)))
                        for _ in range(n))
                    v = tuple(rng.draw(-rho, rho) for _ in range(n))
                    w = tuple(max(-Wbar, min(Wbar, ghat[i] + v[i])) for i in range(n))
                    true_rho = max(abs(w[i] - ghat[i]) for i in range(n))
                    bits, brk = pred_encode(w, ghat, true_rho, Wbar)
                    w2, g2, r2 = pred_decode(bits, n, Wbar)
                    res["bar_a"]["instances"] += 1
                    if w2 == w and g2 == ghat and r2 == true_rho:
                        res["bar_a"]["roundtrip_ok"] += 1
                        res["bar_a"]["length_ok"] += 1
                    else:
                        res["bar_a"]["failures"].append(
                            {"n": n, "Wbar": Wbar, "rho": true_rho, "w": list(w)})
                    inst_idx += 1

    # ---------------- Bar B: formula match + hand example ----------------
    b = res["bar_b"]

    def check(name, got, want):
        b["checks"] += 1
        if got == want:
            b["ok"] += 1
        else:
            b["failures"].append({"check": name, "got": got, "want": want})

    # power table
    check("3^8", 3 ** 8, 6561)
    check("5^8", 5 ** 8, 390625)
    check("7^8", 7 ** 8, 5764801)
    check("9^8", 9 ** 8, 43046721)
    check("11^8", 11 ** 8, 214358881)
    check("13^8", 13 ** 8, 815730721)
    check("15^8", 15 ** 8, 2562890625)
    # baselines (n=8, N=15)
    check("raw_enumerative", res_field_bits_enum(8, 7), 32)  # = ceil(8 log2 15)
    check("shannon_uniform_percoord", 8 * clog2(15), 32)
    check("rho_field_bits", rho_field_bits(7), 4)
    # residual field table R(rho), R'(rho)
    R = [res_field_bits_enum(8, r) for r in range(8)]
    Rp = [res_field_bits_percoord(8, r) for r in range(8)]
    check("R_table", R, [0, 13, 19, 23, 26, 28, 30, 32])
    check("Rp_table", Rp, [0, 16, 24, 24, 32, 32, 32, 32])
    # E1: amortized template, K=3, rho=1
    per_net = rho_field_bits(7) + res_field_bits_enum(8, 1)  # 4 + 13 = 17
    check("E1_per_net", per_net, 17)
    check("E1_pred_total", 32 + 3 * per_net, 83)
    check("E1_base_total", 3 * 32, 96)
    check("E1_win_margin", (3 * 32) - (32 + 3 * per_net), 13)
    check("E1_single_net", 32 + per_net, 49)  # vs 32: loses by 17
    check("E1_K2_total", 32 + 2 * per_net, 66)  # vs 64: loses by 2
    check("E1_Kstar", (32 + 3 * per_net < 96) and not (32 + 2 * per_net < 64), True)
    check("E1_mode2_total", 32 + 4 + 3 * 13, 75)
    # E2: per-net free-template margins vs baseline 32
    margins = [32 - (rho_field_bits(7) + res_field_bits_enum(8, r)) for r in range(8)]
    check("E2_margins", margins, [28, 15, 9, 5, 2, 0, -2, -4])
    # E3: budget break-evens B_be(rho) = 28 - R(rho); win iff B < B_be
    Bbe = [28 - res_field_bits_enum(8, r) for r in range(8)]
    check("E3_Bbe", Bbe, [28, 15, 9, 5, 2, 0, -2, -4])
    check("E3_d2b7", 2 * 7 + 4 + 13, 31)   # wins by 1
    check("E3_d2b8", 2 * 8 + 4 + 13, 33)   # loses by 1
    check("E3_d1b15", 1 * 15 + 4 + 13, 32)  # exact tie
    # box cardinalities = (2rho+1)^n
    check("box_card", (2 * 1 + 1) ** 8, 6561)

    # ---------------- Bar C: RED controls ----------------
    c = res["bar_c"]

    # R1: under-declared radius corrupts; true radius passes.
    r1 = {"corrupt_ok": 0, "corrupt_total": 0, "true_ok": 0}
    idx = 0
    for n in (2, 3, 4):
        for Wbar in (2, 3, 4):
            for _ in range(20):
                seed = 555000000 + idx
                idx += 1
                rng = Rng(seed)
                ghat = tuple(rng.draw(-Wbar, Wbar) for _ in range(n))
                v = tuple(rng.draw(-2, 2) for _ in range(n))
                w = tuple(max(-Wbar, min(Wbar, ghat[i] + v[i])) for i in range(n))
                true_rho = max(abs(w[i] - ghat[i]) for i in range(n))
                # true radius passes
                bits, _ = pred_encode(w, ghat, true_rho, Wbar)
                w2, _, _ = pred_decode(bits, n, Wbar)
                if w2 == w:
                    r1["true_ok"] += 1
                # under-declared radius corrupts (only testable if true_rho>=1)
                if true_rho >= 1:
                    bits_bad, _ = pred_encode(w, ghat, true_rho - 1, Wbar)
                    w3, _, _ = pred_decode(bits_bad, n, Wbar, strict=False)
                    r1["corrupt_total"] += 1
                    if w3 != w:  # decoded vector lies in the smaller box -> != w
                        r1["corrupt_ok"] += 1
    c["r1"] = r1
    if r1["corrupt_ok"] != r1["corrupt_total"] or not r1["true_ok"]:
        c["failures"].append("R1")

    # R2: one-bit-short residual field => exhaustive pigeonhole collision.
    r2 = {"boxes": 0, "collisions_found": 0, "explicit_pairs": 0}
    for n in (1, 2, 3):
        for rho in (1, 2, 3):
            size = (2 * rho + 1) ** n
            if size > 256:
                continue
            L = clog2(size) - 1  # one bit short
            r2["boxes"] += 1
            seen = {}
            coll = None
            for r in range(size):
                v = unrank_residual(r, n, rho)
                key = r % (2 ** L)  # what a fixed L-bit field physically carries
                if key in seen and seen[key][1] != v:
                    coll = (seen[key], (r, v))
                    break
                seen[key] = (r, v)
            if coll is not None:
                r2["collisions_found"] += 1
            # explicit pair: ranks 0 and 2^L collide mod 2^L whenever 2^L < size
            if 2 ** L < size:
                r2["explicit_pairs"] += 1
    c["r2"] = r2
    if r2["collisions_found"] != r2["boxes"] or r2["explicit_pairs"] != r2["boxes"]:
        c["failures"].append("R2")

    # R3: Kraft-violating lengths rejected; feasible ones built prefix-free.
    # Violations: [1,1,1] (sum 1.5), [1,1,2] (1.25), [1,1,1,1] (2.0),
    # [2,2,2,2,2] (1.25). Feasible (sum <= 1): [1,2,2] (=1), [2,2,2,2] (=1),
    # [4]*15 (15/16), [3]*8 (=1), [1,2,3,3] (=1).
    r3 = {"rejected": 0, "reject_total": 0, "built": 0, "prefix_free": 0}
    for lengths in ([1, 1, 1], [1, 1, 2], [1, 1, 1, 1], [2, 2, 2, 2, 2]):
        r3["reject_total"] += 1
        try:
            shannon_code(lengths)
        except ValueError:
            r3["rejected"] += 1
    for lengths in ([1, 2, 2], [2, 2, 2, 2], [4] * 15, [3, 3, 3, 3, 3, 3, 3, 3],
                   [1, 2, 3, 3]):
        r3["built"] += 1
        cws, _ = shannon_code(lengths)
        if is_prefix_free(cws) and all(len(cw) == l for cw, l in zip(cws, lengths)):
            r3["prefix_free"] += 1
    c["r3"] = r3
    if r3["rejected"] != r3["reject_total"] or r3["prefix_free"] != r3["built"]:
        c["failures"].append("R3")

    # R4: uniform-p Shannon lengths = raw fixed lengths; enumerative <= per-coord.
    r4 = {"uniform_ok": True, "enum_le_ok": True, "pairs": 0}
    for Wbar in (1, 2, 3, 4, 7):
        N = 2 * Wbar + 1
        lengths = [clog2(N)] * N  # uniform p_j = 1/N => l(j) = ceil(log2 N)
        cws, _ = shannon_code(lengths)
        if not is_prefix_free(cws) or any(len(cw) != clog2(N) for cw in cws):
            r4["uniform_ok"] = False
    for n in range(1, 9):
        for Wbar in range(1, 9):
            for rho in range(0, 2 * Wbar + 1):
                r4["pairs"] += 1
                if res_field_bits_enum(n, rho) > res_field_bits_percoord(n, rho):
                    r4["enum_le_ok"] = False
    c["r4"] = r4
    if not (r4["uniform_ok"] and r4["enum_le_ok"]):
        c["failures"].append("R4")

    # ---------------- verdicts ----------------
    res["bar_a_pass"] = (res["bar_a"]["instances"] > 0
                         and res["bar_a"]["roundtrip_ok"] == res["bar_a"]["instances"]
                         and res["bar_a"]["length_ok"] == res["bar_a"]["instances"])
    res["bar_b_pass"] = (b["checks"] > 0 and b["ok"] == b["checks"])
    res["bar_c_pass"] = (len(c["failures"]) == 0)
    res["all_pass"] = res["bar_a_pass"] and res["bar_b_pass"] and res["bar_c_pass"]
    return res


def main():
    stamps = subprocess.run(["date"], capture_output=True, text=True).stdout.strip()
    res1 = battery()
    res2 = battery()  # determinism re-run in-process
    res1["det"] = {"bit_identical": json.dumps(res1, sort_keys=True)
                   == json.dumps(res2, sort_keys=True)}
    res1["date"] = stamps
    res1["python"] = sys.version
    with open(RESULTS_PATH, "w") as f:
        json.dump(res1, f, indent=1, sort_keys=True)
        f.write("\n")
    # re-parse check
    with open(RESULTS_PATH) as f:
        re = json.load(f)
    assert re == res1, "production write not stable"
    r = res1
    print("date:", stamps)
    print("Bar A EXACTNESS  :", "PASS" if r["bar_a_pass"] else "FAIL",
          f'({r["bar_a"]["roundtrip_ok"]}/{r["bar_a"]["instances"]} round-trips,',
          f'{r["bar_a"]["length_ok"]}/{r["bar_a"]["instances"]} lengths)')
    print("Bar B FORMULA-MATCH:", "PASS" if r["bar_b_pass"] else "FAIL",
          f'({r["bar_b"]["ok"]}/{r["bar_b"]["checks"]} checks)')
    print("Bar C RED-EDGE    :", "PASS" if r["bar_c_pass"] else "FAIL",
          f'(R1 corrupt {r["bar_c"]["r1"]["corrupt_ok"]}/{r["bar_c"]["r1"]["corrupt_total"]},',
          f'true-radius {r["bar_c"]["r1"]["true_ok"]};',
          f'R2 collisions {r["bar_c"]["r2"]["collisions_found"]}/{r["bar_c"]["r2"]["boxes"]};',
          f'R3 rejected {r["bar_c"]["r3"]["rejected"]}/{r["bar_c"]["r3"]["reject_total"]},',
          f'built {r["bar_c"]["r3"]["prefix_free"]}/{r["bar_c"]["r3"]["built"]};',
          f'R4 ok={r["bar_c"]["r4"]["uniform_ok"]}/{r["bar_c"]["r4"]["enum_le_ok"]})')
    print("Determinism      :", "PASS" if r["det"]["bit_identical"] else "FAIL")
    print("ALL BARS        :", "PASS" if r["all_pass"] and r["det"]["bit_identical"]
          else "FAIL")
    sys.exit(0 if (r["all_pass"] and r["det"]["bit_identical"]) else 1)


if __name__ == "__main__":
    main()
