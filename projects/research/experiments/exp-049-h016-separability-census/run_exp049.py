#!/usr/bin/env python3
"""exp-049 H016 EXECUTOR — the certified additive-separability census.

REGISTERED **NOT LAUNCHED** (2026-11-21, before any census run; the
only execution sanctioned at registration is the §7.3 self-test
battery via `--selftest`).  Frozen prereg:
knowledge/frontiers/FH/PREREGISTRATION-H016-EXP049.md (commit
1870ad14310476af0d822d48f57f670ea3976c7d, including the orchestrator
FREEZE layer at the tail — binding).  The census runs ONLY when the
orchestrator flips LAUNCHED to True and invokes `--launch` (a separate
orchestrator launch act after executor review).  Serially within
itself, nice 20; classified LIGHT by the freeze layer.

=====================================================================
§2 THE DECISION PROCEDURE — the biconditional and its proofs
=====================================================================

Construction (frozen prereg §2, verbatim in content): anchor a := (0,0)
∈ B (B = [−M,M]² origin-symmetric, M > 0).  Slices u(x1) := f(x1,0),
v(x2) := f(0,x2).  Residual H(x) := f(x) − u(x1) − v(x2) + f(0,0).

BICONDITIONAL: f is separable on B (f = g1(x1) + g2(x2) EXACTLY)
⟺ H ≡ 0 on B.  Both directions, two lines each:

  (⇐) Suppose H ≡ 0 on B.  Then for all x ∈ B:
        f(x) = u(x1) + v(x2) − f(0,0),
       i.e. f = g1 + g2 with g1 := u and g2 := v − f(0,0), a sum of a
       univariate function of x1 and a univariate function of x2.
       f is separable.

  (⇒) Suppose f = g1(x1) + g2(x2) on B.  Then for all x ∈ B:
        H(x) = f(x) − f(x1,0) − f(0,x2) + f(0,0)
             = [g1(x1)+g2(x2)] − [g1(x1)+g2(0)]
               − [g1(0)+g2(x2)] + [g1(0)+g2(0)]
             = 0.
       H vanishes identically.  ∎

Anchor-on-wall note (frozen): if (0,0) lies ON a wall, f(0,0) is still
well-defined (f is continuous), and every step below is unaffected.

Refinement (frozen): H is continuous PWL and AFFINE on each full-dim
subregion of the (arrangement cell × u-strip × v-strip) refinement.
Strip cuts at wall crossings, exact (E-028d grid-slip law: no grids,
no dyadic approximations):
    U := {x1 ∈ [−M,M] : (x1,0) is a TRANSVERSAL crossing of the slice
         line {x2 = 0} with some wall line} ∪ {−M, M},
    V likewise on {x1 = 0}.
"Walls" here are, by binding executor decision D1 (see DECISIONS
below), the ARRANGEMENT wall set: all canonicalized boundary lines of
all full-dim live cells (a superset of the region kink walls).  A wall
CONTAINING the slice line (the coincident case) is parallel to it and
contributes no transversal crossing — this is exactly the case the
proof obligation (ii) discharges.

---------------------------------------------------------------------
PROOF OBLIGATION (i) — slice-affinity between consecutive cut points.
---------------------------------------------------------------------
Let L := the slice line {x2 = 0} (mutatis mutandis {x1 = 0} for v).
The full-dim live cells produced by the frozen exp-017/exp-018
machinery (tropics.subset_cells, dim2d == 2, cross-asserted against
reps.build's n_cells and f_B) are closed convex polygons with
pairwise-disjoint interiors whose union is B; every boundary line of
every cell is in the arrangement wall set by construction.  Take any
component C of L ∖ (arrangement walls ∪ ∂B).  Any p ∈ C lies in B, on
no wall line, hence on no cell boundary, hence in the interior of
exactly one live cell; f is affine on that cell (its term), so u =
f(·,0) is affine on C.  C is connected and (L ∩ cell interior) is
relatively convex for each cell, so C lies in a single cell interior:
if C met two cell interiors, a boundary point between them along L
would be a wall point inside C — contradiction.  Consecutive distinct
cut points of U bound one maximal such component (U contains every
transversal wall crossing on L and both box endpoints), and u extends
affinely to the closed interval between them by continuity of f.

---------------------------------------------------------------------
PROOF OBLIGATION (ii) — the COINCIDENT-wall case, discharged
explicitly (adversarial item §10.1).
---------------------------------------------------------------------
Suppose some wall w CONTAINS L.  Then L lies in cell boundaries along
w: no point of L ∩ w is in any cell interior, so argument (i) does
not apply there and a breakpoint of u could in principle hide on w.
We show it cannot.  u(x1) = f(x1,0) is well-defined on all of L (f
continuous, single-valued on shared boundaries).  Claim: the
breakpoints of u are exactly the transversal crossings of L with cell
boundary lines, plus the box corners.

  * Every cell boundary line other than w meets L in at most one
    point, and if it meets L it either crosses transversally (a1 ≠ 0:
    the point is in U) or is parallel to L (a1 = 0, c ≠ 0: it never
    meets L) or coincides with L (it is w itself, or another
    coincident wall).
  * Fix an open inter-cut interval I ⊆ L (endpoints consecutive in U).
    Consider the cells adjacent to L on the upper side.  Two distinct
    upper-side cells both touching L inside I would have to be
    separated, along L, by a boundary line passing through a point of
    I; that line is not parallel to L (else it would not meet L), so
    it crosses transversally — but I contains no crossing.  Hence a
    SINGLE closed convex cell A⁺ contains a one-sided neighborhood of
    every point of I and meets L along all of the closure of I; f is
    affine on A⁺, so u agrees on I with one affine function.  The
    same holds for the lower side (cell A⁻).  u is affine on I, and by
    continuity on its closure.
  * The adjacent pair (A⁺, A⁻) can only CHANGE at points where some
    boundary line meets L: transversal crossings (∈ U), or box
    corners (∈ U via {−M, M}).  Along w itself the adjacent-cell
    structure changes only at arrangement vertices ON w; any such
    vertex lying on L is the crossing of w with a second boundary
    line, and that line crosses L transversally there (it is not L:
    distinct lines; not parallel: it meets L) — hence in U.

  * If EVERY wall contains L: there are no transversal crossings at
    all, so by the claim u has no breakpoints in the open box; the
    upper side of L within B is a single cell (any two upper cells
    would need a separating line meeting L), on which f is affine,
    and u equals that affine function on all of L (both adjacent
    affine pieces agree with u pointwise on L).  u is affine outright.

Hence U (resp. V) is a COMPLETE breakpoint superset for u (resp. v)
in all cases, including coincident walls.  ∎

---------------------------------------------------------------------
Certificate (frozen).  Separability is certified ⟺ H = 0 at ALL
vertices of ALL full-dim subregions (an affine function vanishing at
all vertices of a full-dim polygon vanishes on it; the full-dim
subregion closures cover B — the coverage itself is gated, §7.2).
NON-separability is certified by any single nonzero vertex value
together with the point and the exact rational value (a rigorous
witness).

The smoke's ¼/½/¾ collinearity spot-checks are retained below as
CORROBORATION ONLY (asserting them anyway: a failure would indicate
an engine bug or an unsoundness in (i)/(ii), i.e. an assert-class
divergence → VOID); they are NOT the certificate.

=====================================================================
DECISIONS (registered ambiguities of the frozen text — every one is
flagged for orchestrator review before launch; none widens any claim)
=====================================================================
D1. "The wall set" in §2's cut sets: read as the ARRANGEMENT wall set
    (all canonicalized boundary lines of all full-dim live cells,
    which includes every kink wall and every cell facet).  Reason:
    proof obligation (i) is literal with this set (components of
    slice ∖ walls lie in single cell interiors).  Extra cuts never
    invalidate the certificate (affinity is preserved on smaller
    strips); only MISSING cuts could, and D1 is a superset of the
    kink walls in every direction that matters.
D2. The §4 rectangle family's "wall intersections" (Base/G sets):
    read as the REGION kink walls (rep["region"]["walls"]) — the
    smoke-provenance design and its sizing; the family is a max over
    valid rectangles, so a smaller family only lowers LB_rect, never
    invalidates it.
D3. bytes_sep format: the prereg does not pin the canonical two-factor
    encoding's byte format.  Pinned HERE (frozen at registration):
        add2d[bp=b0,b1,..;sl=s0,s1,..;ic=c0,c1,..][bp=..;sl=..;ic=..]
    where bp lists the factor's ordered exact breakpoints (including
    the domain endpoints −M, M), sl the exact slopes of the
    consecutive pieces, ic the exact intercepts, each number
    rendered as an exact Fraction string ("p/q" or "p").  bytes_sep is
    the UTF-8 length of that string.  The RATIO vs bytes_region is
    therefore format-dependent — flagged for the orchestrator.
    Equal-slope adjacent pieces are merged (canonical minimal form);
    the merged breakpoint count is what the F-branch
    collapse-explained criterion (≤ 1 breakpoint per factor) reads.
D4. Kink-escape flag: flagged ⟺ NO region wall line intersects the
    OPEN working box W = (−4,4)² (exact affine min/max sign-straddle
    test over W's corners).  For such nets both ν-components are
    provably 0 (f affine on W ⇒ Δ ≡ 0 and H ≡ 0 there); the executor
    additionally asserts consistency (both maxima 0) when flagged.
D5. §5 branch ordering: gate breaches (VOID / CERT-INFEASIBLE), a
    kink-escape count ≥ 5, or a separable degenerate net that is not
    collapse-explained force MIXED first; then S28 ≥ 1 → S;
    then D414 = 0 → E (with the spectrum r over non-flagged cohort
    nets); else → F.  (The prereg's "MIXED: any other outcome — in
    particular ..." enumeration read as override triggers.)
D6. E-branch denominator: if min ν over non-flagged cohort nets is 0
    (possible in principle for a non-separable net whose H-support
    avoids W without being a kink-escape), the spectrum ratio is
    undefined → MIXED recorded (no denominator games).
D7. M < 4 degenerate nets (certified box inside W): the |W-restricted
    quantities are computed by the same frozen formulas (clip to W,
    require rectangle corners in W); when B ⊆ W this degenerates to
    the full-box values.  Honest by construction.

================================================================-----
LAWS L1–L3 (binding, §2 hard requirement) + machinery boundary
=====================================================================
L1: the only cache in this file (FevalCache) is keyed by the exact
    (x, y) Fraction pair — CONTENT-keyed (Fractions hash/compare by
    value: F(1,2) and F(3,6) are one key).  No id()-keyed anything.
    Verified by a battery case.
L2: every shoelace/area computation is an orientation-SIGNED exact
    computation with an assertion that the sign is positive for CCW
    input, and every CCW ordering reverses on a negative sign.
    Verified by a battery case (CW input handled).
L3: the battery includes known polygons (unit square, triangle, one
    irrational-vertex-style rational case, clip cases) AND both §7.3
    control nets end-to-end.

The geometry engines (exact polygon vertex enumeration from a·x ≤ b
systems, exact CCW ordering, exact convex clipping, exact shoelace)
are RE-DERIVED from scratch in this file; audits/scratch-w2-smoke/
w2_smoke.py is NOT imported and NOT copied (recorded reason: the
smoke's own report documents two bugs — an orientation slip and an
id()-cache collision — found during the smoke).  The census machinery
(reps.build, certified_box, net_eval, tropics/e2b/e4) is used VERBATIM
as ground truth — no replication of its loops; the cells are obtained
by CALLING the frozen functions (tropics.net_sigma1 /
masked_forms_direct / certified_box / subset_cells / e2b.
unit_cons_from_state / e4.dim2d) and are cross-asserted against
reps.build's own n_cells and M.

=====================================================================
§4 BOUNDS (both, exact)
=====================================================================
(a) Rectangle bound: for any axis-aligned rectangle
    [xa,xb]×[ya,yb] ⊆ B, Δ(s) ≡ 0 for separable s and
    |Δ(g)| ≤ 4‖g‖∞ (telescoping), so ‖f − s‖∞ ≥ |Δ(f)|/4 with
    Δ(f) := f(xa,ya)+f(xb,yb)−f(xa,yb)−f(xb,ya).
    Pre-committed family: Base_x := U ∪ {x-coords of pairwise region
    wall intersections inside B} ∪ {x-coords of region-wall ∩
    box-edge points}; Base_y likewise with V.  G := sorted dedup of
    Base ∪ exact midpoints of consecutive Base elements.  R := all
    [xa,xb]×[ya,yb] with (xa,xb) a 1st- or 2nd-successor pair in G_x
    (index gap ≤ 2) and likewise in G_y.  LB_rect := max over R;
    LB_rect|W := max over rectangles fully inside W = [−4,4]².
(b) H-sup bound: H is linear in f and H(s) ≡ 0 for separable s, so
    H(f) = H(f − s) and pointwise |H(g)(x)| ≤ |g(x)| + |g(x1,0)| +
    |g(0,x2)| + |g(0,0)| ≤ 4‖g‖∞.  Hence ‖f − s‖∞ ≥ ‖H(f)‖∞/4.
    ‖H‖∞ is vertex-exact on the refinement at zero extra cost.

LB := max(LB_rect, LB_H) with LB_H := ‖H(f)‖∞/4 (both components
reported).  Normalizations: β := LB/(2M) (per-box, secondary);
ν := max(LB_rect|W, ‖H‖∞|W/4)/8 (per-kink, PRIMARY — the frozen
cross-net comparability scale; ‖H‖∞|W is vertex-exact on the
refinement clipped to W, exact clipping).

=====================================================================
§7 GATES (in code)
=====================================================================
G1 certification: every reported value is an exact Fraction (JSON:
exact strings; floats ONLY in clearly-marked "*_approx" renderings of
exact values; wall-clock seconds are meta-timing, marked as such).
G2 coverage: Σ exact full-dim subregion areas == (2M)² per net, else
    VOID for that net (recorded, never patched).
G3 known-answer controls: the §7.3 battery runs at executor start
    (launch mode too) and MUST pass before any census output.
G4 K-analog cost: > 60 s for a net's full §2+§4 certification →
    CERT-INFEASIBLE with the stage reached (forces MIXED).
G5 void rule: assert-class divergence → VOID, re-registration.

Trained differential (§1.3): DESIGN ONLY — NOT implemented here.
"""

