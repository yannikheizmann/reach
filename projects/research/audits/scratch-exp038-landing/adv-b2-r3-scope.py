#!/usr/bin/env python3
"""ADVERSARIAL probe: the precise SCOPE of the R3 subsumption claim.
For every KMPS pair atom max(s1*li, s2*lj) over L (24 sign variants)
and the 4 same-line atoms |l|:
  (a) is the difference line s1*li - s2*lj in L (up to scale)?
  (b) is the atom in OUR registered span (exact solve over 64 generic
      samples, certificate extracted and independently re-verified)?
Cross-tabulate. The wall pairs must be covered (dual forms are exactly
the difference/sum forms through crossings); non-difference-closed
pairs (e.g. max(x2, x1-x2)) are predicted OUTSIDE our span — that
would break the BLANKET reading of R3."""
import importlib.util
import os
from fractions import Fraction as F
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name):
    s = importlib.util.spec_from_file_location(
        name, os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


C = _load("adv-b2-common")
fs = C.forms()
S, _ = C.build_samples()
ats = C.our_atoms()
A = [[C.our_val(a, x) for a in ats] for x in S]

LN = {0: "x1", 1: "x2", 2: "x1+x2", 3: "x1-x2"}


def diff_form(att):
    (a1, a2, c1) = fs[att["i"]]["form"]
    (b1, b2, c2) = fs[att["j"]]["form"]
    return (att["s1"] * a1 - att["s2"] * b1,
            att["s1"] * a2 - att["s2"] * b2,
            att["s1"] * c1 - att["s2"] * c2)


def covered(d):
    """Is the line d (coefficient tuple) equal to a library line up to
    a nonzero rational scale? (All library c=0 here, but test fully.)"""
    for l in C.LINES:
        if l[0] != 0:
            lam = d[0] / l[0]
        elif l[1] != 0:
            lam = d[1] / l[1]
        else:
            continue
        if lam != 0 and d[0] == lam * l[0] and d[1] == lam * l[1] \
                and d[2] == lam * l[2]:
            return True
    return False


# dual-form premise: reimplement exp-038 run_exp038.py dual_raw
# (:75-94) for the witness walls x1, x2 and confirm the dual forms are
# EXACTLY the difference/sum forms l1 +/- l2 through the crossing.
def dual_forms(walls):
    out = []
    for (i, j) in combinations(range(len(walls)), 2):
        (a1, b1, c1), (a2, b2, c2) = walls[i], walls[j]
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        px = (b1 * c2 - c1 * b2) / det
        py = (c1 * a2 - a1 * c2) / det
        for (na, nb, tag) in [(a1 + a2, b1 + b2, "+"), (a1 - a2, b1 - b2, "-")]:
            if na == 0 and nb == 0:
                continue
            out.append((na, nb, -na * px - nb * py, tag))
    return out


df = dual_forms([(1, 0, 0), (0, 1, 0)])
assert df == [(F(1), F(1), F(0), "+"), (F(1), F(-1), F(0), "-")], df
print("dual-form premise: exp-038 dual_raw for walls {x1,x2} gives "
      "(1,1,0),(1,-1,0) = exactly l1+l2 and l1-l2: VERIFIED")

rows = []
for att in C.kmps_pair_atoms():
    d = diff_form(att)
    cov = covered(d)
    t = [C.kmps_pair_val(att, x, fs) for x in S]
    res = C.solve_exact(A, t)
    if not res["consistent"]:
        C.verify_cert(A, t, res["cert"])
    rows.append((att, d, cov, res))
for i in range(4):   # same-line atoms |l| = max(l,-l)
    att = {"kind": "abs", "i": i}
    t = [C.kmps_full_val(att, x, fs) for x in S]
    res = C.solve_exact(A, t)
    if not res["consistent"]:
        C.verify_cert(A, t, res["cert"])
    rows.append((att, None, True, res))

cc = sum(1 for (_, _, c, r) in rows if c and r["consistent"])
ci = sum(1 for (_, _, c, r) in rows if c and not r["consistent"])
uc = sum(1 for (_, _, c, r) in rows if not c and r["consistent"])
ui = sum(1 for (_, _, c, r) in rows if not c and not r["consistent"])
print(f"28 KMPS atoms (24 pair sign-variants + 4 |l|) vs OUR span "
      f"(64 samples): covered&consistent={cc} covered&INCONSISTENT={ci} "
      f"uncovered&CONSISTENT={uc} uncovered&inconsistent={ui}")
print("per-atom table:")
for (att, d, cov, res) in rows:
    if att["kind"] == "abs":
        print(f"  |{LN[att['i']]}|              covered=True  "
              f"in_our_span={res['consistent']}")
    else:
        tag = f"max({att['s1']:+}{LN[att['i']]}, {att['s2']:+}{LN[att['j']]})"
        ds = ("(%s,%s,%s)" % (d[0], d[1], d[2])) if d is not None else ""
        print(f"  {tag:24s} diff={ds:15s} covered={cov} "
              f"in_our_span={res['consistent']}")

key = [r for r in rows if r[0].get("kind") == "m2"
       and r[0]["i"] == 1 and r[0]["j"] == 3
       and r[0]["s1"] == 1 and r[0]["s2"] == 1][0]
print(f"KEY SCOPE TEST max(x2, x1-x2) (difference line 2*x2-x1 NOT in L): "
      f"covered={key[2]}, in_our_span={key[3]['consistent']} "
      f"{'(R3 blanket reading BROKEN)' if not key[3]['consistent'] else ''}")
wallpair = [r for r in rows if r[0].get("kind") == "m2"
            and r[0]["i"] == 0 and r[0]["j"] == 1
            and r[0]["s1"] == 1 and r[0]["s2"] == 1][0]
print(f"wall pair max(x1, x2): covered={wallpair[2]}, "
      f"in_our_span={wallpair[3]['consistent']} (must be True)")
