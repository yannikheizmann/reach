#!/usr/bin/env python3
"""exp-050 H014 EXECUTOR — the exact moment-fingerprint census.

REGISTERED **NOT LAUNCHED** (2026-11-21, before any census run; the
only execution sanctioned at registration is the §7.3 self-test
battery via `--selftest`, which includes a seconds-scale single-net
integrator smoke and NO census, NO pair scan on cohort nets, NO
results files).  Frozen prereg:
knowledge/frontiers/FH/PREREGISTRATION-H014-EXP050.md (including the
orchestrator FREEZE layer §13 — binding, in particular item 4: the
§7.3(ii) control runs the INTEGRATOR on the fixed registered control
domain [−1,1]² via the same exact clipping path as the §4.2
W-clipping, independent of the control net's own certified box).
The census runs ONLY when the orchestrator flips LAUNCHED to True
and invokes `--launch` (a separate orchestrator launch act after
executor review — the exp-049 house pattern, crash lessons included).

=====================================================================
§2.2/§2.5 THE MOMENT INTEGRATOR — independent re-derivation
=====================================================================

Per cell C (f|_C(x) = c0 + c1 x1 + c2 x2, the frozen `reps.build`/
`subset_cells` affine terms; term format ((t0,t1), tb) means
f = tb + t0*x1 + t1*x2) and multi-index α = (a,b):

    ∫_C x1^a x2^b f dx = c0·G(C;a,b) + c1·G(C;a+1,b) + c2·G(C;a,b+1),

with the polygon monomial integral computed by GREEN'S THEOREM,
re-derived here from scratch (NOT imported, NOT copied from
audits/scratch-w2-smoke/w2_smoke.py — the smoke's report records two
bugs in that scratch geometry: a Green orientation slip, exactly
this sign convention, and an id()-keyed cache collision):

    G(C; p, q) := ∫_C x^p y^q dA = ∮_∂C M dy,
    M(x,y) := x^{p+1} y^q / (p+1),   ∂M/∂x = x^p y^q,

(Green: ∮ P dx + Q dy = ∫∫ (∂Q/∂x − ∂P/∂y) dA with P = 0, Q = M;
POSITIVE orientation = CCW gives the + sign — the smoke's slip is
discharged by the L2 sign law below).  Per CCW edge A→B with exact
rational parametrization x(t) = x1 + t(x2−x1), y(t) = y1 + t(y2−y1),
t ∈ [0,1], the binomial theorem gives

    x(t)^{p+1} = Σ_k C(p+1,k) x1^{p+1−k} (tΔx)^k,
    y(t)^q     = Σ_j C(q,j)   y1^{q−j}   (tΔy)^j,

so the edge contribution is

    Δy/(p+1) · Σ_{k,j} C(p+1,k) C(q,j) x1^{p+1−k} y1^{q−j}
                     Δx^k Δy^j / (k+j+1),

every step an exact Fraction (degree ≤ M_cap+1 = 9 monomials; the
engine is exercised up to total degree 9 = the integrand x^p y^q
f-factor shifts of the 45 registered α's).  NO floats anywhere in a
reported value.

LAWS (§2.5, binding, the exp-049 laws carried over):
  L1: the only cache (_G_CACHE) is CONTENT-keyed — the key is the
      canonical vertex ring (value-deduped, rotated to the
      lexicographically minimal vertex) plus (p,q); Fractions hash
      and compare BY VALUE.  No id() anywhere.  Verified by battery
      cases (value-equal keys; rotation-equal rings).
  L2: every area/line-integral computation carries an orientation
      SIGN CHECK: green_G asserts a strictly positive signed area
      for every ring it integrates (a CW ring raises before any
      moment is produced); ccw_order checks the shoelace sign and
      reverses on negative.  Verified by battery cases (CW input
      detected and fixed; green_G refuses CW rings).
  L3: the battery includes known polygons (unit square, unit right
      triangle, axis-aligned rational rectangle with independent
      product-formula values, slanted-clip triangle hand values),
      the §7.3 controls (closed-form identity for ALL 45 α's on
      both boxes; the hand-computed control net end-to-end on the
      fixed [−1,1]² control domain), the degenerate clip edges of
      THIS engine (empty clip, sliver, wall through box corner,
      corner-tangent line), synthetic pair-scan/greedy/adjudication
      coverage (the exp-049 attempt-1 lesson: a battery that never
      exercises a code path is a battery that misses its bugs), and
      a seconds-scale single-net integrator smoke on one real
      cohort net (rand02; no census, no results files).

=====================================================================
DECISIONS (registered dispositions of frozen-text ambiguities; every
one flagged for orchestrator review before launch; none widens any
claim — the exp-049 D-pattern)
=====================================================================
D1. netid format: "rand%02d" % k (the exp-028/exp-049 cohort naming).
    Fixed width (all 28 ids are 6 chars) keeps the FING encoding
    byte-comparable across nets (the §10.3 hidden-slack scrutiny).
D2. Kink-escape flag (§4.3): flagged ⟺ NO REGION wall line
    (rep["region"]["walls"], the frozen exp-018 function-level wall
    column — the same wall set as bytes_region) intersects the OPEN
    box W = (−4,4)² (exact corner sign-straddle test min<0<max; the
    exp-049 D4 precedent).  Consistency assert: when flagged, all
    full-dim clipped cells must carry ONE affine term (f is affine
    on W).  (Arrangement-cell facets that are not kink walls never
    bound f-terms differences, so region walls are the honest
    "wall structure" of §4.3.)
D3. n_walls_clip_W (§3.3): the number of REGION wall LINES meeting
    the CLOSED box [−4,4]² (min ≤ 0 ≤ max over corners) — the walls
    whose halfplanes can participate in clipping.  (Open vs closed
    is not pinned by the prereg; closed is the natural "walls
    intersecting W" for a clipping-structure count.  Flagged.)
D4. The §7.2(ii) gate (Σ clipped areas == 64) structurally presupposes
    B ⊇ W, i.e. M ≥ 4 (cells tile B; the clip covers W iff W ⊆ B).
    Registered as an EXPLICIT per-net assert (verified at
    registration: all 28 cohort nets have M ≥ 217/30 > 4), so a
    breach is unambiguously an engine/gate failure → VOID, never a
    silent structural excuse.
D5. The §7.3(ii) control (freeze item 4, binding): the control net
    is constructed IN-FORMAT via the frozen rp.Net data structure
    (W1 = I, b1 = 0, W2 = I, b2 = 0, out-weights (1,1); [2,2,2,1]),
    confirmed by construction AND exact spot evaluation; its
    arrangement cells are extracted by the SAME frozen machinery
    calls as the census (own certified box B_c = [−2,2]² ⊇ the
    control domain, asserted), then clipped to the FIXED registered
    control domain [−1,1]² by the SAME exact clipping path as the
    §4.2 W-clipping; structural known-answers asserted on the
    clipped structure (exactly 4 full-dim cells, exactly the 2
    walls x1 = 0, x2 = 0 in the wall column).  All 45 moments are
    checked against the CORRECTED §7.3(ii) table (17 hand values,
    incl. the freeze-corrected M_c(0,0) = 2 and the two spot values
    (4,2) = 19/90, (4,4) = 2/15) AND against the closed form
    M_c(a,b) = I_a J_b + J_a I_b, I_k = 1/(k+2), J_k = 0 (odd),
    2/(k+1) (even) on [−1,1]².
D6. VOID / cost-INFEASIBLE nets (§7.5/§7.4): recorded, never patched
    (the exp-049 pattern); the census continues so the orchestrator
    sees the full state.  Pairs involving a bad net are recorded
    "VOID-NET" and excluded from M*, S_f inputs, and b; ANY bad net
    forces MIXED (§5 forced-MIXED: gate breach), so the exclusions
    never silently adjudicate a branch.
D7. Separation objects (M*, α_p, S_f, the raw accounting) read the
    CERTIFIED-BOX moments (prereg D2: separation lives on B); the
    W-moments feed the normalized byte accounting, the constant-1
    identity gate on W, and the registered §4.2 caveat output
    (whether the W-fingerprints alone separate the cohort — scanned
    on W-moments, all 45 α's, same canonical order, reported).
D8. S_f greed (§4.1): α is added iff it separates f from at least
    one cohort net NOT YET separated by the accumulated S_f (exact
    Fraction comparisons; ties impossible — exact trichotomy; the
    canonical order makes the greedy deterministic).  m_max := M*
    if finite else M_cap = 8; if some pair is UNSEPARATED, S_f is
    reported with the honest caveat (greedy still runs at m_max =
    8; the unseparated pair simply never enters the separated set).
    Empty S_f encodes as "FING:<netid>||".
D9. Cost cap (§7.4): the 60 s cap is applied to the per-net §2+§4
    stages (build → B-moments → clip/W-moments → flags/bytes_region);
    the cohort-level scans (276-pair scan, S_f greed, byte strings,
    adjudication) are exact string/Fraction operations, meta-timed
    and reported, and are NOT inside any per-net cap (flagged; any
    cohort-level stage exceeding 60 s would itself be recorded and
    forced-MIXED as a cost-cap breach).

=====================================================================
§5 BRANCH ADJUDICATION (in code, pre-committed, frozen §13.3 bars)
=====================================================================
b := wins/(28 − #kink-escapes), wins = #{f not kink-escape, good:
bytes_mom_W(f) < bytes_region(f)} (all comparisons exact Fractions).
  gate breach (VOID / INFEASIBLE) → MIXED (forced)
  kink-escape count ≥ 5           → MIXED (forced)
  M* = ∞ (UNSEPARATED pair)       → LATE (L) with the hard-KILL
                                    marker (§6: park as negative)
  M* ≤ 1 ∧ b ≥ 19/28              → EARLY (E)
  M* ≤ 1 ∧ b < 19/28              → MID (M)
  2 ≤ M* ≤ 3                      → MID (M)
  4 ≤ M* ≤ 8                      → LATE (L)
  within M: b ≤ 9/28  → M with the STORAGE-KILL sub-flag;
             9/28 < b < 19/28 → MIXED (full tables)
  within L (M* finite): the storage leg is adjudicated by b "as in
  the M branch" (STORAGE-KILL sub-flag recorded at b ≤ 9/28; a
  9/28 < b < 19/28 storage-MIXED note recorded; the L branch itself
  stands).
No post-hoc refinement; MIXED stays MIXED.
"""