import importlib.util
import json
import os
import sys
import time
from fractions import Fraction as F
from functools import cmp_to_key
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
EXP28 = os.path.join(ROOT, "experiments", "exp-028-hinge-expansions")

# the 28-net exp-038 cohort (frozen NETS list, verbatim; loaded via
# the frozen exp-028 run_fc1.py::random_net LCG loader, unmodified)
NETS = [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14, 16,
        17, 18, 19, 20, 21, 24, 26, 29, 1, 4, 25]

WLO, WHI = F(-4), F(4)          # exp-038's frozen comparability box
CAP_SECONDS = 60                # §7.4 K-analog cap (single CPU, nice 20)

LAUNCHED = True  # flipped by the orchestrator's launch act 2026-11-21 (launch review in README.md; registration commit 9610dff)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


# frozen loaders, imported UNMODIFIED:
fc1 = _load("run_fc1", os.path.join(EXP28, "run_fc1.py"))
reps = fc1.reps                    # exp-018 machinery (verbatim)
rp = fc1.rp
e13 = fc1.e13                      # exp-013 net_wnu universe (verbatim)
e16 = fc1.e16                      # exp-016 D-nets (verbatim)
tropics = reps.tropics             # exp-017 namespace (verbatim)
e2b = reps.e2b
e4 = reps.e4
net_eval = reps.net_eval           # ground-truth evaluation

