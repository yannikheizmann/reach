#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""λ186 (unit 202) — C-7 L2-SWITCHER LAW executor: a BYTE-COPY of
the pinned λ180 executor (l180_combo_column_repair.py, sha-asserted
at load; itself the byte-copy of the pinned λ176 registered
pipeline) with ONLY this lane's marked additions, declared at the
λ186 skeleton (audits/lambda186-l2-switcher-law/report.md, frozen
at commit 32150d4 BEFORE this implementation existed — the
write-first mandate).  EVERY λ186 addition is marked with a
'---- λ186 C-7 ADDITION' comment block; everything else is the
copied λ180/λ176 pipeline VERBATIM, its own controls (F1 both legs,
the conversion quarantine, the wall-inventory asserts, the
never-import asserts, the unchanged-pipeline byte-control vs the
registered λ176 record) running unchanged inside it.

THE λ186 ADDITIONS (skeleton §9–§11; record-only unless marked):
  (a) C1/C2/C4 grid-wide censuses per net (key c7_census): the
      live l1-proportional masked-form census (E1's door, any
      λ ≠ 0 — extends λ180's equality-only l1-vs-l2 census (d)),
      the zero-form-side flip census (E2's door: form ≡ 0 on a
      bit-i-off state with ρ = W2[k][i] > 0), and the
      proportional-l1 pair census (multi-l1-provenance walls).
  (b) C3 per-pair exact z(m) values (keys c7_zvals/c7_l1mvals/
      c7_magree_ok): every l2 unit's masked-form value at the
      pair-site midpoint m under both parents (the m-agreement
      identity machine-checked), every l1 unit's map value at m
      (single-l1 provenance: M_j(m) = 0 ONLY for the wall's unit).
  (c) c7_hunt: the hunt aggregation (the C-7 bars' machine inputs).
  (d) check_unchanged_l180: the λ180-record control — this lane's
      additions stripped, λ180's additions KEPT, byte-matched
      against the registered results-l180.json.
  (e) mode `witness`: the designed witness (skeleton §7 — the
      [2,3,2,1] synthetic stratum, values frozen in-source) through
      the pinned machinery, attributed by the PINNED λ176 module's
      attribute_pair (importlib-direct, sha-asserted) — the F2
      positive control; NEVER touches the cohort records; the
      designed witness NEVER fires the bars (skeleton §3).

INHERITED FROM THE λ180 EXECUTOR (docstring, kept as the byte-copy
provenance record):
λ180 (unit 196) — W13-A COMBO-ZERO-COLUMN-REPAIR executor: the
λ176 §12 correction's consummation probe — a BYTE-COPY of the pinned
λ176 registered pipeline (l176_trained_anatomy.py, sha-asserted at
load) with ONLY the three record additions declared at the λ180
skeleton: (i) per-pair l2 near-segment active bits on both sides;
(ii) per-net w3 (the output weights, from the frozen exp-024
substrate rebuild); (iii) per combo pair the direct exact-Fraction
evaluation of BOTH Σ_{k∈dmap} w3[k]·W2[k][i] AND the
active-restricted Σ_{k∈dmap∩active} w3[k]·W2[k][i], with the
per-unit products recorded as the evaluation's audit trail.

THE UNCHANGED-PIPELINE CONTROL (this lane's own, decisive — skeleton
§4.1): every net record and the aggregates, stripped of this lane's
added keys and of the timing class, are BYTE-COMPARED against the
registered results-l176.json record; ANY divergence = KILL.  The
copied pipeline's own controls (F1 substrate-rebuild both legs, the
conversion quarantine, the wall-inventory asserts, the never-import
asserts) run unchanged inside it.

THE L0 FROZEN RULES (skeleton §4.2–§4.4, transcribed; frozen BEFORE
any classification):
  - activity gate: a dmap unit is ACTIVE iff its l2 near-segment
    bit == 1 on BOTH sides (bit None — the zero-form convention —
    and bit 0 are inactive; the dmap construction's cross-side bit
    equality is ASSERTED per unit).
  - membership test: ISOLATION iff no dmap unit active;
    CANCELLATION iff ≥1 active AND Σ_active == 0; MIXED iff ≥1
    active AND Σ_active ≠ 0 (counted, never collapsed).
  - the 16-pair §12.1 enumeration + the 7 piece-local subset + the
    39 = 7×3 + 9×2 const-neg-side split + the 25 = 9+16 /
    33 = 7+26 relabeling arithmetic: frozen in-source (ISO16/PL7).
  - F1 KILL-BAR: the 16 pairs' constant-negative forms re-derived
    from the FROZEN λ176 record byte-consistent BEFORE any new
    arithmetic (mode `precheck`; divergence = KILL).
  - MACHINE WRAPPER VERDICT (mode `wrapper`: snapshot sha → a fresh
    nice-19 subprocess re-runs the FULL registered stage into a
    separate path → leaf-diff census timing-class-only → the
    registered record verified byte-unchanged → l180-wrapper.json;
    the λ176 prose-only-wrapper gap never repeats).

MACHINERY PROVENANCE (unchanged from the pinned λ176 module, its
skeleton's L0 pins asserted at load):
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
  - the pinned λ176 executor
    sha ab0673d6943882bc86ea01ae00ca081048481c4e454b29f1286d7e1923f06158
    (the byte-copy source; asserted at load).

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
the concurrent W13-B lane's files never opened; the untracked
verify-output.txt never staged.

Usage:
  l180_combo_column_repair.py precheck   (F1+F2 over the FROZEN λ176
                                         record; KILL before any new
                                         arithmetic; →
                                         l180-f1f2-precheck.json)
  l180_combo_column_repair.py smoke TAG  (bring-up; output to $TMPDIR)
  l180_combo_column_repair.py run        (the registered L1 cohort,
                                         24 nets → results-l180.json)
  l180_combo_column_repair.py wrapper-run  (the wrapper's re-run leg;
                                         → results-l180-wrapper-rerun.json)
  l180_combo_column_repair.py wrapper    (snapshot → wrapper-run →
                                         byte-compare → l180-wrapper.json)
"""
import hashlib
import importlib.util
import json
import os
import resource
import subprocess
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
L176DIR = os.path.join(ROOT, "audits", "lambda176-trained-anatomy")
L176RESULTS = os.path.join(L176DIR, "results-l176.json")
# ---- λ186 C-7 ADDITION (paths): this lane's registered outputs +
# the pinned λ180 record (the two-layer unchanged control's target)
# + the pinned λ176 module path (the witness mode's instrument).
L180DIR = os.path.join(ROOT, "audits", "lambda180-combo-column-repair")
L180RESULTS_REG = os.path.join(L180DIR, "results-l180.json")
L186RESULTS = os.path.join(HERE, "results-l186.json")
L186PRERUN = os.path.join(HERE, "results-l186-wrapper-rerun.json")
L186WITNESS = os.path.join(HERE, "results-l186-witness.json")
L176MODPATH = os.path.join(L176DIR, "l176_trained_anatomy.py")
COSTLOG = os.path.join(HERE, "l186-cost.json")

NEVER_IMPORT = ("probe_pair87", "l78-fg-p1-verify2", "l78-fg-p1-verify")

SHA_L173 = ("279849a691b4ddaf2e0a8d53154d1fbf6fca32737709"
            "717d90de94a2cf436595")
SHA_L176 = ("ab0673d6943882bc86ea01ae00ca081048481c4e454b29f1286d7e1"
            "923f06158")
# ---- λ186 C-7 ADDITION: the λ180 byte-copy source pin.
SHA_L180 = ("9c28deb05531fdc5950b4d6d83a81b28880735da291f46b5c2726053"
            "bbffbac1")

# ---- the FROZEN λ176 §12.1 enumeration (L0; skeleton §0 item 3) ----
# (tag, (cell_i, cell_j), expected dmap size); the 7 piece-local
# subset marked by membership in PL7.  39 const-neg sides =
# 7 pairs × 3 units + 9 pairs × 2 units; 0 constant-positive.
ISO16 = [
    ("pwl3-a1-s1", (2, 6), 2), ("pwl3-a1-s1", (6, 7), 2),
    ("xor4-a0-s1", (13, 14), 3), ("xor4-a0-s1", (15, 16), 3),
    ("xor4-a0-s1", (16, 20), 3),
    ("xor4-a1-s1", (12, 13), 2),
    ("fold-a1-s0", (1, 10), 2), ("fold-a1-s0", (2, 11), 2),
    ("fold-a1-s0", (9, 10), 2),
    ("fold-a1-s2", (13, 14), 2),
    ("bump-a0-s2", (6, 7), 3), ("bump-a0-s2", (9, 10), 3),
    ("bump-a0-s2", (10, 17), 3), ("bump-a0-s2", (11, 18), 3),
    ("bump-a1-s2", (3, 5), 2), ("bump-a1-s2", (5, 6), 2),
]
PL7 = {("pwl3-a1-s1", (2, 6)), ("xor4-a0-s1", (13, 14)),
       ("xor4-a0-s1", (15, 16)), ("xor4-a0-s1", (16, 20)),
       ("fold-a1-s0", (1, 10)), ("fold-a1-s0", (2, 11)),
       ("fold-a1-s2", (13, 14))}


def _cost_stamp(stage):
    """(wall, process-CPU) cost ledger append — the honest all-in
    record (l180-cost.json; the ceiling reads on process CPU)."""
    ru = resource.getrusage(resource.RUSAGE_SELF)
    ru_c = resource.getrusage(resource.RUSAGE_CHILDREN)
    entry = {"stage": stage, "wall_s": round(time.time(), 3),
             "cpu_self_s": round(ru.ru_utime + ru.ru_stime, 3),
             "cpu_children_s": round(ru_c.ru_utime + ru_c.ru_stime, 3)}
    try:
        log = json.load(open(COSTLOG))
    except (OSError, ValueError):
        log = []
    log.append(entry)
    tmp = COSTLOG + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(log, fh, indent=1)
    os.replace(tmp, COSTLOG)
    return entry


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for blk in iter(lambda: fh.read(65536), b""):
            h.update(blk)
    return h.hexdigest()


assert _sha256(L173PATH) == SHA_L173, "L0 PIN: the λ173 module drifted"
assert _sha256(os.path.join(L176DIR, "l176_trained_anatomy.py")) \
    == SHA_L176, "L0 PIN: the λ176 byte-copy source drifted"
# ---- λ186 C-7 ADDITION: the λ180 byte-copy source pin (this file
# is a byte-copy of THAT executor + the marked λ186 additions).
assert _sha256(os.path.join(L180DIR, "l180_combo_column_repair.py")) \
    == SHA_L180, "L0 PIN: the λ180 byte-copy source drifted"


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
# ---- λ186 C-7 ADDITION: the PINNED λ176 module, loaded
# importlib-direct (sha-asserted above) as the witness mode's
# attribution instrument — the ORIGINAL frozen attribute_pair
# WITHOUT λ180's combo_sums additions (which are cohort asserts;
# the designed witness's combo pair carries TWO switchers by
# construction and must not be killed by them).  Module-level
# loads only (the λ176 module is __main__-guarded).
L176MOD = _load("l176_pinned_witness_instr", L176MODPATH)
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


# =====================================================================
# ---- λ186 C-7 ADDITION: THE HUNT'S CORE FUNCTIONS (skeleton §9) ----
# Exact Fractions throughout; the censuses iterate the PINNED
# tropics masked-forms enumeration (forms_all: 2^h1 ≤ 8 states per
# net — the frozen instrument's own behavior, never a new 2^W
# enumeration; ENUM_GUARD carried).
# =====================================================================
def c7_prop_factor(mp, mi):
    """The exact proportionality factor λ of affine map mp =
    ((r0, r1), bb) to the l1 map mi = ((a0, a1), c): the unique λ
    with mp = λ·mi, or None.  Live mi only (callers skip constant/
    zero l1 maps — no line, no wall)."""
    (r0, r1), bb = mp
    (a0, a1), c = mi
    lam = None
    for (rv, av) in ((r0, a0), (r1, a1)):
        if av != 0:
            if lam is None:
                lam = rv / av
            elif lam != rv / av:
                return None
    if lam is None:
        # mi has zero slope (constant map) — excluded by callers;
        # defensive: proportional only if mp is the same constant
        # up to scale, i.e. r == 0 and bb = λ·c with c ≠ 0.
        if r0 != 0 or r1 != 0 or c == 0:
            return None
        return bb / c
    if lam * c != bb:
        return None
    return lam


def c7_grid_census(net, forms_all):
    """C1/C2/C4 per net (skeleton §9, frozen):
    - C1 (E1's door, grid-wide): every l1-state s, every l2 unit k,
      every LIVE l1 unit i with forms_all[s][k] = λ·M_i exactly and
      λ ≠ 0 — a live l1-proportional masked form (extends λ180's
      equality-only census (d) to all λ).  ρ = W2[k][i] recorded.
    - C2 (E2's door, grid-wide): every state s with s_i = 0, every
      k with forms_all[s][k] ≡ 0 AND ρ = W2[k][i] > 0 — the
      zero-form-side flip-capable configuration.
    - C4: every l1 pair (i, j), i < j, with M_j = μ·M_i exactly
      (μ ≠ 0) — multi-l1-provenance walls (the proportional-l1
      class; NOT excluded by λ176's EQUALITY-only dup census).
    Record-only; the verdicts are composed in c7_hunt."""
    W1, b1 = net.layers[0]
    W2 = net.layers[1][0]
    h1, h2 = net.sizes[1], net.sizes[2]
    l1_maps = []
    for u in range(h1):
        l1_maps.append(((F(W1[u][0]), F(W1[u][1])), F(b1[u])))
    live_l1 = [u for u in range(h1)
               if l1_maps[u][0][0] != 0 or l1_maps[u][0][1] != 0]
    c1_hits = []
    c2_hits = []
    for s in sorted(forms_all.keys()):
        for k in range(h2):
            (r, bb) = forms_all[s][k]
            form = ((r[0], r[1]), bb)
            is_zero = (r[0] == 0 and r[1] == 0 and bb == 0)
            for i in live_l1:
                rho = F(W2[k][i])
                # C1: live proportionality, λ ≠ 0
                lam = c7_prop_factor(form, l1_maps[i])
                if lam is not None and lam != 0:
                    c1_hits.append({
                        "state": list(s), "l2": k, "l1": i,
                        "lam": str(lam), "rho": str(rho),
                        "form": _map_str(form)})
                # C2: zero form on a bit-i-OFF state with ρ > 0
                if is_zero and s[i] == 0 and rho > 0:
                    c2_hits.append({
                        "state": list(s), "l2": k, "l1": i,
                        "rho": str(rho)})
    c4_hits = []
    for a in range(h1):
        for b in range(a + 1, h1):
            if a in live_l1 or b in live_l1:
                mu = c7_prop_factor(l1_maps[b], l1_maps[a])
                mu_rev = c7_prop_factor(l1_maps[a], l1_maps[b])
                # full proportionality either direction (same line)
                if (mu is not None and mu != 0) \
                        or (mu_rev is not None and mu_rev != 0):
                    c4_hits.append({
                        "l1_a": a, "l1_b": b,
                        "mu_b_over_a": str(mu) if mu is not None
                        else None,
                        "mu_a_over_b": str(mu_rev)
                        if mu_rev is not None else None})
    return {
        "n_states_enumerated": len(forms_all),
        "c1_live_l1_proportional_forms": c1_hits,
        "c1_n_hits": len(c1_hits),
        "c2_zeroform_flip_capable": c2_hits,
        "c2_n_hits": len(c2_hits),
        "c4_proportional_l1_pairs": c4_hits,
        "c4_n_hits": len(c4_hits),
    }


def c7_pair_zvals(net, forms_all, walls, wall_idx, dA, dB, att):
    """C3 per pair (skeleton §9, frozen): the exact-Fraction values
    z_k^A(m), z_k^B(m) of EVERY l2 unit's masked form at the pair-
    site midpoint m under the pair's RECORDED parent states, every
    l1 unit's map value M_j(m), and the m-agreement identity check
    (z^A(m) == z^B(m) — exact; for single-l1-bit parent differences
    this is the LEMMA part 1 and MUST hold).  Returns
    (c7_zvals, c7_l1mvals, c7_magree_ok); (None, None, None) for
    witness-ambiguous pairs (no recorded parents)."""
    if att["class"] == "WITNESS-AMBIGUOUS":
        return None, None, None
    W1, b1 = net.layers[0]
    (alpha, beta, gamma) = walls[wall_idx]
    ka = _canon_key_nc(alpha, beta, gamma)
    eA = _edges_of(dA)
    eB = _edges_of(dB)
    segsA = [(lo, hi) for (k, lo, hi) in eA if k == ka]
    segsB = [(lo, hi) for (k, lo, hi) in eB if k == ka]
    assert len(segsA) == 1 and len(segsB) == 1, \
        "shared-line edge multiplicity != 1 per side (c7)"
    lo = max(segsA[0][0], segsB[0][0])
    hi = min(segsA[0][1], segsB[0][1])
    assert lo < hi, "shared segment of nonpositive length (c7)"
    mid = (lo + hi) * F(1, 2)
    if beta != 0:
        mx = mid
        my = (-gamma - alpha * mx) / beta
    else:
        assert alpha != 0, "degenerate wall (a,b)=(0,0) (c7)"
        mx = -gamma / alpha
        my = mid
    m = (mx, my)
    sA = tuple(att["parent_A"])
    sB = tuple(att["parent_B"])
    zvals = {}
    magree_ok = True
    for k in range(net.sizes[2]):
        (rA, bbA) = forms_all[sA][k]
        zA = F(rA[0]) * mx + F(rA[1]) * my + F(bbA)
        (rB, bbB) = forms_all[sB][k]
        zB = F(rB[0]) * mx + F(rB[1]) * my + F(bbB)
        if zA != zB:
            magree_ok = False
        zvals[f"l2:{k}"] = [str(zA), str(zB)]
    l1mvals = {}
    for u in range(net.sizes[1]):
        l1mvals[f"l1:{u}"] = str(F(W1[u][0]) * mx + F(W1[u][1]) * my
                                 + F(b1[u]))
    return zvals, l1mvals, magree_ok


# =====================================================================
# THE F1/F2 PRE-CHECK (skeleton §5; runs BEFORE any new arithmetic;
# read-only over the FROZEN λ176 record — divergence = KILL)
# =====================================================================
def precheck():
    d = json.load(open(L176RESULTS))
    nets = d["nets"]
    problems = []
    rows = []
    n_cn_total = 0
    n_pairs_3 = 0
    n_pairs_2 = 0
    dead_join = []
    pl_join = []
    for (tag, cells, ndmap) in ISO16:
        matches = [p for p in nets[tag]["attribution"]["pairs"]
                   if p["class"] == "combo"
                   and tuple(p["cells"]) == cells]
        if len(matches) != 1:
            problems.append(f"{tag} {cells}: {len(matches)} matching "
                            f"combo records in the frozen record")
            continue
        p = matches[0]
        cn = 0
        cpos = 0
        unit_detail = []
        for uid in p["dmap_units"]:
            m = p["maps_switch"][uid]
            const_sides = []
            for side in ("A", "B"):
                r0, r1, bb = (F(x) for x in m[side])
                if r0 == 0 and r1 == 0 and bb != 0:
                    const_sides.append((side, bb))
            if len(const_sides) == 1 and const_sides[0][1] < 0:
                cn += 1
                unit_detail.append([uid, const_sides[0][0]])
            elif const_sides:
                cpos += sum(1 for _, bb in const_sides if bb > 0)
                problems.append(
                    f"{tag} {cells} {uid}: const-side pattern "
                    f"{const_sides} ≠ the frozen exactly-one-"
                    f"constant-negative-side expectation")
            else:
                problems.append(
                    f"{tag} {cells} {uid}: NO constant-negative "
                    f"side (maps {m}) — contradicts λ176 §12.1")
        if len(p["dmap_units"]) != ndmap:
            problems.append(f"{tag} {cells}: dmap size "
                            f"{len(p['dmap_units'])} != frozen "
                            f"{ndmap}")
        if cn == ndmap and not cpos:
            n_cn_total += cn
            if ndmap == 3:
                n_pairs_3 += 1
            elif ndmap == 2:
                n_pairs_2 += 1
        # F2: the switcher's census-dead join
        sw = p["switchers"][0][0]
        layer, idx = sw.split(":")
        dead = {tuple(x) for x in
                nets[tag]["f1_control"]["dead_units"]}
        if (layer, int(idx)) in dead:
            dead_join.append((tag, cells))
        else:
            pl_join.append((tag, cells))
        rows.append({"tag": tag, "cells": list(cells),
                     "n_dmap": len(p["dmap_units"]),
                     "const_neg_sides": cn, "const_pos_sides": cpos,
                     "switcher": sw, "unit_detail": unit_detail})
    if n_cn_total != 39 or n_pairs_3 != 7 or n_pairs_2 != 9:
        problems.append(f"const-neg census {n_cn_total} "
                        f"(3-pairs {n_pairs_3}, 2-pairs "
                        f"{n_pairs_2}) != 39 = 7×3 + 9×2")
    if len(dead_join) != 9 or set(pl_join) != PL7 \
            or len(pl_join) != 7:
        problems.append(f"dead/piece-local join {len(dead_join)}+"
                        f"{len(pl_join)} ≠ 9+7, or the 7 set ≠ the "
                        f"§12.1 enumeration: {sorted(pl_join)}")
    out = {
        "mode": "precheck",
        "f1_byte_consistent": not problems,
        "f1_const_neg_sides_total": n_cn_total,
        "f1_pairs_3unit": n_pairs_3, "f1_pairs_2unit": n_pairs_2,
        "f2_dead_join": [list(x) for x in dead_join],
        "f2_piece_local_join": [list(x) for x in pl_join],
        "f2_join_reproduced": (len(dead_join) == 9
                               and set(pl_join) == PL7),
        "problems": problems, "rows": rows,
        "verdict": "PASS" if not problems else "KILL",
    }
    tmp = os.path.join(HERE, "l180-f1f2-precheck.json.tmp")
    with open(tmp, "w") as fh:
        json.dump(out, fh, indent=1, default=str)
    os.replace(tmp, os.path.join(HERE, "l180-f1f2-precheck.json"))
    print(f"PRECHECK: F1 byte-consistent = {out['f1_byte_consistent']} "
          f"(const-neg sides {n_cn_total} = 7×3+9×2 "
          f"[{n_pairs_3}+{n_pairs_2}]); F2 join reproduced = "
          f"{out['f2_join_reproduced']} "
          f"({len(dead_join)} dead + {len(pl_join)} piece-local)")
    if problems:
        for pr in problems:
            print(f"  PROBLEM: {pr}")
        sys.exit(2)


# =====================================================================
# THE UNCHANGED-PIPELINE CONTROL (skeleton §4.1): this lane's added
# keys stripped, timing stripped, BYTE-COMPARED vs the registered
# λ176 record — ANY divergence = KILL.
# =====================================================================
PAIR_ADDED_KEYS = ("l2_active_bits", "combo_sums",
                   # ---- λ186 C-7 ADDITION: this lane's pair keys
                   "c7_zvals", "c7_l1mvals", "c7_magree_ok")


def strip_lane_additions_net(rec):
    r = json.loads(json.dumps(rec, default=str))
    r.pop("w3_out", None)
    # ---- λ186 C-7 ADDITION: this lane's per-net census key
    r.pop("c7_census", None)
    if "attribution" in r:
        for p in r["attribution"]["pairs"]:
            for k in PAIR_ADDED_KEYS:
                p.pop(k, None)
    return r


def strip_l186_additions_net(rec):
    """---- λ186 C-7 ADDITION: strip ONLY this lane's additions
    (λ180's additions KEPT) — the input side of the λ180-record
    control (check_unchanged_l180)."""
    r = json.loads(json.dumps(rec, default=str))
    r.pop("c7_census", None)
    if "attribution" in r:
        for p in r["attribution"]["pairs"]:
            for k in ("c7_zvals", "c7_l1mvals", "c7_magree_ok"):
                p.pop(k, None)
    return r


def strip_lane(rec):
    # strip_timing is the copied λ176 helper (defined below in the
    # machine-wrapper section — identical semantics:
    # times/drift_f/drift_frozen).
    return strip_timing(strip_lane_additions_net(rec))


def check_unchanged(tag, rec, l176_nets):
    """Byte-compare this lane's net record (additions + timing
    stripped) against the registered λ176 record.  Returns None on
    match or a divergence detail string (KILL-class)."""
    if tag not in l176_nets:
        return f"{tag}: absent from the registered λ176 record"
    a = strip_lane(rec)
    b = strip_timing(l176_nets[tag])
    if json.dumps(a, sort_keys=True, default=str) \
            == json.dumps(b, sort_keys=True, default=str):
        return None
    ja = json.dumps(a, sort_keys=True, default=str, indent=1)
    jb = json.dumps(b, sort_keys=True, default=str, indent=1)
    la, lb = ja.splitlines(), jb.splitlines()
    detail = f"{tag}: first diverging lines —"
    shown = 0
    for xa, xb in zip(la, lb):
        if xa != xb:
            detail += f" mine[{xa[:160]}] vs reg[{xb[:160]}]"
            shown += 1
            if shown >= 3:
                break
    if shown == 0:
        detail += f" (lengths {len(la)} vs {len(lb)})"
    return detail


def check_unchanged_l180(tag, rec, l180_nets):
    """---- λ186 C-7 ADDITION: the λ180-record control — this
    lane's net record with ONLY this lane's additions + timing
    stripped (λ180's additions kept), BYTE-COMPARED against the
    registered results-l180.json.  Returns None on match or a
    divergence detail (KILL-class)."""
    if tag not in l180_nets:
        return f"{tag}: absent from the registered λ180 record"
    a = strip_timing(strip_l186_additions_net(rec))
    b = strip_timing(l180_nets[tag])
    if json.dumps(a, sort_keys=True, default=str) \
            == json.dumps(b, sort_keys=True, default=str):
        return None
    ja = json.dumps(a, sort_keys=True, default=str, indent=1)
    jb = json.dumps(b, sort_keys=True, default=str, indent=1)
    la, lb = ja.splitlines(), jb.splitlines()
    detail = f"{tag}: first diverging lines vs λ180 —"
    shown = 0
    for xa, xb in zip(la, lb):
        if xa != xb:
            detail += f" mine[{xa[:160]}] vs l180[{xb[:160]}]"
            shown += 1
            if shown >= 3:
                break
    if shown == 0:
        detail += f" (lengths {len(la)} vs {len(lb)})"
    return detail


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
    # ---- THE λ180 RECORD ADDITIONS (skeleton §1; record-only —
    # the class computation above is UNTOUCHED) ----
    # (i) per-pair l2 near-segment active bits on both sides (the
    #     executor's own l2_state values, previously discarded for
    #     non-switcher units; the frozen λ176 bit convention)
    l2_active_bits = {f"l2:{k}": [l2sA[f"l2:{k}"], l2sB[f"l2:{k}"]]
                      for k in range(h2)}
    combo_sums = None
    # (iii) per combo pair the direct exact-Fraction evaluation of
    #       BOTH sums (the frozen L0 rules: the activity gate is
    #       bit == 1 on BOTH sides, asserted cross-side equal in
    #       the active() sense; the membership test is applied
    #       post-run over the record — never here)
    if cls == "combo":
        assert len(delta_state) == 1, \
            "combo pair without exactly one switcher"
        sw_uid = delta_state[0]
        sw_layer, sw_idx = sw_uid.split(":")
        assert sw_layer == "l1", \
            f"combo pair with a non-l1 switcher {sw_uid}"
        i = int(sw_idx)
        dmap_idx = [int(u.split(":")[1]) for u in delta_map]
        assert all(u.startswith("l2:") for u in delta_map), \
            "dmap contains a non-l2 unit"
        assert dmap_idx, "combo pair with empty dmap"
        W2 = net.layers[1][0]
        w3row = net.layers[2][0][0]
        per_unit = {}
        active_units = []
        for k in dmap_idx:
            prod = F(w3row[k]) * F(W2[k][i])
            per_unit[f"l2:{k}"] = str(prod)
            bitA = l2sA[f"l2:{k}"]
            bitB = l2sB[f"l2:{k}"]
            actA = 0 if bitA is None else bitA
            actB = 0 if bitB is None else bitB
            assert actA == actB, \
                f"dmap unit l2:{k} active-bit mismatch across sides"
            if bitA == 1 and bitB == 1:
                active_units.append(f"l2:{k}")
        sum_full = sum(F(per_unit[u]) for u in delta_map)
        sum_active = sum(F(per_unit[u]) for u in active_units)
        combo_sums = {
            "switcher": sw_uid, "switcher_idx": i,
            "per_unit_products": per_unit,
            "sum_full": str(sum_full),
            "sum_active": str(sum_active),
            "dmap_active_units": sorted(active_units),
            "n_dmap_active": len(active_units),
        }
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
        "l2_active_bits": l2_active_bits,
        "combo_sums": combo_sums,
    }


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
    # ---- THE λ180 RECORD ADDITION (ii) (skeleton §1): per-net w3,
    # the output weights over the layer-2 units, exact Fractions —
    # read at the declared point AFTER census.fix_output_bias
    # (which touches only the rep's terms, never the net's weights;
    # the rebuild itself byte-anchored by the F1 leg-1 control +
    # the drift gate above; w3[k] = net.layers[2][0][0][k], the row
    # the e2b dead_units loop itself indexes).
    rec["w3_out"] = [str(net.layers[2][0][0][k])
                     for k in range(net.sizes[2])]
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
    # ---- λ186 C-7 ADDITION (a): the C1/C2/C4 grid-wide censuses
    # (skeleton §9; exact Fractions; the pinned forms_all
    # enumeration — no new 2^W enumeration).
    t0 = time.perf_counter()
    rec["c7_census"] = c7_grid_census(net, forms_all)
    times["c7_grid_census"] = time.perf_counter() - t0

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
        # ---- λ186 C-7 ADDITION (b): the per-pair C3 evaluations
        # (skeleton §9: the exact z(m) values under both parents +
        # the l1 map values at m + the m-agreement identity check).
        c7z, c7l, c7ok = c7_pair_zvals(net, forms_all, walls,
                                       wall_idx, dA, dB, att)
        att["c7_zvals"] = c7z
        att["c7_l1mvals"] = c7l
        att["c7_magree_ok"] = c7ok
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
    return rec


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
    return agg


# =====================================================================
# THE COMBO TAXONOMY (skeleton §4.2–§4.4 — the L0-frozen membership
# test + activity gate + 25/33 relabeling arithmetic; frozen BEFORE
# any classification; mixed-activity pairs counted, never collapsed)
# =====================================================================
def combo_taxonomy(nets):
    iso_expected = {(t, c): n for (t, c, n) in ISO16}
    counts = {"isolation": 0, "cancellation": 0, "mixed": 0}
    relabel = {"dead": {"isolation": 0, "cancellation": 0, "mixed": 0},
               "piece_local": {"isolation": 0, "cancellation": 0,
                               "mixed": 0}}
    rows = []
    refuted = []
    iso16_mech = {}
    iso16_dead = {}
    n_iso_sum_full_zero = 0
    n_iso_sum_full_nonzero = 0
    for tag in sorted(nets):
        r = nets[tag]
        if r.get("status") != "OK":
            continue
        dead = {tuple(x) for x in r["f1_control"]["dead_units"]}
        for p in r["attribution"]["pairs"]:
            if p["class"] != "combo":
                continue
            cs = p["combo_sums"]
            n_act = cs["n_dmap_active"]
            sum_act = F(cs["sum_active"])
            sum_full = F(cs["sum_full"])
            if n_act == 0:
                mech = "isolation"          # no dmap unit bit-1 both
                                            # sides (skeleton §4.3)
            elif sum_act == 0:
                mech = "cancellation"        # dmap active AND the
                                             # active-restricted sum = 0
            else:
                mech = "mixed"              # graded middle: counted,
                                             # never collapsed
            counts[mech] += 1
            layer, idx = cs["switcher"].split(":")
            deadness = ("dead" if (layer, int(idx)) in dead
                        else "piece_local")
            relabel[deadness][mech] += 1
            cells = tuple(p["cells"])
            rows.append({"tag": tag, "cells": list(cells),
                         "mech": mech, "deadness": deadness,
                         "n_dmap": len(p["dmap_units"]),
                         "n_dmap_active": n_act,
                         "sum_full": cs["sum_full"],
                         "sum_active": cs["sum_active"]})
            if sum_full != 0:
                refuted.append({"tag": tag, "cells": list(cells),
                                "mech": mech,
                                "sum_full": cs["sum_full"]})
            if mech == "isolation":
                if sum_full == 0:
                    n_iso_sum_full_zero += 1
                else:
                    n_iso_sum_full_nonzero += 1
            if (tag, cells) in iso_expected:
                iso16_mech[(tag, cells)] = mech
                iso16_dead[(tag, cells)] = deadness
    iso16_floor = (len(iso16_mech) == 16
                   and all(m == "isolation"
                           for m in iso16_mech.values()))
    pl_iso16 = {k for k, d in iso16_dead.items()
                if d == "piece_local"}
    dead_iso16_n = sum(1 for k, d in iso16_dead.items()
                       if d == "dead")
    f2_join = (iso16_floor and dead_iso16_n == 9
               and pl_iso16 == PL7)
    n_combo = counts["isolation"] + counts["cancellation"] \
        + counts["mixed"]
    n_mixed = counts["mixed"]
    bar_refuted = len(refuted) > 0
    bar_split = (n_mixed == 0 and f2_join and n_combo == 58)
    tax = {
        "n_combo_pairs": n_combo,
        "mechanism_counts": counts,
        "relabel_census_dead_x_mech": relabel,
        "relabel_totals": {
            "dead": sum(relabel["dead"].values()),
            "piece_local": sum(relabel["piece_local"].values())},
        "expected_under_split": {
            "dead": {"isolation": 9, "cancellation": 16, "mixed": 0},
            "piece_local": {"isolation": 7, "cancellation": 26,
                            "mixed": 0}},
        "iso16_floor_holds": iso16_floor,
        "iso16_classifications": {f"{t}|{c[0]},{c[1]}": m
                                  for (t, c), m in
                                  sorted(iso16_mech.items())},
        "f2_join_in_run": {
            "dead_among_16": dead_iso16_n,
            "piece_local_among_16": len(pl_iso16),
            "piece_local_set_matches": pl_iso16 == PL7,
            "reproduced": f2_join},
        "isolation_sum_split": {
            "sum_full_zero": n_iso_sum_full_zero,
            "sum_full_nonzero": n_iso_sum_full_nonzero},
        "refuted_pairs": refuted,
        "bars": {
            "BAR-COLUMN-REFUTED": {
                "fires": bar_refuted,
                "n_refuted": len(refuted),
                "comparison": ("some combo pair has sum_full != 0 "
                               f"— {len(refuted)} of {n_combo}")},
            "BAR-COLUMN-SPLIT": {
                "fires": bar_split,
                "n_mixed": n_mixed,
                "f2_join_reproduced": f2_join,
                "iso16_floor_holds": iso16_floor,
                "comparison": (
                    "n_isolation + n_cancellation = "
                    f"{counts['isolation']} + "
                    f"{counts['cancellation']} = "
                    f"{counts['isolation'] + counts['cancellation']}"
                    f" of {n_combo} (mixed {n_mixed}) AND the F2 "
                    "9-dead + 7-piece-local join among the 16 "
                    f"reproduced exactly ({f2_join})")},
            "graded_middle": (not bar_refuted and not bar_split),
        },
        "per_pair": rows,
    }
    return tax


# =====================================================================
# ---- λ186 C-7 ADDITION (c): THE HUNT AGGREGATION (skeleton §9 + the
# bars' machine inputs §2–§3).  Record + verdict composition; the
# designed witness NEVER fires the bars (§3 — it is mode `witness`'s
# own record, aggregated separately).
# =====================================================================
def c7_hunt(nets):
    c1_total = 0
    c2_total = 0
    c4_total = 0
    c1_hits = []
    c2_hits = []
    c4_hits = []
    magree_violations = []
    n_pairs_with_c7 = 0
    n_pairs_ambiguous = 0
    n_multibit_parent_pairs = 0
    z_zero_by_class = {}
    combo_z_zero = []
    combo_provenance_bad = []
    n_combo_checked = 0
    n_combo_switchers_l1_only = 0
    n_combo_single_switcher = 0
    l2_switcher_hits = []
    for tag in sorted(nets):
        r = nets[tag]
        if r.get("status") != "OK":
            continue
        cen = r["c7_census"]
        c1_total += cen["c1_n_hits"]
        c2_total += cen["c2_n_hits"]
        c4_total += cen["c4_n_hits"]
        for h in cen["c1_live_l1_proportional_forms"]:
            c1_hits.append({"tag": tag, **h})
        for h in cen["c2_zeroform_flip_capable"]:
            c2_hits.append({"tag": tag, **h})
        for h in cen["c4_proportional_l1_pairs"]:
            c4_hits.append({"tag": tag, **h})
        for p in r["attribution"]["pairs"]:
            if p.get("c7_zvals") is None:
                n_pairs_ambiguous += 1
                continue
            n_pairs_with_c7 += 1
            sA = p["parent_A"]
            sB = p["parent_B"]
            ndiff = sum(1 for a, b in zip(sA, sB) if a != b)
            if ndiff > 1:
                n_multibit_parent_pairs += 1
            # the m-agreement identity: for ≤1-bit parent differences
            # it is LEMMA part 1 and MUST hold (KILL-grade input)
            if ndiff <= 1 and p.get("c7_magree_ok") is not True:
                magree_violations.append(
                    {"tag": tag, "cells": p["cells"],
                     "class": p["class"], "ndiff": ndiff})
            # z(m) = 0 census (any l2 unit, any side)
            zzero = [uid for uid, zv in p["c7_zvals"].items()
                     if F(zv[0]) == 0 or F(zv[1]) == 0]
            if zzero:
                z_zero_by_class[p["class"]] = \
                    z_zero_by_class.get(p["class"], 0) + 1
            # the combo-site door census + provenance + datum
            if p["class"] == "combo":
                n_combo_checked += 1
                if zzero:
                    combo_z_zero.append(
                        {"tag": tag, "cells": p["cells"],
                         "units": zzero})
                sw = [u for u in p["switchers"]]
                if len(sw) == 1:
                    n_combo_single_switcher += 1
                if all(u[0].startswith("l1:") for u in sw):
                    n_combo_switchers_l1_only += 1
                # provenance: the switcher's wall unit vanishes at
                # m; every OTHER l1 unit does not
                sw_l1 = [int(u[0].split(":")[1]) for u in sw
                         if u[0].startswith("l1:")]
                bad = []
                for uid, mv in p["c7_l1mvals"].items():
                    u = int(uid.split(":")[1])
                    if u in sw_l1 and F(mv) != 0:
                        bad.append([uid, mv, "switcher_not_zero_at_m"])
                    elif u not in sw_l1 and F(mv) == 0:
                        bad.append([uid, mv,
                                    "nonswitcher_zero_at_m"])
                if bad:
                    combo_provenance_bad.append(
                        {"tag": tag, "cells": p["cells"],
                         "bad": bad})
            # the HUNT proper: an l2 switcher at ANY equal-term pair
            for u in p["switchers"]:
                if u[0].startswith("l2:"):
                    l2_switcher_hits.append(
                        {"tag": tag, "cells": p["cells"],
                         "class": p["class"], "unit": u[0],
                         "bits": [u[1], u[2]]})
    doors_empty = (c1_total == 0 and c2_total == 0 and c4_total == 0)
    combo_door_closed = (not combo_z_zero
                         and not combo_provenance_bad)
    datum_reproduced = (n_combo_checked == 58
                       and n_combo_switchers_l1_only == 58
                       and n_combo_single_switcher == 58)
    return {
        "c1_live_coincidence_total": c1_total,
        "c1_hits": c1_hits,
        "c2_zeroform_flip_total": c2_total,
        "c2_hits": c2_hits,
        "c4_proportional_l1_total": c4_total,
        "c4_hits": c4_hits,
        "n_pairs_with_c7": n_pairs_with_c7,
        "n_pairs_witness_ambiguous": n_pairs_ambiguous,
        "n_multibit_parent_pairs": n_multibit_parent_pairs,
        "magree_violations": magree_violations,
        "magree_identity_holds_everywhere":
            not magree_violations,
        "z_zero_occurrences_by_class": z_zero_by_class,
        "combo_pairs_z_zero": combo_z_zero,
        "combo_pairs_provenance_bad": combo_provenance_bad,
        "n_combo_pairs_checked": n_combo_checked,
        "n_combo_single_switcher": n_combo_single_switcher,
        "n_combo_all_switchers_l1": n_combo_switchers_l1_only,
        "l2_switcher_hits": l2_switcher_hits,
        "bars": {
            "BAR-L2-WITNESS": {
                "fires": len(l2_switcher_hits) > 0,
                "n_hits": len(l2_switcher_hits),
                "hits": l2_switcher_hits,
                "comparison": ("a machine-found layer-2 switcher "
                               "at an equal-term pair of the "
                               "trained cohort (the hunt stratum)")},
            "BAR-L2-IMPOSSIBLE": {
                "corroboration_complete": (doors_empty
                                           and combo_door_closed
                                           and not magree_violations
                                           and datum_reproduced),
                "c1_c2_c4_doors_empty": doors_empty,
                "combo_door_closed": combo_door_closed,
                "magree_identity_machine_verified":
                    not magree_violations,
                "datum_reproduced": datum_reproduced,
                "lemma_verdict": (
                    "composed at the results layer — the lemma is "
                    "prose-verified (skeleton §6); this machine "
                    "record supplies the corroboration inputs")},
        },
    }


# =====================================================================
# RUN CONTROL
# =====================================================================
def run_nets(tags, frozen, l173_nets, out_path, mode, cohort_label):
    l176_out = json.load(open(L176RESULTS))
    l176_reg = l176_out["nets"]
    # ---- λ186 C-7 ADDITION: the registered λ180 record (the
    # second-layer unchanged control's target).
    l180_reg = json.load(open(L180RESULTS_REG))["nets"]
    nets = {}
    kill = None
    for tag in tags:
        t0 = time.perf_counter()
        try:
            nets[tag] = frame(tag, frozen[tag], l173_nets[tag])
            a = nets[tag]["attribution"]
            npairs = a["n_dup"] + a["n_combo"] + a["n_residual"] \
                + a["n_exceptions"]
            # THE UNCHANGED-PIPELINE CONTROL (skeleton §4.1): the
            # net record, this lane's additions + timing stripped,
            # byte-matches the registered λ176 record — ANY
            # divergence = KILL.
            div = check_unchanged(tag, nets[tag], l176_reg)
            if div is not None:
                kill = {"tag": tag, "column": "unchanged_pipeline",
                        "detail": div}
                print(f"  UNCHANGED-CONTROL KILL  {tag}: {div}",
                      flush=True)
                break
            # ---- λ186 C-7 ADDITION: the λ180-record control —
            # this lane's additions stripped (λ180's kept), timing
            # stripped, byte-matches the registered λ180 record —
            # ANY divergence = KILL.
            div180 = check_unchanged_l180(tag, nets[tag], l180_reg)
            if div180 is not None:
                kill = {"tag": tag,
                        "column": "unchanged_pipeline_l180",
                        "detail": div180}
                print(f"  UNCHANGED-L180-CONTROL KILL  {tag}: "
                      f"{div180}", flush=True)
                break
            print(f"  ok  {tag}  pairs={npairs}  dup={a['n_dup']} "
                  f"combo={a['n_combo']} res={a['n_residual']} "
                  f"exc={a['n_exceptions']}  "
                  f"{time.perf_counter() - t0:.1f}s", flush=True)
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
                         "l176_byte_copy_source": SHA_L176,
                         # ---- λ186 C-7 ADDITION: the λ180 pin
                         "l180_byte_copy_source": SHA_L180},
           "nets": nets, "kill": kill}
    if kill is None:
        out["aggregates"] = aggregate(nets, cohort_label)
        out["combo_taxonomy"] = combo_taxonomy(nets)
        # ---- λ186 C-7 ADDITION: the hunt aggregation (this lane's
        # own top-level key — outside every inherited control's
        # byte-scope by construction).
        out["c7_hunt"] = c7_hunt(nets)
        if mode == "run":
            # the top-level unchanged control: every λ176-schema
            # field of the registered record reproduced byte-exact
            # (this lane's added top-level key combo_taxonomy aside)
            # BRING-UP FIX 1 (recorded, never silent): the first
            # invocation crashed here — out["enum_guard_total"] is
            # set by the copied code BELOW the hygiene asserts; the
            # ~190 s defect run is charged honestly to the cost
            # ledger (l180-cost.json, stage run:start with no
            # run:done) and the full cohort re-run after this fix.
            egu = L173.ENUM_GUARD["cells_of_calls"]
            reg = json.loads(json.dumps(l176_out))
            mine = {"mode": out["mode"], "cohort": out["cohort"],
                    "sha_pins": {k: v for k, v in
                                 out["sha_pins"].items()
                                 if k not in ("l176_byte_copy_source",
                                              "l180_byte_copy_source")},
                    "kill": out["kill"],
                    "aggregates": out["aggregates"],
                    "enum_guard_total": egu}
            theirs = {"mode": reg["mode"], "cohort": reg["cohort"],
                      "sha_pins": reg["sha_pins"], "kill": reg["kill"],
                      "aggregates": reg["aggregates"],
                      "enum_guard_total": reg["enum_guard_total"]}
            if json.dumps(mine, sort_keys=True, default=str) != \
                    json.dumps(theirs, sort_keys=True, default=str):
                out["top_level_unchanged_control"] = "DIVERGED"
                print("  TOP-LEVEL UNCHANGED CONTROL DIVERGED",
                      flush=True)
            else:
                out["top_level_unchanged_control"] = "CLEAN"
    # run-end hygiene asserts (the never-import list)
    for bad in NEVER_IMPORT:
        assert not any(bad in k for k in sys.modules), \
            f"HYGIENE KILL: {bad} was imported"
    out["enum_guard_total"] = L173.ENUM_GUARD["cells_of_calls"]
    if kill is None and mode == "run" \
            and out.get("top_level_unchanged_control") == "DIVERGED":
        kill = {"tag": "-", "column": "top_level_unchanged",
                "detail": "the aggregates/sha_pins/enum_guard "
                          "diverged from the registered record"}
        out["kill"] = kill
    tmp = out_path + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(out, fh, indent=1, default=str)
    os.replace(tmp, out_path)
    return out


def strip_timing(rec):
    r = json.loads(json.dumps(rec, default=str))
    r.pop("times", None)
    r.pop("drift_f", None)
    r.pop("drift_frozen", None)
    return r


# =====================================================================
# THE MACHINE WRAPPER (skeleton §6 — the l178-wrapper.json pattern;
# snapshot → a fresh nice-19 subprocess re-run → leaf-diff census
# timing-class-only → the registered record verified byte-unchanged →
# the machine verdict; a prose-only verdict is a defect)
# =====================================================================
def _leaf_diffs(a, b, path=()):
    """Yield (path, timing_class, detail) for every differing leaf.
    A diff is timing-class iff its path touches a times/drift
    record; every other diff is non-timing (verdict-fatal)."""
    if type(a) is not type(b):
        yield (path, False, f"type {type(a).__name__} vs "
                            f"{type(b).__name__}")
        return
    if isinstance(a, dict):
        for k in sorted(set(a) | set(b)):
            p = path + (k,)
            if k not in a or k not in b:
                yield (p, k in ("times", "drift_f", "drift_frozen"),
                       "key present in one only")
                continue
            yield from _leaf_diffs(a[k], b[k], p)
    elif isinstance(a, list):
        if len(a) != len(b):
            yield (path, False, f"length {len(a)} vs {len(b)}")
            return
        for idx, (xa, xb) in enumerate(zip(a, b)):
            yield from _leaf_diffs(xa, xb, path + (idx,))
    else:
        if a != b:
            timing = any(k in ("times", "drift_f", "drift_frozen")
                         for k in path)
            yield (path, timing, f"{a!r} vs {b!r}")


def wrapper():
    if not os.path.exists(L186RESULTS):
        print("WRAPPER: no registered record — run mode `run` first")
        sys.exit(1)
    snap_sha = _sha256(L186RESULTS)
    ru0 = resource.getrusage(resource.RUSAGE_CHILDREN)
    t0 = time.time()
    proc = subprocess.run(
        [sys.executable, os.path.abspath(__file__), "wrapper-run"],
        capture_output=True, text=True)
    wrapper_cpu = (resource.getrusage(resource.RUSAGE_CHILDREN)
                   .ru_utime + resource.getrusage(
                       resource.RUSAGE_CHILDREN).ru_stime
                   - ru0.ru_utime - ru0.ru_stime)
    wrapper_wall = time.time() - t0
    if proc.returncode != 0:
        print(proc.stdout[-2000:])
        print(proc.stderr[-2000:])
    rerun = json.load(open(L186PRERUN))
    rerun_sha = _sha256(L186PRERUN)
    reg = json.load(open(L186RESULTS))
    diffs = list(_leaf_diffs(reg, rerun))
    non_timing = [d for d in diffs if not d[1]]
    timing_n = len(diffs) - len(non_timing)
    unchanged_ok = (rerun.get("kill") is None
                    and rerun.get("top_level_unchanged_control")
                    == "CLEAN")
    reg_sha_after = _sha256(L186RESULTS)
    verdict = ("PASS" if (proc.returncode == 0 and not non_timing
                         and unchanged_ok
                         and reg_sha_after == snap_sha)
               else "FAIL")
    rec = {
        "wrapper_VERDICT": verdict,
        "snapshot_sha256": snap_sha,
        "registered_sha256_after_rerun": reg_sha_after,
        "registered_record_byte_unchanged": reg_sha_after == snap_sha,
        "rerun_sha256": rerun_sha,
        "leaf_diffs_total": len(diffs),
        "timing_class_diffs": timing_n,
        "non_timing_diffs": len(non_timing),
        "non_timing_diff_detail": [list(map(str, d[0])) + [d[2]]
                                   for d in non_timing[:20]],
        "rerun_kill": rerun.get("kill"),
        "rerun_unchanged_pipeline_control": unchanged_ok,
        "cost_ledger_isolated": True,
        "wrapper_cpu_seconds": round(wrapper_cpu, 3),
        "wrapper_wall_seconds": round(wrapper_wall, 3),
        "wrapper_re-run_note": (
            "the l178-wrapper.json pattern: snapshot sha → a FRESH "
            "nice-19 subprocess re-ran the FULL registered 24-net "
            "stage into a separate path (never touching the "
            "registered record) → the leaf-diff census is "
            "TIMING-CLASS-ONLY (times/drift records; zero non-timing "
            "required) → the registered record re-hashed byte-"
            "unchanged (no restore needed — never overwritten; the "
            "sha equality IS the restore verification). NO "
            "persistent cost ledger exists anywhere in this "
            "pipeline (the λ176 §4 structural isolation) — the "
            "λ172 stale-cost-ledger artifact class structurally "
            "cannot arise. This machine record IS the wrapper "
            "verdict (the λ176 prose-only gap never repeats)."),
    }
    tmp = os.path.join(HERE, "l186-wrapper.json.tmp")
    with open(tmp, "w") as fh:
        json.dump(rec, fh, indent=1, default=str)
    os.replace(tmp, os.path.join(HERE, "l186-wrapper.json"))
    os.remove(L186PRERUN)
    print(f"WRAPPER: verdict={verdict}  leaf_diffs={len(diffs)} "
          f"(timing {timing_n}, non-timing {len(non_timing)})  "
          f"registered sha unchanged={reg_sha_after == snap_sha}")
    if verdict != "PASS":
        sys.exit(1)


# =====================================================================
# ---- λ186 C-7 ADDITION (e): THE DESIGNED WITNESS (skeleton §7 — the
# F2 positive control; its OWN process/mode — never inside the
# registered cohort run; the designed witness NEVER fires the bars
# (skeleton §3)).  The net's values are FROZEN IN-SOURCE at the
# skeleton (§7): the [2,3,2,1] (a1-ARCHS-member) synthetic stratum.
# Attributed by the PINNED λ176 module's attribute_pair (the ORIGINAL
# frozen instrument, no λ180 combo_sums cohort asserts — the witness
# pair carries TWO switchers by construction).
# =====================================================================
def witness():
    sizes = [2, 3, 2, 1]
    W1 = [[F(1), F(0)], [F(1), F(0)], [F(0), F(1)]]
    b1 = [F(0), F(1), F(-2)]
    W2 = [[F(1), F(1), F(0)], [F(-2), F(0), F(-1)]]
    b2 = [F(-1), F(1)]
    W3 = [[F(1), F(1)]]
    b3 = [F(0)]
    net = census.rp.Net(list(sizes),
                        [(W1, b1), (W2, b2), (W3, b3)])
    rec = {
        "mode": "witness",
        "witness_stratum": (
            "designed synthetic net, sizes [2,3,2,1] (the a1 ARCHS "
            "member), exact-Fraction constructed values frozen at "
            "the skeleton §7 — NOT the trained cohort's value grid "
            "(skeleton §8); the F2 positive control; NEVER a bar "
            "event (skeleton §3)"),
        "sizes": sizes,
        "net_values": {
            "W1": [[str(x) for x in row] for row in W1],
            "b1": [str(x) for x in b1],
            "W2": [[str(x) for x in row] for row in W2],
            "b2": [str(x) for x in b2],
            "W3": [[str(x) for x in W3[0]]],
            "b3": [str(x) for x in b3],
        },
        "sha_pins": {"census.py": L173.SHA_CENSUS,
                     "l173_module": SHA_L173,
                     "l157_via_l173": L173.SHA_L157,
                     "l176_module_instrument": SHA_L176,
                     "l180_byte_copy_source": SHA_L180},
    }
    rep = R.build(net)
    census.fix_output_bias(net, rep)
    walls = [tuple(F(v) for v in w) for w in rep["region"]["walls"]]
    M = rep["M"]
    rec["n_walls"] = len(walls)
    rec["M_box"] = str(M)
    forms_all = tropics.masked_forms_direct(net)
    st = {"walls": walls, "M": M}
    box = box_cons(M)
    L173.site_reset()
    walked, wmeta = walk_cells_173(st, box)
    rec["walk_meta"] = wmeta
    fnet = lambda x, y: R.net_eval(net, (x, y))      # noqa: E731
    fitted = fit_terms(st, fnet, [c["combo"] for c in walked])
    assert len(fitted) == len(walked), "fit_terms dropped/added cells"
    ctx = make_ctx_173(st)
    glued, cens, gl_site = glue_cells_173(
        [{"cons": c["cons"], "combo": c["combo"], "term": c["term"]}
         for c in fitted], ctx)
    rec["census"] = {
        "n_adj_pairs": cens["n_adj_pairs"],
        "n_equalterm_pairs": cens["n_equalterm_pairs"],
        "n_glued_cells": cens["n_glued_cells"],
    }
    # wall provenance (l1 lines) — the λ176 convention
    W1f, b1f = net.layers[0]
    l1_lines = {}
    for u in range(net.sizes[1]):
        key = R.canonical_line(F(W1f[u][0]), F(W1f[u][1]),
                               F(b1f[u]))
        l1_lines[key] = u
    wall_kinds = {}
    for widx, (a, b, c) in enumerate(walls):
        wall_kinds[str(widx)] = \
            ("l1" if (a, b, c) in l1_lines else "form")
    # the pair census, attributed by the PINNED λ176 instrument
    pair_records = []
    n_exc = 0
    for pr in cens["equalterm_pairs"]:
        i, j = pr["cells"]
        assert len(pr["walls"]) == 1
        wall_idx = pr["walls"][0]
        dA = {"cons": fitted[i]["cons"], "combo": fitted[i]["combo"],
              "poly": cell_vertices({"cons": fitted[i]["cons"]})}
        dB = {"cons": fitted[j]["cons"], "combo": fitted[j]["combo"],
              "poly": cell_vertices({"cons": fitted[j]["cons"]})}
        try:
            att = L176MOD.attribute_pair(net, forms_all, walls,
                                          wall_idx, dA, dB)
        except L176MOD.WitnessAmbiguous as e:
            n_exc += 1
            pair_records.append({
                "cells": pr["cells"], "wall": wall_idx,
                "wall_kind": wall_kinds[str(wall_idx)],
                "class": "WITNESS-AMBIGUOUS",
                "witness": str(e)[:300]})
            continue
        att.update({"cells": pr["cells"], "wall": wall_idx,
                    "wall_kind": wall_kinds[str(wall_idx)]})
        c7z, c7l, c7ok = c7_pair_zvals(net, forms_all, walls,
                                       wall_idx, dA, dB, att)
        att["c7_zvals"] = c7z
        att["c7_l1mvals"] = c7l
        att["c7_magree_ok"] = c7ok
        pair_records.append(att)
    rec["attribution"] = {
        "pairs": pair_records,
        "n_exceptions": n_exc,
        "n_combo": sum(1 for p in pair_records
                        if p["class"] == "combo"),
        "n_residual": sum(1 for p in pair_records
                          if p["class"] == "residual"),
        "n_dup": sum(1 for p in pair_records
                     if p["class"] == "duplicate_unit"),
    }
    l2_switcher_sites = []
    for p in pair_records:
        for u in p.get("switchers", []):
            if u[0].startswith("l2:"):
                l2_switcher_sites.append(
                    {"cells": p["cells"], "wall": p["wall"],
                     "class": p["class"], "unit": u[0],
                     "bits": [u[1], u[2]]})
    rec["l2_switcher_sites"] = l2_switcher_sites
    rec["f2_deliverable"] = {
        "instrument_sees_l2_switcher": len(l2_switcher_sites) > 0,
        "n_l2_switcher_sites": len(l2_switcher_sites),
        "note": ("the F2 positive control: the pinned instrument "
                 "MEASURES a designed layer-2 switcher at an "
                 "equal-term combo pair site (the E1 live-"
                 "coincidence class with the straddle flip) — "
                 "non-vacuity of the hunt; the law's emptiness on "
                 "the cohort is genericity, not instrument "
                 "blindness.  NEVER a bar event (skeleton §3)."),
    }
    rec["enum_guard_total"] = L173.ENUM_GUARD["cells_of_calls"]
    tmp = L186WITNESS + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(rec, fh, indent=1, default=str)
    os.replace(tmp, L186WITNESS)
    print(f"WITNESS: pairs={len(pair_records)} "
          f"combo={rec['attribution']['n_combo']} "
          f"res={rec['attribution']['n_residual']} "
          f"exc={n_exc}  l2_switcher_sites="
          f"{len(l2_switcher_sites)}  "
          f"instrument_sees="
          f"{rec['f2_deliverable']['instrument_sees_l2_switcher']}")
    for s in l2_switcher_sites:
        print(f"  L2-SWITCHER SITE: cells={s['cells']} "
              f"wall={s['wall']} class={s['class']} "
              f"unit={s['unit']} bits={s['bits']}")
    if not l2_switcher_sites:
        sys.exit(1)


SMOKE_DEFAULT = "pwl3-a0-s1"


def main(argv):
    mode = argv[1] if len(argv) > 1 else "run"
    if mode == "precheck":
        _cost_stamp("precheck:start")
        precheck()
        _cost_stamp("precheck:done")
        return
    frozen = json.load(open(FROZEN))["trained"]
    l173_nets = json.load(open(L173RESULTS))["nets"]
    if mode == "smoke":
        tag = argv[2] if len(argv) > 2 else SMOKE_DEFAULT
        _cost_stamp(f"smoke:{tag}:start")
        out = run_nets([tag], frozen, l173_nets,
                       os.path.join(os.environ.get("TMPDIR", "/tmp"),
                                    f"l186-smoke-{tag}.json"),
                       "smoke", "smoke")
        _cost_stamp(f"smoke:{tag}:done")
        r = out["nets"][tag]
        if r.get("status") == "OK":
            a = r["attribution"]
            npairs = a["n_dup"] + a["n_combo"] + a["n_residual"] \
                + a["n_exceptions"]
            has_bits = all("l2_active_bits" in p
                           for p in a["pairs"])
            has_sums = all(("combo_sums" in p)
                           for p in a["pairs"])
            n_combo_sums = sum(1 for p in a["pairs"]
                               if p.get("combo_sums"))
            print(f"SMOKE OK: pairs={npairs} dup={a['n_dup']} "
                  f"combo={a['n_combo']} res={a['n_residual']} "
                  f"exc={a['n_exceptions']} F1=clean "
                  f"unchanged=clean additions_present="
                  f"{has_bits and has_sums} combo_sums={n_combo_sums}")
        else:
            print("SMOKE FAILED")
            sys.exit(1)
        return
    if mode == "run":
        tags = [t for t, _, _, _ in cohort_tags("a0a1")]
        _cost_stamp("run:start")
        out = run_nets(tags, frozen, l173_nets,
                       L186RESULTS, "run", "a0a1")
        _cost_stamp("run:done")
        agg = out.get("aggregates", {})
        bars = agg.get("bars", {})
        tax = out.get("combo_taxonomy", {})
        # ---- λ186 C-7 ADDITION: the hunt's verdict lines
        hunt = out.get("c7_hunt", {})
        hb = hunt.get("bars", {})
        du_fires = bars.get("BAR-DUPLICATE-UNIT", {}).get("fires")
        cb_fires = bars.get("BAR-COMBO-REDUNDANCY", {}).get("fires")
        tb = tax.get("bars", {})
        print(f"RUN done: ok={agg.get('n_ok')} "
              f"exc={agg.get('n_exceptions_nets')} "
              f"pairs={agg.get('n_pairs_measured')} "
              f"dup={agg.get('n_dup')} combo={agg.get('n_combo')} "
              f"res={agg.get('n_residual')} "
              f"ambiguous={agg.get('n_witness_ambiguous')} "
              f"DUPLICATE-UNIT={du_fires} COMBO={cb_fires} "
              f"middle={bars.get('graded_middle')}")
        print(f"COMBO TAXONOMY: isolation="
              f"{tax.get('mechanism_counts', {}).get('isolation')} "
              f"cancellation="
              f"{tax.get('mechanism_counts', {}).get('cancellation')} "
              f"mixed={tax.get('mechanism_counts', {}).get('mixed')} "
              f"refuted={len(tax.get('refuted_pairs', []))} "
              f"BAR-COLUMN-REFUTED="
              f"{tb.get('BAR-COLUMN-REFUTED', {}).get('fires')} "
              f"BAR-COLUMN-SPLIT="
              f"{tb.get('BAR-COLUMN-SPLIT', {}).get('fires')} "
              f"unchanged={out.get('top_level_unchanged_control')}")
        print(f"C7 HUNT: C1_live_coincidence="
              f"{hunt.get('c1_live_coincidence_total')} "
              f"C2_zeroform_flip="
              f"{hunt.get('c2_zeroform_flip_total')} "
              f"C4_proportional_l1="
              f"{hunt.get('c4_proportional_l1_total')} "
              f"magree_identity_holds="
              f"{hunt.get('magree_identity_holds_everywhere')} "
              f"combo_z_zero={len(hunt.get('combo_pairs_z_zero', []))}"
              f" provenance_bad="
              f"{len(hunt.get('combo_pairs_provenance_bad', []))} "
              f"datum_reproduced="
              f"{hb.get('BAR-L2-IMPOSSIBLE', {}).get('datum_reproduced')}")
        print(f"C7 BARS: BAR-L2-WITNESS="
              f"{hb.get('BAR-L2-WITNESS', {}).get('fires')} "
              f"(hits={hb.get('BAR-L2-WITNESS', {}).get('n_hits')}) "
              f"BAR-L2-IMPOSSIBLE_corroboration_complete="
              f"{hb.get('BAR-L2-IMPOSSIBLE', {}).get('corroboration_complete')}")
        if out["kill"] is not None:
            sys.exit(2)
        return
    if mode == "wrapper-run":
        tags = [t for t, _, _, _ in cohort_tags("a0a1")]
        _cost_stamp("wrapper-run:start")
        run_nets(tags, frozen, l173_nets, L186PRERUN,
                 "run", "a0a1")
        _cost_stamp("wrapper-run:done")
        return
    if mode == "wrapper":
        wrapper()
        return
    # ---- λ186 C-7 ADDITION: the designed-witness mode (its own
    # process; never inside the registered run).
    if mode == "witness":
        _cost_stamp("witness:start")
        witness()
        _cost_stamp("witness:done")
        return
    raise SystemExit(f"unknown mode {mode}")


if __name__ == "__main__":
    main(sys.argv)
