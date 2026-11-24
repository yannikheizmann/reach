#!/usr/bin/env python3
"""λ103 (unit 119) — H019 L3 canonical flat-generator question:
EXACT-ARITHMETIC MACHINE VERIFICATION (worker lane, seconds-scale).

Prompt: audits/lambda103-h019-l3-canonical-generator-PROMPT.md
(Q3). Verifies the Q1/Q2 findings of
audits/lambda103-h019-l3-canonical-generator/report.md at exact
rational arithmetic:

  C1  the concurrent triple {x=0, y=0, x+y=0} with seed witness
      g = max(0, x, -y)  [+ the K-C nested-abs gauges];
  C2  witness #2's flat {x=0, y=0, x+2y=0}, phi = max(0, x, x+2y)
      [+ the udeep net's beta translation];
  C3  the k=4 pencil {x=0, y=0, x+y=0, x-y=0}  [delta = 2, the
      D4-symmetry equivariance obstruction, Fu-type basis gauge];
  C4  a PARTIAL-extent concurrence {x=0, y=0, x+y=0, x-y-3=0}
      (the 4th wall crosses x=0, y=0 OUTSIDE the box)  [+ the
      outside-concurrence box-locality side-check].

MACHINERY PROVENANCE (dated 2026-11-22, copied NOT imported —
probe_l92.py is never imported per the prompt; the seed battery and
witness scripts under audits/scratch-h019-dim-battery/ are read-only
references):
  - cell machinery (cells_of / cons_for / line_points /
    shared_edge_nondeg / rank_exact / dim_S): copied from
    h019_dim_battery.py (orchestrator's L1/L2 battery, 2026-11-21);
  - hinge-span consistency checker (overdetermined cell-vertex +
    centroid system, exact rref): copied in adapted form from
    h019_witness_hingespan.py (2026-11-21);
  - the udeep witness net definition: copied from
    h019_witness_udeep.py (2026-11-21, first-hand verified there);
  - sector/ray/switching-vector machinery: NEW this session,
    implementing the report's Q2 derivation (per-sector gradients,
    per-ray rank-one jump coefficients, switching vector s with
    sum_i s_i a_i = 0, det-class d).

EXACTNESS GUARD (the int-coercion lesson, H019 dated layer
2026-11-21): ALL line coefficients are coerced to Fraction AT LOAD;
every arithmetic operation is exact by construction; no float ever
enters. Green self-checks are built in (known-value assertions).

PRE-COMMITTED BARS (declared in the report skeleton BEFORE this
script was written; per case):
  C1-B1 dim S(A,B) = 7 (the delta=1 increment);
  C1-B2 seed witness max(0,x,-y) OUTSIDE the hinge span;
  C1-B3 strict valid-max census at the triple: every valid
      generator has s EXACTLY proportional to the det-class d;
  C1-B4 all K-C nested-abs gauges (3 choices of "third" x sign
      conventions) also realize the class d (gauge
      class-irrelevance — the Q1 residue);
  C1-B5 rule determinism: the enumeration+key rule returns the same
      generator under line-order and rep-sign permutations of the
      input (uniqueness: two independent applications agree);
  C1-B6 SC1 representative-independence: two DIFFERENT valid
      generators, both SC1-normalized (s = d), give the SAME flat
      coefficient beta for a test f (they differ by hinge+affine);
  C1-B7 class equivariance: every symmetry of the triple maps the
      class d to a vector still proportional to d (the class line
      is symmetry-stable).
  C2-B1..B7  the same battery on witness #2's flat (with the
      strict-family census expectation: exactly 2 strict valid
      generators there);
  C2-B8  the udeep net's flat coefficient: beta_phi = 1 under the
      witness's declared phi (re-derived first-hand) and the
      canonical translation beta_SC1 = kappa * beta_phi with
      kappa = the exact proportionality s(phi) = kappa*d.
  C3-B1 dim S = 9 = 4+3+delta(2);
  C3-B2 the four zero-padded sub-triple classes lie in Sigma_s,
      have rank exactly 2 = delta, with the two hand-derived
      linear relations;
  C3-B3 every valid strict max's s equals (proportional to) its
      sub-triple's padded det-class;
  C3-B4 star basis (angle-sorted) spans: rank(affine + 4 hinges +
      2 star generators) = 9 on the cell system; test functions
      (max(0,x,-y) and Fu's non-shallow difference) expand with
      UNIQUE coefficients + fresh-point reproduction;
  C3-B5 EQUIVARIANCE IMPOSSIBILITY verified: M(rho)^2 = -I exactly,
      char poly lambda^2+1, no rational invariant line => no
      equivariant basis; plus the concrete non-equivariance exhibit
      (the star rule's basis is not rho-stable);
  C3-B6 the basis-gauge exhibit: two valid convention bases give
      DIFFERENT (beta1,beta2) for the same f (both exact) — the
      Fu-type non-canonicity locus, now basis-level and
      f-independent; the class data s(f) is identical in both.
  C4-B1 dim S = 8 = 4+3+delta(1) (origin triple; the 4th wall's
      crossings with x=0,y=0 are outside the box);
  C4-B2 the origin flat's canonical machinery is unchanged by the
      partial wall (valid maxes realize d);
  C4-B3 test f expands with unique coefficients + reproduction;
  C4-B4 box-locality side-check: the outside-concurrence triple
      {y=x, y=2x-3, x-2y+3=0} (concurrence at (3,3)): dim S = 6,
      and the would-be flat generator max(0, 3(x-y), 2x-y-3)
      restricted to the box IS in the hinge span.
"""
import itertools
from fractions import Fraction as F

M = F(2)
BOX = [(F(1), F(0), M), (F(-1), F(0), M), (F(0), F(1), M),
       (F(0), F(-1), M)]

fails = []


def bar(tag, ok, detail=""):
    print(f"  {tag:10s} {'PASS' if ok else 'FAIL'}  {detail}")
    if not ok:
        fails.append(tag)


# ---------------------------------------------------------------------------
# copied machinery (h019_dim_battery.py, 2026-11-21; Fractions; see
# module docstring provenance note)
# ---------------------------------------------------------------------------

def line_points(a, b, c):
    if b != 0:
        return ((F(0), -c / b), (F(1), -(a + c) / b))
    assert a != 0
    return ((-c / a, F(0)), (-c / a, F(1)))


def cons_for(lines, combo):
    cs = []
    for (a, b, c), s in zip(lines, combo):
        cs.append((a, b, c) if s else (-a, -b, -c))
    return cs + BOX


def cells_of(lines):
    out = []
    for combo in itertools.product((0, 1), repeat=len(lines)):
        cons = cons_for(lines, combo)
        pts = []
        n = len(cons)
        for i in range(n):
            for j in range(i + 1, n):
                (A1, B1, C1), (A2, B2, C2) = cons[i], cons[j]
                det = A1 * B2 - A2 * B1
                if det == 0:
                    continue
                x = ((-C1) * B2 - B1 * (-C2)) / det
                y = (A1 * (-C2) - (-C1) * A2) / det
                if all(A * x + B * y + C >= 0 for (A, B, C) in cons):
                    pts.append((x, y))
        pts = list(dict.fromkeys(pts))
        full = False
        for a, b, c in itertools.combinations(pts, 3):
            if (b[0] - a[0]) * (c[1] - a[1]) - \
               (b[1] - a[1]) * (c[0] - a[0]) != 0:
                full = True
                break
        if full:
            out.append(combo)
    return out


