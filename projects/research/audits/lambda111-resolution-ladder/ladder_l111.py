#!/usr/bin/env python3
"""λ111 (unit 127) — W4-3 SEED TEST executor: the certified resolution
ladder r(N) on the frozen exp-024 45-net cohort.

PREREGISTRATION (binding, frozen at commit ba926bc — read
audits/lambda111-resolution-ladder/report.md FIRST):
  - rationalization convention: rat_g(v) = floor(g·v + 1/2)/g (ties
    toward +inf), |rat_g(v) - v| <= 1/(2g) exactly;
  - certification predicate (PRIMARY): CERT(g,N) iff
    d*_g <= delta_D^{(g)} (F1, the delta-tube face) AND
    d*_g <= 1/16 (F2, the frozen G-2 gate), d*_g = exact drift on
    the frozen 64x64 probe grid between core_g and the float twin;
  - r(N) := min{g in {2..256} : CERT(g,N)};
    SECONDARY (descriptive, no bars): r_cf(N) := min{g in LADDER :
    delta_D^{(g)} <= 1/16} (inf if none);
  - LADDER = {2,4,8,16,32,64,128,256,512,1024}; primary exact faces
    on {2..256}; closed-form constants on the full LADDER;
  - bars: HEADROOM iff #{r(N) <= 64} >= strict majority of the
    completed denominator; FLOOR iff #{r(N) = 256} >= same; else
    MIXED; positive control: r(N) <= 256 for ALL nets or verdict =
    MACHINERY-ANOMALY (bars not adjudicated);
  - verification V0-V5 per the prereg; V0 (the lambda-96 hand-pair,
    at g=256 anchor 269091/134217728 and the NEW grid level g=64,
    frozen hand value 271023/33554432) runs BEFORE any census bar is
    read;
  - budget fallback (declared, never silent): (1) fresh battery to
    the 33x33 odd subgrid; (2) drop the random stratum; (3) halve
    the trained stratum in frozen tag order.

PROVENANCE (never import probe_l92.py — not imported; all engine
code below is COPIED from frozen sources with this dated note):
  - Engine E1 transfer_constants_g: copied term-for-term from the
    FROZEN exp-054 implementation run_exp054.py:415-453
    (experiments/exp-054-h016-trained-differential/, frozen at
    registration; lambda-96-accepted), with the SINGLE frozen
    generalization q := 1/(2g) at every site where the frozen code
    hard-codes 1/512 (sites enumerated in the prereg report.md
    §1.2). Dated copy: 2026-11-21, this lane.
  - Engine E2 hand_delta_g: the interval-structured independent
    transcription, copied from H018's frozen seed battery
    audits/scratch-h018-delta-census/h018_delta_census.py:110-151
    (dated 2026-11-21; itself written from the H016B §2.3 lemma
    statement, NOT from the production code), generalized
    q = F(1,512) -> q = F(1, 2g). Dated copy: 2026-11-21, this lane.
  - The lambda-96 hand pair (V0): copied from the FROZEN battery
    case B3(i) run_exp054.py:1460-1502. Dated copy: 2026-11-21.
  - rat_g: the exp-024 registered tie rule census.py:219-223
    (floor(256v+1/2)/256) generalized to denominator g — same tie
    convention, exact Fractions.
  - hand_rat_g / hand_forward (the second-engine evaluation path):
    literal Fraction arithmetic written from the net definition
    (H018's B9 pattern), independent of rp.forward / net_eval.
  - cohort rebuild + joins: the FROZEN production path imported as
    libraries (exp-054 rebuild_net/cohort_spec; exp-024 census.py),
    the same import pattern as H018's frozen seed script. The
    exp-054 census itself is NOT launched (LAUNCHED stays False).

Exact Fractions throughout; int floor via math.floor on Fractions
(exact); no float arithmetic in any certification quantity.
"""

import importlib.util
import contextlib
import io
import json
import math
import os
import sys
import time
from fractions import Fraction as F

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
EXP054 = os.path.join(ROOT, "experiments", "exp-054-h016-trained-differential")
EXP024 = os.path.join(ROOT, "experiments", "exp-024-trained-net-scale-probe")

