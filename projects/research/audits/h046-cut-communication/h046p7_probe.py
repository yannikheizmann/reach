#!/usr/bin/env python3
# H046-P7: the closing-formula battery. Preregistered in
# hypotheses/H046-*.md (committed 6a65b2c BEFORE this probe
# existed or any result did).
#
# L1 (the closing formula, k1=2 det!=0, non-both-void):
#   B*_net = max over fingerprint classes sigma of
#   B_racemax(sigma), restricted to classes whose 2nd cell
#   appears below B_racemax (else the class never pockets).
#   B_racemax = max of the chord races: raceV = L_inf-min of
#   the preimage of {v=0, u in I_sigma} (the V-D shared-wall
#   chord vs the class's V-side trace interval), raceH on
#   {u=0, v in J_sigma}, and for sigma0 the wall-crossing
#   point's L_inf norm. All exact (Fractions).
#   Razor per survivor: POCKETED at floor(B*), POCKET-FREE at
#   floor(B*)+1, eval clean at both.
# L2: the parallel-wall construction (W1 rows parallel,
#   permanent pocket predicted) + the sigma0-void non-parallel
#   construction (the formula's excluded scope; its both-void
#   assertion must FIRE). Both: pocketed at B=2 AND B=1e6.
# L3: the 3-wall permanent-pocket construction (pocketed at
#   B=2 AND 1e6) + dissections of bump-k13-s4 and
#   rnd-[2,3,8,1]-s24 at 1e6 (no positive-length
#   cross-component shared wall piece).
# W: 14/14 razors + constructions persist + dissections clean.
# K: any razor failure (locate the missed branch) or a
#    healing construction (revise the tier structure).
# X: eval mismatch / instrument failure.

import os, sys, json, time, itertools
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))

import importlib.util
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

P4 = _load("h046_p4", os.path.join(HERE, "h046p4_probe.py"))
P1 = P4.P1
CEN = P4.CEN

BIG = F(10) ** 9

# ---------------- exact L_inf helpers ----------------

def _linf(z):
    return max(abs(z[0]), abs(z[1]))

def seg_linf_min(p, q):
    """min over t in [0,1] of L_inf(p + t*(q-p)); exact."""
    cands = {F(0), F(1)}
    dx, dy = q[0] - p[0], q[1] - p[1]
    for c0, d in ((p[0], dx), (p[1], dy),
                  (p[0] - p[1], dx - dy),
                  (p[0] + p[1], dx + dy)):
        if d != 0:
            t = -c0 / d
            if 0 < t < 1:
                cands.add(t)
    best = None
    for t in cands:
        z = (p[0] + t * dx, p[1] + t * dy)
        v = _linf(z)
        if best is None or v < best:
            best = v
    return best

def ray_linf_min(p, d):
    """min over t >= 0 of L_inf(p + t*d); exact (convexity: the
    min sits at t=0 or a kink x=0, y=0, x=+-y)."""
    cands = {F(0)}
    for c0, dd in ((p[0], d[0]), (p[1], d[1]),
                   (p[0] - p[1], d[0] - d[1]),
                   (p[0] + p[1], d[0] + d[1])):
        if dd != 0:
            t = -c0 / dd
            if t > 0:
                cands.add(t)
    best = None
    for t in cands:
        z = (p[0] + t * d[0], p[1] + t * d[1])
        v = _linf(z)
        if best is None or v < best:
            best = v
    return best

def region_linf(halfplanes):
    """Exact L_inf-min over the closure of
    {z: all halfplane forms have the required sign}, clipped at
    BIG. Returns None if empty; 0 if the origin is inside."""
    poly = [(-BIG, -BIG), (BIG, -BIG), (BIG, BIG), (-BIG, BIG)]
    for (a, b, c, ge) in halfplanes:
        poly = P1.clip_halfplane(poly, a, b, c, ge)
        if not poly:
            return None
    if all((c >= 0) if ge else (c <= 0)
           for (a, b, c, ge) in halfplanes):
        return F(0)
    n = len(poly)
    return min(seg_linf_min(poly[i], poly[(i + 1) % n])
               for i in range(n))