# §1 universe count checks (STOP rather than guess if they disagree)
assert len(NETS) == 28, "cohort NETS list must have 28 entries"
assert len(e13.WS) * len(e13.DS) * len(e13.NUS) == 408, \
    "exp-013 net_wnu universe must be 3 WS x 17 DS x 8 NUS = 408"
assert len(e16.ORDER) == 6 and set(e16.ORDER) == set(e16.NETS), \
    "exp-016 D-nets must be exactly the six D1..D5"


def degenerate_universe():
    """The 414-net degenerate universe: 408 family + 6 D-nets."""
    out = []
    for w in e13.WS:
        for d in e13.DS:
            for nu in e13.NUS:
                out.append(("fam(w=%s,d=%s,nu=%s)" % (w, d, nu),
                            e13.net_wnu(w, d, nu)))
    for name in e16.ORDER:
        out.append((name, e16.NETS[name]))
    assert len(out) == 414, "degenerate universe must count 414"
    return out


# =====================================================================
# GEOMETRY ENGINES — independent re-derivation (L1/L2/L3 binding)
# =====================================================================

def poly_vertices(cons):
    """Exact vertex enumeration of the (bounded, full-dim) convex
    polygon {x : a.x <= b for all ((a1,a2), b) in cons}.

    Re-derived here: a point is a vertex iff it is the intersection
    of two non-parallel constraint boundary lines and satisfies every
    constraint.  (Every vertex arises this way, and every such
    intersection that is feasible is a genuine 0-dim face: it lies on
    the boundary of each of its two halfplanes, so any ball around it
    leaves at least one of them, hence leaves the polygon.)  Exact
    Fractions throughout."""
    pts = []
    for (a1, b1), (a2, b2) in combinations(cons, 2):
        det = a1[0] * a2[1] - a1[1] * a2[0]
        if det == 0:
            continue
        x = (b1 * a2[1] - a1[1] * b2) / det
        y = (a1[0] * b2 - b1 * a2[0]) / det
        if all(a[0] * x + a[1] * y <= b for (a, b) in cons):
            pts.append((x, y))
    # dedupe (3 lines through one vertex enumerate it thrice)
    out = []
    for p in pts:
        if p not in out:
            out.append(p)
    return out


def _dedupe_ring(pts):
    out = []
    for p in pts:
        if not out or p != out[-1]:
            out.append(p)
    while len(out) > 1 and out[0] == out[-1]:
        out.pop()
    return out


def shoelace_area(pts_ccw):
    """Exact SIGNED shoelace area (1/2 sum of cross products).  The
    SIGN is the orientation datum; every caller carries an L2 sign
    check (ccw_order asserts positive / reverses on negative;
    full_dim requires strictly positive)."""
    assert len(pts_ccw) >= 3, "degenerate ring passed to shoelace"
    s = F(0)
    n = len(pts_ccw)
    for i in range(n):
        x1, y1 = pts_ccw[i]
        x2, y2 = pts_ccw[(i + 1) % n]
        s += x1 * y2 - x2 * y1
    return s / 2


def _ang_half(p, c):
    """Angular half around center c: 1 for the open upper half plus
    the positive x-axis ray, 0 for the rest (exact, no floats)."""
    dy = p[1] - c[1]
    dx = p[0] - c[0]
    if dy > 0 or (dy == 0 and dx > 0):
        return 1
    return 0


def ccw_order(pts):
    """Exact CCW ordering of a convex polygon's vertex set around the
    exact centroid of the vertices (strictly interior for a full-dim
    convex polygon).  L2 law: the resulting orientation sign is
    checked; a negative signed area triggers a reversal, and the
    final sign must be positive."""
    pts = _dedupe_ring(list(pts))
    assert len(pts) >= 3, "need >= 3 distinct vertices"
    n = len(pts)
    cx = sum(p[0] for p in pts) / n
    cy = sum(p[1] for p in pts) / n

    def cmp(p, q):
        hp = _ang_half(p, (cx, cy))
        hq = _ang_half(q, (cx, cy))
        if hp != hq:
            return -1 if hp > hq else 1     # upper half first: CCW
        ax, ay = p[0] - cx, p[1] - cy
        bx, by = q[0] - cx, q[1] - cy
        cr = ax * by - ay * bx
        if cr > 0:
            return -1                        # p at smaller angle
        if cr < 0:
            return 1
        return 0                             # same ray (cannot happen)

    pts.sort(key=cmp_to_key(cmp))
    area = shoelace_area(pts)
    if area < 0:                             # L2: check, reverse
        pts.reverse()
        area = shoelace_area(pts)
    assert area > 0, "ccw_order: non-positive orientation after fix"
    return pts


def clip_halfplane(pts_ccw, a1, a2, b):
    """Exact convex clipping of a CCW polygon by a.x <= b
    (Sutherland–Hodgman, exact rational intersection parameters;
    boundary points are kept).  Output is a CCW ring (possibly with
    collinear points; possibly < 3 points = empty/degenerate)."""
    out = []
    n = len(pts_ccw)
    if n == 0:
        return out
    prev = pts_ccw[-1]
    prev_in = a1 * prev[0] + a2 * prev[1] <= b
    for cur in pts_ccw:
        cur_in = a1 * cur[0] + a2 * cur[1] <= b
        if cur_in:
            if not prev_in:
                # out -> in: emit crossing
                d = (a1 * cur[0] + a2 * cur[1]) - (a1 * prev[0] + a2 * prev[1])
                t = (b - (a1 * prev[0] + a2 * prev[1])) / d
                out.append((prev[0] + t * (cur[0] - prev[0]),
                            prev[1] + t * (cur[1] - prev[1])))
            out.append(cur)
        elif prev_in:
            # in -> out: emit crossing
            d = (a1 * cur[0] + a2 * cur[1]) - (a1 * prev[0] + a2 * prev[1])
            t = (b - (a1 * prev[0] + a2 * prev[1])) / d
            out.append((prev[0] + t * (cur[0] - prev[0]),
                        prev[1] + t * (cur[1] - prev[1])))
        prev, prev_in = cur, cur_in
    return _dedupe_ring(out)


