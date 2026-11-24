# M007 side-free probe 46 — REGISTERED (the (lambda45) unit:
# THE MULTI-ENTRY REDUCTION at the row-riding stratum)
#
# Registration: math/notes/M007-probe46-design-draft.md
# (commit 392aa2a) — the predictions are the draft's SS6
# tables, PRE-REGISTERED before this engine was written. The
# pass-2 assist (44/44, exact Fractions) is the second hand
# per the binding discipline (the launch
# ses_e0d9005bcffevPrH8vVTOeKuFM completed silently; no
# retry; the assist IS the fallback).
#
# Conventions RELOADED from the probe-38 engine verbatim:
# forms as 4-tuples (const, c1, c2, c3); sigmaA = sa*A_t,
# sigmaB = sb*B_t with A_t = A0 + t*A1; rows (r0, r1) with
# r_j(t) = r0 + t*r1 >= 0 (only the CONSTANT component
# shifts); BOX = [-2,2]^3 walls; TS = (-1/2,-1/4,0,1/4,1/2);
# s(t) = max over the region of min(sigmaA_t, sigmaB_t),
# None when the region is empty; s_cand = VR-1 (region
# vertices + balance points), s_k4 = the direct R^4 epigraph
# enumeration, None on empty.
#
# Parts and CHECK COUNT (static audit, recounted from the
# code below BEFORE the run):
#   P46-0: s(0) == 0 for MD1-MD6                      =  6
#   P46-A: the six tables via s_cand at the 5 grid t
#          (the None entries included)                = 30
#   P46-B: the dual s_k4 == s_cand (None == None)     = 30
#   P46-C: the law/closed-form faces                  = 20
#     (i)   MD1: the second row == 2x the first; the
#           table == the frozen D15 registry            (2)
#     (ii)  MD2: the rho-normalization (1, 3/2); sum+
#           == -1/2 on the piece; sum- == 0; the up
#           closed form -t/2+3t^2/2 (2); the down t^2
#           (2)                                        (7)
#     (iii) MD3: sigmaB_t == 0 on the region plane      (1)
#     (iv)  MD4: the crossed arithmetic; the X-zone
#           containment; the up closed form t^2 (2)      (4)
#     (v)   MD5: the sliver law sigmaX1 + kc == 1; the
#           up closed form t (2); the down emptiness     (4)
#     (vi)  MD6: the form identity sigmaX_t == w - t;
#           sigmaX_t == 0 on the moving wall            (2)
#   P46-D: the census classifications                 =  4
#   P46-E: the cone-consistency bindrates             =  4
#   TOTAL                                              = 94
#
# FAILURE HANDLING: any FAIL -> preserve the output
# verbatim (-runN-FAILED / -runN-CRASH), diagnose, correct
# with a dated (p46-k) note, re-run; never edit a
# prediction silently.

import itertools
import time
from fractions import Fraction as F

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))
BOX = ((F(2), F(1), F(0), F(0)), (F(2), F(-1), F(0), F(0)),
       (F(2), F(0), F(1), F(0)), (F(2), F(0), F(-1), F(0)),
       (F(2), F(0), F(0), F(1)), (F(2), F(0), F(0), F(-1)))
Z = (F(0), F(0), F(0))
ONE = F(1)

# the frozen D15 table (the registered probe-38 record —
# MD1's verbatim citation)
FROZEN_D15 = (F(1, 4), F(1, 16), F(0), F(1, 16), F(1, 4))

# the D15/D17 sigma-structure pieces (the registered jets)
A_D15 = ((F(0), Z[0], Z[0], ONE), (F(-1), Z[0], Z[0], F(-1)), F(-1))
B_D15 = ((F(0), ONE, Z[0], Z[0]), (F(-1), F(-1), Z[0], Z[0]), F(-1))
B_D17 = ((F(0), ONE, Z[0], Z[0]), (F(-1), Z[0], Z[0], Z[0]), F(-1))


# ---------- exact linear algebra (probe-38 verbatim) ----------
def det(m):
    n = len(m)
    if n == 1:
        return m[0][0]
    s = F(0)
    for j in range(n):
        if m[0][j] == 0:
            continue
        s += m[0][j] * F(-1) ** j * det([r[:j] + r[j + 1:] for r in m[1:]])
    return s