# ---------------------------------------------------------------------
# frozen constants (prereg)
# ---------------------------------------------------------------------
LADDER = [2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]   # full (closed-form)
PRIMARY_RUNGS = [2, 4, 8, 16, 32, 64, 128, 256]       # exact-grid faces
TAU_G2 = F(1, 16)                                     # the frozen G-2 gate
DLO, DHI = F(-2), F(2)                                # the frozen box D
WLO, WHI = F(-4), F(4)                                # (slice joins only)
BUDGET_SECONDS = 900.0                                # 15-min prereg trigger
PILOT = int(os.environ.get("L111_PILOT", "0"))        # 0 = full run

# the frozen lambda-96 hand-pair values (V0 anchors)
HANDPAIR_D256 = F(269091, 134217728)
HANDPAIR_W256 = F(269779, 134217728)
HANDPAIR_D64 = F(271023, 33554432)     # prereg-pinned NEW-grid hand value


def _load(name, path):
    """The H018 frozen loader pattern (stdout-shielded, SystemExit-safe)."""
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


e054 = _load("e054_lib", os.path.join(EXP054, "run_exp054.py"))
cen = e054.cen          # the exp-024 census module (frozen conventions)
net_eval = e054.net_eval   # production ground-truth exact evaluator
rp = e054.rp            # the reps Net class

# ---------------------------------------------------------------------
# check contract (exp-024 G-3 discipline, H018 pattern)
# ---------------------------------------------------------------------
N_CHECKS = [0]
FAILS = []


def check(tag, ok, detail=""):
    N_CHECKS[0] += 1
    status = "PASS" if ok else "FAIL"
    print(f"  [{tag}]  {status}  {detail}")
    if not ok:
        FAILS.append(tag)
    return ok


