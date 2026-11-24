#!/usr/bin/env python3
"""M007 PROBE 53 — THE GAP-(ii) FORMAL UNIT: the registered run.

THE UNIT (the design draft math/notes/M007-probe53-design-draft.md
§10/§11 — the (λ56)-adjudicated v2 statements; the scoping note
math/notes/M007-probe53-scoping.md; CRITIC 76):

  Lemma 1 (the x1-reduction): s(t) = max over the (x2,x3) shadow
    P(t) of min(B_t, C_t), with C_t := A_t(2,.,.) = t*C1.
  Lemma 2 (the VR-1 candidate reduction): the max is attained at
    a polygon vertex or a balance point (B_t = C_t) on an edge.
  Lemma 3 v2 (the STATIC-ROWS fire law, PROVED): under static rows
    lim s/t = sigma_1+ and lim s/|t| = sigma_1-; under MOVING rows
    the equality can FAIL (witnesses: MC5 + side, SPEC).
  The elementary equivalence (any rows): sigma's <= 0 iff (Q1)+(Q2').
  THE ALL-QUIET LAW v2 (static rows): quiet iff no first-order fire.
  The trichotomy: (a) the strong collapse; (b) the B-coincidence
    (DEFINED: empty B-positive part AND quiet); (c) the fire.

THE FAMILIES (the 4-tuples are (c0,c1,c2,c3): c0+c1*x1+c2*x2+c3*x3
>= 0, all rows x1-free; A/B are the MARGIN FORMS, NOT constraints):

  P53-1 the strong-collapse specimen: A = x1-2 (NO t-dependence:
      C_t == 0 — the regime-(a) conclusion realized), B = x2-t,
      NO rows (the bare box). The film: the full square.
  P53-2 the PENTAGON falsifier: the single static row 2-x2-x3 >= 0;
      B = x2-t. THE NAIVE "all VERTICES quiet" READING'S FALSIFIER:
      the vertex census max = -t < 0 while s = t(1-t)/(1+t) > 0.
  P53-3 MC1 RE-READ (the registered probe-52 family): the moving
      caps; sigma_1+ = 0 (NOT -1/2 — the (lambda56) Catch 2); the
      deferred second-order fire s+ = t^2/2.
  P53-4 MC5 RE-READ: the regime-(b) specimen AND the moving-rows
      formula-failure witness: sigma_1+ = -1 != 0 = the true rate.
  P53-5 the reduction table: Lemma 1's 2-d closed form vs the
      registered 3-d engine (probe-52, read-only import) at ALL
      registered families; + the MC3 switch-point correction (the
      (lambda56) Catch 3 — the registered L52c t* = 1/5 is WRONG).
  P53-6 the SPEC specimen (the second hand's design, adopted with
      attribution): rows 2t-x2 >= 0, x3-1 >= 0; formula-quiet
      (sigma = (-1, 0), (Q1) vacuous, (Q2') holds) yet s = t exactly.

THE PRE-REGISTERED PREDICTIONS (frozen before the full run; every
value below was derived by hand + machine BEFORE this engine's full
run; the (lambda56) engine independently reproduced the s-tables):

  P53-1 (t in {1/8, 1/16, 1/32}):
    P1a s2d == 0, s_vr1 == 0, s_r4 == 0 (9 checks)
    P1b >= 3 non-collinear 0-attainers (the determinant != 0) (3)
    P1c sigma_1+ == 0, sigma_1- == 0 (2)
    P1d rows static (vacuously: no rows) (1)
    P1e (Q1): the DERIVED C1 == (0,0,0) (1)               [16]
  P53-2 (t in {1/8, 1/16, 1/32} + t = -1/8):
    P2a s2d == s_vr1 == s_r4 == t(1-t)/(1+t) on the + grid (9)
    P2b all 5 vertex values <= 0; the vertex max == -t (6)
    P2c the sign face: vertex max < 0 < s (3)
    P2d the balance attainer (2t/(1+t), 2/(1+t)) attains s (3)
    P2e sigma_1+ == 1, sigma_1- == 3 (2)
    P2f s/t == (1-t)/(1+t) on the + grid (3)
    P2g the row is static (1)
    P2h t = -1/8: s2d == 3/8; s_vr1 == 3/8; the attainer
        (2,-2) in the attainer set (3)                   [30]
  P53-3 (MC1; t in {1/8, 1/16, 1/32} + t = -1/8):
    P3a s2d == s_vr1 == t^2/2 on the + grid (6)
    P3b sigma_1+ == 0, sigma_1- == 3 (2)
    P3c s/t == t/2 on the + grid (the deferred-fire face:
        no FIRST-order up-fire) (3)
    P3d the rows MOVE (1)
    P3e t = -1/8: s2d == 3/8; the attainer (1+t,-2) — the
        BOX-BOTTOM fire, not a cap (2)
    P3f the DERIVED C1 == (-1,0,1): the null locus is the line
        x3 = 1 (collinear — the interpolation hypothesis fails;
        the control's point) (1)                          [15]
  P53-4 (MC5; t in {1/8, 1/16, 1/32}):
    P4a s2d == s_vr1 == s_r4 == 0 on the + grid (9)
    P4b {B0 > 0} cap P0 EMPTY (1)
    P4c (Q2') holds on the arc (1)
    P4d sigma_1+ == -1, sigma_1- == 0 (2)
    P4e the failure face: s/t == 0 on the + grid (3) AND
        0 > sigma_1+ (1)
    P4f the rows move (1)                                [18]
  P53-5 (MC0..MC5; t in {1/8, 1/16, 1/32}; MC3 extra
        t in {39/200, 19/100, 1/5}; the down-law t = -1/8 for
        MC0/MC1/MC3):
    P5a per family per + t: s2d == s_vr1 (18)
    P5b per family per + t: s2d == s_r4 (18)
    P5c the closed forms: MC0 t^2-t/2, MC1 t^2/2, MC2 t^2/2,
        MC3 min(1-5t, t^2), MC4 t^2, MC5 0 — per + t (18)
    P5d the MC3 switch: s2d == s_vr1 at all three extra t (3);
        s(39/200) == 1/40 == 1-5t != t^2 (1); s(19/100) ==
        t^2 == 361/10000 (1); s(1/5) == 0 (1)             (6)
    P5e the down-law: MC0/MC1/MC3 at t = -1/8: s2d == 3/8 (3);
        s2d == s_vr1 (3); the attainer (1+t,-2) (3)        (9)
                                                          [69]
  P53-6 (SPEC; t in {1/8, 1/16, 1/32}):
    P6a s2d == s_vr1 == s_r4 == t (9)
    P6b sigma_1+ == -1, sigma_1- == 0 (2)
    P6c {B0 > 0} cap P0 EMPTY (1)
    P6d (Q2') holds on the arc (1)
    P6e the misdiagnosis face: sigma's <= 0 AND s > 0 per t (3)
    P6f s/t == 1 per t (3)
    P6g the sliver-rate face: the DERIVED row t-rate c_j == 2,
        the DERIVED B1(x*) == -1, C1(x*) == 1 at x* = (0,2):
        min(c_j + B1, C1) == 1 (1)
    P6h the rows move (1)                                [21]

COUNT CONTRACT: 16 + 30 + 15 + 18 + 69 + 21 = 169 checks; the run
asserts len(checks) == 169 (the count-granularity discipline).

HONEST SCOPE (the draft §11): the static-rows law is PROVED; the
moving-rows failure is machine-witnessed (P53-4/P53-6) with the
sliver localization the gap-(ii)' OPEN successor target; the
L52c correction (P5d) is the dated addendum-44 evidence; Fractions
only, CPU only, the probe-52 engine reused READ-ONLY.

THE SMOKE (2026-11-19, pre-freeze, preserved honest): three
engine-side catches, NONE a prediction failure (every prediction
was double-machine-confirmed pre-registration — the first hand's
spot checks + the (lambda56) engine):
  (p53-0a) fam53 lacked the P53-3/P53-4 -> MC1/MC5 mapping.
  (p53-0b) the probe-52 fam() returns (A, B, BOX+rows), not bare
      rows — the x1-free assert caught the box walls in rows4;
      the MC paths now strip the 6 box walls.
  (p53-0c) THE SEMANTIC ONE: sigma term 1 is the sup over the
      STRICT B0-positive set; the first implementation used the
      closure (bpos_poly incl. the B0=0 crossings), which wrongly
      gives sigma_1+ = 0 for MC5/SPEC (whose strict set is EMPTY)
      instead of the term-2 arc value -1; fixed via the vertex-max
      nonemptiness test (the max of B0 over P0 is at a P0 vertex).
      Also a sloppy in-flight edit briefly deleted the arc_eval
      block (caught immediately by the NameError).
Smoke result: 169/169 ALL PASS. Registered 2026-11-19.
"""