def solve(m, rhs):
    d = det(m)
    if d == 0:
        return None
    out = []
    for i in range(len(m)):
        mi = [list(r) for r in m]
        for r in range(len(m)):
            mi[r][i] = rhs[r]
        out.append(det(mi) / d)
    return tuple(out)


def ev(f, x):
    return f[0] + sum(c * xi for c, xi in zip(f[1:], x))


# ---------- the six families (the draft SS6 registrations) ----------
FAMS = {
    # MD1: same motion, the verbatim (D15 sigma + the doubled row)
    "MD1": dict(
        A0=A_D15[0], A1=A_D15[1], sa=A_D15[2],
        B0=B_D15[0], B1=B_D15[1], sb=B_D15[2],
        rows=(((F(0), ONE, Z[0], Z[0]), F(-1)),
              ((F(0), F(2), Z[0], Z[0]), F(-2))),
        table=(F(1, 4), F(1, 16), F(0), F(1, 16), F(1, 4))),
    # MD2: the switch (rho = (1, 3/2): j' binds up, j binds down)
    "MD2": dict(
        A0=A_D15[0], A1=A_D15[1], sa=A_D15[2],
        B0=B_D15[0], B1=B_D15[1], sb=B_D15[2],
        rows=(((F(0), ONE, Z[0], Z[0]), F(-1)),
              ((F(0), F(2), Z[0], Z[0]), F(-3))),
        table=(F(1, 4), F(1, 16), F(0), F(-1, 32), F(1, 8))),
    # MD3: the tied pair (D17 sigma; the region = the moving plane)
    "MD3": dict(
        A0=A_D15[0], A1=A_D15[1], sa=A_D15[2],
        B0=B_D17[0], B1=B_D17[1], sb=B_D17[2],
        rows=(((F(0), ONE, Z[0], Z[0]), F(-1)),
              ((F(0), F(-1), Z[0], Z[0]), F(1))),
        table=(F(0),) * 5),
    # MD4: the crossed pair (up: the wide sliver, D15 verbatim;
    #      down: the region empty)
    "MD4": dict(
        A0=A_D15[0], A1=A_D15[1], sa=A_D15[2],
        B0=B_D15[0], B1=B_D15[1], sb=B_D15[2],
        rows=(((F(0), ONE, Z[0], Z[0]), F(-1)),
              ((F(0), F(-1), Z[0], Z[0]), F(2))),
        table=(None, None, F(0), F(1, 16), F(1, 4))),
    # MD5: the inverted sliver (the film on the frozen facet face,
    #      the max at the moving face; S+ = sigmaX1 + kc = 1)
    "MD5": dict(
        A0=(F(2), F(-1), Z[0], Z[0]), A1=(F(0), Z[0], Z[0], Z[0]), sa=ONE,
        B0=(F(0), Z[0], Z[0], ONE), B1=(F(0), Z[0], Z[0], Z[0]), sb=ONE,
        rows=(((F(-2), ONE, Z[0], Z[0]), F(1)),),
        table=(None, None, F(0), F(1, 4), F(1, 2))),
    # MD6: the matched sliver (sigmaX_t = w - t: the all-orders match)
    "MD6": dict(
        A0=(F(2), F(-1), Z[0], Z[0]), A1=(F(-1), Z[0], Z[0], Z[0]), sa=ONE,
        B0=(F(0), Z[0], Z[0], ONE), B1=(F(0), Z[0], Z[0], Z[0]), sb=ONE,
        rows=(((F(-2), ONE, Z[0], Z[0]), F(1)),),
        table=(None, None, F(0), F(0), F(0))),
}


# ---------- the engine (probe-38 conventions + the None path) ----------
def planes_at(name, t):
    fam = FAMS[name]
    out = list(BOX)
    for r0, r1 in fam["rows"]:
        out.append((r0[0] + t * r1, r0[1], r0[2], r0[3]))
    return out


def sA_sB(name, t, x):
    fam = FAMS[name]
    a = ev(tuple(fam["A0"][i] + t * fam["A1"][i] for i in range(4)), x)
    b = ev(tuple(fam["B0"][i] + t * fam["B1"][i] for i in range(4)), x)
    return fam["sa"] * a, fam["sb"] * b


