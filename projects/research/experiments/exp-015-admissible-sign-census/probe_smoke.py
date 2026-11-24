#!/usr/bin/env python3
"""exp-015 PRE-REGISTRATION SMOKE PROBE.

Decisive mechanism checks for the admissible-sign census design, run
BEFORE the README pre-registration is frozen. Per programme discipline
(exp-012/014 precedent) any design error caught here is recorded as a
pre-run erratum in the README. Exact Fractions; CPU-only.

Checked here (hand-predicted):
  W1  wall member (w=1, delta=-2, nu=1) has dim-1 (1,·) parents, raw DADD
      4 level-1 k2-states but only 2 FD-reached ones; the (1,1)-parent
      joint ((1,1),(0,0,1)) exists with dim 1 (u1 vanishes ON the parent).
  W2  interior (1,-3,1): (1,·) parents absent, raw 2 states.
  W3  tilted corner wall (1,4,1): ((1,1),(0,0,1)) has dim 0 (corner point
      (-2,2)); raw states 2. Interior C_IIb (1,5,1): the joint is absent.
  W4  C_IIa edge wall (1,2,1): (0,·) parents dim 1, raw 4 states;
      interior (1,3,1): (0,·) absent.
  M1  mixed wall/interior same-class pair: FULL-level (Prop 2' literal,
      all joints) transport set is EMPTY; FD-level (restricted to FD
      parents/joints) set is exactly {eps=0 x pi2 in {id,(12)}}: the
      certificate-vs-criterion separation.
  M2  complement pair (1,-3,1)->(1,-3,-1): exactly eps2=(1,1,0) with
      pi2 in {id,(12)} at BOTH levels.
  M3  C_III^0 self-automorphisms (wall member and interior member):
      8 transports = dupe eps2-flips {(0,0,0),(1,0,0),(0,1,0),(1,1,0)}
      x pi2 in {id,(12)} at FULL level.
  M4  C_I self: 2 (identity + row-swap), eps1 always (0,0).
  E1  micro-net eps1 boundary (all [2,2,2,1]): U(unread)=4, R(live dupe
      readers)=2, ID(inert+output-dead)=2, IL(inert+output-live)=1,
      C(u1==0 constant)=4, X(live reader, output-dead)=1.
  E2  origin (w=0, delta=0): nu!=0: 4 self-transports (eps1 in
      {(0,0),(1,0)} x pi2-swap); nu=0: 16 (x4 dupe eps2-flips);
      origin nu+ <-> nu- complement: 2.
  E3  axis delta!=0: no eps1 anywhere (forced bit); self = 2;
      axis silent side (0,-1,1) is TABLE-IDENTICAL to interior C_III
      member (1,-3,1): transport 2 at FULL level; the axis C_IIa member
      (0,1,1) transports to GRID C_IIa interior (1,3,1) at FD level (2)
      but NOT at FULL level (0) -- the second separation instance.
  E4  epsilon1 with a 1 in it appears NOWHERE among the 14 stratum
      representatives' pairwise transports at either level.
"""

import importlib.util
import itertools
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
EXP7 = os.path.normpath(os.path.join(HERE, "..", "exp-007-deep-frontier"))

spec7 = importlib.util.spec_from_file_location("run_exp007", os.path.join(EXP7, "run_exp007.py"))
e7 = importlib.util.module_from_spec(spec7)
spec7.loader.exec_module(e7)

rp = e7.e4.rp
deep_path_data = e7.deep_path_data
deep_fd_k2 = e7.deep_full_dim_level2_states


