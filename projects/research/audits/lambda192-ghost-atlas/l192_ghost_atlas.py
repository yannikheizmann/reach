#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""λ192 (unit 208) — W14-C GHOST-ATLAS executor: the EXTENT-SCOPED
WALL ATLAS on the 79-line cohort — each stored residual wall line
annotated with its certified kink-extent (the Δ_state ≠ ∅ sites, 137
total), priced on the DECLARED axes (bytes_region + the per-query
(mul,add,cmp) op columns) vs the frozen λ115/λ135 S′ baseline, and
co-reported with the SUBDIVISION-OVERHEAD op-attribution census (the
walk+glue op share serving eq-term/Δ∅ segments vs kink-extent
segments).

THIS FILE = the pinned λ182 executor (l182_ghost_line_coverage.py,
sha256 84b2044fc52d558cfa0c2af3ed08b55f606e36ab72f27306dee3564a331431e5,
asserted on disk at load below) BYTE-COPIED with ONLY the declared
additions of the λ192 skeleton (§1 operationalization, §2.1–§2.2,
§3 pins 1–10, §4 falsifiers), every one marked with a
"λ192 MARKED ADDITION" comment.  Everything unmarked is the λ182
executor line-for-line (which is itself the pinned λ176 byte-copy,
sha ab0673d6943882bc86ea01ae00ca081048481c4e454b29f1286d7e1923f06158,
re-pinned below through the λ182 source pin).  The unmarked text is
verifiable: diff vs the pinned λ182 original shows exactly the
marked hunks.  The λ182 site stage (ghost_line_coverage — the
certified per-line kink-extent source) runs UNMARKED and its output
is byte-matched vs the frozen λ182 record (F1(b), the KILL) BEFORE
any atlas construction.

PREREGISTRATION: report.md in this directory (the λ192 skeleton,
frozen at its write-first commit BEFORE the prior session stalled;
adopted + consumed by THIS session per the firing prompt), frozen
BEFORE this implementation existed (the write-first mandate).  Every
operational decision below is the skeleton §1–§11 verbatim; the bars
(§2) are the register's, transcribed VERBATIM, never shopped,
never re-worded.

MACHINERY PROVENANCE (the skeleton's §5, asserted at load):
  - the λ182 byte-copy source pinned (sha 84b2044f…, asserted below);
    through it the λ176 module (sha ab0673d6…) + the frozen λ176
    record (F1 leg-3) + the frozen λ182 record (F1(b) — the certified
    per-line site lists, THE kink-extent source).
  - census.py  sha cdf43bcbbe707bcb37830479dbbbd746b7d823d851108956073ecef8ae330c9c
    consumed importlib-direct THROUGH the pinned λ173 module (which
    itself asserts the census.py + λ157 sha pins at ITS load).
  - the λ173 module (l173_trained_glue.py)
    sha 279849a691b4ddaf2e0a8d53154d1fbf6fca32737709717d90de94a2cf436595
    consumed importlib-direct as the machinery substrate: the frozen
    rebuild path (census symbols), walk_cells_173, glue_cells_173
    (the GA1–GA8 census — the transcription source for the λ192
    restricted merge), make_ctx_173, pieces_of_cells,
    piece_of_derived, _edges_of, _shared_segment, cohort_tags,
    F1Divergence, + the λ115/λ135 pricing machinery re-exported by
    λ173 from the pinned λ157 module: build_structure, eval_S,
    make_queries, ops_reset/ops_snap, cnt_reset/cnt_snap, site_reset/
    site_snap, mean_frac, cfify/uncf/uncf_struct, struct_divergences,
    CF, _satisfies_plain, _on_boundary (the λ185 §5 precedent:
    importlib-direct, sha-pinned at load, import safety read
    first-hand).
  - the λ157 module sha 41ba22c0… (instruments via the λ173 module).

THE UNMARKED BODY (the λ182 executor line-for-line, re-stated):
  carries the frozen λ182 attribution machinery (attribute_pair: the
  shared-segment midpoint witnesses, the open-ray near-segment
  states, Δ_state/Δ_map, the DUPLICATE-UNIT precedence, the
  residual/combo classes, WITNESS-AMBIGUOUS the named exception) +
  the λ182 SITE STAGE (ghost_line_coverage — the per-line site
  enumeration + per-site Δ_state measurement + the per-line rollup)
  + the λ182 frame/cohort/aggregate skeleton; its output is
  byte-matched vs the frozen λ182 record (F1(b)) and its F1 legs
  (a)/(c)/(d) re-verified per net exactly as in the λ182 run.

THE FROZEN λ192 ADDITIONS (skeleton §3 pins 1–10, transcribed):
  - THE PRICE AXES DECLARED (pin 1): (a) bytes_region at the λ185
    member convention (16*3*(pieces_M + W_M) + 2^W_M + 8, pieces_M =
    the member's OWN cell count — re-derived at source first-hand
    this session); (b) the per-query (mul,add,cmp) op columns at
    record grade (the λ115 unit convention, the λ170 §11.7 rule).
    THE SC1 EXCLUSION STATED (λ185, ADJUDICATED): bytes_SC1 is
    LINE-SET-DETERMINED — the atlas keeps the stored line set
    IDENTICAL → bytes_SC1(atlas) == bytes_SC1(S′) BY CONSTRUCTION →
    the SC1 axis is EXCLUDED from the price declaration.
  - THE BASELINE (pin 2): S′ = build_structure over the λ173 fitted
    cells (the λ135 derived-form convention), priced at the λ115
    conventions; Q(net) regenerated identically (make_queries over
    the compiled cells) + the regenerated S′ per-query column
    BYTE-MATCHED vs results-l173.json perq_totals['Sp'] (F1(e)).
  - THE ATLAS (pin 3): same stored wall inventory; the fitted cells
    MERGED across residual-class equal-term adjacencies ONLY (the
    312 extent-free crossings) under the λ158/λ173 GA algorithm
    TRANSCRIBED VERBATIM + the class restriction (marked); GA5
    convexity checks (blocked merges recorded, never forced); GA6
    fixpoint gate in-class (a remaining valid in-class merge =
    F2-grade abort); new equal-term pairs across ANY other line
    NEVER merged, recorded (first-class datum).  The kink-extent
    segments stay cut (different terms — never merge candidates).
  - THE EXTENT-ANNOTATION ENCODING (pin 4): per annotated line ONE
    count slot + 2 rational slots per kink segment, 16 B per slot
    (the exp-018 per-rational convention; the count slot priced at
    the full 16 B, favoring REFUSED): 16*(1 + 2*n_kink(L)) B per
    line; cohort total 16*(79 + 2*137) = 5,648 B.  The byte-packed
    count variant co-reported as convention-data, never primary.
  - THE EXACTNESS REBUILD BATTERY (pin 5): (a) atlas evals ==
    net_eval on ALL of Q(net) (0 mismatches); (b) atlas values ==
    S′ values per query; (c) PIECES IDENTITY (same piece count AND
    same term multiset); (d) 0 HOLES: every one of the 137 kink
    sites' two cells in DISTINCT atlas cells; (e) GLUE-COV analog
    (unique cons-satisfying atlas cell, ties per the λ173 (d)
    convention); (f) the CF dual pass on the atlas's decision paths
    (ops == CNT agreement per query); (g) red/green (all atlas
    terms +1 on tb → mismatches == n_query).
  - THE CENSUS OP-ATTRIBUTION RULE (pin 6): the walk+glue
    CONSTRUCTION stages' ops (the λ173 SITE counters) attributed by
    the SEGMENT CLASS the ops serve.  WALK layer: per-stored-wall
    insertion ops via PREFIX RUNS of the pinned walk_cells_173
    (st["walls"] truncated to walls[0..k], k = 0..W; per-wall ops =
    the SITE-counter deltas — no code change to the pinned
    machinery; the W3-conversion delta rides the per-wall delta by
    THIS declared convention, stated in the record), attributed per
    wall to its class {residual-79, l1, other}; a residual wall's
    insertion ops then split by its site-class composition (kink vs
    eq site COUNT shares, exact Fractions; the on-box LENGTH share
    co-reported as convention-data).  GLUE layer: per-ADJACENT-pair
    enumeration ops (the pinned module's own _shared_segment,
    measured with the λ115 SITE counters) attributed to the pair's
    class {residual-eq, residual-kink, l1-eq, l1-kink,
    other-eq, other-kink}; the merge-machinery remainder (glue_site
    total − the measured enumeration ops) attributed by the merge
    records' class count-shares (exact Fractions).  HEADLINE: the
    eq-term/Δ∅ (subdivision-only) share vs the kink-extent share of
    the walk+glue total (mul+add+cmp; the walk's div counter
    co-reported separately, never folded, never hidden).
  - THE 84.32% GHOST-WALL DATUM (pin 7) restated with its riders
    ONLY at the report layer (§0 of the skeleton read first-hand).
  - THE DENOMINATOR RESOLUTION (pin 8/§2.1): per-net price table
    denominator = the 24-net trained cohort; the frozen numerator 20
    held; the STRUCTURAL CAP 19 stated (the adjudicated 5-net
    zero-line complement: no residual line → no annotation, no
    merge candidate → price EQUAL, never strictly smaller); the
    literal 20-of-28 reading co-reported as N/A-on-this-cohort.
  - THE REFUSED-CLAUSE LEVELS (pin 9/§2.2): per-net AND
    cohort-aggregate readings, exact integer arithmetic, both
    co-reported; ops vs bytes declared NOT commensurable at L0 (the
    op-axis savings co-reported as its own datum, never traded
    against bytes).
  - THE ENUMERATION BOUND (pin 10): per net <= 2 structure builds
    (S′ + atlas) + <= (W+1) walk prefix runs + the pair-enumeration
    op measurements + the atlas merge fixpoint (GA6-bounded) + <=
    ~1,314 queries x <= 6 evaluation passes + the census arithmetic.
    NO SEARCH ANYWHERE.

EXACTNESS: exact Fractions in every decision path; floats ONLY in
the quarantined training/drift step (census train_mlp +
rationalize + max_drift) + timing records (F2).  No 2^W
enumeration anywhere (ENUM_GUARD recorded; the walk is
incremental; cells_of never called by the λ192 additions).

HYGIENE: single process per stage, nice 19 (set by the λ173 module
import), __main__-guarded; results written with a single json.dump;
probe_pair87.py / l78-fg-p1-verify2.py / l78-fg-p1-verify.py NEVER
imported (asserted at run end); exp-045 (PID 55101) never touched;
every other lane's files never opened (the closed λ175/λ176/λ182
substrate records + modules are this lane's declared substrate,
read-only; audits/lambda195-*/ — the W14-F lane, closed per the
ledger tail — never opened by this lane regardless).