import itertools
import importlib.util
from fractions import Fraction as F

# ---------------------------------------------------------------- utils

def load_p52():
    spec = importlib.util.spec_from_file_location(
        "p52ro", "math/m007_sidefree_probe52.py")
    m = importlib.util.module_from_spec(spec)
    m.__name__ = "p52ro"
    spec.loader.exec_module(m)
    return m

P52 = load_p52()

BOX2 = ((F(2), F(1), F(0)), (F(2), F(-1), F(0)),
        (F(2), F(0), F(1)), (F(2), F(0), F(-1)))
Z, O = F(0), F(1)


def ev2(f, x):
    """Affine (c0,c2,c3) evaluated at x = (x2,x3)."""
    return f[0] + f[1] * x[0] + f[2] * x[1]


def sub2(f, g):
    return (f[0] - g[0], f[1] - g[1], f[2] - g[2])


def neg2(f):
    return (-f[0], -f[1], -f[2])


def solve2(r1, r2):
    """Solve r1(x)=0, r2(x)=0; return (x2,x3) or None (singular)."""
    a1, b1, c1 = r1[1], r1[2], -r1[0]
    a2, b2, c2 = r2[1], r2[2], -r2[0]
    det = a1 * b2 - a2 * b1
    if det == 0:
        return None
    return ((c1 * b2 - c2 * b1) / det, (a1 * c2 - a2 * c1) / det)