def full_dim(pts):
    return len(pts) >= 3 and shoelace_area(pts) > 0


class FevalCache(object):
    """Content-keyed exact net-evaluation cache (L1).  Keys are the
    exact (x, y) Fraction pair; Fractions hash and compare BY VALUE,
    so F(1,2) and F(3,6) are the same key.  NO id()-keyed anything.
    hits/misses are exposed for the L1 battery case."""

    def __init__(self, net):
        self.net = net
        self.cache = {}
        self.hits = 0
        self.misses = 0

    def __call__(self, x, y):
        key = (x, y)
        v = self.cache.get(key)
        if v is not None:
            self.hits += 1
            return v
        self.misses += 1
        v = net_eval(self.net, (x, y))
        self.cache[key] = v
        return v


# =====================================================================
# §2 MACHINERY GLUE — cells and walls from the FROZEN namespace
# =====================================================================

def net_cells(net):
    """Full-dim live cells (exact cons lists) of `net` on its
    certified box, obtained by CALLING the frozen exp-017 functions
    (no loop replication of the machinery's internals): parents from
    unit_cons_from_state, cells from subset_cells, feasibility by
    e4.dim2d, box from certified_box.  Returns (cell_cons_list, M)."""
    sigma1 = tropics.net_sigma1(net)
    forms_all = tropics.masked_forms_direct(net)
    big, M = tropics.certified_box(net)
    outw = tropics.net_outw(net)
    n2 = net.sizes[2]
    live = [j for j in range(n2) if outw[j] != 0]
    wF = {j: outw[j] for j in live}
    cells = []
    for s in sorted(forms_all.keys()):
        cons1 = e2b.unit_cons_from_state(sigma1, s) + big
        if e4.dim2d(cons1) != 2:
            continue
        cL, _ = tropics.subset_cells(forms_all[s], live, wF, cons1)
        cells.extend(c["cons"] for c in cL)
    return cells, M


def arrangement_walls(cell_cons_list):
    """Decision D1: the arrangement wall set — canonicalized boundary
    lines of every full-dim live cell (includes every kink wall and
    every cell facet line; box lines included, harmlessly)."""
    lines = {}
    for cons in cell_cons_list:
        for (a, b) in cons:
            cl = reps.canonical_line(a[0], a[1], -b)
            lines[cl] = True
    return sorted(lines)


def strip_cuts(walls, M, axis):
    """Exact strip cut sets (§2).  axis=0: the slice {x2=0}; a wall
    (a1,a2,c) crosses it transversally iff a1 != 0, at x1 = -c/a1
    (kept iff within [−M,M]); walls containing/parallel to the slice
    contribute nothing — proof obligation (ii).  axis=1 likewise on
    {x1=0} with x2 = -c/a2 (a2 != 0).  Box endpoints ±M are added.
    No grids, no dyadic values (E-028d law)."""
    out = {F(-M), F(M)}
    for (a1, a2, c) in walls:
        k = a1 if axis == 0 else a2
        if k == 0:
            continue
        x = -c / k
        if -M <= x <= M:
            out.add(x)
    return sorted(out)


# =====================================================================
# §2/§4 PER-NET ENGINE
# =====================================================================

def _w_halfplanes():
    return [((F(1), F(0)), WHI), ((-F(1), F(0)), -WLO),
            ((F(0), F(1)), WHI), ((F(0), -F(1)), -WLO)]


def refine_certificate(cells, U, V, M, fev, f00):
    """The (cell × u-strip × v-strip) refinement: exact clipping of
    every full-dim live cell polygon by the strip halfplanes.  H is
    affine on every full-dim subregion (proof obligations (i)+(ii));
    the certificate evaluates H exactly at every vertex of every
    full-dim subregion.  Also computes (a) the exact coverage sum of
    the full-dim subregion areas, (b) ‖H‖∞ over B (vertex-exact),
    (c) ‖H‖∞ over the working box W (vertex-exact on the refinement
    clipped to W, exact clipping).  Returns a dict."""
    u_cache = {}
    v_cache = {}

    def u(x):
        r = u_cache.get(x)
        if r is None:
            r = fev(x, F(0))
            u_cache[x] = r
        return r

    def v(y):
        r = v_cache.get(y)
        if r is None:
            r = fev(F(0), y)
            v_cache[y] = r
        return r

    def H(p):
        return fev(p[0], p[1]) - u(p[0]) - v(p[1]) + f00

    area_total = F(0)
    n_sub = 0
    witness = None
    hsup = F(0)
    hsup_w = F(0)
    argmax = None
    whp = _w_halfplanes()
    for cons in cells:
        base = ccw_order(poly_vertices(cons))
        xs = [p[0] for p in base]
        ys = [p[1] for p in base]
        xmin, xmax = min(xs), max(xs)
        ymin, ymax = min(ys), max(ys)
        for i in range(len(U) - 1):
            if U[i + 1] < xmin or U[i] > xmax:
                continue
            for j in range(len(V) - 1):
                if V[j + 1] < ymin or V[j] > ymax:
                    continue
                q = clip_halfplane(base, F(1), F(0), U[i + 1])
                q = clip_halfplane(q, -F(1), F(0), -U[i])
                q = clip_halfplane(q, F(0), F(1), V[j + 1])
                q = clip_halfplane(q, F(0), -F(1), -V[j])
                if not full_dim(q):
                    continue
                n_sub += 1
                area_total += shoelace_area(q)
                for p in q:
                    h = H(p)
                    if h != 0 and witness is None:
                        witness = (p, h)
                    if abs(h) > hsup:
                        hsup = abs(h)
                        argmax = (p, h)
                # ‖H‖∞|W: vertex-exact on the refinement clipped to W
                qw = q
                for (a, b) in whp:
                    qw = clip_halfplane(qw, a[0], a[1], b)
                if full_dim(qw):
                    for p in qw:
                        h = H(p)
                        if abs(h) > hsup_w:
                            hsup_w = abs(h)
    return {"n_sub": n_sub, "area_total": area_total,
            "witness": witness, "hsup": hsup, "hsup_w": hsup_w,
            "argmax": argmax}


def corroboration_slices(U, V, fev):
    """The smoke's ¼/½/¾ collinearity spot-checks, RETAINED AS
    CORROBORATION ONLY (they are not the certificate).  A failure is
    an assert-class divergence (engine bug or unsoundness of the
    affinity proofs) → VOID, never patched."""
    for cuts, g in ((U, lambda x: fev(x, F(0))),
                    (V, lambda y: fev(F(0), y))):
        for i in range(len(cuts) - 1):
            a, b = cuts[i], cuts[i + 1]
            if a == b:
                continue
            ga, gb = g(a), g(b)
            slope = (gb - ga) / (b - a)
            for t in (F(1, 4), F(1, 2), F(3, 4)):
                m = a + t * (b - a)
                assert g(m) == ga + slope * (m - a), \
                    "CORROBORATION FAILURE: slice not affine between " \
                    "consecutive cut points %s, %s at t=%s" % (a, b, t)


