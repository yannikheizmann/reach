#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""l184_driver.py — C-5 DECORATION-ANATOMY registered driver (λ184 / unit 200).

Implements the frozen skeleton audits/lambda184-decoration-anatomy/report.md
§3 VERBATIM (write-first; the skeleton + scan layer are committed at
3ca76ac + a1d22d8, BEFORE this implementation).

COPY-VERBATIM PROVENANCE (every copied piece's line references, per the
skeleton §3.1 / the λ134 copy-verbatim idiom):

  * lcg / sha / H / net_at           — run_exp043.py l.82-106, VERBATIM
    (experiments/exp-043-h007-decoration-gap/run_exp043.py).
  * walls-only build                 — reps.py l.252-448, VERBATIM
    (experiments/exp-018-exact-rep-efficiency/reps.py): the body of
    reps.build from `DIM2D_CALLS[0] = 0` through `walls = sorted(walls)`,
    TRUNCATED BEFORE the pieces pass (l.450), the dense-table pass and
    the tropical f_B cross-check (l.518-521) — the wall set is fully
    determined at l.448; region["walls"] of the full build IS this list
    (reps.py l.448 + l.501). Module-level names of reps are ALIASED at
    import so the copied body is byte-verbatim.
  * κ_v machinery                    — audits/lambda134-wallkey-kv/kv_probe.py,
    VERBATIM: M_BOX (l.62), canonical_line (l.66-70 — byte-identical to
    reps.py l.151-156, the one shared definition is used), clip_interval
    (l.73-83), seg_of_line (l.86-108), seg_point (l.111-114), seg_t
    (l.117-118), line_intersect (l.121-129), state_masked_forms
    (l.132-144), origin_lines (l.147-163), STATES (l.167), _gcd3
    (l.170-176), norm_line (l.179-194), _side_piece (l.197-255),
    kv_wall_jump (l.258-269), kv_census (l.272-341). The census box is
    pinned M_BOX = F(4) ([-4,4]^2 fixed, the machine record; NOT a
    per-net certified box).
  * machinery load route             — run_fd27 (rp, reps) exactly as
    run_exp043.py l.77-79 and the λ144 second hand pin.

NEVER imports probe_pair87.py / l78-fg-p1-verify.py / l78-fg-p1-verify2.py
(asserted at every stage end). Read-only on every frozen substrate
(the column, exp043-results.json, reps.py, kv_probe.py conventions).
Outputs ONLY inside this directory.