import functools
import importlib.util
import json
import os
import sys
import time
from fractions import Fraction as F
from itertools import combinations
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
EXP28 = os.path.join(ROOT, "experiments", "exp-028-hinge-expansions")

# The 28-net exp-038 cohort — the frozen NETS list, VERBATIM from the
# prereg §1; loaded via the frozen exp-028 run_fc1.py::random_net LCG
# loader, imported unmodified.
NETS = [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14, 16,
        17, 18, 19, 20, 21, 24, 26, 29, 1, 4, 25]

M_CAP = 8                          # D1 (approved): 45 moments/net
WLO, WHI = F(-4), F(4)             # the frozen working box W
CAP_SECONDS = 60                   # §7.4 cost cap (single CPU, nice 20)

LAUNCHED = True  # flipped by the orchestrator's launch act 2026-11-21 (launch review in README.md; registration commit 24d7177)  # flipped ONLY by the orchestrator's launch act
                    # (a one-line queue edit after executor review)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


# frozen loaders, imported UNMODIFIED (§2.1 machinery ground truth):
fc1 = _load("run_fc1", os.path.join(EXP28, "run_fc1.py"))
reps = fc1.reps                    # exp-018 machinery (verbatim)
rp = fc1.rp
tropics = reps.tropics             # exp-017 namespace (verbatim)
e2b = reps.e2b
e4 = reps.e4
net_eval = reps.net_eval           # ground-truth evaluation

assert len(NETS) == 28, "cohort NETS list must have 28 entries"


# =====================================================================
# §2.3 THE CANONICAL α ORDER (pre-committed, deterministic, total)
# =====================================================================

def canonical_alphas(mcap=M_CAP):
    """All (a,b) with a+b ≤ mcap, ordered by total degree ascending,
    then a DESCENDING (§2.3).  Level 1 reads (1,0),(0,1); level 2
    reads (2,0),(1,1),(0,2); …"""
    return sorted(((a, b) for a in range(mcap + 1)
                   for b in range(mcap + 1 - a)),
                  key=lambda t: (t[0] + t[1], -t[0]))


ALPHAS = canonical_alphas()
assert len(ALPHAS) == 45, "M_cap=8 must give (9*10)/2 = 45 moments"


# =====================================================================
# GEOMETRY ENGINES — independent re-derivation (L1/L2/L3 binding)
# =====================================================================

