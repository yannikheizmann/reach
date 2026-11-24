#!/usr/bin/env python3
"""λ126 (unit 142) — CANON-EVAL, Phase A: the walls path (trained leg).

MACHINERY PROVENANCE (dated 2026-11-21, λ126 continuation #3; copied,
NOT re-derived, per the frozen skeleton §2):

  - Source: experiments/exp-018-exact-rep-efficiency/reps.py, the
    PRE-TABLE portion of build() (source lines 148–221 there):
    sigma1, masked_forms_direct, certified_box, subset_cells, the
    same-parent one-bit and cross-parent one-u-bit adjacency,
    canonical_line, the union-find — yielding walls, M, pieces and
    the cells. VERBATIM-COPIED helpers (bodies copied exactly):
    canonical_line, distinct_live_forms, _hamming1_pairs, _UF; and the
    build body lines 148–221 (cells, per_parent, adjacency, walls,
    pieces) copied exactly inside build_walls_path.
  - DECLARED ADAPTATION (preregistered by the frozen skeleton §2,
    marked here): the 2^W dense-pattern table loop (reps.py lines
    223+) is NOT run — it is not an input to the SC1 builder and it
    is the exp-024-measured cost blowup (mean 427 s/net at
    [2,4,2,1]; e.g. bump-a2-s1's full reps.build took 4046 s, almost
    all of it the 2^15 × 22 = 720896-call table loop — the frozen
    dim2d_calls column). The output-bias dated layer
    (exp-024 census.py fix_output_bias) is NOT applied because the
    SC1 builder never evaluates rep terms — f enters only via
    reps.net_eval (the true forward pass); walls/pieces are
    shift-invariant (exp-024 finding 100, adjudicated).
  - REGRESSION GATE (frozen skeleton §2): the re-derived W and P
    must equal the FROZEN exp-024 columns (results-run3.json) on
    every net — the frozen-columns check, the λ112 V1 discipline
    (enforced by the runner, not here).
  - Import-path adjustments (noted, none silent): tropics/e2b/e4/F/
    DIM2D_CALLS are taken from the single frozen machinery instance
    loaded in sc1_machinery (run_fc1 -> reps; the reps module text is
    the exp-018 file itself, which performs its own _load of
    exp-017 tropics and patches e4.dim2d with the call counter — the
    shared DIM2D_CALLS list is reused so the counter stays consistent
    with the machinery). probe_l92.py is NEVER imported and no
    import path reaches it; l78-fg-p1-verify2.py is never imported
    or read as code.

EXACTNESS (verbatim from the reps.py header): Exact Fractions;
no randomness; CPU-only. dim2d calls are counted throughout
(conversion accounting, §2.4) via the module patch.
"""

from collections import defaultdict
from fractions import Fraction

from sc1_machinery import reps

tropics = reps.tropics
e2b = reps.e2b
e4 = reps.e4
F = Fraction
DIM2D_CALLS = reps.DIM2D_CALLS   # shared with the machinery instance


# ---- helpers (VERBATIM from reps.py lines 96–141) ----------------------

def canonical_line(a1, a2, c):
    """(a1,a2,c) and (-a1,-a2,-c) are the same geometric line:
    canonicalize to first-nonzero-positive leading coefficient."""
    if a1 < 0 or (a1 == 0 and a2 < 0):
        return (-a1, -a2, -c)
    return (a1, a2, c)


def distinct_live_forms(forms, live):
    """subset_cells' distinct list, rebuilt identically (zero forms
    excluded; first-occurrence order)."""
    out = []
    seen = {}
    for j in live:
        (r, bb) = forms[j]
        if r == (0, 0) and bb == 0:
            continue
        if (r, bb) not in seen:
            seen[(r, bb)] = len(out)
            out.append((r, bb))
    return out


def _hamming1_pairs(states):
    for i in range(len(states)):
        for j in range(i + 1, len(states)):
            a, b = states[i], states[j]
            if sum(1 for x, y in zip(a, b) if x != y) == 1:
                yield states[i], states[j]


class _UF:
    def __init__(self, n):
        self.p = list(range(n))

    def find(self, a):
        while self.p[a] != a:
            self.p[a] = self.p[self.p[a]]
            a = self.p[a]
        return a

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.p[ra] = rb


# ---- core (VERBATIM from reps.py build() lines 148–221; the table
# loop that follows there is NOT run — see the module docstring) ----

def build_walls_path(net):
    """The pre-table portion of reps.build(net), verbatim: returns
    {"cells", "per_parent", "M", "walls", "pieces", "n_cells"}."""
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
    by_parent = defaultdict(list)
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
    # (b) cross parent, one differing u-bit
    states = sorted(by_parent.keys())
    for sa, sb in _hamming1_pairs(states):
        ibit = [i for i in range(n1) if sa[i] != sb[i]][0]
        uline = canonical_line(F(W1[ibit][0]), F(W1[ibit][1]), F(b1[ibit]))
        for ca in by_parent[sa]:
            for cb in by_parent[sb]:
                adj_checks += 1
                if e4.dim2d(ca["cons"] + cb["cons"]) in (1, 2):
                    if ca["term"] == cb["term"]:
                        uf.union(ca["idx"], cb["idx"])
                    else:
                        walls.add(uline)
    walls = sorted(walls)

    # ---- pieces
    comp_of = [uf.find(i) for i in range(n_cells)]
    comps = sorted(set(comp_of))
    comp_id = {c: i for i, c in enumerate(comps)}
    terms = []
    for ci, croot in enumerate(comps):
        member = [c for c in cells if comp_id[comp_of[c["idx"]]] == ci]
        ts = {c["term"] for c in member}
        assert len(ts) == 1, f"piece {ci} has {len(ts)} terms"
        terms.append(member[0]["term"])
    W = len(walls)

    return {"cells": cells, "per_parent": per_parent, "M": M,
            "walls": walls, "pieces": len(comps), "n_cells": n_cells,
            "adj_checks": adj_checks, "dim2d_calls": DIM2D_CALLS[0]}
