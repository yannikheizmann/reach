#!/usr/bin/env python3
"""λ61 R-3 TERMINAL AUDIT (pre-registered in PREREGISTRATION.md item 3).
Machinery VERBATIM (exp-022 probe.py → exp-015 structure()). Net: T3
level-1 at δ₁=0 FIXED, reader (1,−ν₁),(1,−ν₂),(0,1), out (1,−1,1).

The machinery's term (exp-007 deep_path_data → levels[1]['trans'] =
e2b.state_key of the composed output sigma) is the x-space affine form
Σ_{i:tᵢ=1} outᵢ·zᵢ(s) — the per-bit masking is literal in
e2b.transition (masked rows contribute ZERO on the tᵢ=0 side).

Hand-derived expectations (u₁ = x₁+x₂, u₂ = 2x₁−x₂ at δ₁=0):
  p11: z₁ = u₁−ν₁u₂, z₂ = u₁−ν₂u₂, z₃ = u₂; t₃=1 forced.
    (1,1,1) → (ν₂−ν₁+1)u₂ ; (0,1,1) → −u₁+(ν₂+1)u₂ ;
    (1,0,1) → u₁+(1−ν₁)u₂ ; (0,0,1) → u₂.
  p01: z₁ = −ν₁u₂, z₂ = −ν₂u₂, z₃ = u₂; sign-forced single joint per
    (ν₁,ν₂)-quadrant: (+,−)→(0,1,1) terminal (ν₂+1)u₂ ;
    (−,+)→(1,0,1) terminal (1−ν₁)u₂ ; (−,−)→(1,1,1) terminal
    (ν₂−ν₁+1)u₂ ; (+,+)→(0,0,1) terminal u₂.
  p10: z₁=z₂=u₁, z₃≡0 → (1,1,0),(1,1,1) terminal 0.
  p00: all zero → 8 joints, terminal 0.
Samples: (1,−1/2) (+,−) ; (−1/2,1/2) (−,+) ; (−3/2,−1/2) (−,−) ;
(3/2,1/2) on law-(b) ν₂=ν₁−1 ; (1/2,1/2) the dupe.
"""
import importlib.util
import os
from fractions import Fraction as F

ROOT = "/Users/yannikheizmann/github/research"
E22 = os.path.join(ROOT, "experiments", "exp-022-general-unit-walls")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


P = _load("e22probe", os.path.join(E22, "probe.py"))
L, rp = P.L, P.rp


