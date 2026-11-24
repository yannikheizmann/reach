#!/usr/bin/env python3
"""Exp-020 REGISTERED RUN: the systematic d=3 wall inventory.

Implements the FROZEN registration (README.md, commit 27ce43e, with
the §0 correction log E-020-pre-1/pre-2, E-020-1/2/3/4) exactly:

  Part A (408 nets) — embedded nu-family vs the REGISTERED exp-017
    artifacts (P-A1 per, P-A2 glued+M, P-A3 P_R^3==P_R^2) + the
    E-020-pre-1 M formula (P-A0) + the fresh frozen-tropics
    certified-big addendum (P-A4) + P-A5 MEASURABILITY (E-020-3
    formalization): signature constant within every (census class,
    nu-piece) key; every grid-adjacent change-pair crosses a key
    boundary; w-mirror.

  Part B (408 nets) — tilted-3D N3: shadow reduction vs frozen
    tropics on the STRETCHED box [−2,2]×[−4,4] (P-B1), M equality
    d3mach == formula == tropics certified (P-B2), global layer ==
    d=2 global incl. registered P_R^2 (P-B3), P-B4 MEASURABILITY
    with the STRETCHED class map (corner wall MOVED to
    nu > (delta−2|w|)/4; on-wall nets keep the below-wall class),
    P-B5 strata (1,4,1/2) and (−1,4,1/2) at the below-wall tuple.

  Part C (136 nets, w=1) — non-prism N3c vs the frozen §4.1/§4.2/
    §4.2b analytic map (pc_pred, incl. the E-020-1 external Q-law):
    P-C1 the nine frozen witness/stratum tuples EXACTLY; the §4.1
    criteria on all 136 (map equality); P-C3 structural facts;
    P-C4 nu=0/nu=1 mechanisms on internal rows; P-C2 MEASURABILITY
    with regime keys (neg/int/edge+/ext × cmp3(nu,0), cmp3(nu,1),
    ext: cmp3(nu,nu_d), cmp3(nu,nu_s)) — the nu=1 flag in EVERY
    regime: the global layer splits at nu=1 for all delta (README
    §4.1; d=2 analog confirmed in calibration C5) — plus the
    E-020-3/E-020-4 bite-domain data checks, and the proven
    cube-symmetry w-mirror verified mechanically on the nine
    witness points (theorem check, not a prediction).

FAILs are recorded and preserved, never hidden. Artifacts:
results/results.json keeps compact per-net rows (verdicts + M +
glued + big only — no member lists). No randomness, exact
Fractions, CPU (Apple M1)."""

import json
import os
import sys
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
E19 = os.path.normpath(os.path.join(HERE, "..", "exp-019-d3-extension"))
E17 = os.path.normpath(os.path.join(HERE, "..", "exp-017-tropical-sizes-probe"))
sys.path.insert(0, E19)
sys.path.insert(0, E17)
sys.path.insert(0, HERE)
import probe_smoke as P          # exp-020 frozen probe (306/306 ALL_PASS)
import d3mach as D               # exp-019 audit-closed d=3 machinery
import tropics as T              # FROZEN d=2 machinery (read-only)

# grid constants + cell_of copied verbatim from run_exp013.py (frozen)
WS = [F(1), F(-1), F(2)]
DS = [F(-7), F(-5), F(-4), F(-3), F(-2), F(-3, 2), F(-1), F(-1, 2), F(0),
      F(1, 2), F(1), F(3, 2), F(2), F(3), F(4), F(5), F(7)]
NUS = [F(-2), F(-1), F(-1, 2), F(0), F(1, 2), F(1), F(3, 2), F(2)]
GRID = [(w, d, nu) for w in WS for d in DS for nu in NUS]


def cell_of(w, d, nu):
    W = abs(w)
    if d > 2 * W:
        return "CIIa" if nu > (d - 2 * W) / 2 else "CIIb"
    if d == 2 * W:
        return "CIIa" if nu > 0 else "CIIb"
    if d <= -2 * W:
        if nu > 0:
            return "CIII"
        if nu == 0:
            return "CIIIo"
        return "CIIIp"
    if nu > 0:
        return "CI"
    if nu == 0:
        return "CIo"
    return "CIm"


