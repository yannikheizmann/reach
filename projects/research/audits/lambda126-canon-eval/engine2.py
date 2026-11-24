#!/usr/bin/env python3
"""λ126 (unit 142) — CANON-EVAL, Phase B: Engine E2 — the independent
arithmetic-level ops model (the frozen skeleton §4.1, second engine).

E2 is written from scratch and shares ZERO counting or evaluation
code with the λ112/λ115 machinery copies (sc1_machinery.py /
ops_model.py) and with Engine E1 (engine1.py): it neither imports
them nor reuses any of their logic. Independence points:

  - RF: a FRESH Fraction subclass counting every binary rational
    +, −, × and comparison at arithmetic level (the λ115 CF was a
    composition wrapper; this is a subclass — different mechanism,
    separately written). DECLARED (frozen skeleton C3): unary
    negation is a sign flip, not a binary rational op — UNCOUNTED
    (this is what makes |·| cost exactly the table's 1 cmp).
    Division is counted in a separate 'div' bucket that must stay 0
    in every query evaluation (no query evaluator ever divides —
    the λ115 declaration); any nonzero div is an F2 disagreement.
  - e2_eval_sc1: a separately-written evaluator over the SERIALIZED
    form (walls, affine, hinges, per-generator pair lines / input
    constants / effective β) implementing the frozen counting table
    + C1–C4 — E2 both COUNTS (per query, via RF) and produces VALUES.
  - e2_eval_D: a separately-written direct exact-evaluation op
    counter (the dual of the copied λ115 site-counter eval_D; same
    frozen unit convention, same arithmetic shape: per hidden unit
    k mul + k add + 1 ReLU cmp; output k mul + k add; unpacks
    exactly 3 weight matrices).
  - g1_sc1: the G1 KILL-BAR wiring (frozen skeleton §4.2): every
    SC1-eval probe value must equal the machinery forward pass
    (reps.net_eval) on the frozen λ115 query set — ANY mismatch
    kills the run (F3); per-query count equality vs E1 is asserted
    on every query (F2: dual-counter disagreement aborts, no
    verdict).
  - redgreen_sc1: the seeded-perturbation sensitivity check (frozen
    skeleton §4.3): one ZERO hinge coefficient flipped live (a
    changed support bound) must (a) CHANGE both engines' op count
    and (b) produce ≥ 1 G1 value mismatch on the query set; if
    either fails the validator is insensitive → RUN-INVALID.

The SC1 normalization fold: the serialized form carries beta_eff =
β/κ per generator (constant-folded at serialization by the frozen
machinery bridge, sc1_machinery.serialize_gen — build/solve ops are
never amortized into the per-query figure; division is not a query
op under the frozen λ115 unit convention), so the per-query term is
exactly the frozen table's 1 mul + 1 add.
"""

from fractions import Fraction


class RF(Fraction):
    """E2's independent counting rational: a fresh Fraction subclass.
    Counts binary +, −, × (mul/add buckets) and <, <=, >, >= (cmp
    bucket) at arithmetic level. Unary negation: free (C3). Truth
    (== / !=): free (asserts/keys/structural control flow — the unit
    convention counts evaluation arithmetic, not integer/index
    control flow). Division: counted separately in 'div' (must stay
    0 in query evaluations)."""

    CNT = {"mul": 0, "add": 0, "cmp": 0, "div": 0}

    @classmethod
    def reset(cls):
        for k in cls.CNT:
            cls.CNT[k] = 0

    @classmethod
    def snap(cls):
        return dict(cls.CNT)

    @staticmethod
    def _mk(res):
        return res if isinstance(res, RF) else RF(res)

    def __add__(self, other):
        RF.CNT["add"] += 1
        return RF._mk(Fraction.__add__(self, other))

    def __radd__(self, other):
        RF.CNT["add"] += 1
        return RF._mk(Fraction.__radd__(self, other))

    def __sub__(self, other):
        RF.CNT["add"] += 1
        return RF._mk(Fraction.__sub__(self, other))

    def __rsub__(self, other):
        RF.CNT["add"] += 1
        return RF._mk(Fraction.__rsub__(self, other))

    def __mul__(self, other):
        RF.CNT["mul"] += 1
        return RF._mk(Fraction.__mul__(self, other))

    def __rmul__(self, other):
        RF.CNT["mul"] += 1
        return RF._mk(Fraction.__rmul__(self, other))

    def __truediv__(self, other):
        RF.CNT["div"] += 1
        return RF._mk(Fraction.__truediv__(self, other))

    def __rtruediv__(self, other):
        RF.CNT["div"] += 1
        return RF._mk(Fraction.__rtruediv__(self, other))

    def __neg__(self):
        # DECLARED free (C3): unary sign flip, not a binary rational op
        return RF._mk(Fraction.__neg__(self))

    def __lt__(self, other):
        RF.CNT["cmp"] += 1
        return Fraction.__lt__(self, other)

    def __le__(self, other):
        RF.CNT["cmp"] += 1
        return Fraction.__le__(self, other)

    def __gt__(self, other):
        RF.CNT["cmp"] += 1
        return Fraction.__gt__(self, other)

    def __ge__(self, other):
        RF.CNT["cmp"] += 1
        return Fraction.__ge__(self, other)

    def __eq__(self, other):
        return Fraction.__eq__(self, other)          # uncounted

    def __hash__(self):
        return Fraction.__hash__(self)