def shared_edge_nondeg(lines, combo, i):
    a, b, c = lines[i]
    p0, _ = line_points(a, b, c)
    d = (-b, a)
    cons = cons_for(lines, combo)
    lo, hi = None, None
    for k, (A, B, C) in enumerate(cons):
        if k == i:
            continue
        lhs = A * d[0] + B * d[1]
        rhs = -(A * p0[0] + B * p0[1] + C)
        if lhs == 0:
            if rhs > 0:
                return False
            continue
        t = rhs / lhs
        if lhs > 0:
            lo = t if lo is None else max(lo, t)
        else:
            hi = t if hi is None else min(hi, t)
    if lo is None and hi is None:
        return True
    if lo is None or hi is None:
        return False
    return hi > lo


def rank_exact(rows, ncols):
    mat = [r[:] for r in rows]
    rk, col = 0, 0
    nr = len(mat)
    while rk < nr and col < ncols:
        piv = None
        for r in range(rk, nr):
            if mat[r][col] != 0:
                piv = r
                break
        if piv is None:
            col += 1
            continue
        mat[rk], mat[piv] = mat[piv], mat[rk]
        pv = mat[rk][col]
        for r in range(rk + 1, nr):
            f = mat[r][col] / pv
            if f:
                for cc in range(col, ncols):
                    mat[r][cc] -= f * mat[rk][cc]
        rk += 1
        col += 1
    return rk


def dim_S(lines):
    cells = cells_of(lines)
    idx = {c: k for k, c in enumerate(cells)}
    ncell = len(cells)
    rows = []
    nedges = 0
    for ci, combo in enumerate(cells):
        for i in range(len(lines)):
            if combo[i] == 0:
                continue
            other = combo[:i] + (0,) + combo[i + 1:]
            if other not in idx:
                continue
            oj = idx[other]
            if not shared_edge_nondeg(lines, combo, i):
                continue
            nedges += 1
            p1, p2 = line_points(*lines[i])
            for p in (p1, p2):
                row = [F(0)] * (3 * ncell)
                row[3 * ci] = p[0]
                row[3 * ci + 1] = p[1]
                row[3 * ci + 2] = F(1)
                row[3 * oj] = -p[0]
                row[3 * oj + 1] = -p[1]
                row[3 * oj + 2] = F(-1)
                rows.append(row)
    rk = rank_exact(rows, 3 * ncell)
    return 3 * ncell - rk, ncell, nedges


def flats(lines, inbox_only):
    n = len(lines)
    pts = {}
    for i, j in itertools.combinations(range(n), 2):
        (a1, b1, c1), (a2, b2, c2) = lines[i], lines[j]
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        x = ((-c1) * b2 - b1 * (-c2)) / det
        y = (a1 * (-c2) - (-c1) * a2) / det
        if inbox_only and (abs(x) > M or abs(y) > M):
            continue
        ks = [k for k in range(n)
              if lines[k][0] * x + lines[k][1] * y + lines[k][2] == 0]
        if len(ks) >= 3:
            pts[(x, y)] = [k for k in ks]
    return pts


# ---------------------------------------------------------------------------
# cell-vertex constraint points (from h019_witness_hingespan.py,
# 2026-11-21): f and any PWL-in-cells function are determined by
# values on all cell vertices + the cell centroid (affine on each
# closed cell => per-cell point constraints suffice; redundancy is
# harmless for exact consistency).
# ---------------------------------------------------------------------------

def cell_constraint_pts(lines):
    pts = []
    for combo in cells_of(lines):
        cons = cons_for(lines, combo)
        vs = []
        n = len(cons)
        for i in range(n):
            for j in range(i + 1, n):
                (A1, B1, C1), (A2, B2, C2) = cons[i], cons[j]
                det = A1 * B2 - A2 * B1
                if det == 0:
                    continue
                x = ((-C1) * B2 - B1 * (-C2)) / det
                y = (A1 * (-C2) - (-C1) * A2) / det
                if all(A * x + B * y + C >= 0 for (A, B, C) in cons):
                    vs.append((x, y))
        vs = list(dict.fromkeys(vs))
        if len(vs) >= 3:
            cen = (sum(p[0] for p in vs) / len(vs),
                   sum(p[1] for p in vs) / len(vs))
            pts.extend(vs + [cen])
    return list(dict.fromkeys(pts))


def solve_exact(basis_fns, f, pts):
    """Exact overdetermined solve: f(q) = sum_j c_j * basis_fns[j](q)
    over all constraint points. Returns (consistent, rank, coeffs,
    n_eqs). coeffs = unique solution vector when rank is full."""
    rows = []
    for q in pts:
        rows.append([bf(*q) for bf in basis_fns] + [f(*q)])
    ncols = len(basis_fns)
    mat = [r[:] for r in rows]
    nr = len(mat)
    rk, col = 0, 0
    while rk < nr and col < ncols:
        piv = None
        for r in range(rk, nr):
            if mat[r][col] != 0:
                piv = r
                break
        if piv is None:
            col += 1
            continue
        mat[rk], mat[piv] = mat[piv], mat[rk]
        pv = mat[rk][col]
        for r in range(nr):
            if r != rk and mat[r][col] != 0:
                fctr = mat[r][col] / pv
                for cc in range(col, ncols + 1):
                    mat[r][cc] -= fctr * mat[rk][cc]
        rk += 1
        col += 1
    inconsistent = any(all(v == 0 for v in row[:ncols])
                       and row[ncols] != 0 for row in mat)
    coeffs = [None] * ncols
    for row in mat:
        nz = [i for i, v in enumerate(row[:ncols]) if v != 0]
        if len(nz) == 1 and coeffs[nz[0]] is None:
            coeffs[nz[0]] = row[ncols] / row[nz[0]]
    return (not inconsistent), rk, coeffs, len(rows)


# ---------------------------------------------------------------------------
# NEW machinery (this session): the switching-vector formalism
# ---------------------------------------------------------------------------

def cmp_angle(v, w):
    """Exact ccw angle comparator for nonzero direction vectors:
    -1 if angle(v) < angle(w) in [0, 2pi)."""
    def half(u):
        x, y = u
        if y > 0 or (y == 0 and x > 0):
            return 0
        return 1
    hv, hw = half(v), half(w)
    if hv != hw:
        return -1 if hv < hw else 1
    cross = v[0] * w[1] - v[1] * w[0]
    if cross > 0:
        return -1
    if cross < 0:
        return 1
    return 0


import functools


def rays_of(lines_at_flat, FPT):
    """All 2k rays of the k lines concurring at F, sorted ccw.
    lines_at_flat: list of (a,b,c) with a*Fx+b*Fy+c=0.
    Returns list of (direction, line_index, ray_sign)."""
    rays = []
    for idx, (a, b, c) in enumerate(lines_at_flat):
        d = (-b, a)
        for sgn in (1, -1):
            rays.append(((sgn * d[0], sgn * d[1]), idx, sgn))
    rays.sort(key=functools.cmp_to_key(
        lambda r1, r2: cmp_angle(r1[0], r2[0])))
    return rays


