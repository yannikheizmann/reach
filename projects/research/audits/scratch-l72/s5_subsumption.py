"""S5: INDEPENDENT re-derivation of the outw[0] event taxonomy.

My own enumerator (only frozen machinery used: rp/e2b/e4/dim2d semantics
via tropics.subset_cells for realized cells, and fc1 cohort nets).

Per net k=1..30:
  ED12   : ED2 (both difference-row components vanish) + ED1 (exactly one),
           classes P (o>0), Q (o<0), f (o!=0), correct class pools
           (row0 in P iff o>0; row0 in Q iff o<0).
  ED3    : parallelism among collected certified-box lines, CORRECT
           region tagging (P moving lines only valid at o>0, Q at o<0);
           fixed-vs-moving linear, moving-vs-moving quadratic
           (rational roots kept, irrational counted separately).
  ED4    : realized-cell term coincidences (3 linear conditions), on the
           SMALL box and on the BIG box, classes P/Q/f plus ref_B-style
           (termP,termQ) pair coincidences.
  TANG   : vertex-tangency candidates NOT in the taxonomy: vertex of two
           collected lines lying exactly on a third collected line
           (quadratic in o; rational in-range roots).

Checks:
  (a) ED3  subset of ED12?          (claimed subsumption)
  (b) ED4  subset of ED12?          (claimed subsumption)
  (c) ED4_big-only or ref values outside ED12?   (missing-class hunt)
  (d) TANG values outside ED12+ED3+ED4?          (missing-class hunt)
Emits per-net summaries; TANG leftovers saved for the wall test (s5b).
"""
import importlib.util, itertools, json, math, os, sys
from fractions import Fraction as Fx
from fractions import Fraction as F
from itertools import combinations, product

E028 = "/Users/yannikheizmann/github/research/experiments/exp-028-hinge-expansions"
E026 = "/Users/yannikheizmann/github/research/experiments/exp-026-wall-corner-locus-equality"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m


fb = _load("fb1b", E026 + "/run_fb1b.py")
fc1 = _load("fc1", E028 + "/run_fc1.py")
T = fb.T
e2b = T.e2b
e4 = T.e4
rp = fc1.rp
BOX = [((1, 0), F(2)), ((-1, 0), F(2)), ((0, 1), F(2)), ((0, -1), F(2))]
PARENTS = [(0, 0), (0, 1), (1, 0), (1, 1)]


def masked(net, j, s):
    W2, b2, b1 = net.layers[1][0], net.layers[1][1], net.layers[0][1]
    W1 = net.layers[0][0]
    r = [F(0), F(0)]
    bb = F(b2[j])
    for i in range(2):
        if s[i] == 1:
            r[0] += F(W2[j][i]) * F(W1[i][0])
            r[1] += F(W2[j][i]) * F(W1[i][1])
            bb += F(W2[j][i]) * F(b1[i])
    return ((r[0], r[1]), bb)


def class_rows_wts(cls, u):
    """rows (indices into masked forms) and per-row weight in o.
    Returns (rows, wts) where wts[j] = (s0, w1): weight of row0 = s0*o,
    weight of row1 = w1 (constant). row1 present iff live by class."""
    if cls == "P":
        return [0] + ([1] if u > 0 else []), (F(1), u if u > 0 else None)
    if cls == "Q":
        return [0] + ([1] if u < 0 else []), (F(-1), -u if u < 0 else None)
    return [0, 1], (F(1), u)


def valid_region(cls, o):
    if cls == "P":
        return o > 0
    if cls == "Q":
        return o < 0
    return o != 0


def diff_row(dbeta, rows, wts, forms):
    """difference term of combo pair: gradient comps (A[k] o + B[k]),
    bias (Ab o + Bb). dbeta[j] in {-1,0,1} over rows."""
    s0, w1 = wts
    A = [F(0), F(0)]
    B = [F(0), F(0)]
    Ab = F(0)
    Bb = F(0)
    for idx, j in enumerate(rows):
        d = dbeta[idx]
        if d == 0:
            continue
        (r, bb) = forms[j]
        if j == 0:
            A[0] += d * s0 * r[0]; A[1] += d * s0 * r[1]
            Ab += d * s0 * bb
        else:
            B[0] += d * w1 * r[0]; B[1] += d * w1 * r[1]
            Bb += d * w1 * bb
    return A, B, Ab, Bb