Usage:
  l192_ghost_atlas.py smoke TAG  (bring-up; output to $TMPDIR)
  l192_ghost_atlas.py run [OUT]  (the registered 24-net cohort)
  l192_ghost_atlas.py wrapper    (the machine wrapper verdict:
        compares the registered results-l192.json vs the
        separate-path wrapper re-run record, never touching the
        registered file)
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
# ---- λ192 MARKED ADDITION: the byte-copy source (the pinned λ182
# executor, sha-asserted below) + the frozen λ182 record (the F1(b)
# byte-match target — the certified per-line site lists, THE
# kink-extent source of this lane's annotations).
L182PATH = os.path.join(ROOT, "audits", "lambda182-ghost-line-coverage",
                        "l182_ghost_line_coverage.py")
L182RESULTS = os.path.join(ROOT, "audits", "lambda182-ghost-line-coverage",
                           "results-l182.json")
SHA_L182_ORIG = ("84b2044fc52d558cfa0c2af3ed08b55f606e36ab72f2"
                 "7306dee3564a331431e5")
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
# λ192 MARKED ADDITION: the byte-copy source pin (the λ182 module on
# disk must be exactly the registered executor this file copies).
assert _sha256(L182PATH) == SHA_L182_ORIG, \
    "L0 PIN: the byte-copied λ182 module drifted"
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
# ---- λ192 MARKED ADDITION: the λ115/λ135 pricing machinery
# re-exported by the pinned λ173 module from the pinned λ157 module
# (the λ185 §5 precedent: importlib-direct, sha-pinned at load; NO
# re-implementation of any pinned arithmetic anywhere below).
build_structure = L173.build_structure
eval_S = L173.eval_S
make_queries = L173.make_queries
ops_reset = L173.ops_reset
ops_snap = L173.ops_snap
cnt_reset = L173.cnt_reset
cnt_snap = L173.cnt_snap
site_reset = L173.site_reset
site_snap = L173.site_snap
SITE = L173.SITE
mean_frac = L173.mean_frac
cfify = L173.cfify
uncf = L173.uncf
uncf_struct = L173.uncf_struct
struct_divergences = L173.struct_divergences
CF = L173.CF
CNT = L173.CNT
_shared_segment = L173._shared_segment
_satisfies_plain = L173._satisfies_plain
_on_boundary = L173._on_boundary
_lt = L173._lt
_satisfies = L173._satisfies
_area2 = L173._area2
_ckeys_of = L173._ckeys_of
_pair_record_173 = L173._pair_record_173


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
# λ192 MARKED ADDITION — THE EXTENT-SCOPED ATLAS (skeleton §1 + §3
# pins 1–10): the restricted merge (the λ173 GA machinery consumed by
# TRANSCRIPTION with the class restriction marked), the SUBDIVISION-
# OVERHEAD op-attribution census, and the pricing battery.
# =====================================================================
_OPSK = ("mul", "add", "cmp", "div")
_OPSK3 = ("mul", "add", "cmp")
WALK_CLASSES = ("residual_eq", "residual_kink", "residual_exc",
                "l1", "other")
PAIR_CLASSES = ("residual_eq", "residual_kink", "l1_eq", "l1_kink",
                "other_eq", "other_kink")


def _fops():
    return {k: F(0) for k in _OPSK}


def _sops(d):
    return {k: str(d[k]) for k in _OPSK}