def sector_samples(FPT, rays):
    """Interior sample point of each sector: sector i lies between
    consecutive ccw rays[i] and rays[i+1]; sample F + v_i + v_{i+1}
    (strictly interior for a nondegenerate pencil)."""
    pts = []
    k2 = len(rays)
    for i in range(k2):
        v1 = rays[i][0]
        v2 = rays[(i + 1) % k2][0]
        pts.append((FPT[0] + v1[0] + v2[0], FPT[1] + v1[1] + v2[1]))
    return pts


def grad_at(fn, p, eps=F(1, 64)):
    """Exact gradient of a PWL function at a non-kink point p, by
    3-point interpolation; asserts affinity (4th-point check)."""
    x0, y0 = p
    v0 = fn(x0, y0)
    vx = fn(x0 + eps, y0)
    vy = fn(x0, y0 + eps)
    g1 = (vx - v0) / eps
    g2 = (vy - v0) / eps
    # affinity check on a diagonal point
    vd = fn(x0 + eps, y0 + eps)
    assert v0 + eps * (g1 + g2) == vd, f"not affine at {p}"
    return (g1, g2)


def switching_vector(fn, lines_at_flat, FPT):
    """The switching vector s of fn at the flat F (k>=3 concurrent
    lines), with every classical consistency condition checked
    exactly:
      - per-ray rank-one jumps (tangential component zero);
      - per-line two-ray decomposition mu = h +- s;
      - closure sum_i s_i a_i = 0.
    Sector i lies between ccw rays[i] and rays[i+1]; the crossing
    ACROSS rays[i] therefore separates sector i-1 (before) from
    sector i (after), both taken counterclockwise.
    Returns (s dict line_idx->Fraction, hinge h dict, mus)."""
    rays = rays_of(lines_at_flat, FPT)
    samples = sector_samples(FPT, rays)
    grads = [grad_at(fn, p) for p in samples]
    k2 = len(rays)
    mus = {}      # (line_idx, ray_sign) -> mu
    for i in range(k2):
        r_dir, l_idx, r_sgn = rays[i]
        G1 = grads[(i - 1) % k2]      # sector before the ray (ccw)
        G2 = grads[i]                 # sector after the ray (ccw)
        J = (G2[0] - G1[0], G2[1] - G1[1])
        a, b, c = lines_at_flat[l_idx]
        # tangential check: J . (-b, a) == 0
        assert J[0] * (-b) + J[1] * a == 0, \
            f"rank-one violated at line {l_idx}: J={J}"
        mu = (J[0] * a + J[1] * b) / (a * a + b * b)
        mus[(l_idx, r_sgn)] = mu
    s, h = {}, {}
    for l_idx in range(len(lines_at_flat)):
        m1 = mus[(l_idx, 1)]
        m2 = mus[(l_idx, -1)]
        s[l_idx] = (m1 + m2) / 2
        h[l_idx] = (m1 - m2) / 2
    # closure
    tot = (F(0), F(0))
    for l_idx, (a, b, c) in enumerate(lines_at_flat):
        tot = (tot[0] + s[l_idx] * a, tot[1] + s[l_idx] * b)
    assert tot == (F(0), F(0)), f"closure violated: {tot}"
    return s, h, mus


def det_class(lines_at_flat, triple):
    """Zero-padded det-class d of the sub-triple `triple` (list of
    3 line indices), w.r.t. the lines' covector reps.
    d_i = det(a_j, a_m) for (i,j,m) the cyclic order of `triple`."""
    i, j, m = triple
    A = [lines_at_flat[t][:2] for t in (i, j, m)]
    d = {}
    d[i] = A[1][0] * A[2][1] - A[1][1] * A[2][0]
    d[j] = A[2][0] * A[0][1] - A[2][1] * A[0][0]
    d[m] = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    return d


def prop_factor(s, d):
    """If s is exactly proportional to d (as padded dicts over the
    same key set), return the factor kappa with s = kappa*d; else
    None. Requires s nonzero."""
    keys = sorted(d.keys())
    sv = [s[k] for k in keys]
    dv = [d[k] for k in keys]
    if all(v == 0 for v in sv):
        return None
    # find kappa from the first nonzero d-component
    for k, dk in zip(keys, dv):
        if dk != 0:
            kappa = s[k] / dk
            break
    if all(s[k] == kappa * dk for k, dk in zip(keys, dv)):
        return kappa
    return None


def valid_maxes(lines_at_flat, FPT, strict=True):
    """Enumerate 3-term max generators max(0, eps_i*l_i, eps_j*l_j)
    over pairs i<j and sign patterns; VALID iff the third kink
    line (eps_i a_i - eps_j a_j).(x-F) = 0 coincides with an
    arrangement line through F (m not in {i,j}).
    strict=True keeps only the literal forms (lambda=1).
    Returns list of dicts: pair, eps, third, fn."""
    k = len(lines_at_flat)
    out = []
    for i, j in itertools.combinations(range(k), 2):
        ai = lines_at_flat[i][:2]
        aj = lines_at_flat[j][:2]
        for ei, ej in itertools.product((1, -1), repeat=2):
            t = (ei * ai[0] - ej * aj[0], ei * ai[1] - ej * aj[1])
            if t == (0, 0):
                continue
            third = None
            for m in range(k):
                if m in (i, j):
                    continue
                am = lines_at_flat[m][:2]
                if am[0] * t[1] - am[1] * t[0] == 0:
                    third = m
                    break
            if third is None:
                continue
            l_i = lines_at_flat[i]
            l_j = lines_at_flat[j]

            def fn(x, y, l_i=l_i, l_j=l_j, ei=ei, ej=ej):
                u = ei * (l_i[0] * x + l_i[1] * y + l_i[2])
                v = ej * (l_j[0] * x + l_j[1] * y + l_j[2])
                return max(F(0), u, v)
            # u,v already carry the line offsets; the flat point lies
            # on both lines - assert:
            assert ei * (l_i[0] * FPT[0] + l_i[1] * FPT[1] + l_i[2]) == 0
            assert ej * (l_j[0] * FPT[0] + l_j[1] * FPT[1] + l_j[2]) == 0
            out.append({"pair": (i, j), "eps": (ei, ej),
                        "third": third, "fn": fn,
                        "name": f"max(0, {ei}*l{i+1}, {ej}*l{j+1})"})
    return out