# ---------------- the closing formula ----------------

def closing_formula(net_t):
    """B*_net for k1=2, det(W1)!=0. Returns (B_star, info);
    B_star None if no class qualifies. info['both_void'] flags
    the permanent-pocket scope exclusion (void on BOTH sides)."""
    dims, layers = net_t
    assert dims[1] == 2
    k2 = dims[2]
    (W1, b1), (W2, b2) = layers[0], layers[1]
    Au, Bu, Cu = F(W1[0][0]), F(W1[0][1]), F(b1[0])
    Av, Bv, Cv = F(W1[1][0]), F(W1[1][1]), F(b1[1])
    det = Au * Bv - Bu * Av
    assert det != 0, "parallel walls: out of formula scope"
    z_of = lambda u, v: (
        (Bv * (u - Cu) - Bu * (v - Cv)) / det,
        (-Av * (u - Cu) + Au * (v - Cv)) / det)
    dU = (Bv / det, -Av / det)     # preimage direction of +u
    dV = (-Bu / det, Au / det)     # preimage direction of +v
    voidV = any(F(b2[j]) == 0 and F(W2[j][0]) > 0
                for j in range(k2))
    voidH = any(F(b2[j]) == 0 and F(W2[j][1]) > 0
                for j in range(k2))
    both_void = voidV and voidH

    def side_interval(coef_idx):
        def iv(sigma):
            lo, hi = F(0), None
            for j in range(k2):
                a = F(W2[j][coef_idx]); b = F(b2[j])
                s = sigma[j]
                if a == 0:
                    if (s == 1 and b <= 0) or (s == 0 and b > 0):
                        return None
                    continue
                r = -b / a
                if (s == 1) == (a > 0):
                    # form > 0 with a>0, or form <= 0 with a<0:
                    # lower bound
                    if r > lo: lo = r
                else:
                    hi = r if hi is None else min(hi, r)
            if hi is not None and lo >= hi:
                return None
            return (lo, hi)
        return iv
    ivU = side_interval(0)   # I_sigma on Q10 (V strip)
    ivV = side_interval(1)   # J_sigma on Q01 (H strip)

    def race(wall, lo, hi):
        if wall == "v":
            p = z_of(lo, F(0))
            if hi is None:
                return ray_linf_min(p, dU)
            return seg_linf_min(p, z_of(hi, F(0)))
        p = z_of(F(0), lo)
        if hi is None:
            return ray_linf_min(p, dV)
        return seg_linf_min(p, z_of(F(0), hi))

    def strip_alive(wall, lo, hi):
        hp = []
        if wall == "v":
            hp.append((Au, Bu, Cu - lo, True))
            if hi is not None:
                hp.append((Au, Bu, Cu - hi, False))
            hp.append((Av, Bv, Cv, False))      # v <= 0
        else:
            hp.append((Av, Bv, Cv - lo, True))
            if hi is not None:
                hp.append((Av, Bv, Cv - hi, False))
            hp.append((Au, Bu, Cu, False))      # u <= 0
        return region_linf(hp)

    def d_alive(sigma):
        hp = [(Au, Bu, Cu, True), (Av, Bv, Cv, True)]
        for j in range(k2):
            a = (F(W2[j][0]) * Au + F(W2[j][1]) * Av)
            b = (F(W2[j][0]) * Bu + F(W2[j][1]) * Bv)
            c = (F(W2[j][0]) * Cu + F(W2[j][1]) * Cv
                 + F(b2[j]))
            if a == 0 and b == 0 and c == 0:
                if sigma[j] == 1:
                    return None
                continue
            hp.append((a, b, c, sigma[j] == 1))
        return region_linf(hp)

    sigma0 = tuple(1 if F(b2[j]) > 0 else 0
                   for j in range(k2))
    B_cross = _linf(z_of(F(0), F(0)))
    best = None
    n_cls = 0
    for sigma in itertools.product((0, 1), repeat=k2):
        I = ivU(sigma); J = ivV(sigma)
        if I is None and J is None:
            continue          # class = {D} at most: no pocket
        slots = {}
        races = []
        if I is not None:
            slots["V"] = strip_alive("v", *I)
            races.append(race("v", *I))
        if J is not None:
            slots["H"] = strip_alive("u", *J)
            races.append(race("u", *J))
        slots["D"] = d_alive(sigma)
        if sigma == sigma0:
            slots["C00"] = region_linf(
                [(Au, Bu, Cu, False), (Av, Bv, Cv, False)])
            races.append(B_cross)
        finite = sorted(v for v in slots.values()
                        if v is not None)
        if len(finite) < 2:
            continue
        B2 = finite[1]
        B_racemax = max(races)
        n_cls += 1
        if B2 < B_racemax:
            if best is None or B_racemax > best:
                best = B_racemax
    return best, {"both_void": both_void, "det": str(det),
                  "n_candidate_classes": n_cls}

