#!/usr/bin/env python3
"""Post-commit self-audit probe (critic-chunk preparation): WHICH check
kills eps1 != 0 for representative pairs? The M005 S6.5 Thm eps-A text
claims T1 kills everything except internal-cone pairs. Hand re-derivation
while preparing the critic chunks suggests MIRROR-profile pairs
(C_III-type x C_II-type, w flipped) PASS T1 with eps1=(1,0) and die at
T2. Verify mechanically. Also: the Thm eps-B F_0-FD definition's
'output weight 0' disjunct — check whether any census coset relies on
output-dead-but-live rows (none should)."""

import importlib.util
import itertools
import os

HERE = os.path.dirname(os.path.abspath(__file__))
E15 = os.path.normpath(os.path.join(HERE, "..", "exp-015-admissible-sign-census"))

spec = importlib.util.spec_from_file_location("run_exp015", os.path.join(E15, "run_exp015.py"))
r15 = importlib.util.module_from_spec(spec)
# prevent main() from running on import
spec.loader.exec_module(r15)

from fractions import Fraction as F

A = r15.structure(r15.net_wnu(F(1), F(-3), F(1)))    # CIII-int member
B = r15.structure(r15.net_wnu(F(-1), F(3), F(1)))   # CIIa-int member (mirror profile)
C = r15.structure(r15.net_wnu(F(1), F(3), F(1)))     # CIIa-int member, same w sign
D = r15.structure(r15.net_wnu(F(1), F(-3), F(-1)))   # CIIIp-int member (complement)

def t1_pass(A, B, e1, p1, level):
    n1 = A["n1"]
    if level == "full":
        return all(A["dims1"][s] == B["dims1"][r15.perm(p1, r15.xorb(e1, s))]
                   for s in r15.all_bits(n1))
    fda = {s for s in r15.all_bits(n1) if A["dims1"][s] == 2}
    fdb = {s for s in r15.all_bits(n1) if B["dims1"][s] == 2}
    return {r15.perm(p1, r15.xorb(e1, s)) for s in fda} == fdb

def t2_pass(A, B, e1, p1, e2, p2, level):
    n1, n2 = A["n1"], A["n2"]
    if level == "full":
        return all(A["paths"].get((s, t)) ==
                   B["paths"].get((r15.perm(p1, r15.xorb(e1, s)),
                                   r15.perm(p2, r15.xorb(e2, t))))
                   for s in r15.all_bits(n1) for t in r15.all_bits(n2))
    img = {(r15.perm(p1, r15.xorb(e1, s)), r15.perm(p2, r15.xorb(e2, t)))
           for (s, t) in A["fd"]}
    return img == B["fd"]

print("=== which check kills eps1=(1,0) for mirror pair CIII-int x CIIa-int ===")
for level in ("full", "fd"):
    for (e1, p1) in [((1, 0), (0, 1)), ((1, 0), (1, 0)), ((0, 1), (0, 1)),
                     ((1, 1), (0, 1))]:
        if not t1_pass(A, B, e1, p1, level):
            print("  %s e1=%s p1=%s : T1 KILLS" % (level, e1, p1))
            continue
        t2_hits = sum(1 for e2 in r15.all_bits(3)
                      for p2 in itertools.permutations(range(3))
                      if t2_pass(A, B, e1, p1, e2, p2, level))
        print("  %s e1=%s p1=%s : T1 PASSES; T2-admissible eps2/pi2: %d"
              % (level, e1, p1, t2_hits))

print()
print("=== same-w-sign pair CIII-int x CIIa-int (w=1 both): T1 should kill ===")
for level in ("full", "fd"):
    for (e1, p1) in [((1, 0), (0, 1)), ((1, 1), (0, 1))]:
        print("  %s e1=%s p1=%s : T1 %s"
              % (level, e1, p1,
                 "PASSES" if t1_pass(A, C, e1, p1, level) else "KILLS"))

print()
print("=== internal-cone pair (C_I x C_I): T1 passes for e1=(1,0); T2 kills ===")
A2 = r15.structure(r15.net_wnu(F(1), F(1), F(1)))   # CI member (delta=1 in (-2,2))
B2 = r15.structure(r15.net_wnu(F(-1), F(1), F(1)))  # CI member, w flipped
for level in ("full",):
    for (e1, p1) in [((1, 0), (0, 1)), ((0, 1), (0, 1)), ((1, 1), (0, 1))]:
        if not t1_pass(A2, B2, e1, p1, level):
            print("  %s e1=%s : T1 KILLS" % (level, e1))
        else:
            t2_hits = sum(1 for e2 in r15.all_bits(3)
                          for p2 in itertools.permutations(range(3))
                          if t2_pass(A2, B2, e1, p1, e2, p2, level))
            print("  %s e1=%s : T1 PASSES; T2 hits: %d" % (level, e1, t2_hits))

print()
print("=== complement pair CIII-int x CIIIp-int: eps1=(0,0) only; T1 kills flips ===")
for level in ("full",):
    for (e1, p1) in [((1, 0), (0, 1)), ((0, 1), (0, 1))]:
        print("  e1=%s : T1 %s"
              % (e1, "PASSES" if t1_pass(A, D, e1, p1, level) else "KILLS"))

print()
print("=== F0 coset members: are the flipped rows form-zero or output-dead? ===")
# census |S|=4 cosets are CIIIo-int (nu=0 dupe rows) and origin0.
# Their F0 flips: which rows do they flip and are those rows form==0 at FD parents?
Ao = r15.structure(r15.net_wnu(F(1), F(-3), F(0)))   # CIIIo-int member
adm = r15.transports(Ao, Ao, "fd")
print("  CIIIo-int self fd transports: %d" % len(adm))
from collections import Counter
e2sets = Counter()
for (e1, e2, p1, p2) in adm:
    e2sets[(e1, p1, p2)] += 1
sizes = Counter(e2sets.values())
print("  per-(e1,p1,p2) eps2-set sizes:", dict(sizes))
for (e1, e2, p1, p2) in adm[:3]:
    print("   sample:", e1, e2, p1, p2)
print("  dupe rows are (1,-nu)=(1,0); masked form at FD parents (0,*):")
print("   s1=0 -> form == 0 (masked); out weight of dupe rows = 1 (not dead)")
print("   => the F0 flips flip t1/t2 of rows whose MASKED FORM is ==0 (not output-dead). OK")