def poly_vertices(cons):
    """Exact vertex enumeration of the (bounded, full-dim) convex
    polygon {x : a.x <= b} for cons = [((a1,a2), b), ...].

    Re-derived here: a point is a vertex iff it is the intersection
    of two non-parallel constraint boundary lines and satisfies
    every constraint (every such feasible intersection is a genuine
    0-dim face: it lies on the boundary of each of its two
    halfplanes, so any ball around it leaves at least one).  Exact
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
    out = []
    for p in pts:                     # dedupe (3 lines through a point)
        if p not in out:
            out.append(p)
    return out


def shoelace_area(pts):
    """Exact SIGNED shoelace area.  The SIGN is the orientation
    datum; every caller carries an L2 sign check (green_G asserts
    strictly positive; ccw_order reverses on negative)."""
    assert len(pts) >= 3, "degenerate ring passed to shoelace"
    s = F(0)
    n = len(pts)
    for i in range(n):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % n]
        s += x1 * y2 - x2 * y1
    return s / 2


def _ang_half(p, c):
    """Angular half around c: 1 for the open upper half plus the
    positive x-ray, 0 otherwise (exact, no floats)."""
    dy = p[1] - c[1]
    dx = p[0] - c[0]
    return 1 if (dy > 0 or (dy == 0 and dx > 0)) else 0


def ccw_order(pts):
    """Exact CCW ordering of a convex polygon's distinct vertices
    around the exact vertex centroid (strictly interior for a
    full-dim convex polygon; two distinct extreme points never share
    a ray from an interior point, so angular ties cannot occur).
    L2: the resulting orientation sign is CHECKED; a negative signed
    area triggers a reversal and the final sign must be positive."""
    ring = []
    for p in pts:
        if not ring or p != ring[-1]:
            ring.append(p)
    while len(ring) > 1 and ring[0] == ring[-1]:
        ring.pop()
    assert len(ring) >= 3, "ccw_order needs >= 3 distinct vertices"
    n = len(ring)
    cx = sum(p[0] for p in ring) / n
    cy = sum(p[1] for p in ring) / n

    def angkey(p):
        return (_ang_half(p, (cx, cy)), )

    def cmp(p, q):
        hp, hq = angkey(p)[0], angkey(q)[0]
        if hp != hq:
            return -1 if hp > hq else 1      # upper half first: CCW
        cr = ((p[0] - cx) * (q[1] - cy)
              - (p[1] - cy) * (q[0] - cx))
        if cr > 0:
            return -1                        # p at smaller angle
        if cr < 0:
            return 1
        assert False, "angular tie (impossible for extreme points)"

    # stable exact sort via the comparator (no float key anywhere)
    ring.sort(key=functools.cmp_to_key(cmp))
    area = shoelace_area(ring)
    if area < 0:                             # L2: check, reverse
        ring.reverse()
        area = shoelace_area(ring)
    assert area > 0, "ccw_order: non-positive orientation after fix"
    return ring


def clip_halfplane(pts, a1, a2, b):
    """Exact convex clipping of a CCW ring by the halfplane
    a1*x + a2*y <= b (Sutherland–Hodgman, exact rational intersection
    parameters; boundary points kept).  Output: CCW ring, possibly
    with collinear points, possibly < 3 points (empty/degenerate)."""
    if not pts:
        return []
    out = []
    prev = pts[-1]
    pin = a1 * prev[0] + a2 * prev[1] <= b
    for cur in pts:
        cin = a1 * cur[0] + a2 * cur[1] <= b
        if cin != pin:
            d = (a1 * cur[0] + a2 * cur[1]) - (a1 * prev[0]
                                               + a2 * prev[1])
            t = (b - (a1 * prev[0] + a2 * prev[1])) / d
            out.append((prev[0] + t * (cur[0] - prev[0]),
                        prev[1] + t * (cur[1] - prev[1])))
        if cin:
            out.append(cur)
        prev, pin = cur, cin
    # dedupe consecutive duplicates (a clip line through a vertex)
    res = []
    for p in out:
        if not res or p != res[-1]:
            res.append(p)
    while len(res) > 1 and res[0] == res[-1]:
        res.pop()
    return res


def full_dim(pts):
    return len(pts) >= 3 and shoelace_area(pts) > 0


# =====================================================================
# §2.2 THE GREEN MOMENT INTEGRATOR (re-derived; L1 cache; L2 signs)
# =====================================================================

_G_CACHE = {}                     # (ring, p, q) -> Fraction  [L1]
_RING_AREA = {}                   # ring -> signed area (>0 asserted)
G_HITS = [0]
G_MISSES = [0]


def _ring_canonical(pts):
    """Content-canonical ring: consecutive-duplicate-free, rotated to
    start at the lexicographically minimal vertex (the ring is CCW,
    so this is a canonical form of its CONTENT — the L1 cache key)."""
    r = []
    for p in pts:
        if not r or p != r[-1]:
            r.append(p)
    while len(r) > 1 and r[0] == r[-1]:
        r.pop()
    if len(r) < 3:
        return tuple(r)
    i = min(range(len(r)), key=lambda k: r[k])
    return tuple(r[i:] + r[:i])


def green_G(pts, p, q):
    """G(C;p,q) = ∫_C x^p y^q dA by Green's theorem (see the module
    docstring derivation).  pts must be a CCW ring (L2: the signed
    area is checked ONCE per content ring and must be strictly
    positive — a CW ring raises before any value is returned).
    Content-keyed cache (L1).  Degenerate rings (< 3 points) give 0
    (zero-area content)."""
    ring = _ring_canonical(pts)
    key = (ring, p, q)
    v = _G_CACHE.get(key)
    if v is not None:
        G_HITS[0] += 1
        return v
    G_MISSES[0] += 1
    if len(ring) < 3:
        _G_CACHE[key] = F(0)
        return F(0)
    area = _RING_AREA.get(ring)
    if area is None:                       # L2 orientation sign check
        area = shoelace_area(list(ring))
        assert area > 0, \
            "L2 ORIENTATION LAW: ring with signed area %s passed " \
            "to green_G (CCW required)" % area
        _RING_AREA[ring] = area
    n = p + 1
    total = F(0)
    m = len(ring)
    for i in range(m):
        x1, y1 = ring[i]
        x2, y2 = ring[(i + 1) % m]
        dy = y2 - y1
        if dy == 0:
            continue                       # horizontal edge: ∮M dy = 0
        dx = x2 - x1
        s = F(0)
        # x(t)^n = Σ_k C(n,k) x1^(n-k) (t dx)^k ; integrand t^(k+j)
        for k in range(n + 1):
            xpart = comb(n, k) * x1 ** (n - k) * dx ** k
            if xpart == 0:
                continue
            for j in range(q + 1):
                ypart = comb(q, j) * y1 ** (q - j) * dy ** j
                if ypart == 0:
                    continue
                s += xpart * ypart / (k + j + 1)
        total += s * dy
    v = total / n                          # the 1/(p+1) of M
    _G_CACHE[key] = v
    return v


def cell_moment(poly, term, a, b):
    """§2.2: ∫_C x1^a x2^b (c0 + c1 x1 + c2 x2) with the frozen
    affine term ((t0,t1), tb) meaning f = tb + t0*x1 + t1*x2."""
    (t0, t1), tb = term
    return (tb * green_G(poly, a, b)
            + t0 * green_G(poly, a + 1, b)
            + t1 * green_G(poly, a, b + 1))


# =====================================================================
# CLOSED FORMS (§7.3 controls)
# =====================================================================

def J_k(k, L):
    """∫_{−L}^{L} t^k dt = 0 (k odd), 2 L^(k+1)/(k+1) (k even)."""
    if k % 2 == 1:
        return F(0)
    return 2 * L ** (k + 1) / (k + 1)


def box_moment_closed(a, b, L):
    """∫_{[−L,L]²} x1^a x2^b dx = J_a(L) J_b(L)."""
    return J_k(a, L) * J_k(b, L)


def control_closed(a, b):
    """M_c(a,b) = I_a J_b + J_a I_b on [−1,1]² for c = relu(x1)+relu(x2):
    I_k = ∫_{−1}^1 t^k relu(t) dt = 1/(k+2), J_k as above (L=1)."""
    I_a = F(1, a + 2)
    I_b = F(1, b + 2)
    return I_a * J_k(b, F(1)) + J_k(a, F(1)) * I_b


# =====================================================================
# §2.1 MACHINERY GLUE — cells and terms from the FROZEN namespace
# =====================================================================

def net_cells(net):
    """Full-dim live cells of `net` on its certified box, obtained by
    CALLING the frozen exp-017 functions (no loop replication of the
    machinery's internals): parents from unit_cons_from_state, cells
    from subset_cells, feasibility by e4.dim2d, box from
    certified_box.  Returns (list of (cons, term), M)."""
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
        cells.extend((c["cons"], c["term"]) for c in cL)
    return cells, M


def box_cons(L):
    """Constraints of [−L, L]² in the machinery's ((a), b) form."""
    return [((F(1), F(0)), L), ((F(-1), F(0)), L),
            ((F(0), F(1)), L), ((F(0), F(-1)), L)]


def box_polygon(L):
    return ccw_order(poly_vertices(box_cons(L)))


def _w_halfplanes():
    return [((F(1), F(0)), WHI), ((F(-1), F(0)), -WLO),
            ((F(0), F(1)), WHI), ((F(0), F(-1)), -WLO)]


def clip_cells_to_box(polys_terms, lo, hi):
    """Exact clipping of every (poly, term) to the axis box
    [lo,hi]² by the SAME Sutherland–Hodgman path as the §4.2
    W-clipping (and the §7.3(ii) control-domain clipping).  Returns
    (full-dim clipped list, exact area sum)."""
    hp = [((F(1), F(0)), hi), ((F(-1), F(0)), -lo),
          ((F(0), F(1)), hi), ((F(0), F(-1)), -lo)]
    out = []
    area = F(0)
    for poly, term in polys_terms:
        q = poly
        for (a, b) in hp:
            q = clip_halfplane(q, a[0], a[1], b)
        if full_dim(q):
            out.append((q, term))
            area += green_G(q, 0, 0)
    return out, area


def wall_hits_open_box(wall, lo, hi):
    """Exact: does the line a.x + c = 0 meet the OPEN box (lo,hi)²?
    For affine g on the closed box, the line meets the open box iff
    min < 0 < max over the closed box's corners (strict straddle)."""
    a1, a2, c = wall
    vals = [a1 * x + a2 * y + c for x in (lo, hi) for y in (lo, hi)]
    return min(vals) < 0 < max(vals)


def wall_hits_closed_box(wall, lo, hi):
    a1, a2, c = wall
    vals = [a1 * x + a2 * y + c for x in (lo, hi) for y in (lo, hi)]
    return min(vals) <= 0 <= max(vals)


# =====================================================================
# PER-NET ANALYSIS (§2 + §3 + §4, all gates, staged + timed)
# =====================================================================

class CostInfeasible(Exception):
    """§7.4 cost gate: the net's full §2+§4 computation exceeded
    60 s.  Recorded INFEASIBLE with the stage reached; ≥1 forces
    MIXED."""
    def __init__(self, name, stage, secs):
        Exception.__init__(self, "%s exceeded the 60s cap at stage %s "
                           "(%.1fs)" % (name, stage, secs))
        self.name, self.stage, self.secs = name, stage, secs


def moment_vector(polys_terms, alphas):
    """The exact 45-moment vector of f over a tiled domain:
    M(α) = Σ_cells cell_moment."""
    out = {}
    for (a, b) in alphas:
        s = F(0)
        for poly, term in polys_terms:
            s += cell_moment(poly, term, a, b)
        out[(a, b)] = s
    return out


def constant1_vector(polys, alphas):
    """The engine applied to the constant-1 function over a tiled
    domain: Σ_cells G(C; a, b) (§7.2(iii) / §7.3(i))."""
    out = {}
    for (a, b) in alphas:
        s = F(0)
        for poly in polys:
            s += green_G(poly, a, b)
        out[(a, b)] = s
    return out


def assert_constant1_identity(vec, L, what):
    """§7.3(i) closed-form identity control: the constant-1 moment
    vector over a tiling of [−L,L]² must equal J_a(L) J_b(L) for ALL
    45 α's, exactly (subsumes the §7.2(iii) zeroth-moment identity:
    at α = (0,0) it reads Σ areas = (2L)²)."""
    for (a, b), v in vec.items():
        want = box_moment_closed(a, b, L)
        assert v == want, \
            "%s: constant-1 identity FAILS at α=(%d,%d): %s != %s" \
            % (what, a, b, v, want)


def analyze_net(name, net, log):
    """Full registered §2+§4 per-net computation with all §7 gates.
    Raises AssertionError on gate breaches (caller records VOID) and
    CostInfeasible on the 60 s cap.  Returns the per-net §3 record."""
    t0 = time.time()
    t_stages = {}

    def stage(k):
        t_stages[k] = time.time() - t0
        log("  [%s] stage %s done at %.2fs" % (name, k, t_stages[k]))

    # ---- stage 1: frozen machinery (cells, terms, region, walls) ---
    rep = reps.build(net)
    cells, M = net_cells(net)
    assert M == rep["M"], "certified_box M disagrees with reps.build"
    assert len(cells) == rep["n_cells"], \
        "cell count disagrees with reps.build n_cells"
    assert M >= 4, \
        "D4: certified box B=[−M,M]² does not contain W (M=%s); " \
        "the §7.2(ii) clipped-coverage gate is structural" % M
    region_walls = list(rep["region"]["walls"])
    polys_terms = [(ccw_order(poly_vertices(cons)), term)
                   for cons, term in cells]

    # ---- stage 2: B-moments + coverage gate (i) + identity control
    area_B = F(0)
    for poly, _ in polys_terms:
        area_B += green_G(poly, 0, 0)
    assert area_B == (2 * M) ** 2, \
        "COVERAGE GATE (i): Σ cell areas %s != (2M)² = %s" \
        % (area_B, (2 * M) ** 2)
    moms_B = moment_vector(polys_terms, ALPHAS)
    assert_constant1_identity(constant1_vector([p for p, _ in
                                                 polys_terms], ALPHAS),
                              M, "%s B-domain" % name)
    stage("moments_B")

    # ---- stage 3: clip to W + W-moments + coverage gate (ii) -----
    clipped, area_W = clip_cells_to_box(polys_terms, WLO, WHI)
    assert area_W == 64, \
        "COVERAGE GATE (ii): Σ clipped-to-W areas %s != 64" % area_W
    moms_W = moment_vector(clipped, ALPHAS)
    assert_constant1_identity(constant1_vector([p for p, _ in clipped],
                                               ALPHAS),
                              F(4), "%s W-domain" % name)
    stage("clip_W_moments_W")

    # ---- stage 4: flags + frozen bytes_region column --------------
    kink_escape = not any(wall_hits_open_box(w, WLO, WHI)
                          for w in region_walls)
    if kink_escape:
        # D2 consistency: f affine on W ⟹ ONE affine term on W
        ts = {tuple(term[0]) + (term[1],) for _, term in clipped}
        assert len(ts) == 1, \
            "kink-escape flag inconsistent with %d affine terms on W" \
            % len(ts)
    n_walls_clip_W = sum(1 for w in region_walls
                         if wall_hits_closed_box(w, WLO, WHI))
    bytes_region = reps.bytes_region(rep["region"]["terms"],
                                      region_walls)
    assert bytes_region == rep["region"]["bytes"], \
        "bytes_region reproduction disagrees with the frozen column"
    stage("flags_bytes_region")

    t_stages["total"] = time.time() - t0
    if t_stages["total"] > CAP_SECONDS:
        raise CostInfeasible(name, "total", t_stages["total"])
    near_cap = t_stages["total"] > CAP_SECONDS / 2
    if near_cap:
        log("  [%s] WARNING: %.1fs is within 2x of the 60s cap"
            % (name, t_stages["total"]))
    return {
        "net": name,
        "status": "OK",
        "M": str(M),
        "n_cells": len(cells),
        "n_walls_region": len(region_walls),
        "n_walls_clip_W": n_walls_clip_W,
        "n_cells_clip_W": len(clipped),
        "kink_escape": kink_escape,
        "coverage_area_B": str(area_B),
        "coverage_area_W": str(area_W),
        "moments_B": {"%d,%d" % ab: str(v)
                      for ab, v in moms_B.items()},
        "moments_W": {"%d,%d" % ab: str(v)
                      for ab, v in moms_W.items()},
        "bytes_region_e018_convention": bytes_region,
        "seconds_wallclock_meta": round(t_stages["total"], 3),
        "seconds_per_stage_meta": {k: round(v, 3)
                                   for k, v in t_stages.items()},
        "near_cap_flag": near_cap,
        "_moms_B": moms_B,             # exact objects for the scans
        "_moms_W": moms_W,
    }


def safe_analyze(name, net, log):
    """§7.5 void rule: an assert-class divergence or a cost-cap
    breach VOIDs / INFEASIBLEs the affected net — recorded, never
    patched; the census continues so the orchestrator sees the full
    state (D6)."""
    try:
        rec = analyze_net(name, net, log)
        log("[%s] OK  M=%s cells=%d walls=%d clipW=%d kinkesc=%s "
            "(%.2fs)" % (name, rec["M"], rec["n_cells"],
                         rec["n_walls_region"], rec["n_cells_clip_W"],
                         rec["kink_escape"],
                         rec["seconds_wallclock_meta"]))
        return rec
    except CostInfeasible as e:
        log("[%s] INFEASIBLE at %s (%.1fs) — recorded (forces MIXED)"
            % (name, e.stage, e.secs))
        return {"net": name, "status": "INFEASIBLE",
                "stage_reached": e.stage,
                "seconds_wallclock_meta": round(e.secs, 3)}
    except AssertionError as e:
        log("[%s] VOID (assert-class divergence): %s" % (name, e))
        return {"net": name, "status": "VOID", "reason": str(e)}


# =====================================================================
# §2.4 PAIR SCAN / §4.1 GREEDY / §4.2 BYTE ACCOUNTING (pure functions
# over generic moment maps — battery-coverable on synthetic inputs)
# =====================================================================

def pair_scan(names, moments, alphas):
    """§2.4: for every unordered pair, the FIRST α (canonical order)
    with M_f(α) != M_g(α) (exact Fraction comparison), exhaustive
    over the registered α-set.  Returns (rows, mstar, unseparated):
    mstar = max m_p over separated pairs, None if any pair is
    UNSEPARATED (M* = ∞)."""
    rows = []
    mstar = 0
    unseparated = []
    for n1, n2 in combinations(names, 2):
        first = None
        for ab in alphas:
            if moments[n1][ab] != moments[n2][ab]:
                first = ab
                break
        if first is None:
            rows.append({"pair": [n1, n2], "alpha_p": None,
                         "m_p": None, "values": None,
                         "unseparated": True})
            unseparated.append([n1, n2])
        else:
            rows.append({"pair": [n1, n2],
                         "alpha_p": "%d,%d" % first, "m_p": first[0]
                         + first[1],
                         "values": [str(moments[n1][first]),
                                    str(moments[n2][first])],
                         "unseparated": False})
            mstar = max(mstar, first[0] + first[1])
    return rows, (None if unseparated else mstar), unseparated


def greedy_S_f(name, moments, others, alphas, m_max):
    """§4.1: process α in the canonical order over |α| ≤ m_max; add α
    to S_f iff α separates f from at least one cohort net not yet
    separated by the accumulated S_f (D8).  Returns the α-list."""
    S = []
    separated = {g: False for g in others}
    for ab in alphas:
        if ab[0] + ab[1] > m_max:
            break
        newly = [g for g in others
                 if not separated[g]
                 and moments[name][ab] != moments[g][ab]]
        if newly:
            S.append(ab)
            for g in newly:
                separated[g] = True
    return S


def fingerprint_encoding(netid, S, values):
    """D5 (approved): the pinned canonical encoding
    FING:<netid>|<α-list "a,b;a,b;…">|<values "n/d;n/d;…">, values
    the canonical lowest-terms Fraction strings (str(Fraction))."""
    return "FING:%s|%s|%s" % (
        netid,
        ";".join("%d,%d" % ab for ab in S),
        ";".join(str(v) for v in values))


def byte_accountings(records, good_names, mstar):
    """§4: per-net S_f (greedy at m_max = M* if finite else M_cap),
    both byte accountings (raw B; W-normalized PRIMARY), the frozen
    bytes_region column alongside (reproduced verbatim, never
    recomputed by a new formula).  Mutates records (adds S_f/bytes)."""
    by_name = {r["net"]: r for r in records}
    m_max = M_CAP if mstar is None else mstar
    # whole-cohort moments dict (net name -> {alpha: value}) — the
    # greedy_S_f convention (REPAIR 2026-11-21, attempt-1 crash: the
    # caller previously passed the SINGLE net's dict, a convention
    # mismatch the isolated greedy battery case could not catch)
    all_moms_B = {n: by_name[n]["_moms_B"] for n in good_names}
    for name in good_names:
        rec = by_name[name]
        others = [g for g in good_names if g != name]
        S = greedy_S_f(name, all_moms_B, others, ALPHAS, m_max)
        enc_B = fingerprint_encoding(name, S,
                                     [rec["_moms_B"][ab] for ab in S])
        enc_W = fingerprint_encoding(name, S,
                                     [rec["_moms_W"][ab] for ab in S])
        rec["S_f"] = ["%d,%d" % ab for ab in S]
        rec["S_f_caveat"] = (mstar is None) and bool(S)
        rec["bytes_mom_B_encoding"] = enc_B
        rec["bytes_mom_W_encoding"] = enc_W
        rec["bytes_mom_B"] = len(enc_B.encode("utf-8"))
        rec["bytes_mom_W"] = len(enc_W.encode("utf-8"))
        rec["bytes_mom_W_PRIMARY_less_than_bytes_region"] = \
            (rec["bytes_mom_W"]
             < rec["bytes_region_e018_convention"])


# =====================================================================
# §5 BRANCH ADJUDICATION (frozen bars, exact Fractions, D6/D7)
# =====================================================================

B_EARLY = F(19, 28)
B_KILL = F(9, 28)


def adjudicate(records, mstar, unseparated, log):
    """§5 + §13.3, pre-committed.  records: the 28 per-net records
    (good ones status OK).  Returns the adjudication dict."""
    bad = [r["net"] for r in records
           if r.get("status") in ("VOID", "INFEASIBLE")]
    good = [r for r in records if r.get("status") == "OK"]
    escapes = sum(1 for r in good if r.get("kink_escape"))
    denom = 28 - escapes
    wins = sum(1 for r in good
               if not r.get("kink_escape")
               and r.get("bytes_mom_W_PRIMARY_less_than_bytes_region"))
    out = {"void_or_infeasible": bad, "kink_escapes": escapes,
           "byte_wins": wins, "byte_denominator": denom}
    if denom == 0:
        b = None
        out["b"] = None
    else:
        b = F(wins, denom)
        out["b"] = str(b)
        out["b_approx_meta"] = float(b)          # clearly marked
    storage = None
    if b is not None:
        if b <= B_KILL:
            storage = "STORAGE-KILL (b = %s <= 9/28)" % b
        elif b < B_EARLY:
            storage = "storage MIXED (9/28 < b = %s < 19/28)" % b
        else:
            storage = "storage LIVE (b = %s >= 19/28)" % b
    out["storage_leg"] = storage

    if bad:
        out["branch"] = "MIXED (gate breach: VOID/INFEASIBLE %s)" % bad
    elif escapes >= 5:
        out["branch"] = "MIXED (kink-escape count %d >= 5)" % escapes
    elif mstar is None:
        out["branch"] = ("LATE (L): M* = INFINITY — UNSEPARATED "
                         "pair(s) %s at M_cap = 8; the hard KILL of "
                         "the H014 record fires; park as a negative"
                         % unseparated)
        out["hard_kill"] = True
    elif mstar <= 1 and b is not None and b >= B_EARLY:
        out["branch"] = "EARLY (E): M* = %d, b = %s >= 19/28" \
            % (mstar, b)
    elif mstar <= 1:
        # M* <= 1 with b < 19/28 → MID, sub-adjudicated below
        if b is not None and b <= B_KILL:
            out["branch"] = ("MID (M): M* = %d <= 1 but b = %s < "
                             "19/28; %s" % (mstar, b, storage))
        else:
            out["branch"] = ("MIXED (M*-range with 9/28 < b = %s < "
                             "19/28; full tables, orchestrator "
                             "decides)" % b)
    elif mstar >= 4:
        out["branch"] = ("LATE (L): M* = %d >= 4 — separation is "
                         "high-order; storage leg: %s"
                         % (mstar, storage))
    else:
        # 2 <= M* <= 3 → MID, sub-adjudicated by b:
        # b <= 9/28 → STORAGE-KILL; 9/28 < b < 19/28 → MIXED;
        # b >= 19/28 → MID stands with the storage leg LIVE.
        if b is not None and b <= B_KILL:
            out["branch"] = ("MID (M): 2 <= M* = %d <= 3; %s"
                             % (mstar, storage))
        elif b is not None and b < B_EARLY:
            out["branch"] = ("MIXED (M-range with 9/28 < b = %s < "
                             "19/28; full tables, orchestrator "
                             "decides)" % b)
        else:
            out["branch"] = ("MID (M): 2 <= M* = %d <= 3; storage "
                             "leg LIVE (b = %s >= 19/28)"
                             % (mstar, b))
    out["Mstar"] = ("Infinity" if mstar is None else mstar)
    log("== BRANCH: %s ==" % out["branch"])
    return out


# =====================================================================
# §7.3 SELF-TEST BATTERY (known-answer controls; L1/L2/L3; the
# exp-049 attempt-1 lesson: every engine path gets a battery case)
# =====================================================================

def control_net():
    """§7.3(ii) + freeze item 4: c = relu(x1) + relu(x2) constructed
    IN-FORMAT in the frozen [2,2,2,1] architecture (W1 = I, b1 = 0,
    W2 = I, b2 = 0, out-weights (1,1), zero out-bias) — so
    f = relu(relu(x)·1) + relu(relu(x)·2)... i.e. layer-2 acts as the
    identity on the positive part and relu∘relu = relu exactly."""
    return rp.Net([2, 2, 2, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(1), F(1)]], [F(0)]),
    ])


