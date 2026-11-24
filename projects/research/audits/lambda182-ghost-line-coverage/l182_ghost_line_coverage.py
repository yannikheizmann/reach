#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""λ182 (unit 198) — W13-C GHOST LINE COVERAGE executor: the GLOBAL
on-box inertness share of the 312 residual (ghost) pairs' wall lines
on the corrected 24-net a0+a1 trained cohort — every cell-crossing
site enumerated per line, Δ_state measured at each, the per-line
kink-site counts co-reported.

THIS FILE = the pinned λ176 executor (l176_trained_anatomy.py, sha256
ab0673d6943882bc86ea01ae00ca081048481c4e454b29f1286d7e1923f06158,
asserted on disk at load below) BYTE-COPIED with ONLY the declared
additions of the λ182 skeleton §3.6, every one marked with a
"λ182 MARKED ADDITION" comment.  Everything unmarked is the λ176
executor line-for-line (the λ180 byte-copy idiom).  The unmarked
text is verifiable: diff vs the pinned original shows exactly the
marked hunks.

PREREGISTRATION: report.md in this directory, frozen at commit
c0464d2 BEFORE this implementation existed (the write-first
mandate).  Every operational decision below is the skeleton §3
verbatim; the class definitions + precedence rule were frozen at the
skeleton BEFORE any classification (F3).