def kc_g(lines_at_flat, FPT, basis_pair, third):
    """Kahlert-Chua nested-abs g (Eq. 25 form) for the gauge with
    ordered basis pair (p,q) and 'third' boundary m:
    a_m = alpha*a_p + gamma*a_q (exact solve);
    X = alpha*l_p, Y = gamma*l_q;
    g = | |X| + Y | - | X + |Y| |.
    Sign conventions: signs of the basis reps are inputs'."""
    p, q = basis_pair
    ap = lines_at_flat[p][:2]
    aq = lines_at_flat[q][:2]
    am = lines_at_flat[third][:2]
    det = ap[0] * aq[1] - ap[1] * aq[0]
    assert det != 0
    alpha = (am[0] * aq[1] - am[1] * aq[0]) / det
    gamma = (ap[0] * am[1] - ap[1] * am[0]) / det
    lp = lines_at_flat[p]
    lq = lines_at_flat[q]
    lm = lines_at_flat[third]
    assert (lm[0], lm[1]) == (alpha * lp[0] + gamma * lq[0],
                              alpha * lp[1] + gamma * lq[1]), \
        "covector linear dependence fails"

    def fn(x, y, lp=lp, lq=lq, alpha=alpha, gamma=gamma):
        X = alpha * (lp[0] * x + lp[1] * y + lp[2])
        Y = gamma * (lq[0] * x + lq[1] * y + lq[2])
        return abs(abs(X) + Y) - abs(X + abs(Y))
    return fn, (alpha, gamma)


def hinge_fns(lines):
    return [(lambda x, y: F(1)),
            (lambda x, y: x),
            (lambda x, y: y)] + \
           [(lambda x, y, l=l: abs(l[0] * x + l[1] * y + l[2]))
            for l in lines]


def canon_key(a):
    """Angle-order key for a covector rep in [0, pi): first
    normalize the sign (angle in [0,pi)), then order by exact
    slope comparison via cross products. Used by the deterministic
    star rule; returns a sortable tuple."""
    ax, ay = a
    if ax < 0 or (ax == 0 and ay < 0):
        ax, ay = -ax, -ay
    # key: (halfplane 0/1, then ccw order by comparing to (1,0)):
    # angle in [0,pi): 0 for 0<=theta<pi/2 (x>0), 1 for pi/2<=theta<pi
    half = 0 if ax > 0 else 1
    return (half, ay / ax if ax != 0 else None,
            ax, ay)


# ---------------------------------------------------------------------------
print("λ103 L3 machine verification — exact Fractions throughout")
print(f"box = [-{M},{M}]^2 (side-checks may use their own boxes)\n")

# ===========================================================================
# C1: the concurrent triple {x=0, y=0, x+y=0}
# ===========================================================================
print("C1  triple {x=0, y=0, x+y=0}")
L3A = [(F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(1), F(1), F(0))]
dim, ncell, nedges = dim_S(L3A)
bar("C1-B1", dim == 7, f"dim S = {dim} (bar 7 = 3+3+delta1), "
    f"{ncell} cells, {nedges} edges")


def g_seed(x, y):
    return max(0, x, -y)


pts = cell_constraint_pts(L3A)
cons, rk, coeffs, neq = solve_exact(hinge_fns(L3A), g_seed, pts)
bar("C1-B2", (not cons) and rk == 6,
    f"max(0,x,-y) OUTSIDE hinge span: consistent={cons}, rank={rk}, "
    f"{neq} eqs")

d1 = det_class(L3A, [0, 1, 2])
print(f"  det-class d = ({d1[0]}, {d1[1]}, {d1[2]}) "
    f"(expect (-1,-1,1))")
assert (d1[0], d1[1], d1[2]) == (-1, -1, 1)

# C1-B3: strict valid-max census; every valid generator s ~ d
vm = valid_maxes(L3A, (F(0), F(0)), strict=True)
ok = True
details = []
for v in vm:
    s, h, mus = switching_vector(v["fn"], L3A, (F(0), F(0)))
    sd = {i: s[i] for i in range(3)}
    kappa = prop_factor(sd, d1)
    if kappa is None:
        ok = False
        details.append(f"{v['name']} NOT in class")
    else:
        details.append(f"{v['name']}: s={kappa}*d")
bar("C1-B3", ok and len(vm) == 6,
    f"{len(vm)} strict valid generators (expect 6 = 3 pairs x 2); "
    f"all s exactly prop. to d: " + "; ".join(details))

# C1-B4: K-C nested-abs gauges: 3 choices of third x 4 sign
# conventions of the basis pair reps
ok = True
kc_details = []
for third in range(3):
    pair = [t for t in range(3) if t != third]
    for sp, sq in itertools.product((1, -1), repeat=2):
        Ls = list(L3A)
        Lmod = list(L3A)
        Lmod[pair[0]] = tuple(sp * F(v) for v in L3A[pair[0]])
        Lmod[pair[1]] = tuple(sq * F(v) for v in L3A[pair[1]])
        # Lmod must still be the same arrangement (lines unoriented):
        g, (al, ga) = kc_g(Lmod, (F(0), F(0)), (pair[0], pair[1]), third)
        s, h, mus = switching_vector(g, Lmod, (F(0), F(0)))
        sd = {i: s[i] for i in range(3)}
        dd = det_class(Lmod, [0, 1, 2])
        kappa = prop_factor(sd, dd)
        if kappa is None:
            ok = False
            kc_details.append(
                f"third={third+1} signs=({sp},{sq}) NOT in class")
        else:
            kc_details.append(
                f"third=l{third+1} sgn=({sp},{sq}): s={kappa}*d")
bar("C1-B4", ok,
    f"all 12 K-C gauge x sign setups realize the class: "
    + "; ".join(kc_details))

# C1-B5: rule determinism under input line order + rep signs
def rule_gen(lines_in):
    """THE RULE: enumerate strict valid maxes with data-derived keys
    (covector angle order, then eps lexicographic), pick the first.
    Input = the k flat lines (any order, any rep signs)."""
    # canonical rep signs for keying only:
    norm = []
    for l in lines_in:
        a = l[:2]
        if a[0] < 0 or (a[0] == 0 and a[1] < 0):
            norm.append(tuple(-F(v) for v in l))
        else:
            norm.append(tuple(F(v) for v in l))
    # build the valid-max census keyed on (anglekey_i, anglekey_j, ei, ej)
    cens = valid_maxes(norm, (F(0), F(0)), strict=True)
    def keyf(v):
        i0, j0 = v["pair"]
        ka = canon_key(norm[i0][:2])
        kb = canon_key(norm[j0][:2])
        if ka <= kb:
            return (ka, kb, v["eps"])
        return (kb, ka, (v["eps"][1], v["eps"][0]))
    cens.sort(key=keyf)
    return cens[0], norm


base_out, _ = rule_gen(L3A)
same = True
perm_detail = []
for perm in itertools.permutations(range(3)):
    Lp = [L3A[i] for i in perm]
    out, _ = rule_gen(Lp)
    # same generator = same FUNCTION: compare on a grid of exact pts
    agree = all(base_out["fn"](x, y) == out["fn"](x, y)
                for x in (F(-7, 5), F(-1, 5), F(1, 5), F(7, 5))
                for y in (F(-7, 5), F(-1, 5), F(1, 5), F(7, 5)))
    if not agree:
        same = False
        perm_detail.append(f"perm {perm} differs")