# the CORRECTED §7.3(ii) table (freeze layer item 1: M_c(0,0) = 2,
# not the drafted 3/2) + the two derivation spot values — the
# registered expected value set (17 hand values):
CONTROL_TABLE = {
    (0, 0): F(2),
    (1, 0): F(2, 3), (0, 1): F(2, 3),
    (2, 0): F(5, 6), (0, 2): F(5, 6),
    (1, 1): F(0),
    (2, 2): F(1, 3),
    (3, 0): F(2, 5), (0, 3): F(2, 5),
    (2, 1): F(2, 9), (1, 2): F(2, 9),
    (4, 0): F(8, 15), (0, 4): F(8, 15),
    (3, 1): F(0), (1, 3): F(0),
    (4, 2): F(19, 90), (4, 4): F(2, 15),
}


def battery(log=print):
    """The §7.3 battery (and the L1/L2/L3 laws).  ALL cases must pass
    before any census output is reported; launch mode runs this
    first (the exp-049 pattern).  Includes a seconds-scale
    single-net integrator smoke (rand02: full per-net §2 stages, all
    gates; NO census, NO pair scan on cohort nets, NO results
    files)."""
    ok = []

    def case(name, cond):
        ok.append(bool(cond))
        log("[%s] %s" % ("PASS" if cond else "FAIL", name))
        assert cond, "SELF-TEST BATTERY FAILURE: %s" % name

    # ---- canonical α order (§2.3) --------------------------------
    case("alpha order: 45 α's, total, first six as registered",
         len(ALPHAS) == 45 and ALPHAS[:6]
         == [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]
         and len(set(ALPHAS)) == 45)
    case("alpha order: graded by |α| then α1 descending (level 4)",
         ALPHAS[10:15] == [(4, 0), (3, 1), (2, 2), (1, 3), (0, 4)])

    # ---- known polygon: unit square monomial integrals -----------
    sq = [(F(0), F(0)), (F(1), F(0)), (F(1), F(1)), (F(0), F(1))]
    case("unit square: G(0,0)=1 G(1,0)=1/2 G(0,1)=1/2 G(1,1)=1/4",
         green_G(sq, 0, 0) == 1 and green_G(sq, 1, 0) == F(1, 2)
         and green_G(sq, 0, 1) == F(1, 2)
         and green_G(sq, 1, 1) == F(1, 4))
    case("unit square: G(2,0)=1/3 G(2,1)=1/6 G(0,3)=1/4",
         green_G(sq, 2, 0) == F(1, 3)
         and green_G(sq, 2, 1) == F(1, 6)
         and green_G(sq, 0, 3) == F(1, 4))

    # ---- known polygon: unit right triangle (hand values) -------
    tr = [(F(0), F(0)), (F(1), F(0)), (F(0), F(1))]
    case("unit triangle: G(0,0)=1/2 G(1,0)=1/6 G(1,1)=1/24",
         green_G(tr, 0, 0) == F(1, 2) and green_G(tr, 1, 0) == F(1, 6)
         and green_G(tr, 1, 1) == F(1, 24))
    case("unit triangle: G(0,2)=1/12 G(2,0)=1/12 G(2,1)=1/60",
         green_G(tr, 0, 2) == F(1, 12)
         and green_G(tr, 2, 0) == F(1, 12)
         and green_G(tr, 2, 1) == F(1, 60))

    # ---- axis-aligned rational rectangle, INDEPENDENT product
    #      formula (no Green in the expected values) ---------------
    R = [(F(0), F(0)), (F(3, 7), F(0)), (F(3, 7), F(5, 11)),
         (F(0), F(5, 11))]
    e23 = ((F(3, 7)) ** 3 / 3) * ((F(5, 11)) ** 4 / 4)
    e30 = ((F(3, 7)) ** 4 / 4) * (F(5, 11))
    case("rational rectangle: G(2,3) and G(3,0) match the "
         "separable product formula",
         green_G(R, 2, 3) == e23 and green_G(R, 3, 0) == e30
         and green_G(R, 0, 0) == F(15, 77))

    # ---- (L2) orientation sign law --------------------------------
    cw = sq[::-1]
    case("L2: CW ring has NEGATIVE signed area", shoelace_area(cw) < 0)
    case("L2: ccw_order fixes CW input (area == 1)",
         shoelace_area(ccw_order(list(cw))) == 1)
    raised = False
    try:
        green_G(cw, 0, 0)            # must refuse before any value
    except AssertionError:
        raised = True
    case("L2: green_G REFUSES a CW ring (orientation sign check "
         "fires)", raised)
    fixed = ccw_order(poly_vertices(box_cons(F(1))))
    case("L2: box polygon via vertex enumeration is CCW with "
         "area 4", shoelace_area(fixed) == 4)

    # ---- (L1) content-keyed cache law ------------------------------
    h0, m0 = G_HITS[0], G_MISSES[0]
    p1 = [(F(1, 2), F(1, 3)), (F(5, 6), F(1, 3)), (F(5, 6), F(2, 3)),
          (F(1, 2), F(2, 3))]
    p2 = [(F(3, 6), F(2, 6)), (F(10, 12), F(2, 6)),
          (F(10, 12), F(4, 6)), (F(3, 6), F(4, 6))]   # same VALUES
    v1 = green_G(p1, 3, 2)
    v2 = green_G(p2, 3, 2)
    case("cache L1: value-equal rings hit ONE entry "
         "(content-keyed, no id())",
         v1 == v2 and G_HITS[0] == h0 + 1 and G_MISSES[0] == m0 + 1)
    rot = p1[2:] + p1[:2]            # same ring, rotated start
    v3 = green_G(rot, 3, 2)
    case("cache L1: rotation-canonical ring hits the same entry",
         v3 == v1 and G_HITS[0] == h0 + 2 and G_MISSES[0] == m0 + 1)

    # ---- degenerate clip edges of THIS engine (the exp-049
    #      attempt-1 lesson: cover the edges the main path hits) ---
    empty = clip_halfplane(sq, F(1), F(0), F(-1))     # x <= -1
    case("clip edge: fully-outside clip is empty (area 0, G 0)",
         not full_dim(empty) and green_G(empty, 0, 0) == 0
         and green_G(empty, 2, 1) == 0)
    sliver = clip_halfplane(sq, F(0), F(-1), F(-999, 1000))
    case("clip edge: sliver of thickness 1/1000 has exact area "
         "1/1000", full_dim(sliver)
         and green_G(sliver, 0, 0) == F(1, 1000))
    corner = clip_halfplane(sq, F(1), F(1), F(2))    # x+y <= 2
    case("clip edge: corner-TANGENT line (through (1,1)) keeps the "
         "square intact",
         full_dim(corner) and shoelace_area(corner) == 1
         and set(corner) == set(sq))
    tri_clip = clip_halfplane(sq, F(1), F(1), F(1))  # x+y <= 1
    case("clip edge: line through TWO vertices cuts the exact "
         "triangle (0,0),(1,0),(0,1)",
         full_dim(tri_clip)
         and set(tri_clip) == {(F(0), F(0)), (F(1), F(0)),
                               (F(0), F(1))}
         and green_G(tri_clip, 0, 0) == F(1, 2)
         and green_G(tri_clip, 1, 0) == F(1, 6)
         and green_G(tri_clip, 1, 1) == F(1, 24))
    point = clip_halfplane(sq, F(1), F(1), F(0))      # x+y <= 0
    case("clip edge: clip to a single corner point is not full-dim "
         "and integrates to 0",
         not full_dim(point) and green_G(point, 0, 0) == 0)
    # vertex-passing cut with rational slope on a W-sized box piece:
    boxp = box_polygon(F(4))
    cut = clip_halfplane(boxp, F(1), F(2), F(4))      # x+2y <= 4
    case("clip edge: rational-slanted cut of the W box is exact "
         "(area = 64 − 16 = 48; ∫x dA = −64/3 by hand)",
         full_dim(cut) and green_G(cut, 0, 0) == 48
         and green_G(cut, 1, 0) == F(-64, 3))

    # ---- §7.3(i) closed-form identity control, ALL 45 α's --------
    for L in (F(4), F(1)):
        poly = box_polygon(L)
        good = all(green_G(poly, a, b) == box_moment_closed(a, b, L)
                   for (a, b) in ALPHAS)
        case("closed-form identity: engine == J_a(L)J_b(L) for ALL "
             "45 α's on [−%s,%s]²" % (L, L), good)

    # ---- §7.3(ii) hand-computed control net, end-to-end -----------
    net = control_net()
    # by construction: the three layers are (relu∘)affine-identity
    W1, b1 = net.layers[0]
    W2, b2 = net.layers[1]
    W3, b3 = net.layers[2]
    case("control: construction is the registered one "
         "(W1=W2=I, b's=0, out-weights (1,1))",
         W1 == [[F(1), F(0)], [F(0), F(1)]]
         and W2 == [[F(1), F(0)], [F(0), F(1)]]
         and b1 == [F(0), F(0)] and b2 == [F(0), F(0)]
         and W3 == [[F(1), F(1)]] and b3 == [F(0)])
    # AND by exact spot evaluation (incl. negative/quadrant mixes):
    spots = [((F(-3, 4), F(5, 6)), F(5, 6)),
             ((F(1, 2), F(-1, 3)), F(1, 2)),
             ((F(-1), F(-1)), F(0)),
             ((F(1), F(1)), F(2)),
             ((F(0), F(0)), F(0)),
             ((F(2), F(3)), F(5)),
             ((F(-5, 7), F(0)), F(0))]
    case("control: exact spot evaluations == relu(x1)+relu(x2)",
         all(net_eval(net, p) == want for p, want in spots))
    cells_c, Mc = net_cells(net)
    rep_c = reps.build(net)
    case("control: frozen machinery cross-asserts (4 cells, M = 2)",
         len(cells_c) == rep_c["n_cells"] == 4 and Mc == rep_c["M"]
         and Mc == 2)
    case("control: wall column is exactly {x1=0, x2=0}",
         [tuple(w) for w in rep_c["region"]["walls"]]
         == [(F(0), F(1), F(0)), (F(1), F(0), F(0))])
    # freeze item 4 (binding): clip the control cells to the FIXED
    # registered control domain [−1,1]² via the SAME clipping path:
    polys_c = [(ccw_order(poly_vertices(cons)), term)
               for cons, term in cells_c]
    clipped_c, area_c = clip_cells_to_box(polys_c, F(-1), F(1))
    case("control: exactly 4 full-dim cells on [−1,1]², tiling it "
         "exactly (Σ areas = 4)",
         len(clipped_c) == 4 and area_c == 4)
    moms_c = moment_vector(clipped_c, ALPHAS)
    case("control: all 17 CORRECTED-table hand values exact "
         "(incl. M_c(0,0)=2, freeze-corrected)",
         all(moms_c[ab] == want for ab, want in
             CONTROL_TABLE.items()))
    case("control: all 45 moments == closed form "
         "M_c = I_a J_b + J_a I_b",
         all(moms_c[ab] == control_closed(*ab) for ab in ALPHAS))
    cvec_c = constant1_vector([p for p, _ in clipped_c], ALPHAS)
    case("control: constant-1 identity on [−1,1]² for ALL 45 α's",
         all(cvec_c[ab] == box_moment_closed(ab[0], ab[1], F(1))
             for ab in ALPHAS))

    # ---- pair scan / greedy / encoding on SYNTHETIC moment maps
    #      (code-path coverage without any census object) ----------
    def mv(**kw):
        d = {}
        for ab in ALPHAS:
            d[ab] = kw.get("%d,%d" % ab, F(0))
        return d
    synA = mv(**{"0,0": F(1), "1,0": F(2)})
    synB = mv(**{"0,0": F(1), "1,0": F(5)})
    synC = mv(**{"0,0": F(7), "1,0": F(5)})
    rows, mstar_s, uns_s = pair_scan(
        ["A", "B", "C"], {"A": synA, "B": synB, "C": synC},
        ALPHAS[:5])
    case("scan: synthetic A/B first differ at (1,0), A/C and B/C "
         "at (0,0); M* = 1; none unseparated",
         mstar_s == 1 and not uns_s
         and rows[0]["alpha_p"] == "1,0"
         and rows[1]["alpha_p"] == "0,0"
         and rows[2]["alpha_p"] == "0,0")
    SA = greedy_S_f("A", {"A": synA, "B": synB, "C": synC},
                    ["B", "C"], ALPHAS[:5], 1)
    SB = greedy_S_f("B", {"A": synA, "B": synB, "C": synC},
                    ["A", "C"], ALPHAS[:5], 1)
    SC = greedy_S_f("C", {"A": synA, "B": synB, "C": synC},
                    ["A", "B"], ALPHAS[:5], 1)
    case("greedy: S_A = [(0,0),(1,0)], S_B = [(0,0),(1,0)], "
         "S_C = [(0,0)]",
         SA == [(0, 0), (1, 0)] and SB == [(0, 0), (1, 0)]
         and SC == [(0, 0)])
    # ---- byte_accountings END-TO-END (REPAIR 2026-11-21: the
    # attempt-1 KeyError was a caller/convention mismatch inside
    # byte_accountings that the isolated greedy cases could not
    # catch; the production path itself now has a battery case)
    def synrec(n, b00, b10, w00, w10, region_bytes):
        return {"net": n,
                "_moms_B": mv(**{"0,0": b00, "1,0": b10}),
                "_moms_W": mv(**{"0,0": w00, "1,0": w10}),
                "bytes_region_e018_convention": region_bytes}
    brecs = [synrec("A", F(1), F(2), F(1), F(2), 90),
             synrec("B", F(1), F(5), F(1), F(9), 90),
             synrec("C", F(7), F(5), F(3), F(5), 10)]
    byte_accountings(brecs, ["A", "B", "C"], 1)
    case("byte_accountings: production path end-to-end "
         "(S_f, encodings, byte counts, W-win flags)",
         brecs[0]["S_f"] == ["0,0", "1,0"]
         and brecs[1]["S_f"] == ["0,0", "1,0"]
         and brecs[2]["S_f"] == ["0,0"]
         and brecs[0]["bytes_mom_B_encoding"]
         == "FING:A|0,0;1,0|1;2"
         and brecs[0]["bytes_mom_B"]
         == len("FING:A|0,0;1,0|1;2".encode("utf-8"))
         and brecs[0]["bytes_mom_W_PRIMARY_less_than_bytes_region"]
         is True      # 18 < 90
         and brecs[2]["bytes_mom_W_PRIMARY_less_than_bytes_region"]
         is False)    # "FING:C|0,0|7" = 12 >= 10
    rows_u, mstar_u, uns_u = pair_scan(
        ["A", "D"], {"A": synA, "D": dict(synA)}, ALPHAS[:5])
    case("scan: identical synthetic maps are UNSEPARATED "
         "(M* = ∞ path)",
         mstar_u is None and uns_u == [["A", "D"]]
         and rows_u[0]["unseparated"] is True)
    enc = fingerprint_encoding("t", [(0, 0), (1, 0)],
                               [F(2), F(5, 3)])
    case("encoding: pinned FING format is exact and byte-counted",
         enc == "FING:t|0,0;1,0|2;5/3"
         and len(enc.encode("utf-8")) == 20)
    enc_empty = fingerprint_encoding("t", [], [])
    case("encoding: empty S_f encodes as FING:t||",
         enc_empty == "FING:t||")

    # ---- adjudication on SYNTHETIC records (branch-path coverage)
    def synrecs(escapes, wins, n=28, bad=0):
        recs = []
        made_win = 0
        for i in range(n):
            if i < bad:
                recs.append({"net": "v%d" % i, "status": "VOID"})
            elif i < bad + escapes:
                recs.append({"net": "e%d" % i, "status": "OK",
                             "kink_escape": True,
                             "bytes_mom_W": 999,
                             "bytes_region_e018_convention": 100,
                             "bytes_mom_W_PRIMARY_less_than"
                             "_bytes_region": False})
            else:
                win = made_win < wins
                made_win += 1 if win else 0
                recs.append({"net": "n%d" % i, "status": "OK",
                             "kink_escape": False,
                             "bytes_mom_W": 10 if win else 999,
                             "bytes_region_e018_convention": 100,
                             "bytes_mom_W_PRIMARY_less_than"
                             "_bytes_region": win})
        return recs
    a1 = adjudicate(synrecs(0, 20), 1, [], lambda s: None)
    case("adjudicate: M*=1, b=20/28 → EARLY (E)",
         a1["branch"].startswith("EARLY (E)"))
    a2 = adjudicate(synrecs(0, 5), 1, [], lambda s: None)
    case("adjudicate: M*=1, b=5/28 → MID with STORAGE-KILL",
         a2["branch"].startswith("MID (M)")
         and a2["storage_leg"].startswith("STORAGE-KILL"))
    a3 = adjudicate(synrecs(0, 14), 3, [], lambda s: None)
    case("adjudicate: M*=3, b=14/28 → MIXED (9/28 < b < 19/28)",
         a3["branch"].startswith("MIXED"))
    a4 = adjudicate(synrecs(0, 22), 6, [], lambda s: None)
    case("adjudicate: M*=6, b=22/28 → LATE (L)",
         a4["branch"].startswith("LATE (L)")
         and "STORAGE" not in a4["storage_leg"])
    a5 = adjudicate(synrecs(0, 22), None, [["A", "D"]],
                    lambda s: None)
    case("adjudicate: M*=∞ → LATE with the hard-KILL marker",
         a5["branch"].startswith("LATE (L)")
         and a5.get("hard_kill") is True)
    a6 = adjudicate(synrecs(5, 20), 1, [], lambda s: None)
    case("adjudicate: 5 kink-escapes force MIXED",
         a6["branch"].startswith("MIXED (kink-escape"))
    a7 = adjudicate(synrecs(0, 20, bad=1), 1, [], lambda s: None)
    case("adjudicate: a VOID net forces MIXED (gate breach)",
         a7["branch"].startswith("MIXED (gate breach"))
    a8 = adjudicate(synrecs(0, 20), 2, [], lambda s: None)
    case("adjudicate: M*=2, b=20/28 → MID (storage LIVE)",
         a8["branch"].startswith("MID (M)")
         and a8["storage_leg"].startswith("storage LIVE"))
    a9 = adjudicate(synrecs(0, 19), 2, [], lambda s: None)
    case("adjudicate: boundary b = 19/28 exactly → MID (>= bar)",
         a9["branch"].startswith("MID (M)")
         and F(a9["b"]) == F(19, 28))
    a10 = adjudicate(synrecs(0, 9), 2, [], lambda s: None)
    case("adjudicate: boundary b = 9/28 exactly → MID with "
         "STORAGE-KILL (<= bar)",
         a10["branch"].startswith("MID (M)")
         and a10["storage_leg"].startswith("STORAGE-KILL"))
    a11 = adjudicate(synrecs(0, 10), 2, [], lambda s: None)
    case("adjudicate: b = 10/28 just above the kill bar → MIXED",
         a11["branch"].startswith("MIXED"))

    # ---- universe counts (STOP-not-guess) --------------------------
    case("universe: the frozen cohort NETS list has 28 entries",
         len(NETS) == 28 and len(set(NETS)) == 28)

    # ---- seconds-scale single-net integrator smoke (rand02; full
    #      per-net §2 stages + gates; NO census / NO results files) -
    net02, _ = fc1.random_net(2)
    rec02 = analyze_net("rand02", net02, lambda s: None)
    case("smoke rand02: per-net gates all pass (coverage B and W, "
         "constant-1 identities both domains)",
         rec02["status"] == "OK"
         and F(rec02["coverage_area_B"]) == (2 * F(rec02["M"])) ** 2
         and F(rec02["coverage_area_W"]) == 64)
    case("smoke rand02: 45+45 exact moment values keyed by the "
         "canonical α strings, every value an exact Fraction string",
         set(rec02["moments_B"])
         == {"%d,%d" % ab for ab in ALPHAS}
         and set(rec02["moments_W"])
         == {"%d,%d" % ab for ab in ALPHAS}
         and all(F(v).denominator != 0
                 for v in list(rec02["moments_B"].values())
                 + list(rec02["moments_W"].values())))
    case("smoke rand02: bytes_region reproduced == frozen column",
         rec02["bytes_region_e018_convention"] > 0)
    case("smoke rand02: seconds-scale (%.2fs < 60s cap)"
         % rec02["seconds_wallclock_meta"],
         rec02["seconds_wallclock_meta"] < CAP_SECONDS)
    log("  [smoke rand02] stages: %s"
        % rec02["seconds_per_stage_meta"])

    log("== SELF-TEST BATTERY: %d/%d cases PASS =="
        % (sum(ok), len(ok)))
    return sum(ok) == len(ok)