def atlas_glue(cells, ctx, residual_keys):
    """λ192 MARKED ADDITION — THE RESTRICTED MERGE (skeleton §3 pin 3).

    The λ173 glue_cells_173 GA1–GA8 machinery TRANSCRIBED VERBATIM
    (the λ173 precedent: its own GA was itself consumed by
    transcription from λ158, every convention carried) with ONE
    declared restriction, marked at BOTH candidate checks: a merge
    candidate is admitted ONLY when the shared line's canonical key
    is one of this net's certified residual-wall keys (the 79-line
    cohort class); every other equal-term adjacency (l1 walls,
    non-79 form walls) is NEVER merged and is recorded as the
    out-of-class datum (skeleton §3 pin 3's first-class datum).  The
    kink-extent segments stay cut by construction (unequal terms
    never reach _try_merge).  Returns (atlas_cells, record).
    """
    n_walls = ctx["n_walls"]
    wall_keys = ctx["wall_keys"]
    box_keys = ctx["box_keys"]
    key2walls = ctx["key2walls"]

    site_reset()

    # ---- GA1 + GA2: polygons, edge tables, per-entry canonical keys
    live = []

    def _build(c, members):
        d = {"cons": c["cons"], "combo": c["combo"],
             "term": c["term"], "members": members}
        if "poly" in c:
            d["poly"] = c["poly"]
        else:
            d["poly"] = cell_vertices(d)
        d["edges"] = _edges_of(d)
        d["ckeys"] = _ckeys_of(d)
        return d

    for i, c in enumerate(cells):
        live.append(_build(c, (i,)))
    # structural layout asserts (uncounted data ==)
    for d in live:
        assert len(d["cons"]) == n_walls + 4, "cons layout"
        assert d["ckeys"][:n_walls] == wall_keys, "cons wall layout"
        assert d["ckeys"][n_walls:] == box_keys, "cons box layout"
    # ---- GA8 census on the ORIGINAL subdivision (+ per-line stats)
    census = {"n_adj_pairs": 0, "n_equalterm_pairs": 0,
              "equalterm_pairs": [], "n_merge_attempts": 0,
              "n_merges_done": 0, "n_merges_blocked_nonconvex": 0,
              "merge_records": [], "line_stats": {}}
    # λ192 MARKED ADDITION (inside the transcription): the original
    # adjacency list (i, j, wall, term_eq) — the out-of-class datum's
    # "new pair" baseline + the initial class counts.
    all_adj = []
    for i in range(len(live)):
        for j in range(i + 1, len(live)):
            ka = _shared_segment(live[i]["edges"], live[j]["edges"])
            if ka is None:
                continue
            census["n_adj_pairs"] += 1
            st = census["line_stats"].setdefault(
                ka, {"wall": key2walls[ka][0], "adjacent_pairs": 0,
                     "equalterm_pairs": 0, "kink_live_pairs": 0})
            st["adjacent_pairs"] += 1
            teq = (live[i]["term"] == live[j]["term"])   # uncounted data
            all_adj.append((i, j, key2walls[ka][0], teq))
            if teq:
                census["n_equalterm_pairs"] += 1
                st["equalterm_pairs"] += 1
                rec = _pair_record_173(ka, key2walls)
                rec["cells"] = [i, j]
                census["equalterm_pairs"].append(rec)
            else:
                st["kink_live_pairs"] += 1

    # ---- GA5 the merge (validity: containment + twice-area equality)
    # [the λ158 dated bring-up note carried VERBATIM: the candidate :=
    # the COMMON off-line entries, in the stored (canonical
    # wall-then-box) order; for original-cell pairs this is IDENTICAL
    # to the frozen text; the two impossibility facts are asserted.]
    def _try_merge(A, B, ka):
        assert ka in key2walls, "GA3: shared line carries no wall"
        assert ka not in box_keys, \
            "shared line is a box line (impossible)"
        assert A["term"] == B["term"], "F3-i: unequal-term merge"
        entA = list(zip(A["cons"], A["ckeys"]))
        entB = list(zip(B["cons"], B["ckeys"]))
        assert A["ckeys"][-4:] == box_keys, "GA5: A box tail"
        assert B["ckeys"][-4:] == box_keys, "GA5: B box tail"
        bbyk = {}
        for (e, k) in entB:
            bbyk.setdefault(k, []).append(e)
        for (e, k) in entA:
            if k == ka:
                continue
            for e2 in bbyk.get(k, ()):
                assert e == e2, \
                    "adjacent cells disagree off the shared line"
        setB = set(entB)
        cand = [e for (e, k) in entA if k != ka and (e, k) in setB]
        # F3-iii: every dropped entry is on the shared line or a WALL
        # line spanned by the union; a dropped BOX entry aborts
        setA = set(entA)
        for (e, k) in entA:
            if k != ka and (e, k) not in setB:
                assert k not in box_keys, "F3-iii: dropped box entry"
        for (e, k) in entB:
            if k != ka and (e, k) not in setA:
                assert k not in box_keys, "F3-iii: dropped box entry"
        candcell = {"cons": cand, "term": A["term"]}
        candcell["poly"] = cell_vertices(candcell)
        # (i) A ∪ B ⊆ candidate
        for v in A["poly"] + B["poly"]:
            if not _satisfies(cand, v):
                return None
        # (ii) area equality (A, B interior-disjoint)
        aA = _area2(A["poly"])
        aB = _area2(B["poly"])
        SITE["add"] += 1
        if _area2(candcell["poly"]) != aA + aB:          # uncounted !=
            return None
        candcell["combo"] = tuple(sorted(A["members"] + B["members"]))
        candcell["members"] = A["members"] + B["members"]
        return candcell

    def _finalize(M):
        M["edges"] = _edges_of(M)
        M["ckeys"] = _ckeys_of(M)
        return M

    # ---- GA6 the deterministic loop
    changed = True
    while changed:
        changed = False
        i = 0
        while i < len(live):
            j = i + 1
            while j < len(live):
                A = live[i]
                B = live[j]
                ka = _shared_segment(A["edges"], B["edges"])
                if ka is None or A["term"] != B["term"]:
                    j += 1
                    continue
                # λ192 MARKED ADDITION — THE CLASS RESTRICTION
                # (skeleton §3 pin 3): admit ONLY the certified
                # residual-wall lines; every other equal-term
                # adjacency is NEVER a merge candidate.
                if ka not in residual_keys:
                    j += 1
                    continue
                census["n_merge_attempts"] += 1
                M = _try_merge(A, B, ka)
                rec = _pair_record_173(ka, key2walls)
                if M is None:
                    census["n_merges_blocked_nonconvex"] += 1
                    rec["blocked"] = True
                    rec["members"] = list(A["members"] + B["members"])
                    census["merge_records"].append(rec)
                    j += 1
                    continue
                census["n_merges_done"] += 1
                rec["blocked"] = False
                rec["members"] = list(M["members"])
                census["merge_records"].append(rec)
                live[i] = _finalize(M)
                del live[j]
                changed = True
            i += 1
    # ---- GLUE-FP fixpoint gate: no valid IN-CLASS merge remains
    # (λ192: the gate is RESTRICTED to the declared candidate class —
    # the out-of-class equal-term adjacencies are the recorded datum
    # below, never merge candidates; a remaining valid in-class merge
    # is the F2-grade abort, per the skeleton §3 pin 3).
    for i in range(len(live)):
        for j in range(i + 1, len(live)):
            A = live[i]
            B = live[j]
            ka = _shared_segment(A["edges"], B["edges"])
            if ka is None or A["term"] != B["term"]:
                continue
            # λ192 MARKED ADDITION — the class restriction (gate leg)
            if ka not in residual_keys:
                continue
            census["n_merge_attempts"] += 1
            M = _try_merge(A, B, ka)
            assert M is None, \
                "ATLAS-FP violated: a valid in-class merge remains"
    census["n_glued_cells"] = len(live)
    site = site_snap()
    # λ192 MARKED ADDITION — the final-subdivision scans (skeleton
    # §3 pin 3's first-class datum): out-of-class equal-term
    # adjacencies (NEVER merged; "new" := no original-members pair of
    # the two atlas cells was adjacent in the original subdivision)
    # + the remaining in-class equal-term adjacencies (the blocked
    # residue; the gate asserted no valid merge remains among them).
    orig_adj = {(a, b) for (a, b, _, _) in all_adj}
    final_outclass_eq = 0
    final_outclass_eq_new = 0
    final_inclass_eq = 0
    new_witnesses = []
    for i in range(len(live)):
        for j in range(i + 1, len(live)):
            ka = _shared_segment(live[i]["edges"], live[j]["edges"])
            if ka is None:
                continue
            if live[i]["term"] != live[j]["term"]:
                continue
            if ka in residual_keys:
                final_inclass_eq += 1
                continue
            final_outclass_eq += 1
            members = live[i]["members"] + live[j]["members"]
            was_orig = any(
                (a, b) in orig_adj
                for a in live[i]["members"]
                for b in live[j]["members"])
            if not was_orig:
                final_outclass_eq_new += 1
                if len(new_witnesses) < 8:
                    new_witnesses.append(
                        {"cells": [i, j], "wall": key2walls[ka][0],
                         "members": [list(live[i]["members"]),
                                     list(live[j]["members"])],
                         "term": [str(live[i]["term"][0][0]),
                                  str(live[i]["term"][0][1]),
                                  str(live[i]["term"][1])]})
    atlas_cells = [{"cons": d["cons"], "combo": d["combo"],
                    "term": d["term"], "poly": d["poly"],
                    "members": d["members"]} for d in live]
    res_walls_idx = residual_walls_set_of(residual_keys, ctx)
    n_init_in = sum(1 for (_, _, w, teq) in all_adj
                    if teq and w in res_walls_idx)
    n_init_out = sum(1 for (_, _, w, teq) in all_adj
                     if teq and w not in res_walls_idx)
    record = {
        "n_original_cells": len(cells),
        "n_atlas_cells": len(live),
        "n_merge_attempts": census["n_merge_attempts"],
        "n_merges_done": census["n_merges_done"],
        "n_merges_blocked": census["n_merges_blocked_nonconvex"],
        "merge_records": [{"wall": r["walls"][0], "blocked": r["blocked"]}
                          for r in census["merge_records"]],
        "n_initial_inclass_eq": n_init_in,
        "n_initial_outclass_eq": n_init_out,
        "n_final_outclass_eq": final_outclass_eq,
        "n_final_outclass_eq_new": final_outclass_eq_new,
        "final_outclass_new_witnesses": new_witnesses,
        "n_final_inclass_eq_blocked_residue": final_inclass_eq,
        "n_original_adjacent_pairs": census["n_adj_pairs"],
        "atlas_merge_site": site,
    }
    return atlas_cells, record


def residual_walls_set_of(residual_keys, ctx):
    """λ192 MARKED ADDITION: the residual WALL INDICES of this net
    (the keys' key2walls preimages — each key carries exactly one
    stored wall, asserted by make_ctx_173)."""
    out = set()
    for ka in residual_keys:
        out.add(ctx["key2walls"][ka][0])
    return out