def enumerate_net(net):
    u = F(net.layers[2][0][0][1])
    forms = {s: [masked(net, 0, s), masked(net, 1, s)] for s in PARENTS}
    ED12 = set()
    # ---- ED1 / ED2 ----
    for s in PARENTS:
        for cls in ("P", "Q", "f"):
            rows, wts = class_rows_wts(cls, u)
            combos = list(product((0, 1), repeat=len(rows)))
            for c, cp in combinations(combos, 2):
                dbeta = tuple(a - b for a, b in zip(c, cp))
                A, B, Ab, Bb = diff_row(dbeta, rows, wts, forms[s])
                if A == [F(0), F(0)] and B == [F(0), F(0)]:
                    continue          # identical rows: no line
                zeros = []
                for k in (0, 1):
                    if A[k] != 0:
                        zeros.append(-B[k] / A[k])
                    elif B[k] != 0:
                        zeros.append(None)
                    else:
                        zeros.append("ALL")
                cand = None
                if zeros[0] != "ALL" and zeros[0] is not None:
                    cand = zeros[0]
                if cand is None and zeros[1] not in ("ALL", None):
                    cand = zeros[1]
                if cand is None:
                    continue
                if all(z in ("ALL", cand) for z in zeros):
                    if valid_region(cls, cand):      # ED2
                        ED12.add(cand)
                else:
                    for k in (0, 1):                 # ED1 (single zero)
                        z = zeros[k]
                        if z not in ("ALL", None) and z != cand:
                            if valid_region(cls, z):
                                ED12.add(z)
                        elif z == cand and not all(
                                zz in ("ALL", cand) for zz in zeros):
                            pass
    # careful: ED1 = exactly one component zero at that value
    # recompute cleanly:
    ED12 = set()
    for s in PARENTS:
        for cls in ("P", "Q", "f"):
            rows, wts = class_rows_wts(cls, u)
            combos = list(product((0, 1), repeat=len(rows)))
            for c, cp in combinations(combos, 2):
                dbeta = tuple(a - b for a, b in zip(c, cp))
                A, B, Ab, Bb = diff_row(dbeta, rows, wts, forms[s])
                if A == [F(0), F(0)] and B == [F(0), F(0)]:
                    continue
                z0 = (-B[0] / A[0]) if A[0] != 0 else (
                    "ALL" if B[0] == 0 else None)
                z1 = (-B[1] / A[1]) if A[1] != 0 else (
                    "ALL" if B[1] == 0 else None)
                both = (z0 not in (None, "ALL") and z1 not in (None, "ALL")
                        and z0 == z1) or \
                       (z0 == "ALL" and z1 not in (None, "ALL")) or \
                       (z1 == "ALL" and z0 not in (None, "ALL")) or \
                       (z0 == "ALL" and z1 == "ALL")
                if both:
                    v = z0 if z0 not in (None, "ALL") else z1
                    if valid_region(cls, v):
                        ED12.add(v)                 # ED2
                else:
                    for z in (z0, z1):
                        if z not in (None, "ALL") and valid_region(cls, z):
                            ED12.add(z)             # ED1
    # ---- collected lines ----
    fixed = []
    for i in range(2):
        W1r, b1 = net.layers[0][0][i], net.layers[0][1][i]
        fixed.append((F(W1r[0]), F(W1r[1]), -F(b1)))
    for s in PARENTS:
        for j in (0, 1):        # both rows live for o != 0
            (r, bb) = forms[s][j]
            if r != (0, 0):
                fixed.append((r[0], r[1], -bb))
    fixed = list(dict.fromkeys(fixed))
    moving = []                  # (A, B, C, D, cls, s): (A o + B).x = C o + D
    for s in PARENTS:
        for cls in ("P", "Q"):
            rows, wts = class_rows_wts(cls, u)
            combos = list(product((0, 1), repeat=len(rows)))
            for c, cp in combinations(combos, 2):
                dbeta = tuple(a - b for a, b in zip(c, cp))
                A, B, Ab, Bb = diff_row(dbeta, rows, wts, forms[s])
                if A == [F(0), F(0)]:
                    continue
                moving.append((tuple(A), tuple(B), Ab, Bb, cls, s))
    moving = list({(m[0], m[1], m[2], m[3], m[4], m[5]): m
                   for m in moving}.values())

    def quad_roots(a, b, c):
        if a == 0:
            return ([(-c / b)] if b != 0 else []), 0
        disc = b * b - 4 * a * c
        if disc < 0:
            return [], 0
        nd, dd = math.isqrt(disc.numerator), math.isqrt(disc.denominator)
        if nd * nd != disc.numerator or dd * dd != disc.denominator:
            return [], 1          # irrational pair
        sq = F(nd, dd)
        return [(-b + sq) / (2 * a), (-b - sq) / (2 * a)], 0

    ED3 = set()
    n_irrat = 0
    for fline in fixed:
        for m in moving:
            A, B = m[0], m[1]
            qa = fline[0] * A[1] - fline[1] * A[0]
            qb = (fline[0] * B[1] - fline[1] * B[0]
                  - fline[2] * 0)  # line: f.x = -f[2]... use full det
            # parallelism of f.x + f[2] = 0 and (A o + B).x + (C o + D) = 0:
            qa = fline[0] * A[1] - fline[1] * A[0]
            qb = (fline[0] * B[1] - fline[1] * B[0])
            # constant terms: f-line c-part = f[2]; moving c-part = C o + D
            # det==0 needs direction parallel only: (f0,f1) x (A o + B) = 0
            rs, nir = quad_roots(qa, qb, 0)
            n_irrat += nir
            for v in rs:
                if valid_region(m[4], v):
                    # line excluded at v? (ED2-covered)
                    if (A[0] * v + B[0], A[1] * v + B[1]) != (0, 0):
                        ED3.add(v)
    for m1, m2 in combinations(moving, 2):
        if m1[4] != m2[4]:
            continue
        A1, B1, A2, B2 = m1[0], m1[1], m2[0], m2[1]
        qa = A1[0] * A2[1] - A1[1] * A2[0]
        qb = (A1[0] * B2[1] + B1[0] * A2[1]
              - A1[1] * B2[0] - B1[1] * A2[0])
        qc = B1[0] * B2[1] - B1[1] * B2[0]
        rs, nir = quad_roots(qa, qb, qc)
        n_irrat += nir
        for v in rs:
            if valid_region(m1[4], v):
                ex = any((m[0][0] * v + m[1][0], m[0][1] * v + m[1][1])
                         == (0, 0) for m in (m1, m2))
                if not ex:
                    ED3.add(v)
    # ---- realized cells + ED4 ----
    sigma1 = T.net_sigma1(net)

    def realized_cells(rows, wts, box_cons, o):
        """realized (s, bits, term_at_o) with term = ((g0,g1), bias);
        term as function of o: gradient (P o + Q), bias (Pb o + Qb)."""
    def cells_of(cls, box_cons):
        rows, wts = class_rows_wts(cls, u)
        out = []
        wmap = {}
        if rows:
            wmap[rows[0]] = wts[0]           # s0 (times o)
            if len(rows) > 1:
                wmap[rows[1]] = wts[1]
        for s in PARENTS:
            cons1 = e2b.unit_cons_from_state(sigma1, s) + list(box_cons)
            if e4.dim2d(cons1) != 2:
                continue
            cellset, _ = T.subset_cells(forms[s], rows,
                                        {j: F(1) for j in rows}, cons1)
            # subset_cells weights only scale terms; we recompute terms
            # ourselves with true weights (s0*o, w1).
            for c in cellset:
                bits = c["bits"]
                P_ = [F(0), F(0)]
                Q_ = [F(0), F(0)]
                Pb = F(0)
                Qb = F(0)
                for j in rows:
                    if bits[j] != 1:
                        continue
                    (r, bb) = forms[s][j]
                    if j == 0:
                        P_[0] += wts[0] * r[0]
                        P_[1] += wts[0] * r[1]
                        Pb += wts[0] * bb
                    else:
                        Q_[0] += wts[1] * r[0]
                        Q_[1] += wts[1] * r[1]
                        Qb += wts[1] * bb
                out.append((s, bits, tuple(P_), tuple(Q_), Pb, Qb))
        return out

    def term_diff(ca, cb):
        """difference of two cell terms: ((dA o + dB) gradient,
        (dAb o + dBb) bias)."""
        dP = tuple(x - y for x, y in zip(ca[2], cb[2]))
        dQ = tuple(x - y for x, y in zip(ca[3], cb[3]))
        dPb = ca[4] - cb[4]
        dQb = ca[5] - cb[5]
        return dP, dQ, dPb, dQb

    def coincide(ca, cb, cls):
        dP, dQ, dPb, dQb = term_diff(ca, cb)
        vals = set()
        for (A, B) in ((dP[0], dQ[0]), (dP[1], dQ[1]), (dPb, dQb)):
            if A != 0:
                vals.add(-B / A)
        out = []
        for v in vals:
            if not valid_region(cls, v):
                continue
            if (dP[0] * v + dQ[0] == 0 and dP[1] * v + dQ[1] == 0
                    and dPb * v + dQb == 0):
                out.append(v)
        return out

    ED4 = set()
    for cls in ("P", "Q", "f"):
        cells = cells_of(cls, BOX)
        for ca, cb in combinations(cells, 2):
            if ca[0] == cb[0] and ca[1] == cb[1]:
                continue
            ED4 |= set(coincide(ca, cb, cls))
    # ref_B pairs: live cells keyed by (termP, termQ)
    live_cells = cells_of("f", BOX)
    # termP: bits over P-rows; termQ: bits over Q-rows
    ED4ref = set()
    prow = class_rows_wts("P", u)[0]
    qrow = class_rows_wts("Q", u)[0]
    for ca, cb in combinations(live_cells, 2):
        if ca[0] == cb[0] and ca[1] == cb[1]:
            continue
        # termP difference over prow bits
        dPA = [F(0), F(0)]
        dPB = [F(0), F(0)]
        dPb_A = F(0)
        dPb_B = F(0)
        okQ = True
        for j in prow:
            ba = 1 if ca[1][j] == 1 else 0
            bb2 = 1 if cb[1][j] == 1 else 0
            if ba != bb2:
                (r, bbs) = forms[ca[0]][j]
                w = ca[1] and (F(1) if j == 0 else u)
                dPA[0] += w * r[0]; dPA[1] += w * r[1]
                dPb_A += w * bbs
        # termP of a cell: sum over prow bits of w_j z_j; weight row0 = o
        # (P at o>0). For o<0 the P pool has no row0 -> handled by region.
        # We enumerate ref values only per region:
        for reg in (1, -1):
            # region +1: P rows = prow (row0 in), Q rows = qrow minus row0
            # region -1: P rows = prow minus row0, Q rows = qrow
            if reg == 1:
                rp_rows = prow
                rq_rows = [j for j in qrow if j != 0]
            else:
                rp_rows = [j for j in prow if j != 0]
                rq_rows = qrow
            # P-term difference
            dPA = [F(0), F(0)]; dPB = [F(0), F(0)]
            dCA = F(0); dCB = F(0)
            for j in rp_rows:
                ba = 1 if ca[1].get(j) == 1 else 0
                bb2 = 1 if cb[1].get(j) == 1 else 0
                if ba != bb2:
                    (r, bbs) = forms[ca[0]][j]
                    w = (F(1) if j == 0 else u)
                    dPA[0] += w * r[0]; dPA[1] += w * r[1]
                    dCA += w * bbs
            # Q-term difference (o-independent unless row0 in rq_rows)
            dQA = [F(0), F(0)]; dQB = [F(0), F(0)]
            dQA_c = F(0); dQB_c = F(0)
            for j in rq_rows:
                ba = 1 if ca[1].get(j) == 1 else 0
                bb2 = 1 if cb[1].get(j) == 1 else 0
                if ba != bb2:
                    (r, bbs) = forms[ca[0]][j]
                    w = (F(-1) if j == 0 else -u)
                    dQA[0] += w * r[0]; dQA[1] += w * r[1]
                    dQA_c += w * bbs
            if (dQA, dQB, dQA_c) != ([F(0), F(0)], [F(0), F(0)], F(0)) \
                    and any(x != 0 for x in dQA) is False \
                    and dQA_c == 0 and all(x == 0 for x in dQA):
                pass
            # Q difference must vanish identically (o-independent):
            if any(dQA) or dQA_c != 0:
                if j == 0 in rq_rows:
                    continue         # moving Q diff: covered by ED4-Q
                continue
            # P difference conditions:
            vals = set()
            for (A, B) in ((dPA[0], dPB[0]), (dPA[1], dPB[1]),
                           (dCA, dCB)):
                if A != 0:
                    vals.add(-B / A)
            for v in vals:
                if reg == 1 and not v > 0:
                    continue
                if reg == -1 and not v < 0:
                    continue
                if (dPA[0] * v + dPB[0] == 0 and dPA[1] * v + dPB[1] == 0
                        and dCA * v + dCB == 0):
                    ED4ref.add(v)
    # big-box realized cells (all-realized claim: use big box at o=+-1)
    ED4big = set()
    for reg in (1, -1):
        n2 = fc1.rp.Net(net.sizes, list(net.layers[:2]) +
                        [([[F(reg), u]], list(net.layers[2][1]))])
        big_cons, M = T.certified_box(n2)
        for cls in ("P", "Q", "f"):
            cells = cells_of(cls, big_cons)
            for ca, cb in combinations(cells, 2):
                if ca[0] == cb[0] and ca[1] == cb[1]:
                    continue
                ED4big |= set(coincide(ca, cb, cls))
    # ---- vertex tangency candidates ----
    TANG = set()
    allines = [(("LIN", m)) for m in moving]

    def line_at(m, o):
        A, B, C, D = m[0], m[1], m[2], m[3]
        return (A[0] * o + B[0], A[1] * o + B[1], -(C * o + D))

    def fix_at(f, o):
        return (f[0], f[1], f[2])

    for o_reg in (1, -1):
        mv = [m for m in moving if valid_region(m[4], F(o_reg))]
        lines_o = [("F", fl) for fl in fixed] + [("M", m) for m in mv]
        for (t1, l1), (t2, l2) in combinations(lines_o, 2):
            if t1 == "F" and t2 == "F":
                continue
            for (t3, l3) in lines_o:
                if l3 in (l1, l2):
                    continue
                # vertex of l1,l2 as function of o; require det != 0
                # condition L3(vertex) = 0 -> quadratic N(o) = 0
                # represent each line as (a0 o + a1, b0 o + b1, c0 o + c1)
                def coef(t, l):
                    if t == "F":
                        return (F(0), l[0], F(0), l[1], F(0), l[2])
                    A, B, C, D = l[0], l[1], l[2], l[3]
                    return (A[0], B[0], A[1], B[1], C, D)
                a0, a1, b0, b1, c0, c1 = coef(t1, l1)
                d0, d1, e0, e1, f0c, f1c = coef(t2, l2)
                # det(o) = (a0 o + a1)(e0 o + e1) - (b0 o + b1)(d0 o + d1)
                # vertex x = ( (c o + d)(e) - (f)(b) , (a)(f) - (c)(d) )/det
                # N(o) = g(o) x0(o) + h(o) x1(o) - i(o)  (all deg <=2)
                # do it with polynomial helpers:
                def mul(p, q):
                    r = [F(0)] * (len(p) + len(q) - 1)
                    for i, x in enumerate(p):
                        for j, y in enumerate(q):
                            r[i + j] += x * y
                    return r

                def sub(p, q):
                    n = max(len(p), len(q))
                    r = [F(0)] * n
                    for i in range(n):
                        r[i] = (p[i] if i < len(p) else 0) - \
                               (q[i] if i < len(q) else 0)
                    return r
                A1 = [a0, a1]; B1 = [b0, b1]; C1 = [c0, c1]
                A2 = [d0, d1]; B2 = [e0, e1]; C2 = [f0c, f1c]
                det = sub(mul(A1, A2), mul(B1, B2))   # deg 2
                if det == [F(0)] * len(det):
                    continue
                # x0 numerator = C1*A2 - C2*B1 ; x1 num = A1*C2 - B2*C1
                x0n = sub(mul(C1, A2), mul(C2, B1))
                x1n = sub(mul(A1, C2), mul(B2, C1))
                # line3: (g0 o + g1) x0 + (h0 o + h1) x1 + (i0 o + i1) = 0
                gg = coef(t3, l3)
                gg0, gg1, hh0, hh1, ii0, ii1 = (gg[0], gg[1], gg[2],
                                                gg[3], gg[4], gg[5])
                # N(o) = (gg0 o + gg1) x0n + (hh0 o + hh1) x1n
                #         + (ii0 o + ii1) det
                N = [F(0)] * 5
                for i in range(2):
                    for j in range(len(x0n)):
                        N[i + j] += (gg0 if i == 0 else gg1) * x0n[j]
                    for j in range(len(x1n)):
                        N[i + j] += (hh0 if i == 0 else hh1) * x1n[j]
                    for j in range(len(det)):
                        N[i + j] += (ii0 if i == 0 else ii1) * det[j]
                while len(N) > 1 and N[-1] == 0:
                    N.pop()
                if len(N) == 1:
                    continue
                if len(N) == 2:
                    if N[1] != 0:
                        v = -N[0] / N[1]
                        TANG.add((v, o_reg))
                elif len(N) == 3:
                    rs, nir = quad_roots(N[2], N[1], N[0])
                    for v in rs:
                        TANG.add((v, o_reg))
    return ED12, ED3, ED4, ED4ref, ED4big, TANG, n_irrat