# ---------------- profiling helpers ----------------

def profile_at_box(net_t, box):
    old = P1.BOX
    P1.BOX = box
    try:
        prof, cells = P4.pockets_and_profile(net_t)
    finally:
        P1.BOX = old
    return prof, cells

def tuple_eval(net_t, pt):
    sizes, layers = net_t
    vals = [F(pt[0]), F(pt[1])]
    for li, (W, b) in enumerate(layers):
        vals = [sum(F(W[i][j]) * vals[j]
                    for j in range(len(vals))) + F(b[i])
                for i in range(len(W))]
        if li < len(layers) - 1:
            vals = [v if v > 0 else F(0) for v in vals]
    return vals[0]

def tuple_eval_check(net_t, cells):
    mism = checked = 0
    for cell in cells:
        term = P4.region_term(net_t, cell)
        for pt in P4.interior_probes(cell["poly"]):
            got = term[0] * pt[0] + term[1] * pt[1] + term[2]
            want = tuple_eval(net_t, pt)
            checked += 1
            if got != want:
                mism += 1
    return mism, checked

# ---------------- constructions (hand nets) ----------------

def p1net(sizes, layers):
    return (list(sizes),
            [([[F(v) for v in row] for row in W],
              [F(x) for x in b]) for (W, b) in layers])

def net_parallel():
    # W1 rows parallel (det=0): u = x, v = 2x+1; class (0,0)
    # = whole strip x<=-1/2 + middle cell (-1/2,-1/4] + outer
    # x>=1; middle and outer never touch (interval endpoints
    # are weight-fixed) -> permanent pocket.
    return p1net([2, 2, 2, 1], [
        ([[1, 0], [2, 0]], [0, 1]),
        ([[-5, 2], [0, 0]], [-1, -1]),
        ([[1, 1]], [0])])

def net_void():
    # non-parallel, sigma0-void: units (1,-2,0),(-2,1,0) with
    # b2=(0,0) kill V_{sigma0} and H_{sigma0}; class (0,0) =
    # {Q00 whole, Q11 wedge} touching only at the origin ->
    # permanent pocket; the formula's both-void scope exclusion
    # must fire.
    return p1net([2, 2, 2, 1], [
        ([[1, 0], [0, 1]], [0, 0]),
        ([[1, -2], [-2, 1]], [0, 0]),
        ([[1, 1]], [0])])

def net_k3():
    # three walls x=0, y=0, x+y=1; class (0,0) = chamber (0,0,0)
    # whole + triangle part + wedge part; the (0,0,0) cell is
    # isolated (class absent on the two intermediate chambers)
    # -> permanent pocket with a genuinely structural third
    # wall.
    return p1net([2, 3, 2, 1], [
        ([[1, 0], [0, 1], [1, 1]], [0, 0, -1]),
        ([[1, -2, 0], [-2, 1, 0]], [0, 0]),
        ([[1, 1]], [0])])

# ---------------- corpus dissection ----------------

