#!/usr/bin/env python3
"""P-M1 integer-packing probe executor (registered run, frozen by skeleton.md).

One process. Phases: smoke battery (hand case + RED controls + determinism +
production write), then the registered run (196 single-layer + 256 two-layer
instances) writing results-pm1.json next to this file.

Byte-identity := canonical serialization equality: str(tuple(y_direct)) ==
str(tuple(y_packed)).
"""
import json
import math
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS_PATH = os.path.join(HERE, "results-pm1.json")

# ---------------------------------------------------------------- LCG (pinned)
LCG_A, LCG_C, LCG_MOD = 1103515245, 12345, 2 ** 31


class LCG:
    def __init__(self, seed):
        self.state = seed % LCG_MOD

    def next(self):
        self.state = (LCG_A * self.state + LCG_C) % LCG_MOD
        return self.state


def gen_entries(rng, count, lo, hi):
    return [lo + (rng.next() % (hi - lo + 1)) for _ in range(count)]


FAMILIES = {  # family_id -> (name, lo, hi)
    0: ("pm3", -3, 3),
    1: ("pm16", -16, 16),
    2: ("bin", 0, 1),
    3: ("tern", -1, 1),
}


# ------------------------------------------------------------ direct reference
def matvec(W, x):
    return [sum(W[i][j] * x[j] for j in range(len(x))) for i in range(len(W))]


def matmul(A, B):
    """A is p x q, B is q x r -> p x r."""
    p, q, r = len(A), len(B), len(B[0])
    assert len(B) == q
    return [[sum(A[i][k] * B[k][j] for k in range(q)) for j in range(r)]
            for i in range(p)]


# --------------------------------------------------------------- packing layer
def check_params(m, n, K, N, b, M):
    """Lemma-1 conditions C-N, C-K, C-b (with the *claimed* slot bound M)."""
    if N < n - 1:
        raise ValueError("C-N violated: N=%d < n-1=%d" % (N, n - 1))
    if K < n:
        raise ValueError("C-K violated: K=%d < n=%d" % (K, n))
    if b < 2 * M + 1:
        raise ValueError("C-b violated: b=%d < 2M+1=%d" % (b, 2 * M + 1))


def pack_matrix(W, b, K):
    m, n = len(W), len(W[0])
    return sum(W[i][j] * b ** (i * K + j) for i in range(m) for j in range(n))


def product_coeffs(W, x, m, n, K, N):
    """Exact per-exponent coefficients c_e of Z = P(W)*X, and exponent range."""
    e_min = N - (n - 1)
    e_max = (m - 1) * K + N + (n - 1)
    c = [0] * (e_max - e_min + 1)
    for i in range(m):
        for j in range(n):
            Wij = W[i][j]
            if Wij == 0:
                continue
            for jp in range(n):
                c[i * K + j + N - jp - e_min] += Wij * x[jp]
    return c, e_min, e_max