def main():
    out = {}
    for k in range(1, 31):
        net, meta = fc1.random_net(k)
        ED12, ED3, ED4, ED4ref, ED4big, TANG, nir = enumerate_net(net)
        inr = lambda S: {v for v in S if abs(v) <= 6}
        ED12, ED3, ED4 = inr(ED12), inr(ED3), inr(ED4)
        ED4ref, ED4big = inr(ED4ref), inr(ED4big)
        tang_in = [(v, r) for (v, r) in TANG if abs(v) <= 6]
        e3_extra = sorted(ED3 - ED12)
        e4_extra = sorted(ED4 - ED12)
        ref_extra = sorted(ED4ref - ED12)
        big_extra = sorted((ED4big - ED12) - ED4)
        tang_extra = sorted({v for (v, r) in tang_in}
                            - ED12 - ED3 - ED4)
        print(f"k={k}: |ED12|={len(ED12)} irr_quad={nir} "
              f"ED3extra={len(e3_extra)} ED4extra={len(e4_extra)} "
              f"refextra={len(ref_extra)} bigextra={len(big_extra)} "
              f"tangextra={len(tang_extra)}")
        for nm, ex in (("ED3+", e3_extra), ("ED4+", e4_extra),
                       ("ref+", ref_extra), ("big+", big_extra),
                       ("tang+", tang_extra)):
            if ex:
                print(f"   {nm}: {[str(v) for v in ex[:12]]}")
        out[k] = {"ED12": [str(v) for v in sorted(ED12)],
                  "ED3extra": [str(v) for v in e3_extra],
                  "ED4extra": [str(v) for v in e4_extra],
                  "refextra": [str(v) for v in ref_extra],
                  "bigextra": [str(v) for v in big_extra],
                  "tangextra": [str(v) for v in tang_extra],
                  "irr": nir}
    json.dump(out, open(os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "s5_results.json"), "w"), indent=1)
    print("saved s5_results.json")


if __name__ == "__main__":
    main()