MACHINERY PROVENANCE (the skeleton's L0 pins, asserted at load):
  - census.py  sha cdf43bcbbe707bcb37830479dbbbd746b7d823d851108956073ecef8ae330c9c
    consumed importlib-direct THROUGH the pinned λ173 module (which
    itself asserts the census.py + λ157 sha pins at ITS load).
  - the λ173 module (l173_trained_glue.py)
    sha 279849a691b4ddaf2e0a8d53154d1fbf6fca32737709717d90de94a2cf436595
    consumed importlib-direct as the machinery substrate: the frozen
    rebuild path (census symbols), walk_cells_173, glue_cells_173
    (the GA1–GA8 census), make_ctx_173, pieces_of_cells,
    piece_of_derived, _edges_of, cohort_tags, F1Divergence.  The
    per-query battery is NOT run (λ173's own record is the
    product-identity authority; this probe adds no claim there).
  - the λ157 module sha 41ba22c0… (instruments via the λ173 module).

THE FROZEN ATTRIBUTION (skeleton §3.2–§3.4, transcribed):
  per equal-term pair (A, B, wall w): the shared segment S (the
  positive-length overlap of A's and B's edges on the wall's
  canonical key); m = S's exact midpoint; witness directions d_X =
  c_X − m with c_X the FIRST strictly-interior point of X in the
  frozen family (centroid → centroid-vertex midpoints → edge
  midpoints); near-segment states via the open-ray sign rule; unit
  maps (layer-1 global affine; layer-2 the masked form under the
  side's parent state); Δ_state (active-bit differs) / Δ_map;
  DUPLICATE-UNIT checked FIRST among Δ_state (identical maps on
  BOTH sides, exact Fractions); COMBO iff Δ_state ≠ ∅ and not dup;
  RESIDUAL iff Δ_state = ∅; dual := the dup-attributed pairs (the
  declared structural containment); WITNESS-AMBIGUOUS the named
  exception (ray degeneracy), excluded from class counts, reported,
  bars read over the full 370.

EXACTNESS: exact Fractions in every decision path; floats ONLY in
the quarantined training/drift step (census train_mlp +
rationalize + max_drift) + timing records (F2).  No 2^W
enumeration anywhere (ENUM_GUARD recorded; the walk is
incremental).  Op conventions uncalled-for here (no per-query
comparison is run).

HYGIENE: single process, nice 19 (set by the λ173 module import),
__main__-guarded; results written with a single json.dump;
probe_pair87.py / l78-fg-p1-verify2.py / l78-fg-p1-verify.py NEVER
imported (asserted at run end); exp-045 (PID 55101) never touched;
the concurrent λ175 lane's files never opened.

Usage:
  l182_ghost_line_coverage.py smoke TAG  (bring-up; output to $TMPDIR)
  l182_ghost_line_coverage.py run [OUT]  (the registered L1 cohort, 24 nets)
  l182_ghost_line_coverage.py wrapper    (the machine wrapper verdict:
        compares the registered results-l182.json vs the separate-path
        wrapper re-run record, never touching the registered file)
"""
import hashlib
import importlib.util
import json
import os
import sys
import time
from fractions import Fraction as F

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
E024 = os.path.join(ROOT, "experiments",
                    "exp-024-trained-net-scale-probe")
FROZEN = os.path.join(E024, "results", "results-run3.json")
L173PATH = os.path.join(ROOT, "audits", "lambda173-trained-glue",
                        "l173_trained_glue.py")
L173RESULTS = os.path.join(ROOT, "audits", "lambda173-trained-glue",
                           "results-l173.json")
# ---- λ182 MARKED ADDITION: the pinned λ176 module (the byte-copy
# source, sha-asserted below) + the frozen λ176 record (the F1 leg-3
# byte-match target) + the skeleton's frozen 79-line enumeration.
L176PATH = os.path.join(ROOT, "audits", "lambda176-trained-anatomy",
                        "l176_trained_anatomy.py")
L176RESULTS = os.path.join(ROOT, "audits", "lambda176-trained-anatomy",
                           "results-l176.json")
SHA_L176_ORIG = ("ab0673d6943882bc86ea01ae00ca081048481c4e454b29f1"
                 "286d7e1923f06158")
# the frozen 79-line enumeration (skeleton §5.4; the DECLARED
# denominator): (tag, wall) identities of the 312 residual pairs'
# distinct wall lines.
FROZEN_LINES = [
    ("bump-a0-s1", 0), ("bump-a0-s1", 2), ("bump-a0-s1", 3),
    ("bump-a0-s1", 4), ("bump-a0-s2", 0), ("bump-a0-s2", 1),
    ("bump-a0-s2", 3), ("bump-a0-s2", 4), ("bump-a0-s2", 5),
    ("bump-a0-s2", 6), ("bump-a0-s2", 8), ("bump-a1-s0", 0),
    ("bump-a1-s0", 2), ("bump-a1-s0", 3), ("bump-a1-s0", 4),
    ("bump-a1-s0", 7), ("bump-a1-s0", 8), ("bump-a1-s0", 9),
    ("bump-a1-s0", 10), ("bump-a1-s1", 0), ("bump-a1-s1", 1),
    ("bump-a1-s1", 2), ("bump-a1-s1", 3), ("bump-a1-s1", 4),
    ("bump-a1-s1", 6), ("bump-a1-s1", 9), ("bump-a1-s2", 0),
    ("bump-a1-s2", 1), ("bump-a1-s2", 2), ("fold-a0-s1", 2),
    ("fold-a0-s2", 1), ("fold-a0-s2", 2), ("fold-a0-s2", 3),
    ("fold-a0-s2", 4), ("fold-a1-s0", 1), ("fold-a1-s0", 2),
    ("fold-a1-s0", 4), ("fold-a1-s2", 0), ("fold-a1-s2", 1),
    ("fold-a1-s2", 2), ("fold-a1-s2", 3), ("fold-a1-s2", 6),
    ("fold-a1-s2", 7), ("pwl3-a0-s0", 0), ("pwl3-a0-s0", 1),
    ("pwl3-a0-s0", 2), ("pwl3-a0-s0", 3), ("pwl3-a0-s0", 4),
    ("pwl3-a0-s0", 7), ("pwl3-a0-s0", 8), ("pwl3-a0-s1", 0),
    ("pwl3-a0-s1", 1), ("pwl3-a0-s2", 0), ("pwl3-a0-s2", 1),
    ("pwl3-a1-s1", 1), ("pwl3-a1-s1", 3), ("pwl3-a1-s1", 4),
    ("xor4-a0-s0", 2), ("xor4-a0-s0", 3), ("xor4-a0-s1", 0),
    ("xor4-a0-s1", 1), ("xor4-a0-s1", 2), ("xor4-a0-s1", 4),
    ("xor4-a0-s1", 5), ("xor4-a0-s2", 0), ("xor4-a0-s2", 1),
    ("xor4-a0-s2", 2), ("xor4-a0-s2", 4), ("xor4-a1-s0", 0),
    ("xor4-a1-s0", 1), ("xor4-a1-s0", 3), ("xor4-a1-s0", 5),
    ("xor4-a1-s0", 6), ("xor4-a1-s0", 7), ("xor4-a1-s1", 1),
    ("xor4-a1-s1", 2), ("xor4-a1-s1", 4), ("xor4-a1-s2", 0),
    ("xor4-a1-s2", 1),
]

NEVER_IMPORT = ("probe_pair87", "l78-fg-p1-verify2", "l78-fg-p1-verify")

SHA_L173 = ("279849a691b4ddaf2e0a8d53154d1fbf6fca32737709"
            "717d90de94a2cf436595")


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for blk in iter(lambda: fh.read(65536), b""):
            h.update(blk)
    return h.hexdigest()


assert _sha256(L173PATH) == SHA_L173, "L0 PIN: the λ173 module drifted"
# λ182 MARKED ADDITION: the byte-copy source pin (the λ176 module on
# disk must be exactly the registered executor this file copies).
assert _sha256(L176PATH) == SHA_L176_ORIG, \
    "L0 PIN: the byte-copied λ176 module drifted"
assert len(FROZEN_LINES) == 79 and len(set(FROZEN_LINES)) == 79, \
    "L0 PIN: the frozen line enumeration is not 79 distinct lines"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


L173 = _load("l173_pinned", L173PATH)
census = L173.census
R = L173.R
tropics = L173.tropics
walk_cells_173 = L173.walk_cells_173
glue_cells_173 = L173.glue_cells_173
make_ctx_173 = L173.make_ctx_173
pieces_of_cells = L173.pieces_of_cells
piece_of_derived = L173.piece_of_derived
_edges_of = L173._edges_of
_canon_key_nc = L173._canon_key_nc
cohort_tags = L173.cohort_tags
parse_tag = L173.parse_tag
F1Divergence = L173.F1Divergence
rederive_cells = L173.rederive_cells
fit_terms = L173.fit_terms
cell_vertices = L173.cell_vertices
box_cons = L173.box_cons


class WitnessAmbiguous(Exception):
    """The §3.7 named exception: an affine witness degeneracy (the
    value at m AND the ray slope both 0 — the unit's boundary
    contains the witness ray).  Recorded per pair; the pair is
    excluded from the class counts, never silently skipped."""


def _strict_interior(cons, p):
    """Strictly inside the open cell (a·x < bb for every closed con)
    — the λ173 piece_of_derivative helper convention, transcribed."""
    for (a, bb) in cons:
        if a[0] * p[0] + a[1] * p[1] >= bb:
            return False
    return True


# =====================================================================
# THE FROZEN ATTRIBUTION MACHINERY (skeleton §3.2–§3.4)
# =====================================================================
def _interior_witness(poly, cons):
    """The FIRST strictly-interior point in the frozen family
    (centroid → centroid-vertex midpoints in polygon order → edge
    midpoints in polygon order).  Asserts one exists (a full-dim
    convex cell always has one)."""
    n = len(poly)
    accx = poly[0][0]
    for p in poly[1:]:
        accx = accx + p[0]
    accy = poly[0][1]
    for p in poly[1:]:
        accy = accy + p[1]
    cx = accx / n
    cy = accy / n
    family = [(cx, cy)]
    for t in range(n):
        p = poly[t]
        family.append(((cx + p[0]) * F(1, 2), (cy + p[1]) * F(1, 2)))
    for t in range(n):
        p = poly[t]
        q = poly[(t + 1) % n]
        family.append(((p[0] + q[0]) * F(1, 2), (p[1] + q[1]) * F(1, 2)))
    for s in family:
        if _strict_interior(cons, s):
            return s
    raise AssertionError("no strictly-interior witness in the family")


def _near_sign(r0, r1, bb, m, d):
    """The open-ray sign rule (skeleton §3.3): sign of the affine
    function φ(x) = r0·x1 + r1·x2 + bb along m + t·d, t → 0+."""
    v = r0 * m[0] + r1 * m[1] + bb
    if v > 0:
        return 1
    if v < 0:
        return -1
    s = r0 * d[0] + r1 * d[1]
    if s > 0:
        return 1
    if s < 0:
        return -1
    raise WitnessAmbiguous(
        f"ray degeneracy: value and slope both 0 "
        f"(r=({r0},{r1}), bb={bb}, m={m}, d={d})")


def _unit_id(layer, idx):
    return f"{layer}:{idx}"


def _map_str(mp):
    ((r0, r1), bb) = mp
    return [str(r0), str(r1), str(bb)]


def attribute_pair(net, forms_all, walls, wall_idx, dA, dB):
    """The frozen per-pair attribution (skeleton §3.2–§3.4).

    dA / dB: the derived-cell dicts {'cons', 'combo', 'poly'} of the
    pair's two sides.  Returns the attribution record (plain data;
    Fractions stringified).  Raises WitnessAmbiguous (§3.7) or
    AssertionError (structural defects — propagate as per-net
    exceptions)."""
    h1 = net.sizes[1]
    h2 = net.sizes[2]
    W1, b1 = net.layers[0]
    (alpha, beta, gamma) = walls[wall_idx]
    ka = _canon_key_nc(alpha, beta, gamma)
    # ---- the shared segment S (the positive-length overlap of the
    # two cells' edges on the wall's canonical key)
    eA = _edges_of(dA)
    eB = _edges_of(dB)
    segsA = [(lo, hi) for (k, lo, hi) in eA if k == ka]
    segsB = [(lo, hi) for (k, lo, hi) in eB if k == ka]
    assert len(segsA) == 1 and len(segsB) == 1, \
        "shared-line edge multiplicity != 1 per side"
    lo = max(segsA[0][0], segsB[0][0])
    hi = min(segsA[0][1], segsB[0][1])
    assert lo < hi, "shared segment of nonpositive length"
    mid = (lo + hi) * F(1, 2)
    # ---- m: the exact midpoint of S as a POINT on the wall line
    if beta != 0:                       # non-vertical: param = x
        mx = mid
        my = (-gamma - alpha * mx) / beta
    else:                               # vertical: param = y
        assert alpha != 0, "degenerate wall (a,b)=(0,0)"
        mx = -gamma / alpha
        my = mid
    m = (mx, my)
    # ---- witness directions (the frozen interior family)
    cA = _interior_witness(dA["poly"], dA["cons"])
    cB = _interior_witness(dB["poly"], dB["cons"])
    d_A = (cA[0] - m[0], cA[1] - m[1])
    d_B = (cB[0] - m[0], cB[1] - m[1])
    assert (d_A[0] != 0 or d_A[1] != 0) and (d_B[0] != 0 or d_B[1] != 0), \
        "witness == segment midpoint"

    def side_state(side_d):
        """(parent bits, per-unit near-segment states + maps) on one
        side.  Layer-1 first (the parent state), then the layer-2
        masked forms under that parent (skeleton §3.3)."""
        # layer-1 near-signs → the parent state bits
        s_bits = []
        l1_state = {}
        for u in range(h1):
            ns = _near_sign(F(W1[u][0]), F(W1[u][1]), F(b1[u]), m, side_d)
            bit = 1 if ns == 1 else 0
            s_bits.append(bit)
            l1_state[_unit_id("l1", u)] = bit
        s = tuple(s_bits)
        # layer-2 masked forms under s (the frozen tropics convention)
        forms = forms_all[s]
        l2_state = {}
        l2_map = {}
        for k in range(h2):
            ((r0, r1), bb) = forms[k]
            if r0 == 0 and r1 == 0:
                # zero form (r=(0,0), bb=0): contributes nothing,
                # never active (the exp-014 convention); constant
                # nonzero form: state = sign(bb), no ray needed
                if bb == 0:
                    l2_state[_unit_id("l2", k)] = None
                else:
                    l2_state[_unit_id("l2", k)] = 1 if bb > 0 else 0
            else:
                ns = _near_sign(r0, r1, bb, m, side_d)
                l2_state[_unit_id("l2", k)] = 1 if ns == 1 else 0
            l2_map[_unit_id("l2", k)] = ((r0, r1), bb)
        return s, l1_state, l2_state, l2_map

    sA, l1sA, l2sA, l2mA = side_state(d_A)
    sB, l1sB, l2sB, l2mB = side_state(d_B)
    # ---- unit maps (layer-1 global; layer-2 per-side masked forms)
    maps = {}
    states = {}
    for u in range(h1):
        uid = _unit_id("l1", u)
        gm = ((F(W1[u][0]), F(W1[u][1])), F(b1[u]))
        maps[uid] = (gm, gm)          # (map_A, map_B) — identical
        states[uid] = (l1sA[uid], l1sB[uid])
    for k in range(h2):
        uid = _unit_id("l2", k)
        maps[uid] = (l2mA[uid], l2mB[uid])
        states[uid] = (l2sA[uid], l2sB[uid])

    def active(uid, which):
        st = states[uid][which]
        return 0 if st is None else st

    # ---- Δ_state / Δ_map (skeleton §3.4)
    delta_state = [uid for uid in sorted(states)
                   if active(uid, 0) != active(uid, 1)]
    delta_map = [uid for uid in sorted(states)
                 if uid not in delta_state
                 and maps[uid][0] != maps[uid][1]]
    # ---- DUPLICATE-UNIT checked FIRST (the precedence rule): among
    # Δ_state, two distinct units with identical maps on BOTH sides
    dup_witness = None
    for a in range(len(delta_state)):
        for b in range(a + 1, len(delta_state)):
            ua, ub = delta_state[a], delta_state[b]
            if maps[ua][0] == maps[ub][0] and maps[ua][1] == maps[ub][1]:
                dup_witness = (ua, ub, maps[ua][0], maps[ua][1])
                break
        if dup_witness is not None:
            break
    if dup_witness is not None:
        cls = "duplicate_unit"
    elif delta_state:
        cls = "combo"
    else:
        cls = "residual"
    return {
        "class": cls,
        "dual": cls == "duplicate_unit",
        "n_switch": len(delta_state),
        "switchers": [[uid, states[uid][0] if states[uid][0] is not None
                       else None, states[uid][1]
                       if states[uid][1] is not None else None]
                      for uid in delta_state],
        "dmap_units": delta_map,
        "dup_witness": ([dup_witness[0], dup_witness[1],
                         _map_str(dup_witness[2]),
                         _map_str(dup_witness[3])]
                        if dup_witness is not None else None),
        "parent_A": list(sA), "parent_B": list(sB),
        "maps_switch": {uid: {"A": _map_str(maps[uid][0]),
                              "B": _map_str(maps[uid][1])}
                        for uid in delta_state + delta_map},
    }


# =====================================================================
# λ182 MARKED ADDITION — THE SITE STAGE (skeleton §3.2–§3.5): the
# per-line site enumeration + the per-site Δ_state measurement + the
# per-line rollup.  Everything reuses the frozen λ176/λ173 machinery
# above VERBATIM (attribute_pair, _edges_of, _canon_key_nc,
# cell_vertices, WitnessAmbiguous).
# =====================================================================
def ghost_line_coverage(net, walls, fitted, forms_all, line_stats,
                        residual_walls, tag):
    """The λ182 site stage.  residual_walls: the sorted wall indices
    hosting residual pairs on this net.  Returns the per-net
    ghost-coverage record (plain, JSON-native data)."""
    t0 = time.perf_counter()
    n_cells = len(fitted)
    polys = [cell_vertices({"cons": c["cons"]}) for c in fitted]
    edges_per_cell = [
        _edges_of({"cons": fitted[idx]["cons"], "poly": polys[idx]})
        for idx in range(n_cells)]
    lines_out = []
    two_by_two = {"eq_term_delta_empty": 0,
                  "eq_term_delta_nonempty": 0,
                  "uneq_term_delta_empty": 0,
                  "uneq_term_delta_nonempty": 0,
                  "exception_sites": 0}
    switch_layer_hist = {}
    for w in residual_walls:
        (alpha, beta, gamma) = walls[w]
        ka = _canon_key_nc(alpha, beta, gamma)
        # per-cell maximal ka-interval (convexity: one interval per
        # cell; collinear runs asserted contiguous, then merged)
        ivals = {}
        for idx in range(n_cells):
            runs = [(lo, hi) for (k, lo, hi) in edges_per_cell[idx]
                    if k == ka]
            if not runs:
                continue
            runs.sort()
            lo0, hi0 = runs[0]
            for (lo, hi) in runs[1:]:
                assert lo == hi0, \
                    "ka-edges of one cell not contiguous (convexity)"
                hi0 = hi
            ivals[idx] = (lo0, hi0)
        # sites: strictly-overlapping ka-intervals (the
        # _shared_segment convention: max(lo) < min(hi))
        sites = []
        cells_on = sorted(ivals)
        for a_pos in range(len(cells_on)):
            for b_pos in range(a_pos + 1, len(cells_on)):
                i = cells_on[a_pos]
                j = cells_on[b_pos]
                lo = max(ivals[i][0], ivals[j][0])
                hi = min(ivals[i][1], ivals[j][1])
                if lo < hi:
                    sites.append((lo, hi, i, j))
        sites.sort()
        # ---- F2 completeness cross-check vs the census line_stats
        # (two independent reads of the SAME fitted subdivision —
        # divergence is an implementation-defect KILL, not a datum)
        st = line_stats[ka]
        if len(sites) != st["adjacent_pairs"]:
            raise F1Divergence(
                tag, "line_stats_adjacent_pairs",
                f"wall {w}: derived sites {len(sites)} != census "
                f"adjacent_pairs {st['adjacent_pairs']}")
        n_eq = 0
        n_uneq = 0
        n_kink = 0
        n_exc = 0
        site_records = []
        for (lo, hi, i, j) in sites:
            term_eq = fitted[i]["term"] == fitted[j]["term"]
            if term_eq:
                n_eq += 1
            else:
                n_uneq += 1
            dA = {"cons": fitted[i]["cons"],
                  "combo": fitted[i]["combo"], "poly": polys[i]}
            dB = {"cons": fitted[j]["cons"],
                  "combo": fitted[j]["combo"], "poly": polys[j]}
            exc = None
            att = None
            try:
                att = attribute_pair(net, forms_all, walls, w, dA, dB)
            except WitnessAmbiguous as e:
                exc = f"WITNESS-AMBIGUOUS: {str(e)[:200]}"
            except AssertionError as e:
                exc = f"SITE-STRUCTURAL: {type(e).__name__}: " \
                      f"{str(e)[:200]}"
            if exc is not None:
                n_exc += 1
                two_by_two["exception_sites"] += 1
                site_records.append({
                    "cells": [i, j], "seg": [str(lo), str(hi)],
                    "term_eq": term_eq, "exception": exc})
                continue
            n_sw = att["n_switch"]
            if n_sw > 0:
                n_kink += 1
            layers = {"l1": 0, "l2": 0}
            for sw in att["switchers"]:
                layers[sw[0].split(":")[0]] += 1
            key = f"l1={layers['l1']},l2={layers['l2']}"
            switch_layer_hist[key] = switch_layer_hist.get(key, 0) + 1
            if term_eq:
                tk = ("eq_term_delta_nonempty" if n_sw > 0
                      else "eq_term_delta_empty")
            else:
                tk = ("uneq_term_delta_nonempty" if n_sw > 0
                      else "uneq_term_delta_empty")
            two_by_two[tk] += 1
            site_records.append({
                "cells": [i, j], "seg": [str(lo), str(hi)],
                "term_eq": term_eq, "n_switch": n_sw,
                "switchers": att["switchers"],
                "n_dmap": len(att["dmap_units"]),
                "dmap_units": att["dmap_units"],
                "parent_A": att["parent_A"], "parent_B": att["parent_B"],
                "exception": None})
        if n_eq != st["equalterm_pairs"] or \
                n_uneq != st["kink_live_pairs"]:
            raise F1Divergence(
                tag, "line_stats_term_split",
                f"wall {w}: derived eq/uneq {n_eq}/{n_uneq} != census "
                f"{st['equalterm_pairs']}/{st['kink_live_pairs']}")
        lines_out.append({
            "wall": w, "key": [str(v) for v in ka],
            "n_sites": len(sites), "n_kink_sites": n_kink,
            "n_eqterm_sites": n_eq, "n_uneqterm_sites": n_uneq,
            "n_exception_sites": n_exc,
            "globally_inert": (n_kink == 0 and n_exc == 0),
            "sites": site_records})
    inert_walls = {L["wall"] for L in lines_out
                   if L["globally_inert"]}
    cov = {
        "n_lines": len(lines_out),
        "n_globally_inert": len(inert_walls),
        "n_exception_lines": sum(1 for L in lines_out
                                 if L["n_exception_sites"] > 0),
        "n_kink_lines": sum(1 for L in lines_out
                            if L["n_kink_sites"] > 0
                            and L["n_exception_sites"] == 0),
        "n_sites_total": sum(L["n_sites"] for L in lines_out),
        "n_kink_sites_total": sum(L["n_kink_sites"]
                                  for L in lines_out),
        "n_exception_sites_total": sum(L["n_exception_sites"]
                                      for L in lines_out),
        "two_by_two": two_by_two,
        "switch_layer_hist": switch_layer_hist,
        "kink_sites_per_line_hist": {
            str(k): sum(1 for L in lines_out
                        if L["n_kink_sites"] == k)
            for k in sorted({L["n_kink_sites"] for L in lines_out})},
        "lines": lines_out,
    }
    cov["site_stage_sec"] = round(time.perf_counter() - t0, 4)
    return cov


# =====================================================================
# THE PER-NET FRAME (skeleton §3.1 + §3.5–§3.6)
# =====================================================================
def frame(tag, frozen_rec, l173_rec):
    """Rebuild + census re-derivation + F1 (both legs) + the
    attribution census.  Raises F1Divergence on the KILL; other
    AssertionErrors/WitnessAmbiguous propagate per the §3.7 policy
    (per-pair exceptions recorded; per-net structural defects are
    named per-net exceptions)."""
    task, ai, si = parse_tag(tag)
    ti = L173.TASKS.index(task)
    sizes = L173.ARCHS[ai]
    seed = 1000 + 100 * ti + 10 * ai + si
    rec = {"tag": tag, "sizes": sizes, "seed": seed}
    times = {}

    # ---- 3.1 rebuild (FLOAT QUARANTINE: train_mlp + the drift gate)
    t0 = time.perf_counter()
    X, y = census.make_task(task, 300, census.TASK_SEED[task])
    Ws, bs = census.train_mlp(sizes, X, y, seed)
    net = census.rationalized_net(sizes, Ws, bs)
    drift = census.max_drift(net, Ws, bs)
    times["train_drift"] = time.perf_counter() - t0
    rec["drift_f"] = drift
    rec["drift_frozen"] = frozen_rec["drift_f"]
    if not drift <= 1.0 / 16.0:
        raise F1Divergence(
            tag, "drift_gate",
            f"rebuilt drift {drift} > 1/16 (the frozen record passed)")
    b3 = net.layers[2][1][0]
    rec["b3"] = str(b3)

    # ---- conversion + F1 leg 1 (the nets; the λ173 control verbatim)
    t0 = time.perf_counter()
    rep = R.build(net)
    census.fix_output_bias(net, rep)
    times["convert"] = time.perf_counter() - t0
    walls = [tuple(F(v) for v in w) for w in rep["region"]["walls"]]
    W = len(walls)
    n_cells = rep["n_cells"]
    if W != frozen_rec["W"]:
        raise F1Divergence(tag, "W",
                           f"rebuilt {W} != frozen {frozen_rec['W']}")
    if n_cells != frozen_rec["n_cells"]:
        raise F1Divergence(tag, "n_cells",
                           f"rebuilt {n_cells} != frozen "
                           f"{frozen_rec['n_cells']}")
    if rep["ops_net"] != frozen_rec["ops_net"]:
        raise F1Divergence(tag, "ops_net",
                           f"rebuilt {rep['ops_net']} != frozen "
                           f"{frozen_rec['ops_net']}")
    assert rep["ops_net"] == census.my_ops_net(sizes), \
        "ops_net vs census.my_ops_net cross-check"
    t0 = time.perf_counter()
    du = census.dead_units(net)
    times["dead_units"] = time.perf_counter() - t0
    du_frozen = [tuple(x) for x in frozen_rec["dead_units"]]
    du_built = [tuple(x) for x in du]
    if du_built != du_frozen:
        raise F1Divergence(tag, "dead_units",
                           f"rebuilt {du_built} != frozen {du_frozen}")
    rec["f1_control"] = {
        "W": W, "n_cells": n_cells, "ops_net": rep["ops_net"],
        "dead_units": [list(x) for x in du], "P": rep["region"]["pieces"],
        "M_box": str(rep["M"]), "clean": True,
    }
    # wall-inventory invariants (the λ173 asserts, carried)
    seen_keys = set()
    for (a, b, c) in walls:
        assert (a, b) != (0, 0), "degenerate (a,b)=(0,0) wall tuple"
        assert a > 0 or (a == 0 and b > 0), "wall not sign-canonical"
        key = R.line_norm(a, b, c)
        assert key not in seen_keys, "wall line_norm dedup violated"
        seen_keys.add(key)

    # ---- the compiled cells + pieces (the λ173 conventions verbatim)
    t0 = time.perf_counter()
    cells_c, Mc = rederive_cells(net)
    assert str(Mc) == str(rep["M"]), "certified box mismatch"
    for c in cells_c:
        c["term"] = (c["term"][0], c["term"][1] + b3)
    assert len(cells_c) == n_cells, "rederived cell count != rep n_cells"
    M = rep["M"]
    piece_ids, piece_terms, n_pieces = pieces_of_cells(cells_c)
    assert n_pieces == rep["region"]["pieces"], \
        "piece recomputation != rep P column"
    rec["n_pieces"] = n_pieces
    times["pieces"] = time.perf_counter() - t0

    # ---- the derive route + the D5 fit + the GA census (verbatim)
    t0 = time.perf_counter()
    st173 = {"walls": walls, "M": M}
    box = box_cons(M)
    L173.site_reset()
    walked, wmeta = walk_cells_173(st173, box)
    rec["walk_meta"] = wmeta
    fnet = lambda x, y: R.net_eval(net, (x, y))      # noqa: E731
    fitted = fit_terms(st173, fnet, [c["combo"] for c in walked])
    assert len(fitted) == len(walked), "fit_terms dropped/added cells"
    for wcell, fcell in zip(walked, fitted):
        assert wcell["combo"] == fcell["combo"], "combo drift walk/fit"
        assert wcell["cons"] == fcell["cons"], "cons drift walk/fit"
    rec["n_derived_cells"] = len(fitted)
    ctx = make_ctx_173(st173)
    glued, cens, gl_site = glue_cells_173(
        [{"cons": c["cons"], "combo": c["combo"], "term": c["term"]}
         for c in fitted], ctx)
    rec["census"] = {
        "n_adj_pairs": cens["n_adj_pairs"],
        "n_equalterm_pairs": cens["n_equalterm_pairs"],
        "n_merge_attempts": cens["n_merge_attempts"],
        "n_merges_done": cens["n_merges_done"],
        "n_merges_blocked_nonconvex":
            cens["n_merges_blocked_nonconvex"],
        "n_glued_cells": cens["n_glued_cells"],
    }
    # the census columns byte-check against the λ173 record (an
    # early, per-net divergence catch ahead of the pair-level F1)
    for kcol, vcol in rec["census"].items():
        assert vcol == l173_rec["census"][kcol], \
            f"census column {kcol} diverged from the λ173 record"
    times["derive_fit_glue"] = time.perf_counter() - t0

    # ---- F1 leg 2: the re-derived pair census byte-matches the
    # λ173 370 records (cells/wall/piece/term + same_piece)
    t0 = time.perf_counter()
    pids_cache = {}

    def pid_of(i):
        if i not in pids_cache:
            pids_cache[i] = piece_of_derived(
                {"cons": fitted[i]["cons"]}, cells_c, piece_ids)
        return pids_cache[i]

    eq_recs = []
    for pr in cens["equalterm_pairs"]:
        i, j = pr["cells"]
        assert len(pr["walls"]) == 1
        wall_idx = pr["walls"][0]
        pi_, pj_ = pid_of(i), pid_of(j)
        same = (pi_ == pj_)
        term_i = fitted[i]["term"]
        assert piece_terms[pi_] == term_i, \
            "SAME-PIECE: piece term != derived term (side i)"
        assert piece_terms[pj_] == term_i, \
            "SAME-PIECE: piece term != derived term (side j)"
        if not same:
            raise AssertionError(
                f"SAME-PIECE violated: equal-term adjacent derived pair "
                f"({i},{j}) spans pieces {pi_}/{pj_}")
        eq_recs.append({
            "cells": [i, j], "wall": wall_idx, "same_piece": True,
            "piece": pi_,
            "term": [str(term_i[0][0]), str(term_i[0][1]),
                     str(term_i[1])],
        })
    f1_pair_ok = json.dumps(eq_recs, sort_keys=True) == \
        json.dumps(l173_rec["equalterm_pairs"], sort_keys=True)
    if not f1_pair_ok:
        # identify the first diverging record for the KILL report
        detail = "record list length " \
            f"{len(eq_recs)} vs {len(l173_rec['equalterm_pairs'])}"
        for a, b in zip(eq_recs, l173_rec["equalterm_pairs"]):
            if json.dumps(a, sort_keys=True) != \
                    json.dumps(b, sort_keys=True):
                detail = f"first diverging record: rebuilt {a} vs " \
                         f"frozen {b}"
                break
        raise F1Divergence(tag, "equalterm_pairs", detail)
    rec["equalterm_pairs"] = eq_recs
    times["f1_pairs"] = time.perf_counter() - t0

    # ---- wall provenance (skeleton §3.6): is the wall line an l1
    # unit's activation line?
    W1, b1 = net.layers[0]
    l1_lines = {}
    for u in range(net.sizes[1]):
        key = R.canonical_line(F(W1[u][0]), F(W1[u][1]), F(b1[u]))
        l1_lines[key] = u
    wall_kinds = {}
    for widx, (a, b, c) in enumerate(walls):
        wall_kinds[str(widx)] = \
            ("l1" if (a, b, c) in l1_lines else "form")
    rec["wall_kinds"] = wall_kinds
    rec["n_walls"] = W

    # ---- the per-net map-level duplicate anatomy (skeleton §3.6)
    t0 = time.perf_counter()
    forms_all = tropics.masked_forms_direct(net)
    anatomy = {}
    # (a) duplicate layer-1 units (identical (W1 row, b1), exact)
    dup_l1 = []
    for u in range(net.sizes[1]):
        for v in range(u + 1, net.sizes[1]):
            if [F(x) for x in W1[u]] == [F(x) for x in W1[v]] \
                    and F(b1[u]) == F(b1[v]):
                dup_l1.append([u, v])
    anatomy["dup_l1_units"] = dup_l1
    # (b) within-state duplicate masked forms (the λ173 anatomy's
    # n_dup_form_pairs recomputed identically + cross-checked)
    n_states_dup = 0
    n_dup_pairs = 0
    for s in sorted(forms_all.keys()):
        cnts = {}
        for (r, bb) in forms_all[s]:
            key = (tuple(r), bb)
            cnts[key] = cnts.get(key, 0) + 1
        dups = [c for c in cnts.values() if c > 1]
        if dups:
            n_states_dup += 1
            n_dup_pairs += sum(c * (c - 1) // 2 for c in dups)
    anatomy["n_states_with_dup_rows"] = n_states_dup
    anatomy["n_dup_form_pairs"] = n_dup_pairs
    assert n_dup_pairs == l173_rec["anatomy"]["n_dup_form_pairs"] and \
        n_states_dup == l173_rec["anatomy"]["n_states_with_dup_rows"], \
        "within-state dup-form cross-check diverged from λ173"
    # (c) CROSS-STATE (state,unit) form coincidences — the map-level
    # census beyond every frozen λ173 column
    seen = {}
    n_cross_state = 0
    cross_examples = []
    for s in sorted(forms_all.keys()):
        for k in range(net.sizes[2]):
            (r, bb) = forms_all[s][k]
            key = (tuple(r), bb)
            if key in seen and seen[key][1] != (s, k):
                n_cross_state += 1
                if len(cross_examples) < 8:
                    cross_examples.append(
                        [seen[key][1], [s, k], _map_str(((r[0], r[1]),
                                                          bb))])
            seen.setdefault(key, [0, (s, k)])
            seen[key][0] += 1
    anatomy["n_cross_state_form_coincidences"] = n_cross_state
    anatomy["cross_state_examples"] = cross_examples
    # (d) l1-vs-l2 map coincidences per state
    n_l1l2 = 0
    l1l2_examples = []
    for s in sorted(forms_all.keys()):
        for u in range(net.sizes[1]):
            gm = ((F(W1[u][0]), F(W1[u][1])), F(b1[u]))
            for k in range(net.sizes[2]):
                (r, bb) = forms_all[s][k]
                if ((r[0], r[1]), bb) == gm:
                    n_l1l2 += 1
                    if len(l1l2_examples) < 8:
                        l1l2_examples.append([s, u, k])
    anatomy["n_l1_l2_map_coincidences"] = n_l1l2
    anatomy["l1_l2_examples"] = l1l2_examples
    rec["map_anatomy"] = anatomy

    # ---- THE ATTRIBUTION CENSUS over the pair records
    t0 = time.perf_counter()
    pair_records = []
    n_exc = 0
    for pr in eq_recs:
        i, j = pr["cells"]
        wall_idx = pr["wall"]
        dA = {"cons": fitted[i]["cons"], "combo": fitted[i]["combo"],
              "poly": cell_vertices({"cons": fitted[i]["cons"]})}
        dB = {"cons": fitted[j]["cons"], "combo": fitted[j]["combo"],
              "poly": cell_vertices({"cons": fitted[j]["cons"]})}
        try:
            att = attribute_pair(net, forms_all, walls, wall_idx, dA, dB)
        except WitnessAmbiguous as e:
            n_exc += 1
            pair_records.append({
                "cells": pr["cells"], "wall": wall_idx,
                "wall_kind": wall_kinds[str(wall_idx)],
                "piece": pr["piece"], "term": pr["term"],
                "class": "WITNESS-AMBIGUOUS",
                "witness": str(e)[:300],
            })
            continue
        att.update({"cells": pr["cells"], "wall": wall_idx,
                    "wall_kind": wall_kinds[str(wall_idx)],
                    "piece": pr["piece"], "term": pr["term"]})
        pair_records.append(att)
    rec["attribution"] = {
        "pairs": pair_records,
        "n_dup": sum(1 for p in pair_records
                     if p["class"] == "duplicate_unit"),
        "n_combo": sum(1 for p in pair_records
                        if p["class"] == "combo"),
        "n_residual": sum(1 for p in pair_records
                           if p["class"] == "residual"),
        "n_exceptions": n_exc,
        "n_dual": sum(1 for p in pair_records if p.get("dual")),
        "n_dmap_only": sum(
            1 for p in pair_records
            if p["class"] == "residual" and p.get("dmap_units")),
    }
    times["attribution"] = time.perf_counter() - t0
    rec["times"] = {k: round(v, 4) for k, v in times.items()}
    rec["times"]["total"] = round(sum(times.values()), 4)
    rec["status"] = "OK"
    # ---- λ182 MARKED ADDITION: the substrate handles for the site
    # stage (skeleton §3.6 item (i)).  NOT serialized into the record
    # (plain in-memory handles; results-l182.json carries only the
    # rec + the ghost_coverage table).
    substrate = {"net": net, "walls": walls, "fitted": fitted,
                 "forms_all": forms_all, "line_stats": cens["line_stats"]}
    return rec, substrate


# =====================================================================
# COHORT AGGREGATION + THE BARS (skeleton §2, exact integer reads)
# =====================================================================
def aggregate(nets, cohort):
    ok = {t: r for t, r in nets.items() if r.get("status") == "OK"}
    exc = {t: r for t, r in nets.items()
           if r.get("status") in ("EXCEPTION",)}
    n_dup = sum(r["attribution"]["n_dup"] for r in ok.values())
    n_combo = sum(r["attribution"]["n_combo"] for r in ok.values())
    n_res = sum(r["attribution"]["n_residual"] for r in ok.values())
    n_exc = sum(r["attribution"]["n_exceptions"] for r in ok.values())
    n_dual = sum(r["attribution"]["n_dual"] for r in ok.values())
    n_dmap = sum(r["attribution"]["n_dmap_only"] for r in ok.values())
    n_pairs = sum(len(r["equalterm_pairs"]) for r in ok.values())
    # cross-tabs
    xt_wallkind = {}
    xt_task = {}
    xt_arch = {}
    hist_switch = {}
    for r in ok.values():
        task = r["tag"].split("-")[0]
        arch = r["tag"].split("-")[1]
        for p in r["attribution"]["pairs"]:
            cls = p["class"]
            if cls == "WITNESS-AMBIGUOUS":
                continue
            xt_wallkind.setdefault(cls, {})
            wk = p["wall_kind"]
            xt_wallkind[cls][wk] = xt_wallkind[cls].get(wk, 0) + 1
            xt_task.setdefault(cls, {})
            xt_task[cls][task] = xt_task[cls].get(task, 0) + 1
            xt_arch.setdefault(cls, {})
            xt_arch[cls][arch] = xt_arch[cls].get(arch, 0) + 1
            ns = p["n_switch"]
            hist_switch[cls + ":" + str(ns)] = \
                hist_switch.get(cls + ":" + str(ns), 0) + 1
    # the bars, VERBATIM both ways (exact integer cross-multiplication
    # over the 370 denominator; exceptions attribute to NO class)
    bar_dup = 3 * n_dup >= 2 * 370
    bar_combo = (3 * n_dup < 370) and (3 * n_combo >= 2 * 370)
    agg = {
        "cohort": cohort, "n_processed": len(nets),
        "n_ok": len(ok), "n_exceptions_nets": len(exc),
        "exception_nets": sorted(exc.keys()),
        "n_pairs_measured": n_pairs,
        "n_dup": n_dup, "n_combo": n_combo, "n_residual": n_res,
        "n_witness_ambiguous": n_exc, "n_dual": n_dual,
        "n_dmap_only_residual": n_dmap,
        "bars": {
            "BAR-DUPLICATE-UNIT": {
                "fires": bar_dup,
                "n_dup": n_dup, "denominator": 370,
                "comparison": f"3*{n_dup} >= 2*370 = 740",
                "holds": 3 * n_dup >= 740},
            "BAR-COMBO-REDUNDANCY": {
                "fires": bar_combo,
                "n_dup": n_dup, "n_combo": n_combo,
                "denominator": 370,
                "comparison": f"3*{n_dup} < 370 AND "
                              f"3*{n_combo} >= 740",
                "holds_dup_lt_third": 3 * n_dup < 370,
                "holds_combo_ge_two_thirds": 3 * n_combo >= 740},
            "graded_middle": (not bar_dup and not bar_combo),
        },
        "cross_tabs": {"class_by_wallkind": xt_wallkind,
                       "class_by_task": xt_task,
                       "class_by_arch": xt_arch,
                       "switch_count_hist": hist_switch},
    }
    # ---- λ182 MARKED ADDITION: the ghost-coverage rollup + the
    # bars (skeleton §2.1 exact integer reads over the DECLARED
    # 79-line denominator; the bars are read ONLY on the full
    # 24-net cohort — a descoped cohort records, never reads).
    cov_nets = {t: r for t, r in ok.items()
                if "ghost_coverage" in r}
    full_cohort = (len(ok) == 24 and len(cov_nets) == 24)
    n_lines = sum(r["ghost_coverage"]["n_lines"]
                  for r in cov_nets.values())
    n_inert = sum(r["ghost_coverage"]["n_globally_inert"]
                  for r in cov_nets.values())
    n_exc_lines = sum(r["ghost_coverage"]["n_exception_lines"]
                      for r in cov_nets.values())
    n_kink_lines = sum(r["ghost_coverage"]["n_kink_lines"]
                       for r in cov_nets.values())
    n_sites = sum(r["ghost_coverage"]["n_sites_total"]
                  for r in cov_nets.values())
    n_kink_sites = sum(r["ghost_coverage"]["n_kink_sites_total"]
                       for r in cov_nets.values())
    n_exc_sites = sum(r["ghost_coverage"]["n_exception_sites_total"]
                      for r in cov_nets.values())
    n_pairs_on_inert = 0
    for r in cov_nets.values():
        inert_walls = {L["wall"] for L in
                       r["ghost_coverage"]["lines"]
                       if L["globally_inert"]}
        n_pairs_on_inert += sum(
            1 for p in r["attribution"]["pairs"]
            if p["class"] == "residual" and p["wall"] in inert_walls)
    two_by_two = {}
    switch_hist = {}
    kink_hist = {}
    xt_task_g = {}
    xt_arch_g = {}
    for t, r in sorted(cov_nets.items()):
        for k, v in r["ghost_coverage"]["two_by_two"].items():
            two_by_two[k] = two_by_two.get(k, 0) + v
        for k, v in r["ghost_coverage"]["switch_layer_hist"].items():
            switch_hist[k] = switch_hist.get(k, 0) + v
        for k, v in r["ghost_coverage"][
                "kink_sites_per_line_hist"].items():
            kink_hist[k] = kink_hist.get(k, 0) + v
        task = t.split("-")[0]
        arch = t.split("-")[1]
        for L in r["ghost_coverage"]["lines"]:
            cls = ("inert" if L["globally_inert"]
                   else ("exception" if L["n_exception_sites"] > 0
                         else "kink"))
            xt_task_g.setdefault(cls, {})
            xt_task_g[cls][task] = xt_task_g[cls].get(task, 0) + 1
            xt_arch_g.setdefault(cls, {})
            xt_arch_g[cls][arch] = xt_arch_g[cls].get(arch, 0) + 1
    if full_cohort:
        # the cohort-level union == the frozen 79-line enumeration
        union_lines = sorted(
            (t, L["wall"])
            for t, r in cov_nets.items()
            for L in r["ghost_coverage"]["lines"])
        if union_lines != sorted(FROZEN_LINES):
            raise AssertionError(
                "the cohort-level residual line union != the "
                "frozen 79-line enumeration")
        ghost_bars = {
            "denominator_declared": 79,
            "n_lines": n_lines,
            "n_globally_inert": n_inert,
            "n_exception_lines": n_exc_lines,
            "n_kink_lines": n_kink_lines,
            "n_sites_total": n_sites,
            "n_kink_sites_total": n_kink_sites,
            "n_exception_sites_total": n_exc_sites,
            "n_residual_pairs_on_inert_lines": n_pairs_on_inert,
            "pairs_denominator": 312,
            "two_by_two": two_by_two,
            "switch_layer_hist": switch_hist,
            "kink_sites_per_line_hist": kink_hist,
            "cross_tabs": {"line_class_by_task": xt_task_g,
                           "line_class_by_arch": xt_arch_g},
            "bars": {
                "BAR-GHOSTS-GLOBAL": {
                    "fires": 2 * n_inert >= n_lines,
                    "comparison": f"2*{n_inert} >= {n_lines} "
                                  f"(= 79 declared)",
                    "holds": 2 * n_inert >= n_lines},
                "BAR-GHOSTS-LOCAL-ONLY": {
                    "fires": 2 * n_inert < n_lines,
                    "comparison": f"2*{n_inert} < {n_lines} "
                                  f"(= 79 declared)",
                    "holds": 2 * n_inert < n_lines},
                "pairs_co_reading": {
                    "share_of_312_pairs_on_inert_lines":
                        f"2*{n_pairs_on_inert} >= 312 ?",
                    "holds_pairs_global":
                        2 * n_pairs_on_inert >= 312},
            },
            "per_line_table_delivered": True,
        }
        assert n_lines == 79, "the declared denominator not reproduced"
    else:
        ghost_bars = {
            "read": False,
            "reason": ("cohort descoped — the bars await the full "
                       "24-net cohort (the λ176 convention)"),
            "n_ok": len(ok), "n_cov_nets": len(cov_nets),
            "n_lines_partial": n_lines,
        }
    agg["ghost"] = ghost_bars
    return agg


# =====================================================================
# RUN CONTROL
# =====================================================================
def run_nets(tags, frozen, l173_nets, out_path, mode, cohort_label):
    nets = {}
    kill = None
    # λ182 MARKED ADDITION: the F1 leg-3 target (the frozen λ176
    # record) + the cost events (l182-cost.json, written only by the
    # REGISTERED run — the wrapper re-run never touches it).
    frozen176 = json.load(open(L176RESULTS))["nets"]
    cost_events = []
    run_t0 = time.perf_counter()
    for tag in tags:
        t0 = time.perf_counter()
        try:
            rec, substrate = frame(tag, frozen[tag], l173_nets[tag])
            # ---- λ182 MARKED ADDITION — F1 LEG-3 (skeleton §3.6
            # item (ii)): the fresh attribution byte-matches the
            # frozen λ176 record on EVERY field BEFORE any site
            # enumeration; ANY divergence = KILL.
            a_fresh = rec["attribution"]
            a_froz = frozen176[tag]["attribution"]
            if json.dumps(a_fresh, sort_keys=True) != \
                    json.dumps(a_froz, sort_keys=True):
                detail = "attribution record diverged"
                if len(a_fresh["pairs"]) != len(a_froz["pairs"]):
                    detail = (f"pair count {len(a_fresh['pairs'])} "
                              f"!= {len(a_froz['pairs'])}")
                else:
                    for k_, (pa, pb) in enumerate(
                            zip(a_fresh["pairs"], a_froz["pairs"])):
                        if json.dumps(pa, sort_keys=True) != \
                                json.dumps(pb, sort_keys=True):
                            detail = (f"first diverging pair #{k_}: "
                                      f"fresh {pa} vs frozen {pb}")
                            break
                raise F1Divergence(
                    tag, "attribution_vs_results-l176", detail)
            # ---- λ182 MARKED ADDITION — THE SITE STAGE (skeleton
            # §3.2–§3.5): the residual lines asserted == the frozen
            # 79-line enumeration, then the per-line site census.
            residual_walls = sorted(
                set(p["wall"] for p in a_fresh["pairs"]
                    if p["class"] == "residual"))
            # BRING-UP FIX 1 (recorded, never silent): the frozen
            # enumeration is COHORT-level (79 lines over 24 nets) —
            # a single net's fresh set is checked for MEMBERSHIP;
            # the cohort-level union is asserted == 79 in aggregate()
            # (the full-cohort read).
            bad_lines = [(tag, w) for w in residual_walls
                         if (tag, w) not in set(FROZEN_LINES)]
            if bad_lines:
                raise F1Divergence(
                    tag, "residual_line_set",
                    f"fresh residual lines outside the frozen "
                    f"79-line enumeration: {bad_lines}")
            cov = ghost_line_coverage(
                substrate["net"], substrate["walls"],
                substrate["fitted"], substrate["forms_all"],
                substrate["line_stats"], residual_walls, tag)
            rec["ghost_coverage"] = cov
            nets[tag] = rec
            a = nets[tag]["attribution"]
            npairs = a["n_dup"] + a["n_combo"] + a["n_residual"] \
                + a["n_exceptions"]
            print(f"  ok  {tag}  pairs={npairs}  dup={a['n_dup']} "
                  f"combo={a['n_combo']} res={a['n_residual']} "
                  f"exc={a['n_exceptions']}  "
                  f"lines={cov['n_lines']} "
                  f"inert={cov['n_globally_inert']} "
                  f"kinksites={cov['n_kink_sites_total']}  "
                  f"{time.perf_counter() - t0:.1f}s", flush=True)
            cost_events.append({
                "tag": tag, "frame_sec": round(
                    rec["times"]["total"], 3),
                "site_stage_sec": cov["site_stage_sec"]})
        except F1Divergence as e:
            kill = {"tag": e.tag, "column": e.column, "detail": str(e)}
            print(f"  F1 KILL  {tag}: {e}", flush=True)
            break
        except Exception as e:                       # noqa: BLE001
            nets[tag] = {
                "tag": tag, "status": "EXCEPTION",
                "gate": type(e).__name__,
                "witness": str(e)[:400],
                "times": {"total": round(time.perf_counter() - t0, 4)},
            }
            print(f"  EXC  {tag}: {type(e).__name__}: {str(e)[:120]}",
                  flush=True)
    out = {"mode": mode, "cohort": cohort_label,
           "sha_pins": {"census.py": L173.SHA_CENSUS,
                         "l173_module": SHA_L173,
                         "l157_via_l173": L173.SHA_L157,
                         "l158_recorded": L173.SHA_L158,
                         # λ182 MARKED ADDITION: the byte-copy source
                         "l176_module_source": SHA_L176_ORIG},
           "nets": nets, "kill": kill}
    if kill is None:
        out["aggregates"] = aggregate(nets, cohort_label)
        if mode == "pilot":
            ok = {t: r for t, r in nets.items()
                  if r.get("status") == "OK"}
            conv = frozen_conv_sum()
            overheads = [r["times"]["total"] - r["times"]["convert"]
                         - r["times"]["train_drift"]
                         for r in ok.values()]
            mean_overhead = (sum(overheads) / len(overheads)
                             if overheads else None)
            projected = (conv + 24 * mean_overhead
                         if mean_overhead is not None else None)
            out["f2"] = {
                "frozen_conversion_precedent_sec": conv,
                "cohort_size": 24,
                "pilot_overheads_sec": overheads,
                "mean_overhead_sec": mean_overhead,
                "projected_total_sec": projected,
                "threshold_sec": 540.0,
                "f2_fires": (projected is not None
                             and projected > 540.0),
                "fallback": ("the a0 12-net class (bars NOT read on a "
                             "descoped cohort)" if (
                                 projected is not None
                                 and projected > 540.0) else None),
            }
    # run-end hygiene asserts (the never-import list)
    for bad in NEVER_IMPORT:
        assert not any(bad in k for k in sys.modules), \
            f"HYGIENE KILL: {bad} was imported"
    out["enum_guard_total"] = L173.ENUM_GUARD["cells_of_calls"]
    tmp = out_path + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(out, fh, indent=1, default=str)
    os.replace(tmp, out_path)
    # λ182 MARKED ADDITION: the cost record (registered runs only —
    # the wrapper re-run writes to its own path and never here).
    if os.path.basename(out_path) == "results-l182.json":
        with open(os.path.join(HERE, "l182-cost.json"), "w") as fh:
            json.dump({
                "events": cost_events,
                "n_nets_processed": len(nets),
                "wall_sec_total": round(
                    time.perf_counter() - run_t0, 3),
                "frame_sec_total": round(
                    sum(e["frame_sec"] for e in cost_events), 3),
                "site_stage_sec_total": round(
                    sum(e["site_stage_sec"] for e in cost_events), 3),
                "note": ("single process per stage, nice 19; wall "
                         "clocks; the quarantined conversion is "
                         "inside frame_sec; NO persistent cost "
                         "ledger exists in this pipeline "
                         "(structural isolation, skeleton §2.2)"),
            }, fh, indent=1)
    return out


def frozen_conv_sum():
    frozen = json.load(open(FROZEN))["trained"]
    tags = [t for t, _, _, _ in cohort_tags("a0a1")]
    return sum(frozen[t]["sec_convert"] for t in tags)


PILOT_TAGS = [t for t, _, _, _ in cohort_tags("a0a1")][:2]
DET_TAGS = ["pwl3-a0-s1", "bump-a1-s2"]
SMOKE_DEFAULT = "pwl3-a0-s0"


def strip_timing(rec):
    r = json.loads(json.dumps(rec, default=str))
    r.pop("times", None)
    r.pop("drift_f", None)
    r.pop("drift_frozen", None)
    return r


def main(argv):
    mode = argv[1] if len(argv) > 1 else "run"
    frozen = json.load(open(FROZEN))["trained"]
    l173_nets = json.load(open(L173RESULTS))["nets"]
    if mode == "smoke":
        # λ182 MARKED ADDITION: the smoke carries the F2 projection
        # (skeleton §4 L1): frozen conversion precedent + 24 x the
        # measured non-conversion overhead, gate 540 CPU-s.
        tag = argv[2] if len(argv) > 2 else SMOKE_DEFAULT
        out = run_nets([tag], frozen, l173_nets,
                       os.path.join(os.environ.get("TMPDIR", "/tmp"),
                                    f"l182-smoke-{tag}.json"),
                       "smoke", "smoke")
        if out["kill"] is not None:
            print("SMOKE FAILED (KILL)")
            sys.exit(2)
        r = out["nets"][tag]
        if r.get("status") == "OK":
            a = r["attribution"]
            cov = r["ghost_coverage"]
            conv = frozen_conv_sum()
            overhead = (r["times"]["total"] - r["times"]["convert"]
                        - r["times"]["train_drift"])
            projected = conv + 24 * overhead
            print(f"SMOKE OK: dup={a['n_dup']} "
                  f"combo={a['n_combo']} res={a['n_residual']} "
                  f"exc={a['n_exceptions']} F1=clean | lines="
                  f"{cov['n_lines']} "
                  f"inert={cov['n_globally_inert']} "
                  f"sites={cov['n_sites_total']} "
                  f"kinksites={cov['n_kink_sites_total']} "
                  f"exc_sites={cov['n_exception_sites_total']}")
            print(f"F2 projection: frozen conv {conv}s + 24 x "
                  f"{round(overhead, 2)}s overhead = "
                  f"{round(projected, 1)}s (gate 540 s)")
        else:
            print("SMOKE FAILED")
            sys.exit(1)
        return
    if mode == "run":
        # λ182 MARKED ADDITION: the optional OUT argument is the
        # wrapper re-run's separate path (the registered record is
        # never overwritten; the cost json writes only on the
        # registered path).
        tags = [t for t, _, _, _ in cohort_tags("a0a1")]
        out_path = (argv[2] if len(argv) > 2 else
                    os.path.join(HERE, "results-l182.json"))
        out = run_nets(tags, frozen, l173_nets, out_path, "run",
                       "a0a1")
        agg = out.get("aggregates", {})
        g = agg.get("ghost", {})
        bars = g.get("bars", {})
        print(f"RUN done: ok={agg.get('n_ok')} "
              f"exc={agg.get('n_exceptions_nets')} "
              f"pairs={agg.get('n_pairs_measured')} "
              f"dup={agg.get('n_dup')} combo={agg.get('n_combo')} "
              f"res={agg.get('n_residual')} "
              f"ambiguous={agg.get('n_witness_ambiguous')} | "
              f"lines={g.get('n_lines')} "
              f"inert={g.get('n_globally_inert')} "
              f"exc_lines={g.get('n_exception_lines')} "
              f"sites={g.get('n_sites_total')} "
              f"kink_sites={g.get('n_kink_sites_total')} | "
              f"GLOBAL="
              f"{bars.get('BAR-GHOSTS-GLOBAL', {}).get('fires')} "
              f"LOCAL-ONLY="
              f"{bars.get('BAR-GHOSTS-LOCAL-ONLY', {}).get('fires')}")
        if out["kill"] is not None:
            sys.exit(2)
        return
    if mode == "wrapper":
        # λ182 MARKED ADDITION (skeleton §4): the MACHINE wrapper
        # verdict — the registered record vs the separate-path
        # wrapper re-run, leaf-diffed, timing-class-only; the
        # registered file is never touched by the re-run, so the
        # sha equality IS the restore verification (the λ180 idiom).
        reg_path = os.path.join(HERE, "results-l182.json")
        rerun_path = os.path.join(HERE,
                                  "results-l182-wrapper-rerun.json")
        reg_sha_before = _sha256(reg_path)
        reg = json.load(open(reg_path))
        rer = json.load(open(rerun_path))
        diffs = []

        def walk(a, b, path):
            if isinstance(a, dict) and isinstance(b, dict):
                for k in sorted(set(a) | set(b)):
                    walk(a.get(k), b.get(k), path + [k])
            elif isinstance(a, list) and isinstance(b, list):
                if len(a) != len(b):
                    diffs.append((list(path), "list-length",
                                  len(a), len(b)))
                for idx, (x, y) in enumerate(zip(a, b)):
                    walk(x, y, path + [str(idx)])
            else:
                if a != b:
                    diffs.append((list(path), a, b))

        walk(reg, rer, [])
        timing_keys = {"times", "drift_f", "drift_frozen",
                       "site_stage_sec"}
        n_timing = sum(1 for d in diffs
                       if any(k in timing_keys for k in d[0]))
        n_other = len(diffs) - n_timing
        reg_sha_after = _sha256(reg_path)
        verdict = {
            "pattern": "the l178/l180 wrapper idiom (the λ176 "
                       "§12.4(a) prose-only gap never repeats)",
            "snapshot_registered_sha256": reg_sha_before,
            "rerun_path": rerun_path,
            "registered_sha256_after": reg_sha_after,
            "registered_record_untouched":
                reg_sha_before == reg_sha_after,
            "n_leaf_diffs": len(diffs),
            "n_timing_class_diffs": n_timing,
            "n_nontiming_diffs": n_other,
            "timing_class_keys": sorted(timing_keys),
            "cost_ledger_isolated": True,
            "cost_ledger_isolation_note": (
                "STRUCTURAL: no persistent cost ledger exists in "
                "this pipeline (the frozen conversion precedent + "
                "freshly measured overheads only) — the λ172 "
                "stale-cost-ledger artifact class cannot arise; "
                "the wrapper re-run wrote only its own "
                "separate-path record"),
            "diff_examples_nontiming": [
                {"path": d[0], "a": str(d[1]), "b": str(d[2])}
                for d in diffs
                if not any(k in timing_keys for k in d[0])][:8],
            "verdict": ("PASS" if (n_other == 0 and
                                   reg_sha_before == reg_sha_after)
                        else "FAIL"),
        }
        with open(os.path.join(HERE, "l182-wrapper.json"), "w") as fh:
            json.dump(verdict, fh, indent=1)
        print(f"WRAPPER: diffs={len(diffs)} timing={n_timing} "
              f"nontiming={n_other} registered_sha_unchanged="
              f"{reg_sha_before == reg_sha_after} "
              f"verdict={verdict['verdict']}")
        if verdict["verdict"] != "PASS":
            sys.exit(1)
        return
    raise SystemExit(f"unknown mode {mode}")


if __name__ == "__main__":
    main(sys.argv)