def feasible(rows, x):
    return all(ev2(r, x) >= 0 for r in rows)


def verts2d(rows):
    out = set()
    for i, j in itertools.combinations(range(len(rows)), 2):
        x = solve2(rows[i], rows[j])
        if x is not None and feasible(rows, x):
            out.add(x)
    return sorted(out)


def balance_points(rows, B2, C2):
    out = []
    d = sub2(B2, C2)
    for r in rows:
        x = solve2(r, d)
        if x is not None and feasible(rows, x):
            out.append(x)
    return out


def s2d(rows, B2, C2):
    """The 2-d margin via the VR-1 candidates (Lemma 2)."""
    cands = verts2d(rows) + balance_points(rows, B2, C2)
    if not cands:
        return None, []
    vals = [min(ev2(B2, x), ev2(C2, x)) for x in cands]
    s = max(vals)
    att = sorted({cands[i] for i in range(len(cands)) if vals[i] == s})
    return s, att

# ------------------------------------------------------------- families

def fam53(name, t):
    """Return (A4, B4, rows4) — the probe-52 4-tuple conventions."""
    if name == "P53-1":
        return (F(-2), O, Z, Z), (-t, Z, O, Z), ()
    if name == "P53-2":
        return (-t - F(2), O, Z, t), (-t, Z, O, Z), \
            ((F(2), Z, F(-1), F(-1)),)
    if name == "P53-6":
        return (-t - F(2), O, Z, t), (-t, Z, O, Z), \
            ((F(2) * t, Z, F(-1), Z), (F(-1), Z, Z, O))
    if name == "P53-3":                    # MC1 RE-READ
        A, B, cons = P52.fam("MC1", t)
        return A, B, cons[6:]              # strip the 6 box walls
    if name == "P53-4":                    # MC5 RE-READ
        A, B, cons = P52.fam("MC5", t)
        return A, B, cons[6:]
    if name in ("MC0", "MC1", "MC2", "MC3", "MC4", "MC5"):
        A, B, cons = P52.fam(name, t)
        return A, B, cons[6:]
    raise ValueError(name)