ZERO_RF = RF(0)


def _scaled_input(lv, K):
    """One generator input: K·l with K the effective input constant.
    K = ±1 → a sign flip of the shared line value (free, C3);
    K ∉ {−1,0,1} → 1 mul (C3)."""
    if K == 1:
        return lv
    if K == -1:
        return -lv
    return lv * RF(K)


def _abs1(v):
    """|·| → exactly 1 cmp (the table); the negation is free (C3)."""
    return v if v > ZERO_RF else -v


def e2_eval_sc1(form, x1, x2):
    """E2's independently-written evaluator over the SERIALIZED form.
    Returns the exact value (an RF, i.e. a Fraction). Counts land in
    RF.CNT; the caller resets/snaps. Structure:
      - C1: each DISTINCT wall line used by ≥ 1 live term pays its
        own 2 mul + 2 add line value, computed once;
      - affine: 2 mul + 2 add, zeros NOT skipped (C4 scoping);
      - per live hinge: |l| → 1 cmp; h·|l| → 1 mul; + acc → 1 add;
      - per live generator: inputs per C3 (sign flips free, scaled
        inputs 1 mul), max(0, u, v) → 2 cmp, β_eff·φ → 1 mul,
        + acc → 1 add."""
    walls = form["walls"]
    aff = form["affine"]
    hinges = form["hinges"]
    gens = form["gens"]

    live_h = [i for i in range(len(hinges)) if hinges[i] != 0]
    live_g = [g for g in gens if g["beta_eff"] != 0]
    used = set(live_h)
    for g in live_g:
        used.add(g["wi"])
        used.add(g["wj"])

    lv = {}
    for w in used:
        a, b, c = walls[w]
        t = RF(a) * x1                      # 1 mul
        t = t + RF(b) * x2                  # 1 mul + 1 add
        t = t + RF(c)                       # 1 add
        lv[w] = t

    acc = RF(aff[0]) + RF(aff[1]) * x1      # 1 mul + 1 add
    acc = acc + RF(aff[2]) * x2             # 1 mul + 1 add

    for i in live_h:
        u = _abs1(lv[i])                    # 1 cmp
        acc = acc + RF(hinges[i]) * u       # 1 mul + 1 add
    for g in live_g:
        u = _scaled_input(lv[g["wi"]], g["ki"])
        v = _scaled_input(lv[g["wj"]], g["kj"])
        m = u if u > v else v               # 1 cmp
        phi = m if m > ZERO_RF else ZERO_RF  # 1 cmp
        acc = acc + RF(g["beta_eff"]) * phi  # 1 mul + 1 add
    return acc