def pt_seg_d2(p, a, b):
    ab = (b[0] - a[0], b[1] - a[1])
    dd = ab[0] * ab[0] + ab[1] * ab[1]
    if dd == 0:
        dx, dy = p[0] - a[0], p[1] - a[1]
        return dx * dx + dy * dy
    t = ((p[0] - a[0]) * ab[0] + (p[1] - a[1]) * ab[1]) / dd
    t = max(F(0), min(F(1), t))
    dx = p[0] - (a[0] + t * ab[0])
    dy = p[1] - (a[1] + t * ab[1])
    return dx * dx + dy * dy

def dissect_contacts(net_t, box):
    prof, cells = profile_at_box(net_t, box)
    n = len(cells)
    classes = {}
    for i, c in enumerate(cells):
        classes.setdefault(tuple(c["s2"]), []).append(i)
    adj = []
    for i in range(n):
        for j in range(i + 1, n):
            A, B = cells[i]["poly"], cells[j]["poly"]
            for a in range(len(A)):
                p1, q1 = A[a], A[(a + 1) % len(A)]
                hit = False
                for b in range(len(B)):
                    p2, q2 = B[b], B[(b + 1) % len(B)]
                    if P1.segs_overlap(p1, q1, p2, q2):
                        hit = True; break
                if hit:
                    adj.append((i, j)); break
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for (i, j) in adj:
        fi, fj = find(i), find(j)
        if fi != fj:
            parent[fi] = fj
    # NOTE: union over ALL adjacencies (visible+invisible):
    # components of the pocket analysis use invisible-only, but
    # cross-CLASS contacts are impossible (adjacent cells with
    # equal s2 differ only in s1 -> invisible; we recompute
    # pockets exactly as P4 does, via visible filtering below).
    # recompute invisible-only components:
    parent = list(range(n))
    for (i, j) in adj:
        if cells[i]["s2"] == cells[j]["s2"]:
            fi, fj = find(i), find(j)
            if fi != fj:
                parent[fi] = fj
    out = []
    for s2, members in classes.items():
        comps = {}
        for i in members:
            comps.setdefault(find(i), []).append(i)
        if len(comps) < 2:
            continue
        shared_pieces = 0
        d2min = None
        for ci, mi in comps.items():
            for cj, mj in comps.items():
                if ci >= cj:
                    continue
                for i in mi:
                    for j in mj:
                        A, Bp = cells[i]["poly"], cells[j]["poly"]
                        for a in range(len(A)):
                            for b in range(len(Bp)):
                                if P1.segs_overlap(
                                        A[a], A[(a + 1) % len(A)],
                                        Bp[b], Bp[(b + 1) % len(Bp)]):
                                    shared_pieces += 1
                        for p in A:
                            for b in range(len(Bp)):
                                d2 = pt_seg_d2(
                                    p, Bp[b], Bp[(b + 1) % len(Bp)])
                                if d2min is None or d2 < d2min:
                                    d2min = d2
                        for p in Bp:
                            for a in range(len(A)):
                                d2 = pt_seg_d2(
                                    p, A[a], A[(a + 1) % len(A)])
                                if d2min is None or d2 < d2min:
                                    d2min = d2
        out.append({"class": list(s2), "n_comps": len(comps),
                    "comps": [list(v) for v in comps.values()],
                    "cross_shared_pieces": shared_pieces,
                    "min_sq_dist": str(d2min)})
    return prof, out

# ---------------- main ----------------

FRESH = [(3, [0, 1, 15]), (4, [42, 75, 78, 83]),
         (8, [4, 6, 15, 34, 78])]