def shadow_rows(rows4):
    """The 2-d row list (c0,c2,c3) + the box walls (x1-free asserted)."""
    out = list(BOX2)
    for r in rows4:
        assert r[1] == 0, "rows must be x1-free"
        out.append((r[0], r[2], r[3]))
    return tuple(out)


def c2_of(A4):
    """C_t = A_t(2,.,.) as a 2-d affine form."""
    return (A4[0] + 2 * A4[1], A4[2], A4[3])


def b2_of(B4):
    return (B4[0], B4[2], B4[3])

# -------------------------------------------------- the sigma machinery

def sigma_faces(name):
    """sigma_1+ / sigma_1- per the v2 definitions (sup reading),
    the (Q2') arc check, the B-positive emptiness, the moving
    classification — all computed exactly on the t=0/t=1 data."""
    A0, B0f, r0 = fam53(name, F(0))
    A1, B1f, r1 = fam53(name, F(1))
    rows0 = shadow_rows(r0)
    B0 = b2_of(B0f)
    B1 = sub2(b2_of(B1f), b2_of(B0f))          # the t-derivative
    C1 = sub2(c2_of(A1), c2_of(A0))            # C_t = t*C1 (t-linear)
    nC1, nB1 = neg2(C1), neg2(B1)             # the negations

    pv = verts2d(rows0)
    cross = []
    for r in rows0:
        x = solve2(B0, r)
        if x is not None and feasible(rows0, x):
            cross.append(x)
    bpos = [x for x in pv if ev2(B0, x) > 0]
    arc_pts = sorted(set(cross) | {x for x in pv if ev2(B0, x) == 0})
    bpos_poly = sorted(set(bpos) | set(cross))

    def sup_over(cands, f):
        return max((ev2(f, x) for x in cands), default=None)

    # Term 1 is the sup over the STRICT B-positive set. When that
    # set is nonempty its sup equals the sup over the closure
    # (bpos_poly); when it is EMPTY the closure sup is WRONG (the
    # B0=0 boundary is not a limit of B0>0 points of P0) and the
    # term is -inf (None). Nonemptiness test: the max of B0 over
    # P0 is at a P0 vertex, so {B0>0} cap P0 != empty iff bpos.
    if bpos:
        t1p = sup_over(bpos_poly, C1)
        t1m = sup_over(bpos_poly, nC1)
    else:
        t1p = t1m = None

    def supmin(cands, f, g):
        return max((min(ev2(f, x), ev2(g, x)) for x in cands),
                   default=None)

    arc_eval = list(arc_pts)
    kink = solve2(B0, sub2(B1, C1))
    if kink is not None and feasible(rows0, kink):
        arc_eval.append(kink)
    t2p = supmin(arc_eval, B1, C1)
    t2m = supmin(arc_eval, nB1, nC1)

    def combine(a, b):
        vals = [v for v in (a, b) if v is not None]
        return max(vals) if vals else None

    s1p, s1m = combine(t1p, t2p), combine(t1m, t2m)

    # (Q2') via interval arithmetic on the arc segment
    q2p_ok = True
    if len(arc_pts) == 1:
        x = arc_pts[0]
        up = ev2(B1, x) > 0 and ev2(C1, x) > 0
        dn = ev2(B1, x) < 0 and ev2(C1, x) < 0
        q2p_ok = not (up or dn)
    elif len(arc_pts) >= 2:
        a, b = arc_pts[0], arc_pts[-1]

        def iv(f, strict_pos=True):
            """The sub-interval of [0,1] where f(a+s*(b-a)) > 0
            (or < 0 if not strict_pos)."""
            v0, v1 = ev2(f, a), ev2(f, b)
            if strict_pos:
                if v0 <= 0 and v1 <= 0:
                    return None
                if v0 > 0 and v1 > 0:
                    return (F(0), F(1))
                r = v0 / (v0 - v1)
                return (F(0), r) if v0 > 0 else (r, F(1))
            if v0 >= 0 and v1 >= 0:
                return None
            if v0 < 0 and v1 < 0:
                return (F(0), F(1))
            r = v0 / (v0 - v1)
            return (F(0), r) if v0 < 0 else (r, F(1))

        def meet(p, q):
            if p is None or q is None:
                return False
            return max(p[0], q[0]) < min(p[1], q[1])

        up_fire = meet(iv(B1), iv(C1))
        dn_fire = meet(iv(B1, False), iv(C1, False))
        q2p_ok = not (up_fire or dn_fire)

    moving = bool(r1) and any(
        x != y for x, y in zip(
            [(r[0], r[2], r[3]) for r in r1],
            [(r[0], r[2], r[3]) for r in r0]))
    return dict(s1p=s1p, s1m=s1m, q2p=q2p_ok,
                bpos_empty=(not bpos), moving=moving,
                B1=B1, C1=C1)

