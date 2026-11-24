#!/usr/bin/env python3
"""M007 §6.7 probe 7 (2026-11-19/20): the per-level
completeness lemmas (bias-affine case) machine-exercised —
pre-registered predictions for the §6.7(I) architecture.

The (I) theorem (to be registered in the note): clean case,
BIAS-AFFINE data; if dim R_M is not locally constant at θ₀
then some node margin of the θ₀-anchored recursion tree is
not locally constant at θ₀ and FIRES (nonzero one-sided
directional slope, possibly infinite). Its lemmas, each
machine-exercised here on exact minimal instances (hand-built
systems, Fractions, no randomness, no grids):

L-I2 (slice-lemma, bias case): with a θ-independent gradient
matrix G of the stack, the restricted gradient of every
entry on the moving slice is θ-INDEPENDENT, so the
branch-hosting set {e : restricted gradient ≠ 0} is locally
constant, and the remaining entries are slice-CONSTANTS
with affine-in-θ values α_e(θ) — vacuous exactly where
α_e(θ) = 0 (σ-signed), never tight where kept.
[L-I2 is what closes the "θ-varying NV set" gap (a) of the
session-20 addendum — in the bias case.]

L-F2-reaudit: the REGISTERED F2 vacuity test is
value-based ("restricted form ≡ 0"), which KEEPS violated
slice-constants in the min — the taxonomy "t < 0 ⟺ empty"
survives. A gradient-only test would be WRONG: it drops
violated constants and reads a positive margin over an
EMPTY region. [B-part demonstrates the trap exactly; this
was the trap the main agent fell into in this window's own
derivation and caught at pre-registration time.]

L-I1 (cone/segment firing): a node margin (registered
convention) that is not locally constant at θ₀ has some
direction with nonzero one-sided slope — along any segment
to a differing point the margin is concave PL on the open
segment (fixed kept-set on a fixed α-sign sector), so the
first-piece slope is nonzero, or the value JUMPS at θ₀
(infinite slope). [C-part exercises the PL slopes on direct
max-min LPs; B/D exercise the jump case.]

L-leaf: at a 0-dim slice (a moving point x*(θ) = −G⁻¹c(θ),
AFFINE in θ in the bias case) the margin is never 0 (kept
constants are ≠ 0); dim flips ⟺ some σ α_e crosses 0, with
∇(σ α_e) ≠ 0, and the explicit firing direction is
w = −∇(σ α_e), slope infinite. [D-part.]

L-root (H1 smoke test): a bias-affine root family whose
pair margin s is affine in t: s ≢ 0 at the wall θ₀ with
two-sided slope ≠ 0, dims (2,1,2)-with-empty-left as
predicted. [E-part.]

PRE-REGISTERED PREDICTIONS (all derived by hand before the
run; docstring + output preserve any pre-use fixes):

A (L-I2; stack g = x1 − t, slice {x1 = t}, x0(t) = (t,0),
   Z = [(0,1)]; entries e1 = x2 (σ+1), e2 = x1 (σ+1)):
  A1  e1 restricted: non-constant at every t (values at
      slice points (t,0),(t,1) differ: 0 vs 1);
  A2  e2 restricted: CONSTANT at every t with value
      α2(t) = t exactly (values at the two points equal and
      == t);
  A3  vacuity (restricted form ≡ 0): e2 vacuous iff t == 0;
      e1 never vacuous (t ∈ {−1/2,−1/4,0,1/4,1/2}).

B (node taxonomy battery; SAME system as A; node margin
   t_node(t) := max over slice∩box of min over
   non-vacuous σ-signed entries, incl. box):
  B1  t_node(−1/4) = −1/4; t_node(0) = 1; t_node(1/4) =
      1/4  [at t=0 e2 is vacuous (dropped); at t=±1/4 e2 is
      a kept constant capping the min at t];
  B2  region dims (machinery): t=−1/4: None (empty); t=0:
      1 (= k, FULL-dim in the slice); t=1/4: 1;
  B3  taxonomy consistency: t_node > 0 ⟺ dim k;
      t_node < 0 ⟺ empty — at all three t;
  B4  FIRING at θ₀ = 0 (dim flips 1 ↔ None; t_node
      DISCONTINUOUS at 0): one-sided slope in direction −1:
      |t_node(−ε) − t_node(0)|/ε = (1+ε)/ε: at ε=1/8: 9;
      at ε=1/4: 5  (→ −∞; nonzero = fires);
  B5  THE TRAP: a gradient-only vacuity test (drop e iff
      restricted GRADIENT = 0) gives t_wrong(−1/4) = 1 > 0
      — reading "dim k" over an EMPTY region — and
      t_wrong(1/4) = 1 ≠ registered 1/4 (cap lost). The
      registered value-based test gets both right.

C (L-I1 PL firing; direct max-min LPs over x ∈ [0,1]):
  C1  v(θ) = max_x min(x−θ1, θ2−x): v(0,0) = 0; along rays:
      v(λ,0) = −λ/2, v(0,λ) = +λ/2, v(λ,λ) = 0 for
      λ ∈ {1/8, 1/4} (first-piece slopes −1/2, +1/2, 0 —
      firing exists; the (1,1) direction is silent);
  C2  capped v2 = max_x min(x−θ1, θ2−x, cap(θ)): at (0,0)
      with cap = 1+θ1, identical to C1 (cap inactive); at
      (0,1) with cap = θ1+θ2−3/4 = 1/4 the CAP is the active
      piece (crossing value 1/2 > 1/4): v2(0,1) = 1/4;
      v2(δ,1) = v2(0,1+δ) = 1/4+δ (slopes +1, +1);
      v2(1/8,7/8) = 1/4 (silent level direction (1,−1)) —
      the active-piece gradient read off exactly. [Pre-use
      corrected: the first instantiation at (−1,0) had its
      crossing OUTSIDE the box, so the wall bound instead —
      see the probe-iteration record.]

D (L-leaf; stack {x1 = 0, x2 = t}, x*(t) = (0,t); entry
   C = x1 + x2 − 1/2 (σ+1), box):
  D1  leaf margin t_leaf(3/8) = −1/8; t_leaf(1/2) = 3/2
      (C vacuous at t = 1/2, dropped); t_leaf(5/8) = 1/8;
  D2  dims: t=3/8: None; t=1/2: 0; t=5/8: 0;
  D3  firing at θ₀ = 1/2 (dim flips None ↔ 0): the crossing
      constant σ α_C(t) = t − 1/2 has ∇ = +1 ⟹ predicted
      direction −1; slope magnitude |t_leaf(θ₀−ε) −
      t_leaf(θ₀)|/ε at ε=1/8: 13; at ε=1/4: 7 (→ −∞).

E (L-root / H1 smoke test; pair (A,B) = (x1, x1−t),
   σ = (+1,−1), M' = box (clean, dim 2 ∀t); region
   {0 ≤ x1 ≤ t} ∩ box):
  E1  s(t) = max over box of min(x1, t−x1) = t/2 at
      t ∈ {−1/2,−1/4,0,1/4,1/2} → (−1/4,−1/8,0,1/8,1/4)
      (AFFINE in t — the bias-case concave-PL margin at
      its simplest);
  E2  dims: (None, None, 1, 2, 2);
  E3  two-sided slope s(±ε)/ε = 1/2 exactly at ε ∈
      {1/4, 1/2} — the H1 derivative exists and is nonzero
      (fires; the (Dε) criterion);
  E4  taxonomy: s > 0 ⟺ dim 2; s = 0 ∧ nonempty ⟹ dim 1;
      s < 0 ⟺ empty — at all five t.

Output preserved in m007_sidefree_probe7-output.txt.

Probe-iteration record (honest, pre-use fixes; the docstring
and both outputs preserve everything). First run: D-part and
E-part ALL PASS; B-part (taxonomy + trap) ALL PASS; two
helper bugs caught and fixed pre-use, neither a math error:
(1) frame_ok's kernel check evaluated the full AFFINE stack
form at the direction vector z (a point-valuation) instead of
testing gradient·z = 0 — it silently passed only at t = 0
(constant −t = 0) and wrongly skipped A1–A3 at t ≠ 0;
(2) vC's first constraint x − θ1 ≥ v was coded with rhs −θ1
instead of +θ1, replacing the crossing LP by v ≤ min(x + θ1,
θ2 − x) (max at x = 0, not at the crossing). (3) A
PREDICTION error (distinct from the helper bugs): the C2
cap-active instance was first instantiated at (−1, 0), whose
crossing x* = (θ1+θ2)/2 lies outside the box [0,1] — the
θ2-side wall binds (value 0), not the cap; recomputed
first-hand and moved to (0, 1) with cap θ1+θ2−3/4. All
outputs preserved; the A/B/D/E predictions were correct as
first derived and passed unchanged.
"""

