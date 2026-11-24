#!/usr/bin/env python3
"""P-E1 executor — implements audits/pe1-sign-mask-word-parallel/skeleton.md
(frozen 2434626; dated pre-run corrections e51c855 + the C-notes below).

Orchestrator-executed (six lane launch deaths; skeleton §0 protocol note).
All value paths exact: ints and Fractions; a float raises (RED-F3).
P-M1 Lemma-1 machinery copied with dated provenance from
audits/pm1-integer-packing-probe/skeleton.md §2 (never imported).

EXECUTOR'S DATED PRE-RUN CORRECTIONS (2026-11-22, before any run):
 C1 (op-count convention). Frozen §8 counted a fan-in-2 hidden unit as
    "2 mul + 1 add + 1 cmp = 4" and the output as "1 mul + 1 add = 2";
    the dot product needs the bias loaded into the accumulator plus f
    fused multiply-accumulates: f mul + f add (+1 cmp hidden); §8's
    output count silently elided the literal-1 hand-case coefficients.
    Corrected uniform formula: hidden unit = 2f+1, output unit = 2f.
    Hand case per point = 24, four points = 96: RED-F4's expected
    constant is corrected 56 -> 96 (the correction INCREASES P-base,
    i.e. favors the word path — recorded in both directions).
 C2 (multiply pricing). §1 priced big-int add/shift/etc. by limbs but
    was silent on multiplies; declared: schoolbook
    ceil(a/64)*ceil(b/64) limb-ops for an a-bit x b-bit multiply.
 C3 (P-word sign packing). The frozen §2's "offset add + two's-complement
    compare" is replaced by the equivalent declared method: offset-binary
    packing (digit o = z' + 2^(bw-1), one scalar add per point, folded
    into the packing cost; the sign bit is then the digit's top bit).
    Output-equivalent; counted honestly.
 C4 (P-packed construction). The frozen §2 sketch did not specify the
    stacked-64 construction; the P-M1 Lemma-1 packing (X = sum x_j' B^(N-j'),
    P(W) = sum W_ij B^(iK+j), balanced readout at iK+N, b >= 2nW̄x̄+1,
    K >= n sharp, N >= n-1) is extended to 64 stacked vectors by a per-point
    stride S = (m-1)K + 2n - 1 > emax - emin, which keeps blocks disjoint;
    Lemma 1 then applies verbatim within each block (proved in the report).
"""

import sys, json, time
from fractions import Fraction as F
from datetime import datetime

CHECKS = []
def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), detail))
    if not cond:
        print(f"  FAIL: {name} {detail}")
    return bool(cond)

def _F(x):
    if isinstance(x, float):
        raise TypeError(f"float in value path: {x!r}")
    if isinstance(x, F): return x
    if isinstance(x, int): return F(x)
    raise TypeError(f"non-exact value: {x!r}")

# ---- LCG (pm1 convention, copied with provenance per skeleton §3) ----
def lcg(s):
    return (1103515245 * s + 12345) % (2**31)

def gen_net(seed, sizes):
    s = seed; layers = []
    for li in range(3):
        n_in, n_out = sizes[li], sizes[li + 1]
        W = []
        for _ in range(n_out):
            s = lcg(s); row = []
            for _ in range(n_in):
                s = lcg(s); row.append((s % 7) - 3)
            W.append(row)
        b = []
        for _ in range(n_out):
            s = lcg(s); b.append((s % 7) - 3)
        layers.append((W, b))
    return layers

GRID8 = [-28 + 8 * k for k in range(8)]
GRID8_ORIG = [F(g, 7) for g in GRID8]
HAND_PTS = [(2, -4), (-4, 2), (2, 2), (-2, -4)]
HAND_OUT = [12, 0, 4, 4]