# ------------------------------------------------------------- the run

def main():
    checks = []

    def chk(name, ok):
        checks.append((name, bool(ok)))
        print(("PASS " if ok else "FAIL ") + name)

    TG = (F(1, 8), F(1, 16), F(1, 32))

    # ---------------------------------------------------------- P53-1
    for t in TG:
        A, B, rows4 = fam53("P53-1", t)
        rows2 = shadow_rows(rows4)
        B2, C2 = b2_of(B), c2_of(A)
        s, att = s2d(rows2, B2, C2)
        cons = P52.BOX + tuple(rows4)
        sv, sr = P52.s_vr1(A, B, cons), P52.s_r4(A, B, cons)
        chk(f"P1a s2d==0 @{t}", s == 0)
        chk(f"P1a svr1==0 @{t}", sv == 0)
        chk(f"P1a sr4==0 @{t}", sr == 0)
        found = False
        if s == 0 and len(att) >= 3:
            for i, j, k in itertools.combinations(range(len(att)), 3):
                p, q, r = att[i], att[j], att[k]
                det = ((q[0] - p[0]) * (r[1] - p[1])
                       - (q[1] - p[1]) * (r[0] - p[0]))
                if det != 0:
                    found = True
                    break
        chk(f"P1b 3 non-collinear 0-attainers @{t}", found)
    sf1 = sigma_faces("P53-1")
    chk("P1c sigma_1+ == 0", sf1["s1p"] == 0)
    chk("P1c sigma_1- == 0", sf1["s1m"] == 0)
    chk("P1d rows static (vacuous)", sf1["moving"] is False)
    chk("P1e (Q1): the derived C1 == (0,0,0)", sf1["C1"] == (Z, Z, Z))

    # ---------------------------------------------------------- P53-2
    for t in TG:
        A, B, rows4 = fam53("P53-2", t)
        rows2 = shadow_rows(rows4)
        B2, C2 = b2_of(B), c2_of(A)
        s, att = s2d(rows2, B2, C2)
        cons = P52.BOX + tuple(rows4)
        sv, sr = P52.s_vr1(A, B, cons), P52.s_r4(A, B, cons)
        want = t * (1 - t) / (1 + t)
        chk(f"P2a s2d==law @{t}", s == want)
        chk(f"P2a svr1==law @{t}", sv == want)
        chk(f"P2a sr4==law @{t}", sr == want)
        vv = [min(ev2(B2, x), ev2(C2, x)) for x in verts2d(rows2)]
        chk(f"P2b vertices<=0 @{t}", all(v <= 0 for v in vv))
        chk(f"P2b vertex max==-t @{t}", max(vv) == -t)
        chk(f"P2c sign face @{t}", max(vv) < 0 < s)
        chk(f"P2d balance attainer @{t}",
            (2 * t / (1 + t), 2 / (1 + t)) in att)
        chk(f"P2f s/t==(1-t)/(1+t) @{t}", s / t == (1 - t) / (1 + t))
    sf2 = sigma_faces("P53-2")
    chk("P2e sigma_1+ == 1", sf2["s1p"] == 1)
    chk("P2e sigma_1- == 3", sf2["s1m"] == 3)
    chk("P2g the row is static", sf2["moving"] is False)
    t = F(-1, 8)
    A, B, rows4 = fam53("P53-2", t)
    rows2 = shadow_rows(rows4)
    B2, C2 = b2_of(B), c2_of(A)
    s, att = s2d(rows2, B2, C2)
    sv = P52.s_vr1(A, B, P52.BOX + tuple(rows4))
    chk("P2h s2d(-1/8) == 3/8", s == F(3, 8))
    chk("P2h svr1(-1/8) == 3/8", sv == F(3, 8))
    chk("P2h attainer (2,-2)", (F(2), F(-2)) in att)

    # ---------------------------------------------------------- P53-3
    for t in TG:
        A, B, rows4 = fam53("P53-3", t)
        rows2 = shadow_rows(rows4)
        B2, C2 = b2_of(B), c2_of(A)
        s, att = s2d(rows2, B2, C2)
        sv = P52.s_vr1(A, B, P52.BOX + tuple(rows4))
        chk(f"P3a s2d==t^2/2 @{t}", s == t * t / 2)
        chk(f"P3a svr1==t^2/2 @{t}", sv == t * t / 2)
        chk(f"P3c s/t==t/2 @{t}", s / t == t / 2)
    sf3 = sigma_faces("P53-3")
    chk("P3b sigma_1+ == 0", sf3["s1p"] == 0)
    chk("P3b sigma_1- == 3", sf3["s1m"] == 3)
    chk("P3d the rows move", sf3["moving"] is True)
    t = F(-1, 8)
    A, B, rows4 = fam53("P53-3", t)
    rows2 = shadow_rows(rows4)
    B2, C2 = b2_of(B), c2_of(A)
    s, att = s2d(rows2, B2, C2)
    chk("P3e s2d(-1/8) == 3/8", s == F(3, 8))
    chk("P3e attainer (1+t,-2)", (1 + t, F(-2)) in att)
    chk("P3f the derived C1 == (-1,0,1)",
        sf3["C1"] == (F(-1), Z, O))

    # ---------------------------------------------------------- P53-4
    for t in TG:
        A, B, rows4 = fam53("P53-4", t)
        rows2 = shadow_rows(rows4)
        B2, C2 = b2_of(B), c2_of(A)
        s, att = s2d(rows2, B2, C2)
        cons = P52.BOX + tuple(rows4)
        sv, sr = P52.s_vr1(A, B, cons), P52.s_r4(A, B, cons)
        chk(f"P4a s2d==0 @{t}", s == 0)
        chk(f"P4a svr1==0 @{t}", sv == 0)
        chk(f"P4a sr4==0 @{t}", sr == 0)
        chk(f"P4e s/t==0 @{t}", s / t == 0)
    sf4 = sigma_faces("P53-4")
    chk("P4b {B0>0} cap P0 empty", sf4["bpos_empty"])
    chk("P4c (Q2') holds", sf4["q2p"])
    chk("P4d sigma_1+ == -1", sf4["s1p"] == -1)
    chk("P4d sigma_1- == 0", sf4["s1m"] == 0)
    chk("P4e 0 > sigma_1+", 0 > sf4["s1p"])
    chk("P4f the rows move", sf4["moving"] is True)

    # ---------------------------------------------------------- P53-5
    fams = ("MC0", "MC1", "MC2", "MC3", "MC4", "MC5")
    closed = {"MC0": lambda t: t * t - t / 2,
              "MC1": lambda t: t * t / 2,
              "MC2": lambda t: t * t / 2,
              "MC3": lambda t: min(t * t, 1 - 5 * t),
              "MC4": lambda t: t * t,
              "MC5": lambda t: F(0)}
    for name in fams:
        for t in TG:
            A, B, rows4 = fam53(name, t)
            rows2 = shadow_rows(rows4)
            B2, C2 = b2_of(B), c2_of(A)
            s, att = s2d(rows2, B2, C2)
            cons = P52.BOX + tuple(rows4)
            sv, sr = P52.s_vr1(A, B, cons), P52.s_r4(A, B, cons)
            chk(f"P5a s2d==svr1 {name}@{t}", s == sv)
            chk(f"P5b s2d==sr4 {name}@{t}", s == sr)
            chk(f"P5c s2d==closed {name}@{t}", s == closed[name](t))
    for t in (F(39, 200), F(19, 100), F(1, 5)):
        A, B, rows4 = fam53("MC3", t)
        rows2 = shadow_rows(rows4)
        B2, C2 = b2_of(B), c2_of(A)
        s, att = s2d(rows2, B2, C2)
        sv = P52.s_vr1(A, B, P52.BOX + tuple(rows4))
        chk(f"P5d s2d==svr1 MC3@{t}", s == sv)
        if t == F(39, 200):
            chk("P5d s(39/200)==1/40==1-5t (NOT t^2)",
                s == F(1, 40) and s == 1 - 5 * t and s != t * t)
        if t == F(19, 100):
            chk("P5d s(19/100)==t^2==361/10000",
                s == t * t and s == F(361, 10000))
        if t == F(1, 5):
            chk("P5d s(1/5)==0", s == 0)
    for name in ("MC0", "MC1", "MC3"):
        t = F(-1, 8)
        A, B, rows4 = fam53(name, t)
        rows2 = shadow_rows(rows4)
        B2, C2 = b2_of(B), c2_of(A)
        s, att = s2d(rows2, B2, C2)
        sv = P52.s_vr1(A, B, P52.BOX + tuple(rows4))
        chk(f"P5e s2d==3/8 {name}@-1/8", s == F(3, 8))
        chk(f"P5e s2d==svr1 {name}@-1/8", s == sv)
        chk(f"P5e attainer (1+t,-2) {name}@-1/8",
            (1 + t, F(-2)) in att)

    # ---------------------------------------------------------- P53-6
    sf6 = sigma_faces("P53-6")
    for t in TG:
        A, B, rows4 = fam53("P53-6", t)
        rows2 = shadow_rows(rows4)
        B2, C2 = b2_of(B), c2_of(A)
        s, att = s2d(rows2, B2, C2)
        cons = P52.BOX + tuple(rows4)
        sv, sr = P52.s_vr1(A, B, cons), P52.s_r4(A, B, cons)
        chk(f"P6a s2d==t @{t}", s == t)
        chk(f"P6a svr1==t @{t}", sv == t)
        chk(f"P6a sr4==t @{t}", sr == t)
        chk(f"P6e sigma's<=0 and s>0 @{t}",
            sf6["s1p"] <= 0 and sf6["s1m"] <= 0 and s > 0)
        chk(f"P6f s/t==1 @{t}", s / t == 1)
    chk("P6b sigma_1+ == -1", sf6["s1p"] == -1)
    chk("P6b sigma_1- == 0", sf6["s1m"] == 0)
    chk("P6c {B0>0} cap P0 empty", sf6["bpos_empty"])
    chk("P6d (Q2') holds", sf6["q2p"])
    c_j = fam53("P53-6", F(1))[2][0][0] - fam53("P53-6", F(0))[2][0][0]
    xstar = (Z, O + O)
    chk("P6g the sliver rate min(c_j+B1,C1)==1 at (0,2)",
        min(c_j + ev2(sf6["B1"], xstar), ev2(sf6["C1"], xstar)) == 1)
    chk("P6h the rows move", sf6["moving"] is True)

    # ---------------------------------------------------------- count
    print()
    fails = [n for n, ok in checks if not ok]
    print(f"TOTAL {len(checks)} checks, "
          f"{len(checks) - len(fails)} pass, {len(fails)} fail")
    if fails:
        print("FAILED:", *fails, sep="\n  ")
    assert len(checks) == 169, \
        f"COUNT CONTRACT VIOLATED: {len(checks)} != 169"
    print("COUNT CONTRACT HELD: 169")
    print("ALL PASS" if not fails else "RUN FAILED")


if __name__ == "__main__":
    main()