def build_factor(cuts, g):
    """Exact univariate factor from its cut set: per-interval exact
    slope + intercept (two exact evaluations), then CANONICAL MERGE
    of adjacent equal-slope pieces.  Returns (breakpoints, slopes,
    intercepts) with breakpoints including the domain endpoints."""
    pieces = []
    for i in range(len(cuts) - 1):
        a, b = cuts[i], cuts[i + 1]
        assert a < b
        ga, gb = g(a), g(b)
        s = (gb - ga) / (b - a)
        c = ga - s * a
        if pieces and pieces[-1][2] == s:
            continue                          # same slope: merge
        pieces.append((a, b, s, c))
    # re-derive intercepts consistently on merged pieces
    bps = [p[0] for p in pieces] + [cuts[-1]]
    slopes = [p[2] for p in pieces]
    icpts = []
    for i, p in enumerate(pieces):
        ga = g(p[0])
        icpts.append(ga - p[2] * p[0])
    return bps, slopes, icpts


def factor_encode(bps, slopes, icpts):
    """Decision D3: the pinned canonical two-factor piecewise
    encoding of ONE factor (exact Fraction strings)."""
    return ("bp=" + ",".join(str(b) for b in bps)
            + ";sl=" + ",".join(str(s) for s in slopes)
            + ";ic=" + ",".join(str(c) for c in icpts))


def wall_intersection(w1, w2):
    """Exact intersection point of the lines a.x + c = 0 and
    b.x + d = 0 (canonical wall form), or None if parallel.
    System: a1 x + a2 y = -c1; b1 x + b2 y = -c2; Cramer:
      x = (a2*c2 - c1*b2) / det,  y = (c1*b1 - a1*c2) / det,
      det = a1*b2 - a2*b1."""
    (a1, a2, c1), (b1, b2, c2) = w1, w2
    det = a1 * b2 - a2 * b1
    if det == 0:
        return None
    return ((a2 * c2 - c1 * b2) / det, (c1 * b1 - a1 * c2) / det)


def rect_family(walls, M, U, V):
    """The pre-committed §4 rectangle family: Base sets from U/V +
    pairwise region-wall intersections inside B + region-wall ∩
    box-edge points (all exact); G sets add exact midpoints of
    consecutive Base elements; rectangle pairs are 1st/2nd-successor
    pairs in G (index gap <= 2)."""
    basex = set(U)
    basey = set(V)
    for w1, w2 in combinations(walls, 2):
        pt = wall_intersection(w1, w2)
        if pt is not None and -M <= pt[0] <= M and -M <= pt[1] <= M:
            basex.add(pt[0])
            basey.add(pt[1])
    for (a1, a2, c) in walls:
        # box edges x = ±M: y = (-c ∓ a1*M)/a2
        if a2 != 0:
            for ex in (M, -M):
                y = (-c - a1 * ex) / a2
                if -M <= y <= M:
                    basey.add(y)
        # box edges y = ±M: x = (-c ∓ a2*M)/a1
        if a1 != 0:
            for ey in (M, -M):
                x = (-c - a2 * ey) / a1
                if -M <= x <= M:
                    basex.add(x)

    def gset(base):
        s = sorted(set(base))
        mids = [(s[i] + s[i + 1]) / 2 for i in range(len(s) - 1)]
        return sorted(set(s + mids))

    def pairs(g):
        out = []
        for i in range(len(g) - 1):
            out.append((g[i], g[i + 1]))
            if i + 2 < len(g):
                out.append((g[i], g[i + 2]))
        return out

    return pairs(gset(basex)), pairs(gset(basey))


def rect_lb(px, py, fev, in_w=False):
    """LB_rect (exact): max over the family of |Δ(f)|/4; with in_w,
    only rectangles fully inside the working box W.  Corner values
    are content-keyed cached (L1)."""
    if in_w:
        px = [(a, b) for (a, b) in px
              if WLO <= a and b <= WHI]
        py = [(a, b) for (a, b) in py
              if WLO <= a and b <= WHI]
    best = F(0)
    best_rect = None
    for (xa, xb) in px:
        for (ya, yb) in py:
            d = (fev(xa, ya) + fev(xb, yb)
                 - fev(xa, yb) - fev(xb, ya))
            d = d if d >= 0 else -d
            if d > best:
                best = d
                best_rect = (xa, xb, ya, yb)
    return best / 4, best_rect


def wall_hits_open_W(wall):
    """Exact: does the line a.x + c = 0 intersect the OPEN box
    (−4,4)²?  For affine g on the closed box, the line meets the open
    box iff min < 0 < max over the closed box's corners (if it met an
    interior point, both signs occur strictly; conversely min<0<max
    puts a zero strictly inside by convexity)."""
    a1, a2, c = wall
    vals = [a1 * x + a2 * y + c for x in (WLO, WHI) for y in (WLO, WHI)]
    return min(vals) < 0 < max(vals)


# =====================================================================
# PER-NET ANALYSIS (§2 + §3 + §4, all gates)
# =====================================================================

