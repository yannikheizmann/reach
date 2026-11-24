#!/usr/bin/env python3
"""B19 — independent recompute for the exp-019 audit.

FULLY independent of d3mach/probe_smoke/rp: fresh forward evaluators,
fresh KEY construction implemented from the README §1 spec, fresh
pool/net builders. Verifies, against the committed artifacts
(results.json of exp-019 + results.json of exp-017) and against
freshly computed quantities:

  B19.1  fresh key partition over all 3240 pool nets == the stored
         3161 classes (keys + member counts + member subsets)
  B19.2  every pool net == its canonical form on the INTEGER grid
         AND on the independent HALF-INTEGER grid (Z+1/2)^3 (the
         registered run used only the integer grid)
  B19.3  fresh signature partition == 3161 == fresh key partition
  B19.4  zero class == exactly the 40 same-primitive opposite-weight
         pairs (fresh derivation from the pool spec)
  B19.5  witness arithmetic by direct substitution (x3 = 100 foot,
         M2 = 100/99, x3 >= 100 forcing)
  B19.6  G1 net == the hand closed form f = relu(x1+w) - relu(x1-w),
         w = x2+x3, on both grids (validates the hand derivation
         the frozen G1 table was built on)
  B19.7  the 12 embedded nets: f_d3(x1,x2,0) == f_d2(x1,x2) on a
         fresh grid (embedding construction), AND the committed
         exp-019 readout tables == the registered exp-017 d=2
         tables (artifact vs artifact, no machinery imports)
  B19.8  collision pair: 125/125 integer-grid equal, differ at
         (-1/2, 0, 0)
  B19.9  run-output.txt claims vs results.json verdict fields

Deterministic, exact Fractions, no randomness.
"""

import json
import os
import sys
import time
from fractions import Fraction

F = Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
EXP19 = os.path.normpath(os.path.join(HERE, "..", "..",
                                      "experiments", "exp-019-d3-extension"))
EXP17 = os.path.normpath(os.path.join(HERE, "..", "..",
                                      "experiments", "exp-017-tropical-sizes-probe"))

FAILS = []
N_OK = 0


def check(name, cond):
    global N_OK
    if cond:
        N_OK += 1
    else:
        FAILS.append(name)
        print(f"FAIL {name}")


def sig(v):
    return v if v > 0 else F(0)


# ---- fresh evaluators --------------------------------------------------

def fwd_shallow(units, C, p):
    """units: [(a 3-tuple, beta, w)] -> sum w*sigma(a.p+beta) + C."""
    tot = F(C)
    for a, beta, w in units:
        tot += w * sig(sum(a[i] * p[i] for i in range(3)) + beta)
    return tot


def fwd2(W1, b1, W2, b2, outw, C, p):
    """Two-layer net forward, any input dim (list-of-lists, Fractions)."""
    d = len(p)
    h = []
    for i in range(len(W1)):
        u = sum(W1[i][k] * p[k] for k in range(d)) + b1[i]
        h.append(sig(u))
    z = []
    for j in range(len(W2)):
        z.append(sum(W2[j][i] * h[i] for i in range(len(h))) + b2[j])
    return sum(outw[j] * sig(z[j]) for j in range(len(z))) + C


# ---- fresh KEY construction (README §1 spec, independent code) ---------

def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def key_fresh(units, C):
    groups = {}
    for a, beta, w in units:
        if w == 0:
            continue
        lo = beta - 2 * sum(abs(F(x)) for x in a)
        hi = beta + 2 * sum(abs(F(x)) for x in a)
        if not (lo < 0 < hi):
            continue
        g = 0
        for x in a:
            g = _gcd(g, abs(int(x)))
        first = next(x for x in a if x != 0)
        s = 1 if first > 0 else -1
        ap = tuple(s * (int(x) // g) for x in a)
        lam = F(s * g)
        bp = F(beta) / lam
        J = w * abs(lam)
        groups[(ap, bp)] = groups.get((ap, bp), F(0)) + J
    functional = sorted((t, J) for t, J in groups.items() if J != 0)

    def resid(p):
        val = fwd_shallow(units, C, p)
        for (ap, bp), J in functional:
            val -= J * sig(sum(ap[i] * p[i] for i in range(3)) + bp)
        return val

    r0 = resid((F(0), F(0), F(0)))
    g3 = []
    for i in range(3):
        e = tuple(F(1) if j == i else F(0) for j in range(3))
        g3.append(resid(e) - r0)
    return (tuple(functional), tuple(g3), r0)


def canon_units_fresh(key):
    """Fresh canonical-form units + C from a KEY (README §1)."""
    functional, g, c = key
    units = [((t[0],), t[1], J) for (t, J) in functional]
    units = [((u[0][0]), u[1], u[2]) for u in units]
    C = c
    if any(x != 0 for x in g):
        bias = 2 * sum(abs(x) for x in g) + 1
        units.append((tuple(g), F(bias), F(1)))
        C = c - F(bias)
    units.sort(key=lambda u: (u[0], u[1], u[2]))
    return units, C


# ---- pool spec (README §1, redeclared) ----------------------------------

NORMS = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1),
         (0, 1, 1), (1, 1, 1), (1, -1, 0), (1, 0, -1), (0, 1, -1)]