def cell_of_st(w, d, nu):
    """STRETCHED class map (README §3.2): exp-013 cell_of with ONLY
    the external CIIa/CIIb boundary moved to nu > (delta−2|w|)/4
    (strict: on-wall nets keep the below-wall class)."""
    W = abs(w)
    if d > 2 * W:
        return "CIIa" if nu > (d - 2 * W) / 4 else "CIIb"
    if d == 2 * W:
        return "CIIa" if nu > 0 else "CIIb"
    if d <= -2 * W:
        if nu > 0:
            return "CIII"
        if nu == 0:
            return "CIIIo"
        return "CIIIp"
    if nu > 0:
        return "CI"
    if nu == 0:
        return "CIo"
    return "CIm"


def piece(nu):
    if nu < 0:
        return "neg"
    if nu == 0:
        return "zero"
    if nu < 1:
        return "mid"
    if nu == 1:
        return "one"
    return "high"


def cmp3(a, b):
    return (a > b) - (a < b)


def pt(p):
    return f"({p[0]},{p[1]},{p[2]})"


def nv(x):
    """JSON-safe normalization (values are exact ints here)."""
    if isinstance(x, int):
        return x
    return int(x) if x.denominator == 1 else str(x)


def sig_json(per, gl, big):
    """Canonical full-signature string (README §0: per-parent tuples
    + glued + global; M deliberately excluded)."""
    return json.dumps(
        {"per": {",".join(str(c) for c in k): [nv(v) for v in val]
                 for k, val in sorted(per.items())},
         "gl": [nv(x) for x in gl],
         "big": [nv(x) for x in big]}, sort_keys=True)


# ------------------------------------------------------------------ #
# Part C analytic map (frozen README §4.1 + E-020-1; hand-derived,  #
# probe-validated on all 18 frozen table rows).                      #
# ------------------------------------------------------------------ #

def pc_parents(d, nu):
    """Per-parent 5-tuples (cells_P, cells_Q, cells_live, regions_f,
    z_all) for N3c at w=1 (the cube-symmetry conjugacy gives w=-1)."""
    d, nu = F(d), F(nu)
    out = {}
    if d > -2:                        # (1,·,·) parents present
        u_min = F(0) if d <= 2 else d - 2
        c111 = 2 if u_min - 4 * nu < 0 else 1
        c110 = 2 if u_min - 2 * nu < 0 else 1
        out[(1, 1, 1)] = (c111, c111, c111, 1, 0)
        out[(1, 1, 0)] = (c110, c110, c110, 1, 0)
        out[(1, 0, 1)] = (c110, c110, c110, 1, 0)
        out[(1, 0, 0)] = (1, 1, 1, 1, 1)
    if d < 2:                          # (0,·,·) parents present
        z0 = 2 if nu == 0 else 0
        for s in ((0, 1, 1), (0, 1, 0), (0, 0, 1)):
            out[s] = (1, 1, 1, 1, z0)
        out[(0, 0, 0)] = (1, 1, 1, 1, 3)
    return out


def pc_gl(d, nu):
    d, nu = F(d), F(nu)
    if d <= -2:                        # neg regime (edge− and silent)
        return (4, 1 if nu >= 0 else 4, 4, 4)
    if d < 2:                          # internal
        pb = 5 if nu == 1 else 8
        qb = 5 if nu > 0 else (2 if nu == 0 else 8)
        return (pb, qb, 8, 4)
    # edge+ (d == 2) and ext (d > 2): same law, nu_d = nu_s = 0 at
    # the edge; E-020-1 external Q-law included.
    nu_d, nu_s = (d - 2) / 4, (d - 2) / 2
    n_t = (1 if nu > nu_d else 0) + (2 if nu > nu_s else 0)
    pb = (1 if nu == 1 else 4) + n_t
    qb = 1 if nu == 0 else 4 + (1 if n_t > 0 else 0)
    return (pb, qb, 4 + n_t, 4)


def pc_big(nu):
    """Global layer (certified box): u-floor 0 for ALL delta ⟹ the
    internal criteria everywhere ⟹ only nu=0 and nu=1 are visible
    (README §4.1)."""
    nu = F(nu)
    return (5 if nu == 1 else 8,
            5 if nu > 0 else (2 if nu == 0 else 8),
            8, 4)