def verts3(name, t):
    cons = planes_at(name, t)
    out = set()
    for trio in itertools.combinations(range(len(cons)), 3):
        m = [[cons[i][1], cons[i][2], cons[i][3]] for i in trio]
        rhs = [-cons[i][0] for i in trio]
        x = solve(m, rhs)
        if x is not None and all(ev(f, x) >= 0 for f in cons):
            out.add(x)
    return sorted(out)


def s_cand(name, t):
    # VR-1: region vertices UNION balance points; None on empty
    fam = FAMS[name]
    cons = planes_at(name, t)
    vals = [min(sA_sB(name, t, x)) for x in verts3(name, t)]
    bal = tuple(fam["sa"] * (fam["A0"][i] + t * fam["A1"][i])
                - fam["sb"] * (fam["B0"][i] + t * fam["B1"][i])
                for i in range(4))
    for pair in itertools.combinations(range(len(cons)), 2):
        m = ([[bal[1], bal[2], bal[3]]]
             + [[cons[p][1], cons[p][2], cons[p][3]] for p in pair])
        x = solve(m, [-bal[0], -cons[pair[0]][0], -cons[pair[1]][0]])
        if x is not None and all(ev(f, x) >= 0 for f in cons):
            vals.append(min(sA_sB(name, t, x)))
    return max(vals) if vals else None


def s_k4(name, t):
    # the direct R^4 epigraph enumeration; None on empty
    fam = FAMS[name]
    cons4 = [(f[0], f[1], f[2], f[3], Z[0]) for f in planes_at(name, t)]
    ac = tuple(fam["sa"] * (fam["A0"][i] + t * fam["A1"][i])
               for i in range(4))
    bc = tuple(fam["sb"] * (fam["B0"][i] + t * fam["B1"][i])
               for i in range(4))
    cons4.append((ac[0], ac[1], ac[2], ac[3], F(-1)))
    cons4.append((bc[0], bc[1], bc[2], bc[3], F(-1)))
    best = None
    for quad in itertools.combinations(range(len(cons4)), 4):
        m = [[cons4[i][1], cons4[i][2], cons4[i][3], cons4[i][4]]
             for i in quad]
        z = solve(m, [-cons4[i][0] for i in quad])
        if z is not None and all(ev(f, z) >= 0 for f in cons4):
            if best is None or z[3] > best:
                best = z[3]
    return best


# ---------- the check harness (the probe-45 convention) ----------
RESULTS = []


def check(name, got, want):
    ok = got == want
    RESULTS.append((name, ok))
    print(("PASS " if ok else "FAIL ") + name
          + " got=" + str(got) + " want=" + str(want))
    return ok


PIECE_PTS = ((F(0), F(-1), F(-1)), (F(0), F(1), F(-2)), (F(0), F(-2), F(-1)))