def net_wnu(w, delta, nu):
    w, delta, nu = F(w), F(delta), F(nu)
    return rp.Net([2, 2, 3, 1], [
        ([[w, F(0)], [F(0), F(1)]], [delta, F(0)]),
        ([[F(1), F(-nu)], [F(1), F(-nu)], [F(0), F(1)]], [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def micro_net(W1, W2, b2, outw):
    return rp.Net([2, 2, 2, 1], [
        ([[F(x) for x in r] for r in W1], [F(0), F(0)]),
        ([[F(x) for x in r] for r in W2], [F(x) for x in b2]),
        ([[F(x) for x in outw]], [F(0)]),
    ])


def all_bits(n):
    return list(itertools.product((0, 1), repeat=n))


def xorb(e, s):
    return tuple(a ^ b for a, b in zip(e, s))


def perm(p, s):
    return tuple(s[j] for j in p)


def structure(net):
    pd = deep_path_data(net)
    n1, n2 = net.sizes[1], net.sizes[2]
    dims1 = {s: pd["dims1"][s] for s in all_bits(n1)}
    paths = {}
    for (s, t), v in pd["paths"].items():
        paths[(s, t)] = v["dim"]
    fd = {(s, t) for (s, t) in paths if dims1[s] == 2 and paths[(s, t)] == 2}
    terms = {(s, t): pd["paths"][(s, t)]["term"] for (s, t) in fd}
    raw = len(set(pd["levels"][0]["trans"].values()))
    fdk2 = len(deep_fd_k2(pd))
    return {"n1": n1, "n2": n2, "dims1": dims1, "paths": paths, "fd": fd,
            "terms": terms, "raw": raw, "fdk2": fdk2}


def transports(A, B, level):
    """All (eps1, eps2, pi1, pi2) transporting A -> B at the given level.

    level 'full': Prop 2' LITERAL conditions -- T1 on ALL level-1
    patterns, T2 on ALL joints (absence = None), T3 terminals on FD
    paths.
    level 'fd':  the FD-restricted certificate -- T1 on FD parents only,
    T2 restricted to FD joints (image set equality), T3 as before.
    """
    n1, n2 = A["n1"], A["n2"]
    fda = {s for s in all_bits(n1) if A["dims1"][s] == 2}
    fdb = {s for s in all_bits(n1) if B["dims1"][s] == 2}
    out = []
    for e1 in all_bits(n1):
        for p1 in itertools.permutations(range(n1)):
            if level == "full":
                if any(A["dims1"][s] != B["dims1"][perm(p1, xorb(e1, s))]
                       for s in all_bits(n1)):
                    continue
            else:
                if {perm(p1, xorb(e1, s)) for s in fda} != fdb:
                    continue
            for e2 in all_bits(n2):
                for p2 in itertools.permutations(range(n2)):
                    if level == "full":
                        if not all(A["paths"].get((s, t)) ==
                                   B["paths"].get((perm(p1, xorb(e1, s)),
                                                  perm(p2, xorb(e2, t))))
                                   for s in all_bits(n1) for t in all_bits(n2)):
                            continue
                    else:
                        img = {(perm(p1, xorb(e1, s)), perm(p2, xorb(e2, t)))
                               for (s, t) in A["fd"]}
                        if img != B["fd"]:
                            continue
                    if all(A["terms"][k] == B["terms"][
                            (perm(p1, xorb(e1, k[0])), perm(p2, xorb(e2, k[1])))]
                           for k in A["fd"]):
                        out.append((e1, e2, p1, p2))
    return out


def main():
    n_ok = n_miss = 0

    def check(name, predicted, observed):
        nonlocal n_ok, n_miss
        ok = predicted == observed
        n_ok, n_miss = n_ok + ok, n_miss + (not ok)
        print(("OK   " if ok else "MISS ") + name + ": predicted=" +
              str(predicted) + " observed=" + str(observed))

    def check_set(name, predicted, observed):
        check(name, sorted(map(str, predicted)), sorted(map(str, observed)))

    # ---- W: wall structure ------------------------------------------
    wA = structure(net_wnu(1, -2, 1))
    wB = structure(net_wnu(1, -3, 1))
    check("W1 wall dims1", {(1, 1): 1, (1, 0): 1, (0, 1): 2, (0, 0): 2}, wA["dims1"])
    check("W1 wall raw k2-states", 4, wA["raw"])
    check("W1 wall FD k2-states", 2, wA["fdk2"])
    check("W1 wall joint ((1,1),(0,0,1)) dim", 1, wA["paths"].get(((1, 1), (0, 0, 1))))
    check("W2 interior dims1", {(1, 1): None, (1, 0): None, (0, 1): 2, (0, 0): 2},
          wB["dims1"])
    check("W2 interior raw k2-states", 2, wB["raw"])
    tA = structure(net_wnu(1, 4, 1))
    tB = structure(net_wnu(1, 5, 1))
    check("W3 tilted corner joint dim", 0, tA["paths"].get(((1, 1), (0, 0, 1))))
    check("W3 tilted raw states", 2, tA["raw"])
    check("W3 interior C_IIb corner joint absent", None,
          tB["paths"].get(((1, 1), (0, 0, 1))))
    eA = structure(net_wnu(1, 2, 1))
    eB = structure(net_wnu(1, 3, 1))
    check("W4 C_IIa-edge (0,1) parent dim", 1, eA["dims1"][(0, 1)])
    check("W4 C_IIa-edge raw states", 4, eA["raw"])
    check("W4 C_IIa-int (0,1) parent dim", None, eB["dims1"][(0, 1)])

    # ---- M: the separation + complement + automorphisms --------------
    adm_mixed_full = transports(wA, wB, "full")
    adm_mixed_fd = transports(wA, wB, "fd")
    check("M1 mixed full-level count", 0, len(adm_mixed_full))
    check_set("M1 mixed fd-level set",
              [((0, 0), (0, 0, 0), (0, 1), (0, 1, 2)),
               ((0, 0), (0, 0, 0), (0, 1), (1, 0, 2))],
              adm_mixed_fd)

    cIII = structure(net_wnu(1, -3, 1))
    cIIIp = structure(net_wnu(1, -3, -1))
    adm_comp_full = transports(cIII, cIIIp, "full")
    adm_comp_fd = transports(cIII, cIIIp, "fd")
    check("M2 complement full count", 2, len(adm_comp_full))
    check("M2 complement fd count", 2, len(adm_comp_fd))
    check("M2 complement eps2 all (1,1,0)",
          True, all(a[1] == (1, 1, 0) for a in adm_comp_full))

    for name, pt in (("wall", structure(net_wnu(1, -2, 0))),
                     ("interior", structure(net_wnu(1, -3, 0)))):
        adm = transports(pt, pt, "full")
        check("M3 C_III^0 %s self count" % name, 8, len(adm))
        check("M3 C_III^0 %s eps2 set" % name,
              sorted({(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0)}),
              sorted({a[1] for a in adm}))
        check("M3 C_III^0 %s eps1 all zero" % name,
              True, all(a[0] == (0, 0) for a in adm))
        check("M3 C_III^0 %s pi2 set" % name,
              sorted({(0, 1, 2), (1, 0, 2)}), sorted({a[3] for a in adm}))

    cI = structure(net_wnu(1, 0, 1))
    adm = transports(cI, cI, "full")
    check_set("M4 C_I self set",
              [((0, 0), (0, 0, 0), (0, 1), (0, 1, 2)),
               ((0, 0), (0, 0, 0), (0, 1), (1, 0, 2))], adm)

    # ---- E1: micro-net eps1 boundary --------------------------------
    mU = structure(micro_net([[1, 0], [0, 1]], [[0, 1], [0, 1]], [0, 0], [1, 1]))
    mR = structure(micro_net([[1, 0], [0, 1]], [[1, 0], [1, 0]], [0, 0], [1, -1]))
    mID = structure(micro_net([[1, 0], [0, 1]], [[1, 0], [0, 1]], [5, 0], [0, 1]))
    mIL = structure(micro_net([[1, 0], [0, 1]], [[1, 0], [0, 1]], [5, 0], [1, 1]))
    mC = structure(micro_net([[0, 0], [0, 1]], [[1, 1], [0, 1]], [0, 0], [1, 1]))
    mX = structure(micro_net([[1, 0], [0, 1]], [[1, 0], [0, 1]], [0, 0], [0, 1]))
    for name, st, pred in (("U", mU, 4), ("R", mR, 2), ("ID", mID, 2),
                           ("IL", mIL, 1), ("C", mC, 4), ("X", mX, 1)):
        for level in ("fd", "full"):
            adm = transports(st, st, level)
            check("E1 micro %s self (%s)" % (name, level), pred, len(adm))
    check("E1 micro U eps1 admits (1,0)",
          True, any(a[0] == (1, 0) for a in transports(mU, mU, "full")))
    check("E1 micro ID eps1 admits (1,0)",
          True, any(a[0] == (1, 0) for a in transports(mID, mID, "full")))
    check("E1 micro C eps1 admits (1,0)",
          True, any(a[0] == (1, 0) for a in transports(mC, mC, "full")))
    check("E1 micro R/IL/X eps1 all zero",
          True, all(a[0] == (0, 0) for st in (mR, mIL, mX)
                    for a in transports(st, st, "full")))

    # ---- E2: origin ---------------------------------------------------
    oP = structure(net_wnu(0, 0, 1))
    o0 = structure(net_wnu(0, 0, 0))
    oM = structure(net_wnu(0, 0, -1))
    check("E2 origin nu=1 FD path count", 18, len(oP["fd"]))
    check("E2 origin nu=0 FD path count", 24, len(o0["fd"]))
    for name, st, pred in (("nu=1", oP, 4), ("nu=0", o0, 16), ("nu=-1", oM, 4)):
        check("E2 origin %s self (full)" % name, pred,
              len(transports(st, st, "full")))
    check("E2 origin eps1 admits (1,0) (nu=1)",
          True, any(a[0] == (1, 0) for a in transports(oP, oP, "full")))
    adm = transports(oP, oM, "full")
    check("E2 origin complement count", 2, len(adm))
    check("E2 origin complement eps2 all (1,1,0)",
          True, all(a[1] == (1, 1, 0) for a in adm))

    # ---- E3: axis ------------------------------------------------------
    ax1 = structure(net_wnu(0, 1, 1))    # axis 0<delta<2 : C_IIa member
    ax2 = structure(net_wnu(0, 2, 1))    # axis corner wall delta=2nu
    axS = structure(net_wnu(0, -1, 1))   # axis silent side
    axSm = structure(net_wnu(0, -1, -1))
    for name, st in (("delta=1", ax1), ("delta=2", ax2), ("delta=-1", axS)):
        adm = transports(st, st, "full")
        check("E3 axis %s self (full)" % name, 2, len(adm))
        check("E3 axis %s eps1 all zero" % name,
              True, all(a[0] == (0, 0) for a in adm))
    check("E3 axis silent complement count", 2,
          len(transports(axS, axSm, "full")))
    check("E3 axis silent <-> GRID C_III interior (full)", 2,
          len(transports(axS, cIII, "full")))
    check("E3 axis C_IIa <-> GRID C_IIa interior (fd)", 2,
          len(transports(ax1, eB, "fd")))
    check("E3 axis C_IIa <-> GRID C_IIa interior (full)", 0,
          len(transports(ax1, eB, "full")))

    # ---- E4: eps1 nowhere among stratum representatives ---------------
    reps = {
        "CI": net_wnu(1, 0, 1), "CIo": net_wnu(1, -1, 0), "CIm": net_wnu(1, 0, -1),
        "CIIa": net_wnu(1, 3, 1), "CIIb": net_wnu(1, 5, 1),
        "CIII": net_wnu(1, -3, 1), "CIIIo": net_wnu(1, -3, 0),
        "CIIIp": net_wnu(1, -3, -1),
        "CIII-edge": net_wnu(1, -2, 1), "CIIIo-edge": net_wnu(1, -2, 0),
        "CIIIp-edge": net_wnu(1, -2, -1), "CIIa-edge": net_wnu(1, 2, 1),
        "CIIb-edge": net_wnu(1, 2, -1), "CIIb-tilted": net_wnu(1, 4, 1),
    }
    sts = {k: structure(v) for k, v in reps.items()}
    hits = []
    total = 0
    for ka, A in sts.items():
        for kb, B in sts.items():
            for level in ("fd", "full"):
                for a in transports(A, B, level):
                    total += 1
                    if a[0] != (0, 0):
                        hits.append((ka, kb, level, a))
    check("E4 eps1!=0 hits among 14 reps (both levels, ordered pairs)", [], hits)
    print("E4 total transports observed among reps: %d" % total)

    print("\n%d OK, %d MISS" % (n_ok, n_miss))


if __name__ == "__main__":
    main()