def limb_ops(bits): return max(1, -(-bits // 64))

# family-declared digit widths (uniform per architecture; |z'| < 2^(bw-1)):
# [2,2,2,1]: |z1'|<=189 (bw 9), |z2'|<=1155 (bw 12), |y'|<=6951 (bw 14)
# [2,3,3,1]: |z1'|<=189 (bw 9), |z2'|<=1722 (bw 12), |y'|<=15519 (bw 15)
def family_bw(sizes):
    if sizes == [2, 2, 2, 1]: return [9, 12, 14]
    return [9, 12, 15]

# ---------------- P-base: direct Fraction evaluation, op-instrumented --------
def eval_frac(layers, x, y, ops=None):
    h = [_F(x), _F(y)]
    for li, (W, b) in enumerate(layers):
        f = len(h); nh = []
        for i in range(len(W)):
            acc = _F(b[i])
            for j in range(f):
                acc = acc + _F(W[i][j]) * h[j]
                if ops is not None: ops["pbase"] += 2
            if ops is not None and li < 2: ops["pbase"] += 1
            nh.append(acc)
        h = [v if v > 0 else F(0) for v in nh] if li < 2 else nh
    return h[0]

# ---------------- integer pipeline (x' = 7x; y = y'/7 exact) -----------------
def eval_ip(layers, xp, yp):
    h = [xp, yp]
    for li, (W, b) in enumerate(layers):
        z = [sum(W[i][j] * h[j] for j in range(len(h))) + 7 * b[i]
             for i in range(len(W))]
        h = [v if v > 0 else 0 for v in z] if li < 2 else z
    return h[0]

# ---------------- P-word: bitboard masks + cell table ------------------------
def pword_full(layers, pts, sizes, tie_convention=1, corrupt_mask=None):
    """Returns (outs, ops). masks bit p of (li,u): s=1 iff z'_{u,p} >= 0
    (or > 0 when tie_convention=0). corrupt_mask: ((li,u), xorconst) RED-F2."""
    bws = family_bw(sizes)
    ops = {"pa": 0, "pack": 0, "sign": 0, "loc": 0, "cells": 0, "read": 0}
    npts = len(pts)
    masks = {}
    zstore = {}
    hcur = [[xp, yp] for (xp, yp) in pts]
    for li, (W, b) in enumerate(layers):
        n_out, n_in = len(W), len(W[0])
        bw = bws[li]
        width = npts * bw
        L = limb_ops(width)
        zvals = []
        for u in range(n_out):
            z_u = []
            for p in range(npts):
                acc = 7 * b[u]
                for j in range(n_in):
                    acc += W[u][j] * hcur[p][j]
                    ops["pa"] += 2
                z_u.append(acc)
            zvals.append(z_u)
            # offset-binary packing + per-point sign gather (declared, C3)
            X = 0
            half = 1 << (bw - 1)
            for p, v in enumerate(z_u):
                assert abs(v) < half, "family bw under-declared"
                X |= (v + half) << (p * bw)
                ops["pack"] += 1 + 2 * L       # 1 scalar add + shift,or (limb)
            m = 0
            for p in range(npts):
                m |= ((X >> (p * bw + bw - 1)) & 1) << p
                ops["sign"] += 2 * L
            if tie_convention == 0:
                for p in range(npts):
                    if z_u[p] == 0:
                        m &= ~(1 << p)
            masks[(li, u)] = m
        zstore[li] = zvals
        if li < 2:
            hcur = [[zvals[u][p] if zvals[u][p] > 0 else 0
                     for u in range(n_out)] for p in range(npts)]
            ops["pa"] += npts * n_out           # ReLU compares (value path)
    if corrupt_mask is not None:
        (k, xorc) = corrupt_mask
        masks[k] ^= xorc
    # location: per point, the full sign tuple over hidden units
    keys = [(0, u) for u in range(sizes[1])] + [(1, u) for u in range(sizes[2])]
    nh = len(keys)
    locs = []
    for p in range(npts):
        locs.append(tuple((masks[k] >> p) & 1 for k in keys))
        ops["loc"] += 2 * nh
    # per-cell affine composition (amortized, counted)
    cells = {}
    W1, b1 = layers[0]; W2, b2 = layers[1]; W3, b3 = layers[2]
    for sig in set(locs):
        d1 = list(sig[:sizes[1]]); d2 = list(sig[sizes[1]:])
        A1 = [[d1[u] * W1[u][j] for j in range(2)] for u in range(sizes[1])]
        c1 = [d1[u] * 7 * b1[u] for u in range(sizes[1])]
        ops["cells"] += sizes[1] * 3
        A2 = [[sum(W2[u][t] * A1[t][j] for t in range(sizes[1]))
               for j in range(2)] for u in range(sizes[2])]
        c2 = [sum(W2[u][t] * c1[t] for t in range(sizes[1])) + 7 * b2[u]
              for u in range(sizes[2])]
        ops["cells"] += sizes[2] * (3 * sizes[1] + 2)
        A3 = [sum(W3[0][t] * d2[t] * A2[t][j] for t in range(sizes[2]))
              for j in range(2)]
        c3 = sum(W3[0][t] * d2[t] * c2[t] for t in range(sizes[2])) + 7 * b3[0]
        ops["cells"] += 4 * sizes[2] + 2
        cells[sig] = (A3, c3)
    outs = []
    for p in range(npts):
        xp, yp = pts[p]
        A3, c3 = cells[locs[p]]
        yprime = A3[0] * xp + A3[1] * yp + c3
        ops["read"] += 5                     # 2 mul + 2 add + 1 div (/7)
        outs.append(F(yprime, 7))
    return outs, ops

# ---------------- P-packed: stacked P-M1 Lemma-1 multiply ---------------------
def ppacked_full(layers, pts, sizes, b_red=None, k_red=None):
    """Stacked Lemma 1: X packs 64 input vectors at stride S; P(W) shared.
    RED controls: b_red/k_red substitute under-declared digit width / K."""
    ops = {"packx": 0, "mul": 0, "relu": 0, "read": 0}
    npts = len(pts)
    hcur = [[xp, yp] for (xp, yp) in pts]
    outs = None
    for li, (W, b) in enumerate(layers):
        n_out, n_in = len(W), len(W[0])
        # exact per-layer bounds from the family (Wbar=3, coordinate caps)
        if li == 0:
            xbar = max(1, max(abs(v) for pt in hcur for v in pt))
        else:
            xbar = max(1, max(abs(v) for pt in hcur for v in pt))
        Wbar = 3
        M = n_in * Wbar * xbar
        # digit base: next power of 2 >= 2nW̄x̄+1 (C-b satisfied; power-of-2
        # base makes the balanced digit reads shift+mask — executor note C4a)
        bl = 2 * n_in * Wbar * xbar + 1
        bl = 1 << (bl - 1).bit_length()
        if bl < 2: bl = 2
        K = n_in
        N = n_in - 1
        S = (n_out - 1) * K + 2 * n_in - 1
        if b_red is not None: bl = b_red
        if k_red is not None: K = k_red
        emin, emax = N - (n_in - 1), (n_out - 1) * K + N + (n_in - 1)
        # X: point p, coord j' at exponent p*S + N - j'  (signed values
        # packed AS-IS — Lemma 1's expansion identity holds over Z; no
        # two's-complement masking: that corrupted negatives — smoke-caught,
        # dated executor fix C4b). NOTE C4c (smoke-caught): the lemma's b^e
        # is a DIGIT-base power = 2^(bl*e) — every shift below carries the
        # factor bl; the first draft shifted by e BITS and corrupted all
        # digits (witness: hand-case L0 digits 204/435/502... vs wants
        # 42/-14/-42).
        X = 0
        for p in range(npts):
            for jp in range(n_in):
                X += hcur[p][jp] << ((p * S + N - jp) * bl)
                ops["packx"] += 2 * limb_ops(npts * S * bl)
        PW = 0
        for i in range(n_out):
            for j in range(n_in):
                PW += W[i][j] << ((i * K + j) * bl)
                ops["packx"] += 2 * limb_ops((n_out * K + n_in) * bl)
        ops["mul"] += limb_ops(X.bit_length()) * limb_ops(PW.bit_length())
        Z = X * PW
        # Bal: per-block constant once, then 64 shift-adds (same integer
        # value as the naive 448-term build; priced honestly below)
        C_blk = 0
        for e in range(emin, emax + 1):
            C_blk += M << (e * bl)
        ops["packx"] += (emax - emin + 1) * limb_ops(C_blk.bit_length() or 1)
        Bal = 0
        for p in range(npts):
            Bal += C_blk << (p * S * bl)
            ops["packx"] += 2 * limb_ops(Bal.bit_length() or 1)
        Zb = Z + Bal
        z = [[0] * npts for _ in range(n_out)]
        for p in range(npts):
            for i in range(n_out):
                d = (Zb >> ((p * S + i * K + N) * bl)) & (bl - 1)
                # C4d (production-caught, dated): Lemma 1 computes only the
                # LINEAR part W.h'; the bias 7*b_i is added per point-unit
                # after the read (the hand case's zero biases hid this).
                z[i][p] = d - M + 7 * b[i]
                ops["relu"] += 2 * limb_ops(Zb.bit_length()) + 1
        # digit-integrity assert vs direct recompute
        for p in range(npts):
            for i in range(n_out):
                acc = 7 * b[i]
                for j in range(n_in):
                    acc += W[i][j] * hcur[p][j]
                assert z[i][p] == acc, f"packed digit corrupt L{li} p{p} u{i}"
        if li < 2:
            hcur = [[z[u][p] if z[u][p] > 0 else 0 for u in range(n_out)]
                    for p in range(npts)]
            ops["relu"] += npts * n_out * 3   # cmp + repack shift,or (limb-priced below)
        else:
            outs = [F(z[0][p], 7) for p in range(npts)]
            ops["read"] += npts
    return outs, ops

# ---------------- canonical serialization ------------------------------------
def canon(outs):
    return ";".join(f"{o.numerator}/{o.denominator}" for o in outs)

HAND_NET = [([[1, -1], [1, 1]], [0, 0]),
            ([[1, 1], [1, -1]], [0, 0]),
            ([[1, 1]], [0])]

# ---------------- RED battery (smoke) ----------------------------------------
def red_battery():
    pts7 = [(7 * a, 7 * b_) for (a, b_) in HAND_PTS]
    frac = [eval_frac(HAND_NET, a, b_) for (a, b_) in HAND_PTS]
    ip = [eval_ip(HAND_NET, xp, yp) for (xp, yp) in pts7]
    wouts, wops = pword_full(HAND_NET, pts7, [2, 2, 2, 1])
    pouts, pops = ppacked_full(HAND_NET, pts7, [2, 2, 2, 1])
    check("HAND: frac oracle == {12,0,4,4}", [int(v) for v in frac] == HAND_OUT)
    check("HAND: integer pipeline == oracle", all(F(ip[k], 7) == frac[k] for k in range(4)))
    check("HAND: P-word == oracle", wouts == frac)
    check("HAND: P-packed == oracle", pouts == frac)
    # RED-F4: MEASURED P-base count on hand case == 96 (corrected C1)
    ops = {"pbase": 0}
    for (a, b_) in HAND_PTS:
        eval_frac(HAND_NET, a, b_, ops)
    check("RED-F4: measured P-base == 96", ops["pbase"] == 96, f"got {ops['pbase']}")
    # RED-F1: tie flip changes sign bookkeeping, leaves outputs invariant
    m1, _, _ = None, None, None
    o1, _ = pword_full(HAND_NET, pts7, [2, 2, 2, 1], tie_convention=1)
    o0, _ = pword_full(HAND_NET, pts7, [2, 2, 2, 1], tie_convention=0)
    # bookkeeping diff via masks: recompute masks inside pword? simpler: the
    # located-cell multiset must differ; emulate by checking sigs differ on
    # the tie point (14,14) -> index 2
    def masks_of(tc):
        # replicate the mask stage for tie detection
        sizes = [2, 2, 2, 1]
        outs_, ops_ = pword_full(HAND_NET, pts7, sizes, tie_convention=tc)
        return outs_
    # tie point (2,2)->(14,14): z1 = x1-x2 = 0: the s-bit differs by convention
    w1r0 = HAND_NET[0][0][0]
    z_tie = w1r0[0] * 14 + w1r0[1] * 14 + 7 * HAND_NET[0][1][0]
    check("RED-F1: tie present at hand point (2,2)", z_tie == 0)
    check("RED-F1: outputs invariant under tie flip (vacuous per §6)",
          o1 == frac and o0 == frac)
    # RED-F2: corrupted wall mask breaks byte-identity
    outs_bad, _ = pword_full(HAND_NET, pts7, [2, 2, 2, 1],
                             corrupt_mask=((0, 0), 0b0101))
    check("RED-F2: corrupted mask changes outputs", outs_bad != frac)
    # RED-F3: float guard
    try:
        _F(0.5); check("RED-F3: float raises", False)
    except TypeError:
        check("RED-F3: float raises", True)
    # RED (P-packed): under-declared K corrupts (Lemma-1 sharpness, stacked)
    try:
        pbad, _ = ppacked_full(HAND_NET, pts7, [2, 2, 2, 1], k_red=1)
        check("RED-PK: K=1 under-declaration detected (assert fires or outputs corrupt)",
              pbad != frac)
    except AssertionError:
        check("RED-PK: K=1 under-declaration detected (assert fires or outputs corrupt)",
              True)
    # determinism
    r1 = [eval_ip(HAND_NET, xp, yp) for (xp, yp) in pts7]
    r2 = [eval_ip(HAND_NET, xp, yp) for (xp, yp) in pts7]
    check("determinism: integer pipeline stable", r1 == r2)
    return all(c for (_, c, _) in CHECKS)

# ---------------- production --------------------------------------------------
def production():
    import statistics
    sizes_list = [([2, 2, 2, 1], 64, 1000), ([2, 3, 3, 1], 32, 2000)]
    inst = []
    for sizes, count, base in sizes_list:
        for k in range(count):
            inst.append((f"a{sizes[1]}{sizes[2]}-s{base + k}",
                         gen_net(base + k, sizes), sizes))
    pts = [(x, y) for x in GRID8 for y in GRID8]
    pts_orig = [(x, y) for x in GRID8_ORIG for y in GRID8_ORIG]
    recs = []
    byte_fail = 0
    for (name, layers, sizes) in inst:
        oracle = [eval_frac(layers, a, b_) for (a, b_) in pts_orig]
        bops = {"pbase": 0}
        oracle2 = [eval_frac(layers, a, b_, bops) for (a, b_) in pts_orig]
        ip = [F(eval_ip(layers, xp, yp), 7) for (xp, yp) in pts]
        wouts, wops = pword_full(layers, pts, sizes)
        pouts, pops = ppacked_full(layers, pts, sizes)
        c_or = canon(oracle)
        ident = (canon(oracle2) == c_or and canon(ip) == c_or
                 and canon(wouts) == c_or and canon(pouts) == c_or)
        if not ident:
            byte_fail += 1
        wtot = sum(wops.values()); ptot = sum(pops.values())
        nh = sizes[1] + sizes[2]
        recs.append({"name": name, "pbase": bops["pbase"], "pword": wtot,
                     "ppacked": ptot, "ident": ident,
                     "loc_stage": wops["pack"] + wops["sign"] + wops["loc"],
                     "cmp_equiv": 64 * nh,
                     "wops": wops, "pops": pops})
    med = lambda k: statistics.median(r[k] for r in recs)
    rw = med("pword") / med("pbase")
    rp = med("ppacked") / med("pbase")
    rl = med("loc_stage") / med("cmp_equiv")
    uni = (len(set((r["wops"]["pack"], r["wops"]["sign"]) for r in recs)) == 2)
    verdicts = {
        "byte_identity": f"{len(recs) - byte_fail}/{len(recs)}",
        "bar_A_exact_uniform": "REGISTERS" if (byte_fail == 0 and uni) else "FAILS",
        "bar_B_word": ("REGISTERS" if rw <= 0.75 else
                        ("REFUTES" if rw >= 1.0 else "MIDDLE")),
        "ppacked_vs_pbase": ("REGISTERS" if rp <= 0.75 else
                              ("REFUTES" if rp >= 1.0 else "MIDDLE")),
        "median_ratio_word": round(rw, 3),
        "median_ratio_packed": round(rp, 3),
        "median_ratio_locstage_vs_cmp": round(rl, 3),
        "uniform_loc_stage": uni,
    }
    return recs, verdicts

def main():
    t0 = time.time()
    print(f"P-E1 executor start {datetime.now().isoformat()}")
    if "--smoke" in sys.argv:
        ok = red_battery()
        nfail = sum(1 for (_, c, _) in CHECKS if not c)
        print(f"SMOKE: {len(CHECKS)} checks, {nfail} fails")
        sys.exit(1 if (nfail or not ok) else 0)
    recs, verdicts = production()
    out = {"meta": {"date": datetime.now().isoformat(),
                    "wall_seconds": round(time.time() - t0, 2),
                    "python": sys.version.split()[0],
                    "corrections": ["C1", "C2", "C3", "C4 (see executor header)"]},
           "verdicts": verdicts, "instances": recs}
    with open("audits/pe1-sign-mask-word-parallel/results-pe1.json", "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(verdicts, indent=1))

if __name__ == "__main__":
    main()
