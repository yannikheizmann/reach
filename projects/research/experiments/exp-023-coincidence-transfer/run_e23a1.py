#!/usr/bin/env python3
"""exp-023 ADDENDUM RUN E23-A1 (registered 2026-11-19; see README
§6) — THE U3 GLOBAL HALF-LINE PROBE.

The registered prediction: at U3 (net_nodupe(nu1, nu2, -3)) the
global line nu2 = nu1 - 1 fires ONLY on the nu1 < 0 half, as the
ZERO-MERGE ON-WALL SPIKE of the carrier (0,1),(1,1,1) (p11 dead
at d1 = -3; the t1 bit sign-forced by nu1). For
nu1 in {-3/2, -1, -1/2, 1/2, 3/2, 2}:

  (a) MACHINERY face: the line point is an on-wall spike
      (key(w) != key(w+-eps), flanks equal)  <=>  nu1 < 0
  (b) FRESH face: the carrier is FD at all three points,
      terminal == 0 at w, nonzero at both flanks, and every
      zero-merging carrier at w shares the carrier's flank
      form (no distinct-form event)  <=>  nu1 < 0

At nu1 = 1 the line point IS the registered bloom intersection
(1,0) — RECORDED, not re-checked. FALSIFIER per README §6.

STATIC COUNT (pre-registered, recounted from this code BEFORE
the run): 6 points x 2 faces = 12 checks + 1 record (not
counted). Engine: the v3 run_exp023 module, imported READ-ONLY
(module-level primitives only; no machinery classification
reuse). Exact Fractions; eps = 1/2^20.
"""
import importlib.util
import sys
from fractions import Fraction as F

spec = importlib.util.spec_from_file_location("e23", "run_exp023.py")
M = importlib.util.module_from_spec(spec)
sys.modules["e23"] = M
spec.loader.exec_module(M)

N = [0]
REC = [0]


def say(*a):
    print(*a, flush=True)


def check(name, ok, detail=""):
    N[0] += 1
    say(("[%s] %s — %s" % ("PASS" if ok else "FAIL", name, detail))
        if detail else ("[%s] %s" % ("PASS" if ok else "FAIL", name)))


def record(name, detail):
    REC[0] += 1
    say("[RECORDED] %s — %s" % (name, detail))


def main():
    say("== exp-023 E23-A1: the U3 global half-line probe")
    say("   (registered README §6; exact Fractions; eps=1/2^20)")
    CARR = ((0, 1), (1, 1, 1))
    PTS = (F(-3, 2), F(-1), F(-1, 2), F(1, 2), F(3, 2), F(2))
    for nu1 in PTS:
        w = nu1 - 1
        net_at = lambda x, a=nu1: M.net_nodupe(a, x, F(-3))
        net = net_at(w)
        netm = net_at(w - M.EPS)
        netp = net_at(w + M.EPS)
        # (a) machinery face: the on-wall spike <=> nu1 < 0
        kw = M.mach_st(net)[1]
        km = M.mach_st(netm)[1]
        kp = M.mach_st(netp)[1]
        spike = (kw != km) and (km == kp)
        check(f"A1 ({nu1},{w}) machinery: on-wall spike <=> nu1<0",
              spike == (nu1 < 0),
              f"spike={spike} nu1<0={bool(nu1 < 0)} "
              f"kw!=km={kw != km} flanks_equal={km == kp}")
        # (b) fresh face: the carrier zero-merge, one form
        fd0 = M.fresh_fd(net)
        fdm = M.fresh_fd(netm)
        fdp_ = M.fresh_fd(netp)
        zm = [p for p in fd0
              if M.form_zero(fd0[p]) and p in fdm and p in fdp_
              and not M.form_zero(M.fresh_term(netm, p[0], p[1]))
              and not M.form_zero(M.fresh_term(netp, p[0], p[1]))]
        mech = (CARR in fd0 and CARR in fdm and CARR in fdp_
                and M.form_zero(M.fresh_term(net, (0, 1), (1, 1, 1))))
        tp = M.fresh_term(netm, (0, 1), (1, 1, 1))
        one_form = bool(zm) and all(
            M.fresh_term(netm, p[0], p[1]) == tp for p in zm)
        check(f"A1 ({nu1},{w}) fresh: carrier zero-merge, one form "
              f"<=> nu1<0",
              (mech and one_form) == (nu1 < 0),
              f"mech={mech} one_form={one_form} "
              f"carriers={zm} nu1<0={bool(nu1 < 0)}")
    # the nu1 = 1 bloom intersection (the registered (1,0) point)
    nu1 = F(1)
    w = F(0)
    netm = M.net_nodupe(nu1, w - M.EPS, F(-3))
    netp = M.net_nodupe(nu1, w + M.EPS, F(-3))
    wall = M.mach_st(netm)[1] != M.mach_st(netp)[1] or \
        M.mach_st(M.net_nodupe(nu1, w, F(-3)))[1] != M.mach_st(netm)[1]
    record("A1 (1,0): the line point is the registered bloom "
           "intersection (run-3 intersection record)",
           f"wall present={wall} (the nu2=0 bloom; NOT a "
           f"zero-merge firing — outside the half-line law)")
    say(f"TOTAL checks {N[0]} (expected 12 static) + "
        f"{REC[0]} record")
    say("DONE" if N[0] == 12 else "COUNT MISMATCH")


if __name__ == "__main__":
    main()