def net_T3c(nu1, nu2):
    return rp.Net([2, 2, 3, 1], [
        ([[F(1), F(1)], [F(2), F(-1)]], [F(0), F(0)]),
        ([[F(1), F(-nu1)], [F(1), F(-nu2)], [F(0), F(1)]],
         [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def xform(a_u1, a_u2, b=0):
    """u-space form a_u1*u1 + a_u2*u2 + b → x-space (a_x1, a_x2, bias)."""
    return (a_u1 * 1 + a_u2 * 2, a_u1 * 1 + a_u2 * -1, b)


def termstr(term):
    return "term((%s,%s), bias %s)" % (term[0][0][0], term[0][0][1],
                                        term[1][0])


def as_key(xf):
    a, b_, c = xf
    return (((a, b_,),), (c,))


SAMPLES = [(F(1), F(-1, 2)), (F(-1, 2), F(1, 2)), (F(-3, 2), F(-1, 2)),
           (F(3, 2), F(1, 2)), (F(1, 2), F(1, 2))]

for nu1, nu2 in SAMPLES:
    st = L.structure(net_T3c(nu1, nu2))
    print("\n==== (nu1, nu2) = (%s, %s) ====" % (nu1, nu2), flush=True)
    print("dims1: %s" % {s: st["dims1"][s] for s in st["dims1"]}, flush=True)
    fd = sorted(st["fd"])
    print("FD joints: %s (count %d)" % (fd, len(fd)), flush=True)

    # claimed p11 terminal formulas → x-space keys
    p11_claims = {
        (1, 1, 1): xform(0, nu2 - nu1 + 1),          # (ν₂−ν₁+1)u₂
        (0, 1, 1): xform(-1, nu2 + 1),               # −u₁+(ν₂+1)u₂
        (1, 0, 1): xform(1, 1 - nu1),                # u₁+(1−ν₁)u₂
        (0, 0, 1): xform(0, 1),                      # u₂
    }
    # p01 quadrant formula chosen by (nu1, nu2) signs:
    if nu1 > 0 and nu2 < 0:
        p01_expect = ((0, 1, 1), xform(0, nu2 + 1))
    elif nu1 < 0 < nu2:
        p01_expect = ((1, 0, 1), xform(0, 1 - nu1))
    elif nu1 < 0 and nu2 < 0:
        p01_expect = ((1, 1, 1), xform(0, nu2 - nu1 + 1))
    else:
        p01_expect = ((0, 0, 1), xform(0, 1))

    for p in fd:
        s, t = p
        term = st["terms"][p]
        if s == (1, 1):
            claim = p11_claims.get(t)
            ok = (claim is not None and as_key(claim) == term)
            print("  p11%s term=%s  claimed=%s  [%s]"
                  % (t, termstr(term),
                     termstr(as_key(claim)) if claim else "n/a",
                     "MATCH" if ok else
                     ("NOT-FD-CLAIMED (ok)" if claim is None
                      else "MISMATCH")), flush=True)
        elif s == (0, 1):
            et, exf = p01_expect
            ok = (t == et and as_key(exf) == term)
            print("  p01%s term=%s  claimed joint %s %s  [%s]"
                  % (t, termstr(term), et, termstr(as_key(exf)),
                     "MATCH" if ok else "MISMATCH"), flush=True)
        elif s == (1, 0):
            ok = (term == (((F(0), F(0)),), (F(0),))
                  and t in ((1, 1, 0), (1, 1, 1)))
            print("  p10%s term=%s  claimed=((0,0),bias 0)  [%s]"
                  % (t, termstr(term), "MATCH" if ok else "MISMATCH"),
                  flush=True)
        else:
            ok = term == (((F(0), F(0)),), (F(0),))
            print("  p00%s term=%s  claimed=((0,0),bias 0)  [%s]"
                  % (t, termstr(term), "MATCH" if ok else "MISMATCH"),
                  flush=True)

    # the law-(b) witness at (3/2,1/2): p11(1,1,1) terminal is the ZERO form
    if (nu1, nu2) == (F(3, 2), F(1, 2)):
        t11 = st["terms"].get(((1, 1), (1, 1, 1)))
        print("  law-(b) witness: p11(1,1,1) FD? %s ; terminal == ZERO form? %s"
              % (((1, 1), (1, 1, 1)) in st["fd"],
                 t11 == (((F(0), F(0)),), (F(0),))), flush=True)
        # and the zero group: which FD joints share the zero terminal?
        zerogroup = sorted(str(p) for p in fd
                           if st["terms"][p] == (((F(0), F(0)),), (F(0),)))
        print("  FD joints with ZERO terminal: %s" % zerogroup, flush=True)
    # the law-(c) witness at the dupe (1/2,1/2): p11(1,1,1) == p11(0,0,1) == u₂
    if (nu1, nu2) == (F(1, 2), F(1, 2)):
        t11 = st["terms"].get(((1, 1), (1, 1, 1)))
        t001 = st["terms"].get(((1, 1), (0, 0, 1)))
        print("  law-(c) witness: p11(1,1,1) FD? %s ; p11(0,0,1) FD? %s ; "
              "terminals equal (=u₂)? %s"
              % (((1, 1), (1, 1, 1)) in st["fd"],
                 ((1, 1), (0, 0, 1)) in st["fd"], t11 == t001), flush=True)
