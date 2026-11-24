#!/usr/bin/env python3
"""λ126 (unit 142) — CANON-EVAL, Phase B: Engine E1 — the site-level
op-count counter walk (the frozen skeleton §4.1, first engine).

E1 implements the frozen counting table (prereg §3 L1, verbatim in
the λ126 report §3) and its declared conventions C1–C4 as PURE
INTEGER arithmetic over the serialized form's term list:

  - hinge line value lᵢ(x) = a·x₁ + b·x₂ + c → 2 mul + 2 add, computed
    once per query per DISTINCT wall line used by at least one LIVE
    term (C1: a live hinge hᵢ ≠ 0, or a ±pair line of a live generator
    β_F ≠ 0; a live flat whose pair line has a ZERO hinge still pays
    that line's 4 ops — PRIMARY convention);
  - |·| → 1 cmp; term hᵢ·|lᵢ| → 1 mul + 1 add (per live hinge);
  - affine part → 2 mul + 2 add (flat; the C4 skip language is scoped
    by the frozen skeleton to hinge/generator terms — affine zeros
    are NOT skipped);
  - per flat, per LIVE generator: φ_F = max(0, ±lᵢ, ±lⱼ) reusing
    computed line values → 2 cmp (C2: the frozen table's per-flat cost
    is counted PER LIVE GENERATOR at k≥4 star bases); β_F·φ_F + acc →
    1 mul + 1 add; C3: rescaled-generator inputs are K·l with
    constant K ∉ {−1,0,1} → 1 mul per scaled input (unary sign flips
    DECLARED free, per the frozen skeleton C3);
  - C4: any term with zero coefficient (hinge or generator) is
    skipped entirely; accumulation: every term pays its own 1 add,
    uniformly, including the first term.

ops_SC1(N) is therefore query-INDEPENDENT (branch-free evaluation) —
a per-net integer with the (mul, add, cmp) split.

ZERO SHARED CODE with Engine E2 (engine2.py): E1 never evaluates,
E1 never imports E2, and no counting code is shared. Both engines
consume the same serialized form DATA produced by the frozen
machinery (sc1_machinery.serialize_gen reads the machinery's own
function objects; the generator structure — pair lines, signs,
scale constants, β — comes from the frozen closures, never
re-derived here).

Also computed here (reported, never bar-gating): the C1 SENSITIVITY
column — ops_SC1 minus 4·#flat-used-lines-with-zero-hinges (the
literal per-term reading of the frozen table, under which a live
flat's pair lines would be free when not hinge-live).
"""


def count_ops_sc1(form):
    """E1: the per-net op count as a pure integer walk over the
    serialized form's structure. Returns a dict with the
    (mul, add, cmp) split and the total."""
    walls = form["walls"]
    hinges = form["hinges"]
    gens = form["gens"]

    live_h = [i for i in range(len(hinges)) if hinges[i] != 0]
    live_g = [g for g in gens if g["beta"] != 0]

    # C1: distinct wall lines used by at least one live term
    used = set(live_h)
    for g in live_g:
        used.add(g["wi"])
        used.add(g["wj"])

    mul = 2          # affine part: 2 mul
    add = 2          # affine part: 2 add
    cmp_ = 0
    mul += 2 * len(used)      # one line value per used line: 2 mul
    add += 2 * len(used)      #                          ... and 2 add
    cmp_ += len(live_h)       # |·| → 1 cmp per live hinge
    mul += len(live_h)        # hᵢ·|lᵢ| → 1 mul
    add += len(live_h)        # ... + acc → 1 add (C4: every term)
    for g in live_g:
        cmp_ += 2                    # max(0, u, v) → 2 cmp (C2)
        mul += 1                     # β_F·φ_F → 1 mul
        add += 1                     # ... + acc → 1 add
        if g["ki"] != 1 and g["ki"] != -1:
            mul += 1                 # C3: scaled input K·l → 1 mul
        if g["kj"] != 1 and g["kj"] != -1:
            mul += 1                 # C3
    return {"mul": mul, "add": add, "cmp": cmp_,
            "total": mul + add + cmp_,
            "supp_hinges": len(live_h), "live_gens": len(live_g),
            "used_lines": len(used)}


def sensitivity_column(form, e1):
    """The declared C1 SENSITIVITY column (reported, NOT bar-gating):
    ops_SC1 under the literal per-term reading — flat pair lines free
    when not hinge-live — i.e. the primary count minus 4 ops per
    DISTINCT live-generator-used line whose hinge coefficient is
    zero."""
    hinges = form["hinges"]
    gens = form["gens"]
    live_g = [g for g in gens if g["beta"] != 0]
    zero_pair_lines = set()
    for g in live_g:
        if hinges[g["wi"]] == 0:
            zero_pair_lines.add(g["wi"])
        if hinges[g["wj"]] == 0:
            zero_pair_lines.add(g["wj"])
    return e1["total"] - 4 * len(zero_pair_lines)
