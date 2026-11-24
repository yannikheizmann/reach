"""λ73 INDEPENDENT machinery — reimplemented from the frozen spec
(exp-028 run_fc1.py PREREGISTRATION §4c / exp-037 R1-R3), NOT imported.
Exact Fractions throughout.  Everything cross-checked against the
frozen modules in smoke tests."""
import itertools
from fractions import Fraction as F

# ------------------------------------------------------------------ LCG net


def lcg_params(k):
    x = [1000 * k + 7]

    def nxt():
        x[0] = (1664525 * x[0] + 1013904223) % (2 ** 32)
        return x[0]

    def rval():
        return F(nxt() % 25 - 12, 6)

    def nonzero():
        v = rval()
        while v == 0:
            v = rval()
        return v

    b1 = (rval(), rval())
    W2 = [[nonzero(), nonzero()], [nonzero(), nonzero()]]
    b2 = (rval(), rval())
    outw = (nonzero(), nonzero())
    return {"b1": b1, "W2": W2, "b2": b2, "outw": outw}


def net_eval(net, p):
    """[2,2,2,1] with W1 = I: h1 = ReLU(x + b1); h2 = ReLU(W2 h1 + b2);
    out = outw . h2.  ReLU(z) = z if z > 0 else 0."""
    (x1, x2) = p
    h1 = []
    for i in (0, 1):
        v = x1 * (1 - i) + x2 * i + net["b1"][i]
        h1.append(v if v > 0 else F(0))
    h2 = []
    for j in (0, 1):
        v = net["W2"][j][0] * h1[0] + net["W2"][j][1] * h1[1] \
            + net["b2"][j]
        h2.append(v if v > 0 else F(0))
    return net["outw"][0] * h2[0] + net["outw"][1] * h2[1]


# ------------------------------------------------------------------ library


def library_forms(net):
    """L1 -> L2 subset-sums -> L3 output combinations, per the frozen
    library_forms spec."""
    b1, W2, b2, outw = net["b1"], net["W2"], net["b2"], net["outw"]
    W1 = [[F(1), F(0)], [F(0), F(1)]]
    raw = []
    for k in range(2):
        raw.append((W1[k][0], W1[k][1], b1[k]))
    for j in range(2):
        for r in (1, 2):
            for S in itertools.combinations(range(2), r):
                a1 = sum(W2[j][k] * W1[k][0] for k in S)
                a2 = sum(W2[j][k] * W1[k][1] for k in S)
                c = sum(W2[j][k] * b1[k] for k in S) + b2[j]
                raw.append((a1, a2, c))
    for r in (1, 2):
        for T in itertools.combinations(range(2), r):
            a1 = a2 = c = F(0)
            for j in T:
                ra1 = sum(W2[j][k] * W1[k][0] for k in range(2))
                ra2 = sum(W2[j][k] * W1[k][1] for k in range(2))
                rc = sum(W2[j][k] * b1[k] for k in range(2)) + b2[j]
                a1 += outw[j] * ra1
                a2 += outw[j] * ra2
                c += outw[j] * rc
            raw.append((a1, a2, c))
    return raw


def canon(a1, a2, c):
    if a1 < 0 or (a1 == 0 and a2 < 0):
        return (-a1, -a2, -c)
    return (a1, a2, c)


def dedup_forms(raw):
    out, seen = [], set()
    for (a1, a2, c) in raw:
        if a1 == 0 and a2 == 0:
            continue
        cl = canon(a1, a2, c)
        if cl in seen:
            continue
        seen.add(cl)
        out.append({"form": (a1, a2, c), "cl": cl})
    return out


# ------------------------------------------------------------------ atoms