def analyze_net(name, net, log):
    """Full registered §2+§4 certification for one net.  Raises
    AssertionError on gate breaches (caller records VOID).  Returns
    the per-net §3 record."""
    t_stages = {}
    t0 = time.time()

    def stage(k):
        t_stages[k] = time.time() - t0
        log("  [%s] stage %s done at %.2fs" % (name, k, t_stages[k]))

    # ---- stage 1: frozen machinery (cells + region rep) -----------
    rep = reps.build(net)
    cells, M = net_cells(net)
    assert M == rep["M"], "certified_box M disagrees with reps.build"
    assert len(cells) == rep["n_cells"], \
        "cell count disagrees with reps.build n_cells"
    region_walls = list(rep["region"]["walls"])
    arr_walls = arrangement_walls(cells)
    stage("build")

    # ---- stage 2: exact strip cut sets (§2, no grids) -------------
    U = strip_cuts(arr_walls, M, 0)
    V = strip_cuts(arr_walls, M, 1)
    stage("strips")

    # ---- stage 3: refinement + certificate + coverage gate -------
    fev = FevalCache(net)
    f00 = fev(F(0), F(0))
    # corroboration-only spot-checks (failure => assert divergence)
    corroboration_slices(U, V, fev)
    ref = refine_certificate(cells, U, V, M, fev, f00)
    assert ref["area_total"] == (2 * M) ** 2, \
        "COVERAGE GATE: sum of subregion areas %s != (2M)^2 = %s" \
        % (ref["area_total"], (2 * M) ** 2)
    separable = ref["witness"] is None
    stage("refine_certify_coverage")

    # ---- stage 4: the §4 rectangle bound --------------------------
    px, py = rect_family(region_walls, M, U, V)
    lb_rect, best_rect = rect_lb(px, py, fev, in_w=False)
    lb_rect_w, best_rect_w = rect_lb(px, py, fev, in_w=True)
    stage("rect_lb")

    # ---- stage 5: bounds, normalizations, kink-escape -------------
    lb_h = ref["hsup"] / 4
    lb_h_w = ref["hsup_w"] / 4
    LB = max(lb_rect, lb_h)
    beta = LB / (2 * M)
    nu = max(lb_rect_w, lb_h_w) / 8
    kink_escape = not any(wall_hits_open_W(w) for w in region_walls)
    if kink_escape:
        # D4 consistency: f affine on W => both |W maxima vanish
        assert lb_rect_w == 0 and lb_h_w == 0, \
            "kink-escape flag inconsistent with nonzero |W bound"
        assert nu == 0
    stage("bounds")

    # ---- stage 6: factors + byte accounting (separable only) ------
    rec = {
        "net": name,
        "M": str(M),
        "n_cells": len(cells),
        "n_walls_region": len(region_walls),
        "n_walls_arrangement": len(arr_walls),
        "n_subregions_checked": ref["n_sub"],
        "strip_counts": {"U": len(U), "V": len(V)},
        "separable": separable,
        "coverage_area_sum": str(ref["area_total"]),
        "coverage_ok": True,
        "hsup_B": str(ref["hsup"]),
        "hsup_W": str(ref["hsup_w"]),
        "LB_components": {"LB_rect": str(lb_rect),
                           "LB_H": str(lb_h),
                           "LB": str(LB)},
        "LB_rect_argmax_rectangle": (None if best_rect is None else
                                     [str(c) for c in best_rect]),
        "LB_rect_W": str(lb_rect_w),
        "LB_rect_W_argmax_rectangle": (None if best_rect_w is None else
                                       [str(c) for c in best_rect_w]),
        "nu_per_kink_PRIMARY": str(nu),
        "beta_per_box_secondary": str(beta),
        "kink_escape": kink_escape,
        "seconds_wallclock_meta": None,      # filled below (meta)
        "seconds_per_stage_meta": None,      # meta timing, floats
    }
    # clearly-marked decimal renderings OF exact values (G1):
    rec["nu_approx"] = float(nu)
    rec["beta_approx"] = float(beta)
    rec["LB_approx"] = float(LB)
    if not separable:
        (p, h) = ref["witness"]
        rec["witness"] = {"point": [str(p[0]), str(p[1])],
                          "H_value": str(h)}
        rec["witness_H_value_approx"] = float(h)
        (pm, hm) = ref["argmax"]
        rec["hsup_B_witness"] = {"point": [str(pm[0]), str(pm[1])],
                                 "H_value": str(hm)}
    else:
        # factors: exact breakpoints + slopes + intercepts (merged
        # canonical form, decision D3)
        bpu, slu, icu = build_factor(U, lambda x: fev(x, F(0)))
        bpv, slv, icv = build_factor(V, lambda y: fev(F(0), y))
        # corroboration: the two-factor encoding must reproduce f
        # exactly at every cut point and every exact midpoint
        for cuts, gg, (bps, sls, ics) in (
                (U, lambda x: fev(x, F(0)), (bpu, slu, icu)),
                (V, lambda y: fev(F(0), y), (bpv, slv, icv))):
            for i in range(len(cuts) - 1):
                for t in (F(0), F(1, 2), F(1)):
                    xx = cuts[i] + t * (cuts[i + 1] - cuts[i])
                    # locate piece
                    k = max(k2 for k2 in range(len(bps) - 1)
                            if bps[k2] <= xx <= bps[k2 + 1])
                    assert sls[k] * xx + ics[k] == gg(xx), \
                        "factor reconstruction failure at %s" % xx
        sep_str = ("add2d[" + factor_encode(bpu, slu, icu) + "]["
                   + factor_encode(bpv, slv, icv) + "]")
        bytes_sep = len(sep_str.encode("utf-8"))
        bytes_region = rep["region"]["bytes"]
        rec["factors"] = {
            "u": {"breakpoints": [str(b) for b in bpu],
                  "slopes": [str(s) for s in slu],
                  "intercepts": [str(c) for c in icu]},
            "v": {"breakpoints": [str(b) for b in bpv],
                  "slopes": [str(s) for s in slv],
                  "intercepts": [str(c) for c in icv]},
        }
        rec["bytes_sep_encoding"] = sep_str
        rec["bytes_sep"] = bytes_sep
        rec["bytes_region_e018_convention"] = bytes_region
        rec["bytes_ratio_sep_over_region"] = str(F(bytes_sep) / bytes_region)
        rec["bytes_ratio_approx"] = float(F(bytes_sep) / bytes_region)
        rec["collapse_explained"] = (len(bpu) - 2 <= 1
                                     and len(bpv) - 2 <= 1)
    stage("factors_bytes")
    t_stages["total"] = time.time() - t0
    rec["seconds_wallclock_meta"] = round(t_stages["total"], 3)
    rec["seconds_per_stage_meta"] = {k: round(v, 3)
                                     for k, v in t_stages.items()}
    if t_stages["total"] > CAP_SECONDS:
        raise CertInfeasible(name, "total", t_stages["total"])
    if t_stages["total"] > CAP_SECONDS / 2:
        rec["near_cap_flag"] = True   # §8: flag within 2x of the cap
        log("  [%s] WARNING: %.1fs is within 2x of the 60s cap"
            % (name, t_stages["total"]))
    return rec


class CertInfeasible(Exception):
    """§7.4 K-analog cost gate: full certification exceeded 60 s."""
    def __init__(self, name, stage, secs):
        Exception.__init__(self, "%s exceeded cap at %s (%.1fs)"
                           % (name, stage, secs))
        self.name, self.stage, self.secs = name, stage, secs


def safe_analyze(name, net, log):
    """§7.5 void rule: an assert-class divergence or the cost gate
    VOIDs / CERT-INFEASIBLEs the affected net — recorded, never
    patched; the census continues so the orchestrator sees the full
    state."""
    t0 = time.time()
    try:
        rec = analyze_net(name, net, log)
        log("[%s] separable=%s  nu=%s  beta=%s  (%.2fs)"
            % (name, rec["separable"], rec["nu_per_kink_PRIMARY"],
               rec["beta_per_box_secondary"], time.time() - t0))
        return rec
    except CertInfeasible as e:
        log("[%s] CERT-INFEASIBLE at %s (%.1fs) — recorded"
            % (name, e.stage, e.secs))
        return {"net": name, "status": "CERT-INFEASIBLE",
                "stage_reached": e.stage,
                "seconds_wallclock_meta": round(e.secs, 3)}
    except AssertionError as e:
        log("[%s] VOID (assert-class divergence): %s" % (name, e))
        return {"net": name, "status": "VOID", "reason": str(e),
                "seconds_wallclock_meta": round(time.time() - t0, 3)}


# =====================================================================
# §5 BRANCH ADJUDICATION (frozen rules; decisions D5/D6)
# =====================================================================