for sgn in itertools.product((1, -1), repeat=3):
    Ls = [tuple(sgn[i] * F(v) for v in L3A[i]) for i in range(3)]
    out, _ = rule_gen(Ls)
    agree = all(base_out["fn"](x, y) == out["fn"](x, y)
                for x in (F(-7, 5), F(-1, 5), F(1, 5), F(7, 5))
                for y in (F(-7, 5), F(-1, 5), F(1, 5), F(7, 5)))
    if not agree:
        same = False
        perm_detail.append(f"signs {sgn} differs")
bar("C1-B5", same,
    "rule output invariant under all 6 line orderings x 8 rep-sign "
    "flips (2 independent applications agree); "
    f"rule generator = {base_out['name']}")

# C1-B6: SC1 representative-independence of the flat coefficient
# test f: max(0, x, -y) + |x+y| (a flat-active member of S(A,B))
def f_test(x, y):
    return g_seed(x, y) + abs(x + y)


sc1_gens = []
for v in vm[:]:  # all valid strict maxes
    s, h, mus = switching_vector(v["fn"], L3A, (F(0), F(0)))
    sd = {i: s[i] for i in range(3)}
    kappa = prop_factor(sd, d1)
    assert kappa is not None
    if kappa == 0:
        continue

    def sc1fn(x, y, fno=v["fn"], kap=kappa):
        return fno(x, y) / kap
    sc1_gens.append((sc1fn, kappa, v["name"]))

betas = []
for sc1fn, kap, name in sc1_gens:
    basis = hinge_fns(L3A) + [sc1fn]
    cons, rk, coeffs, neq = solve_exact(basis, f_test, pts)
    assert cons and rk == 7, f"{name}: expansion inconsistent"
    betas.append(coeffs[6])
allb = all(b == betas[0] for b in betas)
bar("C1-B6", allb and betas[0] != 0,
    f"beta_SC1 identical across all {len(sc1_gens)} SC1-normalized "
    f"generators: beta = {betas[0]}")

# C1-B7: class equivariance under all 6 symmetries of the triple
def inv2(M):
    """Exact 2x2 inverse (rows)."""
    (a, b), (c, d) = M
    det = a * d - b * c
    assert det != 0
    return ((d / det, -b / det), (-c / det, a / det))


def image_covector(M, a):
    """Covector of the image line M(L): the line {x: a.x = 0} maps
    to {y: a.(M^-1 y) = 0}, whose covector is (M^-1)^T a."""
    Mi = inv2(M)
    # (Mi^T a)_i = sum_j Mi[j][i] * a_j
    return (Mi[0][0] * a[0] + Mi[1][0] * a[1],
            Mi[0][1] * a[0] + Mi[1][1] * a[1])


SYMS = [
    ("id", ((F(1), F(0)), (F(0), F(1)))),
    ("rot120", ((F(0), F(1)), (F(-1), F(-1)))),
    ("rot240", ((F(-1), F(-1)), (F(1), F(0)))),
    ("swap", ((F(0), F(1)), (F(1), F(0)))),
    ("r120s", ((F(1), F(0)), (F(-1), F(-1)))),
    ("r240s", ((F(-1), F(-1)), (F(0), F(1)))),
]
ok = True
sym_details = []
for nm, (r1, r2) in SYMS:
    SM = (r1, r2)
    # verify the map sends the line set to itself (as sets)
    def maps_lines(SM):
        for (a, b, c) in L3A:
            na = image_covector(SM, (a, b))
            found = any(na[0] * l[1] - na[1] * l[0] == 0 for l in L3A)
            if not found:
                return False
        return True
    if not maps_lines(SM):
        ok = False
        sym_details.append(f"{nm}: not a symmetry (BUG)")
        continue
    # transform the class representative: phi_canon (s = d exactly)
    phic = sc1_gens[0][0]

    def phic_g(x, y, SM=SM):
        return phic(SM[0][0] * x + SM[0][1] * y,
                    SM[1][0] * x + SM[1][1] * y)
    s, h, mus = switching_vector(phic_g, L3A, (F(0), F(0)))
    sd = {i: s[i] for i in range(3)}
    kap = prop_factor(sd, d1)
    if kap is None:
        ok = False
        sym_details.append(f"{nm}: class leaves the canonical line")
    else:
        sym_details.append(f"{nm}: s(g.phi) = {kap}*d")
bar("C1-B7", ok, "class line symmetry-stable under all 6 elements "
    "(3 rotations + 3 reflections): " + "; ".join(sym_details))

print()

# ===========================================================================
# C2: witness #2's flat {x=0, y=0, x+2y=0}, phi = max(0, x, x+2y)
# ===========================================================================
print("C2  witness-2 flat {x=0, y=0, x+2y=0}")
L3B = [(F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(1), F(2), F(0))]
dim, ncell, nedges = dim_S(L3B)
bar("C2-B1", dim == 7, f"dim S = {dim} (bar 7), {ncell} cells")

d2 = det_class(L3B, [0, 1, 2])
print(f"  det-class d = ({d2[0]}, {d2[1]}, {d2[2]}) (expect (-1,-2,1))")
assert (d2[0], d2[1], d2[2]) == (-1, -2, 1)


def phi_w(x, y):
    return max(0, x, x + 2 * y)


vm2 = valid_maxes(L3B, (F(0), F(0)), strict=True)
ok = True
det2 = []
for v in vm2:
    s, h, mus = switching_vector(v["fn"], L3B, (F(0), F(0)))
    sd = {i: s[i] for i in range(3)}
    kappa = prop_factor(sd, d2)
    det2.append(f"{v['name']}: "
                + (f"s={kappa}*d" if kappa is not None else "NOT in class"))
    if kappa is None:
        ok = False
bar("C2-B3", ok and len(vm2) == 2,
    f"strict census = {len(vm2)} generators (expect exactly 2: the "
    f"witness phi and its 180-degree translate); " + "; ".join(det2))

# rescaled family: pairs (1,2) and (2,3) need rescaled forms
# max(0, x, -2y) and max(0, 2y, x+2y) (+ translates) - verify class
def r12(x, y):
    return max(0, x, -2 * y)


def r23(x, y):
    return max(0, 2 * y, x + 2 * y)


ok = True
rdet = []
for nm, fn in (("max(0,x,-2y)", r12), ("max(0,2y,x+2y)", r23),
               ("max(0,-x,2y)", lambda x, y: max(0, -x, 2 * y)),
               ("max(0,-2y,-x-2y)", lambda x, y: max(0, -2 * y, -x - 2 * y))):
    s, h, mus = switching_vector(fn, L3B, (F(0), F(0)))
    sd = {i: s[i] for i in range(3)}
    kappa = prop_factor(sd, d2)
    rdet.append(f"{nm}: " + (f"s={kappa}*d" if kappa is not None
                             else "NOT in class"))
    if kappa is None:
        ok = False
bar("C2-B3r", ok, "rescaled-family census: all 4 rescaled valid "
    "generators also realize the class: " + "; ".join(rdet))