Stage order (skeleton §3): grounding re-verification → walls-only
first-member pass + κ_v pass (one LCG stream, separate CPU timers) →
F3 splits identity FIRST (before any entropy arithmetic) → spot
verification battery → decomposition pass (entropies, parts under BOTH
codes, bar reads both ways) → atomic results write → cost-ledger
append. ALL TIMING DATA confined to the results JSON's "timing"
subtree (the wrapper's byte-compare normalization contract).
"""
import hashlib
import importlib.util
import json
import math
import os
import sys
import time
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product as _product

R = "/Users/yannikheizmann/github/research"
HERE = os.path.dirname(os.path.abspath(__file__))
COLUMN = os.path.join(
    R, "experiments/exp-043-h007-decoration-gap/results/"
       "postrepair-func-column-exp043.json")
EXP043 = os.path.join(
    R, "experiments/exp-043-h007-decoration-gap/results/"
       "exp043-results.json")
RESULTS = os.path.join(HERE, "results-l184.json")
LEDGER = os.path.join(HERE, "cost-ledger-l184.jsonl")

# The frozen grounding literals (skeleton §0; every one re-verified at
# exp043-results.json IN-SCRIPT before any arithmetic — F1).
GAP_BITS = 0.7478324559906504
GAP_FRAC = 0.06492231756090583
H_FUNC = 11.51888108875786
H_ARR = 10.77104863276721
DISTINCT_ARR = 6399
DISTINCT_FUNC = 8008
SPLIT_CLASSES = 535
SPLIT_SUM = 2144          # Σ size×count over the split distribution
NONSPLIT = 5864           # 8,008 − 2,144 = 6,399 − 535
LARGEST_SPLIT = 24
SINGLETON_FRAC_ARR = 0.913736521331458
SINGLETON_FRAC_FUNC = 0.9672827172827173
EXPECTED_BUILDS = 8008    # one walls-only build per func class
ABORT_GATE_CPU_S = 500.0  # hard live-projection gate, skeleton §3.2

FORBIDDEN = ("probe_pair87", "l78-fg-p1-verify", "l78-fg-p1-verify2")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


fd27 = _load("fd27", os.path.join(
    R, "experiments/exp-027-reduced-wall-dags/run_fd27.py"))
rp, reps = fd27.rp, fd27.reps
tropics = reps.tropics
e2b = reps.e2b
e4 = reps.e4

# ---- aliases so the COPIED VERBATIM reps.build body resolves exactly --
canonical_line = reps.canonical_line        # reps.py l.151-156
line_norm = reps.line_norm                  # reps.py l.164-175
_insert_new_source_wall = reps._insert_new_source_wall   # l.195-213
distinct_live_forms = reps.distinct_live_forms           # l.216-228
_UF = reps._UF                              # reps.py l.231-244
DIM2D_CALLS = reps.DIM2D_CALLS              # reps.py l.98
WallCompletenessError = reps.WallCompletenessError       # l.178-186
WallExtractionError = reps.WallExtractionError           # l.188-192
_adj_defaultdict = defaultdict


# ---------------- copied VERBATIM from run_exp043.py l.82-106 -------------

def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x


def sha(obj):
    s = json.dumps(obj, sort_keys=True, default=str)
    return hashlib.sha256(s.encode()).hexdigest()


def H(counter):
    tot = sum(counter.values())
    if tot == 0:
        return 0.0
    return -sum((c / tot) * math.log2(c / tot) for c in counter.values())


def net_at(g, v):
    """One net from the LCG stream (FG-P1 construction verbatim)."""
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    return rp.Net([2, 2, 2, 1], [(W1, b1), (W2, b2), ([outw], [F(0)])])


# ------------- copied VERBATIM from reps.py l.249-448 (build body) --------
# TRUNCATED at `walls = sorted(walls)` — before the pieces pass, the
# dense-table pass and the tropical f_B cross-check. Provenance: the
# docstring above. `net` is the parameter; the return is the walls list.

def walls_only_build(net):
    DIM2D_CALLS[0] = 0
    sigma1 = tropics.net_sigma1(net)
    forms_all = tropics.masked_forms_direct(net)
    big, M = tropics.certified_box(net)
    outw = tropics.net_outw(net)
    n1, n2 = net.sizes[1], net.sizes[2]
    W1, b1 = net.layers[0]
    live = [j for j in range(n2) if outw[j] != 0]
    wF = {j: outw[j] for j in live}

    cells = []            # flat live-cell list
    per_parent = {}       # s -> {"k": .., "C": .., "distinct": [...]}
    for s in sorted(forms_all.keys()):
        forms = forms_all[s]
        cons1 = e2b.unit_cons_from_state(sigma1, s) + big
        if e4.dim2d(cons1) != 2:
            continue      # parent not full-dim on the big box
        cL, _ = tropics.subset_cells(forms, live, wF, cons1)
        dist = distinct_live_forms(forms, live)
        per_parent[s] = {"k": len(dist), "C": len(cL), "distinct": dist}
        for c in cL:
            cells.append({"s": s, "cons": c["cons"], "term": c["term"],
                          "combo": c["combo"], "idx": len(cells)})
    n_cells = len(cells)

    # ---- adjacency: same-parent one-form-bit + cross-parent one-u-bit
    by_parent = _adj_defaultdict(list)
    for c in cells:
        by_parent[c["s"]].append(c)
    uf = _UF(n_cells)
    walls = set()
    adj_checks = 0
    # (a) same parent, one differing combo bit
    for s, cs in by_parent.items():
        for i in range(len(cs)):
            for j in range(i + 1, len(cs)):
                ca, cb = cs[i], cs[j]
                diff = [d for d in range(len(ca["combo"]))
                        if ca["combo"][d] != cb["combo"][d]]
                if len(diff) != 1:
                    continue
                adj_checks += 1
                if e4.dim2d(ca["cons"] + cb["cons"]) in (1, 2):
                    if ca["term"] == cb["term"]:
                        uf.union(ca["idx"], cb["idx"])
                    else:
                        (r, bb) = per_parent[s]["distinct"][diff[0]]
                        walls.add(canonical_line(r[0], r[1], bb))
    # (b) cross parent, one differing u-bit — pass 1, KEPT VERBATIM
    #     (R1 dated layer: the hamming-1 members of §2.2's enumeration,
    #     today's exact call sequence — the union-find root evolution
    #     on currently-correct nets is today's, byte-identity §4.4;
    #     _hamming1_pairs is inlined here and removed as a helper)
    states = sorted(by_parent.keys())
    for x in range(len(states)):
        for y in range(x + 1, len(states)):
            sa, sb = states[x], states[y]
            if sum(1 for t in range(n1) if sa[t] != sb[t]) != 1:
                continue
            ibit = [i for i in range(n1) if sa[i] != sb[i]][0]
            uline = canonical_line(F(W1[ibit][0]), F(W1[ibit][1]),
                                   F(b1[ibit]))
            for ca in by_parent[sa]:
                for cb in by_parent[sb]:
                    adj_checks += 1
                    if e4.dim2d(ca["cons"] + cb["cons"]) in (1, 2):
                        if ca["term"] == cb["term"]:
                            uf.union(ca["idx"], cb["idx"])
                        else:
                            walls.add(uline)
    # ---- R1 §2.1 class rule (pass 2a): same-parent pairs differing in
    # |D| >= 2 combo bits inside one proportionality class of the
    # parent's distinct masked forms — the regime-B coincidence face.
    # Proven no-op on currently-correct nets (§3 corollary), so pass-2
    # ordering preserves byte-identity; closes the 140-skip stratum.
    for s, cs in by_parent.items():
        if len(cs) < 2:
            continue
        dist = per_parent[s]["distinct"]
        cls_of = {}
        classes = []
        for d, (r, bb) in enumerate(dist):
            if r == (0, 0):
                continue      # constant-nonzero forms form no class
            placed = False
            for ci, C in enumerate(classes):
                (rd, bbd) = dist[C[0]]
                if rd[0] != 0:
                    mu = r[0] / rd[0]
                    if r[1] == mu * rd[1] and bb == mu * bbd:
                        C.append(d)
                        cls_of[d] = ci
                        placed = True
                        break
                else:
                    mu = r[1] / rd[1]
                    if r[0] == 0 and bb == mu * bbd:
                        C.append(d)
                        cls_of[d] = ci
                        placed = True
                        break
            if not placed:
                classes.append([d])
                cls_of[d] = len(classes) - 1
        for i in range(len(cs)):
            for j in range(i + 1, len(cs)):
                ca, cb = cs[i], cs[j]
                D = [d for d in range(len(ca["combo"]))
                     if ca["combo"][d] != cb["combo"][d]]
                if len(D) < 2:
                    continue
                ci = cls_of.get(D[0])
                if ci is None or any(cls_of.get(d) != ci for d in D):
                    continue
                adj_checks += 1
                if e4.dim2d(ca["cons"] + cb["cons"]) in (1, 2):
                    if ca["term"] == cb["term"]:
                        uf.union(ca["idx"], cb["idx"])
                    else:
                        d0 = min(classes[ci])   # pinned representative
                        (r0, bb0) = dist[d0]
                        _insert_new_source_wall(
                            walls,
                            canonical_line(r0[0], r0[1], bb0))
    # ---- R1 §2.2 branch (b), pass 2b: the |I| >= 2 state pairs of the
    # prefiltered all-state-pairs enumeration (dim2d(pcons_a + pcons_b)
    # in {1, 2}); the |I| = 1 members ran verbatim in pass 1 above.
    pcons = {s: e2b.unit_cons_from_state(sigma1, s) + big
             for s in states}
    for x in range(len(states)):
        for y in range(x + 1, len(states)):
            sa, sb = states[x], states[y]
            I = [t for t in range(n1) if sa[t] != sb[t]]
            if len(I) < 2:
                continue
            pd = e4.dim2d(pcons[sa] + pcons[sb])
            if pd not in (1, 2):
                continue
            Ip = [t for t in I
                  if not (F(W1[t][0]) == 0 and F(W1[t][1]) == 0
                          and F(b1[t]) == 0)]
            if pd == 2:
                # (b2) identical-closure family: happens iff ALL
                # differing bits are zero rows (defensive check); unions
                # at dim 2 only; dim-1 contacts delegated to branch (a)
                # (identical masked-form lists — the same-parent twin
                # pair fires the identical geometric line; §2.5 dev 3).
                if Ip:
                    raise WallExtractionError(
                        f"dim-2 parent pair {sa}/{sb} has a genuine "
                        f"differing row {Ip} (implementation drift)")
                for ca in by_parent[sa]:
                    for cb in by_parent[sb]:
                        adj_checks += 1
                        if e4.dim2d(ca["cons"] + cb["cons"]) == 2:
                            if ca["term"] == cb["term"]:
                                uf.union(ca["idx"], cb["idx"])
                            else:
                                raise WallCompletenessError(
                                    f"dim-2 overlap with different terms "
                                    f"across identical-closure parents "
                                    f"{sa}/{sb} (mathematically impossible)")
                continue
            # (b1): dim-1 parent boundary; I' nonempty and ALL its
            # triples proportional-with-matching-bias (forced by dim 1;
            # defensive WallExtractionError otherwise).
            if not Ip:
                raise WallExtractionError(
                    f"dim-1 parent pair {sa}/{sb} with all-zero-row "
                    f"difference {I} (an all-zero-row difference is a "
                    f"(b2) pair — implementation drift)")
            i0 = min(Ip)
            t0 = (F(W1[i0][0]), F(W1[i0][1]), F(b1[i0]))
            for t in Ip:
                ti = (F(W1[t][0]), F(W1[t][1]), F(b1[t]))
                if line_norm(*ti) != line_norm(*t0):
                    raise WallExtractionError(
                        f"non-proportional differing rows {Ip} at "
                        f"dim-1 parent pair {sa}/{sb}: {t0} vs {ti}")
            uline = canonical_line(*t0)
            for ca in by_parent[sa]:
                for cb in by_parent[sb]:
                    adj_checks += 1
                    if e4.dim2d(ca["cons"] + cb["cons"]) in (1, 2):
                        if ca["term"] == cb["term"]:
                            uf.union(ca["idx"], cb["idx"])
                        elif len(Ip) == 1:
                            # |I'| = 1 sub-family: EXACTLY today's uline,
                            # old-source, no geometric check (the mixed
                            # zero-row+genuine pairs shadow today's
                            # hamming-1 pair; set semantics => no-op)
                            walls.add(uline)
                        else:
                            # |I'| >= 2 (P2a-type): NEW-source, geometric
                            # dedup via the line_norm key
                            _insert_new_source_wall(walls, uline)
    walls = sorted(walls)
    return walls


# ------------ copied VERBATIM from kv_probe.py (κ_v; refs in docstring) ---

M_BOX = F(4)          # census box [-4,4]^2 (base_rate_census.py l.87)


def clip_interval(alpha, beta, lo, hi):
    """run_fg2.py l.124-134, verbatim."""
    if alpha == 0:
        if lo <= beta <= hi:
            return (None, None)
        return ("empty",)
    l1 = (lo - beta) / alpha
    h1 = (hi - beta) / alpha
    if alpha < 0:
        l1, h1 = h1, l1
    return (l1, h1)


def seg_of_line(line, lo=-M_BOX, hi=M_BOX):
    """run_fg2.py l.137-160, verbatim."""
    a1, a2, c = line
    if a2 != 0 and abs(a2) >= abs(a1):
        axis, alpha, beta = 0, -a1 / a2, -c / a2
        scale = (a1 * a1 + a2 * a2) / (a2 * a2)
    elif a1 != 0:
        axis, alpha, beta = 1, -a2 / a1, -c / a1
        scale = (a1 * a1 + a2 * a2) / (a1 * a1)
    else:
        return None
    iv = clip_interval(alpha, beta, lo, hi)
    if iv == ("empty",):
        return None
    l1, h1 = iv
    if l1 is None:
        l1, h1 = lo, hi
    tlo, thi = max(l1, lo), min(h1, hi)
    if tlo > thi:
        return None
    return {"axis": axis, "alpha": alpha, "beta": beta,
            "tlo": tlo, "thi": thi,
            "len2": (thi - tlo) * (thi - tlo) * scale}


def seg_point(seg, t):
    if seg["axis"] == 0:
        return (F(t), seg["alpha"] * t + seg["beta"])
    return (seg["alpha"] * t + seg["beta"], F(t))


def seg_t(seg, p):
    return p[seg["axis"]]


def line_intersect(l1, l2):
    """run_fg2.py l.173-180, verbatim."""
    a1, a2, c1 = l1
    b1, b2, c2 = l2
    det = a1 * b2 - a2 * b1
    if det == 0:
        return None
    return ((a2 * c2 - c1 * b2) / det,
            (c1 * b1 - a1 * c2) / det)


def state_masked_forms(W1, b1, W2, b2, s):
    """profile.py l.154-169, verbatim (probe_l92 l.494-502)."""
    fs = []
    for j in range(2):
        r0 = F(0); r1 = F(0); bb = F(b2[j])
        for ii in range(2):
            if s[ii] == 1:
                w = F(W2[j][ii])
                r0 += w * F(W1[ii][0])
                r1 += w * F(W1[ii][1])
                bb += w * F(b1[ii])
        fs.append((r0, r1, bb))
    return fs


def origin_lines(params_n):
    """base_rate_census.py l.336-351, verbatim (the candidate inventory:
    L1 unit walls + per-L1-state live-reader mask lines, canonicalized)."""
    W1, b1, W2, b2, outw = params_n
    L1 = set()
    for i in range(2):
        if (F(W1[i][0]), F(W1[i][1])) != (F(0), F(0)):
            L1.add(canonical_line(F(W1[i][0]), F(W1[i][1]), F(b1[i])))
    L2 = set()
    live = [j for j in range(2) if F(outw[j]) != 0]
    for s in _product((0, 1), repeat=2):
        fs = state_masked_forms(W1, b1, W2, b2, s)
        for j in live:
            (r0, r1, bb) = fs[j]
            if (r0, r1) != (F(0), F(0)):
                L2.add(canonical_line(r0, r1, bb))
    return L1, L2


STATES = tuple(_product((0, 1), repeat=2))


def _gcd3(a, b, c):
    a, b, c = abs(a), abs(b), abs(c)
    while b:
        a, b = b, a % b
    while c:
        a, c = c, a % c
    return a


def norm_line(a1, a2, c):
    """Primitive normalization of a line: scale to coprime integers and
    apply the canonical sign convention.  Unique key per GEOMETRIC line
    (canonical_line alone fixes only the sign — (0,2,2) and (0,4,4) are
    the same line y=-1; the census stores such a line once, via its
    term-change adjacency, in whichever scale the producing form had).
    Returns None for degenerate (0-normal) tuples."""
    if (a1, a2) == (F(0), F(0)):
        return None
    dl = (a1.denominator * a2.denominator
          // _gcd3(a1.denominator, a2.denominator, 0))
    dl = dl * c.denominator // _gcd3(dl, c.denominator, 0)
    A1, A2, C = int(a1 * dl), int(a2 * dl), int(c * dl)
    g = _gcd3(A1, A2, C)
    assert g > 0
    return canonical_line(F(A1 // g), F(A2 // g), F(C // g))


def _side_piece(line, p, sigma, forms, W1, b1, outw):
    """The one-sided affine piece of f on side sigma of `line` at p.

    p: an interior point of a wall subsegment (on no other inventory
    line — guaranteed by cut construction).  Returns (a, c, state_ok):
    the affine piece a.x + c of f on the side sigma*normal, plus the
    exact continuity self-check flag (c must satisfy a.p + c = f(p)).

    Exact rational algebra only (F3).
    """
    a1n, a2n = line[0], line[1]
    # ---- L1 states on side sigma at p
    s = []
    for i in range(2):
        v = F(W1[i][0]) * p[0] + F(W1[i][1]) * p[1] + F(b1[i])
        if v > 0:
            s.append(1)
        elif v < 0:
            s.append(0)
        else:
            # p lies on unit i's L1 wall: must be THIS line (interior
            # point of the subsegment).  Sign on side sigma:
            d = sigma * (F(W1[i][0]) * a1n + F(W1[i][1]) * a2n)
            if d == 0:
                # degenerate zero-row unit (pre == 0 identically):
                # h_i = ReLU(0) = 0 either way; state immaterial (the
                # masked forms coincide).  Treat as inactive.
                assert (F(W1[i][0]), F(W1[i][1])) == (F(0), F(0))
                s.append(0)
            else:
                s.append(1 if d > 0 else 0)
    st = tuple(s)
    fs = forms[st]
    # ---- reader states under st + f's affine piece on this side
    a0 = F(0); a1c = F(0); cc = F(0)
    for j in range(2):
        if F(outw[j]) == 0:
            continue                      # dead reader: no f contribution
        (r0, r1, bb) = fs[j]
        if (r0, r1) == (F(0), F(0)):
            # reader pre-activation constant bb on this side-cell
            if bb > 0:
                cc += F(outw[j]) * bb
            continue
        v = r0 * p[0] + r1 * p[1] + bb
        if v == 0:
            # p on reader j's mask line under state st: must be THIS line
            d = sigma * (r0 * a1n + r1 * a2n)
            if d == 0:
                # mask line crosses `line` transversally at p — impossible
                # for an interior subsegment point (cut construction).
                raise AssertionError("interior point on foreign mask line")
            active = d > 0
        else:
            active = v > 0
        if active:
            a0 += F(outw[j]) * r0
            a1c += F(outw[j]) * r1
            cc += F(outw[j]) * bb
    return (a0, a1c, cc), st


def kv_wall_jump(line, p, forms, W1, b1, outw):
    """Exact two-sided gradient jump of f across `line` at interior point p.

    Returns ((d0, d1), continuity_ok): the gradient difference of the two
    one-sided affine pieces (κ_v's sides_jump; sign convention:
    side +1 minus side -1), and the exact continuity self-check
    (f must agree on the wall: a+.p + c+ == a-.p + c-).
    """
    (ap0, ap1, cp), stp = _side_piece(line, p, 1, forms, W1, b1, outw)
    (am0, am1, cm), stm = _side_piece(line, p, -1, forms, W1, b1, outw)
    cont = (ap0 * p[0] + ap1 * p[1] + cp) == (am0 * p[0] + am1 * p[1] + cm)
    return ((ap0 - am0, ap1 - am1), cont), (stp, stm)


def kv_census(params_n):
    """κ_v per net: the exact parameter-side functional-wall census on
    the census box [-4,4]^2.  Returns a dict:
      walls: {canonical line tuple: {"functional": bool, "n_subseg": int,
                                     "n_zero_jump_subseg": int,
                                     "pieces": [[u, v, d0, d1], ...]}}
      n_functional, n_walls_onbox
    pieces carries per-subsegment (u, v, gradient-difference) — the λ137
    SHEAF-PREV sidecar (composition note, report §9).
    """
    W1 = [[F(x) for x in params_n[0][0]], [F(x) for x in params_n[0][1]]]
    b1 = [F(x) for x in params_n[1]]
    W2 = [[F(x) for x in params_n[2][0]], [F(x) for x in params_n[2][1]]]
    b2 = [F(x) for x in params_n[3]]
    outw = [F(x) for x in params_n[4]]
    P = (W1, b1, W2, b2, outw)

    forms = {s: state_masked_forms(W1, b1, W2, b2, s) for s in STATES}
    L1set, L2set = origin_lines(P)
    inv = set()
    for ln in (L1set | L2set):
        nl = norm_line(*ln)
        if nl is not None:            # drop degenerate zero-normal tuples
            inv.add(nl)
    segs = {}
    for line in inv:
        segs[line] = seg_of_line(line)
    onbox = [ln for ln in sorted(inv) if segs[ln] is not None]

    cuts = {ln: set() for ln in onbox}
    for i, li in enumerate(onbox):
        for lj in onbox[i + 1:]:
            q = line_intersect(li, lj)
            if q is None:
                continue
            si, sj = segs[li], segs[lj]
            if (si["tlo"] <= seg_t(si, q) <= si["thi"] and
                    sj["tlo"] <= seg_t(sj, q) <= sj["thi"]):
                cuts[li].add(seg_t(si, q))
                cuts[lj].add(seg_t(sj, q))

    walls = {}
    n_functional = 0
    for ln in onbox:
        sg = segs[ln]
        ts = sorted(set([sg["tlo"], sg["thi"]]) | cuts[ln])
        subs = [(ts[i], ts[i + 1])
                for i in range(len(ts) - 1) if ts[i + 1] > ts[i]]
        functional = False
        n_zero = 0
        pieces = []
        for (u, v) in subs:
            t = (u + v) / 2          # interior midpoint (never a cut)
            p = seg_point(sg, t)
            ((d0, d1), cont), _sts = kv_wall_jump(ln, p, forms, W1, b1, outw)
            assert cont, "continuity self-check failed (F1-class)"
            pieces.append([u, v, d0, d1])
            if (d0, d1) != (F(0), F(0)):
                functional = True
            else:
                n_zero += 1
        walls[ln] = {"functional": functional,
                    "n_subseg": len(subs),
                    "n_zero_jump_subseg": n_zero,
                    "pieces": pieces}
        if functional:
            n_functional += 1
    return {"walls": walls, "n_functional": n_functional,
            "n_walls_onbox": len(onbox),
            "inventory": sorted(inv)}


# ------------------------- S/X extraction (§1.1/§1.2) ---------------------

def net_params_of(net):
    """(W1, b1, W2, b2, outw) from the built net (kv_census's param shape)."""
    W1, b1 = net.layers[0]
    W2, b2 = net.layers[1]
    outw = net.layers[2][0][0]
    return (W1, b1, W2, b2, outw)


def sx_keys(kv):
    """S/X content + keys per the frozen §1.1/§1.2 conventions.

    S content: per FUNCTIONAL line in the κ_v census's canonical sorted
    order: [line triple strings (norm_line string form), the ordered
    boundary chain [t_0, t_1, ..., t_k] of the subsegment segmentation].
    X content: per the same lines in the same order: [line triple
    strings, the live/dead flag per subsegment (1 iff (d0,d1) != (0,0))].
    Jump VALUES are deliberately in NEITHER (coefficient residual).
    Keys: sha256 of the canonical JSON (sort_keys + default=str).
    """
    s_lines, x_lines = [], []
    for ln in sorted(kv["walls"].keys()):
        d = kv["walls"][ln]
        if not d["functional"]:
            continue
        trip = [str(ln[0]), str(ln[1]), str(ln[2])]
        pieces = d["pieces"]
        bounds = [str(pieces[0][0])] + [str(p[1]) for p in pieces]
        flags = [1 if (p[2], p[3]) != (F(0), F(0)) else 0 for p in pieces]
        s_lines.append([trip, bounds])
        x_lines.append([trip, flags])
    return (sha(s_lines), sha(x_lines),
            len(s_lines), sum(len(e[1]) for e in x_lines))


# ------------------------------- stages -----------------------------------

def check_forbidden_modules():
    bad = [m for m in sys.modules
           if any(f in m for f in FORBIDDEN)]
    assert not bad, "forbidden module imported: %s" % bad


def main():
    t0_cpu = time.process_time()
    t0_wall = time.perf_counter()

    out_path = RESULTS
    stage = "registered-run"
    args = sys.argv[1:]
    i = 0
    while i < len(args):
        if args[i] == "--out":
            out_path = args[i + 1]; i += 2
        elif args[i] == "--stage":
            stage = args[i + 1]; i += 2
        else:
            raise SystemExit("unknown arg %r" % args[i])
    assert out_path.startswith(HERE), "outputs stay in the lane directory"

    # ---- Stage 0: grounding re-verification, BEFORE any arithmetic -----
    with open(COLUMN) as fh:
        col_rows = json.load(fh)
    assert len(col_rows) == 10000
    col = {r["n"]: r["func"] for r in col_rows}
    assert len(col) == 10000 and len(set(col.values())) == DISTINCT_FUNC
    assert all(col[n] is not None for n in range(1, 10001))
    with open(EXP043) as fh:
        res = json.load(fh)
    grounding = {
        "gap_bits_eq_frozen": res["gap_bits"] == GAP_BITS,
        "gap_frac_eq_frozen": res["gap_frac_of_H_func"] == GAP_FRAC,
        "H_func_eq_frozen": res["H_func"] == H_FUNC,
        "H_arr_eq_frozen": res["H_arr"] == H_ARR,
        "distinct_arr_eq": res["distinct_arr"] == DISTINCT_ARR,
        "distinct_func_eq": res["distinct_func"] == DISTINCT_FUNC,
        "split_classes_eq": res["split_arr_classes"] == SPLIT_CLASSES,
        "largest_split_eq": res["largest_split_n_funcs"] == LARGEST_SPLIT,
        "singleton_frac_arr_eq":
            res["singleton_frac_arr"] == SINGLETON_FRAC_ARR,
        "singleton_frac_func_eq":
            res["singleton_frac_func"] == SINGLETON_FRAC_FUNC,
        "survivors_eq": res["survivors"] == 10000,
        "skips_empty": res["skips"] == {},
        # the splits identity ON THE RECORDED data (file-side; the DERIVED
        # F3 check runs below on this lane's own keys)
        "recorded_identity_ok":
            (sum(int(k) * v for k, v
                 in res["split_size_distribution"].items()) == SPLIT_SUM
             and DISTINCT_FUNC - SPLIT_SUM == NONSPLIT
             and DISTINCT_ARR - NONSPLIT == SPLIT_CLASSES),
    }
    assert all(grounding.values()), grounding
    check_forbidden_modules()

    exhibit_nets = sorted(
        {n for e in res["exhibits"] for n in e["nets"]})
    assert exhibit_nets == [70, 93, 125, 167, 171, 306, 705, 922,
                            986, 1209], exhibit_nets
    spot_set = set(range(100, 10001, 100)) | set(exhibit_nets)

    # ---- Stage 1: walls-only first-member pass + κ_v pass (one stream) -
    g = lcg(20261120)

    def v():
        return F(next(g) % 5 - 2)

    arr_of_func = {}                 # func -> arr key (first member)
    func_of_n = [None] * (10001)     # 1-based
    arr_of_n = [None] * (10001)
    s_of_n = [None] * (10001)
    x_of_n = [None] * (10001)
    kv_func_count = [0] * (10001)
    kv_subseg_count = [0] * (10001)
    held_nets = {}
    n_built = 0
    walls_cpu = 0.0
    kv_cpu = 0.0
    abort = None
    for n in range(1, 10001):
        net = net_at(g, v)
        fk = col[n]
        func_of_n[n] = fk
        if n in spot_set:
            held_nets[n] = net
        if fk not in arr_of_func:
            ta = time.process_time()
            w = walls_only_build(net)
            walls_cpu += time.process_time() - ta
            n_built += 1
            ak = sha(sorted([[str(a), str(b), str(c)]
                             for (a, b, c) in w]))
            arr_of_func[fk] = ak
            if n_built >= 100:
                proj = walls_cpu / n_built * EXPECTED_BUILDS
                if proj > ABORT_GATE_CPU_S:
                    abort = ("walls-pass projection %.1f CPU-s over the "
                             "%.0f gate at net %d" % (proj,
                                                      ABORT_GATE_CPU_S, n))
                    break
        arr_of_n[n] = arr_of_func[fk]
        tb = time.process_time()
        kv = kv_census(net_params_of(net))
        kv_cpu += time.process_time() - tb
        (sk, xk, nfun, nsub) = sx_keys(kv)
        s_of_n[n] = sk
        x_of_n[n] = xk
        kv_func_count[n] = nfun
        kv_subseg_count[n] = nsub
        if n % 1000 == 0:
            print("  ... %d/10000 (walls_cpu %.1fs kv_cpu %.1fs)"
                  % (n, walls_cpu, kv_cpu), flush=True)
    check_forbidden_modules()
    if abort is not None:
        rec = {"status": "ABORT", "abort": abort, "n_done": n,
               "timing": {"walls_cpu_s": walls_cpu, "kv_cpu_s": kv_cpu,
                          "total_cpu_s": time.process_time() - t0_cpu,
                          "wall_s": time.perf_counter() - t0_wall}}
        with open(out_path, "w") as fh:
            json.dump(rec, fh, indent=1, default=str)
        print("ABORT:", abort)
        sys.exit(3)

    # first-member economy + refinement invariant (by construction each
    # func class carries exactly one arr key; the spot battery re-verifies
    # the invariant against FULL builds)
    assert n_built == len(arr_of_func) == len(set(col.values()))
    refinement_ok = all(
        len({arr_of_n[n] for n in range(1, 10001) if func_of_n[n] == fk})
        == 1 for fk in arr_of_func)

    # ---- Stage 2: F3 FIRST — the splits identity from DERIVED keys ----
    func_of_arr = defaultdict(set)
    nets_of_arr = defaultdict(list)
    for n in range(1, 10001):
        func_of_arr[arr_of_n[n]].add(func_of_n[n])
        nets_of_arr[arr_of_n[n]].append(n)
    split_arrs = sorted(
        [ak for ak, s in func_of_arr.items() if len(s) > 1],
        key=lambda ak: (-len(func_of_arr[ak]), ak))
    split_dist = dict(Counter(len(func_of_arr[ak]) for ak in split_arrs))
    d_distinct_arr = len(set(arr_of_n[1:10001]))
    d_split = len(split_arrs)
    d_split_sum = sum(k * c for k, c in split_dist.items())
    f3 = {
        "derived_distinct_arr": d_distinct_arr,
        "derived_split_classes": d_split,
        "derived_split_sum_funcs": d_split_sum,
        "identity_535_eq_6399_minus_5864":
            d_split == d_distinct_arr - NONSPLIT,
        "identity_5864_eq_8008_minus_2144":
            NONSPLIT == DISTINCT_FUNC - d_split_sum,
        "derived_dist_dist_eq_recorded":
            {str(k): v for k, v in split_dist.items()}
            == res["split_size_distribution"],
        "derived_largest_split_eq":
            (len(func_of_arr[split_arrs[0]]) if split_arrs else 0)
            == LARGEST_SPLIT,
    }
    # F3 gate: STOP before any entropy arithmetic on divergence
    assert f3["identity_535_eq_6399_minus_5864"], f3
    assert f3["identity_5864_eq_8008_minus_2144"], f3
    assert f3["derived_dist_dist_eq_recorded"], f3
    assert f3["derived_largest_split_eq"], f3
    assert d_distinct_arr == DISTINCT_ARR and d_split == SPLIT_CLASSES \
        and d_split_sum == SPLIT_SUM
    check_forbidden_modules()

    # ---- Stage 3: the spot verification battery (F1(iii)) -------------
    ta = time.process_time()
    battery = {"spot_nets": sorted(spot_set), "checks": {},
               "exhibit_checks": [], "multi_member": {}}
    for n in sorted(spot_set):
        net = held_nets[n]
        region = reps.build(net)["region"]
        w_full = region["walls"]
        w_lane = walls_only_build(net)
        checks = {
            "walls_byte_exact": w_lane == w_full,
            "arr_key_eq_full_build":
                sha(sorted([[str(a), str(b), str(c)]
                            for (a, b, c) in w_full])) == arr_of_n[n],
            "func_key_eq_column": sha(region) == col[n],
        }
        assert all(checks.values()), (n, checks)
        battery["checks"][n] = checks
    for e in res["exhibits"]:
        for k in e["nets"]:
            net = held_nets[k]
            region = reps.build(net)["region"]
            ek = {
                "net": k,
                "arr_key_eq_recorded": arr_of_n[k] == e["arr_key"],
                "walls_eq_recorded":
                    sorted([[str(a), str(b), str(c)]
                            for (a, b, c) in region["walls"]])
                    == e["net_regions"][str(k)]["walls"],
                "func_key_eq_column": sha(region) == col[k],
            }
            assert all(v for kk, v in ek.items() if kk != "net"), (k, ek)
            battery["exhibit_checks"].append(ek)
    # multi-member: the largest func class + one repeated-func member
    # inside EACH of the two largest split arr classes
    func_nets = defaultdict(list)
    for n in range(1, 10001):
        func_nets[func_of_n[n]].append(n)
    largest_func = max(func_nets, key=lambda fk: len(func_nets[fk]))
    mm = {"largest_func_class": {
        "func": largest_func, "size": len(func_nets[largest_func]),
        "nets": func_nets[largest_func][:2],
        "regions_identical": None}}
    r0 = reps.build(held_nets.get(
        func_nets[largest_func][0], None) or net_replay(
            func_nets[largest_func][0]))["region"]
    r1 = reps.build(held_nets.get(
        func_nets[largest_func][1], None) or net_replay(
            func_nets[largest_func][1]))["region"]
    j0 = json.dumps(r0, sort_keys=True, default=str)
    j1 = json.dumps(r1, sort_keys=True, default=str)
    mm["largest_func_class"]["regions_identical"] = (j0 == j1)
    assert j0 == j1
    chosen_splits = []
    for ak in split_arrs:
        fc = Counter(func_of_n[n] for n in nets_of_arr[ak])
        best = max(fc, key=lambda f: fc[f])
        if fc[best] >= 2:
            chosen_splits.append((ak, best, fc[best]))
        if len(chosen_splits) == 2:
            break
    assert len(chosen_splits) == 2
    for si, (ak, fk, sz) in enumerate(chosen_splits):
        nets2 = [n for n in nets_of_arr[ak] if func_of_n[n] == fk][:2]
        ra = reps.build(held_nets.get(nets2[0], None)
                        or net_replay(nets2[0]))["region"]
        rb = reps.build(held_nets.get(nets2[1], None)
                        or net_replay(nets2[1]))["region"]
        ja = json.dumps(ra, sort_keys=True, default=str)
        jb = json.dumps(rb, sort_keys=True, default=str)
        key = "split_class_%d" % (si + 1)
        mm[key] = {"arr": ak[:16], "func": fk, "func_members": sz,
                   "nets": nets2, "regions_identical": ja == jb}
        assert ja == jb
    battery["multi_member"] = mm
    battery["all_pass"] = True
    battery_cpu = time.process_time() - ta
    check_forbidden_modules()

    # ---- Stage 4: the decomposition pass (entropies + parts) -----------
    cF, cA = Counter(), Counter()
    cAF, cAS, cASF = Counter(), Counter(), Counter()
    cASX, cASXF = Counter(), Counter()
    cAX, cAXF = Counter(), Counter()
    cS, cX, cSF, cXF = Counter(), Counter(), Counter(), Counter()
    for n in range(1, 10001):
        f_, a_, s_, x_ = func_of_n[n], arr_of_n[n], s_of_n[n], x_of_n[n]
        cF[f_] += 1
        cA[a_] += 1
        cAF[(a_, f_)] += 1
        cAS[(a_, s_)] += 1
        cASF[(a_, s_, f_)] += 1
        cASX[(a_, s_, x_)] += 1
        cASXF[(a_, s_, x_, f_)] += 1
        cAX[(a_, x_)] += 1
        cAXF[(a_, x_, f_)] += 1
        cS[s_] += 1
        cX[x_] += 1
        cSF[(s_, f_)] += 1
        cXF[(x_, f_)] += 1
    hF, hA = H(cF), H(cA)
    hAF, hAS, hASF = H(cAF), H(cAS), H(cASF)
    hASX, hASXF = H(cASX), H(cASXF)
    hAX, hAXF = H(cAX), H(cAXF)
    hS, hX = H(cS), H(cX)
    hSF, hXF = H(cSF), H(cXF)

    # F1: bit-exact grounding against the registered run
    f1 = {
        "H_func_lane": hF, "H_func_recorded": res["H_func"],
        "H_func_delta": hF - res["H_func"],
        "H_arr_lane": hA, "H_arr_recorded": res["H_arr"],
        "H_arr_delta": hA - res["H_arr"],
        "gap_lane": hF - hA, "gap_recorded": res["gap_bits"],
        "gap_bit_exact": (hF - hA) == res["gap_bits"],
        "distinct_arr_lane": len(cA),
        "distinct_func_lane": len(cF),
        "singleton_frac_func_lane":
            sum(1 for c in cF.values() if c == 1) / max(len(cF), 1),
        "singleton_frac_arr_lane":
            sum(1 for c in cA.values() if c == 1) / max(len(cA), 1),
    }
    assert f1["H_func_delta"] == 0.0, f1
    assert f1["H_arr_delta"] == 0.0, f1
    assert f1["gap_bit_exact"], f1
    assert f1["singleton_frac_func_lane"] == SINGLETON_FRAC_FUNC
    assert f1["singleton_frac_arr_lane"] == SINGLETON_FRAC_ARR
    gap = res["gap_bits"]

    # F2: support-size monotonicity (each conditioning refines)
    supports = {"A": len(cA), "S": len(cS), "X": len(cX), "F": len(cF),
                "AF": len(cAF), "AS": len(cAS), "ASF": len(cASF),
                "ASX": len(cASX), "ASXF": len(cASXF),
                "AX": len(cAX), "AXF": len(cAXF),
                "SF": len(cSF), "XF": len(cXF)}
    assert supports["A"] <= supports["AS"] <= supports["ASX"] \
        <= supports["ASXF"], supports
    assert supports["A"] <= supports["AX"] <= supports["AXF"] \
        <= supports["ASXF"], supports
    assert supports["F"] <= supports["AF"] <= supports["ASF"] \
        <= supports["ASXF"], supports

    # CODE-AF (arrangement-first) — each formula hard-coded from §2
    af_arrangement = (hAS - hA) - (hASF - hAF)
    af_extent = (hASX - hAS) - (hASXF - hASF)
    af_coefficient = hASXF - hASX
    af_sum = af_arrangement + af_extent + af_coefficient
    # CODE-EF (extent-first) — each formula hard-coded from §2
    ef_extent = (hAX - hA) - (hAXF - hAF)
    ef_arrangement = (hASX - hAX) - (hASXF - hAXF)
    ef_coefficient = hASXF - hASX          # the shared terminus, recomputed
    ef_sum = ef_arrangement + ef_extent + ef_coefficient
    TOL = 1e-9
    parts = {
        "CODE-AF": {
            "arrangement_I_F_S_given_A": af_arrangement,
            "extent_I_F_X_given_AS": af_extent,
            "coefficient_H_F_given_ASX": af_coefficient,
            "sum": af_sum, "sum_minus_gap": af_sum - gap,
            "sum_ok": abs(af_sum - gap) <= TOL,
            "nonneg_ok": (af_arrangement >= -TOL and af_extent >= -TOL
                          and af_coefficient >= -TOL),
        },
        "CODE-EF": {
            "extent_I_F_X_given_A": ef_extent,
            "arrangement_I_F_S_given_AX": ef_arrangement,
            "coefficient_H_F_given_ASX": ef_coefficient,
            "sum": ef_sum, "sum_minus_gap": ef_sum - gap,
            "sum_ok": abs(ef_sum - gap) <= TOL,
            "nonneg_ok": (ef_arrangement >= -TOL and ef_extent >= -TOL
                          and ef_coefficient >= -TOL),
        },
        "shared_terminus_cross_check": af_coefficient == ef_coefficient,
    }
    assert parts["CODE-AF"]["sum_ok"], parts
    assert parts["CODE-EF"]["sum_ok"], parts
    assert parts["CODE-AF"]["nonneg_ok"], parts
    assert parts["CODE-EF"]["nonneg_ok"], parts
    assert parts["shared_terminus_cross_check"]

    # the bars, read BOTH WAYS (frozen VERBATIM, §2)
    af_ext_share = af_extent / gap
    ef_ext_share = ef_extent / gap
    coeff_share = af_coefficient / gap
    bar_extent_each_code = {"CODE-AF": af_ext_share >= 0.5,
                            "CODE-EF": ef_ext_share >= 0.5}
    bar_coefficient_each_code = {"CODE-AF": coeff_share < 0.2,
                                 "CODE-EF": coeff_share < 0.2}
    codes_agree = bar_extent_each_code["CODE-AF"] \
        == bar_extent_each_code["CODE-EF"]
    bar = {
        "BAR-EXTENT-DOMINANT": (bar_extent_each_code["CODE-AF"]
                                and bar_extent_each_code["CODE-EF"]),
        "BAR-COEFFICIENT-DOMINANT": (bar_coefficient_each_code["CODE-AF"]
                                     and bar_coefficient_each_code["CODE-EF"]),
        "codes_agree_on_extent_dominance": codes_agree,
        "disagreement_is_convention_data": not codes_agree,
    }
    if bar["BAR-EXTENT-DOMINANT"] and bar["BAR-COEFFICIENT-DOMINANT"]:
        bar["headline"] = "BOTH BARS FIRE: extent ≥ 50% AND coefficient < 20% under both codes"
    elif bar["BAR-EXTENT-DOMINANT"]:
        bar["headline"] = "BAR-EXTENT-DOMINANT"
    elif bar["BAR-COEFFICIENT-DOMINANT"]:
        bar["headline"] = "BAR-COEFFICIENT-DOMINANT"
    elif not codes_agree:
        bar["headline"] = ("CONVENTION-DATA: the two codes disagree on "
                           "extent dominance — registered, NO headline "
                           "(the headline dies honestly)")
    else:
        bar["headline"] = ("NEITHER BAR (graded middle): extent < 50% "
                           "and coefficient >= 20% under both codes")

    check_forbidden_modules()

    # ---- Stage 5: the atomic results write ------------------------------
    total_cpu = time.process_time() - t0_cpu
    total_wall = time.perf_counter() - t0_wall
    out = {
        "status": "OK",
        "stage": stage,
        "lane": "lambda184-decoration-anatomy C-5 (unit 200)",
        "grounding_reverified": grounding,
        "walls_pass": {
            "n_first_member_builds": n_built,
            "expected_builds": EXPECTED_BUILDS,
            "abort_gate_cpu_s": ABORT_GATE_CPU_S,
            "refinement_invariant_construction": refinement_ok,
        },
        "kv_pass": {
            "nets": 10000,
            "n_functional_hist": {
                str(k): v for k, v in sorted(
                    Counter(kv_func_count[1:10001]).items())},
            "total_functional_lines":
                sum(kv_func_count[1:10001]),
            "total_subsegments": sum(kv_subseg_count[1:10001]),
        },
        "F3": f3,
        "battery": battery,
        "F1": f1,
        "supports": supports,
        "entropies": {
            "H_F": hF, "H_A": hA, "H_S": hS, "H_X": hX,
            "H_AF": hAF, "H_AS": hAS, "H_ASF": hASF,
            "H_ASX": hASX, "H_ASXF": hASXF,
            "H_AX": hAX, "H_AXF": hAXF, "H_SF": hSF, "H_XF": hXF,
        },
        "parts": parts,
        "shares": {
            "CODE-AF": {
                "arrangement": af_arrangement / gap,
                "extent": af_ext_share,
                "coefficient": coeff_share},
            "CODE-EF": {
                "arrangement": ef_arrangement / gap,
                "extent": ef_ext_share,
                "coefficient": coeff_share},
        },
        "bars": bar,
        "timing": {
            "walls_cpu_s": walls_cpu,
            "kv_cpu_s": kv_cpu,
            "battery_cpu_s": battery_cpu,
            "decomp_cpu_s": max(
                0.0, total_cpu - walls_cpu - kv_cpu - battery_cpu),
            "total_cpu_s": total_cpu,
            "wall_s": total_wall,
            "ceiling_cpu_s": 600.0,
            "within_ceiling": total_cpu <= 600.0,
        },
    }
    tmp = out_path + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(out, fh, indent=1, default=str)
    os.replace(tmp, out_path)

    # ---- Stage 6: the persistent cost-ledger append ----------------------
    entry = {"stage": stage,
             "date": time.strftime("%Y-%m-%d %H:%M:%S %Z"),
             "cpu_s": round(total_cpu, 3),
             "wall_s": round(total_wall, 3),
             "walls_cpu_s": round(walls_cpu, 3),
             "kv_cpu_s": round(kv_cpu, 3),
             "battery_cpu_s": round(battery_cpu, 3)}
    with open(LEDGER, "a") as fh:
        fh.write(json.dumps(entry, sort_keys=True) + "\n")

    print("=" * 64)
    print("walls builds: %d (expected %d)  walls_cpu %.1fs  kv_cpu %.1fs"
          % (n_built, EXPECTED_BUILDS, walls_cpu, kv_cpu))
    print("F3: splits %d = %d − %d; Σ size×count %d = %d − %d"
          % (d_split, d_distinct_arr, NONSPLIT, d_split_sum,
             DISTINCT_FUNC, NONSPLIT))
    print("F1: H_func Δ %.1e  H_arr Δ %.1e  gap bit-exact %s"
          % (f1["H_func_delta"], f1["H_arr_delta"],
             f1["gap_bit_exact"]))
    print("CODE-AF: arr %.6f  extent %.6f  coeff %.6f  (sum-Δ %.2e)"
          % (af_arrangement, af_extent, af_coefficient, af_sum - gap))
    print("CODE-EF: extent %.6f  arr %.6f  coeff %.6f  (sum-Δ %.2e)"
          % (ef_extent, ef_arrangement, ef_coefficient, ef_sum - gap))
    print("shares AF: extent %.4f  coeff %.4f | EF: extent %.4f"
          % (af_ext_share, coeff_share, ef_ext_share))
    print("BARS:", json.dumps(bar))
    print("cpu %.1fs wall %.1fs -> %s" % (total_cpu, total_wall, out_path))


def net_replay(n_target):
    """LCG replay to net n (run_exp043.py l.243-253 exhibit-replay idiom)."""
    g2 = lcg(20261120)

    def v2():
        return F(next(g2) % 5 - 2)

    k = 0
    while k < n_target:
        net = net_at(g2, v2)
        k += 1
        if k == n_target:
            return net


if __name__ == "__main__":
    main()