def adjudicate(cohort, degenerate, log):
    def sep(r):
        return r.get("separable") is True

    def bad(r):
        return r.get("status") in ("VOID", "CERT-INFEASIBLE")
    bad_all = [r["net"] for r in cohort + degenerate if bad(r)]
    S28 = sum(1 for r in cohort if sep(r))
    D414 = sum(1 for r in degenerate if sep(r))
    esc = sum(1 for r in cohort if r.get("kink_escape"))
    non_collapse = [r["net"] for r in degenerate
                    if sep(r) and not r.get("collapse_explained")]
    out = {"S28": S28, "D414": D414, "kink_escapes_cohort": esc,
           "void_or_cert_infeasible": bad_all,
           "separable_degenerate_not_collapse_explained": non_collapse}
    if bad_all:
        out["branch"] = "MIXED (gate breach: VOID/CERT-INFEASIBLE)"
    elif non_collapse:
        out["branch"] = ("MIXED (separable degenerate net not "
                         "collapse-explained)")
    elif esc >= 5:
        out["branch"] = "MIXED (kink-escape count >= 5)"
    elif S28 >= 1:
        out["branch"] = "SEPARABLE-POCKET (S)"
    elif D414 == 0:
        nus = [F(r["nu_per_kink_PRIMARY"]) for r in cohort
               if not r.get("kink_escape")]
        if not nus:
            out["branch"] = "MIXED (no non-flagged cohort nets)"
        elif F(0) in nus:
            out["branch"] = ("MIXED (zero nu in the spectrum "
                             "denominator — decision D6)")
        else:
            r_ratio = max(nus) / min(nus)
            out["spectrum_r"] = str(r_ratio)
            out["spectrum_r_approx"] = float(r_ratio)
            out["branch"] = ("EMPTY-POCKET (E): spectrum "
                             + ("INFORMATIVE (r = %s >= 4)" % r_ratio
                                if r_ratio >= 4 else
                                "DEGENERATE (r = %s < 4)" % r_ratio))
    else:
        out["branch"] = "FOLD (F): pocket = degeneracy pocket"
    log("== BRANCH: %s ==" % out["branch"])
    return out


# =====================================================================
# §7.3 SELF-TEST BATTERY (known-answer controls; L1/L2/L3)
# =====================================================================

def control_net_separable():
    """The known-SEPARABLE control: f = relu(x1) + relu(x2)."""
    return rp.Net([2, 2, 2, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(1), F(1)]], [F(0)]),
    ])


def control_net_nonseparable():
    """The known-NON-separable control (the smoke's mixed net):
    f = relu(x1 + x2) + relu(x1 - x2)."""
    return rp.Net([2, 2, 2, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(1), F(1)], [F(1), F(-1)]], [F(0), F(0)]),
        ([[F(1), F(1)]], [F(0)]),
    ])


def battery(log=print):
    """The §7.3 battery.  ALL cases must pass before any census
    output is reported (launch mode runs this first)."""
    ok = []

    def case(name, cond):
        ok.append(bool(cond))
        log("[%s] %s" % ("PASS" if cond else "FAIL", name))
        assert cond, "SELF-TEST BATTERY FAILURE: %s" % name

    # ---- (iii-a) known polygon: unit square -----------------------
    cons_sq = [((F(1), F(0)), F(1)), ((F(-1), F(0)), F(0)),
               ((F(0), F(1)), F(1)), ((F(0), F(-1)), F(0))]
    vs = poly_vertices(cons_sq)
    case("geometry: unit square has 4 vertices",
         len(vs) == 4 and set(vs) == {(F(0), F(0)), (F(1), F(0)),
                                      (F(1), F(1)), (F(0), F(1))})
    sq = ccw_order(vs)
    case("geometry: unit square area == 1", shoelace_area(sq) == 1)
    canon = [(F(0), F(0)), (F(1), F(0)), (F(1), F(1)), (F(0), F(1))]
    k0 = canon.index(sq[0])
    case("geometry: unit square is a CCW rotation of the canonical "
         "cycle", sq == canon[k0:] + canon[:k0])

    # ---- (iii-b) known polygon: right triangle -------------------
    cons_tr = [((F(1), F(0)), F(1)), ((F(-1), F(0)), F(0)),
               ((F(0), F(-1)), F(0)), ((F(1), F(1)), F(1))]
    #  x <= 1, x >= 0, y >= 0, x + y <= 1
    tr = ccw_order(poly_vertices(cons_tr))
    case("geometry: right triangle area == 1/2",
         shoelace_area(tr) == F(1, 2))

    # ---- (iii-c) irrational-vertex-style rational case ------------
    # triangle with 'awkward' rational vertices; expected area from
    # an INDEPENDENT literal formula (cross products, hand-written):
    A, B_, C = (F(1, 3), F(1, 7)), (F(5, 11), F(1, 13)), \
               (F(9, 17), F(3, 5))
    expected = (B_[0] - A[0]) * (C[1] - A[1]) \
        - (B_[1] - A[1]) * (C[0] - A[0])
    if expected < 0:
        expected = -expected
    tri = ccw_order([A, B_, C])
    case("geometry: rational-vertex triangle area == independent "
         "cross-product value", shoelace_area(tri) == expected / 2)

    # ---- (iii-d) clip: square by a rational slanted line ----------
    clipped = clip_halfplane(sq, F(1), F(2), F(1))  # x + 2y <= 1
    # vertices: (0,0), (1,0), (0,1/2); area = integral_0^1 (1-x)/2 dx
    # = 1/4, and the new vertex (0, 1/2) is exact
    case("geometry: clip keeps (0,0),(1,0) and cuts at (0,1/2)",
         (F(0), F(0)) in clipped and (F(1), F(0)) in clipped
         and (F(0), F(1, 2)) in clipped)
    case("geometry: clip area equals exact integral 1/4",
         shoelace_area(clipped) == F(1, 4))

    # ---- (L2) orientation law: CW input is detected/reversed ------
    cw = sq[::-1]
    a = shoelace_area(cw)
    case("geometry L2: CW ring has negative signed area", a < 0)
    fixed = ccw_order(list(cw))
    case("geometry L2: ccw_order fixes CW input",
         shoelace_area(fixed) == 1)

    # ---- (L1) content-keyed cache law ------------------------------
    net = control_net_separable()
    fc = FevalCache(net)
    v1 = fc(F(1, 2), F(1, 3))
    v2 = fc(F(3, 6), F(2, 6))          # same VALUES, new objects
    case("cache L1: value-equal keys hit one entry "
         "(content-keyed, no id())",
         v1 == v2 and fc.hits == 1 and fc.misses == 1)
    v3 = fc(F(1, 2), F(1, 3))
    case("cache L1: repeated key hits", fc.hits == 2)

    # ---- (iii-e) off-origin wall intersections (sign-law case) ----
    # lines x = 1, y = 2, x + y = 3, x - y = 0 (all OFF the origin):
    wl = [(F(1), F(0), F(-1)), (F(0), F(1), F(-2)),
          (F(1), F(1), F(-3)), (F(1), F(-1), F(0))]
    case("geometry: wall_intersection x=1 & y=2 -> (1,2)",
         wall_intersection(wl[0], wl[1]) == (F(1), F(2)))
    case("geometry: wall_intersection x=1 & x+y=3 -> (1,2)",
         wall_intersection(wl[0], wl[2]) == (F(1), F(2)))
    case("geometry: wall_intersection y=2 & x+y=3 -> (1,2)",
         wall_intersection(wl[1], wl[2]) == (F(1), F(2)))
    case("geometry: wall_intersection x-y=0 & x+y=3 -> (3/2,3/2)",
         wall_intersection(wl[3], wl[2]) == (F(3, 2), F(3, 2)))
    case("geometry: parallel walls -> None",
         wall_intersection(wl[0], (F(2), F(0), F(-4))) is None)

    # ---- build_factor merge regression cases (REPAIR 2026-11-21:
    # the stale-end bug — attempt 1 crashed on a merged factor; a
    # factor's breakpoint chain must ALWAYS end at the domain end)
    bps_c, sls_c, ics_c = build_factor(
        [F(-16), F(7), F(16)], lambda x: F(7))
    case("factor merge: constant factor chain spans the domain",
         bps_c == [F(-16), F(16)] and sls_c == [F(0)]
         and ics_c == [F(7)])
    bps_t, sls_t, ics_t = build_factor(
        [F(-16), F(0), F(7, 2), F(16)],
        lambda y: y if y > 0 else F(0))
    case("factor merge: trailing merge ends at domain end",
         bps_t == [F(-16), F(0), F(16)] and sls_t == [F(0), F(1)])
    bps_m, sls_m, ics_m = build_factor(
        [F(-4), F(1), F(3), F(8)],
        lambda x: (x - F(3)) if x > F(3) else F(0))
    case("factor merge: mid merge chain [-4,3,8] slopes [0,1]",
         bps_m == [F(-4), F(3), F(8)] and sls_m == [F(0), F(1)]
         and ics_m[1] == F(-3))
    case("factor merge: reconstruction exact on merged pieces",
         all(sls_t[k] * xx + ics_t[k]
             == (xx if xx > 0 else F(0))
             for k in range(len(bps_t) - 1)
             for xx in (bps_t[k], (bps_t[k] + bps_t[k + 1]) / 2,
                        bps_t[k + 1])))

    # ---- (i)+(ii) controls: the two known-answer nets, full engine
    rec = analyze_net("control-separable", net, lambda s: None)
    case("control (i): relu(x1)+relu(x2) CERTIFIED separable",
         rec["separable"] is True)
    case("control (i): coverage identity exact on the separable "
         "control", rec["coverage_ok"] and
         F(rec["coverage_area_sum"]) == (2 * F(rec["M"])) ** 2)
    case("control (i): LB == 0 on the separable control",
         F(rec["LB_components"]["LB"]) == 0 and
         F(rec["nu_per_kink_PRIMARY"]) == 0)
    fu = rec["factors"]["u"]
    case("control (i): u factor has breakpoints [-M,0,M] slopes [0,1]",
         [F(x) for x in fu["breakpoints"]]
         == [-F(rec["M"]), F(0), F(rec["M"])]
         and [F(x) for x in fu["slopes"]] == [F(0), F(1)])
    case("control (i): byte accounting present "
         "(bytes_sep/bytes_region)",
         rec["bytes_sep"] > 0 and rec["bytes_region_e018_convention"]
         > 0)
    case("control (i): separable control is NOT a kink-escape",
         rec["kink_escape"] is False)

    netns = control_net_nonseparable()
    recns = analyze_net("control-nonseparable", netns, lambda s: None)
    case("control (ii): mixed net REJECTED",
         recns["separable"] is False)
    case("control (ii): witness is exact and nonzero",
         F(recns["witness"]["H_value"]) != 0)
    # known answers: on [−1,1]², Δ = f(1,1)+f(−1,−1)−f(1,−1)−f(−1,1)
    # = 2 + 0 − 2 − 2 = −2 so LB_rect >= 1/2; and H(1,1) = −2 so
    # LB_H >= 1/2 (both rectangles/points are in the registered
    # family/vertex sets for this net: M = 2, walls x±y=0).
    case("control (ii): LB_rect >= 1/2 (known rectangle)",
         F(recns["LB_components"]["LB_rect"]) >= F(1, 2))
    case("control (ii): LB_H >= 1/2 (known H value 2 at (1,1))",
         F(recns["LB_components"]["LB_H"]) >= F(1, 2))
    case("control (ii): LB > 0 rigorous",
         F(recns["LB_components"]["LB"]) > 0)
    case("control (ii): coverage identity exact on the mixed net",
         recns["coverage_ok"] and
         F(recns["coverage_area_sum"]) == (2 * F(recns["M"])) ** 2)

    # ---- universe counts (STOP-not-guess checks re-verified) -----
    case("universe: 28 cohort + 408 family + 6 D-nets = 414+28",
         len(NETS) == 28 and len(degenerate_universe()) == 414)

    log("== SELF-TEST BATTERY: %d/%d cases PASS =="
        % (sum(ok), len(ok)))
    return sum(ok) == len(ok)