def main():
    t0 = time.time()
    fails = 0

    # ---- P46-0: s(0) = 0 (6)
    print("--- P46-0: s(0) == 0 for MD1-MD6")
    for name in FAMS:
        fails += not check("P0 %s s(0) == 0" % name,
                           s_cand(name, F(0)), F(0))

    # ---- P46-A: the six tables via VR-1 (30)
    print("--- P46-A: the six tables via s_cand (None included)")
    for name in FAMS:
        tab = FAMS[name]["table"]
        for i, t in enumerate(TS):
            fails += not check("PA %s t=%s" % (name, t),
                               s_cand(name, t), tab[i])

    # ---- P46-B: the dual s_k4 == s_cand (30)
    print("--- P46-B: s_k4 == s_cand (the dual)")
    for name in FAMS:
        for i, t in enumerate(TS):
            fails += not check("PB %s t=%s" % (name, t),
                               s_k4(name, t), s_cand(name, t))

    # ---- P46-C: the law/closed-form faces (20)
    print("--- P46-C: the law and closed-form faces")

    # (i) MD1 (2)
    r0a, r1a = FAMS["MD1"]["rows"][0]
    r0b, r1b = FAMS["MD1"]["rows"][1]
    fails += not check("PC MD1 second row == 2x first",
                       (tuple(r0b), r1b),
                       (tuple(F(2) * c for c in r0a), F(2) * r1a))
    fails += not check("PC MD1 table == frozen D15",
                       FAMS["MD1"]["table"], FROZEN_D15)

    # (ii) MD2 (7)
    r0j, r1j = FAMS["MD2"]["rows"][0]
    r0k, r1k = FAMS["MD2"]["rows"][1]
    lam = F(2)  # r0k == 2*r0j: the same-side proportionality
    rho_j, rho_k = -r1j, -r1k / lam
    fails += not check("PC MD2 rho-normalization (1, 3/2)",
                       (rho_j, rho_k), (F(1), F(3, 2)))
    # sigmaB1 = sb*B1; sum(s) = sigmaB1(p) - k*rho^s on the piece
    sb1 = tuple(FAMS["MD2"]["sb"] * c for c in FAMS["MD2"]["B1"])
    k = F(1)  # sigmaB0 = -x1 = -k*r0j
    sup_vals = tuple(ev(sb1, p) - k * rho_k for p in PIECE_PTS)
    fails += not check("PC MD2 sum+ == -1/2 on the piece",
                       sup_vals, (F(-1, 2),) * 3)
    sdn_vals = tuple(ev(sb1, p) - k * rho_j for p in PIECE_PTS)
    fails += not check("PC MD2 sum- == 0 on the piece",
                       sdn_vals, (F(0),) * 3)
    for t in (F(1, 4), F(1, 2)):
        closed = -t / 2 + 3 * t * t / 2
        i = TS.index(t)
        fails += not check("PC MD2 up closed -t/2+3t^2/2 t=%s" % t,
                           (closed, s_cand("MD2", t)),
                           (FAMS["MD2"]["table"][i],) * 2)
    for t in (F(-1, 2), F(-1, 4)):
        closed = t * t
        i = TS.index(t)
        fails += not check("PC MD2 down closed t^2 t=%s" % t,
                           (closed, s_cand("MD2", t)),
                           (FAMS["MD2"]["table"][i],) * 2)

    # (iii) MD3 (1)
    fam3 = FAMS["MD3"]
    vals3 = []
    for t in TS:
        sB = tuple(fam3["sb"] * (fam3["B0"][i] + t * fam3["B1"][i])
                   for i in range(4))
        for x2 in (F(-2), F(0), F(2)):
            for x3 in (F(-2), F(0), F(2)):
                vals3.append(ev(sB, (t, x2, x3)))
    fails += not check("PC MD3 sigmaB_t == 0 on the region plane",
                       set(vals3), {F(0)})

    # (iv) MD4 (4)
    fails += not check("PC MD4 crossed: 2t < t for t < 0",
                       all(2 * t < t for t in TS if t < 0), True)
    fails += not check(
        "PC MD4 X-zone within the top row: t/(1-t) <= 2t (up)",
        all(t / (1 - t) <= 2 * t for t in TS if t > 0), True)
    for t in (F(1, 4), F(1, 2)):
        closed = t * t
        i = TS.index(t)
        fails += not check("PC MD4 up closed t^2 t=%s" % t,
                           (closed, s_cand("MD4", t)),
                           (FAMS["MD4"]["table"][i],) * 2)

    # (v) MD5 (4)
    fam5 = FAMS["MD5"]
    # k: sigmaA0 = 2 - x1 == -1 * r0j (r0j = x1 - 2); c = r1j = 1
    k5 = F(1)
    c5 = FAMS["MD5"]["rows"][0][1]
    sx1_5 = tuple(fam5["sa"] * c for c in fam5["A1"])
    film_pt = (F(2), F(0), F(1))
    fails += not check("PC MD5 sliver law sigmaX1 + kc == 1",
                       ev(sx1_5, film_pt) + k5 * c5, F(1))
    for t in (F(1, 4), F(1, 2)):
        closed = t
        i = TS.index(t)
        fails += not check("PC MD5 up closed t t=%s" % t,
                           (closed, s_cand("MD5", t)),
                           (FAMS["MD5"]["table"][i],) * 2)
    fails += not check("PC MD5 down emptiness: 2 - t > 2",
                       all(2 - t > 2 for t in TS if t < 0), True)

    # (vi) MD6 (2)
    fam6 = FAMS["MD6"]
    fails += not check(
        "PC MD6 form identity sigmaX_t == w - t",
        tuple(fam6["sa"] * (fam6["A0"][i] + F(1, 4) * fam6["A1"][i])
              for i in range(4)),
        (F(2) - F(1, 4), F(-1), F(0), F(0)))
    wall_vals = []
    for t in (F(1, 4), F(1, 2)):
        sX = tuple(fam6["sa"] * (fam6["A0"][i] + t * fam6["A1"][i])
                   for i in range(4))
        for x2 in (F(-2), F(0), F(2)):
            for x3 in (F(-2), F(0), F(2)):
                wall_vals.append(ev(sX, (2 - t, x2, x3)))
    fails += not check("PC MD6 sigmaX_t == 0 on the moving wall",
                       set(wall_vals), {F(0)})

    # ---- P46-D: the census classifications (4)
    print("--- P46-D: the census classifications")
    # MD2: same-side proportional + the per-side binding
    bind = tuple(max(t, F(3, 2) * t) for t in TS)
    want_bind = tuple(F(3, 2) * t if t > 0 else t for t in TS)
    fails += not check("PC-D MD2 proportional + per-side binding",
                       (tuple(r0k) == tuple(F(2) * c for c in r0j),
                        bind),
                       (True, want_bind))
    # MD3: the tied pair (opposite-side, equal normalized speeds)
    r0m, r1m = FAMS["MD3"]["rows"][0]
    r0n, r1n = FAMS["MD3"]["rows"][1]
    fails += not check("PC-D MD3 tied (r0n == -r0m, r1n == -r1m)",
                       (tuple(r0n), r1n),
                       (tuple(-c for c in r0m), -r1m))
    # MD4: the crossed pair (opposite-side, speeds (1, 2): not tied)
    r0p, r1p = FAMS["MD4"]["rows"][0]
    r0q, r1q = FAMS["MD4"]["rows"][1]
    fails += not check("PC-D MD4 crossed (r0q == -r0p, r1q == 2)",
                       (tuple(r0q) == tuple(-c for c in r0p), r1q),
                       (True, F(2)))
    # MD5/MD6: the coincident box-wall row (r0 == -(2,-1,0,0))
    fails += not check(
        "PC-D MD5/MD6 coincident (r0 == -the box wall form)",
        (tuple(FAMS["MD5"]["rows"][0][0]),
         tuple(FAMS["MD6"]["rows"][0][0])),
        ((F(-2), F(1), F(0), F(0)),) * 2)

    # ---- P46-E: the cone-consistency bindrates (4)
    print("--- P46-E: the cone bindrates at the film relint")
    # MD2: rate = sigmaB1|piece + (d sigmaB0/dx1)*v1, at the
    # binding cone edge v1 = rho^s; sigmaB0 = -x1: coefficient -1
    coefB = FAMS["MD2"]["sb"] * FAMS["MD2"]["B0"][1]
    rate_up = ev(sb1, PIECE_PTS[0]) + coefB * rho_k
    fails += not check("PE MD2 up bindrate == S+ == -1/2",
                       rate_up, F(-1, 2))
    rate_dn = ev(sb1, PIECE_PTS[0]) + coefB * rho_j
    fails += not check("PE MD2 down bindrate == S- == 0",
                       rate_dn, F(0))
    # MD5: the cone v_w in [0, c]; rate = sigmaX1 + k*v_w;
    # max at v_w = c
    fails += not check("PE MD5 up bindrate == S+ == 1",
                       ev(sx1_5, film_pt) + k5 * c5, F(1))
    # MD6: rate = sigmaX1 + k*v_w with sigmaX1 = -1: max = 0
    sx1_6 = tuple(fam6["sa"] * c for c in fam6["A1"])
    fails += not check("PE MD6 up bindrate == S+ == 0",
                       ev(sx1_6, film_pt) + F(1) * c5, F(0))

    total = len(RESULTS)
    assert total == 94, \
        "COUNT CONTRACT VIOLATION: ran %d, expected 94" % total
    print("count contract: 94 == 94 OK")
    print("runtime: %.2f s" % (time.time() - t0))
    print("VERDICT: " + ("ALL PASS" if fails == 0
                         else "%d FAIL" % fails))
    return fails


if __name__ == "__main__":
    import sys
    sys.exit(1 if main() else 0)