def balanced_apply(W, x, b, K, N, M, check=True):
    """One big multiply + one known-constant add + m digit reads.
    Returns (y, Pw, Z, U, e_min, e_max)."""
    m, n = len(W), len(x)
    if check:
        check_params(m, n, K, N, b, M)
    Pw = pack_matrix(W, b, K)
    X = sum(x[j] * b ** (N - j) for j in range(n))
    Z = Pw * X
    e_min = N - (n - 1)
    e_max = (m - 1) * K + N + (n - 1)
    Bal = M * (b ** (e_max + 1) - b ** e_min) // (b - 1)
    U = Z + Bal
    y = [(U // b ** (i * K + N)) % b - M for i in range(m)]
    return y, Pw, Z, U, e_min, e_max


# ------------------------------------------------------------ byte accounting
def packed_bits_of(Pw):
    return abs(Pw).bit_length() + 1  # +1 sign bit (declared in skeleton §5)


def matrix_bytes_of(m, n):
    return 16 * m * n + 64


# ------------------------------------------------------------- smoke battery
def smoke_battery():
    failures = []
    log = []

    def expect(name, cond, detail=""):
        log.append({"check": name, "ok": bool(cond), "detail": detail})
        if not cond:
            failures.append(name)

    # 1. Hand case (skeleton §9): W=[[1,2],[-1,0]], x=[3,-1] -> [1,-3]
    W = [[1, 2], [-1, 0]]
    x = [3, -1]
    y, Pw, Z, U, e0, e1 = balanced_apply(W, x, b=25, K=2, N=1, M=12)
    expect("hand_case_exact", y == [1, -3], "y=%r" % (y,))
    expect("hand_case_Pw", Pw == -574, "Pw=%r" % Pw)
    expect("hand_case_Z", Z == -42476, "Z=%r" % Z)

    # 2. RED-F1: carry leak at b = 2M (one below bound); pass at b = 2M+1.
    W1 = [[3, 3], [3, 3]]
    x1 = [3, 3]
    y_bad, *_ = balanced_apply(W1, x1, b=36, K=2, N=1, M=18, check=False)
    y_ref = matvec(W1, x1)
    expect("red_f1_mismatch_fires", y_bad != y_ref,
           "b=36 y=%r vs %r" % (y_bad, y_ref))
    y_good, *_ = balanced_apply(W1, x1, b=37, K=2, N=1, M=18, check=False)
    expect("red_f1_bound_passes", y_good == y_ref, "b=37 y=%r" % (y_good,))

    # 3. RED-F2: K = n-1 must corrupt; K = n must pass on the same instance.
    W2 = [[1, 2], [3, 4]]
    x2 = [5, 6]
    y_k1, *_ = balanced_apply(W2, x2, b=97, K=1, N=1, M=48, check=False)
    y_ref2 = matvec(W2, x2)
    expect("red_f2_mismatch_fires", y_k1 != y_ref2,
           "K=1 y=%r vs %r" % (y_k1, y_ref2))
    y_k2, *_ = balanced_apply(W2, x2, b=97, K=2, N=1, M=48, check=False)
    expect("red_f2_K=n_passes", y_k2 == y_ref2, "K=2 y=%r" % (y_k2,))

    # 4. RED-F3: harness rejects out-of-bound params; witnesses of §3c/§4 hold.
    try:
        balanced_apply(W1, x1, b=37, K=2, N=1, M=18, check=True)
        expect("red_f3_accepts_valid", True)
    except ValueError:
        expect("red_f3_accepts_valid", False, "valid params rejected")
    for bad in (dict(b=36, K=2, N=1, M=18), dict(b=97, K=1, N=1, M=48),
                dict(b=97, K=2, N=0, M=48)):
        try:
            balanced_apply(W1 if bad["K"] == 2 else W2,
                           x1 if bad["K"] == 2 else x2, check=True, **bad)
            expect("red_f3_rejects_%s" % (bad,), False, "no exception")
        except ValueError:
            expect("red_f3_rejects_%s" % (bad,), True)
    # P non-multiplicativity witness (§3c): b=5, K=2, N=1, I2
    P_I = pack_matrix([[1, 0], [0, 1]], 5, 2)
    expect("P_not_multiplicative", P_I * P_I != P_I,
           "P(I)^2=%d vs P(I)=%d" % (P_I * P_I, P_I))
    # ReLU non-affinity witness (§4): f(1)+f(-1) != 2 f(0)
    b = 3
    f = lambda t: max(t, 0) * b ** 0 + max(-t, 0) * b ** (1 + 0)
    expect("relu_nonaffine_witness", f(1) + f(-1) != 2 * f(0),
           "f(1)+f(-1)=%d 2f(0)=%d" % (f(1) + f(-1), 2 * f(0)))
    # ReLU unpack/repack path exact (§4): extract, ReLU componentwise, repack,
    # continue packed with a second linear layer; compare against the direct
    # (matrix-arithmetic + ReLU) pipeline end-to-end.
    Wl = [[2, -1], [1, 1], [0, 3]]
    xl = [4, -5]
    yl, *_ = balanced_apply(Wl, xl, b=2 * 2 * 3 * 5 + 1, K=2, N=1, M=30)
    rl = [max(v, 0) for v in yl]
    W3 = [[1, 2, 3], [0, 1, 0]]
    z_direct = matvec(W3, [max(v, 0) for v in matvec(Wl, xl)])
    # bounds for the repacked continuation: |rl| <= 30 (family bound), W3bar=3
    b3 = 2 * (3 * 3 * 30) + 1
    z_packed, *_ = balanced_apply(W3, rl, b=b3, K=3, N=2, M=270)
    expect("relu_unpack_repack_exact",
           rl == [max(v, 0) for v in matvec(Wl, xl)] and
           str(tuple(z_direct)) == str(tuple(z_packed)),
           "rl=%r z=%r vs %r" % (rl, z_packed, z_direct))

    # 5. Determinism: run the whole smoke computation again, compare.
    y2, Pw2, Z2, U2, _, _ = balanced_apply(W, x, b=25, K=2, N=1, M=12)
    expect("determinism_smoke", (y2, Pw2, Z2, U2) == (y, Pw, Z, U))

    # 6. Production write end-to-end: serialize/parse round-trip to the
    # registered results path shape (dry-run payload, then removed).
    dry = {"dry": True, "log": log}
    tmp = os.path.join(HERE, ".smoke-dry.json")
    with open(tmp, "w") as fh:
        json.dump(dry, fh, sort_keys=True)
    with open(tmp) as fh:
        back = json.load(fh)
    os.remove(tmp)
    expect("production_write_roundtrip", back == dry)

    return failures, log


# --------------------------------------------------------- registered instances
def family_bounds(fid):
    _, lo, hi = FAMILIES[fid]
    return hi  # symmetric families: Wbar_fam = xbar_fam = |hi| (bin: hi=1)


def single_layer_instance(fid, m, n, idx):
    name, lo, hi = FAMILIES[fid]
    rngW = LCG(20261122 + 100000 * fid + idx)
    rngx = LCG(777000000 + 100000 * fid + idx)
    W = [gen_entries(rngW, n, lo, hi) for _ in range(m)]
    x = gen_entries(rngx, n, lo, hi)
    Wbar_fam = xbar_fam = hi  # family bound (bin {0,1}: max = 1)
    K, N = n, n - 1
    M = n * Wbar_fam * xbar_fam
    b = 2 * M + 1
    y_direct = matvec(W, x)
    y_packed, Pw, Z, U, e0, e1 = balanced_apply(W, x, b=b, K=K, N=N, M=M)
    coeffs, _, _ = product_coeffs(W, x, m, n, K, N)
    M_act = max(abs(v) for v in coeffs)
    ident = str(tuple(y_direct)) == str(tuple(y_packed))
    pbits = packed_bits_of(Pw)
    mbytes = matrix_bytes_of(m, n)
    return {
        "family": name, "m": m, "n": n, "idx": idx,
        "params": {"b": b, "K": K, "N": N, "M_fam": M},
        "byte_identical": ident,
        "bound_holds": b >= 2 * M_act + 1,
        "M_act": M_act, "min_base_measured": 2 * M_act + 1,
        "packed_bits": pbits, "matrix_bytes": mbytes,
        "packed_bits_over_matrix_bytes": pbits / mbytes,
        "packed_bytes": math.ceil(pbits / 8) + 32,
        "packed_bytes_over_matrix_bytes": (math.ceil(pbits / 8) + 32) / mbytes,
    }


def two_layer_instance(fid, m1, n1, m2, idx):
    name, lo, hi = FAMILIES[fid]
    rngW1 = LCG(20261122 + 100000 * fid + idx + 7)
    rngW2 = LCG(20261122 + 100000 * fid + idx + 13)
    rngx = LCG(777000000 + 100000 * fid + idx + 3)
    W1 = [gen_entries(rngW1, n1, lo, hi) for _ in range(m1)]
    W2 = [gen_entries(rngW2, m1, lo, hi) for _ in range(m2)]
    x = gen_entries(rngx, n1, lo, hi)
    Wbar_fam = xbar_fam = hi
    y_mid_direct = matvec(W1, x)
    y_direct = matvec(W2, y_mid_direct)

    # (a) fused: pack the composite matrix W = W2.W1
    Wc = matmul(W2, W1)
    Wbar_comp_fam = m1 * hi * hi
    K, N = n1, n1 - 1
    M_fused = n1 * Wbar_comp_fam * xbar_fam
    b_fused = 2 * M_fused + 1
    y_fused, Pwc, *_ = balanced_apply(Wc, x, b=b_fused, K=K, N=N, M=M_fused)
    coeffs, _, _ = product_coeffs(Wc, x, m2, n1, K, N)
    M_act_fused = max(abs(v) for v in coeffs)
    fused_ident = str(tuple(y_direct)) == str(tuple(y_fused))

    # (b) sequential: apply layer 1 packed, extract, repack, apply layer 2
    K1, N1 = n1, n1 - 1
    M1 = n1 * hi * hi
    b1 = 2 * M1 + 1
    y1, Pw1, *_ = balanced_apply(W1, x, b=b1, K=K1, N=N1, M=M1)
    ybar_fam = n1 * hi * hi          # proved bound on |y1|
    K2, N2 = m1, m1 - 1
    M2 = m1 * hi * ybar_fam
    b2 = 2 * M2 + 1
    y2, Pw2, *_ = balanced_apply(W2, y1, b=b2, K=K2, N=N2, M=M2)
    seq_ident = str(tuple(y_direct)) == str(tuple(y2))
    # honest cross-check: layer-1 extraction itself byte-identical
    l1_ident = str(tuple(y_mid_direct)) == str(tuple(y1))

    return {
        "family": name, "m1": m1, "n1": n1, "m2": m2, "idx": idx,
        "params_fused": {"b": b_fused, "K": K, "N": N, "M": M_fused},
        "params_seq": {"b1": b1, "b2": b2},
        "fused_identical": fused_ident,
        "seq_identical": seq_ident,
        "layer1_identical": l1_ident,
        "bound_holds_fused": b_fused >= 2 * M_act_fused + 1,
        "M_act_fused": M_act_fused,
        "min_base_fused_measured": 2 * M_act_fused + 1,
    }


def build_all_instances():
    singles = []
    idx = 0
    for fid in FAMILIES:
        for m in range(2, 9):
            for n in range(2, 9):
                singles.append(single_layer_instance(fid, m, n, idx))
                idx += 1
    twos = []
    idx = 0
    for fid in FAMILIES:
        for m1 in (2, 4, 6, 8):
            for n1 in (2, 4, 6, 8):
                for m2 in (2, 4, 6, 8):
                    twos.append(two_layer_instance(fid, m1, n1, m2, idx))
                    idx += 1
    return singles, twos


# ------------------------------------------------------------------- main run
def main():
    t0 = time.time()
    date_verbatim = subprocess.run(["date"], capture_output=True,
                                   text=True).stdout.strip()
    failures, smoke_log = smoke_battery()
    smoke_ok = not failures
    print("smoke battery: %s" % ("PASS" if smoke_ok else "FAIL %r" % failures))
    if not smoke_ok:
        print("smoke battery failed; registered run ABORTED", file=sys.stderr)
        json.dump({"status": "smoke-fail", "failures": failures,
                   "smoke_log": smoke_log, "date": date_verbatim},
                  open(RESULTS_PATH, "w"), indent=1)
        sys.exit(1)

    singles, twos = build_all_instances()

    # determinism: regenerate everything and compare canonical serialization
    singles2, twos2 = build_all_instances()
    determinism = (json.dumps(singles, sort_keys=True) ==
                   json.dumps(singles2, sort_keys=True) and
                   json.dumps(twos, sort_keys=True) ==
                   json.dumps(twos2, sort_keys=True))

    n_single = len(singles)
    a_single = sum(1 for r in singles if r["byte_identical"])
    bound_viol = sum(1 for r in singles if not r["bound_holds"])
    b_count = sum(1 for r in singles
                  if r["packed_bits"] >= r["matrix_bytes"])
    b_frac = b_count / n_single
    n_two = len(twos)
    a_two = sum(1 for r in twos if r["fused_identical"] and
                r["seq_identical"] and r["layer1_identical"])
    bound_viol_two = sum(1 for r in twos if not r["bound_holds_fused"])

    ratios = [r["packed_bits_over_matrix_bytes"] for r in singles]
    ratios_bb = [r["packed_bytes_over_matrix_bytes"] for r in singles]
    slack = [r["params"]["b"] - r["min_base_measured"] for r in singles]
    ratios_fused_slack = [r["params_fused"]["b"] -
                           r["min_base_fused_measured"] for r in twos]

    bar_A = (a_single == n_single and a_two == n_two and
             bound_viol == 0 and bound_viol_two == 0)
    bar_B = b_frac >= 0.80

    date_end = subprocess.run(["date"], capture_output=True,
                              text=True).stdout.strip()
    wall = time.time() - t0

    summary = {
        "status": "ok",
        "date_start_verbatim": date_verbatim,
        "date_end_verbatim": date_end,
        "wall_seconds": wall,
        "smoke": {"ok": smoke_ok, "log": smoke_log},
        "counts": {"single": n_single, "two_layer": n_two},
        "bar_A_exact_composition": {
            "registers": bar_A,
            "single_layer_identical": a_single, "single_total": n_single,
            "two_layer_identical": a_two, "two_total": n_two,
            "bound_violations": bound_viol + bound_viol_two,
            "byte_identity_rate": (a_single + a_two) / (n_single + n_two),
        },
        "bar_B_no_compression": {
            "registers": bar_B,
            "packed_bits_ge_matrix_bytes_count": b_count,
            "fraction": b_frac,
        },
        "packed_vs_matrix": {
            "bits_over_bytes_min": min(ratios), "bits_over_bytes_max": max(ratios),
            "bytes_over_bytes_min": min(ratios_bb),
            "bytes_over_bytes_max": max(ratios_bb),
        },
        "base_bounds": {
            "proved_formula": "b >= 2*n*Wbar_fam*xbar_fam + 1",
            "single_used_b_range": [min(r["params"]["b"] for r in singles),
                                    max(r["params"]["b"] for r in singles)],
            "single_min_base_measured_range":
                [min(r["min_base_measured"] for r in singles),
                 max(r["min_base_measured"] for r in singles)],
            "fused_used_b_range": [min(r["params_fused"]["b"] for r in twos),
                                    max(r["params_fused"]["b"] for r in twos)],
            "fused_min_base_measured_range":
                [min(r["min_base_fused_measured"] for r in twos),
                 max(r["min_base_fused_measured"] for r in twos)],
            "slack_single_min": min(slack), "slack_single_max": max(slack),
            "slack_fused_min": min(ratios_fused_slack),
            "slack_fused_max": max(ratios_fused_slack),
        },
        "determinism": determinism,
        "instances_single": singles,
        "instances_two_layer": twos,
    }
    with open(RESULTS_PATH, "w") as fh:
        json.dump(summary, fh, indent=1, sort_keys=True)
    # production-write round-trip check on the real artifact
    with open(RESULTS_PATH) as fh:
        back = json.load(fh)
    assert back == json.loads(json.dumps(summary, sort_keys=True))
    print("registered run complete: single=%d two=%d barA=%s barB=%s "
          "determinism=%s wall=%.1fs" % (n_single, n_two, bar_A, bar_B,
                                         determinism, wall))


if __name__ == "__main__":
    main()