def build_atoms3(forms_all):
    """1, x1, x2; ± singles; ± pairs (distinct lines); ± triples.
    Order: not required to match; the SET must match the frozen
    build (checked by count + set-equality of signatures)."""
    forms = [d["form"] for d in forms_all]
    atoms = [{"kind": "c"}, {"kind": "x1"}, {"kind": "x2"}]
    for f in forms:
        for s in (1, -1):
            atoms.append({"kind": "s", "f": f, "s": s})
    n = len(forms)
    for i in range(n):
        for j in range(i + 1, n):
            for s1 in (1, -1):
                for s2 in (1, -1):
                    atoms.append({"kind": "p", "f1": forms[i],
                                  "s1": s1, "f2": forms[j], "s2": s2})
    for i, j, k in itertools.combinations(range(n), 3):
        for s1, s2, s3 in itertools.product((1, -1), repeat=3):
            atoms.append({"kind": "t", "f1": forms[i], "s1": s1,
                          "f2": forms[j], "s2": s2,
                          "f3": forms[k], "s3": s3})
    return atoms


def atom_value3(a, p):
    k = a["kind"]
    if k == "c":
        return F(1)
    if k == "x1":
        return F(p[0])
    if k == "x2":
        return F(p[1])
    if k == "s":
        f = a.get("form", a.get("f"))
        v = a["s"] * (f[0] * p[0] + f[1] * p[1] + f[2])
        return v if v > 0 else F(0)
    if k == "p":
        f1 = a.get("form1", a.get("f1"))
        f2 = a.get("form2", a.get("f2"))
        v1 = a["s1"] * (f1[0] * p[0] + f1[1] * p[1] + f1[2])
        v1 = v1 if v1 > 0 else F(0)
        v2 = a["s2"] * (f2[0] * p[0] + f2[1] * p[1] + f2[2])
        v2 = v2 if v2 > 0 else F(0)
        return v1 * v2
    v = F(1)
    for key, skey in (("form1", "s1"), ("form2", "s2"),
                      ("form3", "s3")):
        f = a.get(key, a.get("f" + key[-1]))
        t = a[skey] * (f[0] * p[0] + f[1] * p[1] + f[2])
        v *= t if t > 0 else F(0)
    return v


def is_k2(a):
    return a["kind"] in ("c", "x1", "x2", "s", "p")


# ------------------------------------------------------------------ solve


def rref_solve(M, y):
    """Gauss-Jordan, leftmost pivots, free vars 0.  (x, piv) or
    (None, piv)."""
    nr, nc = len(M), len(M[0]) if M else 0
    A = [list(M[i]) + [y[i]] for i in range(nr)]
    piv, r = [], 0
    for c in range(nc):
        pr = None
        for i in range(r, nr):
            if A[i][c] != 0:
                pr = i
                break
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        pv = A[r][c]
        if pv != 1:
            A[r] = [v / pv for v in A[r]]
        Ar = A[r]
        for i in range(nr):
            if i != r and A[i][c] != 0:
                f = A[i][c]
                A[i] = [aa - f * bb for aa, bb in zip(A[i], Ar)]
        piv.append(c)
        r += 1
        if r == nr:
            break
    for i in range(r, nr):
        if A[i][nc] != 0:
            return None, piv
    x = [F(0)] * nc
    for ri, c in enumerate(piv):
        x[c] = A[ri][nc]
    return x, piv


def grid_points(lo, hi, step):
    n = int((hi - lo) / step)
    return [(lo + i * step, lo + j * step)
            for i in range(n + 1) for j in range(n + 1)]


def expand(x, atoms, p):
    tot = F(0)
    for c, a in zip(x, atoms):
        if c != 0:
            tot += c * atom_value3(a, p)
    return tot


# ------------------------------------------------------------- cell machinery

BOXC = [((1, 0), F(4)), ((-1, 0), F(4)), ((0, 1), F(4)),
        ((0, -1), F(4))]
MONOS = [(i, j) for i in range(4) for j in range(4) if i + j <= 3]


def cell_vertices(cons):
    pts = []
    for c1, c2 in itertools.combinations(cons, 2):
        det = c1[0][0] * c2[0][1] - c1[0][1] * c2[0][0]
        if det == 0:
            continue
        px = (c1[1] * c2[0][1] - c1[0][1] * c2[1]) / det
        py = (c1[0][0] * c2[1] - c1[1] * c2[0][0]) / det
        if all(q[0][0] * px + q[0][1] * py <= q[1] for q in cons):
            pts.append((px, py))
    return sorted(set(pts))