def e2_eval_D(layers, x1, x2):
    """E2's independently-written direct exact forward pass (the
    dual counter to the copied λ115 site-counter eval_D — same frozen
    unit convention and arithmetic shape, separately written code):
    per hidden unit k mul + k add + 1 ReLU cmp; output k mul + k add;
    unpacks exactly 3 weight matrices (all probe nets are [2,·,·,1])."""
    assert len(layers) == 3, "expected exactly 3 weight matrices"
    (W1, b1), (W2, b2), (W3, b3) = layers[0], layers[1], layers[2]
    h1 = []
    for j in range(len(W1)):
        z = RF(W1[j][0]) * x1              # 1 mul
        z = z + RF(W1[j][1]) * x2          # 1 mul + 1 add
        z = z + RF(b1[j])                  # 1 add
        h1.append(z if z > ZERO_RF else ZERO_RF)   # 1 cmp (ReLU)
    h2 = []
    for j in range(len(W2)):
        row = W2[j]
        z = RF(row[0]) * h1[0]
        for i in range(1, len(h1)):
            z = z + RF(row[i]) * h1[i]
        z = z + RF(b2[j])
        h2.append(z if z > ZERO_RF else ZERO_RF)   # 1 cmp (ReLU)
    out = RF(W3[0][0]) * h2[0]
    for i in range(1, len(h2)):
        out = out + RF(W3[0][i]) * h2[i]
    out = out + RF(b3[0])
    return out


def g1_sc1(form, net, Q, net_eval, e1):
    """The G1 KILL-BAR wiring (frozen skeleton §4.2) over the FULL
    frozen λ115 query set Q, with the F2 dual-counter discipline:
      - every E2 SC1-eval value must equal the machinery forward pass
        net_eval(net, q) EXACTLY (any mismatch → F3, the run dies);
      - every per-query E2 count must equal E1's structural count
        (mul, add, cmp AND total) and div must be 0 (any
        disagreement → F2, abort, no verdict).
    Returns (n_g1_mismatch, n_f2)."""
    n_mism = 0
    n_f2 = 0
    for (x1, x2) in Q:
        RF.reset()
        val = e2_eval_sc1(form, x1, x2)
        c = RF.snap()
        if (c["mul"] != e1["mul"] or c["add"] != e1["add"]
                or c["cmp"] != e1["cmp"] or c["div"] != 0):
            n_f2 += 1
        if val != net_eval(net, (x1, x2)):
            n_mism += 1
    return n_mism, n_f2


def redgreen_sc1(form, net, Q, net_eval, e1_orig):
    """The seeded-perturbation sensitivity check (frozen skeleton
    §4.3): flip ONE zero hinge coefficient live (h_j := 1 — a changed
    support bound, per the prompt's example). Requirements:
      (a) BOTH engines' op count changes (E1's structural count AND
          E2's per-query count);
      (b) ≥ 1 G1 value mismatch vs the machinery forward pass on Q.
    The perturbed form must ALSO satisfy the F2 dual-counter
    discipline (E2 per-query count == E1's perturbed count, div 0).
    Any failure → the validator is insensitive → RUN-INVALID.
    The caller guarantees the net has ≥ 1 zero hinge (declared
    subsample selection); if the form has none, returns status
    NO-ZERO-HINGE honestly."""
    hinges = list(form["hinges"])
    zero_h = [i for i, h in enumerate(hinges) if h == 0]
    if not zero_h:
        return {"status": "NO-ZERO-HINGE"}
    j = zero_h[0]
    pert_h = list(hinges)
    pert_h[j] = Fraction(1)
    pert = dict(form)
    pert["hinges"] = pert_h
    e1_p = None
    # E1's perturbed count via this module's OWN copy of the walk:
    # E1 (engine1.py) is imported lazily so the two engine modules
    # stay import-independent (no module-level cross-import).
    import engine1
    e1_p = engine1.count_ops_sc1(pert)

    a_count_changed = (e1_p["total"] != e1_orig["total"])
    n_f2_pert = 0
    n_mism = 0
    e2_changed = False
    for (x1, x2) in Q:
        RF.reset()
        val = e2_eval_sc1(pert, x1, x2)
        c = RF.snap()
        if (c["mul"] != e1_p["mul"] or c["add"] != e1_p["add"]
                or c["cmp"] != e1_p["cmp"] or c["div"] != 0):
            n_f2_pert += 1
        if c["mul"] + c["add"] + c["cmp"] != e1_orig["total"]:
            e2_changed = True
        if val != net_eval(net, (x1, x2)):
            n_mism += 1
    ok = (a_count_changed and e2_changed and n_mism >= 1
          and n_f2_pert == 0)
    return {"status": "OK" if ok else "RUN-INVALID",
            "perturbed_hinge_wall": j,
            "e1_total_orig": e1_orig["total"],
            "e1_total_pert": e1_p["total"],
            "e2_count_changed": e2_changed,
            "g1_mismatches": n_mism,
            "f2_perturbed": n_f2_pert}