def atlas_census_walk(walls, M, box, wall_cls, lines_by_wall):
    """λ192 MARKED ADDITION — the census WALK layer (skeleton §3 pin
    6): per-stored-wall insertion op counts via PREFIX RUNS of the
    pinned walk_cells_173 (st["walls"] truncated to walls[0..k],
    k = 0..W; per-wall ops = the SITE-counter deltas — no code change
    to the pinned machinery, the same function re-invoked on prefix
    inputs).  RIDER (declared, frozen): the walk's final W3
    canonical-cons conversion is site-counted INSIDE walk_cells_173,
    so its per-k delta rides the per-wall delta — this is the frozen
    convention's own reading (the skeleton's exact wording), stated
    here and in the record, never re-derived post-hoc.  A residual
    wall's ops are split by its site-class composition: kink vs eq
    site COUNT shares (exact Fractions — the declared primary); the
    on-box LENGTH share is co-reported as convention-data."""
    W = len(walls)
    prefix = []
    for k in range(W + 1):
        st_pre = {"walls": list(walls[:k]), "M": M}
        L173.site_reset()
        walk_cells_173(st_pre, box)
        prefix.append(L173.site_snap())
    per_wall = [{kk: prefix[w + 1][kk] - prefix[w][kk] for kk in _OPSK}
                for w in range(W)]
    count_share = {c: _fops() for c in WALK_CLASSES}
    len_share = {c: _fops() for c in WALK_CLASSES}
    per_wall_rows = []
    for w, d in enumerate(per_wall):
        c = wall_cls[w]
        row = {"wall": w, "class": c,
               "ops": {kk: d[kk] for kk in _OPSK}}
        if c == "residual":
            L = lines_by_wall[w]
            n_eq = 0
            n_kink = 0
            n_exc = 0
            len_eq = F(0)
            len_kink = F(0)
            len_exc = F(0)
            for s in L["sites"]:
                lo = F(s["seg"][0])
                hi = F(s["seg"][1])
                if s.get("exception") is not None:
                    n_exc += 1
                    len_exc += hi - lo
                elif s["term_eq"] and s["n_switch"] == 0:
                    n_eq += 1
                    len_eq += hi - lo
                elif (not s["term_eq"]) and s["n_switch"] > 0:
                    n_kink += 1
                    len_kink += hi - lo
                else:
                    # an off-diagonal site (eq/Δ≠∅ or uneq/Δ∅) — the
                    # cohort diagonal says these are 0; counted as
                    # exceptions here, never silently dropped
                    n_exc += 1
                    len_exc += hi - lo
            n = len(L["sites"])
            assert n == n_eq + n_kink + n_exc, "site class split"
            f_eq = F(n_eq, n)
            f_kink = F(n_kink, n)
            f_exc = F(n_exc, n)
            for kk in _OPSK:
                count_share["residual_eq"][kk] += d[kk] * f_eq
                count_share["residual_kink"][kk] += d[kk] * f_kink
                count_share["residual_exc"][kk] += d[kk] * f_exc
            tlen = len_eq + len_kink + len_exc
            if tlen > 0:
                for kk in _OPSK:
                    len_share["residual_eq"][kk] += \
                        d[kk] * len_eq / tlen
                    len_share["residual_kink"][kk] += \
                        d[kk] * len_kink / tlen
                    len_share["residual_exc"][kk] += \
                        d[kk] * len_exc / tlen
            row["site_split"] = {"n_eq": n_eq, "n_kink": n_kink,
                                 "n_exc": n_exc,
                                 "f_eq": str(f_eq),
                                 "f_kink": str(f_kink),
                                 "len_eq": str(len_eq),
                                 "len_kink": str(len_kink),
                                 "len_exc": str(len_exc)}
        else:
            for kk in _OPSK:
                count_share[c][kk] += d[kk]
                len_share[c][kk] += d[kk]
        per_wall_rows.append(row)
    return {
        "per_wall": per_wall_rows,
        "prefix_total": {kk: prefix[W][kk] for kk in _OPSK},
        "count_share": {c: _sops(count_share[c])
                        for c in WALK_CLASSES},
        "len_share": {c: _sops(len_share[c]) for c in WALK_CLASSES},
    }


def atlas_census_glue(cells, ctx, gl_site, wall_cls, merge_records,
                      n_adj_expected):
    """λ192 MARKED ADDITION — the census GLUE layer (skeleton §3 pin
    6): per-ADJACENT-pair enumeration ops (the pinned module's own
    _shared_segment, measured per adjacent pair with the λ115 SITE
    counters) attributed to the pair's class; + the merge-machinery
    remainder (glue_site total − the measured enumeration ops)
    attributed by the λ173 FULL-GA merge records' class count-shares
    (exact Fractions).  The original adjacency is re-derived here and
    cross-checked against the λ173 census column (two independent
    reads of the same subdivision)."""
    key2walls = ctx["key2walls"]
    n = len(cells)
    edges = []
    for i in range(n):
        poly = cell_vertices({"cons": cells[i]["cons"]})
        edges.append(_edges_of({"cons": cells[i]["cons"],
                                "poly": poly}))
    enum_ops = {c: _fops() for c in PAIR_CLASSES}
    n_adj = 0
    adj_pairs = []
    for i in range(n):
        for j in range(i + 1, n):
            b = L173.site_snap()
            ka = _shared_segment(edges[i], edges[j])
            a = L173.site_snap()
            if ka is None:
                continue
            n_adj += 1
            w = key2walls[ka][0]
            teq = cells[i]["term"] == cells[j]["term"]
            adj_pairs.append((i, j, w, teq))
            cls = wall_cls[w] + ("_eq" if teq else "_kink")
            for kk in _OPSK:
                enum_ops[cls][kk] += a[kk] - b[kk]
    assert n_adj == n_adj_expected, \
        "glue census adjacency != the λ173 census n_adj_pairs"
    sum_enum = {kk: sum(enum_ops[c][kk] for c in PAIR_CLASSES)
                for kk in _OPSK}
    remainder = {kk: gl_site[kk] - sum_enum[kk] for kk in _OPSK}
    assert all(remainder[kk] >= 0 for kk in _OPSK), \
        "enumeration ops exceed the glue_site total (convention defect)"
    mrec_cls = {"residual": 0, "l1": 0, "other": 0}
    for mr in merge_records:
        # the λ173 record idiom (its own erratum 3): "walls" IS the
        # wall-index list, exactly one entry, asserted.
        assert len(mr["walls"]) == 1
        mrec_cls[wall_cls[mr["walls"][0]]] += 1
    tot_mrec = sum(mrec_cls.values())
    rem_to_pair = {"residual": "residual_eq", "l1": "l1_eq",
                   "other": "other_eq"}
    rem_attr = {c: _fops() for c in PAIR_CLASSES}
    if tot_mrec > 0:
        for base, target in rem_to_pair.items():
            share = F(mrec_cls[base], tot_mrec)
            for kk in _OPSK:
                rem_attr[target][kk] += remainder[kk] * share
    class_totals = {c: {kk: (enum_ops[c][kk] + rem_attr[c][kk])
                        for kk in _OPSK} for c in PAIR_CLASSES}
    return {
        "n_adjacent_pairs_measured": n_adj,
        "enum_ops": {c: _sops(enum_ops[c]) for c in PAIR_CLASSES},
        "sum_enum": {kk: sum_enum[kk] for kk in _OPSK},
        "remainder": {kk: remainder[kk] for kk in _OPSK},
        "remainder_attr": {c: _sops(rem_attr[c])
                           for c in PAIR_CLASSES},
        "class_totals": {c: _sops(class_totals[c])
                         for c in PAIR_CLASSES},
        "class_totals_exact": class_totals,
        "merge_record_class_counts": {k: mrec_cls[k]
                                      for k in mrec_cls},
    }