def razor(tag, rpnet, rows):
    net_t = P4.to_p1_net(rpnet)
    B, info = closing_formula(net_t)
    assert not info["both_void"], \
        "X: survivor unexpectedly both-void: %s" % tag
    if B is None:
        rows.append({"tag": tag, "B_star": None,
                     "note": "no qualifying class — formula "
                             "says never pocketed (K on L1)"})
        print("RAZOR %-22s B*=NONE (K on L1)" % tag)
        return
    b_floor = B.numerator // B.denominator
    rec = {"tag": tag, "B_star": [str(B.numerator),
                                  str(B.denominator)],
           "floor": b_floor}
    for box, key in ((b_floor, "at_floor"),
                     (b_floor + 1, "at_free")):
        prof, cells = profile_at_box(net_t, box)
        mism, checked = P4.eval_agreement(rpnet, net_t, cells)
        rec[key] = {"pocketed_cls":
                    prof["n_pocketed_classes"],
                    "eval_mism": mism, "eval": checked}
        assert mism == 0, "X: eval mismatch %s B=%d" % (tag, box)
    ok = (rec["at_floor"]["pocketed_cls"] > 0
          and rec["at_free"]["pocketed_cls"] == 0)
    rec["razor"] = "PASS" if ok else "FAIL"
    rows.append(rec)
    print("RAZOR %-22s B*=%s~%.2f pocketed@%d=%d "
          "free@%d=%d %s"
          % (tag, rec["B_star"], float(B), b_floor,
             rec["at_floor"]["pocketed_cls"], b_floor + 1,
             rec["at_free"]["pocketed_cls"],
             "PASS" if ok else "*** FAIL ***"))

