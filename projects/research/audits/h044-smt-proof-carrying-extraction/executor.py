#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""executor.py — P-C44: proof-carrying SMT extraction of the
region complex + the extraction-vs-enumeration cost boundary
(H044).

Frozen prereg: audits/h044-smt-proof-carrying-extraction/
skeleton.md (committed BEFORE this file, write-first; §9 dated
amendments below are part of this commit). Hypothesis record:
hypotheses/H044-smt-proof-carrying-extraction.md (scan
SCOPED-NOVEL; riders §7 BINDING — carried in skeleton §7).

Bars W-H44 / K-H44 / X-H44 verbatim in skeleton §6. Exit 0
clean / 1 X-H44 / 2 crash. P-DET: the DETERMINISTIC CORE of the
measurement (complexes, counts, proof hashes — no timings) is
computed twice in-process and must be byte-identical; timings
are pass-1 measurements reported alongside (§9 AMENDMENT 3).
No floats/timestamps in the deterministic core; Fractions as
canonical "num/den" strings.

§9 registration-time amendments implemented here (dated,
append-only to the skeleton; never retro-editing frozen text):
  AMENDMENT 6 (2026-11-22, post-landing X-H44 second finding;
    see skeleton §9 AMENDMENT 6): arm (b)'s cell BFS was seeded
    ONLY from strictly-realizable unit patterns; on nets where
    EVERY strict pattern is UNSAT (a never-active h1 unit plus
    identically-zero A_j — nu-1|-7|0), the seeds were empty and
    the arm returned an empty complex while cells exist. Fix:
    seed also from every h1-feasible sign vector (witness
    re-solved strictly off all candidate lines — an open
    convex nonempty region minus finitely many lines stays
    nonempty; the box's cell-adjacency graph is connected, so
    any seed reaches every cell), plus a guarded all-zero
    fallback. Smoke S12 added (14 checks): the degenerate net
    is now in the subset with arms required to AGREE (1 real
    wall, 2 cells). Bars/universe/all other amendments
    UNCHANGED.
  AMENDMENT 5 (2026-11-22, post-landing X-H44 diagnosis; see
    skeleton §9 AMENDMENT 5): the first full fire's P-DET
    divergence was the crossover table's per-pass CPU timing
    strings leaking into the compared record — exactly the
    class AMENDMENT 3 registered as excluded. Fix: the
    crossover table lives in the timings channel
    (timings_pass1.crossover), measure() ends with the
    structural assertion that the serialized core contains no
    "_ms" leaf (both modes), and smoke S11 checks it. Bars,
    universe, and all other amendments UNCHANGED.
  AMENDMENT 1 (b3): FE-P3's recorded instrument fact — tropics
    region terms EXCLUDE the output bias b3 — is load-bearing:
    the exp-024 cohort nets have b3 != 0, so the agreement
    comparison adds b3 to the MACHINERY-side terms; the SMT
    arm's terms and its f(w) == T(w) certificates use the TRUE
    function. Pencil and nu-nets have b3 = 0 (invisible).
  AMENDMENT 2 (real-wall semantics, both arms): a wall is REAL
    iff the TERMS change across it (the function-level kink),
    not iff the machinery's piece indices differ. On R's
    complexes the two coincide for adjacent patterns (pieces
    are adjacency-merged equal-term unions — the P-M45 C3
    evidence: 4 canon pieces, 3 deduped floor terms); the
    executor ASSERTS the coincidence per net (an instrument
    cross-check; divergence = X-class). Arm (b) implements the
    test as a cell-graph BFS over its OWN candidate lines
    (edge across a line connects different-term realized cells
    => real) — exactly parallel to the machinery's pattern
    graph, over independently derived walls.
  AMENDMENT 3 (degenerate units + coverage): a degenerate h2
    pre-activation form (A_j identically 0 for a given s1) has
    NO strictly-feasible unit pattern (0 > 0 and 0 < 0 are
    both unsat) — the dim-2 region behind it is recovered by
    the cell BFS (the pencil control itself exercises this on
    its x-y < 0 half), with the witness term derived from the
    exact unit signs at the witness (degenerate units
    contribute 0 either way; asserted). Candidate lines
    therefore include the A_j lines of EVERY h1-feasible s1
    (not only stage-1-realized patterns), so no kink line is
    missed (|C| <= n1 + 2^n1 * n2 — small). Completeness
    certificate = per-empty-STRICT-pattern UNSAT proofs (closed
    unit patterns cover the box trivially; every dim-2 cell is
    found by the BFS — the arrangement cell graph inside the
    box is connected).