def keyC(d, nu):
    """P-C2 regime key (E-020-3 formalization): (regime, nu-flags);
    the nu=1 flag in EVERY regime (global layer; calibration C5);
    ext/edge+ carry the two corner-wall flags."""
    d, nu = F(d), F(nu)
    regime = "neg" if d <= -2 else ("int" if d < 2
                                    else ("edge+" if d == 2 else "ext"))
    f0, f1 = cmp3(nu, 0), cmp3(nu, 1)
    if d >= 2:
        fd, fs = cmp3(nu, (d - 2) / 4), cmp3(nu, (d - 2) / 2)
    else:
        fd = fs = None
    return (regime, f0, f1, fd, fs)


INTERNAL_DS = [F(-3, 2), F(-1), F(-1, 2), F(0), F(1, 2), F(1), F(3, 2)]
NEG_DS = [F(-2), F(-3), F(-4), F(-5), F(-7)]
EXT_DS = [F(3), F(4), F(5), F(7)]

STRATUM_PER = {(1, 0): (1, 1, 1, 1, 1), (1, 1): (1, 1, 1, 1, 0)}
STRATUM_GL = (2, 2, 2, 2)

# C_NEG / C_MAP copied VERBATIM from probe_smoke.py part_c() (they are
# function-local there; the probe file is frozen and not edited).
C_NEG = {
    (1, 1, -1): {"per": {(1, 1, 1): (1, 1, 1, 1, 0),
                         (1, 1, 0): (1, 1, 1, 1, 0),
                         (1, 0, 1): (1, 1, 1, 1, 0),
                         (1, 0, 0): (1, 1, 1, 1, 1),
                         (0, 1, 1): (1, 1, 1, 1, 0),
                         (0, 1, 0): (1, 1, 1, 1, 0),
                         (0, 0, 1): (1, 1, 1, 1, 0),
                         (0, 0, 0): (1, 1, 1, 1, 3)},
                 "gl": (8, 8, 8, 4), "M": F(4),
                 "big": (8, 8, 8, 4)},
    (1, 3, F(-1, 2)): {"per": {(1, 1, 1): (1, 1, 1, 1, 0),
                               (1, 1, 0): (1, 1, 1, 1, 0),
                               (1, 0, 1): (1, 1, 1, 1, 0),
                               (1, 0, 0): (1, 1, 1, 1, 1)},
                       "gl": (4, 4, 4, 4), "M": F(11),
                       "big": (8, 8, 8, 4)},
}

C_MAP = {
    (1, 3, 0): {"per": {(1, 1, 1): (1, 1, 1, 1, 0),
                        (1, 1, 0): (1, 1, 1, 1, 0),
                        (1, 0, 1): (1, 1, 1, 1, 0),
                        (1, 0, 0): (1, 1, 1, 1, 1)},
                "gl": (4, 1, 4, 4), "M": F(8), "big": (8, 2, 8, 4)},
    (1, 2, 0): {"per": {(1, 1, 1): (1, 1, 1, 1, 0),
                        (1, 1, 0): (1, 1, 1, 1, 0),
                        (1, 0, 1): (1, 1, 1, 1, 0),
                        (1, 0, 0): (1, 1, 1, 1, 1)},
                "gl": (4, 1, 4, 4), "M": F(6), "big": (8, 2, 8, 4)},
    (1, 2, -1): {"per": {(1, 1, 1): (1, 1, 1, 1, 0),
                         (1, 1, 0): (1, 1, 1, 1, 0),
                         (1, 0, 1): (1, 1, 1, 1, 0),
                         (1, 0, 0): (1, 1, 1, 1, 1)},
                 "gl": (4, 4, 4, 4), "M": F(6), "big": (8, 8, 8, 4)},
    (1, -3, 0): {"per": {(0, 1, 1): (1, 1, 1, 1, 2),
                         (0, 1, 0): (1, 1, 1, 1, 2),
                         (0, 0, 1): (1, 1, 1, 1, 2),
                         (0, 0, 0): (1, 1, 1, 1, 3)},
                 "gl": (4, 1, 4, 4), "M": F(8), "big": (8, 2, 8, 4)},
    (1, 5, F(1, 2)): {"per": {(1, 1, 1): (1, 1, 1, 1, 0),
                              (1, 1, 0): (1, 1, 1, 1, 0),
                              (1, 0, 1): (1, 1, 1, 1, 0),
                              (1, 0, 0): (1, 1, 1, 1, 1)},
                      "gl": (4, 4, 4, 4), "M": F(17),
                      "big": (8, 5, 8, 4)},
    (1, 2, F(1, 2)): {"per": {(1, 1, 1): (2, 2, 2, 1, 0),
                              (1, 1, 0): (2, 2, 2, 1, 0),
                              (1, 0, 1): (2, 2, 2, 1, 0),
                              (1, 0, 0): (1, 1, 1, 1, 1)},
                      "gl": (7, 5, 7, 4), "M": F(8),
                      "big": (8, 5, 8, 4)},
    (1, -2, F(1, 2)): {"per": {(0, 1, 1): (1, 1, 1, 1, 0),
                               (0, 1, 0): (1, 1, 1, 1, 0),
                               (0, 0, 1): (1, 1, 1, 1, 0),
                               (0, 0, 0): (1, 1, 1, 1, 3)},
                       "gl": (4, 1, 4, 4), "M": F(8),
                       "big": (8, 5, 8, 4)},
}