# =====================================================================
# THE CENSUS (launch mode only)
# =====================================================================

def run_census():
    out = open(os.path.join(HERE, "run-output.txt"), "w")

    def log(s):
        print(s, flush=True)
        out.write(s + "\n")
        out.flush()

    # §7.3: the battery runs FIRST and gates ALL census output
    assert battery(log), "battery must pass before any census output"
    t0 = time.time()
    log("exp-050 H014 exact moment-fingerprint census "
        "(frozen prereg PREREGISTRATION-H014-EXP050.md)")

    # ---- stratum: the 28-net cohort, per-net stages ---------------
    log("== the 28-net cohort (frozen NETS list; exp-028 LCG "
        "loader, unmodified) ==")
    records = []
    for k in NETS:
        net, _ = fc1.random_net(k)
        records.append(safe_analyze("rand%02d" % k, net, log))
    good = [r["net"] for r in records if r.get("status") == "OK"]
    bad = [r["net"] for r in records if r.get("status") != "OK"]

    # ---- cohort-level scans (meta-timed; D9) ----------------------
    t_scan = time.time()
    moments = {r["net"]: r["_moms_B"] for r in records
               if r.get("status") == "OK"}
    pair_rows, mstar, unseparated = pair_scan(good, moments, ALPHAS)
    hardest = ([r["pair"] for r in pair_rows
                if not r["unseparated"] and r["m_p"] == mstar]
               if mstar is not None else [])
    log("== 276-pair scan done: M* = %s, hardest pairs: %s =="
        % ("Infinity" if mstar is None else mstar, hardest))
    # §4.2 caveat output: do the W-fingerprints alone separate?
    moments_W = {r["net"]: r["_moms_W"] for r in records
                 if r.get("status") == "OK"}
    w_rows, w_mstar, w_unsep = pair_scan(good, moments_W, ALPHAS)
    log("== W-fingerprint separation (caveat output): all pairs "
        "separated on W = %s (M*_W = %s, unseparated %s) =="
        % (not w_unsep,
           "Infinity" if w_mstar is None else w_mstar, w_unsep))
    t_pair_scan = time.time() - t_scan

    # ---- S_f greed + byte accountings ------------------------------
    t_b = time.time()
    byte_accountings(records, good, mstar)
    for r in records:
        if r.get("status") == "OK":
            log("  [%s] |S_f|=%d bytes_B=%d bytes_W=%d bytes_region=%d"
                % (r["net"], len(r["S_f"]), r["bytes_mom_B"],
                   r["bytes_mom_W"],
                   r["bytes_region_e018_convention"]))
    t_bytes = time.time() - t_b

    # ---- §5 adjudication -------------------------------------------
    verdict = adjudicate(records, mstar, unseparated, log)

    # ---- §3 registered outputs --------------------------------------
    for r in records:
        r.pop("_moms_B", None)
        r.pop("_moms_W", None)
    results = {
        "prereg": "knowledge/frontiers/FH/"
                  "PREREGISTRATION-H014-EXP050.md (incl. §13 freeze)",
        "launched": LAUNCHED,
        "selftest_battery_passed": True,
        "m_cap": M_CAP,
        "working_box_W": "[−4,4]² (exp-038 frozen comparability box)",
        "cohort": {r["net"]: r for r in records},
        "pair_scan_276_B_PRIMARY": pair_rows,
        "Mstar": ("Infinity" if mstar is None else mstar),
        "hardest_pairs": hardest,
        "unseparated_pairs": unseparated,
        "W_fingerprint_separation_caveat_output": {
            "all_pairs_separated_on_W": not w_unsep,
            "Mstar_W": ("Infinity" if w_mstar is None else w_mstar),
            "unseparated_on_W": w_unsep,
            "pair_rows_W": w_rows,
        },
        "adjudication": verdict,
        "cohort_level_seconds_meta": {
            "pair_scan_276x2": round(t_pair_scan, 3),
            "greedy_and_bytes": round(t_bytes, 3)},
        "total_seconds_wallclock_meta": round(time.time() - t0, 1),
        "bad_nets": bad,
    }
    with open(os.path.join(HERE, "results-e050.json"), "w") as f:
        json.dump(results, f, indent=1)
    log("results -> %s/results-e050.json" % HERE)
    log("total wall-clock: %.1fs" % (time.time() - t0))


# =====================================================================
# MAIN / CLI
# =====================================================================

def main():
    if "--selftest" in sys.argv:
        battery()
        return
    if "--launch" in sys.argv:
        if not LAUNCHED:
            raise SystemExit(
                "exp-050 executor is REGISTERED NOT LAUNCHED.  The "
                "census is the orchestrator's launch act: flip "
                "LAUNCHED = True in run_exp050.py as a one-line "
                "queue edit after executor review, then re-run "
                "--launch.  Refusing.")
        run_census()
        return
    raise SystemExit(
        "exp-050 H014 executor is REGISTERED NOT LAUNCHED.  Modes: "
        "--selftest (the §7.3 battery, sanctioned at registration), "
        "--launch (census; requires the orchestrator's LAUNCHED=True "
        "launch act).")


if __name__ == "__main__":
    main()