def full_cells(forms_all):
    """Sign patterns whose CLOSED cell is full-dim (has 3 non-collinear
    vertices).  Yields (sigma, lidx, vertices)."""
    lines = [d["form"] for d in forms_all]
    lidx = {l: j for j, l in enumerate(lines)}
    for sigma in itertools.product((1, -1), repeat=len(lines)):
        cons = list(BOXC)
        for j, l in enumerate(lines):
            cons.append(((-sigma[j] * l[0], -sigma[j] * l[1]),
                         sigma[j] * l[2]))
        pts = cell_vertices(cons)
        trip = None
        for (p1, p2, p3) in itertools.combinations(pts, 3):
            d = (p2[0] - p1[0]) * (p3[1] - p1[1]) - \
                (p2[1] - p1[1]) * (p3[0] - p1[0])
            if d != 0:
                trip = (p1, p2, p3)
                break
        if trip is not None:
            yield sigma, lidx, pts, trip


def restrict_atom(a, sigma, lidx):
    poly = {m: F(0) for m in MONOS}
    poly[(0, 0)] = F(1)
    k = a["kind"]
    if k == "c":
        return poly
    if k == "x1":
        return {(1, 0): F(1), **{m: F(0) for m in MONOS
                                 if m != (1, 0)}}
    if k == "x2":
        return {(0, 1): F(1), **{m: F(0) for m in MONOS
                                 if m != (0, 1)}}
    if k == "s":
        frms = [(a.get("form", a.get("f")), a["s"])]
    elif k == "p":
        frms = [(a.get("form1", a.get("f1")), a["s1"]),
                (a.get("form2", a.get("f2")), a["s2"])]
    else:
        frms = [(a.get("form1", a.get("f1")), a["s1"]),
                (a.get("form2", a.get("f2")), a["s2"]),
                (a.get("form3", a.get("f3")), a["s3"])]
    for (frm, s) in frms:
        if s * sigma[lidx[frm]] < 0:
            return None
        # λ73 FIX (2026-11-20): the factor is (s*ℓ)_+, so on a cell
        # with s*sigma=+1 the restriction is s*ℓ, NOT ℓ.  The frozen
        # run_exp037._restrict_atom (and my first transcription)
        # omitted the sign s — a sign bug exposed by the restrict-vs-
        # direct vertex validation (92 disagreeing atoms at one
        # vertex of rand25).  Certificates/ladders never use this
        # function; only the cell-wise layer is affected.
        (a1, a2, c) = (s * frm[0], s * frm[1], s * frm[2])
        new = {m: F(0) for m in MONOS}
        for (i, jd), v in poly.items():
            if v == 0:
                continue
            if i + 1 + jd <= 3:
                new[(i + 1, jd)] += v * a1
            if i + jd + 1 <= 3:
                new[(i, jd + 1)] += v * a2
            new[(i, jd)] += v * c
        poly = new
    return poly


def poly_of_expansion(x, atoms, sigma, lidx):
    tot = {m: F(0) for m in MONOS}
    for c, a in zip(x, atoms):
        if c == 0:
            continue
        pr = restrict_atom(a, sigma, lidx)
        if pr is None:
            continue
        for m in MONOS:
            tot[m] += c * pr[m]
    return tot


def affine_of_net(net, trip):
    (p1, p2, p3) = trip
    v1, v2, v3 = net_eval(net, p1), net_eval(net, p2), net_eval(net, p3)
    det = (p2[0] - p1[0]) * (p3[1] - p1[1]) - \
        (p2[1] - p1[1]) * (p3[0] - p1[0])
    fa = ((v2 - v1) * (p3[1] - p1[1]) -
          (v3 - v1) * (p2[1] - p1[1])) / det
    fb = ((v3 - v1) * (p2[0] - p1[0]) -
          (v2 - v1) * (p3[0] - p1[0])) / det
    fc = v1 - fa * p1[0] - fb * p1[1]
    return fa, fb, fc