# ------------------------------------------------------------------ #

FAILS = []
TALLY = {}


def chk(pred, label, cond):
    ok = bool(cond)
    t = TALLY.setdefault(pred, [0, 0])
    t[0 if ok else 1] += 1
    if not ok:
        FAILS.append(f"{pred} {label}")
        print(f"FAIL {pred} {label}")
    return ok


def adjacent_pairs():
    """Grid-adjacent (same w): delta-adjacent and nu-adjacent."""
    pairs = []
    for w in WS:
        for i in range(len(DS) - 1):
            for nu in NUS:
                pairs.append(((w, DS[i], nu), (w, DS[i + 1], nu)))
        for d in DS:
            for i in range(len(NUS) - 1):
                pairs.append(((w, d, NUS[i]), (w, d, NUS[i + 1])))
    return pairs


def measurability(sigs, keys, pairs, pred, wall_label):
    """E-020-3 formalization: (i) signature constant within each key
    class; (ii) every adjacent change-pair crosses a key boundary;
    (iii) change classification and between-key coincidences are
    reported as data."""
    bykey = {}
    for p, s in sigs.items():
        bykey.setdefault(keys[p], {}).setdefault(s, []).append(p)
    const_bad = {k: v for k, v in bykey.items() if len(v) > 1}
    for k, v in sorted(const_bad.items(), key=repr):
        reps = {s: m[:3] for s, m in v.items()}
        chk(pred, f"constancy {k}", False)
        print(f"   constancy violation {k}: {reps}")
    changes, coinc, unclassified = [], [], []
    for a, b in pairs:
        sa, sb = sigs.get(a), sigs.get(b)
        if sa is None or sb is None:
            continue
        if sa != sb:
            if keys[a] == keys[b]:
                chk(pred, f"within-key change {pt(a)}~{pt(b)}", False)
                unclassified.append((a, b))
            else:
                changes.append((a, b))
        elif keys[a] != keys[b]:
            coinc.append((a, b))
    bytype = {}
    for a, b in changes:
        flags = []
        if piece(a[2]) != piece(b[2]):
            flags.append("nu=0" if {piece(a[2]), piece(b[2])}
                         in ({"neg", "zero"}, {"zero", "mid"}) else "nu=1")
        ca, cb = keys[a][0], keys[b][0]
        if ca != cb:
            if {ca, cb} == {"CIIa", "CIIb"}:
                flags.append(wall_label)
            else:
                flags.append("|delta|=2|w|")
        if not flags:
            flags.append("regime")
        bytype[tuple(flags)] = bytype.get(tuple(flags), 0) + 1
    n_keys = len(bykey)
    print(f"   {pred}: keys={n_keys} const-violations={len(const_bad)} "
          f"changes={len(changes)} coincidences={len(coinc)} "
          f"unclassified={len(unclassified)}")
    return {"n_keys": n_keys, "const_violations": len(const_bad),
            "n_change_pairs": len(changes), "by_type": {"+".join(f): n
                                                       for f, n in
                                                       sorted(bytype.items())},
            "n_coincidences": len(coinc),
            "coincidence_examples": [f"{pt(a)}~{pt(b)}"
                                     for a, b in coinc[:6]]}