# =====================================================================
# MAIN / CLI
# =====================================================================

def run_census():
    out = open(os.path.join(HERE, "run-output.txt"), "w")

    def log(s):
        print(s, flush=True)
        out.write(s + "\n")
        out.flush()

    # §7.3: the battery runs FIRST and must pass before any census
    # output is reported (its output goes into the same transcript).
    assert battery(log), "battery must pass before any census output"
    t0 = time.time()
    log("exp-049 H016 certified additive-separability census "
        "(frozen prereg 1870ad1)")
    cohort, degenerate = [], []
    log("== stratum 1: the 28-net cohort ==")
    for k in NETS:
        net, _ = fc1.random_net(k)
        cohort.append(safe_analyze("rand%02d" % k, net, log))
    log("== stratum 2: the 414-net degenerate universe ==")
    for (name, net) in degenerate_universe():
        degenerate.append(safe_analyze(name, net, log))
    log("== stratum 3: trained differential — DESIGN ONLY, not run "
        "(prereg §1.3) ==")
    verdict = adjudicate(cohort, degenerate, log)
    results = {
        "prereg": "knowledge/frontiers/FH/PREREGISTRATION-H016-EXP049.md"
                  " @ 1870ad14310476af0d822d48f57f670ea3976c7d",
        "launched": LAUNCHED,
        "selftest_battery_passed": True,
        "cohort": {r["net"]: r for r in cohort},
        "degenerate": {r["net"]: r for r in degenerate},
        "adjudication": verdict,
        "total_seconds_wallclock_meta": round(time.time() - t0, 1),
    }
    with open(os.path.join(HERE, "results-e049.json"), "w") as f:
        json.dump(results, f, indent=1)
    log("results -> %s/results-e049.json" % HERE)
    log("total wall-clock: %.1fs" % (time.time() - t0))


def main():
    if "--selftest" in sys.argv:
        battery()
        return
    if "--launch" in sys.argv:
        if not LAUNCHED:
            raise SystemExit(
                "exp-049 executor is REGISTERED NOT LAUNCHED.  The "
                "census is the orchestrator's launch act: flip "
                "LAUNCHED = True in run_exp049.py as a one-line queue "
                "edit after executor review, then re-run --launch. "
                "Refusing.")
        run_census()
        return
    raise SystemExit(
        "exp-049 H016 executor is REGISTERED NOT LAUNCHED.  Modes: "
        "--selftest (the §7.3 battery; sanctioned at registration), "
        "--launch (census; requires the orchestrator's LAUNCHED=True "
        "launch act).")


if __name__ == "__main__":
    main()