def main():
    t0 = time.time()
    # ---- SMOKE ----
    prof, cells = profile_at_box(P1.net_pencil(), 2)
    assert prof["law_pass"] and \
        prof["n_pocketed_classes"] == 0, "smoke: pencil"
    print("SMOKE pencil: law PASS pocket-free")
    print("building the P4 arms (verbatim)...")
    arms = P4.build_arms()
    s92 = next(n for (a, t, ta, k, n) in arms
               if t == "bump-k1z2-s92")
    B92, info92 = closing_formula(P4.to_p1_net(s92))
    hand = F(1941257, 16415)
    assert B92 == hand, ("smoke: s92 formula %s != hand %s"
                         % (B92, hand))
    print("SMOKE s92 formula = 1941257/16415 EXACT (hand match)")
    bfl = hand.numerator // hand.denominator
    r = {}
    for box in (bfl, bfl + 1):
        p, c = profile_at_box(P4.to_p1_net(s92), box)
        m, ck = P4.eval_agreement(s92, P4.to_p1_net(s92), c)
        r[box] = (p["n_pocketed_classes"], m, ck)
    assert r[bfl][0] > 0 and r[bfl + 1][0] == 0 \
        and r[bfl][1] == 0 and r[bfl + 1][1] == 0, \
        "smoke: s92 razor %s" % (r,)
    print("SMOKE s92 razor: pocketed@118 free@119 eval clean")
    vnet = net_void()
    _, vinfo = closing_formula(vnet)
    assert vinfo["both_void"], "smoke: void scope must fire"
    pv, cv = profile_at_box(vnet, 2)
    assert pv["n_pocketed_classes"] >= 1, "smoke: void pocket"
    print("SMOKE void net: both-void scope FIRED; pocketed at 2")
    ppar = net_parallel()
    pp, cp = profile_at_box(ppar, 2)
    mmp, ckp = tuple_eval_check(ppar, cp)
    assert pp["n_pocketed_classes"] >= 1 and mmp == 0, \
        "smoke: parallel construction"
    print("SMOKE parallel net: pocketed at 2, eval %d/%d"
          % (ckp - mmp, ckp))
    pk3 = net_k3()
    p3, c3 = profile_at_box(pk3, 2)
    mm3, ck3 = tuple_eval_check(pk3, c3)
    assert p3["n_pocketed_classes"] >= 1 and mm3 == 0, \
        "smoke: k3 construction"
    print("SMOKE k3 net: pocketed at 2, eval %d/%d"
          % (ck3 - mm3, ck3))
    print("SMOKE CLEAN; firing the battery")
    # ---- L1: the 14 razors ----
    rows = []
    s18 = next(n for (a, t, ta, k, n) in arms
               if t == "rnd-[2, 2, 12, 1]-s18")
    razor("bump-k1z2-s92", s92, rows)
    razor("rnd-[2,2,12,1]-s18", s18, rows)
    for ci, (k2, sis) in enumerate(FRESH):
        for si in sis:
            seed = 70000 + 1000 * ci + si
            razor("rnd-[2,2,%d,1]-s%d" % (k2, si),
                  CEN.random_net([2, 2, k2, 1], seed), rows)
    assert len(rows) == 14
    n_pass = sum(1 for r in rows if r.get("razor") == "PASS")
    print("L1 RAZORS: %d/14 PASS" % n_pass)
    # ---- L2: constructions at 2 and 1e6 ----
    l2 = {}
    for name, nt in (("parallel", net_parallel()),
                     ("void", net_void())):
        e = {}
        for box in (2, 10 ** 6):
            p, c = profile_at_box(nt, box)
            mm, ck = tuple_eval_check(nt, c)
            assert mm == 0, "X: eval mismatch %s B=%d" % (name, box)
            e[str(box)] = {"pocketed_cls":
                           p["n_pocketed_classes"],
                           "n_cells": p["n_cells"],
                           "eval": ck}
        l2[name] = e
        print("L2 %-9s pocketed@2=%d pocketed@1e6=%d"
              % (name, e["2"]["pocketed_cls"],
                 e["1000000"]["pocketed_cls"]))
    # ---- L3: k3 construction + corpus dissections ----
    l3c = {}
    nt = net_k3()
    for box in (2, 10 ** 6):
        p, c = profile_at_box(nt, box)
        mm, ck = tuple_eval_check(nt, c)
        assert mm == 0, "X: eval mismatch k3 B=%d" % box
        l3c[str(box)] = {"pocketed_cls": p["n_pocketed_classes"],
                         "n_cells": p["n_cells"], "eval": ck}
    print("L3 k3 construction: pocketed@2=%d pocketed@1e6=%d"
          % (l3c["2"]["pocketed_cls"],
             l3c["1000000"]["pocketed_cls"]))
    by_tag = {t: n for (a, t, ta, k, n) in arms}
    dissect = {}
    for tag in ("bump-k13-s4", "rnd-[2, 3, 8, 1]-s24"):
        rpnet = by_tag[tag]
        net_t = P4.to_p1_net(rpnet)
        old = P1.BOX; P1.BOX = 10 ** 6
        try:
            prof, cs = P4.pockets_and_profile(net_t)
            mm, ck = P4.eval_agreement(rpnet, net_t, cs)
        finally:
            P1.BOX = old
        assert mm == 0, "X: eval mismatch dissect %s" % tag
        # contacts computed at 1e6 via the dissection helper
        P1.BOX = 10 ** 6
        try:
            _, pockets = dissect_contacts(net_t, 10 ** 6)
        finally:
            P1.BOX = old
        dissect[tag] = {"pocketed_cls":
                        prof["n_pocketed_classes"],
                        "eval": ck, "pockets": pockets}
        for pk in pockets:
            print("L3 DISSECT %s class=%s comps=%d "
                  "cross_shared_pieces=%d min_d2=%s"
                  % (tag, pk["class"], pk["n_comps"],
                     pk["cross_shared_pieces"],
                     pk["min_sq_dist"][:12]))
    # ---- adjudication data ----
    w_l1 = n_pass == 14
    w_l2 = all(l2[n]["1000000"]["pocketed_cls"] > 0
               for n in l2)
    w_l3 = (l3c["1000000"]["pocketed_cls"] > 0
            and all(pk["cross_shared_pieces"] == 0
                    for t in dissect
                    for pk in dissect[t]["pockets"]))
    print("ADJUDICATION: L1=%s L2=%s L3=%s -> %s"
          % (w_l1, w_l2, w_l3,
             "W" if (w_l1 and w_l2 and w_l3) else "K"))
    out = {"fired": "2026-11-23", "probe": "H046-P7",
           "l1_razors": rows, "l1_pass": n_pass,
           "l2_constructions": l2, "l3_construction": l3c,
           "l3_dissections": dissect,
           "verdict": {"L1": w_l1, "L2": w_l2, "L3": w_l3,
                       "overall": (w_l1 and w_l2 and w_l3)}}
    with open(os.path.join(HERE, "h046p7-results.json"),
              "w") as f:
        json.dump(out, f, indent=1, sort_keys=True,
                  default=str)
    print("wrote results json; total %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