def main():
    t_start = time.time()
    results = {"meta": {"arithmetic": "fractions.Fraction (exact)",
                       "randomness": "none",
                       "grid": {"w": [str(x) for x in WS],
                                "delta": [str(x) for x in DS],
                                "nu": [str(x) for x in NUS]},
                       "correction_log": ["E-020-pre-1", "E-020-pre-2",
                                          "E-020-1", "E-020-2",
                                          "E-020-3", "E-020-4"]}}

    # ================= Parts A + B: the 408 sweep ================= #
    print("--- Parts A+B: 408-net sweep (shared d=2 addenda) ---")
    t0 = time.time()
    sigA, sigB, keyA, keyB = {}, {}, {}, {}
    rowsA, rowsB = {}, {}
    for n, (w, d, nu) in enumerate(GRID):
        tag = pt((w, d, nu))
        row = P.reg_row(w, d, nu)
        chk("P-A5", f"{tag} class-field", row["class"] == cell_of(w, d, nu))
        # shared d=2 addenda (frozen machinery)
        n2 = P.net_wnu(w, d, nu)
        bigc2, M2d = T.certified_box(n2)
        big2 = T.tropical_box(n2, bigc2, with_paths=False)
        st = T.tropical_box(n2, P.STRETCHED, with_paths=False)
        # ---- Part A: embedded family
        sA, bA, _, MA, _, _ = D.readouts3(P.net_wnu3(w, d, nu), D.BOX3)
        o1 = chk("P-A1", f"{tag} per", P.per5(sA) == P.reg_per5(row))
        o2 = chk("P-A2", f"{tag} glued", P.glued4(sA) == P.reg_glued(row))
        o3 = chk("P-A0", f"{tag} M-formula", MA == P.M_formula(w, d, nu))
        o4 = chk("P-A2", f"{tag} M-reg", MA == F(row["M"]))
        o5 = chk("P-A3", f"{tag} P_R", bA["P_B"] == F(row["glob"][5]))
        o6 = chk("P-A4", f"{tag} big==addendum",
                 M2d == MA and P.glued4(bA) == P.glued4(big2))
        rowsA[tag] = {"ok": int(all((o1, o2, o3, o4, o5, o6))),
                      "M": str(MA),
                      "gl": [nv(x) for x in P.glued4(sA)],
                      "big": [nv(x) for x in P.glued4(bA)]}
        sigA[(w, d, nu)] = sig_json(P.per5(sA), P.glued4(sA),
                                    P.glued4(bA))
        keyA[(w, d, nu)] = (row["class"], piece(nu))
        # ---- Part B: tilted family
        sB, bB, _, MB, _, _ = D.readouts3(P.net_n3(w, d, nu), D.BOX3)
        b1 = chk("P-B1", f"{tag} shadow per", P.per5(sB) == P.per5_d2(st))
        b2 = chk("P-B1", f"{tag} shadow glued",
                 P.glued4(sB) == P.glued4(st))
        b3 = chk("P-B2", f"{tag} M", MB == P.M_formula(w, d, nu) == M2d)
        b4 = chk("P-B3", f"{tag} big==d2big",
                 P.glued4(bB) == P.glued4(big2))
        b5 = chk("P-B3", f"{tag} P_R==reg", bB["P_B"] == F(row["glob"][5]))
        b6 = True
        if d == F(4) and nu == F(1, 2) and abs(w) == 1:
            b6 = chk("P-B5", f"{tag} stratum",
                     P.per5(sB) == STRATUM_PER
                     and P.glued4(sB) == STRATUM_GL)
        rowsB[tag] = {"ok": int(all((b1, b2, b3, b4, b5, b6))),
                      "M": str(MB),
                      "gl": [nv(x) for x in P.glued4(sB)],
                      "big": [nv(x) for x in P.glued4(bB)]}
        sigB[(w, d, nu)] = sig_json(P.per5(sB), P.glued4(sB),
                                    P.glued4(bB))
        keyB[(w, d, nu)] = (cell_of_st(w, d, nu), piece(nu))
        if (n + 1) % 50 == 0:
            print(f"   ... {n + 1}/408  ({time.time() - t0:.0f}s)")
    t_ab = time.time() - t0
    print(f"Parts A+B sweep: {t_ab:.0f}s")

    # ---- P-A5 / P-B4 measurability + w-mirror ----
    print("--- P-A5 measurability (embedded) ---")
    repA = measurability(sigA, keyA, adjacent_pairs(), "P-A5",
                         "corner-wall delta=2nu+2|w|")
    mirA = [pt((F(1), d, nu)) for d in DS for nu in NUS
            if sigA[(F(1), d, nu)] != sigA[(F(-1), d, nu)]]
    chk("P-A5", f"w-mirror ({len(mirA)} bad)", not mirA)
    repA["w_mirror_bad"] = mirA
    print("--- P-B4 measurability (tilted) ---")
    repB = measurability(sigB, keyB, adjacent_pairs(), "P-B4",
                         "corner-wall(delta MOVED) delta=4nu+2|w|")
    mirB = [pt((F(1), d, nu)) for d in DS for nu in NUS
            if sigB[(F(1), d, nu)] != sigB[(F(-1), d, nu)]]
    chk("P-B4", f"w-mirror ({len(mirB)} bad)", not mirB)
    repB["w_mirror_bad"] = mirB
    chk("P-B5", "stratum mirror",
        sigB[(F(1), F(4), F(1, 2))] == sigB[(F(-1), F(4), F(1, 2))])

    # key -> signature tables (observed class maps; compact)
    def key_sigs(sigs, keys):
        out = {}
        for p, s in sigs.items():
            out.setdefault(repr(keys[p]), s)
        return out

    results["partA"] = {"n": 408, "rows": rowsA,
                        "P-A5_report": repA,
                        "key_sigs": key_sigs(sigA, keyA)}
    results["partB"] = {"n": 408, "rows": rowsB,
                        "P-B4_report": repB,
                        "key_sigs": key_sigs(sigB, keyB)}

    # ================= Part C: the 136 sweep ===================== #
    print("--- Part C: 136-net sweep (non-prism) ---")
    t0 = time.time()
    sigC, key_c, blayer = {}, {}, {}
    rowsC, glC = {}, {}
    for d in DS:
        for nu in NUS:
            tag = pt((1, d, nu))
            sC, bC, _, MC, _, _ = D.readouts3(P.net_n3c(1, d, nu), D.BOX3)
            per_o, gl_o = P.per5(sC), P.glued4(sC)
            big_o = P.glued4(bC)
            glC[(d, nu)] = gl_o
            blayer[(d, nu)] = json.dumps(
                {"per": {",".join(str(c) for c in k): [nv(v) for v in val]
                         for k, val in sorted(per_o.items())},
                 "gl": [nv(x) for x in gl_o]}, sort_keys=True)
            m1 = chk("C-map", f"{tag} per", per_o == pc_parents(d, nu))
            m2 = chk("C-map", f"{tag} glued", gl_o == pc_gl(d, nu))
            m3 = chk("C-map", f"{tag} big", big_o == pc_big(nu))
            m4 = chk("P-C3", f"{tag} M", MC == P.M_formula(1, d, nu))
            # P-C3 structural facts
            s1 = chk("P-C3", f"{tag} regions_f=1",
                     all(v[3] == 1 for v in per_o.values()))
            s2 = chk("P-C3", f"{tag} f_B=4", sC["f_B"] == 4)
            s3 = chk("P-C3", f"{tag} ref_R3=8", bC["ref_B"] == 8)
            s4 = chk("P-C3", f"{tag} z_all",
                     all(v[4] in (0, 1, 2, 3) for v in per_o.values()))
            rowsC[tag] = {"ok": int(all((m1, m2, m3, m4, s1, s2, s3, s4))),
                          "M": str(MC), "gl": [nv(x) for x in gl_o],
                          "big": [nv(x) for x in big_o]}
            sigC[(d, nu)] = sig_json(per_o, gl_o, big_o)
            key_c[(d, nu)] = keyC(d, nu)
    t_c = time.time() - t0
    print(f"Part C sweep: {t_c:.0f}s")

    # ---- P-C1: the nine frozen witness/stratum tuples EXACTLY ----
    for name, exp in P.C_TABLE.items():
        w, d, nu = exp["p"]
        tag = f"{name} {pt((w, d, nu))}"
        sW, bW, _, MW, _, _ = D.readouts3(P.net_n3c(w, d, nu), D.BOX3)
        chk("P-C1", f"{tag} per", P.per5(sW) == exp["per"])
        chk("P-C1", f"{tag} glued", P.glued4(sW) == exp["gl"])
        chk("P-C1", f"{tag} M", MW == exp["M"] == P.M_formula(w, d, nu))
        chk("P-C1", f"{tag} big", P.glued4(bW) == exp["big"])
    # analytic self-consistency: pc_pred reproduces ALL frozen probe
    # rows (witnesses, strata, C_NEG, C_MAP) — data, not machinery.
    n_tab = 0
    for table in (P.C_TABLE, C_NEG, C_MAP):
        for k, exp in table.items():
            w, d, nu = exp["p"] if "p" in exp else k
            ok = (pc_parents(d, nu) == exp["per"]
                  and pc_gl(d, nu) == exp["gl"]
                  and pc_big(nu) == exp["big"]
                  and P.M_formula(w, d, nu) == exp["M"])
            if not ok:
                chk("C-pc-tables", f"row {k}", False)
            else:
                n_tab += 1
    print(f"   pc_pred reproduces frozen probe rows: {n_tab} OK")

    # ---- P-C4: mechanisms on every internal row ----
    for d in INTERNAL_DS:
        chk("P-C4", f"({d},0) Q_B==2", glC[(d, F(0))][1] == 2)
        chk("P-C4", f"({d},1) P_B==5", glC[(d, F(1))][0] == 5)
        chk("P-C4", f"({d}) P_B drop=3 (left)",
            glC[(d, F(1, 2))][0] - glC[(d, F(1))][0] == 3)
        chk("P-C4", f"({d}) P_B drop=3 (right)",
            glC[(d, F(3, 2))][0] - glC[(d, F(1))][0] == 3)

    # ---- P-C2: measurability with regime keys ----
    print("--- P-C2 measurability (regime keys) ---")
    pairsC = []
    for i in range(len(DS) - 1):
        for nu in NUS:
            pairsC.append(((DS[i], nu), (DS[i + 1], nu)))
    for d in DS:
        for i in range(len(NUS) - 1):
            pairsC.append(((d, NUS[i]), (d, NUS[i + 1])))

    def sigC_key_ok(a, b):
        ka, kb = key_c[a], key_c[b]
        flags = []
        if ka[0] != kb[0]:
            flags.append("|delta|=2 level-1 edge")
        if ka[1] != kb[1]:
            flags.append("nu=0 reader-sign")
        if ka[2] != kb[2]:
            flags.append("nu=1 composition")
        if ka[3] is not None and kb[3] is not None and ka[3] != kb[3]:
            flags.append("corner-wall-double delta=4nu+2|w|")
        if ka[4] is not None and kb[4] is not None and ka[4] != kb[4]:
            flags.append("corner-wall-single delta=2nu+2|w|")
        return flags

    bykeyC = {}
    for p, s in sigC.items():
        bykeyC.setdefault(key_c[p], {}).setdefault(s, []).append(p)
    const_badC = {k: v for k, v in bykeyC.items() if len(v) > 1}
    for k, v in sorted(const_badC.items(), key=repr):
        chk("P-C2", f"constancy {k}", False)
        print(f"   constancy violation {k}: "
              f"{ {s: m[:3] for s, m in v.items()} }")
    changesC, coincC, unclassC = [], [], []
    bytypeC = {}
    for a, b in pairsC:
        if sigC[a] != sigC[b]:
            flags = sigC_key_ok(a, b)
            if key_c[a] == key_c[b] or not flags:
                chk("P-C2", f"unclassified change {(a, b)}", False)
                unclassC.append((a, b))
            else:
                changesC.append((a, b))
                bytypeC[tuple(flags)] = bytypeC.get(tuple(flags), 0) + 1
        elif key_c[a] != key_c[b]:
            coincC.append((a, b))
    print(f"   P-C2: keys={len(bykeyC)} const-violations={len(const_badC)} "
          f"changes={len(changesC)} coincidences={len(coincC)} "
          f"unclassified={len(unclassC)}")

    # ---- E-020-3/E-020-4 bite-domain data checks ----
    # (a) composition wall nu=1 is a B-LAYER no-op in the neg regime
    #     (E-020-3(a); the GLOBAL layer still splits at nu=1 —
    #     README §4.1, calibration C5)
    for d in NEG_DS:
        chk("C-bite", f"neg ({d}) nu=1 B-layer == nu=1/2",
            blayer[(d, F(1))] == blayer[(d, F(1, 2))])
    # (b) level-1 edge delta=+2: left bites every row; right only 0<nu<=nu_s
    left_bad = [str(nu) for nu in NUS
                if sigC[(F(1), nu)] == sigC[(F(2), nu)]]
    chk("C-bite", f"edge+ left bites every row ({left_bad})",
        not left_bad)
    right_equal = [str(nu) for nu in NUS
                   if sigC[(F(2), nu)] == sigC[(F(3), nu)]]
    chk("C-bite", f"edge+ right bites only at nu=1/2 "
        f"(equal rows: {right_equal})",
        right_equal == [str(x) for x in NUS if x != F(1, 2)])
    # (c) E-020-4: delta=-2 bites only from the RIGHT; silent uniform
    silent_bad = [str(nu) for nu in NUS
                  if sigC[(F(-3), nu)] != sigC[(F(-2), nu)]]
    chk("C-bite", f"silent side uniform ({silent_bad})",
        not silent_bad)
    negleft_bad = [str(nu) for nu in NUS
                   if sigC[(F(-2), nu)] == sigC[(F(-3, 2), nu)]]
    chk("C-bite", f"delta=-2 right bite every row ({negleft_bad})",
        not negleft_bad)

    # ---- w-mirror conjugacy THEOREM spot check (not a prediction) --
    for name, exp in P.C_TABLE.items():
        _, d, nu = exp["p"]
        sM, bM, _, MM, _, _ = D.readouts3(P.net_n3c(-1, d, nu), D.BOX3)
        sP, bP, _, MP, _, _ = D.readouts3(P.net_n3c(1, d, nu), D.BOX3)
        chk("C-mirror-thm", f"{name} ({d},{nu})",
            (P.per5(sM), P.glued4(sM), P.glued4(bM), MM) ==
            (P.per5(sP), P.glued4(sP), P.glued4(bP), MP))

    results["partC"] = {
        "n": 136, "rows": rowsC,
        "P-C2_report": {"n_keys": len(bykeyC),
                        "const_violations": len(const_badC),
                        "n_change_pairs": len(changesC),
                        "by_type": {"+".join(f): n for f, n in
                                    sorted(bytypeC.items())},
                        "n_coincidences": len(coincC),
                        "coincidence_examples": [
                            f"({a[0]},{a[1]})~({b[0]},{b[1]})"
                            for a, b in coincC[:8]]},
        "key_sigs": {repr(k): s for k, s in
                     sorted(((key_c[p], sigC[p]) for p in sigC),
                             key=repr)}}

    # ================= verdicts + artifacts ======================= #
    tally = {k: {"pass": v[0], "fail": v[1]}
             for k, v in sorted(TALLY.items())}
    total_pass = sum(v[0] for v in TALLY.values())
    total_fail = sum(v[1] for v in TALLY.values())
    results["meta"]["cost"] = {
        "parts_A_B_seconds": round(t_ab, 1),
        "part_C_seconds": round(t_c, 1),
        "wall_seconds": round(time.time() - t_start, 1)}
    results["tally"] = tally
    results["fails"] = FAILS

    outdir = os.path.join(HERE, "results")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "results.json"), "w") as f:
        json.dump(results, f, indent=1, sort_keys=True)

    print(f"\nchecks: pass={total_pass} fail={total_fail}")
    print(f"total wall time: {time.time() - t_start:.0f}s")
    if FAILS:
        print(f"RUN: FAIL ({len(FAILS)} failures, preserved in "
              f"results.json)")
        for x in FAILS[:20]:
            print(" -", x)
        sys.exit(1)
    print("RUN: ALL_PASS")


if __name__ == "__main__":
    main()