import importlib.util
import os
import sys
from fractions import Fraction as F
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


M = _load("m008run2", os.path.join(HERE, "m008_d3_scanner.py"))


def check(label, ok, fails):
    print(f"   {label}: {'PASS' if ok else 'FAIL'}")
    if not ok:
        fails.append(label)
    return fails


def _solve_square(Amat, bvec):
    n = len(bvec)
    Aa = [row[:] + [bvec[i]] for i, row in enumerate(Amat)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if Aa[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        Aa[col], Aa[piv] = Aa[piv], Aa[col]
        pv = Aa[col][col]
        Aa[col] = [v / pv for v in Aa[col]]
        for r in range(n):
            if r != col and Aa[r][col] != 0:
                f = Aa[r][col]
                Aa[r] = [a - f * c for a, c in zip(Aa[r], Aa[col])]
    return [Aa[r][n] for r in range(n)]


def lp_max(obj, cons):
    """max obj.y s.t. c.y >= k. Exact vertex enumeration."""
    n = len(obj)
    best = None
    feas = False
    for idxs in combinations(range(len(cons)), n):
        y = _solve_square([list(cons[i][0]) for i in idxs],
                          [cons[i][1] for i in idxs])
        if y is None:
            continue
        if all(sum(c * v for c, v in zip(cc, y)) >= kk
               for (cc, kk) in cons):
            feas = True
            val = sum(c * v for c, v in zip(obj, y))
            if best is None or val > best:
                best = val
    return best if feas else None


# ---- slice machinery (L-I2) -------------------------------------------

def eval_form(form, x):
    """form = (a1..ad, c): value a.x + c."""
    return sum(a * xi for a, xi in zip(form[:-1], x)) + form[-1]


def restrict(form, x0, Z):
    """Restricted form on the slice {x = x0 + sum_j w_j Z[j]}.
    Returns (grad, const): value = grad.w + const."""
    d = len(form) - 1
    grad = tuple(sum(form[k] * z[k] for k in range(d)) for z in Z)
    const = eval_form(form, x0)
    return grad, const


def frame_ok(stack_forms, x0, Z):
    """Machine-verify the hand-provided slice frame: x0 on the
    slice (stack forms vanish at x0), Z in the kernel (the
    GRADIENT part of each stack form vanishes on each
    direction — z is a direction, not a point; [pre-use fix:
    the first version evaluated the full affine form at z,
    which wrongly failed for t ≠ 0]), and #Z = d − #stack
    (kernel spanning, by count + independence via rank)."""
    d = len(stack_forms[0]) - 1
    if any(eval_form(g, x0) != 0 for g in stack_forms):
        return False
    for z in Z:
        if any(sum(g[k] * z[k] for k in range(d)) != 0
               for g in stack_forms):
            return False
    if len(Z) != d - len(stack_forms):
        return False
    # independence of Z (exact Gaussian rank)
    rows = [list(z) for z in Z]
    rank = 0
    cols = list(range(d))
    for col in cols:
        piv = None
        for r in range(rank, len(rows)):
            if rows[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        pv = rows[rank][col]
        rows[rank] = [v / pv for v in rows[rank]]
        for r in range(len(rows)):
            if r != rank and rows[r][col] != 0:
                f = rows[r][col]
                rows[r] = [a - f * b for a, b in
                           zip(rows[r], rows[rank])]
        rank += 1
    return rank == len(Z)


def node_margin(entries, x0, Z):
    """Registered F2-style node margin: max over slice∩box of
    min over NON-vacuous (restricted form ≢ 0) σ-signed
    entries. Vacuity is VALUE-BASED (grad = 0 AND const = 0).
    Returns None if the kept set is empty (not hit here)."""
    k = len(Z)
    nv = []
    for (fid, form, sg) in entries:
        grad, const = restrict(form, x0, Z)
        if any(g != 0 for g in grad) or const != 0:
            nv.append((fid, sg, grad, const))
    if not nv:
        return None
    # LP: variables w (k) + v; constraints sg*(grad.w + c) - v >= 0
    cons = []
    for (fid, sg, grad, const) in nv:
        coef = tuple(sg * g for g in grad) + (F(-1),)
        cons.append((coef, -sg * const))
    obj = tuple([F(0)] * k) + (F(1),)
    return lp_max(obj, cons)


def vacuity(entries, x0, Z):
    """{fid: 'vac' or 'kept'} by the REGISTERED value-based
    test, plus the gradient-only variant for the trap demo."""
    reg, wrong = {}, {}
    for (fid, form, sg) in entries:
        grad, const = restrict(form, x0, Z)
        reg[fid] = ("vac" if (not any(grad) and const == 0)
                    else "kept")
        wrong[fid] = ("vac" if not any(grad) else "kept")
    return reg, wrong


def dim_of(entries, d):
    """Region dim via the m008 machinery."""
    dim, pts = M.dim_pts(M.to_cons(entries), d)
    return dim


# ---- the systems --------------------------------------------------------

def sysA_entries():
    """Node system A/B: stack g = x1 − t (σ± pair); entries
    e1 = x2 >= 0, e2 = x1 >= 0, box."""
    return (lambda t: [
        ("g", (F(1), F(0), F(-t)), F(1)),
        ("g", (F(1), F(0), F(-t)), F(-1)),
        ("e1", (F(0), F(1), F(0)), F(1)),
        ("e2", (F(1), F(0), F(0)), F(1)),
    ] + M.box_entries(2))


def sysD_entries():
    """Leaf system D: stack {x1 = 0, x2 = t}; entry
    C = x1 + x2 − 1/2 >= 0, box."""
    return (lambda t: [
        ("g1", (F(1), F(0), F(0)), F(1)),
        ("g1", (F(1), F(0), F(0)), F(-1)),
        ("g2", (F(0), F(1), F(-t)), F(1)),
        ("g2", (F(0), F(1), F(-t)), F(-1)),
        ("C", (F(1), F(1), F(-1, 2)), F(1)),
    ] + M.box_entries(2))


def part_A(fails):
    print("Part A: L-I2 slice-lemma (bias case)")
    Z = [(F(0), F(1))]
    e1 = (F(0), F(1), F(0))
    e2 = (F(1), F(0), F(0))
    for t in (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2)):
        x0 = (t, F(0))
        if not frame_ok([(F(1), F(0), F(-t))], x0, Z):
            fails = check(f"A-frame t={t}", False, fails)
            continue
        # A1: e1 non-constant on the slice (values differ)
        v1a = eval_form(e1, (t, F(0)))
        v1b = eval_form(e1, (t, F(1)))
        fails = check(f"A1 t={t}: e1 non-constant on slice",
                      v1a != v1b, fails)
        # A2: e2 slice-CONSTANT with value t
        v2a = eval_form(e2, (t, F(0)))
        v2b = eval_form(e2, (t, F(1)))
        fails = check(
            f"A2 t={t}: e2 slice-constant, value == t",
            v2a == v2b == t, fails)
        # A3: vacuity
        g1, c1 = restrict(e1, x0, Z)
        g2, c2 = restrict(e2, x0, Z)
        vac1 = (not any(g1)) and c1 == 0
        vac2 = (not any(g2)) and c2 == 0
        fails = check(
            f"A3 t={t}: e2 vacuous iff t == 0; e1 never",
            vac2 == (t == 0) and not vac1, fails)
    return fails


def part_B(fails):
    print("Part B: node taxonomy battery + the value-based-"
          "vacuity trap")
    Z = [(F(0), F(1))]
    want_margin = {F(-1, 4): F(-1, 4), F(0): F(1),
                   F(1, 4): F(1, 4)}
    want_dim = {F(-1, 4): None, F(0): 1, F(1, 4): 1}
    for t in (F(-1, 4), F(0), F(1, 4)):
        entries = sysA_entries()(t)
        x0 = (t, F(0))
        m = node_margin(entries, x0, Z)
        fails = check(
            f"B1 t={t}: node margin {m} "
            f"(want {want_margin[t]})",
            m == want_margin[t], fails)
        dim = dim_of(entries, 2)
        fails = check(
            f"B2 t={t}: region dim {dim} (want {want_dim[t]})",
            dim == want_dim[t], fails)
        # B3: taxonomy consistency
        ok = ((m > 0 and dim == 1) or (m < 0 and dim is None))
        fails = check(
            f"B3 t={t}: t_node > 0 ⟺ dim k; < 0 ⟺ empty",
            ok, fails)
    # B4: firing at 0 (jump; slope magnitude (1+e)/e)
    for eps in (F(1, 8), F(1, 4)):
        m0 = node_margin(sysA_entries()(F(0)), (F(0), F(0)), Z)
        me = node_margin(sysA_entries()(F(-eps)),
                         (F(-eps), F(0)), Z)
        slope = (me - m0) / eps
        want = -(F(1) + eps) / eps
        fails = check(
            f"B4 ε={eps}: firing slope {slope} (want {want})",
            slope == want and slope != 0, fails)
    # B5: the trap — gradient-only vacuity misreads
    t = F(-1, 4)
    entries = sysA_entries()(t)
    x0 = (t, F(0))
    reg, wrong = vacuity(entries, x0, Z)
    # registered: e2 kept (restricted form ≡ −1/4 ≠ 0)
    fails = check("B5: registered test KEEPS e2 at t=−1/4",
                  reg["e2"] == "kept", fails)
    # gradient-only: e2 dropped -> margin 1 over an empty region
    m_wrong = node_margin(
        [(fid, form, sg) for (fid, form, sg) in entries
         if wrong[fid] == "kept"], x0, Z)
    fails = check(
        f"B5: gradient-only margin at t=−1/4 = {m_wrong} "
        f"(wrongly > 0; region is EMPTY)",
        m_wrong == F(1) and m_wrong > 0
        and dim_of(entries, 2) is None, fails)
    t = F(1, 4)
    entries = sysA_entries()(t)
    x0 = (t, F(0))
    reg, wrong = vacuity(entries, x0, Z)
    m_wrong = node_margin(
        [(fid, form, sg) for (fid, form, sg) in entries
         if wrong[fid] == "kept"], x0, Z)
    m_reg = node_margin(entries, x0, Z)
    fails = check(
        f"B5: gradient-only at t=+1/4 loses the cap: "
        f"{m_wrong} vs registered {m_reg}",
        m_wrong == F(1) and m_reg == F(1, 4), fails)
    return fails


def vC(theta1, theta2, cap=None):
    """max_{x∈[0,1]} min(x−θ1, θ2−x [, cap]). LP on (x,v)."""
    cons = [
        ((F(1), F(-1)), theta1),       # x − θ1 ≥ v  [pre-use
        # fix: the rhs sign was −θ1 in the first version]
        ((F(-1), F(-1)), -theta2),     # θ2 − x ≥ v
        ((F(1), F(0)), F(0)),          # x ≥ 0
        ((F(-1), F(0)), F(-1)),        # x ≤ 1
    ]
    if cap is not None:
        cons.append(((F(0), F(-1)), -cap))   # cap ≥ v
    return lp_max((F(0), F(1)), cons)


def part_C(fails):
    print("Part C: L-I1 cone/segment PL firing (direct LPs)")
    # C1
    fails = check("C1: v(0,0) = 0",
                  vC(F(0), F(0)) == F(0), fails)
    for lam in (F(1, 8), F(1, 4)):
        fails = check(
            f"C1 λ={lam}: v(λ,0) = −λ/2",
            vC(lam, F(0)) == -lam / 2, fails)
        fails = check(
            f"C1 λ={lam}: v(0,λ) = +λ/2",
            vC(F(0), lam) == lam / 2, fails)
        fails = check(
            f"C1 λ={lam}: v(λ,λ) = 0 (silent direction)",
            vC(lam, lam) == F(0), fails)
    # C2: capped variant
    fails = check(
        "C2: v2(0,0) = 0 (cap inactive)",
        vC(F(0), F(0), cap=F(1)) == F(0), fails)
    for lam in (F(1, 8), F(1, 4)):
        fails = check(
            f"C2 λ={lam}: v2(λ,0) = −λ/2",
            vC(lam, F(0), cap=F(1) + lam) == -lam / 2, fails)
    # C2 at (0, 1): the cap θ1+θ2−3/4 = 1/4 is the ACTIVE
    # piece (crossing value (θ2−θ1)/2 = 1/2 > 1/4, so the cap
    # binds on a neighborhood): v2 = θ1+θ2−3/4 locally, with
    # gradients (1,1) and silent level direction (1,−1).
    # [Pre-use correction: the first version instantiated this
    # at (−1, 0), where the crossing x* = (θ1+θ2)/2 < 0 lies
    # OUTSIDE the box [0,1] — the θ2-side wall binds there
    # (value 0), not the cap; recomputed first-hand, the
    # instance moved to (0,1). The machine was right.]
    fails = check(
        "C2: v2(0,1) = 1/4 (cap active)",
        vC(F(0), F(1), cap=F(1, 4)) == F(1, 4), fails)
    for d in (F(1, 8), F(1, 16)):
        fails = check(
            f"C2 δ={d}: v2(δ,1) = 1/4+δ (slope +1 in θ1)",
            vC(d, F(1), cap=d + F(1, 4)) == F(1, 4) + d,
            fails)
        fails = check(
            f"C2 δ={d}: v2(0,1+δ) = 1/4+δ (slope +1 in θ2)",
            vC(F(0), F(1) + d, cap=F(1, 4) + d)
            == F(1, 4) + d, fails)
    fails = check(
        "C2: v2(1/8,7/8) = 1/4 (silent level direction (1,−1))",
        vC(F(1, 8), F(7, 8), cap=F(1, 4)) == F(1, 4), fails)
    # C2 cap-INACTIVE case preserved from the first version:
    fails = check(
        "C2: v2(−1,1/4) = 0 (wall binds at the box boundary)",
        vC(F(-1), F(1, 4), cap=F(0)) == F(0), fails)
    return fails


def part_D(fails):
    print("Part D: L-leaf firing (moving point, crossing "
          "constant)")
    Z = []   # 0-dim slice
    want_margin = {F(3, 8): F(-1, 8), F(1, 2): F(3, 2),
                   F(5, 8): F(1, 8)}
    want_dim = {F(3, 8): None, F(1, 2): 0, F(5, 8): 0}
    for t in (F(3, 8), F(1, 2), F(5, 8)):
        entries = sysD_entries()(t)
        x0 = (F(0), t)
        # frame check: stack {x1 = 0, x2 = t} -> x0 is THE point
        if not frame_ok([(F(1), F(0), F(0)),
                         (F(0), F(1), F(-t))], x0, Z):
            fails = check(f"D-frame t={t}", False, fails)
            continue
        m = node_margin(entries, x0, Z)
        fails = check(
            f"D1 t={t}: leaf margin {m} (want {want_margin[t]})",
            m == want_margin[t], fails)
        dim = dim_of(entries, 2)
        fails = check(
            f"D2 t={t}: leaf dim {dim} (want {want_dim[t]})",
            dim == want_dim[t], fails)
    # D3: firing at θ0 = 1/2 — predicted direction −∇(σ α_C)
    # σ α_C(t) = t − 1/2: ∇ = +1 ⟹ direction −1; slope magnitudes
    want_slope = {F(1, 8): F(13), F(1, 4): F(7)}
    m0 = node_margin(sysD_entries()(F(1, 2)), (F(0), F(1, 2)),
                     Z)
    for eps in (F(1, 8), F(1, 4)):
        me = node_margin(sysD_entries()(F(1, 2) - eps),
                         (F(0), F(1, 2) - eps), Z)
        slope = (me - m0) / eps
        fails = check(
            f"D3 ε={eps}: firing slope {slope} "
            f"(want {want_slope[eps]}; direction −1)",
            slope == -want_slope[eps], fails)
    return fails


def part_E(fails):
    print("Part E: L-root / H1 smoke test (bias pair family)")
    # s(t) = max over box of min(x1, t−x1); LP on (x1,x2,v)
    def s_val(t):
        cons = [
            ((F(1), F(0), F(-1)), F(0)),     # x1 ≥ v
            ((F(-1), F(0), F(-1)), -t),      # t − x1 ≥ v
            ((F(1), F(0), F(0)), F(-2)),
            ((F(-1), F(0), F(0)), F(-2)),
            ((F(0), F(1), F(0)), F(-2)),
            ((F(0), F(-1), F(0)), F(-2)),
        ]
        return lp_max((F(0), F(0), F(1)), cons)

    want_s = {F(-1, 2): F(-1, 4), F(-1, 4): F(-1, 8),
              F(0): F(0), F(1, 4): F(1, 8), F(1, 2): F(1, 4)}
    want_dim = {F(-1, 2): None, F(-1, 4): None, F(0): 1,
                F(1, 4): 2, F(1, 2): 2}
    for t in (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2)):
        s = s_val(t)
        fails = check(
            f"E1 t={t}: s = {s} (want {want_s[t]})",
            s == want_s[t], fails)
        entries = [
            ("A", (F(1), F(0), F(0)), F(1)),
            ("B", (F(1), F(0), F(-t)), F(-1)),
        ] + M.box_entries(2)
        dim = dim_of(entries, 2)
        fails = check(
            f"E2 t={t}: dim = {dim} (want {want_dim[t]})",
            dim == want_dim[t], fails)
        # E4: taxonomy
        ok = ((s > 0 and dim == 2) or
              (s == 0 and dim == 1) or
              (s < 0 and dim is None))
        fails = check(f"E4 t={t}: s-dim taxonomy", ok, fails)
    # E3: two-sided slope 1/2
    for eps in (F(1, 4), F(1, 2)):
        fails = check(
            f"E3 ε={eps}: s(ε)/ε = 1/2",
            s_val(eps) / eps == F(1, 2), fails)
        fails = check(
            f"E3 ε={eps}: s(−ε)/(−ε) = 1/2 (two-sided!)",
            s_val(-eps) / (-eps) == F(1, 2), fails)
    return fails


def main():
    print("M007 §6.7 probe 7: per-level completeness lemmas "
          "(pre-registered predictions in the module docstring)")
    fails = []
    fails = part_A(fails)
    fails = part_B(fails)
    fails = part_C(fails)
    fails = part_D(fails)
    fails = part_E(fails)
    print()
    print("RESULT: " + ("ALL PASS" if not fails
                        else "FAIL " + str(fails)))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