"""

import importlib.util
import json
import os
import sys
import time
import hashlib
import traceback
from fractions import Fraction as F

# WP-H clears sys.argv at import (its line 60): capture first.
SMOKE_ONLY = ("--smoke" in sys.argv)

ROOT = "/Users/yannikheizmann/github/research"
OUTJSON = os.path.join(ROOT, "audits", "h044-smt-proof-carrying-extraction",
                       "results-h044.json")
REPORT = os.path.join(ROOT, "audits", "h044-smt-proof-carrying-extraction",
                      "report.md")
CEILING_S = 1800


def _sha16(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()[:16]


PINS = {
    "audits/wp-harness-protocol/executor.py": "4c94b6a9390c8a7a",
    "experiments/exp-018-exact-rep-efficiency/reps.py":
        "25b56075435dc402",
    "experiments/exp-013-nu-family-phase-diagram/run_exp013.py":
        "1ca299738abdd867",
}
for _rel, _pin in PINS.items():
    _got = _sha16(os.path.join(ROOT, _rel))
    if _got != _pin:
        raise SystemExit(f"SHA-PIN VIOLATION: {_rel} {_got} != {_pin}")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


WPH = _load("wph_executor", os.path.join(
    ROOT, "audits", "wp-harness-protocol", "executor.py"))
rp = WPH.CEN.rp
R = _load("reps_mod", os.path.join(
    ROOT, "experiments", "exp-018-exact-rep-efficiency", "reps.py"))
M13 = _load("run_exp013", os.path.join(
    ROOT, "experiments", "exp-013-nu-family-phase-diagram",
    "run_exp013.py"))

import z3  # noqa: E402  (tooling frozen at the prereg smoke: 5.4.1)
Z3_VERSION = z3.get_version_string()


# ---- BOX PINNING (the P-M45 AMENDMENT-1 pattern, verbatim) --------
FIXED_BOX_M = F(2)
FIXED_BIG = [((F(1), F(0)), F(2)), ((F(-1), F(0)), F(2)),
             ((F(0), F(1)), F(2)), ((F(0), F(-1)), F(2))]
_NATIVE_CERTIFIED_BOX = R.tropics.certified_box


def _pinned_certified_box(net):
    return (list(FIXED_BIG), FIXED_BOX_M)


R.tropics.certified_box = _pinned_certified_box


def fstr(v):
    v = F(v)
    return f"{v.numerator}/{v.denominator}"


def norm_exact(x):
    if isinstance(x, (tuple, list)):
        return tuple(norm_exact(e) for e in x)
    return F(x)


# ---- independent exact evaluator (NOT the rp/masked machinery) ----
def f_eval(net, w):
    """Exact layer-by-layer ReLU evaluation, Fractions only."""
    x, y = w
    W1, b1 = net.layers[0]
    W2, b2 = net.layers[1]
    w3row, b3 = net.layers[2]
    h1 = [max(F(0), F(W1[k][0]) * x + F(W1[k][1]) * y + F(b1[k]))
          for k in range(net.sizes[1])]
    h2 = [max(F(0), sum(F(W2[j][k]) * h1[k]
                       for k in range(net.sizes[1])) + F(b2[j]))
          for j in range(net.sizes[2])]
    return sum(F(w3row[0][j]) * h2[j]
               for j in range(net.sizes[2])) + F(b3[0])


def canon_line(a1, a2, c):
    """The machinery's convention: divide by the first nonzero
    coefficient (leading coeff +1, sign-canonical); None if the
    form is identically constant (not a line)."""
    a1, a2, c = F(a1), F(a2), F(c)
    if a1 != 0:
        g = a1
    elif a2 != 0:
        g = a2
    else:
        return None
    return (a1 / g, a2 / g, c / g)


# ---- arm (b): SMT extraction with proofs --------------------------
def smt_extract(net):
    """Stage 1: unit patterns (strict Z3 QF_LRA queries in a
    proof context; UNSAT proof terms for empty patterns; witness
    + term certificates for realized ones). Stage 2: candidate
    kink lines. Stage 3: cell-graph BFS over the candidates
    (realizability oracle = strict feasibility). Stage 4: real
    walls + the canonical term map."""
    n1, n2 = net.sizes[1], net.sizes[2]
    W1, b1 = net.layers[0]
    W2, b2 = net.layers[1]
    w3row, b3 = net.layers[2]
    W1 = [[F(v) for v in row] for row in W1]
    b1 = [F(v) for v in b1]
    W2 = [[F(v) for v in row] for row in W2]
    b2 = [F(v) for v in b2]
    w3row = [F(v) for v in w3row[0]]
    b3 = F(b3[0])

    ctx = z3.Context(proof=True)
    zx = z3.Real("x", ctx=ctx)
    zy = z3.Real("y", ctx=ctx)

    def q(v):
        return z3.Q(v.numerator, v.denominator, ctx=ctx)

    pre1 = [W1[k][0] * zx + W1[k][1] * zy + q(b1[k])
            for k in range(n1)]

    def strict_box():
        return [zx > q(F(-2)), zx < q(F(2)),
                zy > q(F(-2)), zy < q(F(2))]

    def solve(cons):
        s = z3.Solver(ctx=ctx)
        s.add(*cons)
        r = s.check()
        if r == z3.sat:
            m = s.model()
            return True, (m[zx].as_fraction(), m[zy].as_fraction()), None
        if r == z3.unsat:
            return False, None, s.proof().sexpr()
        raise AssertionError("solver returned unknown (X-class)")

    def pattern_cons(s1, s2):
        cons = strict_box()
        for k in range(n1):
            cons.append(pre1[k] > 0 if s1[k] else pre1[k] < 0)
        for j in range(n2):
            aj = q(b2[j])
            for k in range(n1):
                if s1[k]:
                    aj = aj + W2[j][k] * pre1[k]
            cons.append(aj > 0 if s2[j] else aj < 0)
        return cons

    # A_j's affine coefficients under a given s1 (exact Fractions)
    def aj_form(s1, j):
        g1 = sum(W2[j][k] * W1[k][0] for k in range(n1) if s1[k])
        g2 = sum(W2[j][k] * W1[k][1] for k in range(n1) if s1[k])
        c = sum(W2[j][k] * b1[k] for k in range(n1) if s1[k]) + b2[j]
        return (g1, g2, c)

    def unit_term(s1, s2):
        g1 = g2 = c0 = F(0)
        for j in range(n2):
            if s2[j]:
                aj = aj_form(s1, j)
                g1 += w3row[j] * aj[0]
                g2 += w3row[j] * aj[1]
                c0 += w3row[j] * aj[2]
        return (g1 + F(0), g2 + F(0), c0 + b3)  # 3-tuple (g1,g2,c)

    # ---- stage 1: unit patterns
    realized = []
    proofs = []
    n_queries = 0
    for code in range(2 ** (n1 + n2)):
        s1 = [(code >> (n1 + n2 - 1 - k)) & 1 for k in range(n1)]
        s2 = [(code >> (n2 - 1 - j)) & 1 for j in range(n2)]
        ok, w, pf = solve(pattern_cons(s1, s2))
        n_queries += 1
        if not ok:
            if not pf.strip():
                raise AssertionError(
                    f"pattern {code}: EMPTY unsat proof (X-class)")
            proofs.append((code, pf))
            continue
        wx, wy = w
        # exact certificate checks
        if not ((-2 < wx < 2) and (-2 < wy < 2)):
            raise AssertionError(f"pattern {code}: witness outside "
                                 f"box (X-class)")
        for k in range(n1):
            v = W1[k][0] * wx + W1[k][1] * wy + b1[k]
            if (v <= 0) if s1[k] else (v >= 0):
                raise AssertionError(f"pattern {code}: witness "
                                     f"violates h1 sign (X-class)")
        t = unit_term(s1, s2)
        if f_eval(net, (wx, wy)) != t[0] * wx + t[1] * wy + t[2]:
            raise AssertionError(f"pattern {code}: f(w) != T(w) "
                                 f"(X-class)")
        realized.append({"code": code, "s1": s1, "s2": s2,
                         "witness": (wx, wy), "term": t})

    # ---- stage 2: candidate kink lines (AMENDMENT 3: every
    # h1-feasible s1 contributes its A_j lines)
    cand = set()
    for k in range(n1):
        ln = canon_line(W1[k][0], W1[k][1], b1[k])
        if ln is not None:
            cand.add(ln)
    n_h1_feasible = 0
    h1_feasible_s1 = []  # AMENDMENT 6: seed candidates
    for s1code in range(2 ** n1):
        s1 = [(s1code >> (n1 - 1 - k)) & 1 for k in range(n1)]
        cons = strict_box()
        for k in range(n1):
            cons.append(pre1[k] > 0 if s1[k] else pre1[k] < 0)
        ok, _, _ = solve(cons)
        n_queries += 1
        if not ok:
            continue
        n_h1_feasible += 1
        h1_feasible_s1.append(s1)
        for j in range(n2):
            ln = canon_line(*aj_form(s1, j))
            if ln is not None:
                cand.add(ln)
    cand = sorted(cand)
    n_cand = len(cand)

    # ---- stage 3: cell-graph BFS over the candidates
    def affine(ln, w):
        return ln[0] * w[0] + ln[1] * w[1] + ln[2]

    def side_vec(w):
        bits = 0
        for d, ln in enumerate(cand):
            v = affine(ln, w)
            if v == 0:
                raise AssertionError("witness ON a candidate line "
                                     "(X-class)")
            if v > 0:
                bits |= (1 << (n_cand - 1 - d))
        return bits

    line_expr = [ln[0] * zx + ln[1] * zy + q(ln[2]) for ln in cand]

    def cell_cons(bits):
        cons = strict_box()
        for d in range(n_cand):
            pos = (bits >> (n_cand - 1 - d)) & 1
            cons.append(line_expr[d] > 0 if pos
                        else line_expr[d] < 0)
        return cons

    def cell_term_and_checks(w, bits):
        wx, wy = w
        if not ((-2 < wx < 2) and (-2 < wy < 2)):
            raise AssertionError("cell witness outside box (X-class)")
        s1 = []
        for k in range(n1):
            v = W1[k][0] * wx + W1[k][1] * wy + b1[k]
            if W1[k][0] == 0 and W1[k][1] == 0 and b1[k] == 0:
                s1.append(0)          # degenerate h1 unit: 0 either way
                continue
            if v == 0:
                raise AssertionError("cell witness on h1 line "
                                     "(X-class)")
            s1.append(1 if v > 0 else 0)
        s2 = []
        for j in range(n2):
            aj = aj_form(s1, j)
            actual = (aj[0] * wx + aj[1] * wy + aj[2])
            if actual == 0:
                if aj[0] != 0 or aj[1] != 0:
                    raise AssertionError(
                        "witness on a NON-candidate kink line — "
                        "candidate set incomplete (X-class)")
                s2.append(0)          # degenerate A_j: contributes 0
                continue
            s2.append(1 if actual > 0 else 0)
        for d, ln in enumerate(cand):
            v = affine(ln, w)
            want = (bits >> (n_cand - 1 - d)) & 1
            if (v > 0) != bool(want):
                raise AssertionError("witness off its own cell "
                                     "(X-class)")
        t = unit_term(s1, s2)
        if f_eval(net, (wx, wy)) != t[0] * wx + t[1] * wy + t[2]:
            raise AssertionError("cell: f(w) != T(w) (X-class)")
        return t

    cells = {}          # bits -> term (realized only)
    visited = set()
    from collections import deque
    seeds = deque()
    seen_seed = set()
    for p in realized:
        b = side_vec(p["witness"])
        if b not in seen_seed:
            seen_seed.add(b)
            seeds.append(b)
    # AMENDMENT 6 (2026-11-22, X-H44 second finding): seeding
    # from strict unit patterns alone is incomplete — every
    # pattern can be UNSAT while cells exist (nu-1|-7|0: a
    # never-active h1 unit empties all s1[0]=1 patterns, and
    # identically-zero A_j empties the rest). Seed ALSO from
    # every h1-feasible sign vector: its region is open convex
    # nonempty, so a witness strictly off ALL candidate lines
    # exists (finitely many lines cannot cover it). The box's
    # arrangement-cell adjacency graph is connected, so any seed
    # reaches every cell; the BFS and all in-measure exact
    # checks are unchanged.
    for s1 in h1_feasible_s1:
        cons = strict_box()
        for k in range(n1):
            cons.append(pre1[k] > 0 if s1[k] else pre1[k] < 0)
        for d in range(n_cand):
            cons.append(line_expr[d] != 0)
        ok, w, _ = solve(cons)
        n_queries += 1
        if not ok:
            raise AssertionError("h1-feasible region fully on "
                                 "candidate lines (X-class)")
        b = side_vec(w)
        if b not in seen_seed:
            seen_seed.add(b)
            seeds.append(b)
    if not seeds:
        # argued impossible (a nondegenerate h1 row admits a
        # feasible s1); guarded as X if it ever fires
        ok, _, _ = solve(cell_cons(0))
        n_queries += 1
        if not ok:
            raise AssertionError("no seed cell in the box "
                                 "(X-class)")
        seeds.append(0)
    real_edges = set()  # candidate index d where terms change
    n_cell_queries = 0
    queue = deque(seeds)
    while queue:
        v = queue.popleft()
        if v in visited:
            continue
        visited.add(v)
        ok, w, _ = solve(cell_cons(v))
        n_cell_queries += 1
        if not ok:
            continue
        t = cell_term_and_checks(w, v)
        cells[v] = t
        for d in range(n_cand):
            u = v ^ (1 << (n_cand - 1 - d))
            if u in cells:
                if cells[u] != t:
                    real_edges.add(d)
            if u not in visited:
                queue.append(u)

    # ---- stage 4: real walls + the canonical term map
    real_walls = sorted(cand[d] for d in real_edges)
    Wr = len(real_walls)
    # key bits ranked by the SORTED primitive real-wall list —
    # the machinery side uses the identical convention
    # (AMENDMENT 4b); candidate order is NOT the ranking.
    cand_pos = {w: i for i, w in enumerate(cand)}
    real_rank = [(Wr - 1 - i, cand_pos[w])
                 for i, w in enumerate(real_walls)]

    def restrict(bits):
        r = 0
        for out_bit, d in real_rank:
            if (bits >> (n_cand - 1 - d)) & 1:
                r |= 1 << out_bit
        return r

    term_map = {}
    for v, t in cells.items():
        k = restrict(v)
        if k in term_map and term_map[k] != t:
            raise AssertionError(
                f"SAME-KEY-DIFFERENT-TERM at key {k} (X-class)")
        term_map[k] = t

    pf_concat = "".join(pf for _, pf in sorted(proofs))
    return {
        "real_walls": real_walls,
        "term_map": term_map,
        "n_unit_patterns": 2 ** (n1 + n2),
        "n_realized": len(realized),
        "n_empty_proven": len(proofs),
        "proof_total_chars": sum(len(pf) for _, pf in proofs),
        "proof_sha16": hashlib.sha256(
            pf_concat.encode()).hexdigest()[:16],
        "n_h1_feasible": n_h1_feasible,
        "n_cand_lines": n_cand,
        "n_cells_realized": len(cells),
        "n_cell_queries": n_cell_queries,
        "n_real_pattern_keys": len(term_map),
    }


# ---- arm (a): the machinery's complex -> the same term map ---------
def machinery_complex(net):
    region = R.build(net)["region"]
    b3 = F(net.layers[2][1][0])
    walls_raw = [tuple(F(x) for x in w) for w in region["walls"]]
    table = region["table"]
    terms_raw = [norm_exact(t) for t in region["terms"]]
    # AMENDMENT 1: true terms = machinery terms + the excluded b3
    terms = [((t[0][0], t[0][1]), t[1] + b3) for t in terms_raw]
    W = len(walls_raw)
    # AMENDMENT 4(b): stored walls are in DERIVATION SCALE, not
    # primitive form (FE-P3's recorded instrument fact, confirmed
    # first-hand: the a1-s0 probe disagreed until this fix).
    # Primitive-canonicalize each wall and track orientation: a
    # NEGATIVE scale factor inverts the bit convention (stored
    # affine > 0 is the primitive affine < 0 side).
    walls = []
    flips = []
    for w in walls_raw:
        p = canon_line(*w)
        if p is None:
            raise AssertionError("stored wall with zero "
                                 f"gradient {w} (X-class)")
        lam = w[0] if p[0] != 0 else w[1]
        if w != tuple(lam * v for v in p):
            raise AssertionError(
                f"stored wall {w} not a scalar multiple of its "
                f"primitive {p} (X-class)")
        walls.append(p)
        flips.append(lam < 0)
    # geometric-orientation keys over the primitive walls
    def geo_key(k):
        r = 0
        for d in range(W):
            b = (k >> (W - 1 - d)) & 1
            if flips[d]:
                b ^= 1
            if b:
                r |= 1 << (W - 1 - d)
        return r

    geo = {}
    for k in sorted(table):
        gk = geo_key(k)
        if gk in geo and geo[gk] != table[k]:
            raise AssertionError("geo-key collision with different "
                                 "pieces (X-class)")
        geo[gk] = table[k]
    gkeys = sorted(geo)
    # AMENDMENT 2: real classification, term-based, asserted equal
    # to the P-M45 piece-based convention (adjacent equal-term
    # patterns are merged into one piece).
    real = []
    for d in range(W):
        bit = 1 << (W - 1 - d)
        hit_tb = hit_pb = False
        for k in gkeys:
            k2 = k ^ bit
            if k2 not in geo:
                continue
            if terms[geo[k]] != terms[geo[k2]]:
                hit_tb = True
            if geo[k] != geo[k2]:
                hit_pb = True
            if hit_tb and hit_pb:
                break
        if hit_tb != hit_pb:
            raise AssertionError(
                f"PIECE/TERM real-classification DIVERGE at wall "
                f"{d} (instrument anomaly, X-class)")
        if hit_tb:
            real.append(d)
    real_walls = sorted(walls[d] for d in real)
    Wr = len(real_walls)
    rank = {w: i for i, w in enumerate(real_walls)}

    def restrict(k):
        r = 0
        for d in real:
            if (k >> (W - 1 - d)) & 1:
                r |= 1 << (Wr - 1 - rank[walls[d]])
        return r

    term_map = {}
    for k in gkeys:
        rk = restrict(k)
        t = terms[geo[k]]
        t3 = (t[0][0], t[0][1], t[1])
        if rk in term_map and term_map[rk] != t3:
            raise AssertionError(
                f"MACHINERY same-key-different-term at {rk} "
                f"(X-class)")
        term_map[rk] = t3
    return {"real_walls": real_walls, "term_map": term_map,
            "walls_stored": W, "pieces_stored": region["pieces"],
            "native_box_M": _NATIVE_CERTIFIED_BOX(net)[1]}


def serialize_complex(comp):
    return json.dumps({
        "walls": [[fstr(v) for v in w] for w in comp["real_walls"]],
        "term_map": {str(k): [fstr(v) for v in comp["term_map"][k]]
                     for k in sorted(comp["term_map"])},
    }, sort_keys=True)


# ---- universe -------------------------------------------------------
def net_pencil():
    # the P-M45 C1 net VERBATIM: f = ReLU(x - y), one real kink,
    # two pieces — its x-y<0 half exercises the degenerate-unit
    # path (A_j identically 0 there)
    return rp.Net([2, 2, 2, 1],
                  [([[F(1), F(-1)], [F(1), F(-1)]], [F(0), F(0)]),
                   ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
                   ([[F(1), F(0)]], [F(0)])])


def net_pencil2():
    # the P-M45 C3 net VERBATIM (AMENDMENT 4c): f = ReLU(x-1) +
    # ReLU(x+1) - 2 ReLU(x) on [2,3,3,1] — THREE interior walls,
    # the term (0,0,0) revisited on two NON-ADJACENT pieces
    # (x < -1 and x > 1): the multi-wall key-encoding,
    # bit-orientation and equal-term-piece structure control
    return rp.Net([2, 3, 3, 1],
                  [([[F(1), F(0)], [F(1), F(0)], [F(1), F(0)]],
                    [F(-1), F(1), F(0)]),
                   ([[F(1), F(0), F(0)], [F(0), F(1), F(0)],
                     [F(0), F(0), F(1)]], [F(0), F(0), F(0)]),
                   ([[F(1), F(1), F(-2)]], [F(0)])])


def load_universe():
    nets = {}
    n_nu = 0
    for w in M13.WS:
        for d in M13.DS:
            for nu in M13.NUS:
                if n_nu >= 4:
                    break
                nets[f"nu-{w}|{d}|{nu}"] = M13.net_wnu(w, d, nu)
                n_nu += 1
    frozen, trained, random = WPH.rebuild_corpus()
    WPH.loader_controls(frozen, trained, random)
    loader_ok = len(WPH.FAILS) == 0
    for tag in ("bump-a0-s0", "bump-a1-s0", "bump-a2-s1"):
        nets[f"tr-{tag}"] = trained[tag]["net"]
    nets["pencil"] = net_pencil()
    nets["pencil2"] = net_pencil2()
    return nets, loader_ok


# hand-derived at registration (AMENDMENT 4c); wall bits ranked by
# the sorted primitive real-wall list, bit 1 = affine > 0:
PENCIL_EXPECTED = {
    "walls": [["1/1", "-1/1", "0/1"]],
    "term_map": {"0": ["0/1", "0/1", "0/1"],
                 "1": ["1/1", "-1/1", "0/1"]},
}
# f = ReLU(x-1) + ReLU(x+1) - 2 ReLU(x): real walls x=1, x=0,
# x=-1 -> sorted primitives (1,0,-1) [x=1], (1,0,0) [x=0],
# (1,0,1) [x=-1]; weights 4/2/1; cells: x>1 -> key 7 term
# (0,0,0); 0<x<1 -> key 3 term (-1,0,1); -1<x<0 -> key 1 term
# (1,0,1); x<-1 -> key 0 term (0,0,0).
PENCIL2_EXPECTED = {
    "walls": [["1/1", "0/1", "-1/1"], ["1/1", "0/1", "0/1"],
              ["1/1", "0/1", "1/1"]],
    "term_map": {"0": ["0/1", "0/1", "0/1"],
                 "1": ["1/1", "0/1", "1/1"],
                 "3": ["-1/1", "0/1", "1/1"],
                 "7": ["0/1", "0/1", "0/1"]},
}


# ---- RED controls (any failure = X-H44) ------------------------------
def red_controls():
    """C2: perturbed witness/term must FAIL the exact checks;
    C3: a wall-set perturbation must FAIL the comparator."""
    out = {}
    pencil = net_pencil()
    w = (F(1), F(0))                       # x > y side: f = 1
    term_true = (F(1), F(-1), F(0))
    out["true_witness_passes"] = (
        f_eval(pencil, w) == term_true[0] * w[0]
        + term_true[1] * w[1] + term_true[2])
    wb = (F(3), F(0))                      # outside the box
    out["perturbed_witness_box_fails"] = not (
        -2 < wb[0] < 2 and -2 < wb[1] < 2)
    term_bad = (F(2), F(-1), F(0))         # gradient +1
    out["perturbed_term_fails"] = (
        f_eval(pencil, w) != term_bad[0] * w[0]
        + term_bad[1] * w[1] + term_bad[2])
    comp_a = {"real_walls": [(F(1), F(-1), F(0))],
              "term_map": {0: (F(0), F(0), F(0)),
                           1: (F(1), F(-1), F(0))}}
    comp_b = {"real_walls": [(F(0), F(1), F(0)),
                             (F(1), F(-1), F(0))],
              "term_map": {0: (F(0), F(0), F(0)),
                           1: (F(1), F(-1), F(0)),
                           3: (F(1), F(-1), F(0))}}
    out["wall_perturbation_breaks_agreement"] = (
        serialize_complex(comp_a) != serialize_complex(comp_b))
    return out


# ---- measurement ------------------------------------------------------
def measure(subset):
    """Returns (rec, timings): rec = the DETERMINISTIC CORE
    (byte-stable across repeated in-process runs); timings =
    pass-1 CPU measurements (excluded from the P-DET
    comparison per AMENDMENT 3)."""
    rec = {"probe": "P-C44",
           "mode": "smoke" if subset else "full",
           "z3_version": Z3_VERSION,
           "controls": {}, "gates": {}, "nets": [], "stats": {}}
    timings = {"nets": [], "cpu_s": None}
    nets, loader_ok = load_universe()
    rec["gates"]["loader_ok"] = loader_ok

    red = red_controls()
    rec["controls"]["C2-C3-red"] = red
    rec["gates"]["controls_pass"] = all(red.values())

    sel = list(nets.items())
    if subset:
        first_nu = f"nu-{M13.WS[0]}|{M13.DS[0]}|{M13.NUS[0]}"
        # AMENDMENT 6: the all-patterns-empty degenerate net
        # (requires NUS to contain 0 — the smoke fails loudly
        # if the registered universe ever drops it)
        deg_nu = f"nu-{M13.WS[0]}|{M13.DS[0]}|0"
        sel = [item for item in sel
               if item[0] in ("pencil", "pencil2", first_nu,
                              deg_nu)]

    fails = []
    for tag, net in sel:
        t0 = time.process_time()
        try:
            mach = machinery_complex(net)
        except Exception as e:
            fails.append({"tag": tag,
                          "error": f"R.build failure: {e}"})
            continue
        t_r = time.process_time() - t0
        t0 = time.process_time()
        try:
            smtc = smt_extract(net)
        except AssertionError as e:
            fails.append({"tag": tag, "error": f"SMT arm: {e}"})
            continue
        t_s = time.process_time() - t0
        agree = (smtc["real_walls"] == mach["real_walls"]
                 and serialize_complex(smtc)
                 == serialize_complex(mach))
        pencil_ok = True
        pencil2_ok = True
        if tag == "pencil":
            want = json.dumps(PENCIL_EXPECTED, sort_keys=True)
            pencil_ok = (serialize_complex(smtc) == want
                         and serialize_complex(mach) == want)
        if tag == "pencil2":
            want = json.dumps(PENCIL2_EXPECTED, sort_keys=True)
            pencil2_ok = (serialize_complex(smtc) == want
                          and serialize_complex(mach) == want)
        rec["nets"].append({
            "tag": tag, "sizes": [int(s) for s in net.sizes],
            "native_box_M": fstr(mach["native_box_M"]),
            "walls_stored": mach["walls_stored"],
            "pieces_stored": mach["pieces_stored"],
            "walls_real": len(smtc["real_walls"]),
            "n_unit_patterns": smtc["n_unit_patterns"],
            "n_realized": smtc["n_realized"],
            "n_empty_proven": smtc["n_empty_proven"],
            "proof_total_chars": smtc["proof_total_chars"],
            "proof_sha16": smtc["proof_sha16"],
            "n_h1_feasible": smtc["n_h1_feasible"],
            "n_cand_lines": smtc["n_cand_lines"],
            "n_cells_realized": smtc["n_cells_realized"],
            "n_cell_queries": smtc["n_cell_queries"],
            "n_real_pattern_keys": smtc["n_real_pattern_keys"],
            "agree": agree, "pencil_ok": pencil_ok,
            "pencil2_ok": pencil2_ok,
        })
        timings["nets"].append({
            "tag": tag,
            "t_R_ms": str(int(round(t_r * 1000))),
            "t_SMT_ms": str(int(round(t_s * 1000))),
        })
        if not agree:
            fails.append({"tag": tag,
                          "error": "COMPLEXES DISAGREE"})
        if tag == "pencil" and not pencil_ok:
            fails.append({"tag": tag, "error": "PENCIL MISMATCH"})
        if tag == "pencil2" and not pencil2_ok:
            fails.append({"tag": tag,
                          "error": "PENCIL-2 MISMATCH"})
    rec["gates"]["fails"] = fails
    rec["gates"]["n_fails"] = len(fails)

    # C4: solver reproducibility (byte-identical repeat, both arms)
    pn = nets["pencil"]
    c1 = serialize_complex(smt_extract(pn))
    c2 = serialize_complex(smt_extract(pn))
    m1 = serialize_complex(machinery_complex(pn))
    m2 = serialize_complex(machinery_complex(pn))
    rec["gates"]["repro_smt"] = (c1 == c2)
    rec["gates"]["repro_mach"] = (m1 == m2)

    if not subset:
        cross = []
        for n, t in zip(rec["nets"], timings["nets"]):
            if n["tag"].startswith("tr-"):
                tr = max(F(int(t["t_R_ms"]), 1000), F(1, 1000))
                cross.append({
                    "tag": n["tag"],
                    "t_R_ms": t["t_R_ms"], "t_SMT_ms": t["t_SMT_ms"],
                    "SMT_over_R": fstr(
                        F(int(t["t_SMT_ms"]), 1000) / tr)})
        # AMENDMENT 5 (X-H44 diagnosis 2026-11-22): the crossover
        # table carries per-pass CPU timings — it lives in the
        # timings channel (excluded from P-DET per AMENDMENT 3,
        # reported via timings_pass1.crossover), NEVER in rec.
        timings["crossover"] = cross
    # AMENDMENT 5 structural guard (both modes): the P-DET-compared
    # record must contain no timing fields. Fires at pass 1 (~270 s)
    # instead of a silent cross-pass divergence after 542 s.
    assert "_ms" not in json.dumps(rec, sort_keys=True), \
        "AMENDMENT 5: timing field leaked into the deterministic core"
    return rec, timings


def main():
    t0 = time.time()
    print(f"[P-C44] pins verified; machinery + Z3 {Z3_VERSION} "
          f"loaded", flush=True)

    if SMOKE_ONLY:
        n_checks = 0

        def check(cond, label):
            nonlocal n_checks
            n_checks += 1
            print(f"{'ok ' if cond else 'FAIL'} {label}", flush=True)
            return bool(cond)

        rec, _ = measure(subset=True)
        g = rec["gates"]
        check(g["loader_ok"], "S1 loader controls")
        red = rec["controls"]["C2-C3-red"]
        check(red["true_witness_passes"]
              and red["perturbed_witness_box_fails"]
              and red["perturbed_term_fails"],
              "S2 C2 RED witness/term controls")
        check(red["wall_perturbation_breaks_agreement"],
              "S3 C3 RED wall comparator")
        pn = [n for n in rec["nets"] if n["tag"] == "pencil"]
        check(bool(pn) and pn[0]["pencil_ok"],
              "S4 C1 pencil == frozen hand object (both arms)")
        check(bool(pn) and pn[0]["agree"],
              "S5 pencil arms AGREE")
        p2 = [n for n in rec["nets"] if n["tag"] == "pencil2"]
        check(bool(p2) and p2[0]["pencil2_ok"],
              "S4b pencil-2 (C3) == frozen hand object (both arms)")
        check(bool(p2) and p2[0]["agree"],
              "S5b pencil-2 arms AGREE")
        nu1 = [n for n in rec["nets"] if n["tag"].startswith("nu-")]
        check(bool(nu1) and nu1[0]["agree"],
              "S6 first nu-net arms AGREE")
        check(all(n["n_empty_proven"] > 0
                  and n["proof_total_chars"] > 0
                  for n in rec["nets"]),
              "S7 UNSAT proofs present per net (nonempty)")
        check(g["n_fails"] == 0,
              "S8 no extraction failures (subset)")
        check(g["repro_smt"] and g["repro_mach"],
              "S9 C4 reproducibility byte-identical (both arms)")
        r1 = json.dumps(measure(subset=True)[0], sort_keys=True)
        r2 = json.dumps(measure(subset=True)[0], sort_keys=True)
        check(r1 == r2, "S10 P-DET deterministic core identical")
        check("_ms" not in r1 and "crossover" not in rec["stats"],
              "S11 P-DET core carries no timing fields (AMENDMENT 5)")
        deg_nu = f"nu-{M13.WS[0]}|{M13.DS[0]}|0"
        deg = [n for n in rec["nets"] if n["tag"] == deg_nu]
        check(bool(deg) and deg[0]["agree"]
              and deg[0]["walls_real"] == 1
              and deg[0]["n_cells_realized"] == 2,
              "S12 all-patterns-empty degenerate net arms AGREE "
              "(AMENDMENT 6)")
        print(f"[P-C44] SMOKE: {n_checks} checks, "
              f"cpu {time.process_time():.1f}s, "
              f"wall {time.time()-t0:.1f}s", flush=True)
        return 0

    r1, tim1 = measure(subset=False)
    print(f"[P-C44] pass 1 done, cpu {time.process_time():.1f}s",
          flush=True)
    r2, _ = measure(subset=False)
    print(f"[P-C44] pass 2 done, cpu {time.process_time():.1f}s",
          flush=True)
    if json.dumps(r1, sort_keys=True) != json.dumps(r2,
                                                    sort_keys=True):
        print("X-H44: P-DET divergence", flush=True)
        return 1

    bad = []
    if not r1["gates"]["loader_ok"]:
        bad.append("loader")
    if not r1["gates"]["controls_pass"]:
        bad.append("controls")
    if not (r1["gates"]["repro_smt"] and r1["gates"]["repro_mach"]):
        bad.append("repro")
    if r1["gates"]["n_fails"] > 0:
        bad.append(f"fails:{r1['gates']['n_fails']}")
    if bad:
        print(f"X-H44: gate failures: {bad}", flush=True)
        with open(OUTJSON, "w") as fh:
            fh.write(json.dumps({"measurement": r1,
                                 "timings_pass1": tim1},
                                sort_keys=True))
        return 1

    with open(OUTJSON, "w") as fh:
        fh.write(json.dumps({"measurement": r1,
                             "timings_pass1": tim1}, sort_keys=True))

    lines = ["# P-C44 report — SMT proof-carrying extraction (H044)",
             ""]
    for n, t in zip(r1["nets"], tim1["nets"]):
        lines.append(
            f"- {n['tag']}: t_R {t['t_R_ms']}ms, t_SMT "
            f"{t['t_SMT_ms']}ms, walls {n['walls_real']} "
            f"(stored {n['walls_stored']}), cells "
            f"{n['n_cells_realized']} (queries "
            f"{n['n_cell_queries']}), patterns "
            f"{n['n_realized']} realized + "
            f"{n['n_empty_proven']} UNSAT-proven "
            f"({n['proof_total_chars']} proof chars), keys "
            f"{n['n_real_pattern_keys']}, "
            f"agree={n['agree']}")
    lines += ["", "Crossover (SMT/R): " + "; ".join(
                  f"{c['tag']} {c['SMT_over_R']}"
                  for c in tim1.get("crossover", [])),
              "P-DET: two in-process passes of the deterministic "
              "core byte-identical.",
              f"CPU {time.process_time():.1f}s; wall "
              f"{time.time()-t0:.1f}s.",
              "", "Adjudication vs W-H44/K-H44/X-H44 per skeleton "
              "§6 (lean, first-hand, from results-h044.json)."]
    with open(REPORT, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("[P-C44] DONE: " + "; ".join(
        f"{n['tag']} agree={n['agree']}" for n in r1["nets"]),
        flush=True)
    return 0


if __name__ == "__main__":
    try:
        rc = main()
        if time.process_time() > CEILING_S:
            print(f"X-H44: process_time ceiling {CEILING_S}s "
                  f"exceeded", flush=True)
            rc = 1
        sys.exit(rc)
    except SystemExit:
        raise
    except Exception:
        traceback.print_exc()
        sys.exit(2)