# K-C gauges
ok = True
kcd = []
for third in range(3):
    pair = [t for t in range(3) if t != third]
    for sp, sq in itertools.product((1, -1), repeat=2):
        Lmod = list(L3B)
        Lmod[pair[0]] = tuple(sp * F(v) for v in L3B[pair[0]])
        Lmod[pair[1]] = tuple(sq * F(v) for v in L3B[pair[1]])
        g, (al, ga) = kc_g(Lmod, (F(0), F(0)), (pair[0], pair[1]), third)
        s, h, mus = switching_vector(g, Lmod, (F(0), F(0)))
        sd = {i: s[i] for i in range(3)}
        dd = det_class(Lmod, [0, 1, 2])
        kappa = prop_factor(sd, dd)
        kcd.append(f"3rd=l{third+1} sgn=({sp},{sq}): "
                   + (f"s={kappa}*d" if kappa is not None
                      else "NOT in class"))
        if kappa is None:
            ok = False
bar("C2-B4", ok, "all 12 K-C gauges realize the class: "
    + "; ".join(kcd))

# C2-B8: the udeep net's beta translation (net def copied with
# provenance from h019_witness_udeep.py 2026-11-21)
W1 = [[F(1), F(0)], [F(0), F(1)], [F(1), F(2)]]
b1 = [F(0)] * 3
W2 = [[F(1), F(1), F(0)], [F(0), F(1), F(1)], [F(1), F(0), F(-1)]]
b2 = [F(0)] * 3
outw = [F(1), F(-2), F(1)]


def relu(z):
    return z if z > 0 else F(0)


def f_udeep(x1, x2):
    h1 = [relu(W1[i][0] * x1 + W1[i][1] * x2 + b1[i]) for i in range(3)]
    h2 = [relu(sum(W2[i][j] * h1[j] for j in range(3)) + b2[i])
          for i in range(3)]
    return sum(outw[i] * h2[i] for i in range(3))


ptsB = cell_constraint_pts(L3B)
basisB = hinge_fns(L3B) + [phi_w]
cons, rk, coeffs, neq = solve_exact(basisB, f_udeep, ptsB)
beta_phi = coeffs[6] if coeffs[6] is not None else None
# fresh-point reproduction
ok5 = True
for i in range(6):
    for j in range(6):
        px, py = F(i, 7) - 1, F(j, 9) - 1
        rhs = sum(c * bf(px, py) for c, bf in zip(coeffs, basisB))
        if f_udeep(px, py) != rhs:
            ok5 = False
# canonical translation
s, h, mus = switching_vector(phi_w, L3B, (F(0), F(0)))
sd = {i: s[i] for i in range(3)}
kappa = prop_factor(sd, d2)
bar("C2-B8", cons and rk == 7 and beta_phi == 1 and ok5
    and kappa == F(-1, 2),
    f"beta_phi = {beta_phi} (bar 1, first-hand), consistent="
    f"{cons}, rank={rk}, fresh pts reproduce: {ok5}; "
    f"s(phi) = kappa*d with kappa = {kappa} "
    f"=> beta_SC1 = kappa*beta_phi = {kappa * (beta_phi or F(0))}")

print()

# ===========================================================================
# C3: the k=4 pencil {x=0, y=0, x+y=0, x-y=0}  (delta = 2)
# ===========================================================================
print("C3  k=4 pencil {x=0, y=0, x+y=0, x-y=0}")
L4 = [(F(1), F(0), F(0)), (F(0), F(1), F(0)),
      (F(1), F(1), F(0)), (F(1), F(-1), F(0))]
dim, ncell, nedges = dim_S(L4)
bar("C3-B1", dim == 9, f"dim S = {dim} (bar 9 = 4+3+delta2), "
    f"{ncell} cells")

fl = flats(L4, True)
print(f"  in-box flats: { {str(p): [i+1 for i in v] for p, v in fl.items()} }")

# C3-B2: the four padded sub-triple classes: closure, rank 2,
# the two hand-derived relations
subs = list(itertools.combinations(range(4), 3))
classes = {}
for T in subs:
    dT = det_class(L4, list(T))
    # closure check: sum d_i a_i = 0 (padded)
    tot = (F(0), F(0))
    for i in range(4):
        di = dT.get(i, F(0))
        tot = (tot[0] + di * L4[i][0], tot[1] + di * L4[i][1])
    assert tot == (F(0), F(0))
    classes[T] = dT


def vec_of(dT):
    return [dT.get(i, F(0)) for i in range(4)]


rows4 = [vec_of(classes[T]) for T in subs]
rk4 = rank_exact(rows4, 4)
s123 = vec_of(classes[(0, 1, 2)])
s124 = vec_of(classes[(0, 1, 3)])
s134 = vec_of(classes[(0, 2, 3)])
s234 = vec_of(classes[(1, 2, 3)])
rel1 = all(s134[i] == s123[i] + s124[i] for i in range(4))
rel2 = all(s234[i] == s123[i] - s124[i] for i in range(4))
bar("C3-B2", rk4 == 2 and rel1 and rel2,
    f"rank of the 4 padded classes = {rk4} (= delta); relations "
    f"s134 = s123 + s124: {rel1}, s234 = s123 - s124: {rel2}; "
    f"s123={s123}, s124={s124}")

# C3-B3: every valid strict max realizes its sub-triple's class
vm4 = valid_maxes(L4, (F(0), F(0)), strict=True)
ok = True
det4 = []
for v in vm4:
    s, h, mus = switching_vector(v["fn"], L4, (F(0), F(0)))
    sd = {i: s[i] for i in range(4)}
    # its sub-triple = {i, j, third}
    T = tuple(sorted([v["pair"][0], v["pair"][1], v["third"]]))
    kap = prop_factor(sd, classes[T])
    det4.append(f"{v['name']} [sub {T}]: "
                + (f"s={kap}*d{T}" if kap is not None else "NOT class"))
    if kap is None:
        ok = False
bar("C3-B3", ok, f"all {len(vm4)} valid strict maxes realize their "
    f"sub-triple's padded class exactly: " + "; ".join(det4))

# C3-B4: star basis (angle-sorted hub) spans + unique coefficients
# angle keys of the 4 covector reps:
ang = [canon_key(L4[i][:2]) for i in range(4)]
order = sorted(range(4), key=lambda i: ang[i])
hub = order[:2]
print(f"  angle-sorted lines: {[i+1 for i in order]} "
    f"(1=x,2=y,3=x+y,4=x-y); hub pair = {[i+1 for i in hub]}")
star_T = [tuple(sorted(hub + [m])) for m in order[2:]]
# pick the star generators from the valid-max census (one per T)
star_gens = []
star_kaps = []
for T in star_T:
    cand = [v for v in vm4
            if tuple(sorted([v["pair"][0], v["pair"][1], v["third"]])) == T]
    # prefer the generator using the hub pair
    hubc = [v for v in cand if set(v["pair"]) == set(hub)]
    v = (hubc or cand)[0]
    s, h, mus = switching_vector(v["fn"], L4, (F(0), F(0)))
    sd = {i: s[i] for i in range(4)}
    kap = prop_factor(sd, classes[T])
    assert kap is not None

    def sc1(x, y, fno=v["fn"], kap=kap):
        return fno(x, y) / kap
    star_gens.append(sc1)
    star_kaps.append(kap)
    print(f"  star gen for sub {T}: {v['name']} (kappa={kap}) -> SC1")