UNITS = [(a, b, w) for a in NORMS for b in (0, 1) for w in (-2, -1, 1, 2)]
POOL = []
TAGS = []
for i, u in enumerate(UNITS):
    POOL.append([u])
    TAGS.append(f"u{i}")
for i in range(80):
    for j in range(i + 1, 80):
        POOL.append([UNITS[i], UNITS[j]])
        TAGS.append(f"u{i}+u{j}")

INT_GRID = [(F(i), F(j), F(k)) for i in range(-2, 3)
            for j in range(-2, 3) for k in range(-2, 3)]
HALF_GRID = [((2 * i + 1) * F(1, 2), (2 * j + 1) * F(1, 2),
              (2 * k + 1) * F(1, 2)) for i in range(-2, 2)
             for j in range(-2, 2) for k in range(-2, 2)]


def main():
    t0 = time.time()
    res19 = json.load(open(os.path.join(EXP19, "results", "results.json")))

    # ---------------- B19.1: fresh partition vs stored artifact --------
    print("[B19.1] fresh keys over 3240 nets")
    fresh_classes = {}
    for idx, units in enumerate(POOL):
        k = key_fresh(units, F(0))
        fresh_classes.setdefault(k, []).append(idx)
    stored = res19["pool"]
    check("B19.1 count", len(fresh_classes) == stored["n_key_classes"]
          == 3161)
    stored_cls = {}
    for c in stored["classes"]:
        fn = [((tuple(F(x) for x in t[0]), F(t[1])), F(t[2]))
              for t in json.loads(c["key"][0])]
        g = tuple(F(x) for x in c["key"][1])
        cc = F(c["key"][2])
        kk = (tuple(sorted(fn)), g, cc)
        stored_cls[kk] = c
    check("B19.1 key sets equal", set(fresh_classes) == set(stored_cls))
    ok_members = True
    for k, members in fresh_classes.items():
        c = stored_cls[k]
        if len(members) != c["n_members"]:
            ok_members = False
        if not set(c["members"]) <= {TAGS[i] for i in members}:
            ok_members = False
    check("B19.1 member counts + subsets", ok_members)

    # ---------------- B19.2: canonical equality on BOTH grids -----------
    print("[B19.2] canonical equality, both grids (3240 nets x 189 pts)")
    ok_i = ok_h = True
    for idx, units in enumerate(POOL):
        k = key_fresh(units, F(0))
        cu, C = canon_units_fresh(k)
        for p in INT_GRID:
            if fwd_shallow(units, F(0), p) != fwd_shallow(cu, C, p):
                ok_i = False
                break
        for p in HALF_GRID:
            if fwd_shallow(units, F(0), p) != fwd_shallow(cu, C, p):
                ok_h = False
                break
    check("B19.2 canonical == net, integer grid", ok_i)
    check("B19.2 canonical == net, half-integer grid (NEW evidence)",
          ok_h)

    # ---------------- B19.3: fresh signature partition -----------------
    print("[B19.3] fresh signatures (125-pt grid)")
    sig_classes = {}
    for idx, units in enumerate(POOL):
        s = tuple(fwd_shallow(units, F(0), p) for p in INT_GRID)
        sig_classes.setdefault(s, []).append(idx)
    check("B19.3 sig count == key count == 3161",
          len(sig_classes) == len(fresh_classes)
          == stored["n_signature_classes"])

    # ---------------- B19.4: zero class ---------------------------------
    exp_zero = set()
    for i in range(80):
        for j in range(i + 1, 80):
            (a1, b1, w1), (a2, b2, w2) = UNITS[i], UNITS[j]
            if a1 == a2 and b1 == b2 and w1 == -w2:
                exp_zero.add(f"u{i}+u{j}")
    got_zero = set()
    for k, members in fresh_classes.items():
        if len(k[0]) == 0 and k[1] == (F(0), F(0), F(0)) and k[2] == 0:
            got_zero |= {TAGS[i] for i in members}
    ok_z = got_zero == exp_zero and len(got_zero) == 40
    for t in got_zero:
        i, j = t.split("+")
        i, j = int(i[1:]), int(j[1:])
        if any(fwd_shallow(POOL[TAGS.index(t)], F(0), p) != 0
               for p in INT_GRID + HALF_GRID):
            ok_z = False
    check("B19.4 zero class == 40 predicted pairs, f == 0", ok_z)

    # ---------------- B19.5: witness by direct substitution ------------
    print("[B19.5] witness algebra")
    # x1 = x3 and x1 - (99/100) x3 = 1  =>  x3/100 = 1  =>  x3 = 100
    x3 = F(1) / (F(1) - F(99, 100))
    check("B19.5 foot x3 == 100", x3 == 100)
    check("B19.5 M2 == 100/99", F(100, 99) == max(
        [F(0), F(1), F(1) / F(99, 100)]))
    check("B19.5 M == 10198/99",
          F(2) + F(100) + F(100, 99) == F(10198, 99))
    # forcing: x1 <= x3 and x1 >= (99/100) x3 + 1 => (1/100) x3 >= 1
    # so C' has no point with |x| <= 298/99:
    check("B19.5 C' outside 2D-style box", F(100) > F(298, 99))

    # ---------------- B19.6: G1 vs hand closed form ---------------------
    print("[B19.6] G1 vs closed form")
    W1 = [[F(1), F(0), F(0)], [F(0), F(1), F(1)]]
    b1 = [F(0), F(0)]
    W2 = [[F(1), F(1)], [F(1), F(-1)]]
    b2 = [F(0), F(0)]
    outw = [F(1), F(-1)]
    ok_g1 = True
    for p in INT_GRID + HALF_GRID:
        r1 = sig(p[0])
        r2 = sig(p[1] + p[2])
        closed = sig(r1 + r2) - sig(r1 - r2)
        if fwd2(W1, b1, W2, b2, outw, F(0), list(p)) != closed:
            ok_g1 = False
    check("B19.6 G1 == relu(r1+r2)-relu(r1-r2) on 189 pts, "
          "r1=relu(x1), r2=relu(x2+x3)", ok_g1)

    # ---------------- B19.7: embedding + artifact-vs-artifact ----------
    print("[B19.7] embedded nets + artifact comparison")
    res17 = json.load(open(os.path.join(EXP17, "results", "results.json")))
    ok_emb = True
    for nu in ["0", "-1/2", "1", "2", "1/2", "-1"]:
        nuF = F(nu)
        W1_2 = [[F(1), F(0)], [F(0), F(1)]]
        W1_3 = [[F(1), F(0), F(0)], [F(0), F(1), F(0)]]
        W2m = [[F(1), F(-nuF)], [F(1), F(-nuF)], [F(0), F(1)]]
        b2m = [F(0), F(0), F(0)]
        ow = [F(1), F(-1), F(1)]
        for a in range(-2, 3):
            for b in range(-2, 3):
                p2 = [F(a), F(b)]
                f2 = fwd2(W1_2, [F(3), F(0)], W2m, b2m, ow, F(0), p2)
                f3 = fwd2(W1_3, [F(3), F(0)], W2m, b2m, ow, F(0),
                          [F(a), F(b), F(0)])
                if f2 != f3:
                    ok_emb = False
        # artifact vs artifact
        e19 = res19["partB"]["embedded"][f"nu={nu}"]
        e17 = res17["nets"][f"(1,3,{nu})"]
        if e19["M"] != e17["M"]:
            ok_emb = False
        gl17 = [int(x) for x in e17["glob"][:4]]
        if [int(x) for x in e19["glued"]] != gl17:
            ok_emb = False
        if e19["big"][0] != int(e17["glob"][5]) and \
           e19["big"][0] != int(e17["glob"][6]):
            ok_emb = False
        for s, vals in e17["per"].items():
            d2 = [int(x) for x in vals]
            d3v = e19["per"][s]
            if d2[0] != d3v[0] or d2[1] != d3v[1] or d2[2] != d3v[2] \
               or d2[3] != d3v[3] or d2[5] != d3v[4]:
                ok_emb = False
    check("B19.7 nu-embedding function + artifacts agree", ok_emb)

    ok_d = True
    DNETS = {
        "D1":  ((1, 1), [((1, -1), 0), ((1, 1), 0)], (0, 1)),
        "D1p": ((0, 0), [((1, -1), 0), ((1, 1), 0)], (0, 1)),
        "D2":  ((1, 1), [((1, -1), 2), ((1, 1), 0)], (0, 1)),
        "D3":  ((1, 1), [((1, -1), 0), ((2, -1), 0), ((1, 1), 0)],
                (0, 0, 1)),
        "D4":  ((3, 1), [((1, -1), -3), ((1, 1), 0)], (0, 1)),
        "D5":  ((1, 1), [((1, -1), 0), ((0, 0), 1)], (0, 1)),
    }
    for name, (bb1, rows, ow) in DNETS.items():
        W2m = [[F(r[0][0]), F(r[0][1])] for r in rows]
        b2m = [F(r[1]) for r in rows]
        o = [F(c) for c in ow]
        W1_2 = [[F(1), F(0)], [F(0), F(1)]]
        W1_3 = [[F(1), F(0), F(0)], [F(0), F(1), F(0)]]
        b1_2 = [F(bb1[0]), F(bb1[1])]
        for a in range(-2, 3):
            for b in range(-2, 3):
                f2 = fwd2(W1_2, b1_2, W2m, b2m, o, F(0), [F(a), F(b)])
                f3 = fwd2(W1_3, b1_2, W2m, b2m, o, F(0),
                          [F(a), F(b), F(0)])
                if f2 != f3:
                    ok_d = False
        e19 = res19["partB"]["embedded"][name]
        e17 = res17["nets"][name]
        if e19["M"] != e17["M"]:
            ok_d = False
        gl17 = [int(x) for x in e17["glob"][:4]]
        if [int(x) for x in e19["glued"]] != gl17:
            ok_d = False
        if e19["big"][0] != int(e17["glob"][6]):
            ok_d = False
        for s, vals in e17["per"].items():
            d2 = [int(x) for x in vals]
            d3v = e19["per"][s]
            if d2[0] != d3v[0] or d2[1] != d3v[1] or d2[2] != d3v[2] \
               or d2[3] != d3v[3] or d2[5] != d3v[4]:
                ok_d = False
    check("B19.7 D-embedding function + artifacts agree", ok_d)

    # ---------------- B19.8: collision pair -----------------------------
    f1u = [((2, 0, 0), 1, F(1))]
    f2u = [((1, 0, 0), 1, F(1)), ((1, 0, 0), 0, F(1))]
    ok_c = all(fwd_shallow(f1u, F(0), p) == fwd_shallow(f2u, F(0), p)
               for p in INT_GRID)
    off = (F(-1, 2), F(0), F(0))
    ok_c = ok_c and fwd_shallow(f1u, F(0), off) == 0 \
        and fwd_shallow(f2u, F(0), off) == F(1, 2)
    check("B19.8 collision pair grid-equal, off-grid differ", ok_c)

    # ---------------- B19.9: outputs vs results.json --------------------
    runout = open(os.path.join(EXP19, "run-output.txt")).read()
    ok_r = ("RUN PASS: 79 checks, 0 fails" in runout
            and res19["run"]["n_fails"] == 0
            and res19["run"]["n_checks"] == 79
            and all(res19["verdicts"].values()))
    check("B19.9 run claims consistent", ok_r)

    print()
    if FAILS:
        print(f"B19 FAIL: {len(FAILS)} checks failed ({N_OK} passed)")
        sys.exit(1)
    print(f"B19 ALL_PASS: {N_OK} checks, 0 fails "
          f"({time.time() - t0:.1f}s)")


if __name__ == "__main__":
    main()