# ---------------------------------------------------------------------
# the rationalization convention (prereg §1.1) — two independent paths
# ---------------------------------------------------------------------
def rat_g(v, g):
    """E1 path: the exp-024 tie rule generalized (census.py:219-223
    pattern): floor(g·v + 1/2)/g, ties toward +inf. Exact Fractions."""
    x = F(float(v)) * g + F(1, 2)
    return F(int(x // 1), 1) / g


def hand_rat_g(v, g):
    """E2 path: math.floor on the exact Fraction (independent code)."""
    return F(math.floor(F(float(v)) * g + F(1, 2)), g)


def core_layers_g(Ws, bs, g):
    """core_g layers: every float64 parameter through rat_g."""
    return [([[rat_g(x, g) for x in row] for row in W],
             [rat_g(x, g) for x in b]) for (W, b) in zip(Ws, bs)]


def hand_core_layers_g(Ws, bs, g):
    """the hand-rationalized twin (E2 path)."""
    return [([[hand_rat_g(x, g) for x in row] for row in W],
             [hand_rat_g(x, g) for x in b]) for (W, b) in zip(Ws, bs)]


def net_from_layers(sizes, layers):
    return rp.Net(list(sizes), layers)


# ---------------------------------------------------------------------
# Engine E1: transfer_constants_g — the frozen exp-054 §2.3 formula
# (run_exp054.py:415-453) with q := 1/(2g) substituted at every
# hard-coded 1/512 site (prereg §1.2). Dated copy 2026-11-21.
# ---------------------------------------------------------------------
def _corners(lo, hi):
    return ((lo, lo), (lo, hi), (hi, lo), (hi, hi))


def transfer_constants_g(Ws, bs, lo, hi, g):
    q = F(1, 2 * g)
    rho = 2 * F(hi)
    eps1 = (rho + 1) * q
    W1 = [[F(float(x)) for x in r] for r in Ws[0]]
    b1 = [F(float(x)) for x in bs[0]]
    A1 = []
    for j in range(len(W1)):
        best = F(0)
        for (cx, cy) in _corners(lo, hi):
            v = W1[j][0] * cx + W1[j][1] * cy + b1[j]
            if v < 0:
                v = -v
            if v > best:
                best = v
        A1.append(best)
    W2 = [[F(float(x)) for x in r] for r in Ws[1]]
    b2 = [F(float(x)) for x in bs[1]]
    eps2_k, A2 = [], []
    for k in range(len(W2)):
        s = sum(A1[j] + eps1 for j in range(len(W1)))
        eps2_k.append(s * q
                      + eps1 * sum(abs(W2[k][j]) for j in range(len(W1)))
                      + q)
        A2.append(sum(abs(W2[k][j]) * A1[j] for j in range(len(W1)))
                  + abs(b2[k]))
    eps2 = max(eps2_k)
    W3 = [F(float(x)) for x in Ws[2][0]]
    delta = (sum(A2[k] + eps2 for k in range(len(W2))) * q
             + eps2 * sum(abs(w) for w in W3) + q)
    return {"rho": rho, "eps1": eps1, "A1": A1, "eps2_k": eps2_k,
            "A2": A2, "eps2": eps2, "delta": delta}


# ---------------------------------------------------------------------
# Engine E2: hand_delta_g — the interval-structured literal
# transcription, copied from H018's frozen hand_delta
# (audits/scratch-h018-delta-census/h018_delta_census.py:110-151,
# dated 2026-11-21) with q = F(1,512) -> F(1, 2g).
# Dated copy 2026-11-21, this lane.
# ---------------------------------------------------------------------
def hand_delta_g(Ws, bs, lo, hi, g):
    two = F(2)
    q = F(1, 2 * g)
    rho = two * F(hi)
    eps1 = (rho + 1) * q
    W1 = [[F(float(x)) for x in r] for r in Ws[0]]
    b1 = [F(float(x)) for x in bs[0]]
    A1 = []
    for j in range(len(W1)):
        a_, b_ = W1[j]
        lo_j = min(a_ * lo, a_ * hi) + min(b_ * lo, b_ * hi) + b1[j]
        hi_j = max(a_ * lo, a_ * hi) + max(b_ * lo, b_ * hi) + b1[j]
        A1.append(max(abs(lo_j), abs(hi_j)))
    W2 = [[F(float(x)) for x in r] for r in Ws[1]]
    b2 = [F(float(x)) for x in bs[1]]
    h1n = len(W1)
    eps2_list = []
    A2 = []
    for k in range(len(W2)):
        row = W2[k]
        rat_err = (sum(A1[j] + eps1 for j in range(h1n))) * q + q
        prop_err = eps1 * sum(abs(w) for w in row)
        eps2_list.append(rat_err + prop_err)
        A2.append(sum(abs(row[j]) * A1[j] for j in range(h1n))
                  + abs(b2[k]))
    eps2 = max(eps2_list)
    W3 = [F(float(x)) for x in Ws[2][0]]
    rat_err_out = (sum(A2[k] + eps2 for k in range(len(W2)))) * q + q
    prop_out = eps2 * sum(abs(w) for w in W3)
    return rat_err_out + prop_out


# ---------------------------------------------------------------------
# the second-engine exact evaluator: literal forward arithmetic,
# independent of rp.forward / net_eval (H018's B9 pattern).
# ---------------------------------------------------------------------
def hand_forward(layers, x):
    a = [F(x[0]), F(x[1])]
    L = len(layers)
    for i, (W, b) in enumerate(layers):
        out = []
        for j in range(len(W)):
            z = sum(F(W[j][k]) * a[k] for k in range(len(a))) + F(b[j])
            if i < L - 1 and z < 0:
                z = F(0)
            out.append(z)
        a = out
    return a[0]


# ---------------------------------------------------------------------
# V0 — the lambda-96 hand pair (frozen battery B3(i),
# run_exp054.py:1460-1502; dated copy 2026-11-21) at the anchor rung
# g=256 and the NEW grid level g=64. Runs BEFORE any census bar.
# ---------------------------------------------------------------------
def v0_handpair():
    print("== V0: the lambda-96 hand-pair re-verification "
          "(before any census bar) ==")
    WsH = [np.array([[3 / 512, 5 / 512]]), np.array([[7 / 512]]),
           np.array([[11 / 512]])]
    bsH = [np.array([1 / 512]), np.array([0]),
           np.array([13 / 512])]
    ok = True
    # per-weight rounding at g=256: every NONZERO hand weight is an
    # odd multiple of 1/512 — an exact tie, resolved toward +inf
    per_w = [abs(rat_g(float(x), 256) - F(float(x)))
             for W, b in zip(WsH, bsH)
             for x in list(W.ravel()) + list(b)]
    per_w_nz = [d for d in per_w if d != 0]
    ok &= check("V0[tie256]", max(per_w) == F(1, 512)
                and all(d == F(1, 512) for d in per_w_nz)
                and len(per_w_nz) == 6,
                "every nonzero hand weight an exact tie at 1/512")
    # per-weight rounding bound at the NEW level g=64
    per_w64 = [abs(rat_g(float(x), 64) - F(float(x)))
               for W, b in zip(WsH, bsH)
               for x in list(W.ravel()) + list(b)]
    ok &= check("V0[bound64]", max(per_w64) <= F(1, 128),
                f"max |rat_64(v)-v| = {max(per_w64)} <= 1/128")
    ok &= check("V0[rat paths]", all(
        rat_g(float(x), g) == hand_rat_g(float(x), g)
        for g in (64, 256)
        for W, b in zip(WsH, bsH)
        for x in list(W.ravel()) + list(b)),
        "E1 rat_g == E2 hand_rat_g on every hand weight")
    # anchor rung g=256: BOTH engines == the frozen lambda-96 values,
    # and == the frozen production entry point
    dD256_e1 = transfer_constants_g(WsH, bsH, DLO, DHI, 256)["delta"]
    dD256_e2 = hand_delta_g(WsH, bsH, DLO, DHI, 256)
    dW256_e1 = transfer_constants_g(WsH, bsH, WLO, WHI, 256)["delta"]
    dW256_e2 = hand_delta_g(WsH, bsH, WLO, WHI, 256)
    dD256_prod = e054.delta_box(WsH, bsH, DLO, DHI)
    dW256_prod = e054.delta_box(WsH, bsH, WLO, WHI)
    ok &= check("V0[anchor D]",
                dD256_e1 == dD256_e2 == HANDPAIR_D256 == dD256_prod,
                f"delta_D^256 == {HANDPAIR_D256} "
                f"(E1, E2, frozen lambda-96, production)")
    ok &= check("V0[anchor W]",
                dW256_e1 == dW256_e2 == HANDPAIR_W256 == dW256_prod,
                f"delta_W^256 == {HANDPAIR_W256}")
    # NEW grid level g=64: BOTH engines == the prereg-pinned hand value
    dD64_e1 = transfer_constants_g(WsH, bsH, DLO, DHI, 64)["delta"]
    dD64_e2 = hand_delta_g(WsH, bsH, DLO, DHI, 64)
    ok &= check("V0[new-grid D64]",
                dD64_e1 == dD64_e2 == HANDPAIR_D64,
                f"delta_D^64 == {HANDPAIR_D64} (E1 == E2 == "
                f"prereg hand derivation)")
    # brute probe-grid corroboration at g=64 (both sides exact)
    sizesH = [2, 1, 1, 1]
    nfH = cen.net_from_float(sizesH, WsH, bsH)
    c64H = net_from_layers(sizesH, core_layers_g(WsH, bsH, 64))
    brute = max(abs(net_eval(c64H, (a, b)) - net_eval(nfH, (a, b)))
                for a in cen.GRID for b in cen.GRID)
    ok &= check("V0[brute64]", brute <= dD64_e1,
                f"brute exact-grid drift {brute} <= delta_D^64")
    # second-engine evaluation agreement on the hand pair
    pts = [(cen.GRID[0], cen.GRID[0]), (cen.GRID[31], cen.GRID[17]),
           (cen.GRID[63], cen.GRID[63])]
    ok &= check("V0[handfwd]", all(
        hand_forward(c64H.layers, p) == net_eval(c64H, p)
        and hand_forward(nfH.layers, p) == net_eval(nfH, p)
        for p in pts),
        "hand_forward == net_eval on the hand pair (spot points)")
    return ok


# ---------------------------------------------------------------------
# the cohort ladder pass
# ---------------------------------------------------------------------
def fresh_grid(sub):
    """The prereg fresh grid: x = -2 + 4i/65, i = 1..63 (63x63,
    provably disjoint from the frozen 64x64 probe grid). sub=2 (odd
    subgrid, fallback (1)): i odd only -> 32x32."""
    ax = [DLO + F(4 * i, 65) for i in range(1, 64)]
    if sub == 2:
        ax = [DLO + F(4 * i, 65) for i in range(1, 64, 2)]
    return [(a, b) for a in ax for b in ax]


def d_star_on_grid(core_net, float_vals):
    """d*_g: exact drift over the frozen probe grid (production
    net_eval on the core; float values cached per net). Returns
    (d_star, witness point)."""
    best = F(-1)
    wit = None
    for a in cen.GRID:
        for b in cen.GRID:
            v = abs(net_eval(core_net, (a, b)) - float_vals[(a, b)])
            if v > best:
                best = v
                wit = (a, b)
    return best, wit


def ladder_pass(tag, stratum, task, ai, si, seed, frozen_rec,
                slice_rec, fresh_sub, log):
    """The full per-net ladder pass per the frozen prereg."""
    t0 = time.time()
    net, Ws, bs, fm, float_net = e054.rebuild_net(
        tag, stratum, task, ai, si, seed)
    sizes = cen.ARCHS[ai]
    rec = {"net": tag, "stratum": stratum, "rungs": {}, "anomaly": None}

    # ---- V2 joins (assert-class; mismatch = machinery anomaly) ----
    if stratum == "trained":
        if not check(f"join[mse:{tag}]", fm == frozen_rec["final_mse"],
                     f"final_mse byte-join ({fm})"):
            rec["anomaly"] = "final_mse join FAILED"
            return rec, time.time() - t0
    dr = e054.drift_f_for(stratum, net, Ws, bs)
    if not check(f"join[drift:{tag}]", dr == frozen_rec["drift_f"],
                 f"drift_f byte-join ({dr})"):
        rec["anomaly"] = "drift_f join FAILED"
        return rec, time.time() - t0

    # core_256 must equal the frozen rebuilt net for trained strata
    c256 = core_layers_g(Ws, bs, 256)
    if stratum == "trained":
        same = all(
            c256[i][0][j][k] == net.layers[i][0][j][k]
            for i in range(len(c256))
            for j in range(len(c256[i][0]))
            for k in range(len(c256[i][0][j]))) and all(
            c256[i][1][j] == net.layers[i][1][j]
            for i in range(len(c256))
            for j in range(len(c256[i][1])))
        if not check(f"join[core256:{tag}]", same,
                     "rat_g(v,256) == frozen rationalized layers"):
            rec["anomaly"] = "core_256 layer mismatch vs frozen net"
            return rec, time.time() - t0

    # ---- V1: two-engine closed-form constants, full LADDER ------
    deltas = {}
    for g in LADDER:
        e1 = transfer_constants_g(Ws, bs, DLO, DHI, g)["delta"]
        e2 = hand_delta_g(Ws, bs, DLO, DHI, g)
        if e1 != e2:
            rec["anomaly"] = f"E1 != E2 at g={g}"
            check(f"V1[{tag}:g{g}]", False, "engine divergence")
            return rec, time.time() - t0
        deltas[g] = e1
    rec["delta_D_by_g"] = {str(g): str(v) for g, v in deltas.items()}
    # g=256 reduces to the frozen production constants
    prod256 = e054.transfer_constants(Ws, bs, DLO, DHI)["delta"]
    if not check(f"V1[prod256:{tag}]", deltas[256] == prod256,
                 "g=256 generalization == frozen production delta_D"):
        rec["anomaly"] = "g=256 != production delta_D"
        return rec, time.time() - t0

    # secondary closed-form ladder (descriptive, no bars)
    r_cf = None
    for g in LADDER:
        if deltas[g] <= TAU_G2:
            r_cf = g
            break
    rec["r_cf_secondary"] = r_cf

    # ---- the exact-grid faces on the primary rungs ----
    float_vals = {}
    for a in cen.GRID:
        for b in cen.GRID:
            float_vals[(a, b)] = net_eval(float_net, (a, b))
    certs = {}
    d_star = {}
    witnesses = {}
    for g in PRIMARY_RUNGS:
        core_net = net_from_layers(sizes, core_layers_g(Ws, bs, g))
        d, wit = d_star_on_grid(core_net, float_vals)
        d_star[g] = d
        f1 = d <= deltas[g]
        f2 = d <= TAU_G2
        certs[g] = bool(f1 and f2)
        rec["rungs"][str(g)] = {
            "delta_D_cf": str(deltas[g]), "d_star": str(d),
            "F1_tube": bool(f1), "F2_G2": bool(f2),
            "cert": bool(f1 and f2)}
        if not f1:
            # assert-class: the lemma guarantees this cannot happen
            rec["anomaly"] = (f"F1 VIOLATION at g={g}: d*={d} > "
                              f"delta_D={deltas[g]} (lemma arithmetic "
                              f"bug — machinery anomaly)")
            check(f"F1[{tag}:g{g}]", False,
                  "d* EXCEEDS the closed-form tube (assert-class)")
            return rec, time.time() - t0
        if not f2:
            witnesses[g] = {"point": [str(wit[0]), str(wit[1])],
                             "value": str(d)}
    rec["d_star_by_g"] = {str(g): str(v) for g, v in d_star.items()}
    rec["failure_witnesses"] = {str(g): w for g, w in witnesses.items()}

    # r(N) = min certified rung; positive control = 256 certifies
    certified = [g for g in PRIMARY_RUNGS if certs[g]]
    if not certified:
        rec["anomaly"] = ("NO certified rung (positive control "
                          "FAILS at 256: d*_256 = "
                          f"{d_star[256]} > 1/16)")
        rec["r"] = None
        return rec, time.time() - t0
    r = min(certified)
    rec["r"] = r
    rec["r_bits"] = int(math.log2(r)) + 1   # grid bits + sign (descriptive)

    # non-monotonicity of the per-rung map (recorded, never massaged)
    nonmono = [(g1, g2) for g1 in PRIMARY_RUNGS for g2 in PRIMARY_RUNGS
               if g1 < g2 and certs[g1] and not certs[g2]]
    rec["non_monotone_pairs"] = [[a, b] for a, b in nonmono]

    # ---- V3: fresh-point second-engine battery at r(N) + 256 -----
    fg = fresh_grid(fresh_sub)
    ff_max = {}
    for g in sorted(set([r, 256])):
        hc = hand_core_layers_g(Ws, bs, g)
        if hc != core_layers_g(Ws, bs, g):
            rec["anomaly"] = f"hand-rationalized layers != core at g={g}"
            check(f"V3[layers:{tag}:g{g}]", False, "layer-set mismatch")
            return rec, time.time() - t0
        worst = F(0)
        wpt = None
        for (a, b) in fg:
            v = abs(hand_forward(hc, (a, b))
                    - hand_forward(float_net.layers, (a, b)))
            if v > worst:
                worst = v
                wpt = (a, b)
        if wpt is None:
            # all fresh drifts are exactly 0 (e.g. an on-grid net at
            # this rung): no argmax point exists; record the first
            # fresh point with the zero value
            wpt = fg[0]
        if worst > deltas[g]:
            rec["anomaly"] = (f"V3 TUBE VIOLATION at g={g}: fresh "
                              f"drift {worst} > delta_D {deltas[g]}")
            check(f"V3[tube:{tag}:g{g}]", False,
                  "fresh-point drift EXCEEDS the closed-form tube")
            return rec, time.time() - t0
        ff_max[g] = {"max_fresh_drift": str(worst),
                     "le_G2": bool(worst <= TAU_G2),
                     "point": [str(wpt[0]), str(wpt[1])]}
    rec["fresh_battery"] = {str(g): v for g, v in ff_max.items()}
    check(f"V3[tube:{tag}]", True,
          f"fresh battery within the tube at rungs "
          f"{sorted(set([r, 256]))} (max fresh drift "
          f"{min(F(v['max_fresh_drift']) for v in ff_max.values())}"
          f" .. {max(F(v['max_fresh_drift']) for v in ff_max.values())})")
    # second-engine agreement spot-asserts (both nets, fixed points)
    spot = [(cen.GRID[0], cen.GRID[0]), (cen.GRID[31], cen.GRID[31]),
            (cen.GRID[63], cen.GRID[17])]
    core_r = net_from_layers(sizes, core_layers_g(Ws, bs, r))
    ok_spot = all(
        hand_forward(core_r.layers, p) == net_eval(core_r, p)
        and hand_forward(float_net.layers, p) == net_eval(float_net, p)
        for p in spot)
    check(f"V3[agree:{tag}]", ok_spot,
          "hand_forward == net_eval (spot points, both nets)")

    # ---- V4: exhibited failure points, re-verified by hand path --
    for g, w in sorted(witnesses.items()):
        (a, b) = (F(w["point"][0]), F(w["point"][1]))
        hc = hand_core_layers_g(Ws, bs, g)
        hv = abs(hand_forward(hc, (a, b))
                 - hand_forward(float_net.layers, (a, b)))
        ok_w = (hv == F(w["value"])) and hv > TAU_G2
        check(f"V4[wit:{tag}:g{g}]", ok_w,
              f"witness ({a}, {b}): |drift| = {hv} > 1/16 "
              f"(hand-path re-verified, exact)")
        if not ok_w:
            rec["anomaly"] = f"witness re-verification FAILED at g={g}"
    # ---- V2 battery-slice byte-joins (bump/pwl3 anchors) --------
    if slice_rec is not None:
        tr = slice_rec["transfer"]
        check(f"slice[d*:{tag}]", str(d_star[256])
              == tr["d_star_exact"], "d*_256 byte-join to frozen slice")
        check(f"slice[delta_D:{tag}]", str(deltas[256])
              == tr["delta_D"], "delta_D^256 byte-join to frozen slice")
        if "delta_W" in tr:
            dw_e1 = transfer_constants_g(Ws, bs, WLO, WHI, 256)["delta"]
            dw_e2 = hand_delta_g(Ws, bs, WLO, WHI, 256)
            check(f"slice[delta_W:{tag}]",
                  dw_e1 == dw_e2 == F(tr["delta_W"]),
                  "delta_W^256 byte-join to frozen slice (E1 == E2)")

    log(f"[{tag}] r={r} r_cf={r_cf} d*_256={float(d_star[256]):.4g} "
        f"delta_D^256={float(deltas[256]):.4g}")
    return rec, time.time() - t0


# ---------------------------------------------------------------------
# main
# ---------------------------------------------------------------------
def main():
    t_start = time.time()
    print("lambda-111 W4-3 certified resolution ladder — executor "
          "(prereg frozen at commit ba926bc; PROVISIONAL per §28)")
    battery_ok = v0_handpair()
    if not battery_ok:
        print("V0 FAILED — no census output (G3 abort). Fails:",
              FAILS)
        json.dump({"v0": "FAIL", "fails": FAILS},
                  open(os.path.join(HERE, "results-l111.json"), "w"),
                  indent=1)
        raise SystemExit(1)

    run3 = json.load(open(os.path.join(
        EXP024, "results", "results-run3.json")))
    slice_json = json.load(open(os.path.join(
        EXP054, "results", "results-e054-battery-slice.json")))
    spec = e054.cohort_spec()          # 36 trained + 9 random, frozen
    if PILOT:
        spec = spec[:PILOT]

    # battery-slice byte-join targets (V2)
    sl = slice_json["cohort_records"]

    records = []
    fresh_sub = 1                      # full 63x63 (fallback: 2)
    n_done = 0
    elapsed_before = time.time() - t_start
    per_net_cost = None
    skip_random = False
    trained_tags = [s for s in spec if s[1] == "trained"]
    rnd_tags = [s for s in spec if s[1] == "random"]

    print(f"\n== cohort ladder pass ({len(spec)} nets; V0 "
          f"{elapsed_before:.1f}s) ==")
    for (tag, stratum, task, ai, si, seed) in spec:
        # ---- prereg budget fallbacks (declared, never silent) ----
        if n_done >= 5:
            proj = (time.time() - t_start - elapsed_before) / n_done \
                * len(spec)
            if proj > BUDGET_SECONDS:
                if fresh_sub == 1:
                    fresh_sub = 2
                    print("  [BUDGET] fallback (1): fresh battery -> "
                          "33x33 odd subgrid (projected "
                          f"{proj:.0f}s > {BUDGET_SECONDS:.0f}s)")
                elif stratum == "random" and not skip_random:
                    skip_random = True
                    print("  [BUDGET] fallback (2): random stratum "
                          "DROPPED (projected "
                          f"{proj:.0f}s); bars recompute on the "
                          "completed denominator; full census "
                          "declared as follow-up")
                # fallback (3) would halve the trained stratum; the
                # projection is re-checked each net and recorded if
                # ever needed (declared, never silent).
        if stratum == "random" and skip_random:
            continue

        frozen_rec = run3[stratum][tag]
        rec, secs = ladder_pass(tag, stratum, task, ai, si, seed,
                                frozen_rec, sl.get(tag), fresh_sub,
                                print)
        rec["seconds_meta"] = round(secs, 2)
        records.append(rec)
        n_done += 1

        if PILOT and n_done >= PILOT:
            break

    # ---- adjudication (frozen bars) ------------------------------
    print("\n== adjudication (bars frozen at the skeleton commit) ==")
    anomalies = [r for r in records if r.get("anomaly")]
    done = [r for r in records if r.get("r") is not None]
    n_denom = len(records)
    majority = n_denom // 2 + 1
    head = sum(1 for r in done if r["r"] <= 64)
    floor = sum(1 for r in done if r["r"] == 256)
    bits_hist = {}
    for r in done:
        bits_hist[r["r"]] = bits_hist.get(r["r"], 0) + 1
    verdict = None
    if anomalies:
        verdict = ("MACHINERY-ANOMALY (positive control / assert-"
                   "class face failed on %d net(s): %s — bars NOT "
                   "adjudicated, recorded honestly)"
                   % (len(anomalies),
                      "; ".join("%s: %s" % (r["net"], r["anomaly"])
                                for r in anomalies)))
    elif head >= majority:
        verdict = ("BAR-HEADROOM (r(N) <= 64 on %d/%d >= majority "
                   "%d): certified-storage headroom is REAL — the "
                   "exact certificates survive grids coarser than "
                   "the 1/256 training convention on a majority of "
                   "the cohort" % (head, n_denom, majority))
    elif floor >= majority:
        verdict = ("BAR-FLOOR (r(N) = 256 on %d/%d >= majority %d): "
                   "the certification needs the full training "
                   "resolution on a majority — the certified-storage "
                   "question CLOSES at the floor (an honest negative; "
                   "the boundary-theory datum)"
                   % (floor, n_denom, majority))
    else:
        verdict = ("MIXED (neither bar: r <= 64 on %d/%d, r = 256 on "
                   "%d/%d, majority %d) — the per-net ladder tables "
                   "are the finding; no post-hoc refinement"
                   % (head, n_denom, floor, n_denom, majority))

    r_hist_str = ", ".join(f"g={g}: {bits_hist.get(g, 0)}"
                           for g in PRIMARY_RUNGS)
    print(f"  denominator: {n_denom} (majority = {majority})")
    print(f"  r(N) histogram: {r_hist_str}")
    print(f"  headroom count (r <= 64): {head}; floor count "
          f"(r = 256): {floor}")
    rcf = [r.get("r_cf_secondary") for r in records]
    rcf_inf = sum(1 for v in rcf if v is None)
    rcf_256plus = sum(1 for v in rcf if v is not None and v >= 256)
    print(f"  SECONDARY closed-form ladder (descriptive, no bars): "
          f"r_cf >= 256 on {rcf_256plus}/{n_denom}, r_cf = inf on "
          f"{rcf_inf}/{n_denom}")
    nonmono_total = sum(len(r.get("non_monotone_pairs", []))
                         for r in records)
    print(f"  non-monotone (cert at coarser, fail at finer) pairs: "
          f"{nonmono_total} (recorded, never massaged)")
    print(f"\nVERDICT: {verdict}")

    out = {"prereg_commit": "ba926bc",
           "v0": "PASS" if battery_ok else "FAIL",
           "records": records, "n_checks": N_CHECKS[0],
           "fails": FAILS, "counts": {
               "denominator": n_denom, "majority": majority,
               "headroom_r_le_64": head, "floor_r_eq_256": floor,
               "r_histogram": {str(g): bits_hist.get(g, 0)
                               for g in PRIMARY_RUNGS},
               "non_monotone_pairs": nonmono_total,
               "r_cf_inf": rcf_inf,
               "r_cf_ge_256": rcf_256plus},
           "fresh_sub_fallback": fresh_sub,
           "random_dropped": skip_random,
           "verdict": verdict,
           "wall_seconds_meta": round(time.time() - t_start, 1)}
    json.dump(out, open(os.path.join(HERE, "results-l111.json"), "w"),
              indent=1)
    print(f"\nchecks run: {N_CHECKS[0]}; FAILS: {FAILS if FAILS else 'none'}")
    print(f"wall: {out['wall_seconds_meta']}s")
    if FAILS:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