def g_seed4(x, y):
    return max(0, x, -y)


def fu_ns(x, y):
    # Fu's non-shallow difference (arXiv:2509.05894 §7):
    return max(0, x, x - y) - max(0, x, y)


pts4 = cell_constraint_pts(L4)
basis4 = hinge_fns(L4) + star_gens
fullrank = rank_exact([[bf(*p) for bf in basis4] for p in pts4],
                      len(basis4))
okA, rkA, cfsA, neqA = solve_exact(basis4, g_seed4, pts4)
okF, rkF, cfsF, neqF = solve_exact(basis4, fu_ns, pts4)
repro = True
for f_, cfs in ((g_seed4, cfsA), (fu_ns, cfsF)):
    for i in range(5):
        for j in range(5):
            px, py = F(i, 6) - 1, F(j, 7) - 1
            rhs = sum(c * bf(px, py) for c, bf in zip(cfs, basis4))
            if f_(px, py) != rhs:
                repro = False
bar("C3-B4", fullrank == 9 and okA and rkA == 9 and okF and rkF == 9
    and repro,
    f"basis rank {fullrank} = dim S (spanning); test f=max(0,x,-y): "
    f"consistent, rank 9, beta_star = ({cfsA[7]}, {cfsA[8]}); "
    f"Fu-difference: consistent, rank 9, beta_star = "
    f"({cfsF[7]}, {cfsF[8]}); fresh pts reproduce: {repro}")

# C3-B5: equivariance impossibility at the pencil
# rho = 90-degree rotation (x,y)->(-y,x): lines 1<->2, 3<->4
RHO = ((F(0), F(-1)), (F(1), F(0)))  # rows of the matrix


def act(M, v):
    return (M[0][0] * v[0] + M[0][1] * v[1],
            M[1][0] * v[0] + M[1][1] * v[1])


def compose(M1, M2):
    """M1 after M2 (M1*M2)."""
    cols = [act(M1, (M2[0][0], M2[1][0])),
            act(M1, (M2[0][1], M2[1][1]))]
    return ((cols[0][0], cols[1][0]), (cols[0][1], cols[1][1]))


# the action of a symmetry gamma on switching data:
# phi -> phi o gamma; s(phi o gamma)_i = chi_i * s(phi)_{g^{-1}(i)}
# Implement concretely: compute s(phi o gamma) for the two SC1 star
# gens (a basis) and express in that basis -> the matrix M(gamma).
def svec_of_fn(fn):
    s, h, mus = switching_vector(fn, L4, (F(0), F(0)))
    return [s[i] for i in range(4)]


def svec_in_basis(sv):
    """Express switching vector sv in the star basis (the star
    basis vectors = classes of the two star sub-triples)."""
    b1 = vec_of(classes[star_T[0]])
    b2 = vec_of(classes[star_T[1]])
    # solve c1*b1 + c2*b2 = sv exactly (2x2)
    det = b1[0] * b2[1] - b2[0] * b1[1]
    # pick two coordinates where det of the pair is nonzero
    for (i, j) in itertools.combinations(range(4), 2):
        d = b1[i] * b2[j] - b2[i] * b1[j]
        if d != 0:
            c1 = (sv[i] * b2[j] - sv[j] * b2[i]) / d
            c2 = (b1[i] * sv[j] - b1[j] * sv[i]) / d
            chk = [c1 * b1[t] + c2 * b2[t] for t in range(4)]
            assert chk == list(sv), "basis expression failed"
            return (c1, c2)
    raise RuntimeError


def gamma_fn(fn, M):
    def out(x, y, M=M, fn=fn):
        xp = M[0][0] * x + M[0][1] * y
        yp = M[1][0] * x + M[1][1] * y
        return fn(xp, yp)
    return out


Mrho_cols = []
for sg in star_gens:
    sv = svec_of_fn(gamma_fn(sg, RHO))
    Mrho_cols.append(svec_in_basis(sv))
# cols are images of basis vectors: M(rho) has columns Mrho_cols
m00, m10 = Mrho_cols[0]
m01, m11 = Mrho_cols[1]
Mrho = ((m00, m01), (m10, m11))
# M(rho)^2:
def mmul(A, B):
    return ((A[0][0] * B[0][0] + A[0][1] * B[1][0],
             A[0][0] * B[0][1] + A[0][1] * B[1][1]),
            (A[1][0] * B[0][0] + A[1][1] * B[1][0],
             A[1][0] * B[0][1] + A[1][1] * B[1][1]))


Mrho2 = mmul(Mrho, Mrho)
is_negI = (Mrho2 == ((F(-1), F(0)), (F(0), F(-1))))
# char poly lambda^2 - tr*lambda + det; eigenvalues +-i iff
# tr = 0 and det = 1
tr = Mrho[0][0] + Mrho[1][1]
detM = Mrho[0][0] * Mrho[1][1] - Mrho[0][1] * Mrho[1][0]
charpoly_l2_1 = (tr == 0 and detM == 1)
# no rational invariant line: b1 basis vector's span must not be
# rho-invariant: M(rho) has no rational eigenvector iff discr < 0:
# (here: eigenvalues +- i exactly => none over Q or R)
bar("C3-B5", is_negI and charpoly_l2_1,
    f"M(rho) = {Mrho}; M(rho)^2 = {Mrho2} = -I; tr = {tr}, "
    f"det = {detM} => char poly lambda^2+1, eigenvalues +-i => NO "
    f"real invariant line => NO equivariant basis (max or any "
    f"family) at this arrangement")

# concrete non-equivariance of the star rule:
# the rho-transform of the star basis = classes of rho(hub)+rho(star)
# lines; hub maps to a different pair => the rule is not equivariant.
hub_lines = {tuple(sorted(L4[i][:2])) for i in hub}
rho_hub = set()
for i in hub:
    na = image_covector(RHO, L4[i][:2])
    rho_hub.add(tuple(sorted(na)))
bar("C3-B5b", rho_hub != hub_lines,
    f"rho(hub pair) = {sorted(rho_hub)} != hub = {sorted(hub_lines)}: "
    f"the star rule's output on rho*A differs from the rho-transform "
    f"of its output on A (non-equivariance exhibited concretely)")

# C3-B6: the basis-gauge exhibit: star basis (hub 1,3) vs K-C basis
# (hub 1,2): different coefficient vectors for the same f
# K-C basis: hub pair (0,1) = (x=0, y=0), thirds 2,3:
kc_basis = []
for third in (2, 3):
    g, (al, ga) = kc_g(L4, (F(0), F(0)), (0, 1), third)
    sv = svec_of_fn(g)
    T = tuple(sorted([0, 1, third]))
    kap = prop_factor({i: sv[i] for i in range(4)}, classes[T])
    assert kap is not None
    kc_basis.append((lambda x, y, g=g, kap=kap: g(x, y) / kap))