def atlas_pricing(net, walls, M, cells_c, box, ctx, fitted, cens,
                  wall_kinds, residual_walls, cov, l173_rec, gl_site,
                  n_residual_pairs, tag):
    """λ192 MARKED ADDITION — THE ATLAS STAGE (skeleton §1, §3 pins
    1–5, §4 F1(e)/F3): the annotations, the restricted merge, the
    pricing battery (a)–(g), the byte/op arithmetic, the census.
    Raises F1Divergence (the F1(e)/F3 KILLs) per its own contracts;
    AssertionErrors propagate to the caller's F3 wrap.  Returns
    (stage_sec, record) with plain JSON-native data."""
    t0 = time.perf_counter()
    W = len(walls)
    wall_keys = ctx["wall_keys"]
    residual_set = set(residual_walls)
    residual_keys = {wall_keys[w] for w in residual_walls}
    lines_by_wall = {L["wall"]: L for L in cov["lines"]}
    # the wall classes (the census attribution): residual-79 / l1 /
    # other-form (the λ176 perfect class × wall_kind separation:
    # residual walls are form-kind walls hosting residual pairs)
    wall_cls = {}
    for w in range(W):
        if w in residual_set:
            wall_cls[w] = "residual"
        elif wall_kinds[str(w)] == "l1":
            wall_cls[w] = "l1"
        else:
            wall_cls[w] = "other"

    # ---- the annotations (pin 4): per residual line its certified
    # kink-extent (the Δ_state ≠ ∅ sites — the λ182 kink-site
    # segments, byte-matched above at F1(b)), priced 16·(1 + 2·n_kink)
    # B (the exp-018 per-rational convention; the count slot at the
    # full 16 B, favoring REFUSED).
    ann_per_line = []
    ann_bytes_total = 0
    n_kink_sites_net = 0
    for L in cov["lines"]:
        n_kink = sum(1 for s in L["sites"]
                     if s.get("exception") is None
                     and s["n_switch"] > 0)
        ann_bytes = 16 * (1 + 2 * n_kink)
        ann_bytes_total += ann_bytes
        n_kink_sites_net += n_kink
        ann_per_line.append({"wall": L["wall"], "n_kink": n_kink,
                             "ann_bytes": ann_bytes})
    ann_bytes_packed = (2 * len(ann_per_line)
                        + 32 * n_kink_sites_net)

    # ---- the restricted merge (pin 3)
    atlas_cells, merge_rec = atlas_glue(fitted, ctx, residual_keys)
    # cross-check: the initial in-class candidate count == the net's
    # residual-pair count == the site census's eq-term site count on
    # the residual walls (three independent reads of one datum)
    n_eq_sites = sum(L["n_eqterm_sites"] for L in cov["lines"])
    if not (merge_rec["n_initial_inclass_eq"] == n_residual_pairs
            == n_eq_sites):
        raise F1Divergence(
            tag, "atlas_initial_candidates",
            f"in-class initial {merge_rec['n_initial_inclass_eq']} "
            f"!= residual pairs {n_residual_pairs} != eq sites "
            f"{n_eq_sites}")

    # ---- Q regeneration + F1(e) leg 1 (the frame-equivalence control)
    Q, qmeta = make_queries(cells_c, M)
    if qmeta != l173_rec["q_counts"]:
        raise F1Divergence(tag, "q_counts",
                            f"regenerated {qmeta} != frozen "
                            f"{l173_rec['q_counts']}")
    if len(Q) != l173_rec["n_query"]:
        raise F1Divergence(tag, "n_query",
                           f"regenerated {len(Q)} != frozen "
                           f"{l173_rec['n_query']}")
    n_query = len(Q)

    # ---- the baseline structure + the per-query S′ op column;
    # F1(e) leg 2: BYTE-MATCH vs results-l173.json perq_totals['Sp']
    Sp = build_structure(
        [{"cons": c["cons"], "combo": c["combo"], "term": c["term"]}
         for c in fitted], M)
    zero = F(0)
    col_Sp = []
    vals_Sp = []
    for (x1, x2) in Q:
        ops_reset()
        v, _, _ = eval_S(Sp, x1, x2, zero)
        (m_, a_, c_) = ops_snap()
        col_Sp.append(m_ + a_ + c_)
        vals_Sp.append(v)
    if col_Sp != l173_rec["perq_totals"]["Sp"]:
        first = next((qi for qi in range(n_query)
                      if col_Sp[qi]
                      != l173_rec["perq_totals"]["Sp"][qi]), None)
        raise F1Divergence(
            tag, "perq_totals_Sp",
            f"the regenerated S′ per-query op column diverged from "
            f"the λ173 record (first index {first}: "
            f"{col_Sp[first] if first is not None else None} vs "
            f"{l173_rec['perq_totals']['Sp'][first]
              if first is not None else None})")

    # ---- the atlas structure + the per-query battery (pin 5)
    SA = build_structure(
        [{"cons": c["cons"], "combo": c["combo"], "term": c["term"]}
         for c in atlas_cells], M)
    col_A = []
    vals_A = []
    located = []
    net_vals = []
    perq_census = {"strict": 0, "equal": 0, "greater": 0}
    mism_a = 0
    mism_b = 0
    for qi, (x1, x2) in enumerate(Q):
        ops_reset()
        v, _, ci_ = eval_S(SA, x1, x2, zero)
        (m_, a_, c_) = ops_snap()
        t_ = m_ + a_ + c_
        col_A.append(t_)
        vals_A.append(v)
        located.append(ci_)
        f_net = R.net_eval(net, (x1, x2))
        net_vals.append(f_net)
        if v != f_net:
            mism_a += 1                     # (a) the partition function
        if v != vals_Sp[qi]:
            mism_b += 1                     # (b) refinement consistency
        if t_ < col_Sp[qi]:
            perq_census["strict"] += 1
        elif t_ == col_Sp[qi]:
            perq_census["equal"] += 1
        else:
            perq_census["greater"] += 1
    if mism_a:
        raise F1Divergence(
            tag, "atlas_battery_a",
            f"atlas eval != net_eval on {mism_a} of {n_query} queries")
    if mism_b:
        raise F1Divergence(
            tag, "atlas_battery_b",
            f"atlas values != S′ values on {mism_b} of {n_query}")

    # the per-net op price (the λ115 per-net convention: the exact
    # MEAN over Q(net) of the per-query totals)
    mean_Sp = mean_frac(col_Sp)
    mean_A = mean_frac(col_A)
    strictly_smaller_op = mean_A < mean_Sp
    op_savings_units = (mean_Sp - mean_A) * n_query

    # ---- (c) PIECES IDENTITY (the partition-function rebuild)
    fitted_lite = [{"cons": c["cons"], "combo": c["combo"],
                    "term": c["term"]} for c in fitted]
    atlas_lite = [{"cons": c["cons"], "combo": c["combo"],
                   "term": c["term"]} for c in atlas_cells]
    (_, terms_sp, n_pieces_sp) = pieces_of_cells(fitted_lite)
    (_, terms_a, n_pieces_a) = pieces_of_cells(atlas_lite)
    ms_sp = sorted([str(t[0][0]) + ";" + str(t[0][1]) + ";"
                    + str(t[1]) for t in terms_sp])
    ms_a = sorted([str(t[0][0]) + ";" + str(t[0][1]) + ";"
                   + str(t[1]) for t in terms_a])
    if not (n_pieces_sp == n_pieces_a and ms_sp == ms_a):
        raise F1Divergence(
            tag, "atlas_battery_c",
            f"pieces identity broken: {n_pieces_sp} vs {n_pieces_a} "
            f"pieces; term multiset equal "
            f"{ms_sp == ms_a}")

    # ---- (d) 0 HOLES: every kink site's two cells in DISTINCT atlas
    # cells (every one of the 137 kink boundaries preserved in
    # storage, per site; verified per site, never assumed)
    fmap = {}
    for ai, c in enumerate(atlas_cells):
        for m in c["members"]:
            fmap[m] = ai
    holes = 0
    n_kink_checked = 0
    hole_witness = None
    for L in cov["lines"]:
        for s in L["sites"]:
            if s.get("exception") is not None:
                continue
            if s["n_switch"] > 0:
                n_kink_checked += 1
                (i, j) = s["cells"]
                if fmap[i] == fmap[j]:
                    holes += 1
                    if hole_witness is None:
                        hole_witness = {"wall": L["wall"],
                                        "site": s}
    if holes:
        raise F1Divergence(
            tag, "atlas_battery_d",
            f"{holes} kink-site holes (first witness "
            f"{hole_witness})")

    # ---- (e) GLUE-COV analog (ties per the λ173 (d) convention)
    cov_bad = 0
    cov_ties = 0
    for qi, (x1, x2) in enumerate(Q):
        hits = [ci for ci, c in enumerate(SA["cells"])
                if _satisfies_plain(c["cons"], (x1, x2))]
        if located[qi] not in hits:
            cov_bad += 1
        elif len(hits) > 1:
            n_int = sum(1 for ci in hits
                        if not _on_boundary(SA["cells"][ci],
                                            (x1, x2)))
            if n_int > 1:
                cov_bad += 1
            else:
                cov_ties += 1
    if cov_bad:
        raise F1Divergence(
            tag, "atlas_battery_e",
            f"GLUE-COV violations on {cov_bad} queries")

    # ---- (f) the CF dual pass on the atlas's decision paths
    cf_zero = CF(0)
    cnt_reset()
    SA_cf = build_structure(
        [{"cons": cfify(c["cons"]), "combo": c["combo"],
          "term": cfify(c["term"])} for c in atlas_cells], CF(M))
    dual_bad = 0
    dual_val_bad = 0
    for qi, (x1, x2) in enumerate(Q):
        cnt_reset()
        ops_reset()
        val, _, _ = eval_S(SA_cf, CF(x1), CF(x2), cf_zero)
        if ops_snap() != (CNT["mul"], CNT["add"], CNT["cmp"]):
            dual_bad += 1
        if uncf(val) != vals_A[qi]:
            dual_val_bad += 1
    if dual_bad or dual_val_bad:
        raise F1Divergence(
            tag, "atlas_battery_f",
            f"CF dual: ops/CNT disagreement {dual_bad}, value drift "
            f"{dual_val_bad}")
    div_cf = struct_divergences(uncf_struct(SA_cf), SA)
    assert not div_cf, f"PI (f): plain vs CF divergence (atlas)"

    # ---- (g) red/green: all atlas terms perturbed (+1 on tb)
    red_cells = [{"cons": c["cons"], "combo": c["combo"],
                  "term": ((c["term"][0][0], c["term"][0][1]),
                           c["term"][1] + 1)}
                 for c in atlas_cells]
    struct_red = dict(SA)
    struct_red["cells"] = red_cells
    mism_red = 0
    for qi, (x1, x2) in enumerate(Q):
        ops_reset()
        sv, _, _ = eval_S(struct_red, x1, x2, zero)
        if sv != net_vals[qi]:
            mism_red += 1
    if mism_red != n_query:
        raise F1Divergence(
            tag, "atlas_battery_g",
            f"red/green corruption detected on only {mism_red} of "
            f"{n_query} queries (RUN-INVALID)")

    # ---- the byte axis (pins 1a + 4): bytes_region at the λ185
    # member convention, pieces_M = the member's OWN cell count; W
    # identical (the atlas keeps the stored line set identical — the
    # SC1-invariance pin).  The all-in price carries the annotation
    # bytes (the annotations are part of the stored object); the
    # structure-only reading co-reported; the λ115 record-column
    # reading co-reported as convention-data (pieces are partition-
    # function-determined — the (c) identity makes its savings 0 BY
    # CONSTRUCTION).
    n_fitted_cells = len(fitted)
    n_atlas = len(atlas_cells)
    bytes_region_Sp = 16 * 3 * (n_fitted_cells + W) + 2 ** W + 8
    bytes_region_atlas = 16 * 3 * (n_atlas + W) + 2 ** W + 8
    savings_struct = bytes_region_Sp - bytes_region_atlas
    bytes_atlas_all_in = bytes_region_atlas + ann_bytes_total
    rec = {
        "n_walls": W,
        "n_residual_walls": len(residual_walls),
        "n_fitted_cells": n_fitted_cells,
        "n_atlas_cells": n_atlas,
        "n_glued_cells_l173_context": l173_rec["n_glued_cells"],
        "n_kink_sites": n_kink_sites_net,
        "annotations": {
            "encoding": ("16 B per slot; per line 16*(1+2*n_kink); "
                         "the count slot at the full 16 B (favoring "
                         "REFUSED); the extents themselves are the "
                         "byte-matched ghost_coverage.lines' kink "
                         "site segments (F1(b))"),
            "per_line": ann_per_line,
            "ann_bytes_total": ann_bytes_total,
            "ann_bytes_packed_variant_convention_data":
                ann_bytes_packed,
        },
        "merge": merge_rec,
        "byte_axis": {
            "bytes_region_Sp": bytes_region_Sp,
            "bytes_region_atlas": bytes_region_atlas,
            "savings_struct": savings_struct,
            "bytes_atlas_all_in": bytes_atlas_all_in,
            "strictly_smaller_all_in":
                bytes_atlas_all_in < bytes_region_Sp,
            "strictly_smaller_struct_only":
                bytes_region_atlas < bytes_region_Sp,
            "refused_cost_per_net_level_a":
                ann_bytes_total >= savings_struct,
            "l115_record_column_reading": {
                "note": ("pieces are partition-function-determined; "
                         "the (c) identity makes the atlas's pieces "
                         "== the baseline's pieces by construction → "
                         "savings exactly 0 under this reading "
                         "(convention-data, co-reported, never "
                         "primary)"),
                "savings": 0},
        },
        "op_axis": {
            "mean_Sp": str(mean_Sp),
            "mean_atlas": str(mean_A),
            "strictly_smaller": strictly_smaller_op,
            "op_savings_units_exact": str(op_savings_units),
            "perq_census": perq_census,
            "col_Sp": col_Sp,
            "col_atlas": col_A,
        },
        "exactness": {
            "mism_a": mism_a, "mism_b": mism_b, "holes": holes,
            "n_kink_sites_checked": n_kink_checked,
            "cov_bad": cov_bad, "cov_ties": cov_ties,
            "dual_bad": dual_bad, "dual_val_bad": dual_val_bad,
            "div_cf": div_cf, "red_fired": mism_red,
            "n_query": n_query,
            "pieces_identity": True,
            "n_pieces_fitted": n_pieces_sp,
            "n_pieces_atlas": n_pieces_a,
        },
    }

    # ---- the SUBDIVISION-OVERHEAD census (pin 6)
    walk_c = atlas_census_walk(walls, M, box, wall_cls, lines_by_wall)
    glue_c = atlas_census_glue(
        fitted, ctx, gl_site, wall_cls, cens["merge_records"],
        cens["n_adj_pairs"])
    rec["census"] = {"walk": walk_c, "glue": {
        k2: glue_c[k2] for k2 in glue_c if k2 != "class_totals_exact"}}
    # the per-net headline shares (exact Fractions; the aggregate sums
    # them): eq-term/Δ∅ (subdivision-only) vs kink-extent of the
    # walk+glue mul+add+cmp total; div co-reported, never folded
    tot3 = F(0)
    for c in WALK_CLASSES:
        tot3 += sum(F(walk_c["count_share"][c][kk]) for kk in _OPSK3)
    for c in PAIR_CLASSES:
        tot3 += sum(F(glue_c["class_totals"][c][kk]) for kk in _OPSK3)
    eq3 = (sum(F(walk_c["count_share"]["residual_eq"][kk])
               for kk in _OPSK3)
           + sum(F(glue_c["class_totals"]["residual_eq"][kk])
                 for kk in _OPSK3))
    kink3 = (sum(F(walk_c["count_share"]["residual_kink"][kk])
                 for kk in _OPSK3)
             + sum(F(glue_c["class_totals"]["residual_kink"][kk])
                   for kk in _OPSK3))
    div_total = (walk_c["prefix_total"]["div"]
                 + glue_c["remainder"]["div"]
                 + sum(int(F(glue_c["enum_ops"][c]["div"]))
                       for c in PAIR_CLASSES))
    rec["census"]["headline"] = {
        "walk_glue_mul_add_cmp_total_exact": str(tot3),
        "residual_eq_share_exact": (str(eq3 / tot3) if tot3
                                    else "0"),
        "residual_kink_share_exact": (str(kink3 / tot3) if tot3
                                      else "0"),
        "div_total_never_folded": div_total,
    }
    rec["census"]["walk"]["prefix_total_str"] = {
        kk: str(walk_c["prefix_total"][kk]) for kk in _OPSK}
    stage_sec = time.perf_counter() - t0
    return stage_sec, rec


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
    # λ192 MARKED ADDITION: the walk SITE snapshot (the census's walk
    # layer source; byte-matches the λ173 record — asserted below).
    rec["walk_site"] = L173.site_snap()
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
    # λ192 MARKED ADDITION: the construction-stage SITE columns
    # byte-match the λ173 record (the census's walk/glue layer
    # sources, re-verified first-hand at the machine record).
    assert rec["walk_site"] == l173_rec["walk_site"], \
        "walk_site diverged from the λ173 record"
    rec["glue_site"] = gl_site
    assert gl_site == l173_rec["glue_site"], \
        "glue_site diverged from the λ173 record"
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
    # λ192 MARKED ADDITION: the λ192 stage's substrate handles (the
    # pricing/census inputs — plain in-memory, NOT serialized).
    substrate.update({"M": M, "cells_c": cells_c, "box": box,
                      "ctx": ctx, "cens": cens,
                      "wall_kinds": wall_kinds})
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
    # ---- λ192 MARKED ADDITION — THE ATLAS ROLLUP + THE BARS READ
    # VERBATIM BOTH WAYS (skeleton §2.1–§2.2; exact integer/Fraction
    # arithmetic; all axes co-reported, never shopped; the bars are
    # read ONLY on the full 24-net cohort — a descoped cohort records,
    # never reads).
    atlas_nets = {t: r for t, r in ok.items() if "atlas" in r}
    full_atlas = (len(atlas_nets) == 24)
    if not full_atlas:
        agg["atlas"] = {
            "read": False,
            "reason": ("cohort descoped — the bars await the full "
                       "24-net cohort (the λ176/λ182 convention)"),
            "n_ok": len(ok), "n_atlas_nets": len(atlas_nets),
        }
        return agg
    # F2 at the cohort grade, BEFORE any bar read: the 2×2 diagonal
    # (312 Δ∅ / 137 Δ≠∅ / 0 exceptions) reproduced from THIS lane's
    # own site measurement; the 137 kink sites all checked, 0 holes.
    tt = {"eq_term_delta_empty": 0, "eq_term_delta_nonempty": 0,
          "uneq_term_delta_empty": 0, "uneq_term_delta_nonempty": 0,
          "exception_sites": 0}
    for r in atlas_nets.values():
        for k2, v2 in r["ghost_coverage"]["two_by_two"].items():
            tt[k2] = tt.get(k2, 0) + v2
    assert tt == {"eq_term_delta_empty": 312,
                  "eq_term_delta_nonempty": 0,
                  "uneq_term_delta_empty": 0,
                  "uneq_term_delta_nonempty": 137,
                  "exception_sites": 0}, \
        "the cohort 2×2 diagonal (312/0/0/137/0) not reproduced (F2)"
    kink_checked = sum(
        r["atlas"]["exactness"]["n_kink_sites_checked"]
        for r in atlas_nets.values())
    holes_total = sum(r["atlas"]["exactness"]["holes"]
                      for r in atlas_nets.values())
    assert kink_checked == 137 and holes_total == 0, \
        "the 137 kink sites not fully hole-checked"
    exactness_ok = all(
        r["atlas"]["exactness"]["mism_a"] == 0
        and r["atlas"]["exactness"]["mism_b"] == 0
        and r["atlas"]["exactness"]["holes"] == 0
        and r["atlas"]["exactness"]["cov_bad"] == 0
        and r["atlas"]["exactness"]["dual_bad"] == 0
        and r["atlas"]["exactness"]["dual_val_bad"] == 0
        and r["atlas"]["exactness"]["red_fired"]
        == r["atlas"]["exactness"]["n_query"]
        and r["atlas"]["exactness"]["pieces_identity"]
        for r in atlas_nets.values())
    # the per-net table (the graded-middle deliverable, all axes)
    table = []
    for t in sorted(atlas_nets):
        a = atlas_nets[t]["atlas"]
        table.append({
            "tag": t,
            "zero_line_net": a["n_residual_walls"] == 0,
            "n_walls": a["n_walls"],
            "n_residual_walls": a["n_residual_walls"],
            "n_fitted": a["n_fitted_cells"],
            "n_atlas": a["n_atlas_cells"],
            "merges_done": a["merge"]["n_merges_done"],
            "merges_blocked": a["merge"]["n_merges_blocked"],
            "n_kink_sites": a["n_kink_sites"],
            "ann_bytes": a["annotations"]["ann_bytes_total"],
            "bytes_Sp": a["byte_axis"]["bytes_region_Sp"],
            "bytes_atlas_struct":
                a["byte_axis"]["bytes_region_atlas"],
            "savings_struct": a["byte_axis"]["savings_struct"],
            "bytes_atlas_all_in": a["byte_axis"]["bytes_atlas_all_in"],
            "byte_allin_smaller":
                a["byte_axis"]["strictly_smaller_all_in"],
            "byte_struct_smaller":
                a["byte_axis"]["strictly_smaller_struct_only"],
            "refused_cost_level_a":
                a["byte_axis"]["refused_cost_per_net_level_a"],
            "mean_Sp": a["op_axis"]["mean_Sp"],
            "mean_atlas": a["op_axis"]["mean_atlas"],
            "op_smaller": a["op_axis"]["strictly_smaller"],
            "op_savings_units": a["op_axis"]["op_savings_units_exact"],
            "perq_census": a["op_axis"]["perq_census"],
        })
    byte_allin_count = sum(1 for row in table
                           if row["byte_allin_smaller"])
    byte_struct_count = sum(1 for row in table
                            if row["byte_struct_smaller"])
    op_count = sum(1 for row in table if row["op_smaller"])
    zero_line_nets = [row["tag"] for row in table
                      if row["zero_line_net"]]
    cap = 24 - len(zero_line_nets)
    ann_total = sum(row["ann_bytes"] for row in table)
    savings_total = sum(row["savings_struct"] for row in table)
    refused_cost_b = ann_total >= savings_total
    refused_a_count = sum(1 for row in table
                          if row["refused_cost_level_a"])
    op_savings_units_total = sum(
        F(row["op_savings_units"]) for row in table)
    # the census cohort tables (exact Fractions, summed from the
    # per-net record strings; div co-reported, never folded)
    walk_tot = {c: {kk: F(0) for kk in _OPSK}
                for c in WALK_CLASSES}
    glue_tot = {c: {kk: F(0) for kk in _OPSK}
                for c in PAIR_CLASSES}
    for r in atlas_nets.values():
        for c in WALK_CLASSES:
            for kk in _OPSK:
                walk_tot[c][kk] += F(
                    r["atlas"]["census"]["walk"]["count_share"]
                    [c][kk])
        for c in PAIR_CLASSES:
            for kk in _OPSK:
                glue_tot[c][kk] += F(
                    r["atlas"]["census"]["glue"]["class_totals"]
                    [c][kk])
    tot3 = F(0)
    for c in WALK_CLASSES:
        tot3 += sum(walk_tot[c][kk] for kk in _OPSK3)
    for c in PAIR_CLASSES:
        tot3 += sum(glue_tot[c][kk] for kk in _OPSK3)
    eq3 = (sum(walk_tot["residual_eq"][kk] for kk in _OPSK3)
           + sum(glue_tot["residual_eq"][kk] for kk in _OPSK3))
    kink3 = (sum(walk_tot["residual_kink"][kk] for kk in _OPSK3)
             + sum(glue_tot["residual_kink"][kk] for kk in _OPSK3))
    div_total = sum(
        r["atlas"]["census"]["walk"]["prefix_total"]["div"]
        for r in atlas_nets.values())
    pays_fires = ((byte_allin_count >= 20 or op_count >= 20)
                   and exactness_ok)
    refused_fires = refused_cost_b or (not exactness_ok)
    agg["atlas"] = {
        "read": True,
        "denominator_declared": 24,
        "numerator_required": 20,
        "structural_cap": {
            "max_strictly_smaller_nets": cap,
            "zero_line_nets": zero_line_nets,
            "note": ("only the nets hosting residual lines can be "
                     "strictly smaller (a zero-line net carries no "
                     "annotation and no merge candidate — its atlas "
                     "price EQUALS the baseline price); the frozen "
                     "numerator 20 exceeds the structural maximum "
                     f"{cap} — the PAYS net-count clause is "
                     "ARITHMETICALLY UNREACHABLE on the declared "
                     "denominator (skeleton §2.1, recorded at L0, "
                     "never a bar re-word)"),
            "literal_28_reading": ("N/A-on-this-cohort — no exp-038 "
                                   "atlas exists inside this lane's "
                                   "frozen substrate (skeleton §2.1)"),
        },
        "per_net_table": table,
        "cohort_byte_figures": {
            "annotation_bytes_total": ann_total,
            "annotation_bytes_packed_variant_total": sum(
                r["atlas"]["annotations"][
                    "ann_bytes_packed_variant_convention_data"]
                for r in atlas_nets.values()),
            "byte_savings_struct_total": savings_total,
            "annotation_cost_ge_savings_cohort_level_b":
                refused_cost_b,
            "comparison": f"{ann_total} >= {savings_total} ?",
            "nets_refused_level_a": refused_a_count,
            "nets_byte_allin_smaller": byte_allin_count,
            "nets_byte_struct_smaller": byte_struct_count,
        },
        "cohort_op_figures": {
            "nets_op_smaller": op_count,
            "op_savings_units_total_exact": str(op_savings_units_total),
            "note": ("ops and bytes are NOT commensurable (declared "
                     "at L0, skeleton §2.2); the op-axis savings are "
                     "co-reported as their own datum, never traded "
                     "against bytes"),
        },
        "exactness": {
            "all_nets_clean": exactness_ok,
            "kink_sites_checked": kink_checked,
            "holes_total": holes_total,
            "two_by_two_reproduced": tt,
        },
        "bars": {
            "BAR-ATLAS-PAYS": {
                "fires": pays_fires,
                "net_count_clause": {
                    "byte_axis_allin_count": byte_allin_count,
                    "byte_axis_struct_only_count": byte_struct_count,
                    "op_axis_count": op_count,
                    "required": 20,
                    "reachable": False,
                    "reason": ("the structural cap "
                               f"{cap} < 20 (skeleton §2.1); the "
                               "clause is read honestly: "
                               "cannot fire on this cohort"),
                },
                "exactness_retained": exactness_ok,
            },
            "BAR-ATLAS-REFUSED": {
                "fires": refused_fires,
                "cost_clause_cohort_level_b": refused_cost_b,
                "cost_clause_per_net_level_a_count":
                    refused_a_count,
                "exactness_hole": (not exactness_ok),
            },
            "graded_middle": {
                "characterized": (not pays_fires),
                "op_pays_while_byte_refuses": (
                    op_count > 0 and refused_cost_b),
                "note": ("the register's named middles (pays on the "
                         "op axis, refuses on the byte axis, or "
                         "per-net heterogeneity): the measured "
                         "per-net table IS the deliverable (the λ185 "
                         "co-report idiom — all axes co-reported, "
                         "never shopped)"),
            },
        },
        "census_cohort": {
            "walk_count_share_totals": {
                c: {kk: str(walk_tot[c][kk]) for kk in _OPSK}
                for c in WALK_CLASSES},
            "glue_class_totals": {
                c: {kk: str(glue_tot[c][kk]) for kk in _OPSK}
                for c in PAIR_CLASSES},
            "headline": {
                "walk_glue_mul_add_cmp_total_exact": str(tot3),
                "residual_eq_subdivision_only_share_exact":
                    (str(eq3 / tot3) if tot3 else "0"),
                "residual_kink_extent_share_exact":
                    (str(kink3 / tot3) if tot3 else "0"),
                "div_total_never_folded": div_total,
            },
        },
    }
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
    # λ192 MARKED ADDITION: the F1(b) byte-match target (the frozen
    # λ182 record — the certified per-line site lists) + the cost
    # events' λ192 fields (written only by the REGISTERED run — the
    # wrapper re-run never touches the cost record).
    frozen182 = json.load(open(L182RESULTS))["nets"]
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
            # ---- λ192 MARKED ADDITION — F1(b) (KILL on divergence;
            # skeleton §4): the fresh per-line site lists (all 79
            # lines, all 449 sites, every field, per net) byte-matched
            # vs the frozen λ182 record BEFORE any atlas construction;
            # F2's per-net 2×2 diagonal is implied by the same
            # byte-match (the two_by_two field is compared with the
            # rest).  site_stage_sec is the one timing field, skipped.
            cov_frozen = frozen182[tag]["ghost_coverage"]
            for k2 in cov:
                if k2 == "site_stage_sec":
                    continue
                if json.dumps(cov[k2], sort_keys=True) != \
                        json.dumps(cov_frozen[k2], sort_keys=True):
                    raise F1Divergence(
                        tag, "ghost_coverage_vs_results-l182",
                        f"field {k2} diverged from the frozen λ182 "
                        f"record (F1(b) — the certified site lists)")
            # ---- λ192 MARKED ADDITION — THE ATLAS STAGE (skeleton
            # §1, §3 pins 1–10): the annotations, the restricted
            # merge, the pricing battery (a)–(g), the byte/op
            # arithmetic, the census.  AssertionError (a structural
            # battery defect, e.g. a build_structure gate) is wrapped
            # as the F3 KILL — all bars moot, recorded with the
            # witness; F1Divergence (F1(e)/F3 legs) propagates.
            try:
                atlas_sec, atlas_rec = atlas_pricing(
                    substrate["net"], substrate["walls"],
                    substrate["M"], substrate["cells_c"],
                    substrate["box"], substrate["ctx"],
                    substrate["fitted"], substrate["cens"],
                    substrate["wall_kinds"], residual_walls, cov,
                    l173_nets[tag], rec["glue_site"],
                    rec["attribution"]["n_residual"], tag)
            except AssertionError as e:
                raise F1Divergence(
                    tag, "atlas_battery_F3",
                    f"{type(e).__name__}: {str(e)[:300]}") from e
            rec["atlas"] = atlas_rec
            # the stage timing into the record's times (the smoke's
            # F2 projection reads times["total"])
            rec["times"]["atlas_stage"] = round(atlas_sec, 4)
            rec["times"]["total"] = round(
                rec["times"]["total"] + atlas_sec, 4)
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
            # λ192 MARKED ADDITION: the atlas stage's console line.
            at = rec["atlas"]
            print(f"  atlas {tag}  cells "
                  f"{at['n_fitted_cells']}->{at['n_atlas_cells']}  "
                  f"merges {at['merge']['n_merges_done']} "
                  f"blocked {at['merge']['n_merges_blocked']}  "
                  f"kinksites {at['n_kink_sites']}  "
                  f"annB {at['annotations']['ann_bytes_total']}  "
                  f"savB {at['byte_axis']['savings_struct']}  "
                  f"byte_allin_smaller="
                  f"{at['byte_axis']['strictly_smaller_all_in']}  "
                  f"op_smaller={at['op_axis']['strictly_smaller']}  "
                  f"mean {at['op_axis']['mean_Sp']} -> "
                  f"{at['op_axis']['mean_atlas']}", flush=True)
            cost_events.append({
                "tag": tag, "frame_sec": round(
                    rec["times"]["total"], 3),
                "site_stage_sec": cov["site_stage_sec"],
                # λ192 MARKED ADDITION: the stage's cost fields
                "atlas_stage_sec": round(atlas_sec, 3)})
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
                         "l176_module_source": SHA_L176_ORIG,
                         # λ192 MARKED ADDITION: the byte-copy source
                         "l182_module_source": SHA_L182_ORIG},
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
    # λ192 MARKED ADDITION (the block retargeted + the stage total):
    if os.path.basename(out_path) == "results-l192.json":
        with open(os.path.join(HERE, "l192-cost.json"), "w") as fh:
            json.dump({
                "events": cost_events,
                "n_nets_processed": len(nets),
                "wall_sec_total": round(
                    time.perf_counter() - run_t0, 3),
                "frame_sec_total": round(
                    sum(e["frame_sec"] for e in cost_events), 3),
                "site_stage_sec_total": round(
                    sum(e["site_stage_sec"] for e in cost_events), 3),
                "atlas_stage_sec_total": round(
                    sum(e["atlas_stage_sec"]
                        for e in cost_events), 3),
                "note": ("single process per stage, nice 19; wall "
                         "clocks; the quarantined conversion is "
                         "inside frame_sec; frame_sec INCLUDES the "
                         "λ192 atlas stage (the structure builds, "
                         "the pricing battery, the prefix-run walk "
                         "census, the restricted merge); NO "
                         "persistent cost ledger exists in this "
                         "pipeline (structural isolation, skeleton "
                         "§2.2)"),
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
                                    f"l192-smoke-{tag}.json"),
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
            # λ192 MARKED ADDITION: the atlas stage's smoke summary.
            at = r["atlas"]
            print(f"ATLAS SMOKE {tag}: cells "
                  f"{at['n_fitted_cells']}->{at['n_atlas_cells']} "
                  f"merges {at['merge']['n_merges_done']} "
                  f"blocked {at['merge']['n_merges_blocked']} "
                  f"kinksites {at['n_kink_sites']} annB "
                  f"{at['annotations']['ann_bytes_total']} savB "
                  f"{at['byte_axis']['savings_struct']} "
                  f"byte_allin_smaller="
                  f"{at['byte_axis']['strictly_smaller_all_in']} "
                  f"op_smaller={at['op_axis']['strictly_smaller']} "
                  f"exactness_clean="
                  f"{at['exactness']['mism_a'] == 0 and at['exactness']['holes'] == 0}")
        else:
            print("SMOKE FAILED")
            sys.exit(1)
        return
    if mode == "run":
        # λ182 MARKED ADDITION: the optional OUT argument is the
        # wrapper re-run's separate path (the registered record is
        # never overwritten; the cost json writes only on the
        # registered path).
        # λ192 MARKED ADDITION: the default OUT retargeted to the
        # λ192 registered record.
        tags = [t for t, _, _, _ in cohort_tags("a0a1")]
        out_path = (argv[2] if len(argv) > 2 else
                    os.path.join(HERE, "results-l192.json"))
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
        # λ192 MARKED ADDITION: the atlas bars' console line.
        at = agg.get("atlas", {})
        if at.get("read"):
            ab = at["bars"]
            print(f"ATLAS done: byte_allin_smaller="
                  f"{at['cohort_byte_figures']['nets_byte_allin_smaller']}"
                  f"/24  op_smaller="
                  f"{at['cohort_op_figures']['nets_op_smaller']}/24  "
                  f"annB={at['cohort_byte_figures']['annotation_bytes_total']}"
                  f" savB="
                  f"{at['cohort_byte_figures']['byte_savings_struct_total']}"
                  f"  PAYS={ab['BAR-ATLAS-PAYS']['fires']} "
                  f"REFUSED={ab['BAR-ATLAS-REFUSED']['fires']} "
                  f"exactness={at['exactness']['all_nets_clean']} | "
                  f"census eq_share="
                  f"{at['census_cohort']['headline']['residual_eq_subdivision_only_share_exact']}"
                  f" kink_share="
                  f"{at['census_cohort']['headline']['residual_kink_extent_share_exact']}")
        if out["kill"] is not None:
            sys.exit(2)
        return
    if mode == "wrapper":
        # λ182 MARKED ADDITION (skeleton §4): the MACHINE wrapper
        # verdict — the registered record vs the separate-path
        # wrapper re-run, leaf-diffed, timing-class-only; the
        # registered file is never touched by the re-run, so the
        # sha equality IS the restore verification (the λ180 idiom).
        # λ192 MARKED ADDITION: the paths + the verdict file
        # retargeted to the λ192 records; the timing-class key set is
        # UNCHANGED (every λ192 timing lives inside rec["times"] or
        # the pre-existing site_stage_sec field).
        reg_path = os.path.join(HERE, "results-l192.json")
        rerun_path = os.path.join(HERE,
                                  "results-l192-wrapper-rerun.json")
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
        with open(os.path.join(HERE, "l192-wrapper.json"), "w") as fh:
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