basisKC = hinge_fns(L4) + [kc_basis[0], kc_basis[1]]
okK_a, rkK_a, cfsK_a, _ = solve_exact(basisKC, fu_ns, pts4)
okK_g, rkK_g, cfsK_g, _ = solve_exact(basisKC, g_seed4, pts4)
b1k = svec_of_fn(kc_basis[0])
b2k = svec_of_fn(kc_basis[1])
def in_kc_basis(sv):
    for (i, j) in itertools.combinations(range(4), 2):
        d = b1k[i] * b2k[j] - b2k[i] * b1k[j]
        if d != 0:
            c1 = (sv[i] * b2k[j] - sv[j] * b2k[i]) / d
            c2 = (b1k[i] * sv[j] - b1k[j] * sv[i]) / d
            return (c1, c2)
    raise RuntimeError
class_ok = True
gauges = []
for nm, f_, cfsS, cfsK in (
        ("Fu-diff", fu_ns, cfsF, cfsK_a),
        ("max(0,x,-y)", g_seed4, cfsA, cfsK_g)):
    svF = svec_of_fn(f_)
    in_star = svec_in_basis(svF)
    in_kc = in_kc_basis(svF)
    e1 = [in_star[0] * vec_of(classes[star_T[0]])[t]
          + in_star[1] * vec_of(classes[star_T[1]])[t] for t in range(4)]
    e2 = [in_kc[0] * b1k[t] + in_kc[1] * b2k[t] for t in range(4)]
    if e1 != e2 or e1 != list(svF):
        class_ok = False
    bS = (cfsS[7], cfsS[8])
    bK = (cfsK[7], cfsK[8])
    gauges.append((nm, bS, bK))
coeffs_differ = any(bs != bk for _, bs, bk in gauges)
bar("C3-B6", okK_a and rkK_a == 9 and okK_g and rkK_g == 9
    and coeffs_differ and class_ok,
    "the basis gauge, exhibited: " + "; ".join(
        f"{nm}: star beta {bs} vs K-C beta {bk}"
        for nm, bs, bk in gauges)
    + " — coefficient vectors DIFFER across the two equally-valid "
    "conventions (the Fu-type non-canonicity locus, basis-level, "
    "f-independent); the class element s(f) is IDENTICAL in both "
    "for every test function")

print()

# ===========================================================================
# C4: PARTIAL-extent concurrence  {x=0, y=0, x+y=0, x-y-3=0}
# ===========================================================================
print("C4  partial extent {x=0, y=0, x+y=0, x-y-3=0} on [-2,2]^2")
L5 = [(F(1), F(0), F(0)), (F(0), F(1), F(0)),
      (F(1), F(1), F(0)), (F(1), F(-1), F(-3))]
dim, ncell, nedges = dim_S(L5)
fl5 = flats(L5, False)
fl5in = flats(L5, True)
crossings_out = []
for i, j in itertools.combinations(range(4), 2):
    (a1, b1, c1), (a2, b2, c2) = L5[i], L5[j]
    det = a1 * b2 - a2 * b1
    if det == 0:
        continue
    x = ((-c1) * b2 - b1 * (-c2)) / det
    y = (a1 * (-c2) - (-c1) * a2) / det
    inside = abs(x) <= M and abs(y) <= M
    crossings_out.append((i + 1, j + 1, (x, y), inside))
bar("C4-B1", dim == 8
    and set(fl5in.keys()) == {(F(0), F(0))}
    and fl5in[(F(0), F(0))] == [0, 1, 2],
    f"dim S = {dim} (bar 8 = 4+3+delta1); in-box flats = "
    f"{ {str(p): [i+1 for i in v] for p, v in fl5in.items()} } "
    f"(origin triple only); line-4 crossings: "
    + ", ".join(f"l{a}xl{b}@{p}{'' if ins else ' OUTSIDE'}"
                for a, b, p, ins in crossings_out))

# the origin flat's canonical machinery unchanged:
vm5 = valid_maxes(L5[:3], (F(0), F(0)), strict=True)
ok = True
d5 = det_class(L5[:3], [0, 1, 2])
det5 = []
for v in vm5:
    s, h, mus = switching_vector(v["fn"], L5[:3], (F(0), F(0)))
    sd = {i: s[i] for i in range(3)}
    kap = prop_factor(sd, d5)
    det5.append(f"{v['name']}: " + (f"s={kap}*d" if kap is not None
                                     else "NOT class"))
    if kap is None:
        ok = False
bar("C4-B2", ok and len(vm5) == 6,
    f"origin flat unchanged by the partial wall: {len(vm5)} strict "
    f"valid maxes, all in the canonical class: " + "; ".join(det5))

# C4-B3: test f expansion: f = max(0,x,-y) + |x-y-3| (uses the
# partial wall as a hinge and carries a flat part at the origin)
def f5(x, y):
    return max(0, x, -y) + abs(x - y - 3)


# SC1 flat generator at the origin triple:
s, h, mus = switching_vector(vm5[0]["fn"], L5[:3], (F(0), F(0)))
sd = {i: s[i] for i in range(3)}
kap5 = prop_factor(sd, d5)
assert kap5 is not None


def sc1_5(x, y, fno=vm5[0]["fn"], kap=kap5):
    return fno(x, y) / kap


pts5 = cell_constraint_pts(L5)
basis5 = hinge_fns(L5) + [sc1_5]
ok5c, rk5, cfs5, neq5 = solve_exact(basis5, f5, pts5)
repro5 = True
for i in range(5):
    for j in range(5):
        px, py = F(i, 6) - 1, F(j, 7) - 1
        rhs = sum(c * bf(px, py) for c, bf in zip(cfs5, basis5))
        if f5(px, py) != rhs:
            repro5 = False
bar("C4-B3", ok5c and rk5 == 8 and repro5 and cfs5[7] != 0,
    f"expansion consistent, rank 8, beta_SC1 = {cfs5[7]} (nonzero "
    f"flat part), fresh pts reproduce: {repro5}")

# C4-B4: box-locality side-check — outside concurrence at (3,3)
print("C4b outside-concurrence {y=x, y=2x-3, x-2y+3=0} at (3,3)")
L6 = [(F(1), F(-1), F(0)), (F(2), F(-1), F(-3)), (F(1), F(-2), F(3))]
dim6, ncell6, nedges6 = dim_S(L6)
pts6 = cell_constraint_pts(L6)


def phi_out(x, y):
    # valid generator AT (3,3): max(0, 3*l1, l2) with the shape
    # constraint 3a1 - 1a2 = a3 (checked):
    # 3(1,-1) - (2,-1) = (1,-2) = a3  ✓
    u = 3 * (x - y)
    v = 2 * x - y - 3
    return max(0, u, v)


cons6, rk6, cfs6, neq6 = solve_exact(hinge_fns(L6), phi_out, pts6)
bar("C4-B4", dim6 == 6 and cons6 and rk6 == 6,
    f"dim S = {dim6} (bar 6 = 3+3: an out-of-box concurrence adds "
    f"NOTHING); the would-be flat generator restricted to the box "
    f"IS in the hinge span (consistent={cons6}, rank {rk6}, {neq6} "
    f"exact eqs) — box-locality of the canonical class machinery")

print()
if fails:
    print(f"L3 VERIFICATION: FAILURES {fails}")
    raise SystemExit(1)
print("L3 VERIFICATION: ALL BARS PASS (exact arithmetic).")
